"""Re-evaluate selected checkpoints and cross-check cached held-out queries.

Run after train.py has produced results/checkpoints.json. A separate NumPy
calculation collapses Q,K into one bilinear form and reconstructs the second
head by reindexing the score matrix. No neural-network code is reused there.
"""
import os

for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

import argparse
from itertools import product
import json
from pathlib import Path

import numpy as np
import torch

from evaluate import STEPS, queries, reference, predict
from frontend import RawFrontend
from model import CKDTransformer, prepare
from systems import DIMS, FAMILIES, SEEDS, SIZE, T, fresh, generate

COUNT = 4
LENGTHS = (2, 10, T)
ATOL = 1.e-10


def compare(errors, key, a, b):
    a, b = np.asarray(a), np.asarray(b)
    if a.shape != b.shape:
        raise AssertionError(f"{key}: {a.shape} vs {b.shape}")
    diff = float(np.abs(a - b).max())
    if not np.isfinite(diff) or diff > ATOL:
        raise AssertionError(f"{key}: max absolute error {diff:.6g}")
    errors[key] = max(errors.get(key, 0.), diff)


def histories(x):
    return np.concatenate((x[:, 1:], x[:, :-1]), axis=-1)


def direct(w, y, params, depth):
    """Independent float64 recurrence. y includes only the T-1 observed labels."""
    b, length, width = w.shape
    assert y.shape == (b, length-1, width//2)
    Q, K = np.asarray(params["Q"]), np.asarray(params["K"])
    a, c = params["gains"]
    score = (np.concatenate((w, np.ones((b, length, 1))), axis=-1)
             @ (Q @ K.T)
             @ np.concatenate((w, -(w*w).sum(-1, keepdims=True)), axis=-1).transpose(0, 2, 1))
    # The new leading score is exactly zero for the label head's dummy key.
    old = np.pad(score[:, :, :-1], ((0, 0), (0, 0), (1, 0)))

    def causal(logits):
        logits = np.where(np.tri(length, dtype=bool), logits, -np.inf)
        mass = np.exp(logits-logits.max(axis=2, keepdims=True))
        return mass/mass.sum(axis=2, keepdims=True)

    correction = causal(score)
    truth = c * (causal(old)[:, :, 1:] @ y)
    v = np.zeros_like(truth)
    trace = [v]
    for _ in range(depth):
        v = v - a * (correction @ v) + truth
        trace.append(v)
    return np.stack(trace)


def fixed_point(w, y, errors):
    """Compare a dense triangular solve with a sequential kernel predictor."""
    gram = w @ w.transpose(0, 2, 1)
    mass = np.tril(np.exp(gram - np.diagonal(gram, axis1=1, axis2=2)[:, None, :]))
    rhs = np.tril(mass, -1)[:, :, :-1] @ y
    solution = np.linalg.solve(mass, rhs)
    compare(errors, "fixed_residual", mass @ solution, rhs)
    # Normalize each row by its self kernel in the online coefficient update.
    # The physical predictions use the raw (unnormalized) kernel.
    coefficients = np.zeros_like(y)
    prediction = np.zeros_like(solution)
    for t in range(w.shape[1]):
        similarities = np.exp((w[:, :t] * w[:, t:t+1]).sum(-1))
        prediction[:, t] = (similarities[:, :, None]*coefficients[:, :t]).sum(1)
        if t < y.shape[1]:
            coefficients[:, t] = ((y[:, t] - prediction[:, t])
                                  / np.exp((w[:, t]**2).sum(-1, keepdims=True)))
    compare(errors, "fixed_vs_online", solution, prediction)
    return solution


def validation(cell, errors):
    """Verify the checkpoint's selection on the entire validation panel."""
    f, d, s = cell["family"], cell["d"], cell["seed"]
    losses = np.array([entry[2] for entry in cell["history"]])
    if cell["best_epoch"] != int(np.argmin(losses)) or cell["best_val"] != losses.min():
        raise AssertionError("Selected epoch or loss does not match validation history")
    net = CKDTransformer(d).float().eval()
    net.load_state_dict({k: torch.tensor(v, dtype=torch.float32)
                         for k, v in cell["params"].items()})
    x, _, L = generate(f, d, s, "val")
    total = 0.
    for batch in torch.as_tensor(x, dtype=torch.float32).split(64):
        fields = prepare(batch[:, :T+1], torch.as_tensor(L, dtype=torch.float32))
        delta = net(fields)[:, 1:] - batch[:, 3:]
        total += delta.double().square().sum().item()
    compare(errors, "best_validation_mse", total/(SIZE["val"]*d*(T-1)), cell["best_val"])


@torch.no_grad()
def check(cell):
    errors = {}
    family, d, seed = cell["family"], cell["d"], cell["seed"]
    validation(cell, errors)
    x, B, L = generate(family, d, seed, "test")
    x, B = x[:COUNT], B[:COUNT]
    z = histories(x[:, :T+1])
    compare(errors, "physical_recurrence", z @ B.transpose(0, 2, 1), x[:, 2:])
    w = z @ L.T
    raw = RawFrontend(d, cap=T).double()
    coeff = torch.from_numpy(L)
    obs = torch.from_numpy(x[:, :T+1])
    fields = prepare(obs, coeff)
    idx = torch.tensor(LENGTHS, dtype=torch.long) - 1
    models = {"init": CKDTransformer(d).double().eval(),
              "tuned": CKDTransformer(d).double().eval()}
    models["tuned"].load_state_dict({k: torch.tensor(v, dtype=torch.float64)
                                     for k, v in cell["params"].items()})
    trace = {name: net(fields, trace=True) for name, net in models.items()}
    changed = obs.clone()
    changed[:, 51:] *= -3.
    for name, net in models.items():
        changed_trace = net(raw(changed, coeff), trace=True)
        compare(errors, "prefix_causality", changed_trace[:, :, :50], trace[name][:, :, :50])

    fixed, residual = reference(fields)
    cached_idx = [STEPS.index(t) for t in LENGTHS]
    for kind, queries_w, targets in queries(family, d, seed, B, L, x):
        new_w = torch.from_numpy(queries_w[:, cached_idx])
        cached = {name: predict(net, fields, trace[name], idx, new_w)
                  for name, net in models.items()}
        kernel = (new_w @ fields[0].mT - fields[1].mT).exp()
        kernel.masked_fill_(torch.arange(T)[None, :] >= idx[:, None], 0.)
        cached_fixed = kernel @ residual
        for j, t in enumerate(LENGTHS):
            new = queries_w[:, cached_idx[j]]
            if kind in ("continuation", "negated"):
                compare(errors, "observed_query", new,
                        (1 if kind == "continuation" else -1)*w[:, t-1])
            elif kind in ("matched", "unit"):
                direction, _ = fresh(family, d, seed, t, np.ones(COUNT), B, L)
                if kind == "matched":
                    direction *= np.linalg.norm(w[:, t-1], axis=1, keepdims=True)
                compare(errors, "fresh_direction", new, direction)
            else:
                raise ValueError(f"Unexpected query {kind}")
            unwhitened = np.linalg.solve(L, new.T).T
            compare(errors, "query_target", np.einsum("nij,nj->ni", B, unwhitened),
                    targets[:, cached_idx[j]])
            ext = None if kind == "continuation" else torch.from_numpy(unwhitened)
            front = raw(obs[:, :t+1], coeff, ext)
            for a, b in zip(front, prepare(obs[:, :t+1], coeff, ext)):
                compare(errors, "raw_vs_shortcut_fields", a, b)
            compare(errors, "last_label", front[-1][:, -1], x[:, t])
            wq = w[:, :t].copy()
            wq[:, -1] = new
            y = x[:, 2:t+1]
            solution = fixed_point(wq, y, errors)
            compare(errors, "cached_fixed", cached_fixed[:, j], solution[:, -1])
            if kind == "continuation":
                compare(errors, "torch_fixed", fixed[:, :t], solution)
            for name, net in models.items():
                result = net(front, trace=True)
                params = {k: v.numpy() for k, v in net.state_dict().items()}
                ref = direct(wq, y, params, net.depth)
                compare(errors, name+"_numpy_trace", result, ref)
                compare(errors, "query_preserves_history", result[:, :, :-1],
                        trace[name][:, :, :t-1])
                compare(errors, name+"_cached_"+kind, cached[name][:, j], ref[-1, :, -1])
    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("results"))
    args = parser.parse_args()
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    panel = json.loads((args.output / "checkpoints.json").read_text(encoding="utf-8"))
    cells = panel["cells"]
    labels = [(c["family"], c["d"], c["seed"]) for c in cells]
    if len(set(labels)) != len(labels) or set(labels) != set(product(FAMILIES, DIMS, SEEDS)):
        raise AssertionError("Missing, duplicated or unexpected checkpoints")
    maxima = {}
    for cell in cells:
        for key, value in check(cell).items():
            maxima[key] = max(maxima.get(key, 0.), value)
    result = dict(
        checkpoints=len(cells), total_validation_sequences=len(cells)*SIZE["val"],
        first_n_test=COUNT, total_test_sequences_checked=len(cells)*COUNT,
        lengths=LENGTHS, queries=["continuation", "negated", "matched", "unit"],
        dtype="float64 except original float32 validation",
        scope="Init and selected six-layer traces. Independent NumPy bilinear scores "
              "and raw kernel reference on test subsamples. All selected validation "
              "panels re-evaluated. System generators shared with training.",
        numpy=np.__version__, torch=str(torch.__version__),
        tolerance=ATOL, max_absolute_errors=maxima,
    )
    text = json.dumps(result, indent=2, allow_nan=False) + "\n"
    (args.output / "audit.json").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
