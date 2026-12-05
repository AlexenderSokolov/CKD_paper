"""Deterministic physical trajectories. No dataset is materialized at import."""
from pathlib import Path
import hashlib
import os

import numpy as np


ROOT = Path(__file__).resolve().parents[2] / "runs" / "route_a" / "training"
TAU = 0.4
MASTER = 20261128
DOMAINS = {"train": 101, "validation": 102, "test": 103, "seen": 104,
           "pilot_train": 201, "pilot_validation": 202, "candidate_dev": 301, "ood": 401}
SIZES = {"train": 256, "validation": 64, "test": 128, "seen": 256,
         "pilot_train": 16, "pilot_validation": 4, "candidate_dev": 16, "ood": 128}


def generator(split, channel, index=0):
    return np.random.default_rng(np.random.SeedSequence([MASTER, DOMAINS[split], channel, index]))


def make_dataset(split, arm, nq=None, nd=None, conditions=None):
    """Rows have stable prefixes across reductions in Q and directions."""
    if arm not in ("T_CONST", "T_VAR"):
        raise ValueError(arm)
    nq = SIZES[split] if nq is None else nq
    if nd is None:
        nd = (32 if arm == "T_CONST" else 4) if split == "train" else (4 if split.startswith("pilot") else 8)
    if conditions is None:
        conditions = [(1., 1.)] if arm == "T_CONST" else [(a, u) for a in (.98, .995, 1.) for u in (.5, 1., 2.)]
    conditions = np.array(conditions, dtype=np.float64).reshape(-1, 2)
    qsplit = {"seen": "train", "ood": "test"}.get(split, split)
    Q = np.empty((nq, 4, 4))
    directions = np.empty((nq, nd, 8))
    for q in range(nq):
        orth, upper = np.linalg.qr(generator(qsplit, 1, q).standard_normal((4, 4)))
        Q[q] = orth * np.where(np.diag(upper) < 0, -1., 1.)
        b = generator(split, 2, q).standard_normal((nd, 8))
        b /= np.linalg.norm(b, axis=1, keepdims=True)
        high = (b[:, :4] + b[:, 4:]) / (2 * np.sqrt(1 + TAU))
        low = (b[:, :4] - b[:, 4:]) / (2 * np.sqrt(1 - TAU))
        directions[q] = np.concatenate((high + low, high - low), axis=-1)
    states = np.empty((nq, nd, len(conditions), 130, 4))
    for c, (a, u) in enumerate(conditions):
        x = states[:, :, c]
        x[:, :, 0] = u * directions[:, :, 4:]
        x[:, :, 1] = u * directions[:, :, :4]
        B1 = a * TAU * (Q - np.eye(4))
        B2 = a * a * Q
        for t in range(1, 129):
            x[:, :, t + 1] = (np.einsum("qij,qnj->qni", B1, x[:, :, t])
                               + np.einsum("qij,qnj->qni", B2, x[:, :, t - 1]))
    return dict(Q=Q, directions=directions, states=states, conditions=conditions)


def digest_array(array):
    return hashlib.sha256(np.ascontiguousarray(array).view(np.uint8)).hexdigest()


def cached_training_data(split, arm):
    if split not in ("train", "validation", "pilot_train", "pilot_validation"):
        raise ValueError("Training cache accepts only train, validation, and pilot streams")
    path = ROOT / "data" / f"{split}_{arm}.npz"
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        data = make_dataset(split, arm)
        tmp = path.with_suffix(f".{os.getpid()}.tmp")
        with tmp.open("wb") as stream:
            np.savez(stream, **data)
        os.replace(tmp, path)
    with np.load(path, allow_pickle=False) as data:
        return {name: data[name] for name in data.files}
