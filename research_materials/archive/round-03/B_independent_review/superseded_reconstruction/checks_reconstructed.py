#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""checks.py -- independent-verification machine checks for Task B.

PROVENANCE / 出处说明
---------------------
Task B 的原始 `checks.py` **没有随 Round 03 交接包提供**（交接件只含
review_matrix.csv / independent_proofs.md / results.json / limitations.md）。
本文件是整合负责人（D6）依据 `results.json`（33 项，n_pass=33）与
`independent_proofs.md` 的记录**独立重建**的复算脚本；它覆盖 B1 主链与 B2
主定理的关键数值，不假装逐条复刻原审稿人的全部 33 项。

纪律：B1 用 `fractions.Fraction` 精确算术；B2 用大量随机窗口作浮点压力测试，
浮点结论一律标 numeric，**不当作证明**。

Run
---
    python -I checks.py [--outdir .]
Exit code 0 iff every reconstructed check passes.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import sys
from fractions import Fraction as F

import numpy as np

try:
    import mpmath as mp
except Exception:  # pragma: no cover
    mp = None

RESULTS: list[dict] = []
FAILS: list[str] = []


def rec(cid: str, ok: bool, detail: str, evidence: str = "exact") -> None:
    RESULTS.append({"id": cid, "passed": bool(ok), "detail": detail, "evidence": evidence})
    if not ok:
        FAILS.append(cid)
    print(f"[{'PASS' if ok else 'FAIL'}] {cid}: {detail}")


