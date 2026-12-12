#!/usr/bin/env python3
"""Render two scientific figures from the frozen pilot CSVs, without simulation.

Run from any directory:
    python /path/to/2026-12-12/scripts/make_figures.py

The input hash checks prevent accidental plotting of a different experiment.
No dynamics, predictor, training, or multiprecision computation is invoked.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, FuncFormatter
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
HORIZONS = (8, 32, 128)
AMPLITUDES = ("0", "0.01", "0.05")
INPUT_SHA256 = {
    "per_timestep.csv.gz": "3132b3a3d36bdb36dd9c3d7fba05795673313481b60d8636660c46165f2fe83c",
    "statistics_summary.csv": "98b0ad8029ea4ac59c7a28e1c4ac4be8a383adb9925aafbbb9560cda3c63a7ba",
    "precision_endpoints.csv": "7af575449566b723422d7e6a945b8ae68f73a974f5f48dc1ac646c6f639ed73b",
    "precision_layers.csv": "6b14fda2635266dbea1885de4b539826e851c0574417754dc2d81af60b603ece",
}
COLORS = {"0": "#656565", "0.01": "#0072B2", "0.05": "#D55E00"}
PRECISION_COLORS = {"float32": "#0072B2", "float64": "#D55E00"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def load_data(directory: Path) -> tuple[dict, list, list, dict]:
    for name, expected in INPUT_SHA256.items():
        actual = sha256(directory / name)
        if actual != expected:
            raise ValueError(f"Frozen input hash mismatch: {name}: {actual}")
    summary_rows = read_csv(directory / "statistics_summary.csv")
    summaries = {(row["b"], int(row["H"])): row for row in summary_rows}
    endpoints = read_csv(directory / "precision_endpoints.csv")
    layers = read_csv(directory / "precision_layers.csv")
    state = {b: np.full((128, 128), np.nan) for b in AMPLITUDES}
    with gzip.open(directory / "per_timestep.csv.gz", "rt", newline="") as stream:
        for row in csv.DictReader(stream):
            state[row["b"]][int(row["seed"]), int(row["t"]) - 1] = float(row["log_kappa"])
    if len(summaries) != 9 or len(endpoints) != 36 or len(layers) != 144:
        raise ValueError("Unexpected number of frozen panel records")
    if not all(np.isfinite(values).all() for values in state.values()):
        raise ValueError("Missing or nonfinite state records")
    return summaries, endpoints, layers, state


def style() -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.titlesize": 12,
        "axes.titleweight": "semibold",
        "axes.labelsize": 11,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.fontsize": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": False,
        "lines.linewidth": 1.8,
        "lines.markersize": 6.5,
        "savefig.facecolor": "white",
        "svg.hashsalt": "ckd-finite-noise-2026-12-12-fixed-pilot",
        "svg.fonttype": "path",
    })


def panel(ax: plt.Axes, title: str, ylabel: str) -> None:
    ax.set_title(title, loc="left", pad=10)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", color="#DADADA", linewidth=0.7, alpha=0.7)
    ax.set_axisbelow(True)
    ax.tick_params(length=4)


def horizon_axis(ax: plt.Axes) -> None:
    ax.set_xscale("log", base=2)
    ax.set_xlim(6.4, 160)
    ax.set_xticks(HORIZONS, labels=[str(h) for h in HORIZONS])
    ax.set_xlabel("Query horizon H")
    ax.minorticks_off()


def risk_values(summaries: dict, b: str, metric: str) -> tuple[np.ndarray, np.ndarray]:
    means = np.array([float(summaries[b, h][metric]) for h in HORIZONS])
    errors = np.array([float(summaries[b, h][metric + "_se"]) for h in HORIZONS])
    # The b=0 trajectory is identical for all seeds; tiny CSV SEs are roundoff.
    if b == "0":
        errors[:] = 0.0
    return means, errors


def figure_state_and_risk(summaries: dict, state: dict) -> plt.Figure:
    fig, axes = plt.subplots(2, 2, figsize=(12.8, 9.1))
    fig.subplots_adjust(left=0.08, right=0.975, top=0.88, bottom=0.18, wspace=0.27, hspace=0.42)
    fig.suptitle("Finite-horizon process noise: state scale and prediction risk", x=0.08, ha="left", y=0.98,
                 fontsize=16, fontweight="semibold")
    fig.text(0.08, 0.935, "128 seed records per cell; the same streams pair amplitudes and horizons.",
             fontsize=11, color="#444444")

    ax = axes[0, 0]
    panel(ax, "A. State scale across true process paths", r"$\log\kappa_t=h_t$")
    times = np.arange(1, 129)
    for b in reversed(AMPLITUDES):
        values = state[b]
        if b != "0":
            lower, upper = np.quantile(values, [0.1, 0.9], axis=0, method="linear")
            ax.fill_between(times, lower, upper, color=COLORS[b], alpha=0.13, linewidth=0)
        ax.plot(times, values.mean(axis=0), color=COLORS[b], label=f"b = {b}",
                linestyle="--" if b == "0" else "-")
    ax.set_xlim(1, 128)
    ax.set_xticks([1, 32, 64, 96, 128])
    ax.set_ylim(0.42, 2.42)
    ax.set_xlabel("Query index t")
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles[::-1], labels[::-1], loc="upper left", ncol=3, frameon=False,
              handlelength=1.4, columnspacing=1.0)
    ax.text(0.97, 0.035, "Bands: trajectory 10th–90th percentiles",
            transform=ax.transAxes, ha="right", fontsize=9.6, color="#444444")

    ax = axes[0, 1]
    panel(ax, "B. Physical clean risk and zero baseline", r"Mean squared error (physical units)")
    for b in AMPLITUDES:
        means, errors = risk_values(summaries, b, "mean_clean_sq")
        ax.errorbar(HORIZONS, means, yerr=errors, color=COLORS[b], marker="o", capsize=3,
                    linestyle="-", alpha=0.95)
        baseline, base_se = risk_values(summaries, b, "mean_zero_predictor_sq")
        ax.errorbar(HORIZONS, baseline, yerr=base_se, color=COLORS[b], marker="s", capsize=3,
                    markerfacecolor="white", linestyle="--", linewidth=1.3, alpha=0.9)
    ax.set_yscale("log")
    ax.set_ylim(0.035, 0.93)
    horizon_axis(ax)
    ax.yaxis.set_major_locator(FixedLocator([0.05, 0.1, 0.2, 0.5]))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:g}"))
    ax.legend(handles=[
        Line2D([], [], color="#222222", marker="o", label="Source clean error"),
        Line2D([], [], color="#222222", marker="s", markerfacecolor="white", linestyle="--",
               label="Zero clean baseline")], loc="lower left", frameon=False)

    ax = axes[1, 0]
    panel(ax, "C. Normalized clean risk", r"$\mathcal{N}_H/H$ (normalized mean)")
    for b in AMPLITUDES:
        means, errors = risk_values(summaries, b, "mean_normalized_clean_sq")
        ax.errorbar(HORIZONS, means, yerr=errors, color=COLORS[b], marker="o", capsize=3,
                    label=f"b = {b}")
    ax.set_yscale("log")
    ax.set_ylim(0.014, 0.24)
    horizon_axis(ax)
    ax.yaxis.set_major_locator(FixedLocator([0.02, 0.05, 0.1, 0.2]))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:g}"))
    ax.legend(loc="lower left", frameon=False, ncol=3, handlelength=1.4, columnspacing=1.0)

    ax = axes[1, 1]
    panel(ax, "D. Bounds at b = 0.05", "Mean bound / mean measured clean risk")
    risks, _ = risk_values(summaries, "0.05", "mean_clean_sq")
    suffix = np.array([float(summaries["0.05", h]["suffix_certificate_mean"]) for h in HORIZONS]) / risks
    worst = np.array([float(summaries["0.05", h]["worst_case_certificate_mean"]) for h in HORIZONS]) / risks
    ax.plot(HORIZONS, suffix, color="#009E73", marker="s", label="Suffix-state bound")
    ax.plot(HORIZONS, worst, color="#CC79A7", marker="D", linestyle="--", label="Worst-radius bound")
    ax.axhline(1, color="#222222", linestyle=":", linewidth=1.0)
    ax.set_yscale("log")
    ax.set_ylim(0.65, 3e25)
    horizon_axis(ax)
    ax.yaxis.set_major_locator(FixedLocator([1, 1e6, 1e12, 1e18, 1e24]))
    ax.legend(loc="upper left", frameon=False)
    for h, value in zip(HORIZONS, suffix):
        ax.annotate(f"{value:.2f}×", (h, value), xytext=(0, 10), textcoords="offset points",
                    ha="center", color="#007A59", fontsize=10)
    ax.annotate(f"{worst[-1]:.2e}×", (128, worst[-1]), xytext=(-8, 8), textcoords="offset points",
                ha="right", color="#9A518B", fontsize=10)

    fig.text(0.08, 0.03,
             "B–C: error bars are ±1 trajectory-level SE, not confidence intervals; colors match A.\n"
             "Only H = 8, 32, 128 were measured; connecting segments are visual guides. D uses ratios of means.",
             fontsize=9.8, linespacing=1.55, color="#444444", va="bottom")
    return fig


def figure_precision(endpoints: list, layers: list) -> plt.Figure:
    fig, axes = plt.subplots(2, 2, figsize=(12.8, 9.2))
    fig.subplots_adjust(left=0.08, right=0.975, top=0.88, bottom=0.20, wspace=0.28, hspace=0.48)
    fig.suptitle("Finite precision: small stable endpoints, large layer transients", x=0.08, ha="left", y=0.98,
                 fontsize=16, fontweight="semibold")
    fig.text(0.08, 0.935,
             "A–B: maxima over seeds 0–2 and b ∈ {0, 0.05}.  C–D: seed 0, b = 0.05, H = 128.",
             fontsize=11, color="#444444")
    specs = [
        ("preparation_error", "Preparation", "#009E73", "v", "-"),
        ("arithmetic_error", "Arithmetic", "#0072B2", "s", "-"),
        ("total_numerical_error", "Total numerical", "#D55E00", "o", "-"),
        ("conditional_endpoint_bound", "Conditional bound value", "#656565", "D", "--"),
    ]
    for index, mode in enumerate(("float32", "float64")):
        ax = axes[0, index]
        panel(ax, f"{'AB'[index]}. {'fp32' if index == 0 else 'fp64'} endpoints (6 cases per H)",
              "Endpoint Euclidean error / bound value")
        for key, label, color, marker, linestyle in specs:
            values = [max(float(row[key]) for row in endpoints
                          if row["dtype"] == mode and int(row["H"]) == h) for h in HORIZONS]
            ax.plot(HORIZONS, values, label=label, color=color, marker=marker, linestyle=linestyle)
        ax.set_yscale("log")
        ax.set_ylim((7e-9, 3e-2) if index == 0 else (2e-17, 7e-11))
        horizon_axis(ax)
        ax.legend(loc="upper left", fontsize=9.5, frameon=False)

    case = {(row["dtype"], int(row["L"])): row for row in layers
            if row["seed"] == "0" and row["b"] == "0.05" and row["H"] == "128"}
    selected = (0, 1, 63, 127)
    category = np.arange(4)
    ax = axes[1, 0]
    panel(ax, "C. Actual error at the four sampled depths", r"$\|\widehat v_{128}^{L,p}-v_{128}^*\|_2$")
    for mode, offset, marker in (("float32", -0.055, "o"), ("float64", 0.055, "x")):
        values = [float(case[mode, ell]["total_to_fixed_point"]) for ell in selected]
        ax.plot(category + offset, values, linestyle="none", marker=marker, color=PRECISION_COLORS[mode],
                label="fp32" if mode == "float32" else "fp64", markersize=7.5, markeredgewidth=1.7)
        ax.annotate(f"{values[-1]:.2e}", (3 + offset, values[-1]), xytext=(-6, 10),
                    textcoords="offset points", ha="right", color=PRECISION_COLORS[mode], fontsize=10)
    ax.annotate("3.73e13", (2, float(case["float64", 63]["total_to_fixed_point"])),
                xytext=(0, 11), textcoords="offset points", ha="center", fontsize=10)
    ax.set_yscale("log")
    ax.set_ylim(5e-18, 8e15)
    ax.yaxis.set_major_locator(FixedLocator([1e-15, 1e-10, 1e-5, 1, 1e5, 1e10, 1e15]))
    ax.legend(loc="lower left", frameon=False)

    ax = axes[1, 1]
    panel(ax, "D. Peak partial sum over all executed layers", "Maximum absolute partial sum")
    for mode, offset, marker in (("float32", -0.055, "o"), ("float64", 0.055, "x")):
        values = [float(case[mode, ell]["peak_abs_partial_sum"]) for ell in selected]
        # L=0 is exactly zero because no layer work was done; do not fake a log value.
        ax.plot(category[1:] + offset, values[1:], linestyle="none", marker=marker,
                color=PRECISION_COLORS[mode], label="fp32" if mode == "float32" else "fp64",
                markersize=7.5, markeredgewidth=1.7)
    ax.text(0, 2.0, "0\n(no layer work)", ha="center", va="bottom", fontsize=9.5, color="#555555")
    ax.annotate("1.12e17", (2, float(case["float64", 63]["peak_abs_partial_sum"])),
                xytext=(0, 11), textcoords="offset points", ha="center", fontsize=10)
    ax.set_yscale("log")
    ax.set_ylim(0.7, 1e19)
    ax.yaxis.set_major_locator(FixedLocator([1, 1e4, 1e8, 1e12, 1e16]))
    ax.legend(loc="center left", frameon=False)

    for ax in axes[1]:
        ax.set_xlim(-0.35, 3.4)
        ax.set_xticks(category, labels=[str(ell) for ell in selected])
        ax.set_xlabel("Sampled depth L (categorical positions)")
        ax.minorticks_off()
    fig.text(0.08, 0.03,
             "A–B: each series has its own cell maximum; the conditional values are not interval-certified bounds.\n"
             "C–D: points only, with no claim about unmeasured depths. At L=127 the ideal depth term is zero;\n"
             "the actual output retains rounding error, and its earlier large partial sums still count in D.",
             fontsize=9.6, linespacing=1.5, color="#444444", va="bottom")
    return fig


def save_figure(fig: plt.Figure, output: Path, name: str) -> list[dict[str, str]]:
    records = []
    for extension in ("png", "svg"):
        path = output / f"{name}.{extension}"
        creator = f"CKD frozen-pilot figures; matplotlib {matplotlib.__version__}"
        metadata = {"Software": creator} if extension == "png" else {
            "Date": None, "Creator": creator}
        fig.savefig(path, dpi=180, metadata=metadata)
        records.append({"path": str(path), "sha256": sha256(path)})
    plt.close(fig)
    return records


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=ROOT / "results" / "pilot")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "figures")
    args = parser.parse_args()
    summaries, endpoints, layers, state = load_data(args.input_dir)
    style()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    artifacts = save_figure(figure_state_and_risk(summaries, state), args.output_dir, "figure_01_state_risk")
    artifacts += save_figure(figure_precision(endpoints, layers), args.output_dir, "figure_02_precision_depth")
    print(json.dumps({"input": str(args.input_dir), "new_simulations": 0,
                      "new_training": False, "artifacts": artifacts}, indent=2))


if __name__ == "__main__":
    main()
