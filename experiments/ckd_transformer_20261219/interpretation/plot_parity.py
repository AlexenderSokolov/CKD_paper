"""Make the parity figure from the archived per-cell endpoint MSEs only."""
import csv
from itertools import product
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np

OUT = Path(__file__).resolve().parent
FAMILIES = ["invariant", "damped", "random_roots"]
LABELS = ["Invariant", "Damped", "Random roots"]
COLORS = ["#007e78", "#c55a1b", "#7255a1"]
INK, FAINT, GRID = "#1c3048", "#3d526c", "#dce2e9"
S_COLOR, A_COLOR = "#354d6d", "#accce8"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "pdf.fonttype": 42, "text.color": INK, "axes.labelcolor": FAINT,
                     "xtick.color": FAINT, "ytick.color": FAINT, "axes.edgecolor": GRID,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.spines.left": False})


def endpoint():
    cells = list(product(FAMILIES, (2, 4, 8), range(5)))
    queries = ("continuation", "negated", "matched")
    data = {}
    with (OUT.parent / "results" / "metrics.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["t"] != "100" or r["query"] not in queries:
                continue
            key = (r["family"], int(r["d"]), int(r["seed"])), r["query"]
            if key in data or int(r["n_test"]) != 819:
                raise ValueError(f"Invalid group {key}")
            data[key] = [float(r[m]) for m in ("fixed", "tuned")]
    if set(data) != set(product(cells, queries)):
        raise ValueError("Unexpected endpoint grid")
    pos, neg, new = np.array([[data[c, q] for c in cells] for q in queries])
    return pos, neg, (pos + neg)/2, new


def offsets(values, width_pt, limits):
    """Dodge dots vertically in point units. Preserve every exact x coordinate."""
    x = width_pt * np.log(values / limits[0]) / np.log(limits[1] / limits[0])
    y, last = np.zeros(len(x)), {}
    lanes = (0, 1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 6, -6)
    for i in np.argsort(x):
        lane = next(k for k in lanes if x[i] - last.get(k, -np.inf) > 4.6)
        last[lane] = x[i]
        y[i] = 4.6 * lane
    return y


def main():
    losses = endpoint()
    pos, neg, pair, _ = losses
    ratios = np.array([r[:, 1] / r[:, 0] for r in losses])
    wins = (ratios < 1).sum(axis=1)
    s = 1000 * pair.mean(axis=0)
    a = 1000 * (neg - pos).mean(axis=0)/2
    total = 1000 * neg.mean(axis=0)
    np.testing.assert_allclose(s + a, total)
    share = (a[0] - a[1]) / (total[0] - total[1])
    fig = plt.figure(figsize=(14.2, 5.45))
    fig.text(.02, .927, "A    When does the tuned model win?", size=14, weight="bold")
    fig.text(.599, .927, "B    Sign-reversal error  $R_- = S + A$", size=14, weight="bold")
    left = fig.add_axes([.178, .199, .383, .612])
    lim = (.447, 4.84)
    left.set_xscale("log")
    left.set_xlim(lim)
    left.set_ylim(-.55, 3.55)
    left.axvspan(lim[0], 1, color="#eef7f6")
    left.axvline(1, lw=1.1, ls="--", color=FAINT)
    for y in (.5, 1.5, 2.5):
        left.axhline(y, color=GRID, lw=.8)
    width, height = fig.get_size_inches() * left.get_position().size * 72
    for row, name in enumerate(["On orbit", "Reversed", "Pair mean", "New direction"]):
        y = 3 - row
        yy = y + offsets(ratios[row], width, lim) * 4.10 / height
        for c, xx, ys in zip(COLORS, np.split(ratios[row], 3), np.split(yy, 3)):
            left.scatter(xx, ys, s=16, c=c, zorder=3, linewidths=0.)
        for x, label, align in [(-.414, name, "left"), (-.037, f"{wins[row]} / 45", "right")]:
            left.text(x, y, label, transform=left.get_yaxis_transform(), va="center",
                      ha=align, weight="bold" if align == "right" else "normal",
                      fontsize=10.7, color=INK if align == "left" else FAINT)
    left.set_xticks([.5, .75, 1., 1.5, 2, 3, 4], ["0.5", "0.75", "1", "1.5", "2", "3", "4"])
    left.set_yticks([])
    left.minorticks_off()
    left.tick_params(length=0, pad=6)
    left.set_xlabel("Tuned MSE / fixed-point MSE     ·     smaller than 1 favors tuning", labelpad=6)
    families = [Line2D([], [], marker="o", ls="", color=c, ms=6, label=n)
                for c, n in zip(COLORS, LABELS)]
    fig.legend(handles=families, ncols=3, bbox_to_anchor=(.168, .857), loc="center left",
               frameon=False, handlelength=.8, columnspacing=1.35)
    fig.text(.02, .857, "Query", color=FAINT, va="center", size=9)
    fig.text(.164, .857, "Tuned wins", color=FAINT, ha="right", va="center", size=9)

    right = fig.add_axes([.599, .431, .381, .378])
    right.set_xlim(0, 8.98)
    right.set_ylim(-.48, 1.94)
    labels = ["CKD fixed point", "Six layers, tuned"]
    for i, y in enumerate((1.05, 0)):
        right.barh(y, s[i], height=.52, color=S_COLOR)
        right.barh(y, a[i], left=s[i], height=.52, color=A_COLOR)
        right.text(0, y + .47, labels[i], va="center", size=10.8)
        for x, v, c, ha in [(s[i]/2, s[i], "white", "center"),
                            (s[i]+a[i]/2, a[i], INK, "center"),
                            (total[i]+.12, total[i], INK, "left")]:
            right.text(x, y, f"{v:.3f}", va="center", ha=ha, c=c, weight="bold", size=10.5)
    right.set_axis_off()
    fig.legend(handles=[Patch(color=S_COLOR, label=r"$S=(R_+ + R_-)/2$"),
                        Patch(color=A_COLOR, label=r"$A=(R_- - R_+)/2$")],
               frameon=False, ncols=2, loc="center left", bbox_to_anchor=(.588, .857),
               columnspacing=1.6, handlelength=1.05)
    fig.text(.98, .857, r"MSE  $\times 10^{-3}$", ha="right", va="center", color=FAINT)
    fig.text(.599, .351, "Mean reduction in reversed MSE", weight="bold", size=11.2)
    for x, val, name in [(.599, share, "signed half-gap A"), (.80, 1-share, "pair mean S")]:
        fig.text(x, .236, f"{val:.1%}", size=21, color=INK, weight="bold")
        fig.text(x, .170, f"Change in {name}", size=10.1, color=FAINT)
    fig.add_artist(Line2D([.02, .98], [.108, .108], color=GRID, lw=1))
    fig.text(.02, .042, "At t = 100 each dot compares 819 test trajectories. New directions preserve the query radius.",
             fontsize=9, color=FAINT)
    fig.text(.599, .042, "The split describes 45 equally weighted groups. It does not identify causal effects.",
             fontsize=9, color=FAINT)
    fig.savefig(OUT / "parity.pdf", metadata={"CreationDate": None, "ModDate": None})
    fig.savefig(OUT / "parity.png", dpi=200)
    plt.close(fig)
    print("Wins", wins, "Share", share, "S, A, R- in units of 1e-3", s, a, total)


if __name__ == "__main__":
    main()
