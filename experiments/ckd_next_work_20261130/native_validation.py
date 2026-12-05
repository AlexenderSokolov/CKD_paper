"""N0 identity, archived replay, tensor parity and causality tests."""
from __future__ import annotations

import csv
import json
import os
import platform
import re
import subprocess
import sys
from pathlib import Path

import mpmath
import numpy as np
import torch

from frozen_adapter import (
    baseline_root, load_frozen, predict_native, predict_prepared,
    prepare_features, release_root, sha_file, source_modules, weight_index,
)


def _digest_panel(module, panel):
    return {key: {"sha256": module.digest_array(array), "shape": list(array.shape)}
            for key, array in panel.items()}


def _sealed_confirmation(data, specification):
    q_values, directions = [], []
    for qid in range(specification["systems"]):
        q_rng, direction_rng = [np.random.default_rng(np.random.SeedSequence(
            [specification["master"], specification[domain], qid]
        )) for domain in ("Q_domain", "initial_direction_domain")]
        orth, upper = np.linalg.qr(q_rng.standard_normal((4, 4)))
        q_values.append(orth * np.where(np.diag(upper) < 0, -1., 1.))
        b = direction_rng.standard_normal((specification["directions_each"], 8))
        b /= np.linalg.norm(b, axis=1, keepdims=True)
        high = (b[:, :4] + b[:, 4:]) / (2 * np.sqrt(1 + data.TAU))
        low = (b[:, :4] - b[:, 4:]) / (2 * np.sqrt(1 - data.TAU))
        directions.append(np.concatenate((high + low, high - low), axis=1))
    return {**specification, "Q_sha256": data.digest_array(np.array(q_values)),
            "directions_sha256": data.digest_array(np.array(directions)),
            "evaluated": False}


def _replay(assets_root, verification, method, systems, device):
    root = baseline_root(assets_root)
    command = ["python", "experiments/route_a_local/replay_frozen.py", "--arm", "T_VAR", "--method", method,
               "--seed", "2001", "--systems", str(systems), "--device", device]
    child_env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS":"1"}
    proc = subprocess.run([sys.executable, *command[1:]], cwd=root, env=child_env, text=True, capture_output=True)
    log_path = verification / f"n0_native_{method}.log"
    log_path.write_text(proc.stdout + proc.stderr, encoding="utf-8")
    value = re.search(r"NMSE=([0-9.e+-]+)", proc.stdout)
    archived = re.search(r"Archived=([0-9.e+-]+)", proc.stdout)
    return {"command": " ".join(command), "data_arm": "T_VAR", "method": method, "train_seed": 2001,
            "systems": systems, "directions_per_system": 8, "conditions": 9,
            "scored_trajectories": systems * 8 * 9,
            "tail8_nmse": float(value[1]) if value else None,
            "archived_nmse_display": float(archived[1]) if archived else None,
            "exit_code": proc.returncode, "atol": 1e-5, "rtol": 1e-4,
            "log": f"verification/{log_path.name}"}


def _adapter_check(handle, states, times, atol):
    observed = states[:, :33, :]
    native = predict_native(handle, observed)
    features = prepare_features(handle, observed)
    adapted = predict_prepared(handle, features, position_ids=np.arange(features.shape[1]))
    shift = int(handle.method == "transformer_raw")
    derived = adapted[:, shift:].cpu().numpy()
    errors = np.abs(derived - native.predictions)
    maximum = float(errors.max())
    failure = np.argwhere(errors > atol)
    diagnostics = {}
    for t in times:
        changed = states.copy()
        changed[:, t + 1:] += np.linspace(0.5, 1.5, changed.shape[1] - t - 1)[None, :, None]
        native_a = predict_native(handle, states).predictions[:, t - 1]
        native_b = predict_native(handle, changed).predictions[:, t - 1]
        a = predict_prepared(handle, prepare_features(handle, states))[:, t - 1 + shift].cpu().numpy()
        b = predict_prepared(handle, prepare_features(handle, changed))[:, t - 1 + shift].cpu().numpy()
        diagnostics[str(t)] = {
            "native": float(np.max(np.abs(native_a - native_b))),
            "adapter": float(np.max(np.abs(a - b))),
        }
    future_delta = max(p for v in diagnostics.values() for p in v.values())
    expected_time = np.arange(1, 33)
    time_ok = np.array_equal(native.physical_time, expected_time)
    finite = np.isfinite(native.predictions).all() and np.isfinite(derived).all()
    passed = maximum <= atol and future_delta <= atol and time_ok and bool(finite)
    return {"native_shape": list(native.predictions.shape), "time_ok": bool(time_ok),
            "physical_time": native.physical_time.tolist(), "trajectory_count": states.shape[0],
            "adapter_max_abs": maximum, "first_mismatch": failure[0].tolist() if len(failure) else None,
            "future_max_abs": future_delta, "future_by_t": diagnostics, "atol": atol,
            "status": "completed" if passed else "validation_failed"}


