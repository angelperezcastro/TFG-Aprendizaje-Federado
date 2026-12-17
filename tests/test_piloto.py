import json
import os
import random
import subprocess
import sys
from collections import Counter
from itertools import product
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

from scripts import piloto_j31 as p

CASES = list(product(("FedAvg", "MEC", "ECMTC", "Oort"), ("IID", "nonIID")))
CASES.sort(key=lambda pair: pair[1])


def pilot_paths():
    data = Path(
        os.environ.get(
            "PILOT_DATA", "results/raw/pilotos/tfg-fl-c4c73fa9fabe4c08aec0b0888715a884"
        )
    )
    return data, Path(os.environ.get("PILOT_META", data / "meta"))


@pytest.fixture(scope="module", autouse=True)
def pilot():
    p.initialize(*pilot_paths())


def run_in_new_process(code, *args, optimized=False):
    flags = ["-O"] if optimized else []
    subprocess.run(
        [sys.executable, "-B", *flags, "-c", code, *map(str, pilot_paths()), *args],
        check=True,
    )


@pytest.mark.parametrize("fail", [False, True])
def test_initialize(fail):
    run_in_new_process(
        """
import builtins
import sys
from pathlib import Path
from unittest.mock import patch
import pytest
from scripts import piloto_j31 as p

data, repo = map(Path, sys.argv[1:3])
profile = "metacs_fl.utils.system_modeler_util"
oort = "metacs_fl.client_selector.oort"
original_path = sys.path
entries = sys.path.copy()
if sys.argv[3] == "True":
    original_import = builtins.__import__
    def fail_during_import(name, *args, **kwargs):
        if name == oort:
            assert sys.modules[profile] is p.mod
            assert str(repo.resolve()) in sys.path
            raise ImportError("interrupción de Oort")
        return original_import(name, *args, **kwargs)
    with patch.object(builtins, "__import__", fail_during_import):
        with pytest.raises(ImportError, match="interrupción de Oort"):
            p.initialize(data, repo)
    with pytest.raises(RuntimeError, match="proceso nuevo"):
        p.initialize(data, repo)
else:
    p.initialize(data, repo)
    mod, selector = p.mod, p.Oort
    p.initialize(data.resolve(), repo.resolve())
    assert p.mod is mod and p.Oort is selector
    for name in ("calculate_download_time", "calculate_upload_time", "calculate_computation_time"):
        assert getattr(sys.modules[oort], name) is getattr(mod, name)
    with pytest.raises(RuntimeError, match="proceso nuevo"):
        p.initialize(data / "otro", repo)
    assert p.run("Oort", "IID")
assert sys.path is original_path and sys.path == entries
assert profile not in sys.modules
""",
        str(fail),
    )


def test_operational_checks_under_optimization():
    run_in_new_process(
        """
import sys
from pathlib import Path
from unittest.mock import Mock, patch
from unittest import TestCase
import numpy as np
from scripts import piloto_j31 as p

if __debug__:
    raise RuntimeError("La prueba requiere Python -O")
p.initialize(*map(Path, sys.argv[1:3]))
check = TestCase()
for work, message in (([0, 0, 0, 0], "sumar 32"), ([17, 15, 0, 0], "capacidades")):
    with patch.object(p, "mec", return_value=(work, 0, 0)):
        with check.assertRaisesRegex(ValueError, message):
            p.run("MEC", "IID")
rng = Mock(wraps=np.random.default_rng(42))
rng.choice.return_value = np.array([], dtype=int)
with patch.object(p.np.random, "default_rng", return_value=rng):
    with check.assertRaisesRegex(RuntimeError, "muestreo"):
        p.run("MEC", "IID")
aggregate = p.aggregate_parameters_with_fed_avg
def corrupt(replies, inplace):
    coef, intercept = p.parameters_to_ndarrays(aggregate(replies, inplace))
    intercept[0] = np.nan
    return p.ndarrays_to_parameters([coef, intercept])
with patch.object(p, "aggregate_parameters_with_fed_avg", corrupt):
    with check.assertRaisesRegex(RuntimeError, "Parámetros agregados"):
        p.run("MEC", "IID")
with patch.object(p, "B", 0):
    with check.assertRaisesRegex(RuntimeError, "horizonte"):
        p.run("MEC", "IID")
with patch.object(p, "B", 52), patch.object(
    p, "T", np.where(p.caps > 0, np.array([2., 1., 1., 1.])[:, None], 0.)
):
    with check.assertRaisesRegex(RuntimeError, "Límite de rondas"):
        p.run("FedAvg", "IID")
""",
        optimized=True,
    )


