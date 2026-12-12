"""Publication figures from archived-data postprocessing and exact formulas."""

import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter
import numpy as np

HERE = Path(__file__).resolve().parents[1]
RESULTS = HERE / "results"
FIGURES = HERE / "figures"


def read_csv(path):
    with Path(path).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def style():
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10, "axes.titlesize": 12,
        "axes.labelsize": 11, "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": "#4b5563", "axes.labelcolor": "#17212b", "text.color": "#17212b",
        "xtick.color": "#4b5563", "ytick.color": "#4b5563", "grid.color": "#dde2e6",
        "grid.linewidth": 0.6, "grid.alpha": 0.8, "axes.axisbelow": True,
        "savefig.dpi": 300, "svg.fonttype": "none", "svg.hashsalt": "ckd-terminal-continuation-02",
        "figure.facecolor": "white", "axes.facecolor": "white", "lines.linewidth": 1.9,
        "mathtext.fontset": "dejavusans", "legend.frameon": False,
    })


def save(fig, stem):
    fig.savefig(FIGURES / (stem + ".png"), bbox_inches="tight", metadata={"Software": "Matplotlib; deterministic frozen-data postprocessing"})
    fig.savefig(FIGURES / (stem + ".svg"), bbox_inches="tight", metadata={"Date": None, "Creator": "Matplotlib; deterministic frozen-data postprocessing"})
    plt.close(fig)


def certificates(summary):
    curves = [
        ("clean_terminal_norm", "Clean terminal error", "#0072B2", "o", "-"),
        ("geometric_certificate", r"Geometric certificate $C_H^{\rm geom}$", "#009E73", "s", "-"),
        ("g_certificate", r"$G$-norm certificate $C_H$", "#D55E00", "^", "--"),
        ("generic_feature_certificate", r"Generic feature certificate $C_H^{\rm feat,HS}$", "#5C6270", "D", ":"),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(12.7, 4.45), sharey=True)
    for ax, amplitude, panel in zip(axes, ("0", "0.01", "0.05"), "abc"):
        rows = sorted([row for row in summary if row["b"] == amplitude], key=lambda row: int(row["H"]))
        horizon = np.array([int(row["H"]) for row in rows])
        for key, label, color, marker, linestyle in curves:
            mean = [float(row[key + "_mean"]) for row in rows]
            low = [float(row[key + "_q10"]) for row in rows]
            high = [float(row[key + "_q90"]) for row in rows]
            ax.plot(horizon, mean, color=color, marker=marker, markersize=5.2,
                    linestyle=linestyle, label=label)
            if amplitude != "0":
                ax.fill_between(horizon, low, high, color=color, alpha=.09, linewidth=0)
        ax.set_title(f"({panel})  Noise envelope b = {amplitude}", loc="left", pad=10)
        ax.set_xscale("log", base=2)
        ax.set_yscale("log")
        ax.set_xticks(horizon)
        ax.xaxis.set_major_formatter(ScalarFormatter())
        ax.set_xlabel(r"Terminal horizon $H$")
        ax.grid(True, which="major", axis="both")
        ax.set_xlim(6.5, 155)
    axes[0].set_ylabel("Terminal norm / certificate value")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", bbox_to_anchor=(.5, .015), ncol=2,
               columnspacing=2.5, handlelength=3.2, fontsize=10)
    fig.suptitle("Observable terminal bounds on the same frozen process trajectories", x=.06,
                 y=1.01, ha="left", fontsize=14, fontweight="semibold")
    fig.text(.06, -.055, "Lines: mean over 128 archived stream IDs. Shading: empirical 10–90% range. "
             "The b = 0 panel repeats one deterministic path.\n"
             "Only H − 1 past labels are used. Float64 evaluations are numerical observations, not interval enclosures.",
             ha="left", va="top", fontsize=9, color="#52606b")
    fig.subplots_adjust(bottom=.28, top=.88, left=.07, right=.99, wspace=.17)
    save(fig, "terminal_error_and_certificates")


