#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_exact.py -- Task B, exact (rational) verification.
=========================================================
Every check below uses fractions.Fraction ONLY (no floating point, no mpmath).
It checks *identities* and *finite-prefix inequalities* that are exactly
representable in Q.  Irrational constants (sqrt2, sqrt109, lambda) are handled
by squaring (so the comparison stays rational) and by rigorous rational
brackets obtained from integer square roots.

What this script DOES prove (computer-assisted, exact):
  * the trajectory formula, boundedness, non-vanishing, rank of the data matrix
  * r_t = E_{t-1} p_t, W_t p_t = y_t, E_t = E_0 prod P_s   (finite t)
  * the per-step energy ledger and the telescoped sum identity (finite t)
  * B_t >= 364/545  (i.e. |E_t w| >= 364/(545 sqrt2)) for all t <= N_EXACT
  * ||E_t||^2 = ||E_1||^2 prod cos^2(Delta_s)   (finite t, exact)
  * a rigorous 60-digit bracket for lambda = lim ||E_t||_2
What it does NOT prove: the limit statements themselves (those are analytic,
see proof.md).  The bracket uses monotonicity which is *checked* here for the
finite prefix and *proved* in proof.md Sections 4 and 6.

Run:  python -I verify_exact.py [--out results/exact_verify.json]
"""
from __future__ import annotations

import argparse
import json
import math
import platform
import sys
import time
from fractions import Fraction as F

sys.set_int_max_str_digits(2_000_000)

N_MAIN = 160      # length of the exact trajectory (lambda bracket)
N_PROD = 60       # length for the O(t) product-form check (bit growth is quadratic)

CHECKS: list[dict] = []


def add(cid: str, desc: str, ok: bool, detail: str = "") -> None:
    CHECKS.append({"id": cid, "desc": desc, "status": "PASS" if ok else "FAIL",
                   "detail": detail})
    if not ok:
        raise SystemExit(f"FAILED: {cid} {desc} :: {detail}")


# ---------------------------------------------------------------- decimal helpers
def frac_to_dec(x: F, nd: int = 60) -> str:
    """Floor of x to nd decimals (x may be negative)."""
    sign = "-" if x < 0 else ""
    x = abs(x)
    scaled = x.numerator * (10 ** nd) // x.denominator
    s = str(scaled).rjust(nd + 1, "0")
    return f"{sign}{s[:-nd]}.{s[-nd:]}"


def sqrt_frac_bounds(q: F, nd: int = 60) -> tuple[F, F]:
    """Rigorous rational brackets lo <= sqrt(q) <= hi with width <= 10^-nd."""
    if q < 0:
        raise ValueError
    scale = 10 ** (2 * nd)
    num = q.numerator * scale // q.denominator          # floor of q*10^{2nd}
    k = math.isqrt(num)
    lo = F(k, 10 ** nd)
    hi = F(k + 1, 10 ** nd)
    assert lo * lo <= q <= hi * hi
    return lo, hi


# ---------------------------------------------------------------- the trajectory
def trajectory(n: int):
    x = [F(3, 10), F(1)]
    for t in range(1, n + 2):
        x.append(F(6, 5) * x[t] - F(1, 5) * x[t - 1])
    return x


def main() -> dict:
    t0 = time.time()

    # ------------------------------------------------------------------ E1
    x = trajectory(N_MAIN + 1)
    ok = all(x[t] == (F(47, 40) - F(7, 8) * F(1, 5 ** t)) for t in range(N_MAIN + 1))
    add("E1", "x_t = 47/40 - (7/8)5^{-t} for 0<=t<=N_MAIN (exact)", ok,
        f"N_MAIN={N_MAIN}")

    # ------------------------------------------------------------------ E2
    ok = (x[0] == F(3, 10) and x[1] == 1
          and all(0 < x[t - 1] < x[t] < F(47, 40) for t in range(1, N_MAIN + 1)))
    add("E2", "0 < x_{t-1} < x_t < 47/40 ; x_0=3/10, x_1=1", ok,
        f"x_N={frac_to_dec(x[N_MAIN], 20)}")

    kap = [x[t] ** 2 + x[t - 1] ** 2 for t in range(1, N_MAIN + 2)]
    ok = (kap[0] == F(109, 100)
          and all(kap[t] > kap[t - 1] for t in range(1, N_MAIN))
          and all(k < F(2209, 800) for k in kap)
          and all(x[t] - x[t - 1] == F(7, 10) * F(1, 5 ** (t - 1)) for t in range(1, N_MAIN + 1)))
    add("E3", "kappa_t increasing, 109/100 <= kappa_t < 2209/800, x_t-x_{t-1}=(7/10)5^{-(t-1)}", ok)

    # ------------------------------------------------------------------ E4
    p1 = (x[1], x[0])
    p2 = (x[2], x[1])
    det = p1[0] * p2[1] - p1[1] * p2[0]
    add("E4", "det[p1,p2] = 329/500 != 0  => rank P_T = 2 for all T>=2", det == F(329, 500),
        f"det={det}")

    # ------------------------------------------------------------- projection run
    W = [F(0), F(0)]
    E = []
    r = []
    for t in range(1, N_MAIN + 1):
        pt = (x[t], x[t - 1])
        k = pt[0] ** 2 + pt[1] ** 2
        rt = x[t + 1] - (W[0] * pt[0] + W[1] * pt[1])
        W = [W[0] + rt * pt[0] / k, W[1] + rt * pt[1] / k]
        E.append((F(6, 5) - W[0], F(-1, 5) - W[1]))
        r.append(rt)
        # W_t p_t = y_t  (exact interpolation of the current point)
        assert W[0] * pt[0] + W[1] * pt[1] == x[t + 1]

    # ------------------------------------------------------------------ E5
    ok = all(r[t - 1] == E[t - 2][0] * x[t] + E[t - 2][1] * x[t - 1]
             for t in range(2, N_MAIN + 1))
    ok = ok and r[0] == F(6, 5) * x[1] + F(-1, 5) * x[0]          # E_0 p_1
    add("E5", "r_t = E_{t-1} p_t  and  W_t p_t = y_t (exact, t<=N_MAIN)", ok,
        f"r_1={r[0]}, r_2={r[1]}")

    # ------------------------------------------------------------------ E6
    Q = ((F(1), F(0)), (F(0), F(1)))
    ok = True
    for t in range(1, N_PROD + 1):
        pt = (x[t], x[t - 1])
        k = pt[0] ** 2 + pt[1] ** 2
        P = ((1 - pt[0] * pt[0] / k, -pt[0] * pt[1] / k),
             (-pt[1] * pt[0] / k, 1 - pt[1] * pt[1] / k))
        Q = ((Q[0][0] * P[0][0] + Q[0][1] * P[1][0], Q[0][0] * P[0][1] + Q[0][1] * P[1][1]),
             (Q[1][0] * P[0][0] + Q[1][1] * P[1][0], Q[1][0] * P[0][1] + Q[1][1] * P[1][1]))
        Ep = (F(6, 5) * Q[0][0] + F(-1, 5) * Q[1][0], F(6, 5) * Q[0][1] + F(-1, 5) * Q[1][1])
        if Ep != E[t - 1]:
            ok = False
            break
    add("E6", "E_t = E_0 prod_{s<=t}(I - u_s u_s^T)  (exact, t<=N_PROD)", ok,
        f"N_PROD={N_PROD}")

    # ------------------------------------------------------------------ E7
    ok = True
    for t in range(1, N_MAIN + 1):
        n2prev = (E[t - 2][0] ** 2 + E[t - 2][1] ** 2) if t >= 2 else (F(36, 25) + F(1, 25))
        n2 = E[t - 1][0] ** 2 + E[t - 1][1] ** 2
        if n2prev - n2 != r[t - 1] ** 2 / kap[t - 1]:
            ok = False
            break
    add("E7", "||E_{t-1}||^2 - ||E_t||^2 = r_t^2/kappa_t (exact, per step)", ok)

    # ------------------------------------------------------------------ E8
    partial = sum(r[t] ** 2 / kap[t] for t in range(N_MAIN))
    lhs = F(37, 25) - (E[-1][0] ** 2 + E[-1][1] ** 2)
    add("E8", "sum_{t<=N} r_t^2/kappa_t = 37/25 - ||E_N||^2 (exact)", partial == lhs,
        f"sum={frac_to_dec(partial, 25)}")

    # ------------------------------------------------------------------ E9
    Bscaled = [e[0] - e[1] for e in E]          # sqrt2 * B_t, rational
    ok = (min(Bscaled) >= F(364, 545)
          and Bscaled[0] == F(364, 545)
          and all(Bscaled[i] >= Bscaled[i - 1] for i in range(1, len(Bscaled))))
    add("E9", "sqrt2*B_t = E_t[1]-E_t[2] >= 364/545 and nondecreasing (exact, t<=N_MAIN)", ok,
        f"min={frac_to_dec(min(Bscaled), 25)}")

    # ------------------------------------------------------------------ E10
    Ascaled = [e[0] + e[1] for e in E]          # sqrt2 * A_t, rational
    add("E10", "sqrt2*A_1 = -196/545, sqrt2*B_1 = 364/545",
        Ascaled[0] == F(-196, 545) and Bscaled[0] == F(364, 545),
        f"A1*rt2={Ascaled[0]}, B1*rt2={Bscaled[0]}, E_1={E[0]}")

    # ------------------------------------------------------------------ E11
    n2_1 = E[0][0] ** 2 + E[0][1] ** 2
    ok = (n2_1 == F(85456, 297025)) and (28 ** 2 * 109 == 85456) and (545 ** 2 == 297025)
    add("E11", "||E_1||^2 = 85456/297025 = (28 sqrt109/545)^2 (exact integer check)", ok,
        f"||E_1||^2={n2_1}")

    # ------------------------------------------------------------------ E12
    lam_lo = F(Bscaled[-1], 1)          # will divide by sqrt2 later (keep symbolic)
    n2_N = E[-1][0] ** 2 + E[-1][1] ** 2
    lo, hi = sqrt_frac_bounds(F(n2_N, 1), 60)          # brackets of ||E_N||
    lo2, hi2 = sqrt_frac_bounds(F(Bscaled[-1] ** 2, 2), 60)   # brackets of B_N/ sqrt2
    width_ok = (hi - lo2) <= F(1, 10 ** 50)
    below_ok = lo2 * lo2 > F(364 * 364, 2 * 545 * 545)          # lambda > 364/(545 sqrt2)
    above_ok = hi * hi < F(85456, 297025)                        # lambda < 28 sqrt109/545
    add("E12", "rigorous bracket of lambda with width < 1e-50, inside (364/(545sqrt2), 28sqrt109/545)",
        width_ok and below_ok and above_ok,
        f"lambda in [{frac_to_dec(lo2, 45)}, {frac_to_dec(hi, 45)}] (bracket width < 1e-50; "
        f"lower end = B_N/sqrt2, upper end = ||E_N||)")

    # ------------------------------------------------------------------ E13
    # exact cosine-product identity: ||E_t||^2 = ||E_1||^2 * prod_{s<t} cos^2 Delta_s
    ok = True
    prod = F(1)
    for t in range(2, N_PROD + 1):
        s = t - 1                                   # add factor cos^2(Delta_{t-2})
        a = (x[s], x[s - 1])
        b = (x[s + 1], x[s])
        dot = a[0] * b[0] + a[1] * b[1]
        na = a[0] ** 2 + a[1] ** 2
        nb = b[0] ** 2 + b[1] ** 2
        prod = prod * dot * dot / (na * nb)
        if E[t - 1][0] ** 2 + E[t - 1][1] ** 2 != prod * (E[0][0] ** 2 + E[0][1] ** 2):
            ok = False
            break
    add("E13", "||E_t||^2 = ||E_1||^2 prod cos^2(Delta_s)  (exact rational, t<=N_PROD)", ok)

    # ------------------------------------------------------------------ E14
    add("E14", "364/545 < sqrt2*B_N  (candidate constant below the true limit)",
        F(364, 545) < Bscaled[-1],
        f"B_N/B_1 = {frac_to_dec(F(Bscaled[-1]) / F(364, 545), 12)}")

    # ------------------------------------------------------------------ E15
    # budget gap identity at the limit: 37/25 - lambda^2 , bracketed
    gap_lo = F(37, 25) - hi * hi       # lower bound of 37/25 - lambda^2
    gap_hi = F(37, 25) - lo * lo
    json_budget = F(12426860228224292, 10 ** 16)      # 1.2426860228224292 (old JSON, 16 dp)
    tol = F(1, 10 ** 15)          # the historical number is a float64 print, 16 sig. digits
    add("E15", "37/25 - lambda^2 matches the historical final_cumulative_budget 1.2426860228224292 (tol 1e-15)",
        gap_lo - tol <= json_budget <= gap_hi + tol,
        f"gap in [{frac_to_dec(gap_lo, 18)}, {frac_to_dec(gap_hi, 18)}]")

    # ------------------------------------------------------------------ E16
    add("E16", "r_1 = 57/50, r_2 = -4606/13625 (exact)",
        r[0] == F(57, 50) and r[1] == F(-4606, 13625),
        f"r_1={r[0]}, r_2={r[1]}")

    # ------------------------------------------------------------------ E17
    # a_t < 0 < b_t (sign structure claimed in Lemma 4.1)
    ok = all(Ascaled[t] < 0 for t in range(1, N_MAIN)) and all(b > 0 for b in Bscaled)
    add("E17", "A_t < 0 and B_t > 0 for 1<=t<=N_MAIN (exact)", ok,
        f"max A = {frac_to_dec(max(Ascaled), 12)}")

    # ------------------------------------------------------------------ E18
    # monotone ||E_t||^2 (exact)
    n2 = [e[0] ** 2 + e[1] ** 2 for e in E]
    ok = all(n2[i] < n2[i - 1] for i in range(1, len(n2)))
    add("E18", "||E_t||^2 strictly decreasing for 1<=t<=N_MAIN (exact)", ok,
        f"||E_1||^2={frac_to_dec(n2[0], 20)}, ||E_N||^2={frac_to_dec(n2[-1], 20)}")

    elapsed = time.time() - t0
    summary = {
        "script": "verify_exact.py",
        "arithmetic": "fractions.Fraction (exact rational); sqrt handled by squaring + integer isqrt",
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "N_MAIN": N_MAIN,
        "N_PROD": N_PROD,
        "n_checks": len(CHECKS),
        "n_pass": sum(c["status"] == "PASS" for c in CHECKS),
        "n_fail": sum(c["status"] == "FAIL" for c in CHECKS),
        "elapsed_s": round(elapsed, 3),
        "lambda_bracket": [frac_to_dec(lo2, 45), frac_to_dec(hi, 45)],
        "candidate_constant_364_over_545sqrt2": frac_to_dec(
            F(364, 1090) * sqrt_frac_bounds(F(2), 40)[0], 25),   # =364/(545 sqrt2), lower bracket
        "checks": CHECKS,
    }
    return summary


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/exact_verify.json")
    args = ap.parse_args()
    s = main()
    print(json.dumps({k: v for k, v in s.items() if k != "checks"}, ensure_ascii=False, indent=2))
    print("\n--- checks ---")
    for c in s["checks"]:
        print(f"[{c['status']}] {c['id']}: {c['desc']}")
        if c["detail"]:
            print(f"        {c['detail']}")
    try:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(s, f, ensure_ascii=False, indent=2)
        print(f"\nwrote {args.out}")
    except OSError as e:
        print(f"\n(could not write {args.out}: {e})")