def test_units(monkeypatch):
    assert p.bandwidth_Bps == 1_250_000
    assert p.mod.estimate_transfer_time(62800, 1250000, 0, 0) == pytest.approx(0.05024)
    assert p.mod.estimate_transfer_time(62800, 10000000, 0, 0) == pytest.approx(0.00628)
    assert p.mod.convert_duration(10, "ms", "s") == pytest.approx(0.01)
    assert (
        p.mod.calculate_total_floating_point_operations_i_r(
            {"fpo_train_m": 2, "bs_train_i": 4, "ds_train_i": 5, "e_i": 2}, "train"
        )
        == 32
    )
    assert np.all(p.T[:, 0] == 0)
    original = p.Oort._generate_cost_matrices
    observed = []

    def capture(*args, **kwargs):
        costs = original(*args, **kwargs)
        observed.append(costs["time_costs"])
        return costs

    monkeypatch.setattr(p.Oort, "_generate_cost_matrices", staticmethod(capture))
    p.run("Oort", "IID")
    assert observed
    for matrix in observed:
        for i, speed in enumerate([32, 16, 8, 12]):
            for k in range(1, 17):
                expected = k / speed + 0.10048
                assert matrix[i][k] == pytest.approx(expected, abs=1e-14)
                assert p.T[i, k] == pytest.approx(expected, abs=1e-14)
    assert p.comm == pytest.approx(0.10048)


@pytest.mark.parametrize("fail", [False, True])
def test_restore(monkeypatch, fail):
    initial = p.ts.default_rng
    state = random.getstate()
    if fail:

        def abort(*args, **kwargs):
            raise RuntimeError("interrupción")

        monkeypatch.setattr(p.SGDClassifier, "partial_fit", abort)
        with pytest.raises(RuntimeError, match="interrupción"):
            p.run("Oort", "IID")
    else:
        p.run("Oort", "IID")
    assert p.ts.default_rng is initial
    assert random.getstate() == state


def test_order():
    alone = p.run("Oort", "nonIID")
    forward = {case: p.run(*case) for case in CASES}
    backward = {case: p.run(*case) for case in reversed(CASES)}
    assert forward == backward
    assert alone == forward["Oort", "nonIID"]


def test_isolated_oort():
    code = """
import json, os
from pathlib import Path
from scripts import piloto_j31 as p
data = Path(os.environ.get("PILOT_DATA", "results/raw/pilotos/tfg-fl-c4c73fa9fabe4c08aec0b0888715a884"))
p.initialize(data, Path(os.environ.get("PILOT_META", data / "meta")))
print(json.dumps(p.run("Oort", "nonIID")))
"""
    isolated = subprocess.check_output([sys.executable, "-B", "-c", code])
    assert json.loads(isolated) == p.run("Oort", "nonIID")


def test_historical_clock(monkeypatch):
    """Control emparejado con el reloj de J38 y el aislamiento de J39."""
    monkeypatch.setattr(p, "bandwidth_Bps", 10_000_000)
    monkeypatch.setattr(p, "T", p.caps / p.v[:, None] + (p.caps > 0) * 0.01256)
    reference = json.loads(Path("results/pilotos/j38/trace.json").read_bytes())
    for method, partition in CASES:
        assert p.run(method, partition) == reference[f"{partition}/{method}"]


def test_aggregation():
    a = np.array([1.0, 7.0])
    b = np.array([5.0, 3.0])

    def reply(x, n):
        return None, p.FitRes(
            p.Status(p.Code.OK, ""), p.ndarrays_to_parameters([x]), n, {}
        )

    replies = [reply(a, 1), reply(b, 3), reply(np.array([99.0, 99.0]), 0)]
    result = p.aggregate_parameters_with_fed_avg(replies, False)
    np.testing.assert_array_equal(p.parameters_to_ndarrays(result)[0], [4.0, 4.0])
    for (_, res), x in zip(replies, [a, b]):
        np.testing.assert_array_equal(p.parameters_to_ndarrays(res.parameters)[0], x)


