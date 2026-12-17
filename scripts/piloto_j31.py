"""Piloto J39 basado en research/notes/semana7/piloto_viabilidad/smoke.py.

Procedencia de MetaCS-FL y licencia CeCILL-C en research/third-party/inventario.md.
"""

import argparse
import ast
import copy
import gzip
import json
import random
import sys
import time
import types
from pathlib import Path
from subprocess import check_output
from unittest.mock import patch

import numpy as np
import psutil
from flwr.common import (
    Code,
    FitRes,
    Status,
    ndarrays_to_parameters,
    parameters_to_ndarrays,
)
from sklearn.linear_model import SGDClassifier
from sklearn.metrics import accuracy_score, log_loss

v = np.array([32.0, 16.0, 8.0, 12.0])
watts = np.array([9.0, 2.0, 0.5, 1.0])
bandwidth_bps = 10_000_000
bandwidth_Bps = bandwidth_bps / 8
caps = np.tile(np.arange(17), (4, 1))
nparam = 7850
bytes_per_parameter = np.dtype(np.float64).itemsize
comm = 2 * nparam * bytes_per_parameter / bandwidth_Bps
T = caps / v[:, None] + (caps > 0) * comm
E = caps / v[:, None] * watts[:, None]
B = 5.0
_configuration = None
_initialized = False


def initialize(base, repo):
    """Reuse one successful initialization per process for the same paths."""
    global _configuration, _initialized
    base, repo = base.resolve(), repo.resolve()
    configuration = (base, repo)
    if _configuration is not None:
        if _initialized and configuration == _configuration:
            return
        raise RuntimeError("Usa un proceso nuevo para inicializar el piloto")
    if "metacs_fl" in sys.modules:
        raise RuntimeError("Inicializa el piloto antes de importar MetaCS-FL")

    global \
        X, \
        y, \
        Xt, \
        yt, \
        ts, \
        Oort, \
        Random, \
        mec, \
        ecmtc, \
        aggregate_parameters_with_fed_avg, \
        mod
    expected_commit = "ecab759c95549dac7ca767ee1bde3c3c223b7ebb"
    commit = check_output(
        ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True
    ).strip()
    if commit != expected_commit:
        raise ValueError(
            f"MetaCS-FL debe estar en {expected_commit}. Se encontró {commit}."
        )
    check_output(
        ["git", "-C", str(repo), "diff", "--exit-code", "HEAD", "--", "metacs_fl"]
    )
    # Do not retry after an import failure: Python may cache partial imports.
    _configuration = configuration
    with patch.object(sys, "path", [str(repo), *sys.path]):
        from metacs_fl.client_selector.random import Random
        from metacs_fl.model_aggregator.flower_fed_avg import (
            aggregate_parameters_with_fed_avg,
        )
        from metacs_fl.task_scheduler.ecmtc import ecmtc
        from metacs_fl.task_scheduler.mec import mec

        # Isolate original pure profile calculations from the Linux-only host instrumentation.
        name = "metacs_fl.utils.system_modeler_util"
        mod = types.ModuleType(name)
        source = (repo / "metacs_fl/utils/system_modeler_util.py").read_text(
            encoding="utf-8"
        )
        functions = {
            "calculate_download_time",
            "calculate_upload_time",
            "calculate_computation_time",
            "calculate_total_floating_point_operations_i_r",
            "convert_duration",
            "estimate_transfer_time",
        }
        pieces = [
            ast.get_source_segment(source, f)
            for f in ast.parse(source).body
            if isinstance(f, ast.FunctionDef) and f.name in functions
        ]
        if len(pieces) != len(functions):
            raise ValueError("Perfilador incompleto")
        # Solo las seis definiciones del clon fijado, sin instrumentación POSIX.
        exec(  # noqa: S102
            "from __future__ import annotations\nfrom math import ceil\n"
            + "\n".join(pieces),
            mod.__dict__,
        )
        previous = sys.modules.get(name)
        sys.modules[name] = mod
        try:
            from metacs_fl.client_selector.oort import Oort
        finally:
            if previous is None:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = previous
        from metacs_fl.utils import task_scheduler_util as ts

    def load(prefix, n):
        def read(kind, skip, size):
            with gzip.open(base / (prefix + "-" + kind + "-ubyte.gz"), "rb") as f:
                f.read(skip)
                values = np.frombuffer(f.read(size), np.uint8)
                if values.size != size:
                    raise ValueError("IDX truncado")
                return values

        return read("images-idx3", 16, n * 784).reshape(n, 784) / 255.0, read(
            "labels-idx1", 8, n
        )

    X, y = load("train", 512)
    Xt, yt = load("t10k", 200)
    _initialized = True


def validate(images, labels, n, speeds, capacities):
    if (
        images.shape != (n, 784)
        or images.dtype != np.float64
        or not np.isfinite(images).all()
    ):
        raise ValueError("Imágenes inválidas")
    if labels.shape != (n,) or labels.dtype != np.uint8 or np.any(labels > 9):
        raise ValueError("Etiquetas inválidas")
    if (
        speeds.shape != (4,)
        or speeds.dtype.kind not in "iuf"
        or not np.isfinite(speeds).all()
        or np.any(speeds <= 0)
    ):
        raise ValueError("Velocidades inválidas")
    if (
        capacities.shape != (4, 17)
        or capacities.dtype.kind not in "iu"
        or not np.all(capacities == np.arange(17))
    ):
        raise ValueError("Capacidades inválidas")


