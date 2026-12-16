"""Reproducción de J31 a partir de research/notes/semana7/piloto_viabilidad/smoke.py.

Procedencia de MetaCS-FL y licencia CeCILL-C en research/third-party/inventario.md.
"""

import argparse
import os, sys, ast, types, math, gzip, copy, random, json, time, logging
from subprocess import check_output
from pathlib import Path
import numpy as np
import psutil
from sklearn.linear_model import SGDClassifier
from sklearn.metrics import log_loss, accuracy_score
from flwr.common import FitRes, Status, Code, ndarrays_to_parameters, parameters_to_ndarrays
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--data-dir", type=Path, required=True)
parser.add_argument("--metacs-dir", type=Path, required=True)
parser.add_argument("--trace", type=Path, required=True)
args = parser.parse_args()
base = args.data_dir.resolve()
repo = args.metacs_dir.resolve()
expected_commit = "ecab759c95549dac7ca767ee1bde3c3c223b7ebb"
commit = check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
if commit != expected_commit:
    parser.error(f"MetaCS-FL debe estar en {expected_commit}. Se encontró {commit}.")
if args.trace.exists():
    parser.error(f"La traza de salida ya existe: {args.trace}")
sys.path.append(str(repo))
from metacs_fl.model_aggregator.flower_fed_avg import aggregate_parameters_with_fed_avg
from metacs_fl.task_scheduler.mec import mec
from metacs_fl.task_scheduler.ecmtc import ecmtc
from metacs_fl.client_selector.random import Random
# Isolate original pure profile calculations from the Linux-only host instrumentation.
name="metacs_fl.utils.system_modeler_util"
mod=types.ModuleType(name)
source=(repo/"metacs_fl/utils/system_modeler_util.py").read_text(encoding="utf-8")
functions={"calculate_download_time","calculate_upload_time","calculate_computation_time","calculate_total_floating_point_operations_i_r","convert_duration","estimate_transfer_time"}
pieces=[ast.get_source_segment(source,f) for f in ast.parse(source).body if isinstance(f,ast.FunctionDef) and f.name in functions]
assert len(pieces)==len(functions)
exec("from __future__ import annotations\nfrom math import ceil\n"+"\n".join(pieces),mod.__dict__)
sys.modules[name]=mod
from metacs_fl.client_selector.oort import Oort
from metacs_fl.utils import task_scheduler_util as ts
def load(prefix,n):
    def read(kind,skip,size):
        with gzip.open(base/(prefix+"-"+kind+"-ubyte.gz"),"rb") as f:
            f.read(skip)
            return np.frombuffer(f.read(size),np.uint8)
    return read("images-idx3",16,n*784).reshape(n,784)/255., read("labels-idx1",8,n)
