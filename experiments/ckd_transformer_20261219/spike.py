"""Post hoc check of the randomized-roots prefix-50 fixed-point spike."""
import csv
import json
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np
from systems import generate

OUT = Path(__file__).resolve().parent / "results"


def high_precision(w, y):
    # Reuse the binary64 feature fields and labels. Recompute all kernel
    # evaluations and forward substitutions with 80 decimal digits.
    with localcontext() as ctx:
        ctx.prec = 80
        W, Y = [[[Decimal.from_float(float(a)) for a in row] for row in arr]
                for arr in (w, y)]
        v = []
        for i, u in enumerate(W):
            q = [sum((a-b)*b for a, b in zip(u, z)).exp() for z in W[:i]]
            v.append([sum((k*(Y[j][r]-v[j][r]) for j, k in enumerate(q)), Decimal(0))
                      for r in range(len(Y[0]))])
        return sum((a-b)**2 for a, b in zip(v[-1], Y[-1])) / len(Y[-1])


def main():
    family, d, seed, t = "random_roots", 2, 0, 50
    x, _, L = generate(family, d, seed, "test")
    w = np.concatenate((x[:, 1:t+1], x[:, :t]), axis=-1) @ L.T
    y = x[:, 2:t+2]
    v = np.zeros_like(y)
    for i in range(1, t):
        k = np.exp((w[:, :i] * (w[:, i:i+1]-w[:, :i])).sum(-1))
        v[:, i] = (k[:, :, None] * (y[:, :i]-v[:, :i])).sum(1)
    mse = np.mean((v[:, -1]-y[:, -1])**2, axis=1)
    j = int(mse.argmax())
    hp = high_precision(w[j], y[j])
    with (OUT / "metrics.csv").open(encoding="utf-8", newline="") as f:
        saved, = [float(r["fixed"]) for r in csv.DictReader(f)
                  if (r["family"], int(r["d"]), int(r["seed"]), int(r["t"]), r["query"])
                  == (family, d, seed, t, "continuation")]
    np.testing.assert_allclose([mse.mean(), mse[j]], [saved, float(hp)], rtol=1e-10)
    norm2 = float(w[j, -1] @ w[j, -1])
    result = dict(family=family, d=d, seed=seed, t=t, n_test=len(mse),
                  query="continuation", model="fixed", mean_mse=float(mse.mean()),
                  saved_mean_mse=saved, max_index_zero_based=j, max_mse=float(mse[j]),
                  max_share=float(mse[j]/mse.sum()), mean_other_818=float(np.delete(mse, j).mean()),
                  max_mse_decimal80=str(hp), abs_gap=float(abs(Decimal.from_float(float(mse[j]))-hp)),
                  max_case_prediction=v[j, -1].tolist(), max_case_target=y[j, -1].tolist(),
                  max_case_whitened_radius=norm2**0.5, max_case_self_kernel=float(np.exp(norm2)),
                  test_mse_by_zero_based_index=mse.tolist())
    (OUT / "spike.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