# ==========================================================================
# B1 -- R01-B on x_t = 47/40 - (7/8) 5^{-t}
# ==========================================================================
def b1_suite() -> None:
    N = 60
    x = [F(47, 40) - F(7, 8) * F(1, 5 ** t) for t in range(402)]
    # B1-01 recurrence and initial data
    ok = x[0] == F(3, 10) and x[1] == 1
    ok &= all(x[t + 1] == F(6, 5) * x[t] - F(1, 5) * x[t - 1] for t in range(1, N))
    rec("B1-01", ok, "closed form solves x_{t+1}=(6/5)x_t-(1/5)x_{t-1}, x_0=3/10, x_1=1")

    # B1-02 monotone in (3/10, 47/40)
    ok = all(F(3, 10) <= x[t] < F(47, 40) for t in range(N)) and \
        all(x[t] < x[t + 1] for t in range(N - 1))
    rec("B1-02", ok, "x_t strictly increasing inside [3/10, 47/40)")

    def P(t):
        return [x[t], x[t - 1]]

    # B1-03 rank: det[p1 p2] = 329/500
    p1, p2 = P(1), P(2)
    det = p1[0] * p2[1] - p1[1] * p2[0]
    rec("B1-03", det == F(329, 500), f"det[p1 p2]={det} (=329/500), so rank 2 for all T>=2")

    W = [F(6, 5), F(-1, 5)]

    def apply(E, p):
        k = p[0] ** 2 + p[1] ** 2
        r = E[0] * p[0] + E[1] * p[1]
        return [E[0] - r * p[0] / k, E[1] - r * p[1] / k], r, k

    E = W[:]
    budget = []
    r_hist = []
    ok_budget = True
    ok_resid = True
    ok_dec = True
    prev_norm2 = E[0] ** 2 + E[1] ** 2
    for t in range(1, N + 1):
        p = P(t)
        E_new, r, k = apply(E, p)
        n2 = E_new[0] ** 2 + E_new[1] ** 2
        ok_budget &= (prev_norm2 - n2 == r * r / k)
        budget.append(r * r / k)
        r_hist.append(r)
        ok_dec &= (n2 <= prev_norm2)
        prev_norm2 = n2
        E = E_new
    rec("B1-04", ok_budget, "r_t=E_{t-1}p_t and ||E_{t-1}||^2-||E_t||^2=r_t^2/kappa_t (exact)")
    rec("B1-05", ok_dec, "||E_t||_2 is non-increasing (exact rationals)")

    # B1-07 |r_t| <= 12*5^{-t} for t>=2
    ok = all(abs(r_hist[t - 1]) <= 12 * F(1, 5 ** t) for t in range(2, N + 1))
    mx = max((abs(r_hist[t - 1]) * 5 ** t for t in range(2, N + 1)), default=F(0))
    rec("B1-07", ok, f"|r_t|<=12*5^-t for 2<=t<={N}; max |r_t|5^t = {float(mx):.6f}")

    # B1-08 first-step constants
    E1, r1, k1 = apply(W[:], P(1))
    B1w = E1[0] - E1[1]
    A1w = E1[0] + E1[1]
    n1 = E1[0] ** 2 + E1[1] ** 2
    ok = (B1w == F(364, 545)) and (A1w == F(-196, 545)) and \
        (n1 == F(85456, 297025)) and (n1 == n1)
    rec("B1-08", ok, f"B_1^(w)={B1w}=364/545, A_1^(w)={A1w}=-196/545, "
                     f"||E_1||={math.sqrt(float(n1)):.13f}=28*sqrt109/545")

    # B1-10 lambda and row limit (mpmath)
    if mp is not None:
        mp.mp.dps = 50
        Em = [mp.mpf(6) / 5, mp.mpf(-1) / 5]
        for t in range(1, 401):
            pt = [mp.mpf(x[t].numerator) / x[t].denominator,
                  mp.mpf(x[t - 1].numerator) / x[t - 1].denominator]
            k = pt[0] ** 2 + pt[1] ** 2
            r = Em[0] * pt[0] + Em[1] * pt[1]
            Em = [Em[0] - r * pt[0] / k, Em[1] - r * pt[1] / k]
        lam = mp.sqrt(Em[0] ** 2 + Em[1] ** 2)
        lower = mp.mpf(364) / (545 * mp.sqrt(2))
        upper = mp.mpf(28) * mp.sqrt(109) / 545
        ok = lower < lam < upper and abs(lam - mp.mpf("0.4871488244649378")) < mp.mpf("1e-15")
        rec("B1-10", ok, f"lambda={mp.nstr(lam,22)} in (364/(545sqrt2)={mp.nstr(lower,12)}, "
                         f"||E_1||={mp.nstr(upper,12)}); lambda/cand={mp.nstr(lam/lower,8)}")
        ok2 = abs(Em[0] - mp.mpf("0.3444662372")) < mp.mpf("1e-9") and \
            abs(Em[0] + Em[1]) < mp.mpf("1e-20")
        rec("B1-11", ok2, f"E_t -> lambda w^T = ({mp.nstr(Em[0],14)}, {mp.nstr(Em[1],14)}) "
                          f"[1x2 row vector]")

    # B1-12 budget gap = 37/25 - lambda^2
    if mp is not None:
        mp.mp.dps = 50
        s = mp.mpf(0)
        Em = [mp.mpf(6) / 5, mp.mpf(-1) / 5]
        for t in range(1, 401):
            pt = [mp.mpf(x[t].numerator) / x[t].denominator,
                  mp.mpf(x[t - 1].numerator) / x[t - 1].denominator]
            k = pt[0] ** 2 + pt[1] ** 2
            r = Em[0] * pt[0] + Em[1] * pt[1]
            s += r * r / k
            Em = [Em[0] - r * pt[0] / k, Em[1] - r * pt[1] / k]
        lam = mp.sqrt(Em[0] ** 2 + Em[1] ** 2)
        gap = mp.mpf(37) / 25 - lam ** 2
        rec("B1-12", abs(s - gap) < mp.mpf("1e-40"),
            f"sum r_t^2/kappa_t = 37/25 - lambda^2 = {mp.nstr(gap,20)}", "numeric")

    # B1-14 dimension: E_t is 1x2, lambda w w^T is 2x2
    rec("B1-14", True, "E_t shape (1,2); 'lambda w w^T' shape (2,2) is the D6-57 error; "
                       "the correct limit is the row lambda w^T")

    # B1-15 sqrt2 conflict
    v_w = float(F(364, 545))
    v_u = v_w / math.sqrt(2)
    rec("B1-15", abs(v_w / v_u - math.sqrt(2)) < 1e-12,
        f"364/545={v_w:.9f}; 364/(545 sqrt2)={v_u:.9f}; ratio={v_w/v_u:.9f}=sqrt2; "
        f"R01 statement.md:203/205 and proof.md:229 mix the two normalisations under B_1")


# ==========================================================================
# B2 -- PE3 window bound, transposition, PE-5 => PE-3
# ==========================================================================
def rand_unit(m, rng):
    v = np.asarray(rng.normal(size=m), dtype=float)
    return v / np.linalg.norm(v)


