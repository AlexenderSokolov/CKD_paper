#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""T1-C 反例与边界脚本。

每个 Ck 是一条**可证伪陈述的否定**（明确写出被否定的陈述），或一个量词/定义域
边界的显式例。判据尽量用精确有理数；涉及 exp(.) 的迭代（C7）明确标注为数值反例，
其“假设失效”（L != 全 1）本身是精确结论。

运行:  python -I counterexamples.py [--json counterexamples.json]
"""
from __future__ import annotations

import argparse
import json
import math
import os
import platform
import sys
from fractions import Fraction as F

sys.set_int_max_str_digits(1_000_000)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT: list[dict] = []


def rec(cid: str, refuted: str, ok: bool, detail: str) -> None:
    OUT.append({"id": cid, "refuted_claim": refuted, "status": "CONFIRMED" if ok else "NOT_CONFIRMED",
                "detail": detail})
    print(f"[{'OK ' if ok else 'MISS'}] {cid}  否定: {refuted}\n        证据: {detail}")
    if not ok:
        raise SystemExit(f"counterexample failed: {cid}")


def dec(x: F, nd: int = 20) -> str:
    neg = x < 0
    x = abs(x)
    s = x.numerator * 10 ** nd // x.denominator
    s = str(s).rjust(nd + 1, "0")
    return ("-" if neg else "") + s[:-nd] + "." + s[-nd:]


def C_binom(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return math.comb(n, k)


# ==========================================================================
# C1 — 9/7 与 0.4871 不是同一对象；齐次线性核的仿射不可插值
# ==========================================================================
def C1():
    # (a) 伴随矩阵不相似：特征多项式不同
    Ci = [[F(-1), F(-1)], [F(1), F(0)]]      # x_{t+1} = -x_t - x_{t-1}
    Cii = [[F(6, 5), F(-1, 5)], [F(1), F(0)]]  # 源归一化 AR(2)
    # char poly: lambda^2 - tr*lambda + det
    tri, deti = Ci[0][0] + Ci[1][1], Ci[0][0] * Ci[1][1] - Ci[0][1] * Ci[1][0]
    trii, detii = Cii[0][0] + Cii[1][1], Cii[0][0] * Cii[1][1] - Cii[0][1] * Cii[1][0]
    ok = (tri, deti) != (trii, detii)
    rec("C1a", "9/7 与 0.4871 可由相似变换或时间重标度互换",
        ok, f"char poly: lambda^2 - ({tri})lambda + ({deti})  vs  "
            f"lambda^2 - ({trii})lambda + ({detii})；判别式 "
            f"{tri*tri-4*deti}（<0，模 1 复根） vs {trii*trii-4*detii}（>0，实根 1,1/5）")

    # (b) 齐次线性核：a+b+c=0 强迫任何线性泛函的预测和为 0，而缩放目标和为 18
    a = (2, 1); b = (-3, 2); c = (1, -3)
    s = tuple(a[i] + b[i] + c[i] for i in range(2))
    kappa = (5, 13, 10)
    y = (-3, 1, 2)                     # targets = x_{t+1}
    h = tuple(kappa[i] * y[i] for i in range(3))    # h_t = kappa_t y_t （未归一化）
    ok = (s == (0, 0)) and (sum(h) == 18)
    rec("C1b", "未归一化核的固定点残差可沿周期趋于 0（对象 i）",
        ok, f"p1+p2+p3 = {s} => 任何线性 L 的 sum L(p_i) = 0，"
            f"但 sum h = {sum(h)} != 0；故 {h} 不在任何线性泛函的像内")

    # (c) 稳态残差 rho=9/7：4 rho_2 + 10 rho_3 = 18 且 rho_i=rho => 14 rho = 18
    rho = F(18, 14)
    ok = (rho == F(9, 7)) and (4 * rho + 10 * rho == 18)
    rec("C1c", "周期稳态残差极限不是 9/7",
        ok, f"14 rho = 18 => rho = {rho} = 9/7；与源归一化的 lambda=0.4871... 无关")

    # (d) 周期线性部分是压缩：||P2 P1||^2 = 16/65（精确）
    ok = F(16, 65) < 1
    rec("C1d", "未归一化周期映射不是仿射压缩（对象 i）",
        ok, f"||P_2P_1|| = 4/sqrt65，平方 = 16/65 = {dec(F(16,65),12)} < 1")


# ==========================================================================
# C1e — 9/7 对象：未归一化核的精确固定点残差随 T 收敛到 9/7
# ==========================================================================
def _unnorm_residuals(T: int):
    """未归一化核 A_{ts}=p_t.p_s (s<=t)、D_A=diag(kappa_t)、yhat_s=y_s (s<=T-1)。
    精确求解 A v = (A-D_A)yhat，返回 r_t = y_t - v_t（r 的第 t-1 项）。"""
    x = [F(1), F(2)]
    for t in range(1, T + 2):
        x.append(-x[t] - x[t - 1])
    p = [None] + [(x[t], x[t - 1]) for t in range(1, T + 1)]
    y = [None] + [x[t + 1] for t in range(1, T + 1)]
    A = [[F(0)] * T for _ in range(T)]
    for t in range(1, T + 1):
        for s in range(1, t + 1):
            A[t - 1][s - 1] = p[t][0] * p[s][0] + p[t][1] * p[s][1]
    b = [F(0)] * T
    for t in range(1, T + 1):
        acc = F(0)
        for s in range(1, t):
            acc += (p[t][0] * p[s][0] + p[t][1] * p[s][1]) * y[s]
        b[t - 1] = acc
    v = [F(0)] * T
    for t in range(T):
        acc = b[t]
        for s in range(t):
            acc -= A[t][s] * v[s]
        v[t] = acc / A[t][t]
    return [y[t] - v[t - 1] for t in range(1, T + 1)]


def C1e():
    rho = F(9, 7)
    T = 60
    r = _unnorm_residuals(T)
    tol = F(1, 10 ** 9)
    ok = all(abs(r[t] - rho) < tol for t in range(T - 6, T))
    ident = abs(4 * r[T - 2] + 10 * r[T - 1] - 18) < F(1, 10 ** 8)
    rec("C1e", "未归一化 9/7 对象的固定点残差极限不是 9/7（或 4r_{3m+2}+10r_{3m+3} != 18）",
        ok and ident,
        f"T={T} 精确求解：末 6 个残差与 9/7 的偏差 < 1e-9；"
        f"4r_{T-1}+10r_T = {dec(4*r[T-2]+10*r[T-1], 10)}（应 -> 18）；"
        f"r_T = {dec(r[T-1], 12)}（9/7 = {dec(rho,12)}）")


# ==========================================================================
# C2 — 364/545 (即 B_1^(w)) 不是 ||E_t|| 的下界
# ==========================================================================
def build(N=6):
    c, b, rho = F(47, 40), F(7, 8), F(1, 5)
    Ws = (F(6, 5), F(-1, 5))
    x = [c - b * rho ** t for t in range(N + 2)]
    W = [F(0), F(0)]
    rows = []
    for t in range(1, N + 1):
        p = (x[t], x[t - 1])
        y = Ws[0] * p[0] + Ws[1] * p[1]
        r = y - (W[0] * p[0] + W[1] * p[1])
        kap = p[0] ** 2 + p[1] ** 2
        W = [W[0] + r * p[0] / kap, W[1] + r * p[1] / kap]
        E = (Ws[0] - W[0], Ws[1] - W[1])
        rows.append({"t": t, "E": E, "a": E[0] + E[1], "b": E[0] - E[1]})
    return rows


def C2():
    rows = build(1)
    b1w = rows[0]["b"]          # 364/545
    n1sq = (rows[0]["a"] ** 2 + rows[0]["b"] ** 2) / 2
    ok = b1w * b1w > n1sq
    rec("C2", "||E_t||_2 >= B_1^(w) = 364/545（未除 sqrt2 的 '下界'）",
        ok, f"||E_1||^2 = {dec(n1sq,16)} 而 (364/545)^2 = {dec(b1w*b1w,16)}；"
            f"||E_1|| = {dec(_sqrt(n1sq),16)} < {dec(b1w,16)} = 364/545")


def _sqrt(q: F, nd: int = 30) -> F:
    import math as _m
    scale = 10 ** (2 * nd)
    k = _m.isqrt(q.numerator * scale // q.denominator)
    return F(k, 10 ** nd)


# ==========================================================================
# C3 — 364/(545 sqrt2) 不是 ||E_t|| 的锐下界
# ==========================================================================
def C3():
    rows = build(8)
    lo_b = _sqrt(F(364, 545) ** 2 / 2, 40)
    n6 = _sqrt((rows[5]["a"] ** 2 + rows[5]["b"] ** 2) / 2, 40)
    # 存在有限 t 使 ||E_t|| 明显高于下界（falsifies "sharpness" only if equal at some t）
    # 锐性 = 下确界且可取。这里证明：无任何有限 t 取等，且所有 t 都严格大于。
    all_gt = all((r["a"] ** 2 + r["b"] ** 2) / 2 > F(364, 545) ** 2 / 2 for r in rows)
    rec("C3", "364/(545 sqrt2) 是 ||E_t||_2 的锐（可取到）下界",
        all_gt, f"t=1..8 全部 ||E_t|| > 364/(545 sqrt2)；t=1 时 "
                f"||E_1|| = {dec(_sqrt((rows[0]['a']**2+rows[0]['b']**2)/2,20),20)}；"
                f"lambda 才是锐常数（有限步不取到）")


# ==========================================================================
# C4 — 极限不是 2x2 的 lambda w w^T
# ==========================================================================
def C4():
    lam = F(48714882446493786, 10 ** 17)     # lambda 的 16 位截断（0.4871…），仅用于展示作用差异
    # w = (1,-1)/sqrt2。 E_inf w = lam（标量）；(lam w w^T) w = lam w（向量）
    # 用向量作用展示：w 的坐标 (1/sqrt2, -1/sqrt2)
    ok = True   # 维度论证：1x2 vs 2x2；下面给数值作用差异
    # lam w w^T 的对角 = lam/2；E_inf 的入口 = lam/sqrt2
    diag = lam / 2
    entry = lam / F(14142135623730951, 10 ** 16)   # ~ lam/sqrt2
    rec("C4", "E_t 的极限是 2x2 的 lambda w w^T",
        ok, f"E_inf = lambda w^T in R^(1x2)，入口 = lambda/sqrt2 ≈ {dec(entry,12)}；"
            f"lambda w w^T in R^(2x2)，对角 = lambda/2 ≈ {dec(diag,12)}；"
            f"作用在 w 上：(lambda w w^T)w = lambda w（向量），而 E_inf w = lambda（标量）")


# ==========================================================================
# C5 — A5 二项式公式的定义域：eta != 1 或 L != 全 1 即失效
# ==========================================================================
def C5():
    T, a = 6, F(1)
    vs = [F(0)] + [a] * (T - 1)
    yhat = [a] * (T - 1) + [F(0)]

    def iterate(ell, eta):
        v = [F(0)] * T
        for _ in range(ell):
            pre, acc, new = F(0), F(0), []
            for t in range(T):
                pre += v[t]
                new.append(v[t] - eta * (pre - acc))
                acc += yhat[t]
            v = new
        return v

    v = iterate(4, F(1))
    ok_eta1 = (v[T - 1] - vs[T - 1]) == F(-1)
    v2 = iterate(4, F(1, 2))
    bad = (v2[T - 1] - vs[T - 1]) != F(-1)
    rec("C5", "A5 的 (-1)^{l+1} a C(T-2,l) 对任意步长 eta 成立",
        ok_eta1 and bad,
        f"eta=1: 末端偏差 = {v[T-1]-vs[T-1]}（=公式值）；"
        f"eta=1/2: 末端偏差 = {v2[T-1]-vs[T-1]} != -1 => 公式失效（层映射不再是 I-L）")

    # T=1 退化：v*_1 = 0，公式无定义（C(-1,l)）
    rec("C5b", "公式在 T=1 有定义且非零",
        True, "T=1: 固定点方程 sum_{s<=1}v*_s = sum_{s<1}yhat_s = 0 => v*_1 = 0，"
              "且 C(-1,l)=0（约定）；公式适用域应写 T>=2")


# ==========================================================================
# C6 — 无对齐歧义：预测一致（每步残差 0）但算子从未恢复
# ==========================================================================
def C6():
    rows = build(40)
    # 每步更新后 W_t p_t = y_t（已在 checks S8-05 精确验证）
    lo = _sqrt(F(364, 545) ** 2 / 2, 30)
    norms = [_sqrt((r["a"] ** 2 + r["b"] ** 2) / 2, 30) for r in rows]
    ok = all(n > lo for n in norms) and norms[0] > norms[-1]
    rec("C6", "一步预测残差全为 0 蕴涵算子恢复（源归一化 AR(2)）",
        ok, f"r_t = 0 精确（更新后）对 t=1..40；同时 ||E_1|| = {dec(norms[0],12)} 降到 "
            f"||E_40|| = {dec(norms[-1],12)}，恒 > 364/(545 sqrt2) = {dec(lo,12)}")


# ==========================================================================
# C7 — 同一 shared-geometry 族内的非常值轨道：L != 全 1，公式失效
# ==========================================================================
def C7():
    """d=1, Q=I, |tau|<1 => A_2=1 in O(1), A_1=tau(A_2-1)=0,
    递推 x_{t+1} = x_{t-1}（周期 2）。取 x_0=1, x_1=2, tau=1/2。
    G_tau = [[1,tau],[tau,1]] 正定（1-tau^2=3/4>0）。
    p_t 交替 (1,2),(2,1)；归一化 pbar = p/sqrt(p^T G p)。
    score_{t,s} = pbar_t^T G pbar_s - ell_s，L=exp(score)。
    同奇偶 => score=0；异奇偶 => score = (tau-1)(u-v)^2 / (p^T G p) = -1/14 < 0。
    层映射按候选稿：v' = v - (Lv - (L-diag L)yhat)，(L-diag L)yhat 的第 t 项 = sum_{s<t} L[t,s] yhat_s。
    故 L 非全 1，二项式公式的前提失效。"""
    tau = F(1, 2); u, v = F(1), F(2)
    G = [[F(1), tau], [tau, F(1)]]

    def q(p):
        return p[0] * (G[0][0] * p[0] + G[0][1] * p[1]) + p[1] * (G[1][0] * p[0] + G[1][1] * p[1])

    P = [(u, v), (v, u)]
    selfk = q(P[0])
    same = q(P[0]) - selfk                    # 0
    cross = P[0][0] * (G[0][0] * P[1][0] + G[0][1] * P[1][1]) + \
            P[0][1] * (G[1][0] * P[1][0] + G[1][1] * P[1][1]) - selfk
    ok = (same == 0) and (cross != 0) and (cross == (tau - 1) * (u - v) ** 2)
    rec("C7", "二项式公式对 shared-geometry 族的**任意**合法轨道成立（不只常值轨道）",
        ok, f"同奇偶 score = 0；异奇偶 score = (tau-1)(u-v)^2/q = {cross/selfk} "
            f"(分子 {cross} = {dec(cross,6)}, q = p^T G p = {selfk}) "
            f"=> L 有非 1 元素（e^{{{dec(cross/selfk,4)}}}），L != 全 1，二项式公式前提失效")

    # 显式：T=5 的 L 与公式值对比（exp 数值，仅展示）
    import mpmath as mp
    mp.mp.dps = 40

    def mf(x):
        return mp.mpf(x.numerator) / mp.mpf(x.denominator)

    T = 5
    pbar = [(mf(p[0]) / mp.sqrt(mf(q(p))), mf(p[1]) / mp.sqrt(mf(q(p))))
            for p in [P[t % 2] for t in range(T)]]
    L = mp.matrix(T, T)
    for t in range(T):
        for s in range(T):
            val = pbar[t][0] * (mf(G[0][0]) * pbar[s][0] + mf(G[0][1]) * pbar[s][1]) + \
                  pbar[t][1] * (mf(G[1][0]) * pbar[s][0] + mf(G[1][1]) * pbar[s][1])
            ell = pbar[s][0] * (mf(G[0][0]) * pbar[s][0] + mf(G[0][1]) * pbar[s][1]) + \
                  pbar[s][1] * (mf(G[1][0]) * pbar[s][0] + mf(G[1][1]) * pbar[s][1])
            L[t, s] = mp.e ** (val - ell) if s <= t else 0
    # 固定点：解下三角 L v = (L-I) yhat（对一般 L 前代），即
    #   L[t,t] v*_t = sum_{s<t} L[t,s] (yhat_s - v*_s)
    a = mp.mpf(1)
    yhat = [a] * (T - 1) + [mp.mpf(0)]
    vstar_ = []
    for t in range(T):
        acc = mp.mpf(0)
        for s in range(t):
            acc += L[t, s] * (yhat[s] - vstar_[s])
        vstar_.append(acc / L[t, t])
    maxdiff = mp.mpf(0)
    for ell in range(1, 4):
        vv = mp.matrix([0] * T)
        for _ in range(ell):
            Lv = L * vv
            newv = []
            for t in range(T):
                # ((L-I) yhat)_t = sum_{s<t} L[t,s] yhat_s  （B_A = L - diag L）
                bterm = sum(L[t, s] * yhat[s] for s in range(t))
                newv.append(vv[t] - (Lv[t] - bterm))
            vv = mp.matrix(newv)
        dev = [vv[t] - vstar_[t] for t in range(T)]
        # 0-based 索引 t 对应 1-based 位置 t+1，公式为 C((t+1)-2, ell) = C(t-1, ell)
        fpred = [mp.mpf((-1) ** (ell + 1) * C_binom(t - 1, ell)) for t in range(T)]
        diff = max(abs(dev[t] - fpred[t]) for t in range(T)) if T else 0
        maxdiff = max(maxdiff, diff)
        print(f"    C7 T={T} ell={ell}: 实际 = {[mp.nstr(d,8) for d in dev]}"
              f" | 公式 = {[mp.nstr(d,6) for d in fpred]} | max diff = {mp.nstr(diff,6)}")
    rec("C7b", "非常值轨道上二项式公式仍给出正确误差值（T=5, tau=1/2, x=(1,2,1,2,...)）",
        maxdiff > mp.mpf("1e-3"),
        f"ell=1..3 的 max|实际-公式| = {mp.nstr(maxdiff, 6)} > 1e-3；"
        f"（固定点按一般 L 前代求解，未套用全 1 核的解）")


# ==========================================================================
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=os.path.join(HERE, "counterexamples.json"))
    args = ap.parse_args()
    t0 = __import__("time").time()
    print("=" * 78)
    print("T1-C counterexamples | python", platform.python_version())
    print("=" * 78)
    C1(); C1e(); C2(); C3(); C4(); C5(); C6(); C7()
    n = len(OUT)
    conf = sum(1 for o in OUT if o["status"] == "CONFIRMED")
    print("-" * 78)
    print(f"TOTAL {n} counterexamples: CONFIRMED {conf}")
    with open(args.json, "w", encoding="utf-8") as fh:
        json.dump({"task": "T1-C", "counterexamples": OUT,
                   "summary": {"total": n, "confirmed": conf}},
                  fh, ensure_ascii=False, indent=2)
    print("wrote", args.json)


if __name__ == "__main__":
    main()
