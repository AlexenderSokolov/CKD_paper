"""Run both predeclared panels exactly once with frozen models and CKD parameters."""
from pathlib import Path
from types import FunctionType
import hashlib
import importlib.util
import json
import os
import sys
import time
import numpy as np
import torch
from probe import predict

HERE = Path(__file__).resolve().parent
WORK = HERE.parents[1]
OLD = HERE.parent / "ckd_ordinary_results_review_2026_12_05/extracted"
MAT = OLD / "research_materials/ckd_ordinary_local_20261205"
OUT = HERE / "results"
PLAN = WORK / "reports/CKD_Closeout_Plan_2026-12-05.md"
os.environ.setdefault("CKD_INPUTS", str(HERE.parent / "ckd_mechanism_results_review_2026_12_05/inputs"))

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def sha_array(x):
    return hashlib.sha256(np.ascontiguousarray(x).tobytes()).hexdigest()

def dump(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False)+"\n")

def load_legacy():
    spec = importlib.util.spec_from_file_location("ordinary_archive_run", OLD / "experiments/ckd_ordinary_local_20261205/run.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module

def maxabs(x):
    return float(np.max(np.abs(x)))

def new_panel(legacy, protocol):
    channels = {"closeout": (protocol["channels"]["Q"], protocol["channels"]["initial"], protocol["systems"])}
    build = FunctionType(legacy.panel.__code__, {**vars(legacy), "CHANNELS": channels}, argdefs=legacy.panel.__defaults__)
    panel = build("closeout")
    x = panel["states"]
    observed = legacy.build_quartets(x)
    shape = (2, 5, *observed.shape[:4], 4)
    network = np.empty(shape)
    for mi, model in enumerate(protocol["models"]):
        for si, seed in enumerate(protocol["seeds"]):
            handle = legacy.adapter.load_frozen(legacy.ASSETS, "T_CONST", model, seed, "cpu")
            network[mi, si] = legacy.evaluate_quartets(observed, handle)
    return dict(Q=panel["Q"], initials=panel["directions"], observed=observed,
                legal_truth=x[:, :, 33].reshape(len(x), 4, 2, 4), N=network,
                linear=legacy.reference(panel, observed))

def compare(data, params, protocol, archived_fit=None):
    flat = data["observed"].reshape(-1, 33, 4)
    shape = data["N"].shape
    data["source"] = np.empty(shape)
    data["row_raw"] = np.empty(shape)
    data["self_source"] = np.empty(shape[:-1])
    data["self_row_raw"] = np.empty(shape[:-1])
    checks = {}
    for mi, model in enumerate(protocol["models"]):
        for si, seed in enumerate(protocol["seeds"]):
            row = params[model, seed]
            beta, eta = float(row["beta"]), float(row["eta"])
            ys, ws = predict(flat, beta, eta, "source")
            yr, wr = predict(flat, beta, eta, "raw")
            native_shape = shape[2:]
            data["source"][mi, si] = ys[:, -1].reshape(native_shape)
            data["row_raw"][mi, si] = yr[:, -1].reshape(native_shape)
            data["self_source"][mi, si] = ws[:, -1, -1].reshape(native_shape[:-1])
            data["self_row_raw"][mi, si] = wr[:, -1, -1].reshape(native_shape[:-1])
            a, b = ws[:, -1, -1], wr[:, -1, -1]
            energy = np.sum(flat[:, -1]**2+flat[:, -2]**2+.8*flat[:, -1]*flat[:, -2], axis=-1)
            odds = (b/(1-b))/(a/(1-a))
            checks[f"{model}:{seed}"] = dict(
                history_state_maxabs=maxabs(ys[:, :-1]-yr[:, :-1]),
                history_weights_maxabs=maxabs(ws[:, :-1]-wr[:, :-1]),
                conditional_weights_maxabs=maxabs(ws[:, -1, :-1]/(1-a[:, None])-wr[:, -1, :-1]/(1-b[:, None])),
                odds_mixed_error=maxabs((odds-np.exp(beta*(energy-1)))/(1+np.exp(beta*(energy-1)))))
    delta = data["row_raw"]-data["source"]
    diag = np.arange(2)
    h = (delta[..., 1, 0, :]+delta[..., 1, 1, :]-delta[..., 0, 0, :]-delta[..., 0, 1, :])/2
    p = (delta[..., 0, 1, :]+delta[..., 1, 1, :]-delta[..., 0, 0, :]-delta[..., 1, 0, :])/2
    checks["legal_endpoint_maxabs"] = maxabs(delta[..., diag, diag, :])
    checks["delta_H_plus_P_maxabs"] = maxabs(h+p)
    checks["linear_truth_maxabs"] = maxabs(data["linear"][:, :, diag, diag]-data["legal_truth"])
    if archived_fit is not None:
        checks["archived_source_reproduction_maxabs"] = maxabs(data["source"]-archived_fit)
    values = [v for x in checks.values() for v in (x.values() if isinstance(x, dict) else [x])]
    assert max(values) < 1e-10, checks
    data["models"] = np.array(protocol["models"])
    data["seeds"] = np.array(protocol["seeds"])
    return checks

def main():
    start = time.monotonic()
    OUT.mkdir(exist_ok=True)
    if any(OUT.glob("*_endpoints.npz")) or (HERE/"execution_lock.json").exists():
        raise FileExistsError("This fixed experiment has already started; use archived outputs.")
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    legacy = load_legacy()
    protocol = json.loads((HERE/"protocol.json").read_text())
    assert protocol["plan_sha256"] == sha(PLAN)
    assert protocol["old_endpoints_sha256"] == sha(MAT/"endpoints.npz")
    assert protocol["params_sha256"] == sha(OLD/"research_materials/ckd_mechanism_fit_20261205/fitted_params.csv")
    before, params = legacy.prior_parameters()
    locked_files = [HERE/name for name in ("probe.py", "test_probe.py", "run_closeout.py", "summarize.py", "protocol.json")]
    lock = dict(protocol=protocol, files={p.name:sha(p) for p in locked_files}, weights=before,
                archived_source=legacy.frozen_inputs(), original_plan_sha256=sha(PLAN))
    dump(HERE/"execution_lock.json", lock)
    with np.load(MAT/"endpoints.npz", allow_pickle=False) as z:
        previous = dict(z)
    old = {k:previous[k] for k in ("Q", "initials", "observed", "legal_truth", "N", "linear")}
    checks = {"old":compare(old, params, protocol, previous["fit"])}
    np.savez_compressed(OUT/"old_endpoints.npz", **old)
    new = new_panel(legacy, protocol)
    sets = {"previous_fit":legacy.previous_panel("fit")["Q"],
            "previous_confirmation":legacy.previous_panel("confirm")["Q"],
            "ordinary_development":legacy.panel("dev")["Q"], "ordinary_confirmation":old["Q"]}
    source_data, _ = legacy.adapter.source_modules(legacy.ASSETS)
    for split in ("train", "validation", "test", "pilot_train", "pilot_validation"):
        sets[f"original_{split}"] = source_data.make_dataset(split, "T_CONST", nd=1, conditions=[(1., 1.)])["Q"]
    new_hashes = {sha_array(q) for q in new["Q"]}
    assert len(new_hashes) == 32
    overlap = {k:len(new_hashes & {sha_array(q) for q in qs}) for k, qs in sets.items()}
    assert not any(overlap.values()), overlap
    checks["new"] = compare(new, params, protocol)
    np.savez_compressed(OUT/"new_endpoints.npz", **new)
    assert before == legacy.weight_hashes()
    assert all(sha(HERE/k)==v for k, v in lock["files"].items())
    assert lock["archived_source"] == legacy.frozen_inputs()
    checks.update(Q_overlap=overlap, old_network_endpoints_reused=5120, new_network_endpoints=5120,
        checkpoints=10, frozen_weights_verified=len(before), protocol_sha256=sha(HERE/"protocol.json"),
        new_Q_sha256=sha_array(new["Q"]), new_observed_sha256=sha_array(new["observed"]),
        seconds=time.monotonic()-start,
        outputs={p.name:sha(p) for p in sorted(OUT.glob("*_endpoints.npz"))})
    dump(OUT/"checks.json", checks)
    with (HERE/"progress.md").open("a") as f:
        f.write("Task 1 complete: five scientific contracts failed before implementation, then passed; protocol and source hashes sealed.\nTask 2 raw run complete: both panels computed unconditionally, all hashes and exact invariants passed.\n")
    print(json.dumps({k:v for k,v in checks.items() if k not in ("old", "new")},ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