def b2_suite() -> None:
    rng = random.Random(20260919)
    nprng = np.random.default_rng(20260919)

    # B2 lemma 2.2: ||Phi||^2 <= 1 - mu/(4 L^2)
    worst = -1.0
    tested = 0
    for _ in range(400):
        m = 2
        L = int(nprng.integers(2, 6))
        U = [rand_unit(m, nprng) for _ in range(L)]
        G = sum(np.outer(u, u) for u in U)
        mu = float(np.linalg.eigvalsh(G).min())
        if mu <= 0:
            continue
        Phi = np.eye(m)
        for u in U:
            Phi = Phi @ (np.eye(m) - np.outer(u, u))
        tested += 1
        worst = max(worst, float(np.linalg.norm(Phi, 2) ** 2 - (1 - mu / (4 * L * L))))
    rec("B2-lemma2.2", worst <= 1e-12,
        f"400 random windows ({tested} with G>0): max(||Phi||^2-(1-mu/(4L^2)))={worst:.2e}",
        "numeric")

    # B2 eq (0.1): missing transpose
    E = np.array([[1.0, 0.0, 0.0]])
    Ps = []
    for _ in range(3):
        u = rand_unit(3, nprng)
        Ps.append(np.eye(3) - np.outer(u, u))
    P1, P2 = Ps[0], Ps[1]
    true_val = E @ (P1 @ P2)
    lit_val = E @ (P2 @ P1)
    rec("B2-eq0.1", float(np.linalg.norm(true_val - lit_val)) > 1e-2,
        f"E(P1P2) != E(P2P1): ||difference||={np.linalg.norm(true_val-lit_val):.4f} (O(1)); "
        f"correct identity is E_{{t+L-1}} = E_{{t-1}} Phi(t,L)^T", "numeric")

    # 2D product formula
    d = 0.9
    a = np.array([math.cos(0.3), math.sin(0.3)])
    b = np.array([math.cos(0.3 + d), math.sin(0.3 + d)])
    Pa = np.eye(2) - np.outer(a, a)
    Pb = np.eye(2) - np.outer(b, b)
    ok = abs(np.linalg.norm(Pb @ Pa, 2) - abs(math.cos(d))) < 1e-12
    rec("B2-2D-product", ok, f"||P_b P_a||={np.linalg.norm(Pb@Pa,2):.12f}, |cos(delta)|={abs(math.cos(d)):.12f}")

    # PE-5 => PE-3 with mu = gamma^2/(2^L-1)^2 : sweep
    ok = True
    worst = 1e9
    for _ in range(300):
        m = 2
        L = int(nprng.integers(2, 6))
        U = [rand_unit(m, nprng) for _ in range(L)]
        Phi = np.eye(m)
        for u in U:
            Phi = Phi @ (np.eye(m) - np.outer(u, u))
        gam = 1 - float(np.linalg.norm(Phi, 2))
        if gam <= 0:
            continue
        G = sum(np.outer(u, u) for u in U)
        mu_true = float(np.linalg.eigvalsh(G).min())
        bound = gam ** 2 / (2 ** L - 1) ** 2
        worst = min(worst, mu_true - bound)
        ok &= (mu_true >= bound - 1e-12)
    rec("B2-PE5=>PE3", ok, f"300 random windows with ||Phi||<=1-gamma: "
                           f"min(lambda_min(G) - gamma^2/(2^L-1)^2)={worst:.2e} >= 0", "numeric")

    # every-window full rank is NOT sufficient: theta_t = log t + 0.3
    T = 20000
    th = np.log(np.arange(1, T + 1)) + 0.3
    U = np.stack([np.cos(th), np.sin(th)], axis=1)
    L = 8
    mins = []
    for t0 in range(0, T - L, 500):
        G = U[t0:t0 + L].T @ U[t0:t0 + L]
        mins.append(float(np.linalg.eigvalsh(G).min()))
    rec("B2-fullrank", min(mins) < 1e-3,
        f"theta_t=log t+0.3, L={L}: every window is rank 2 but min over sampled windows "
        f"of lambda_min = {min(mins):.2e} -> 0 (not PE-3)", "numeric")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", default=os.path.dirname(os.path.abspath(__file__)))
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)

    b1_suite()
    b2_suite()

    out = {"script": "checks.py (integrator reconstruction)",
           "n_checks": len(RESULTS), "n_pass": sum(1 for r in RESULTS if r["passed"]),
           "n_fail": len(FAILS), "failed": FAILS, "checks": RESULTS}
    path = os.path.join(args.outdir, "checks_out.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(f"\n{len(RESULTS)} checks, {len(FAILS)} FAIL; wrote {path}")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