def test_optima():
    def objectives(q):
        times = [k / s + 0.10048 if k else 0 for k, s in zip(q, [32, 16, 8, 12])]
        energy = sum(k * w / s for k, w, s in zip(q, [9, 2, 0.5, 1], [32, 16, 8, 12]))
        return max(times), energy

    options = []
    for a, b, c in product(range(17), repeat=3):
        q = (a, b, c, 32 - a - b - c)
        if 0 <= q[-1] <= 16:
            options.append(objectives(q))
    args = (4, 32, p.caps, p.T, p.E)
    q, t, e = p.mec(*args)
    assert (t, e) == pytest.approx(min(options))
    assert objectives(q) == pytest.approx((t, e))
    q, e, t = p.ecmtc(*args, 2.1)
    assert (e, t) == pytest.approx(min((e, t) for t, e in options if t <= 2.1))
    assert objectives(q) == pytest.approx((t, e))


@pytest.mark.parametrize("case", CASES)
def test_work(case, monkeypatch):
    plans = []
    requested_quotas = []
    trained_labels = []
    if case[0] in ("FedAvg", "Oort"):
        selector = p.Random if case[0] == "FedAvg" else p.Oort
        select = selector.run_client_selection_procedure

        def capture(self, **kwargs):
            plan = select(self, **kwargs)
            plans.append(set(plan))
            if case[0] == "Oort":
                round_quotas = {}
                for i, item in plan.items():
                    quotas = item["client_num_samples_per_class_scheduled"].split("|")
                    available = kwargs["candidate_clients"][i][
                        "client_tasks_per_class_train"
                    ]
                    counts = [pair.split("=") for pair in quotas]
                    assert (
                        sum(int(n) for _, n in counts)
                        == item["client_num_samples_scheduled"]
                    )
                    assert all(0 <= int(n) <= available[c] for c, n in counts)
                    round_quotas[i] = Counter(
                        {int(c): int(n) for c, n in counts if int(n)}
                    )
                requested_quotas.append(round_quotas)
            return plan

        monkeypatch.setattr(selector, "run_client_selection_procedure", capture)
    trained = []
    ids = np.random.default_rng(42).permutation(512)
    if case[1] == "nonIID":
        ids = ids[np.argsort(p.y[ids], kind="stable")]
    owners = {
        p.X[idx].tobytes(): client
        for client, shard in enumerate(np.array_split(ids, 4))
        for idx in shard
    }
    original = p.SGDClassifier.partial_fit

    def track(self, X, y, **kwargs):
        if "sample_weight" not in kwargs:
            clients = {owners[x.tobytes()] for x in X}
            trained.append((clients, len(y)))
            if case[0] == "Oort":
                (client,) = clients
                trained_labels.append((client, Counter(map(int, y))))
        result = original(self, X, y, **kwargs)
        assert self.coef_.nbytes + self.intercept_.nbytes == 62800
        return result

    monkeypatch.setattr(p.SGDClassifier, "partial_fit", track)
    trace = p.run(*case)
    elapsed = 0
    expected = []
    for row in trace:
        q = row["work"]
        assert len(q) == 4 and sum(q) == 32 and all(0 <= k <= 16 for k in q)
        expected.extend(({i}, k) for i, k in enumerate(q) if k)
        cost = max(k / v + p.comm for k, v in zip(q, [32, 16, 8, 12]) if k)
        if case[0] == "ECMTC":
            assert cost <= 2.1
        if case[0] == "FedAvg":
            assert sorted(q) == [0, 0, 16, 16]
        elapsed += cost
        assert row["time"] == pytest.approx(elapsed) and elapsed <= 5
    assert trained == expected
    if case[0] == "Oort":
        assert trained_labels == [
            (client, quotas[client])
            for quotas in requested_quotas[: len(trace)]
            for client in sorted(quotas)
        ]
    if plans:
        assert plans[:-1] == [
            {i for i, k in enumerate(row["work"]) if k} for row in trace
        ]


@pytest.mark.parametrize(
    "index,bad",
    [
        (0, np.zeros((512, 783))),
        (0, np.zeros((512, 784), dtype=int)),
        (1, np.full(512, 10, dtype=np.uint8)),
        (1, np.zeros(512)),
        (3, np.array([1, 2, 0, 4])),
        (3, np.ones(3)),
        (3, np.array([])),
        (3, np.array([1, 2, -1, 4])),
        (3, np.array([1, 2, np.inf, 4])),
        (4, np.tile(np.arange(-1, 16), (4, 1))),
        (4, np.minimum(p.caps, 7)),
        (0, np.full((512, 784), np.nan)),
        (3, np.array([1, 2, 3, np.nan])),
        (4, np.zeros((4, 17), dtype=int)),
        (4, np.ones((4, 17))),
    ],
)
def test_inputs(index, bad):
    args = [p.X, p.y, 512, p.v, p.caps]
    args[index] = bad
    with pytest.raises(ValueError):
        p.validate(*args)


