"""Post hoc identifiability check using the identical 99 labels and test queries."""
import csv
from pathlib import Path
import numpy as np
from systems import FAMILIES, DIMS, SEEDS, T, fresh, generate


def main():
    rows = []
    for family in FAMILIES:
        for d in DIMS:
            for seed in SEEDS:
                x, B, L = generate(family, d, seed, "test")
                z = np.concatenate((x[:, 1:-1], x[:, :-2]), -1)
                # Same prediction target and matched direction as evaluate.py.
                radius = np.linalg.norm(z[:, -1] @ L.T, axis=1)
                w, y = fresh(family, d, seed, T, radius, B, L)
                query = np.linalg.solve(L, w.T).T
                pred, ranks, conds = [], [], []
                for h, labels, q in zip(z[:, :-1], x[:, 2:-1], query):
                    coeff, _, rank, sv = np.linalg.lstsq(h, labels, rcond=None)
                    ranks.append(rank)
                    conds.append(sv[0]/sv[-1])
                    pred.append(q @ coeff)
                rows.append(dict(family=family, d=d, seed=seed, n_test=len(x),
                                 full_rank=int(np.sum(np.asarray(ranks) == 2*d)),
                                 min_rank=min(ranks), max_condition=max(conds),
                                 matched_mse=np.mean((np.array(pred)-y)**2)))
    folder = Path("results")
    folder.mkdir(exist_ok=True)
    with (folder / "linear_check.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    print("Full rank:", sum(r["full_rank"] for r in rows),
          "of", sum(r["n_test"] for r in rows),
          "Mean matched MSE:", np.mean([r["matched_mse"] for r in rows]))


if __name__ == "__main__":
    main()