def aggregate_round(replies, work, expected_shapes):
    """Validate local client indices and model tensors before calling Flower."""
    active = [i for i, count in enumerate(work) if count > 0]
    weights = [reply.num_examples for _, reply in replies]
    if (
        [i for i, _ in replies] != active
        or any(type(k) is not int or k <= 0 for k in weights)
        or weights != [work[i] for i in active]
        or sum(weights) != 32
    ):
        raise ValueError("Contribuciones incompatibles con el trabajo asignado")
    for _, reply in replies:
        if reply.status.code != Code.OK:
            raise ValueError("Respuesta Flower fallida")
        if len(reply.parameters.tensors) != len(expected_shapes):
            raise ValueError("Número de tensores inválido")
        for tensor, shape in zip(
            parameters_to_ndarrays(reply.parameters), expected_shapes
        ):
            if tensor.shape != shape or not np.isfinite(tensor).all():
                raise ValueError("Tensor local inválido")
    # The local simulator has no Flower ClientProxy.
    results = [(None, reply) for _, reply in replies]
    return parameters_to_ndarrays(aggregate_parameters_with_fed_avg(results, False))


def run(method, part):
    if not _initialized:
        raise RuntimeError("El piloto requiere una inicialización completa")
    if method not in ("FedAvg", "MEC", "ECMTC", "Oort") or part not in (
        "IID",
        "nonIID",
    ):
        raise ValueError("Combinación desconocida")
    validate(X, y, 512, v, caps)
    validate(Xt, yt, 200, v, caps)
    if (
        not np.isfinite(B)
        or B < 0
        or not np.isfinite(E).all()
        or not np.isfinite(T).all()
    ):
        raise ValueError("Presupuesto o costes inválidos")
    state = random.getstate()
    draws = np.random.default_rng(43)
    try:
        random.seed(42)
        with patch.object(ts, "default_rng", lambda: draws):
            return simulate(method, part)
    finally:
        random.setstate(state)