def test_parameters():
    assert p.B == 5 and p.nparam == 7850
    np.testing.assert_array_equal(p.watts, [9, 2, 0.5, 1])
    with pytest.raises(ValueError):
        p.run("unknown", "IID")
    with pytest.raises(ValueError):
        p.run("MEC", "unknown")


@pytest.mark.parametrize(
    "weights",
    [[], [0, 0], [16], [-1, 33], [np.nan, 16], [np.inf, 16], [15, 17], [16.0, 16]],
)
def test_invalid_replies(weights, monkeypatch):
    def forbidden(*args):
        pytest.fail("No debe llegarse a Flower")

    monkeypatch.setattr(p, "aggregate_parameters_with_fed_avg", forbidden)
    replies = [(i, SimpleNamespace(num_examples=n)) for i, n in enumerate(weights)]
    with pytest.raises(ValueError, match="Contribuciones"):
        p.aggregate_round(replies, [16, 16, 0, 0], ((1, 2), (1,)))


def local_result(client, weight, coef, intercept, code=p.Code.OK):
    tensors = [np.array([coef], dtype=float), np.array([intercept], dtype=float)]
    return client, p.FitRes(
        p.Status(code, ""), p.ndarrays_to_parameters(tensors), weight, {}
    )


def test_weighted_round():
    replies = [
        local_result(0, 4, [1, 7], 1),
        local_result(2, 12, [5, 3], 3),
        local_result(3, 16, [2, 6], 4),
    ]
    before = [(i, r.num_examples, tuple(r.parameters.tensors)) for i, r in replies]
    coef, intercept = p.aggregate_round(replies, [4, 0, 12, 16], ((1, 2), (1,)))
    np.testing.assert_array_equal(coef, [[3, 5]])
    np.testing.assert_array_equal(intercept, [3.25])
    assert before == [
        (i, r.num_examples, tuple(r.parameters.tensors)) for i, r in replies
    ]


def test_equal_models_from_distinct_clients():
    replies = [local_result(i, 16, [1, 7], 1) for i in (0, 1)]
    coef, _ = p.aggregate_round(replies, [16, 16, 0, 0], ((1, 2), (1,)))
    np.testing.assert_array_equal(coef, [[1, 7]])


@pytest.mark.parametrize(
    "fault,message",
    [
        ("duplicate", "Contribuciones"),
        ("inactive", "Contribuciones"),
        ("status", "Respuesta Flower"),
        ("missing", "Número de tensores"),
        ("extra", "Número de tensores"),
        ("broadcast", "Tensor local"),
        ("intercept", "Tensor local"),
        ("nan", "Tensor local"),
        ("inf", "Tensor local"),
    ],
)
def test_reject_before_flower(monkeypatch, fault, message):
    def forbidden(*args):
        pytest.fail("Contribución defectuosa enviada a Flower")

    monkeypatch.setattr(p, "aggregate_parameters_with_fed_avg", forbidden)
    replies = [local_result(i, 16, [1, 7], 1) for i in (0, 1)]
    first = replies[0][1]
    if fault == "duplicate":
        replies[1] = replies[0]
    elif fault == "inactive":
        replies[1] = (2, replies[1][1])
    elif fault == "status":
        first.status = p.Status(p.Code.FIT_NOT_IMPLEMENTED, "fallo")
    elif fault == "missing":
        first.parameters.tensors.pop()
    elif fault == "extra":
        first.parameters.tensors.append(first.parameters.tensors[-1])
    else:
        arrays = p.parameters_to_ndarrays(first.parameters)
        if fault == "broadcast":
            arrays[0] = arrays[0][:, :1]
        elif fault == "intercept":
            arrays[1] = arrays[1].reshape(1, 1)
        elif fault == "nan":
            arrays[0][0, 1] = np.nan
        else:
            arrays[1][0] = np.inf
        first.parameters = p.ndarrays_to_parameters(arrays)
    with pytest.raises(ValueError, match=message):
        p.aggregate_round(replies, [16, 16, 0, 0], ((1, 2), (1,)))


def test_no_selection(monkeypatch):
    monkeypatch.setattr(p.Random, "run_client_selection_procedure", lambda *a, **kw: {})
    with pytest.raises(ValueError, match="sumar 32"):
        p.run("FedAvg", "IID")