X,y=load("train",512)
Xt,yt=load("t10k",200)
v=np.array([32.,16.,8.,12.])
watts=np.array([9.,2.,.5,1.])
net=1e7
caps=np.tile(np.arange(17),(4,1))
nparam=7850
comm=2*nparam*8/net
T=caps/v[:,None]+(caps>0)*comm
E=caps/v[:,None]*watts[:,None]
B=5.
def run(method,part):
    rng=np.random.default_rng(42)
    random.seed(42)
    # Inject a seed for the upstream class-draw helper; keep the sampling routine unchanged.
    draws=np.random.default_rng(43)
    ts.default_rng=lambda: draws
    ids=rng.permutation(len(y))
    if part=="nonIID": ids=ids[np.argsort(y[ids],kind="stable")]
    shards=np.array_split(ids,4)
    candidates={i:dict(client_proxy=None,client_task_assignment_capacities_train=caps[i],client_tasks_per_class_train={str(k):int(sum(y[idx]==k)) for k in range(10)},client_current_download_bandwidth_in_bytes_per_second=net,client_current_upload_bandwidth_in_bytes_per_second=net,client_current_latency_in_milliseconds=0) for i,idx in enumerate(shards)}
    profiles={i:{"train":{16:dict(fpo_train_m=1,bs_train_i=1,e_i=1,computation_time_in_seconds=16/v[i],total_float_ops=16,np_m=nparam,fpp_m=8,is_train_i=0,ms_train_i=0,ack_up=0,ack_down=0,num_packets=1)}} for i in candidates}
    rr=Random({"fraction_clients_training":.5},42)
    oo=Oort({"client_selector_training":dict(name="Oort",oort_mode="binary",alpha=2,explore_frac=.5,pacer_step=2,pacer_delta=.1)},42)
    global_model=SGDClassifier(loss="log_loss",learning_rate="constant",eta0=.01,random_state=42,shuffle=False)
    global_model.partial_fit(X[:1],y[:1],classes=np.arange(10),sample_weight=np.zeros(1))
    elapsed=0.; hist={}; trace=[]
    for rnd in range(1,32):
        plan=None
        if method=="FedAvg":
            selected=rr.run_client_selection_procedure(current_round=rnd,current_phase="train",candidate_clients=candidates,logger=None)
            q=[16 if i in selected else 0 for i in candidates]
        elif method=="Oort":
            plan=oo.run_client_selection_procedure(current_round=rnd,current_phase="train",candidate_clients=candidates,num_tasks=32,samples_per_task=1,selected_clients_metrics_history=hist,clients_profiles=profiles,time_limit=2.1,data_privacy_approach="Non_Private",logger=None)
            q=[plan.get(i,{}).get("client_num_samples_scheduled",0) for i in candidates]
        elif method=="MEC": q=mec(4,32,caps,T,E)[0]
        else: q=ecmtc(4,32,caps,T,E,2.1)[0]
        q=[int(a) for a in q]
        assert sum(q)==32 and all(0<=a<=16 for a in q)
        cost=max(T[i,a] for i,a in enumerate(q))
        if elapsed+cost>B:break
        replies=[];feedback=[]
        for i,k in enumerate(q):
            if k==0:continue
            local=copy.deepcopy(global_model)
            if plan is not None:
                counts=[pair.split("=") for pair in plan[i]["client_num_samples_per_class_scheduled"].split("|")]
                idx=np.concatenate([rng.choice(shards[i][y[shards[i]]==int(c)],int(n),replace=False) for c,n in counts]);rng.shuffle(idx)
            else:idx=rng.choice(shards[i],k,replace=False)
            assert len(idx)==k
            loss=log_loss(y[idx],local.predict_proba(X[idx]),labels=np.arange(10))
            local.partial_fit(X[idx],y[idx])
            feedback.append({i:dict(profiles[i]["train"][16],loss=loss,num_examples=k)})
            replies.append((None,FitRes(Status(Code.OK,""),ndarrays_to_parameters([local.coef_,local.intercept_]),k,{})))
        hist[rnd]={"train":{"clients_metrics_dicts":feedback}}
        weights=parameters_to_ndarrays(aggregate_parameters_with_fed_avg(replies,False))
        assert np.isfinite(weights[0]).all() and not np.array_equal(weights[0],global_model.coef_)
        global_model.coef_,global_model.intercept_=weights
        elapsed+=cost
        trace.append(dict(round=rnd,work=q,time=elapsed,accuracy=accuracy_score(yt,global_model.predict(Xt)),loss=log_loss(yt,global_model.predict_proba(Xt),labels=np.arange(10))))
    assert len(trace)>=2 and elapsed<=B<elapsed+cost
    return trace
out={}
for part in ["IID","nonIID"]:
    for method in ["FedAvg","MEC","ECMTC","Oort"]:
        ts0=time.perf_counter()
        trace=run(method,part)
        out[part+"/"+method]=trace
        print(part,method,len(trace),trace[-1],round(time.perf_counter()-ts0,3),flush=True)
with args.trace.open("x", encoding="utf-8") as trace_file:
    trace_file.write(json.dumps(out,indent=2))
print("peak_MiB",psutil.Process().memory_info().peak_wset/2**20)
