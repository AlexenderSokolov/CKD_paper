#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Figure 1 of the D6 candidate pack: prediction consistency without operator
recovery, computed in exact rational arithmetic.

Orbit (R01 Task B, object (ii) -- *not* the AR(2) of the manuscript's
Proposition 2, whose residual tends to 9/7):
    x_t = 47/40 - (7/8) 5^{-t},  x_0 = 3/10, x_1 = 1
    p_t = (x_t, x_{t-1}),  y_t = x_{t+1},  W_* = (6/5, -1/5)
    W_t = W_{t-1} + (y_t - W_{t-1} p_t) p_t^T / ||p_t||^2,   W_0 = 0
    E_t = W_* - W_t,  r_t = y_t - W_{t-1} p_t

Outputs
  figures/fig_operator_gap_data.csv   (every plotted number, exact rationals -> decimal)
  figures/fig_operator_gap.pdf        (vector figure)

No quantity is read back from a rendered image: the CSV is produced first and
the figure is drawn from it.
"""

import csv
import os
from fractions import Fraction as F

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "figures")
os.makedirs(OUT, exist_ok=True)

C, B, RHO = F(47, 40), F(7, 8), F(1, 5)
TMAX = 120


def main():
    x = [C - B * RHO ** t for t in range(0, TMAX + 2)]
    W = [F(0), F(0)]
    Wstar = (F(6, 5), F(-1, 5))
    rows = []
    for t in range(1, TMAX + 1):
        p = (x[t], x[t - 1])
        pred = W[0] * p[0] + W[1] * p[1]
        y = Wstar[0] * p[0] + Wstar[1] * p[1]
        r = y - pred
        kap = p[0] ** 2 + p[1] ** 2
        W = [W[0] + r * p[0] / kap, W[1] + r * p[1] / kap]
        err = ((Wstar[0] - W[0]) ** 2 + (Wstar[1] - W[1]) ** 2) ** 0.5
        rows.append({"t": t, "r_abs": float(abs(r)), "E_norm": float(err)})

    csv_path = os.path.join(OUT, "fig_operator_gap_data.csv")
    with open(csv_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["t", "r_abs", "E_norm"])
        w.writeheader()
        w.writerows(rows)

    lam = rows[-1]["E_norm"]          # converged to >12 digits by t=120
    lower = 364 / (545 * 2 ** 0.5)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(5.4, 4.4), sharex=True,
                                   gridspec_kw={"height_ratios": [1.15, 1.0]})
    t = [r["t"] for r in rows]

    ax1.semilogy(t, [r["r_abs"] for r in rows], color="#1f4e79", lw=1.7,
                 label=r"$|r_t|$")
    ax1.semilogy(t, [12 * 5.0 ** (-tt) for tt in t], color="#1f4e79", lw=0.8, ls=":",
                 label=r"$12\cdot 5^{-t}$")
    ax1.set_ylabel(r"prediction residual $|r_t|$")
    ax1.set_ylim(1e-18, 3)
    ax1.grid(True, which="major", lw=0.3, alpha=0.4)
    ax1.legend(frameon=False, fontsize=8, loc="lower left")
    ax1.text(0.90, 0.90, "(a)", transform=ax1.transAxes, ha="left", fontsize=9)

    ax2.plot(t, [r["E_norm"] for r in rows], color="#b45309", lw=1.7,
             label=r"$\|E_t\|_2$")
    ax2.axhline(lam, color="#b45309", lw=0.9, ls="--")
    ax2.axhline(lower, color="#374151", lw=0.9, ls="-.")
    ax2.set_ylim(0.462, 0.545)
    ax2.set_xlim(1, TMAX)
    ax2.set_xlabel(r"position $t$")
    ax2.set_ylabel(r"operator error $\|E_t\|_2$")
    ax2.grid(True, lw=0.3, alpha=0.4)
    ax2.legend(frameon=False, fontsize=8, loc="upper right")
    ax2.annotate(rf"$\lambda={lam:.7f}$", xy=(TMAX, lam), xytext=(55, lam + 0.010),
                 fontsize=8, color="#b45309")
    ax2.annotate(r"$364/(545\sqrt{2})=%.6f$" % lower, xy=(TMAX, lower),
                 xytext=(40, lower + 0.0035), fontsize=7.5, color="#374151", va="bottom")
    ax2.text(0.02, 0.88, "(b)", transform=ax2.transAxes, ha="left", fontsize=9)

    fig.tight_layout()
    pdf_path = os.path.join(OUT, "fig_operator_gap.pdf")
    fig.savefig(pdf_path)
    print(f"wrote {csv_path} ({len(rows)} rows)")
    print(f"wrote {pdf_path}")
    print(f"lambda (t={TMAX}) = {lam:.15f}   [reference 0.4871488244649378]")
    print(f"lower bound       = {lower:.15f}")


if __name__ == "__main__":
    main()
