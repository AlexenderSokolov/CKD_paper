"""Plot only existing observations and deterministic new-bound evaluations."""
import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BASE = Path(__file__).resolve().parents[1]
SOURCE = BASE / "results/bounds_120.csv"
EXPECTED = "1fed6220a836fd7118da7f81b16055ddde60b08c4797b32f9d2369fb649d1eb5"


def main():
    digest = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    if digest != EXPECTED:
        raise RuntimeError("reviewed bound table changed")
    rows = sorted([r for r in csv.DictReader(SOURCE.open()) if r["b"] == "0.05"],
                  key=lambda r: int(r["H"]))
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False})
    fig, axes = plt.subplots(1, 2, figsize=(13.8, 5.8), gridspec_kw={"width_ratios": [1, 1.22]})
    positions = np.arange(3)
    series = [
        ("bounded_pair_bound", "Expected-risk bound: bounded MDS", "#a55a22", "s"),
        ("four_point_pair_bound", "Expected-risk bound: four-point law", "#1967a3", "D"),
        ("four_point_matrix_bound", "Expected-risk bound: fixed-Q matrix", "#598536", "^"),
        ("zero_expected_exact_moment", "Zero predictor: exact expected risk", "#9c477b", "v"),
    ]
    for key, label, color, marker in series:
        axes[0].plot(positions, [float(r[key]) for r in rows], marker=marker,
                     linewidth=1.6, color=color, label=label)
    axes[0].errorbar(positions, [float(r["empirical_clean"]) for r in rows],
                     yerr=[float(r["empirical_clean_se"]) for r in rows],
                     fmt="o", color="#1d242a", capsize=4, label="Frozen sample mean (+/- 1 SE)")
    axes[0].set_xticks(positions, [r["H"] for r in rows])
    axes[0].set_xlabel("Horizon H (three frozen settings)")
    axes[0].set_ylabel("Average clean squared prediction error")
    axes[0].set_title("A  Finite-horizon guarantees and observations", loc="left", pad=15)
    axes[0].set_ylim(0, 1.05)
    axes[0].grid(axis="y", alpha=.2)
    axes[0].legend(loc="upper right", fontsize=8.2, framealpha=.95)
    last = rows[-1]
    labels = ["Bounded MDS + shared geometry", "Four-point law + shared geometry",
              "Four-point law + fixed-Q matrix", "Observed path-certificate mean",
              "Frozen sample mean", "Zero predictor: exact expectation"]
    fields = ["bounded_pair_bound", "four_point_pair_bound", "four_point_matrix_bound",
              "path_certificate_empirical_mean", "empirical_clean", "zero_expected_exact_moment"]
    colors = ["#a55a22", "#1967a3", "#598536", "#91a3b0", "#1d242a", "#9c477b"]
    yy = np.arange(len(labels))
    values = [float(last[k]) for k in fields]
    axes[1].barh(yy, values, color=colors, height=.64)
    axes[1].set_yticks(yy, labels)
    axes[1].invert_yaxis()
    axes[1].set_xlim(0, .72)
    axes[1].set_xlabel("Average clean squared prediction error")
    axes[1].set_title("B  H = 128: three distinct reporting objects", loc="left", pad=15)
    for y, value in zip(yy, values):
        axes[1].text(value + .009, y, f"{value:.6f}", va="center", fontsize=9)
    axes[1].grid(axis="x", alpha=.2)
    fig.suptitle("CKD with process noise: tighter a priori risk bounds", fontsize=15, y=.995)
    fig.text(.5, .012,
             "d=2, tau=1/2, b=0.05. No new trajectories. Lines connect only the three frozen H settings.\n"
             "Old worst-radius bound at H=128: 6.75e21. Expected bounds, path-certificate mean, and sample mean have different meanings.",
             ha="center", fontsize=9, color="#46515c")
    fig.tight_layout(rect=[0, .09, 1, .96], w_pad=2.3)
    target = BASE / "figures"
    target.mkdir(exist_ok=True)
    for suffix in ("png", "svg"):
        fig.savefig(target / ("figure_03_joint_risk." + suffix), dpi=180)
    plt.close(fig)
    (target / "figure_03_provenance.json").write_text(json.dumps({
        "source": str(SOURCE.relative_to(BASE)), "sha256": digest,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "all empirical values are copied from the frozen pilot; new curves are deterministic analytic bounds"
    }, indent=2))
    print("Created figure_03_joint_risk.png and .svg")


if __name__ == "__main__":
    main()