def run(config, assets_root, output_root):
    verification = output_root / "verification"
    verification.mkdir(parents=True, exist_ok=True)
    data, source = source_modules(assets_root)
    methods = (*source.NAMES, source.SMALL)
    arms = ("T_CONST", "T_VAR")
    seeds = tuple(config["train_seed_ids"])
    device = config["device"]
    smoke = config["mode"] == "smoke"
    all_expected = {(a, m, s) for a in arms for m in methods for s in seeds}
    index = weight_index(assets_root)
    if index.keys() != all_expected:
        raise ValueError(f"Frozen model coverage differs: {sorted(all_expected ^ index.keys())}")
    release = release_root(assets_root)
    weight_rows = []
    for key, row in sorted(index.items()):
        path = release / row["file"]
        weight_rows.append({**row, "present": path.is_file(),
                            "verified": path.is_file() and sha_file(path) == row["weights_sha256"]})
    if not all(row["verified"] for row in weight_rows):
        raise ValueError("At least one frozen weight has changed")

    all_cases = sorted(all_expected)
    if smoke:
        all_cases = [("T_VAR", m, 2001) for m in ("transformer_raw", "transformer_prepared", "tied_exact")]
    panels = {arm: data.make_dataset("test", arm, nq=8, nd=2) for arm in arms}
    reports = []
    for arm, method, seed in all_cases:
        handle = load_frozen(assets_root, arm, method, seed, device)
        chosen = panels[arm]["states"][:1, :, :, :37].reshape(-1, 37, 4)
        record = _adapter_check(handle, chosen, config["n0"]["future_test_times"], config["n0"]["adapter_atol"])
        reports.append({"arm": arm, "method": method, "seed": seed, "eval": handle.eval_state,
                        "dtype": str(handle.dtype), "device": str(handle.device),
                        "weight_sha256": handle.weight_sha256, "position_sha256": handle.position_sha256,
                        **record})

    replays = [_replay(assets_root, verification, name, 1 if smoke else config["n0"]["systems"], device)
               for name in ("transformer_raw", "transformer_prepared", "tied_exact")]
    with (release / "formal_seed_nmse.csv").open(newline="", encoding="utf-8") as stream:
        archived_scores = {(row["arm"], row["method"], int(row["seed"])): float(row["nmse"])
                           for row in csv.DictReader(stream)}
    for replay in replays:
        key = replay["data_arm"], replay["method"], replay["train_seed"]
        score = replay["tail8_nmse"]
        replay["archived_nmse_full_precision"] = archived_scores[key] if not smoke else None
        replay["abs_diff_from_display"] = abs(score - archived_scores[key]) if score is not None and not smoke else None

    report = {"weights": weight_rows, "adapter_checks": reports, "native_replays": replays,
              "frozen_baseline": config["frozen_baseline"], "assets_manifest_sha256":
              sha_file(baseline_root(assets_root) / "FROZEN_SOURCE_MANIFEST.json"),
              "test_panels": {k: _digest_panel(data, v) for k, v in panels.items()},
              "confirmation_panel": _sealed_confirmation(data, config["sealed_confirmation"]),
              "environment": {"python": platform.python_version(), "numpy": np.__version__,
                              "mpmath": mpmath.__version__, "torch": str(torch.__version__),
                              "device": device, "cuda_available": torch.cuda.is_available(),
                              "mps_available": torch.backends.mps.is_available(),
                              "torch_threads": torch.get_num_threads(), "cpu_count": os.cpu_count(),
                              "autocast": False, "allow_tf32": torch.backends.cuda.matmul.allow_tf32},
              "asset_scope": "70 post-training NPZ; initialized explicit_tied uses zero optimizer steps"}
    (output_root / "assets.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    failed = sum(r["status"] != "completed" for r in reports) + sum(r["exit_code"] != 0 for r in replays)
    planned = 70 + len(reports) + len(replays)
    return {"planned": planned, "completed": planned - failed, "failed": failed, "not_run": 0,
            "artifacts": ["assets.json", "verification/n0_native_*.log"],
            "reason": "native/adapter acceptance must pass before N4 and N5" if failed else ""}
