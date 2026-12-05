"""Paths, frozen source access and reproducible file identities."""
import csv
from hashlib import file_digest, sha256
import importlib.util
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
INPUTS = Path(os.environ.get("CKD_INPUTS", ROOT / "inputs")).resolve()
OUT = Path(os.environ.get("CKD_OUTPUT", ROOT / "research_materials/ckd_mechanism_fit_20261205")).resolve()
PILOT = INPUTS / ("CKD_Focused_Pilot_2026-12-05/" * 2) / "research_notes/ckd_focused_pilot_2026_12_05"
ASSETS = INPUTS / ("CKD_Next_Work_Package_2026-11-30/" * 2) / "materials/experiment_baseline"
SOURCE = ASSETS / "experiments/route_a_local"
ADAPTER = PILOT.parent / "ckd_next_results_review_2026_11_30/extracted/experiments/ckd_next_work_20261130"
METHODS = ("transformer_raw", "transformer_pair", "tied_exact")
SEEDS = tuple(range(2001, 2006))

sys.path.insert(0, str(ADAPTER))
import frozen_adapter as adapter
import second_lag as lag
adapter.assets = ASSETS


def load_refs():
    spec = importlib.util.spec_from_file_location("archive_refs", SOURCE / "train_refs.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha_file(path):
    with Path(path).open("rb") as handle:
        return file_digest(handle, "sha256").hexdigest()


def sha_array(a):
    return sha256(a.tobytes(order="C")).hexdigest()


def dump_json(path, value):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    tmp.replace(path)


def write_csv(path, rows):
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def weight_hashes():
    release = adapter.release_root(ASSETS)
    rows = adapter.weight_index(ASSETS)
    if len(rows) != 70:
        raise ValueError(f"Expected 70 archived weights, got {len(rows)}")
    result = {}
    for row in rows.values():
        path = row["file"]
        actual = sha_file(release / path)
        if actual != row["weights_sha256"]:
            raise ValueError(f"Weight hash mismatch: {path}")
        result[path] = actual
    return result


def source_hashes():
    files = [*HERE.glob("*.py"), *HERE.glob("tests/*.py"),
             *(SOURCE / f"train_{name}.py" for name in ("data", "refs", "models")),
             *(ADAPTER / name for name in ("frozen_adapter.py", "second_lag.py")),
             PILOT / "experiments/e2_lag.py"]
    return {str(p.relative_to(HERE)) if p.is_relative_to(HERE) else "archive:" + p.name: sha_file(p)
            for p in sorted(files)}


def runtime():
    import torch
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    OUT.mkdir(parents=True, exist_ok=True)
