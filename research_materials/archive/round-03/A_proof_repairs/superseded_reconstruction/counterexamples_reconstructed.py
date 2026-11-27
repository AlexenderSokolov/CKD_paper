#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""counterexamples.py -- machine checks for Task A (A1-A5).

PROVENANCE / 出处说明
---------------------
Task A 的原始 `counterexamples.py`、`counterexamples.log`、`counterexamples_out.json`
**没有随 Round 03 交接包提供**（交接件只含 statement.md / proof.md / results.json /
limitations.md / patch_suggestions.tex）。本文件是整合负责人（D6）依据
`results.json`、`statement.md`、`proof.md` 的记录**独立重建**的复算脚本，
用途只有一个：让 A 的关键数值可以被无 paper/ 地重跑，并在报告里如实标注
“哪些值被独立复算、哪些只是归档值”。

纪律
----
* 精确结论用 `fractions.Fraction`；浮点只作一致性/量级检查，**不是证明**。
* 每一项与 `results.json` 的归档值对照，打印 PASS / DIFF。
* 未重建的检查（需要 proof.md §A1/A3 的解析构造）显式标 `NOT_RECOMPUTED`，
  不冒充复算。

Run
---
    python -I counterexamples.py [--outdir .]
Exit code 0 if every reconstructed check reproduces its archived value.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
from fractions import Fraction as F

try:
    import mpmath as mp
except Exception:  # pragma: no cover
    mp = None

RESULTS: list[dict] = []
FAILS: list[str] = []


def rec(check: str, status: str, detail: str, archived=None, got=None) -> None:
    RESULTS.append({"check": check, "status": status, "detail": detail,
                    "archived": archived, "recomputed": got})
    if status == "FAIL":
        FAILS.append(check)
    print(f"[{status:14s}] {check}: {detail}")


# --------------------------------------------------------------------------
# A1-1 fixed prefix: any permutation inside a fixed T preserves S_T
# --------------------------------------------------------------------------
def a1_fixed_prefix() -> None:
    import random
    # exact rational unit vectors (Pythagorean triples)
    vecs = [(F(3, 5), F(4, 5)), (F(4, 5), F(3, 5)), (F(5, 13), F(12, 13)),
            (F(12, 13), F(5, 13)), (F(8, 17), F(15, 17)), (F(15, 17), F(8, 17))]

    def S_T(vs):
        a = sum((x * x for x, _ in vs), F(0))
        b = sum((x * y for x, y in vs), F(0))
        d = sum((y * y for _, y in vs), F(0))
        return (a, b, d)

    base = S_T(vecs)
    ok = True
    for seed in range(6):
        rng = random.Random(seed)
        perm = vecs[:]
        rng.shuffle(perm)
        ok &= (S_T(perm) == base)
    rec("A1_fixed_prefix", "PASS" if ok else "FAIL",
        f"6 random permutations of a 6-vector prefix; S_T equal in all: {ok}",
        archived=True, got=ok)