@pytest.mark.parametrize("quota", ["0=15", "0=8|0=8", "10=16", "0=-1|1=17"])
def test_bad_quota(monkeypatch, quota):
    plan = {
        i: {
            "client_num_samples_scheduled": 16,
            "client_num_samples_per_class_scheduled": quota,
        }
        for i in range(2)
    }
    monkeypatch.setattr(p.Oort, "run_client_selection_procedure", lambda *a, **kw: plan)
    with pytest.raises(ValueError, match="Cuotas"):
        p.run("Oort", "IID")


def test_ecmtc_infeasible(monkeypatch):
    monkeypatch.setattr(p, "T", np.where(p.caps > 0, 2.101, 0.0))
    with pytest.raises(ValueError, match="sin solución factible"):
        p.run("ECMTC", "IID")


def test_boundary(monkeypatch):
    monkeypatch.setattr(p, "T", np.where(p.caps > 0, 1.0, 0.0))
    monkeypatch.setattr(p, "B", 2.0)
    assert [r["time"] for r in p.run("FedAvg", "IID")] == [1, 2]
    monkeypatch.setattr(p, "B", np.nextafter(3.0, 0.0))
    assert len(p.run("FedAvg", "IID")) == 2


@pytest.mark.parametrize("budget", [0.5, 32.0])
def test_horizon_failure(monkeypatch, budget):
    monkeypatch.setattr(p, "T", np.where(p.caps > 0, 1.0, 0.0))
    monkeypatch.setattr(p, "B", budget)
    with pytest.raises(RuntimeError, match="horizonte"):
        p.run("FedAvg", "IID")


def test_no_progress(monkeypatch):
    monkeypatch.setattr(p, "T", np.zeros_like(p.T))
    with pytest.raises(RuntimeError, match="sin progreso"):
        p.run("FedAvg", "IID")


def test_nonfinite_metric(monkeypatch):
    monkeypatch.setattr(p, "accuracy_score", lambda *a: np.nan)
    with pytest.raises(RuntimeError, match="globales"):
        p.run("FedAvg", "IID")


@pytest.mark.parametrize("budget", [51, 52])
def test_variable_round_limit(monkeypatch, budget):
    durations = [2, 1, 1, 1]
    reference = random.Random(42)
    draws = [reference.sample(range(4), 2) for _ in range(32)]
    assert draws[-2:] == [[0, 1], [2, 1]]
    costs = [max(durations[i] for i in pair) for pair in draws]
    assert sum(costs[:31]) == 51 and costs[-2:] == [2, 1]
    monkeypatch.setattr(p, "T", np.where(p.caps > 0, np.array(durations)[:, None], 0.0))
    monkeypatch.setattr(p, "B", budget)
    selected, trained = [], []
    select = p.Random.run_client_selection_procedure
    fit = p.SGDClassifier.partial_fit

    def observe_selection(self, **kwargs):
        plan = select(self, **kwargs)
        selected.append(set(plan))
        return plan

    def observe_fit(self, X, y, **kwargs):
        if "sample_weight" not in kwargs:
            trained.append(len(y))
        return fit(self, X, y, **kwargs)

    monkeypatch.setattr(p.Random, "run_client_selection_procedure", observe_selection)
    monkeypatch.setattr(p.SGDClassifier, "partial_fit", observe_fit)
    state = random.getstate()
    if budget == 52:
        with pytest.raises(RuntimeError, match="Límite de rondas"):
            p.run("FedAvg", "IID")
    else:
        trace = p.run("FedAvg", "IID")
        assert len(trace) == 31 and trace[-1]["time"] == 51
    assert selected == [set(pair) for pair in draws[:31]]
    assert trained == [16] * 62
    assert random.getstate() == state


def test_quota_exceeds_availability(monkeypatch):
    labels = np.ones(512, dtype=np.uint8)
    for shard in np.array_split(np.random.default_rng(42).permutation(512), 4):
        labels[shard[:15]] = 0
    monkeypatch.setattr(p, "y", labels)

    def selection(self, **kwargs):
        plan = {}
        for i in (0, 1):
            available = kwargs["candidate_clients"][i]["client_tasks_per_class_train"]
            assert available["0"] == 15
            plan[i] = {
                "client_num_samples_scheduled": 16,
                "client_num_samples_per_class_scheduled": "0=16",
            }
        return plan

    monkeypatch.setattr(p.Oort, "run_client_selection_procedure", selection)
    with pytest.raises(ValueError, match="Cuotas de Oort"):
        p.run("Oort", "IID")
