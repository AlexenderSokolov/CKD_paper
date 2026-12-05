"""Regenerate research figures and a machine-readable inventory from completed runs."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

COLORS = ["#157f78", "#d55e00", "#6170a4", "#9b4279"]


def rows(output, relative):
    with (output / relative).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def figure(title, xlabel, ylabel):
    fig, axis = plt.subplots(figsize=(7.8, 4.7), layout="constrained")
    axis.set(title=title, xlabel=xlabel, ylabel=ylabel)
    axis.grid(axis="y", color="#ddd", alpha=.65)
    axis.spines[["top", "right"]].set_visible(False)
    return fig, axis


def write(fig, output, stem):
    path = output / "figures" / f"{stem}.svg"
    fig.savefig(path, metadata={"Date": None})
    path.write_text("\n".join(line.rstrip() for line in path.read_text().splitlines()) + "\n", encoding="utf-8")
    plt.close(fig)
    return path.relative_to(output).as_posix()


def recovery(output):
    source = "tables/n1_probe_intervals.csv"
    data = [r for r in rows(output, source) if r["metric"] == "signed_half_difference_error"
            and r["method"] == "exponential_source"]
    fig, ax = figure("Frozen physical query after the same four-phase history",
                     "Revealed labels N", "Exponentiated-kernel response minus physical half-difference (state units)")
    for i, radius in enumerate(("1/2", "1", "3/2")):
        selected = sorted((r for r in data if r["radius"] == radius), key=lambda row: int(row["N"]))
        ax.plot([int(r["N"]) for r in selected], [float(r["value"]) for r in selected],
                marker="o", label=f"Query radius {radius}", color=COLORS[i])
    ax.axhline(0, color="#222", lw=.9, ls="--", label="Linear source and OLS")
    ax.set_xscale("log", base=2)
    ax.set_xticks([4, 8, 16, 32, 64], ["4", "8", "16", "32", "64"])
    ax.legend(frameon=False)
    return write(fig, output, "01_recovery_queries"), [source]


def numerics(output):
    source = "tables/n2_layers.csv"
    data = [r for r in rows(output, source) if r["anchor"] != "A5" and r["device"] == "cpu"
            and r["T"] == "64" and r["position"] == "64" and r["dtype"] == "float32"
            and r["path"] in ("source_two_head", "source_overwrite") and r["weight_origin"] == "cpu_prepared"]
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), sharey=True, layout="constrained")
    fig.suptitle("Four signed terms in the FP32 terminal prediction error (alternating, T = 64)")
    components = ("arithmetic", "preparation", "depth", "target_bias")
    for ax, path in zip(axes, ("source_two_head", "source_overwrite")):
        selected = sorted((r for r in data if r["path"] == path), key=lambda r: int(r["L"]))
        if not selected:
            raise ValueError(f"Missing N2 curve: {path}")
        xx = [int(r["L"]) for r in selected]
        for i, key in enumerate(components):
            ax.plot(xx, [float(r[key]) for r in selected], label=key.replace("_", " "), color=COLORS[i], lw=1.15)
        ax.set(title=path.replace("_", " "), xlabel="Layer L", yscale="symlog")
        ax.set_ylabel("Signed contribution (state units, symlog)")
        ax.grid(axis="y", color="#ddd", alpha=.7)
        ax.legend(frameon=False, loc="upper left", fontsize=8)
    return write(fig, output, "02_numerics"), [source, "tables/n2_layer_peaks.csv"]


def depth(output):
    source = "tables/n3_depth.csv"
    series = [r for r in rows(output, source) if r["system_id"] == "D1" and r["L"] == "4"]
    fig, ax = figure("Four-layer terminal error in the alternating trajectory",
                     "Input length T", "Absolute relative error or upper bound")
    for parity, label, color in ((0, "Even T", COLORS[0]), (1, "Odd T", COLORS[1])):
        selected = sorted((r for r in series if int(r["T"]) % 2 == parity), key=lambda r: int(r["T"]))
        ax.plot([int(r["T"]) for r in selected], [abs(float(r["signed_r_upper"])) for r in selected],
                marker="o", color=color, label=f"{label}, certified")
    selected = sorted(series, key=lambda r: int(r["T"]))
    ax.plot([int(r["T"]) for r in selected], [float(r["old_absolute_error_upper"]) for r in selected],
            color=COLORS[2], ls="--", label="Previous absolute-value bound")
    ax.axhline(.01, color="#222", ls=":", label="1% tolerance")
    ax.set_yscale("log")
    ax.legend(frameon=False)
    return write(fig, output, "03_finite_depth"), [source, "tables/n3_d1_contiguous_l4.csv"]


def length(output):
    source = "tables/n4_length_effects.csv"
    data = [r for r in rows(output, source) if r["scope"] == r["train_seed"] == "all"
            and r["metric"] == "macro_nmse" and r["comparison"] in ("A-B", "A_prime-B_prime", "B-C")]
    methods = list(dict.fromkeys((r["data_arm"], r["method"]) for r in data))
    fig, ax = figure("Frozen length effects with paired hierarchical bootstrap intervals",
                     "Difference in macro NMSE (first arm minus second arm)", "")
    for i, comparison in enumerate(("A-B", "A_prime-B_prime", "B-C")):
        selected = {(r["data_arm"], r["method"]): r for r in data if r["comparison"] == comparison}
        yy = np.arange(len(methods)) + (i - 1) * .19
        xx = np.array([float(selected[m]["value"]) for m in methods])
        lo = np.array([float(selected[m]["lower"]) for m in methods])
        hi = np.array([float(selected[m]["upper"]) for m in methods])
        label = ("A − B", "A′ − B′", "B − C")[i]
        ax.errorbar(xx, yy, xerr=np.stack((np.maximum(xx-lo, 0), np.maximum(hi-xx, 0))), fmt="o",
                    label=label, color=COLORS[i], capsize=3)
    ax.axvline(0, color="#222", lw=1)
    ax.set_yticks(range(len(methods)), [f"{arm} {method.removeprefix('transformer_')}" for arm, method in methods])
    ax.set_xscale("symlog", linthresh=.05)
    ax.legend(frameon=False, loc="lower right")
    return write(fig, output, "04_length_effects"), [source, "tables/n4_length_pairs.csv"]


def lag(output):
    source = "tables/n5_summary.csv"
    data = [r for r in rows(output, source) if r["T"] == "32"]
    fig, ax = figure("Second-lag probe error on legal and fixed histories",
                     "Architecture and evaluation interface", "Mean Euclidean error in predicted difference (state units)")
    keys = [(r["method"].removeprefix("transformer_"), r["arm"]) for r in data]
    values = [float(r["delta_l2_error_mean_model"]) for r in data]
    colors = [COLORS[0] if key[1].startswith("native") else COLORS[1] for key in keys]
    ax.bar(range(len(keys)), values, color=colors)
    ax.set_xticks(range(len(keys)), [m + "\n" + a.replace("_", " ") for m, a in keys], fontsize=8)
    return write(fig, output, "05_second_lag"), [source, "tables/n5_lag_pairs.csv"]


def noise(output):
    source = "tables/n6_information.csv"
    data = sorted(rows(output, source), key=lambda r: int(r["readout_count"]))
    fig, ax = figure("Equal-prior Gaussian classification under the same state-read budget",
                     "State readings n", "Probability of choosing the wrong candidate")
    for name, empirical, label, color in (
        ("single", "single", "One trajectory", COLORS[0]),
        ("reset", "iid_restart", "Independent restarts", COLORS[1]),
    ):
        ax.plot([int(r["readout_count"]) for r in data], [float(r[f"{name}_analytic_error"]) for r in data],
                color=color, label=f"{label}, analytic", lw=1.5)
        simulated = [r for r in data if r["empirical_status"] == "completed"]
        ax.plot([int(r["readout_count"]) for r in simulated],
                [float(r[f"{empirical}_equal_prior_empirical_error"]) for r in simulated],
                marker="o", ls="", color=color, label=f"{label}, simulated")
    ax.set_xscale("log", base=2)
    ax.legend(frameon=False, fontsize=8)
    return write(fig, output, "06_noise_information"), [source, "tables/n6_classification_replicates.csv"]


def _digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def run(config, assets_root, output_root):
    plt.rcParams.update({"font.size": 10, "svg.fonttype": "none", "svg.hashsalt": "ckd-next-work-20261130", "axes.titleweight": "bold"})
    plots = [recovery, numerics, depth, length, lag, noise]
    records = []
    for plot in plots:
        try:
            name, sources = plot(output_root)
            records.append({"plot": name, "sources": [{
                "file": path, "sha256": _digest(output_root / path)
            } for path in sources], "run_hash": config.get("run_hash"),
                "command": "run.py --task N7 --mode primary", "status": "completed"})
        except (OSError, ValueError, KeyError, IndexError) as error:
            plt.close("all")
            records.append({"plot": plot.__name__, "status": "validation_failed", "reason": str(error)})
    inventory = output_root / "figures" / "sources.json"
    inventory.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    passed = sum(row["status"] == "completed" for row in records)
    return {"planned": len(plots), "completed": passed, "failed": len(plots) - passed,
            "not_run": 0, "artifacts": [str(inventory.relative_to(output_root))] +
            [row["plot"] for row in records if row["status"] == "completed"]}
