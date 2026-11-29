"""Summarize clean test lengths directly from the frozen evaluation's metrics.csv."""
import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parent
lengths = (16, 32, 64, 128)
methods = {
    "transformer_raw": "Transformer, raw states",
    "transformer_prepared": "Transformer, prepared inputs",
    "tied_exact": "Tied model, CKD initialization",
    "source_fixedpoint_b1": "CKD fixed point (beta=1)",
    "krr": "Kernel ridge regression",
}
groups = defaultdict(list)
with (ROOT.parent / "results/metrics.csv").open(encoding="utf8", newline="") as stream:
    for r in csv.DictReader(stream):
        if (r["panel"], r["target"], r["window"], r["condition"]) == ("test", "truth", "tail8", "all"):
            if r["method"] in methods:
                groups[r["arm"], r["method"], int(r["T"])].append(r)

fig, axes = plt.subplots(1, 2, figsize=(10, 4.9), sharey=True)
with (ROOT / "length_generalization.csv").open("w", encoding="utf8", newline="") as stream:
    writer = csv.writer(stream)
    writer.writerow(["arm", "method", "T", "runs", "nmse", "energy_weighted_nmse", "mean_run_rmse"])
    for ax, arm, title in zip(axes, ("T_CONST", "T_VAR"), ("Conserved energy", "Variable energy")):
        for method, label in methods.items():
            values = []
            for t in lengths:
                rows = groups[arm, method, t]
                expected = {"reference"} if method in ("krr", "source_fixedpoint_b1") else {str(i) for i in range(2001, 2006)}
                if len(rows) != len(expected) or {r["optimizer_seed"] for r in rows} != expected:
                    raise ValueError(f"Incomplete seeds for {arm}/{method}/T={t}")
                scores = [mean(float(r[k]) for r in rows) for k in ("nmse", "energy_weighted_nmse", "rmse")]
                writer.writerow([arm, method, t, len(rows), *scores])
                values.append(scores[0])
            ax.plot(range(4), values, marker="o", label=label)
        ax.axvspan(2.5, 3.2, color="0.93", zorder=0)
        ax.set(title=title, xlabel="Context length", xticks=range(4), xticklabels=lengths, xlim=(-.2, 3.2))
        ax.set_yscale("log")
        ax.grid(axis="y", linewidth=.5, alpha=.4)
axes[0].set_ylabel("Tail-8 NMSE (log scale, lower is better)")
fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=3, frameon=False, fontsize=9)
fig.suptitle("Prediction on held-out systems at trained and extrapolated lengths")
fig.tight_layout(rect=(0, .13, 1, .96))
fig.savefig(ROOT / "length_generalization.png", dpi=160)