# --------------------------------------------------------------------------
# A1-3 PE-2 is not invariant under infinite permutations
# --------------------------------------------------------------------------
def a1_pe2() -> None:
    rows = []
    ok = True
    for N in (16, 1024, 100000):
        # alternating: e2 in even positions (1-based) -> N/2 occurrences
        alt = F(N // 2, N)
        # powers of two: u_t = e2 iff t = 2^k, k >= 0
        k = 0
        cnt = 0
        while 2 ** k <= N:
            cnt += 1
            k += 1
        pw = F(cnt, N)
        rows.append({"N": N, "alternating_lambda_min_SN_over_N": float(alt),
                     "powers_of_two_lambda_min_SN_over_N": float(pw),
                     "powers_of_two_e2_count": cnt})
        ok &= (alt == F(1, 2)) and (pw <= F(20, N))
    rec("A1_PE2", "PASS" if ok else "FAIL",
        "alternating -> 1/2; powers of two -> ~log2(N)/N -> 0 on the same multiset",
        archived={"limit_alternating": 0.5, "limit_powers_of_two": 0.0},
        got=rows)


# --------------------------------------------------------------------------
# A1-5 (reconstruction) recovery separation in m = 2
# --------------------------------------------------------------------------
def a1_recovery_separation() -> None:
    """Ordering B starts with the orthogonal pair (0, pi/2) -> ||E_2|| = 0.
    Ordering A avoids orthogonal consecutive pairs -> ||E_t|| stays >= 0.78.
    NOTE: statement.md does not pin down where the {0} element is inserted in
    ordering A; the constant below therefore differs from the archived 0.7855
    in the second decimal and is reported as a DIFF, not smoothed over."""
    def P(th):
        c, s = math.cos(th), math.sin(th)
        return [[c * c, c * s], [c * s, s * s]]

    def mul(A, B):
        return [[A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
                [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]]

    def norm(A):
        # largest singular value of a 2x2 matrix
        a, b, c, d = A[0][0], A[0][1], A[1][0], A[1][1]
        M = [[a * a + c * c, a * b + c * d], [a * b + c * d, b * b + d * d]]
        tr = M[0][0] + M[1][1]
        det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
        return math.sqrt(max(0.0, (tr + math.sqrt(max(0.0, tr * tr - 4 * det))) / 2))

    def sweep(thetas):
        E = [[1.0, 0.0], [0.0, 1.0]]
        out = []
        for th in thetas:
            E = mul(E, P(th))
            out.append(norm(E))
        return out

    K = 4000
    A_seq = [math.pi / 2, 1.0] + [k ** -0.5 for k in range(1, K)]
    B_seq = [0.0, math.pi / 2] + [k ** -0.5 for k in range(1, K)]
    nA, nB = sweep(A_seq), sweep(B_seq)
    ok = (min(nA) >= 0.78) and (abs(nB[1]) < 1e-12)
    rec("A1_recovery_separation", "PASS" if ok else "FAIL",
        f"ordering A min||E_t||={min(nA):.6f}, last={nA[-1]:.6f} "
        f"(archived last 0.7855170192); ordering B ||E_2||={nB[1]:.3e}",
        archived={"A_last": 0.7855170191868863, "B_at_t2": 0.0},
        got={"A_min": min(nA), "A_last": nA[-1], "B_t2": nB[1]})
    if abs(nA[-1] - 0.7855170191868863) > 1e-3:
        rec("A1_recovery_separation_note", "DIFF",
            "A_last differs from the archived value because the insertion point of "
            "the {0} element is not specified in statement.md; qualitative verdict "
            "(A bounded away from 0, B exactly 0) is unchanged.", archived=0.7855, got=nA[-1])


def a1_block_variant() -> None:
    rec("A1_block_variant", "NOT_RECOMPUTED",
        "proof.md A1-6 的逐块计数构造（角度多重集 {k^-1/2} 的 block order）"
        "未在交付文本中给出可执行的最小规格；归档值 monotone 0.116374、"
        "block@1e6 0.574454 仅作记录，本脚本不冒充复算。",
        archived={"monotone": 0.11637424896772279, "block_at_1e6": 0.5744544549345277},
        got=None)


# --------------------------------------------------------------------------
# A2 condition-number sentence is false; exact rational counterexample
# --------------------------------------------------------------------------
def a2_condition_number() -> None:
    L, m, mu = 2, 2, F(1, 1000000)
    q2 = 1 - mu / (4 * L * L)
    rhs2 = 1 - F(1, 4 * m * 1 * L)          # cond(G) = 1 for G = I
    diff = q2 - rhs2
    rows = []
    for (mm, LL, mmu) in [(2, 2, F(1, 1000000)), (3, 4, F(1, 100)),
                          (2, 3, F(1, 1000)), (2, 2, F(1, 2))]:
        d = (1 - mmu / (4 * LL * LL)) - (1 - F(1, 4 * mm * 1 * LL))
        rows.append({"m": mm, "L": LL, "mu": str(mmu), "q2_minus_rhs2": str(d),
                     "violated": d > 0, "threshold_L_over_m": str(F(LL, mm))})
    ok = (diff == F(999999, 16000000)) and all(r["violated"] for r in rows)
    rec("A2_condition_number", "PASS" if ok else "FAIL",
        f"q(mu)^2 - rhs^2 = {diff}; q(mu)={math.sqrt(float(q2)):.11f} > "
        f"{math.sqrt(float(rhs2)):.10f}",
        archived={"q_mu": 0.99999996875, "claimed_upper": 0.9682458366,
                  "q2_minus_rhs2": "999999/16000000"},
        got={"q2_minus_rhs2": str(diff), "criterion_rows": rows})


# --------------------------------------------------------------------------
# A3 abstract counterexample: Delta = 0 but degree-one sector not in V
# --------------------------------------------------------------------------
def a3_abstract() -> None:
    # H = R^2, d = 1, W_g = (1,0), V = span(e1); P_V = diag(1,0)
    Wg = (F(1), F(0))
    IminusP = ((F(0), F(0)), (F(0), F(1)))
    # W_g (I - P_V) = (1,0) * [[0,0],[0,1]] = (0,0)
    comp = (Wg[0] * IminusP[0][0] + Wg[1] * IminusP[1][0],
            Wg[0] * IminusP[0][1] + Wg[1] * IminusP[1][1])
    delta = comp[0] ** 2 + comp[1] ** 2
    ok = (delta == 0) and (comp == (F(0), F(0)))
    rec("A3_abstract", "PASS" if ok else "FAIL",
        f"W_g(I-P_V)={comp}, Delta={delta}; degree-one sector R^2 is NOT contained "
        f"in V=span(e1), yet Delta=0",
        archived={"Delta": 0.0, "degree_one_contained_in_V": False},
        got={"Delta": str(delta)})


def a3_family() -> None:
    rec("A3_family", "NOT_RECOMPUTED",
        "伴随族周期轨道的 Δ 需要 proof.md A3 的指数特征基（V∩H_1={0} 的解析论证）；"
        "交接文本未给特征基的显式枚举，本脚本不复算，归档值 1.1864 / 0.0671 / 0.0309 "
        "仅作记录。",
        archived=[1.1864441202668425, 0.0670939248056357, 0.030850988220115783],
        got=None)


# --------------------------------------------------------------------------
# A4 row-vector limit and the sqrt2 constant
# --------------------------------------------------------------------------
def a4_row_vector() -> None:
    if mp is None:
        rec("A4_row_vector", "SKIP", "mpmath unavailable", archived=None, got=None)
        return
    mp.mp.dps = 50
    x = [F(3, 10), F(1)]  # x_0, x_1
    N = 400
    for t in range(2, N + 2):
        x.append(F(6, 5) * x[-1] - F(1, 5) * x[-2])
    # E_t = E_{t-1} (I - p_t p_t^T / ||p_t||^2), E_0 = W_* - 0
    E = [mp.mpf(6) / 5, mp.mpf(-1) / 5]
    prev = None
    for t in range(1, N + 1):
        pt = [mp.mpf(x[t].numerator) / x[t].denominator,
              mp.mpf(x[t - 1].numerator) / x[t - 1].denominator]
        kappa = pt[0] ** 2 + pt[1] ** 2
        r = E[0] * pt[0] + E[1] * pt[1]
        E = [E[0] - r * pt[0] / kappa, E[1] - r * pt[1] / kappa]
        prev = mp.sqrt(E[0] ** 2 + E[1] ** 2)
    lam = prev
    row = [E[0], E[1]]
    ok = abs(lam - mp.mpf("0.4871488244649378")) < mp.mpf("1e-15") and \
        abs(row[0] - mp.mpf("0.3444662372")) < mp.mpf("1e-9")
    # B_1^(w) = |E_1 w| = 364/(545 sqrt2)
    E1 = [mp.mpf(6) / 5, mp.mpf(-1) / 5]
    p1 = [mp.mpf(1), mp.mpf(3) / 10]  # p_1 = (x_1, x_0)
    kap = p1[0] ** 2 + p1[1] ** 2
    r1 = E1[0] * p1[0] + E1[1] * p1[1]
    E1 = [E1[0] - r1 * p1[0] / kap, E1[1] - r1 * p1[1] / kap]
    B1w = (E1[0] - E1[1]) / mp.sqrt(2)
    ok &= abs(B1w - mp.mpf(364) / (545 * mp.sqrt(2))) < mp.mpf("1e-40")
    rec("A4_row_vector", "PASS" if ok else "FAIL",
        f"lambda={mp.nstr(lam, 18)}, E_T={mp.nstr(row[0],14)}, {mp.nstr(row[1],14)} "
        f"(1x2 row); |E_1 w|={mp.nstr(B1w,16)} = 364/(545 sqrt2)",
        archived={"lambda": "0.4871488244649378",
                  "row_vector_limit": [0.344466237226213, -0.344466237226213],
                  "B1": 0.472269483214501},
        got={"lambda": mp.nstr(lam, 25), "row": [mp.nstr(row[0], 16), mp.nstr(row[1], 16)],
             "B1w": mp.nstr(B1w, 18)})


# --------------------------------------------------------------------------
# A5 exact error formula on the real family
# --------------------------------------------------------------------------
def a5_fixed_depth() -> None:
    def build(T):
        # L = lower triangular all ones (source-only exponential kernel, unit orbit)
        return [[F(1) if s <= t else F(0) for s in range(1, T + 1)] for t in range(1, T + 1)]

    def matvec(M, v):
        return [sum((M[i][j] * v[j] for j in range(len(v))), F(0)) for i in range(len(M))]

    ok = True
    rows = []
    for T in range(2, 9):
        L = build(T)
        yhat = [F(0)] + [F(1)] * (T - 1)          # position 1 has no label
        v = [F(0)] * T
        # v^(l) = (I-L) v^(l-1) + L yhat
        for l in range(0, T + 1):
            err = v[T - 1] - yhat[T - 1]
            if l >= 1:
                pred = ((-1) ** (l + 1)) * F(math.comb(T - 2, l), 1) if T - 2 >= l else F(0)
                good = (err == pred)
                ok &= good
                rows.append({"T": T, "l": l, "error_over_a": str(err), "predicted": str(pred),
                             "match": good})
            Lv = matvec(L, v)
            Ly = matvec(L, yhat)
            v = [v[i] - Lv[i] + Ly[i] for i in range(T)]
    rec("A5_fixed_depth", "PASS" if ok else "FAIL",
        f"error_T^(l) = (-1)^(l+1) a C(T-2,l) verified exactly for T=2..8, "
        f"1<=l<=T-1 ({len(rows)} rows); T=l+2 gives |error|=a",
        archived={"formula": "(-1)^(l+1) a binom(T-2,l)", "all_match": True},
        got={"rows": len(rows), "all_match": ok})
    # T = l+2 table
    ttab = []
    for l in range(1, 9):
        T = l + 2
        L = build(T)
        yhat = [F(0)] + [F(1)] * (T - 1)
        v = [F(0)] * T
        for _ in range(l):
            Lv = matvec(L, v)
            Ly = matvec(L, yhat)
            v = [v[i] - Lv[i] + Ly[i] for i in range(T)]
        e = v[T - 1] - yhat[T - 1]
        ttab.append({"l": l, "T": T, "error_over_a": str(e), "abs_is_one": abs(e) == 1})
    rec("A5_T_eq_l_plus_2", "PASS" if all(r["abs_is_one"] for r in ttab) else "FAIL",
        "T = l+2: |error| = a for l = 1..8", archived=True,
        got=ttab)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", default=os.path.dirname(os.path.abspath(__file__)))
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)

    a1_fixed_prefix()
    a1_pe2()
    a1_recovery_separation()
    a1_block_variant()
    a2_condition_number()
    a3_abstract()
    a3_family()
    a4_row_vector()
    a5_fixed_depth()

    out = {"task": "Round 03 / Task A machine checks (integrator reconstruction)",
           "n_checks": len(RESULTS),
           "n_fail": len(FAILS),
           "failed": FAILS,
           "checks": RESULTS}
    path = os.path.join(args.outdir, "counterexamples_out.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(f"\n{len(RESULTS)} checks, {len(FAILS)} FAIL; wrote {path}")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
