"""Blind materialization only. Public fingerprints carry no scores or targets."""
import hashlib
import json
import os
from pathlib import Path
import numpy as np
from train_data import make_dataset, MASTER, TAU


ROOT = Path(__file__).resolve().parents[2] / "runs" / "route_a" / "train_eval"
PROTOCOL = "protocol-v1-revised-20261128"


def sha(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def atomic_json(path, payload):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf8")
    os.replace(temp, path)


def save_npz(path, arrays):
    tmp = path.with_suffix(".tmp")
    with tmp.open("wb") as file:
        np.savez(file, **arrays)
    os.replace(tmp, path)


def seal(root=ROOT):
    path = root / "sealed"
    path.mkdir(parents=True, exist_ok=True)
    config = root / "sealed_hashes.json"
    if config.exists():
        manifest = json.loads(config.read_text(encoding="utf8"))
        for name, record in manifest["archives"].items():
            if sha(path / name) != record["sha256"]:
                raise ValueError("changed sealed archive " + name)
        return
    archives = {}
    for split,arm,conditions in [
        ("test","T_CONST",None), ("test","T_VAR",None), ("ood","T_VAR",[(.97,1.5)]),
        ("seen","T_CONST",None), ("seen","T_VAR",None),
    ]:
        data = make_dataset(split, arm, conditions=conditions)
        p = path / f"{split}_{arm}.npz"
        save_npz(p, data)
        archives[p.name] = dict(sha256=sha(p), shape=list(data["states"].shape))
    # Independent streams across mechanisms; same noise realization across sigma and methods.
    for channel,mode in enumerate(("process","observation")):
        rng = np.random.default_rng(np.random.SeedSequence([MASTER, 501, channel]))
        draws = rng.standard_normal((128,8,1,130,4))
        p = path / f"noise_{mode}.npz"
        save_npz(p, {"draw":draws})
        archives[p.name] = dict(sha256=sha(p), shape=list(draws.shape))
    atomic_json(config, dict(protocol=PROTOCOL, stage="sealed_pre_training", archives=archives))


def noisy(clean, Q, noise, mode, sigma):
    """Return observed trajectory, main noisy-label trajectory, alternate target array x2..x129."""
    if sigma < 0 or clean.shape != noise.shape:
        raise ValueError("invalid noise panel")
    if mode == "observation":
        observed = clean + sigma * noise
        return observed, observed[...,2:,:], clean[...,2:,:]
    if mode != "process":
        raise ValueError(mode)
    observed = clean.copy()
    means = np.empty_like(clean[...,2:,:])
    B1 = TAU * (Q - np.eye(Q.shape[-1]))
    for t in range(1,clean.shape[-2]-1):
        mean = (np.einsum("qij,qncj->qnci", B1, observed[...,t,:])
                + np.einsum("qij,qncj->qnci", Q, observed[...,t-1,:]))
        means[...,t-1,:] = mean
        observed[...,t+1,:] = mean + sigma * noise[...,t+1,:]
    return observed, observed[...,2:,:], means


if __name__ == "__main__":
    seal()