def simulate(method, part):
    rng = np.random.default_rng(42)
    ids = rng.permutation(len(y))
    if part == "nonIID":
        ids = ids[np.argsort(y[ids], kind="stable")]
    shards = np.array_split(ids, 4)
    candidates = {
        i: {
            "client_proxy": None,
            "client_task_assignment_capacities_train": caps[i],
            "client_tasks_per_class_train": {
                str(k): int(sum(y[idx] == k)) for k in range(10)
            },
            "client_current_download_bandwidth_in_bytes_per_second": bandwidth_Bps,
            "client_current_upload_bandwidth_in_bytes_per_second": bandwidth_Bps,
            "client_current_latency_in_milliseconds": 0,
        }
        for i, idx in enumerate(shards)
    }
    profiles = {
        i: {
            "train": {
                16: {
                    "fpo_train_m": 1,
                    "bs_train_i": 1,
                    "e_i": 1,
                    "computation_time_in_seconds": 16 / v[i],
                    "total_float_ops": 16,
                    "np_m": nparam,
                    "fpp_m": bytes_per_parameter,
                    "is_train_i": 0,
                    "ms_train_i": 0,
                    "ack_up": 0,
                    "ack_down": 0,
                    "num_packets": 1,
                }
            }
        }
        for i in candidates
    }
    rr = Random({"fraction_clients_training": 0.5}, 42)
    oo = Oort(
        {
            "client_selector_training": {
                "name": "Oort",
                "oort_mode": "binary",
                "alpha": 2,
                "explore_frac": 0.5,
                "pacer_step": 2,
                "pacer_delta": 0.1,
            }
        },
        42,
    )
    global_model = SGDClassifier(
        loss="log_loss",
        learning_rate="constant",
        eta0=0.01,
        random_state=42,
        shuffle=False,
    )
    global_model.partial_fit(
        X[:1], y[:1], classes=np.arange(10), sample_weight=np.zeros(1)
    )
    elapsed = 0.0
    hist = {}
    trace = []
    for rnd in range(1, 32):
        if elapsed == B:
            break
        plan = None
        if method == "FedAvg":
            selected = rr.run_client_selection_procedure(
                current_round=rnd,
                current_phase="train",
                candidate_clients=candidates,
                logger=None,
            )
            q = [16 if i in selected else 0 for i in candidates]
        elif method == "Oort":
            plan = oo.run_client_selection_procedure(
                current_round=rnd,
                current_phase="train",
                candidate_clients=candidates,
                num_tasks=32,
                samples_per_task=1,
                selected_clients_metrics_history=hist,
                clients_profiles=profiles,
                time_limit=2.1,
                data_privacy_approach="Non_Private",
                logger=None,
            )
            q = [
                plan.get(i, {}).get("client_num_samples_scheduled", 0)
                for i in candidates
            ]
        elif method == "MEC":
            q = mec(4, 32, caps, T, E)[0]
        else:
            q, energy, duration = ecmtc(4, 32, caps, T, E, 2.1)
            if not np.isfinite(energy) or not np.isfinite(duration) or duration > 2.1:
                raise ValueError("ECMTC sin solución factible")
        if len(q) != 4 or any(
            type(a) is bool or not isinstance(a, (int, np.integer)) for a in q
        ):
            raise ValueError("Asignación inválida")
        q = [int(a) for a in q]
        if sum(q) != 32:
            raise ValueError("La asignación debe sumar 32 ejemplos")
        if any(not 0 <= a <= 16 for a in q):
            raise ValueError("La asignación excede las capacidades")
        if plan is not None and set(plan) != {i for i, k in enumerate(q) if k}:
            raise ValueError("Selección de Oort incompatible con la asignación")
        cost = max(T[i, a] for i, a in enumerate(q))
        if elapsed + cost <= elapsed:
            raise RuntimeError("Ronda sin progreso temporal")
        if method == "ECMTC" and cost > 2.1:
            raise ValueError("ECMTC supera el plazo")
        if elapsed + cost > B:
            break
        replies = []
        feedback = []
        for i, k in enumerate(q):
            if k == 0:
                continue
            local = copy.deepcopy(global_model)
            if plan is not None:
                counts = [
                    pair.split("=")
                    for pair in plan[i]["client_num_samples_per_class_scheduled"].split(
                        "|"
                    )
                ]
                available = candidates[i]["client_tasks_per_class_train"]
                if (
                    len({c for c, _ in counts}) != len(counts)
                    or any(
                        c not in available or not 0 <= int(n) <= available[c]
                        for c, n in counts
                    )
                    or sum(int(n) for _, n in counts) != k
                ):
                    raise ValueError("Cuotas de Oort inválidas")
                idx = np.concatenate(
                    [
                        rng.choice(
                            shards[i][y[shards[i]] == int(c)], int(n), replace=False
                        )
                        for c, n in counts
                    ]
                )
                rng.shuffle(idx)
            else:
                idx = rng.choice(shards[i], k, replace=False)
            if len(idx) != k:
                raise RuntimeError("El muestreo no coincide con la asignación")
            loss = log_loss(y[idx], local.predict_proba(X[idx]), labels=np.arange(10))
            if not np.isfinite(loss):
                raise RuntimeError("Pérdida local no finita")
            local.partial_fit(X[idx], y[idx])
            feedback.append(
                {i: dict(profiles[i]["train"][16], loss=loss, num_examples=k)}
            )
            replies.append(
                (
                    i,
                    FitRes(
                        Status(Code.OK, ""),
                        ndarrays_to_parameters([local.coef_, local.intercept_]),
                        k,
                        {},
                    ),
                )
            )
        hist[rnd] = {"train": {"clients_metrics_dicts": feedback}}
        expected_shapes = (global_model.coef_.shape, global_model.intercept_.shape)
        weights = aggregate_round(replies, q, expected_shapes)
        if (
            tuple(w.shape for w in weights) != expected_shapes
            or not all(np.isfinite(w).all() for w in weights)
            or np.array_equal(weights[0], global_model.coef_)
        ):
            raise RuntimeError("Parámetros agregados inválidos")
        global_model.coef_, global_model.intercept_ = weights
        elapsed += cost
        trace.append(
            {
                "round": rnd,
                "work": q,
                "time": elapsed,
                "accuracy": accuracy_score(yt, global_model.predict(Xt)),
                "loss": log_loss(
                    yt, global_model.predict_proba(Xt), labels=np.arange(10)
                ),
            }
        )
        if not np.isfinite([trace[-1]["accuracy"], trace[-1]["loss"]]).all():
            raise RuntimeError("Métricas globales no finitas")
    else:
        if elapsed < B:
            raise RuntimeError("Límite de rondas agotado antes del horizonte")
    if len(trace) < 2 or elapsed > B:
        raise RuntimeError(
            "El piloto no completó las rondas esperadas para el horizonte"
        )
    return trace


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--metacs-dir", type=Path, required=True)
    parser.add_argument("--trace", type=Path, required=True)
    args = parser.parse_args()

    if args.trace.exists():
        parser.error(f"La traza de salida ya existe: {args.trace}")
    initialize(args.data_dir, args.metacs_dir)
    out = {}
    for part in ["IID", "nonIID"]:
        for method in ["FedAvg", "MEC", "ECMTC", "Oort"]:
            ts0 = time.perf_counter()
            trace = run(method, part)
            out[part + "/" + method] = trace
            print(
                part,
                method,
                len(trace),
                trace[-1],
                round(time.perf_counter() - ts0, 3),
                flush=True,
            )
    with args.trace.open("x", encoding="utf-8") as trace_file:
        trace_file.write(json.dumps(out, indent=2))
    peak = getattr(psutil.Process().memory_info(), "peak_wset", None)
    print("peak_MiB", peak / 2**20 if peak is not None else "unavailable")


if __name__ == "__main__":
    main()
