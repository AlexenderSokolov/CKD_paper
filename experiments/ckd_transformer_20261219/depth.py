"""Finite-depth diagnostics for untrained two-head attention. Run python depth.py."""
import os

for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

import csv
import json
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np

from systems import DIMS, FAMILIES, T, generate


COUNT = 32
DEPTHS = (1, 2, 4, 6, 8, 16, 32, 48, 64, 80, 96, 98, 99, 100, 128, 256, 512, 1024)
OUT = Path(__file__).resolve().parent / "results"


def fixed_point(w, labels):
    """Forward substitution with an exactly unit diagonal and no future y."""
    gram = w @ w.swapaxes(1, 2)
    q = np.exp(gram - gram.diagonal(axis1=1, axis2=2)[:, None, :])
    v = np.zeros((*w.shape[:2], labels.shape[-1]))
    for t in range(1, T):
        v[:, t] = np.einsum("bs,bsd->bd", q[:, t, :t], labels[:, :t] - v[:, :t])
    return v


def two_heads(w, labels, method):
    """Independent causal masks and row normalization, including the dummy key."""
    query = np.concatenate([w, np.ones((*w.shape[:2], 1))], axis=2)
    key = np.concatenate([w, -(w * w).sum(2, keepdims=True)], axis=2)
    shift = ((0, 0), (1, 0), (0, 0))

    def weights(k):
        logits = query @ k.swapaxes(1, 2)
        i, j = np.triu_indices(T, 1)
        logits[:, i, j] = -np.inf
        if method == "source":
            return np.exp(logits)
        a = np.exp(logits - logits.max(axis=2, keepdims=True))
        return a / a.sum(axis=2, keepdims=True)

    return weights(key), weights(np.pad(key[:, :-1], shift)) @ np.pad(labels, shift)


def decimal_reference(x, L):
    """Recompute w and triangular source updates from the same binary64 inputs."""
    with localcontext() as ctx:
        ctx.prec = 80

        def convert(values):
            return [Decimal.from_float(float(z)) for z in values]

        mat = [convert(row) for row in L]
        z = [convert(np.r_[x[t], x[t - 1]]) for t in range(1, T + 1)]
        w = [[sum(a*b for a, b in zip(r, row)) for row in mat] for r in z]
        y = convert(x[2:T+1, 0])
        q = [[sum((a-b)*b for a, b in zip(v, u)).exp() for u in w[:t]]
             for t, v in enumerate(w)]

        def solve_row(row, v):
            return sum((k*(target - value) for k, target, value in zip(row, y, v)),
                       Decimal(0))

        exact = []
        for row in q:
            exact.append(solve_row(row, exact))
        v = [Decimal(0)] * T
        b = [solve_row(row, v) for row in q]
        path = []
        for _ in range(T - 1):
            # Explicit residual, keeping the diagonal contribution separate here.
            v = [v[t] + (b[t] - (sum(k*u for k, u in zip(row, v)) + v[t]))
                 for t, row in enumerate(q)]
            path.append(float(v[-1]))
        gap = max(abs(a-b) for a, b in zip(v, exact))
        if gap > Decimal("1e-42"):
            raise AssertionError("80-digit residual differs from substitution")
    return np.array(path), float(gap)


def cell(family, d):
    x, _, L = generate(family, d, 0, "test")
    x = np.asarray(x[:COUNT, :T+1], dtype=np.float64)
    w = np.concatenate([x[:, 1:], x[:, :-1]], axis=2) @ L.T
    labels = x[:, 2:]
    assert x.shape == (COUNT, T + 1, d)
    ref = fixed_point(w, labels)
    rows, audit = [], dict(family=family, d=d)
    for method in ("source", "softmax", "source_rearranged"):
        A, b = two_heads(w, labels, "softmax" if method == "softmax" else "source")
        rearranged = method == "source_rearranged"
        if rearranged:
            # Algebraic control: only for unit step and source with self-weight 1.
            A = np.tril(A, k=-1)
        residual = float(np.max(np.abs(A @ ref - b + (ref if rearranged else 0))))
        if residual > 1e-10:
            raise AssertionError(f"{method} substitution residual {residual}")
        v = np.zeros_like(ref)
        path = []
        peak, peak_layer = 0., 0
        for depth in range(1, max(DEPTHS)+1):
            # Two-head residual block versus analytical elimination of the diagonal.
            if rearranged:
                v = b - A @ v
            else:
                v += b - A @ v
            if depth < T:
                path.append(v[0, -1, 0])
            size = float(np.max(np.abs(v)))
            if not np.isfinite(size):
                raise FloatingPointError(f"{family} d={d} {method} L={depth}")
            if size > peak:
                peak, peak_layer = size, depth
            if depth == T - 1 and rearranged:
                gap = float(np.max(np.abs(v-ref)))
                if gap > 1e-10:
                    raise AssertionError("Diagonal-eliminated source did not terminate")
                audit["rearranged_max_abs_all_slots_at_99"] = gap
            if depth in DEPTHS:
                error = v[:, -1] - ref[:, -1]
                rows.append(dict(family=family, d=d, depth=depth, method=method,
                                 mse=float(np.mean(error**2)),
                                 max_abs_error=float(np.max(np.abs(error))),
                                 max_abs_slot=size, n_test=COUNT))
        audit[method] = dict(peak_all_slots=peak, peak_layer=peak_layer,
                             fixed_point_residual=residual)
        if method == "source" and d == 2:
            high, hp_gap = decimal_reference(x[0], L)
            peak_i = int(np.argmax(np.abs(high)))
            audit["decimal80"] = dict(
                gap_to_decimal_substitution=hp_gap, peak_layer=peak_i+1, peak_abs=float(abs(high[peak_i])),
                max_gap_div_peak=float(np.max(abs(high-path))/abs(high[peak_i])),
                final_source_99=float(high[-1]), fp64_source_99=float(path[-1]),
                fp64_substitution=float(ref[0, -1, 0]),
                endpoint_gap=float(abs(high[-1]-path[-1])))
    return rows, audit


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows, audit = [], []
    for family in FAMILIES:
        for d in DIMS:
            data, check = cell(family, d)
            rows.extend(data)
            audit.append(check)
    with (OUT / "depth.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    record = dict(T=T, seed=0, first_n_test=COUNT, unit_step=True,
                  metric="FP64 mean over systems and physical coordinates of "
                         "squared final-slot error vs independent substitution",
                  numpy=np.__version__,
                  source="v += b - A @ v",
                  source_rearranged="v = b - strictLower(A) @ v",
                  check="Decimal precision 80, d=2, test index 0, final slot, "
                        "coordinate 0. First 99 steps only. Decimal values are "
                        "rounded to binary64 for reporting. No interval guarantees.",
                  cells=audit)
    (OUT / "depth_check.json").write_text(json.dumps(record, indent=2)+"\n",
                                          encoding="utf-8")


if __name__ == "__main__":
    main()