def average_vs_terminal(summary, witness):
    fig, axes = plt.subplots(1, 2, figsize=(11.6, 4.4))
    colors = {"average": "#0072B2", "terminal": "#D55E00"}
    rows = sorted([row for row in summary if row["b"] == "0.05"], key=lambda row: int(row["H"]))
    horizon = [int(row["H"]) for row in rows]
    axes[0].plot(horizon, [float(row["prefix_mean_clean_sq_mean"]) for row in rows],
                 color=colors["average"], marker="o", label="Mean over the prediction prefix")
    axes[0].plot(horizon, [float(row["clean_terminal_sq_mean"]) for row in rows],
                 color=colors["terminal"], marker="s", linestyle="--", label="Terminal prediction only")
    axes[0].set_title("(a)  Frozen pilot, b = 0.05", loc="left", pad=10)
    axes[0].set_ylabel("Clean squared prediction error")
    witness_h = [int(row["H"]) for row in witness]
    axes[1].plot(witness_h, [float(row["mean_clean_sq"]) for row in witness],
                 color=colors["average"], marker="o")
    axes[1].plot(witness_h, [float(row["terminal_clean_sq"]) for row in witness],
                 color=colors["terminal"], marker="s", linestyle="--")
    axes[1].set_title("(b)  Exact horizon-indexed obstruction", loc="left", pad=10)
    axes[1].text(.04, .93, r"$\tau=1/2,\quad h_1=1,\quad b=0.05$" + "\n"
                 + r"$\mathcal{A}_H=(1/3+b^2)/H,\quad \|e_H\|^2=b^2$",
                 transform=axes[1].transAxes, fontsize=10, va="top")
    axes[1].text(.04, .06, "A different delayed-pulse law for each horizon\n"
                 "Exact formulas; no new process samples", transform=axes[1].transAxes,
                 fontsize=9, color="#52606b", va="bottom")
    for ax in axes:
        ax.set_xscale("log", base=2)
        ax.set_yscale("log")
        ax.xaxis.set_major_formatter(ScalarFormatter())
        ax.set_xlabel(r"Terminal horizon $H$")
        ax.grid(True, which="major")
    axes[0].set_xticks(horizon)
    axes[1].set_xticks(witness_h)
    axes[1].set_ylim(8e-5, .3)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", bbox_to_anchor=(.5, .025), ncol=2,
               columnspacing=3, handlelength=3)
    fig.suptitle("A small prefix average does not itself certify a small endpoint", x=.07,
                 y=1.01, ha="left", fontsize=14, fontweight="semibold")
    fig.text(.07, -.035, "Panel (a): mean over 128 archived trajectories, with the same paths at each H. "
             "Panel (b): exact formulas from 02_TERMINAL_OBSTRUCTION.md.\n"
             "The obstruction rules out a uniform terminal conclusion from an average bound alone; it is not a fixed-law asymptotic claim.",
             ha="left", va="top", fontsize=9, color="#52606b")
    fig.subplots_adjust(bottom=.25, top=.87, left=.08, right=.99, wspace=.23)
    save(fig, "average_and_terminal_are_distinct")


def main():
    FIGURES.mkdir(parents=True, exist_ok=True)
    style()
    summary = read_csv(RESULTS / "terminal_summary.csv")
    witness = read_csv(RESULTS / "analytic_obstruction.csv")
    certificates(summary)
    average_vs_terminal(summary, witness)
    paths = sorted(FIGURES.glob("*.png")) + sorted(FIGURES.glob("*.svg"))
    provenance = {
        "status": "author draft pending independent review",
        "script_sha256": sha256(Path(__file__)), "matplotlib_version": matplotlib.__version__,
        "inputs": {name: sha256(RESULTS / name) for name in ["terminal_summary.csv", "analytic_obstruction.csv"]},
        "figures": {str(path.relative_to(HERE)): sha256(path) for path in paths},
        "plot_semantics": {"line_values": "arithmetic means across archived stream IDs",
                           "shading": "empirical 10th and 90th percentiles, not confidence intervals",
                           "analytic_panel": "exact horizon-indexed formulas only; no sampling or process simulation"},
    }
    (RESULTS / "figure_provenance.json").write_text(json.dumps(provenance, indent=2, sort_keys=True) + "\n")
    print(json.dumps(provenance, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
