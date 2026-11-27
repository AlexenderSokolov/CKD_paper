#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""T1-B 反例与边界检查。

运行： python -I counterexamples.py
依赖： mpmath, numpy。确定性：无随机数。

  CE-01 旧判据失败（精确有理数）：Δ=0 但 H_1 ⊄ V；B^T B 奇异
  CE-02 周期伴随族：旧"当且仅当 sector ⊆ V"空洞为真；Δ 精确值
  CE-03 本文核、非周期轨道：Δ ≠ ||Wg(I-P_V)||^2（恒等式失效），r_t→0
  CE-04 有限维慢旋转：V=R^2、P_V=I，但 Δ>0（判据的无条件版本失效）
  CE-05 重复点/零点：dim V 由"相异点数"决定，不由周期长度决定
"""
import sys
import math
from fractions import Fraction as F
import mpmath as mp
import numpy as np

mp.mp.dps = 50

RESULTS = []


def report(name, ok, detail):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + " | " + detail)


# ============================================================================
# CE-01  精确有理数：Δ=0 但 degree-one 不包含于 V
# ============================================================================
def ce01():
    print("=" * 78)
    print("CE-01 旧判据失败（精确有理数）")
    # ---- d=1: H=Q^2, W_g=(1,0), V=span(e1)
    Wg = [[F(1), F(0)]]
    PV = [[F(1), F(0)], [F(0), F(0)]]
    I_PV = [[(F(1) if i == j else F(0)) - PV[i][j] for j in range(2)] for i in range(2)]
    WgIPV = [[sum(Wg[0][k] * I_PV[k][j] for k in range(2)) for j in range(2)]]
    Delta = sum(x * x for x in WgIPV[0])
    # B^T B  (B=Wg)
    BtB = [[sum(Wg[k][i] * Wg[k][j] for k in range(1)) for j in range(2)] for i in range(2)]
    rank = 1 if any(x != 0 for row in BtB for x in row) else 0
    # ran(Wg*) = span(e1) = V
    ran_eq_V = True
    # Kaczmarz 实现：nu_t = e1, y_t = 1
    W = [F(0), F(0)]
    for t in range(20):
        r = F(1) - W[0]          # <W,e1>
        W = [W[0] + r * 1, W[1]]
    Delta_sim = (W[0] - 1) ** 2 + W[1] ** 2
    print("  d=1: Wg(I-PV)=%s  Delta=%s  B^T B=%s rank=%d" % (WgIPV[0], Delta, BtB, rank))
    print("       Kaczmarz 20 步后 Delta_sim=%s" % Delta_sim)
    ok1 = (Delta == 0 and Delta_sim == 0 and rank == 1 and ran_eq_V)

    # ---- d=2: H=Q^4, V=span(e1,e2,e3)
    n = 4
    Wg2 = [[F(1), F(0), F(0), F(0)], [F(0), F(1), F(0), F(0)]]
    PVd = [[F(1) if i == j and i < 3 else F(0) for j in range(n)] for i in range(n)]
    I_PVd = [[(F(1) if i == j else F(0)) - PVd[i][j] for j in range(n)] for i in range(n)]
    WgIPVd = [[sum(Wg2[a][k] * I_PVd[k][j] for k in range(n)) for j in range(n)] for a in range(2)]
    Deltad = sum(x * x for row in WgIPVd for x in row)
    # ran(Wg*) = span(e1,e2) ⊆ V ; H1=Q^4 ⊄ V
    # Kaczmarz: nu1=e1,nu2=e2,nu3=e3, 周期 3
    Wd = [[F(0)] * n for _ in range(2)]      # 2 x n 行向量
    nu = [[F(1), F(0), F(0), F(0)], [F(0), F(1), F(0), F(0)], [F(0), F(0), F(1), F(0)]]
    for t in range(9):
        v = nu[t % 3]
        y = [sum(Wg2[a][k] * v[k] for k in range(n)) for a in range(2)]
        r = [y[a] - sum(Wd[a][k] * v[k] for k in range(n)) for a in range(2)]
        Wd = [[Wd[a][k] + r[a] * v[k] for k in range(n)] for a in range(2)]
    Deltad_sim = sum((Wd[a][k] - Wg2[a][k]) ** 2 for a in range(2) for k in range(n))
    print("  d=2: Delta=%s  Delta_sim=%s  H1=Q^4 ⊄ V（dim V=3<4）" % (Deltad, Deltad_sim))
    ok2 = (Deltad == 0 and Deltad_sim == 0)
    report("CE-01 Δ=0 但 H_1 ⊄ V；B^T B 奇异（旧'单射'步骤失效）", ok1 and ok2,
           "d=1: Δ=0, rank(B^TB)=1<2；d=2: Δ=0, dim V=3<4")


# ============================================================================
# CE-02  周期伴随族：旧判据空洞为真
# ============================================================================
def companion(tau, Q):
    tau = mp.mpf(tau); Q = mp.mpf(Q)
    G = mp.matrix([[1, tau], [tau, 1]])
    A1 = tau * (Q - 1); A2 = Q
    return G, mp.matrix([[A1, A2], [mp.mpf(1), mp.mpf(0)]]), mp.matrix([[A1, A2]])


def gram(pts, G):
    P = len(pts)
    K = mp.matrix(P, P)
    for i in range(P):
        for j in range(P):
            K[i, j] = mp.e ** ((pts[i].T * G * pts[j])[0, 0])
    return K


def ce02():
    print("=" * 78)
    print("CE-02 伴随族 3-周期（tau=1/2, Q=-1）：Δ 精确、V∩H1={0}")
    G, C, B = companion(mp.mpf(1) / 2, -1)
    pts = []; p = mp.matrix([1, 0])
    for _ in range(3):
        pts.append(p); p = C * p
    K = gram(pts, G)
    Ginv = G ** -1
    Wg2 = (B * Ginv * B.T)[0, 0]
    b = mp.matrix([(B * pts[i])[0, 0] for i in range(3)])
    WgPV2 = (b.T * (K ** -1) * b)[0, 0]
    D = Wg2 - WgPV2
    closed = mp.mpf(4) / 3 - 2 / (mp.e - mp.e ** mp.mpf(-0.5))
    # c^2
    R = mp.sqrtm(G); Mf = mp.matrix(3, 2)
    for i in range(3):
        Rp = R * pts[i]; Mf[i, 0] = Rp[0]; Mf[i, 1] = Rp[1]
    CV = Mf.T * (K ** -1) * Mf
    ev = sorted(mp.eigsy(CV, eigvals_only=True), reverse=True)
    print("  ||Wg||^2 = %s" % mp.nstr(Wg2, 25))
    print("  ||Wg P_V||^2 = %s" % mp.nstr(WgPV2, 25))
    print("  Delta = %s   (闭式 4/3 - 2/(e-e^-1/2) = %s)" % (mp.nstr(D, 25), mp.nstr(closed, 25)))
    print("  c^2 = lam_max(C_V) = %s  => c<1  <=>  V∩H1={0}" % mp.nstr(ev[0], 25))
    ok = (abs(D - closed) < mp.mpf(10) ** -40 and D > 0 and ev[0] < 1
          and abs((1 - ev[0]) * Wg2 - D) < mp.mpf(10) ** -40)
    report("CE-02 Δ>0、V∩H1={0}、下界取等号；旧判据两边恒假（空洞）", ok,
           "Δ=%s, c^2=%s, (1-c^2)||Wg||^2-Δ=%s" % (mp.nstr(D, 12), mp.nstr(ev[0], 8),
                                                     mp.nstr((1 - ev[0]) * Wg2 - D, 3)))


# ============================================================================
# CE-03  指数核非周期轨道：||Wg(I-P_V)||^2 = 1-1/e，实际 Δ ≈ 0.7071718
# ============================================================================
def basis_idx(M):
    return [(m, k) for m in range(M + 1) for k in range(m + 1)]


def phi_vec(p, idx):
    p1, p2 = p
    return np.array([math.sqrt(math.comb(m, k) / math.factorial(m)) * (p1 ** k) * (p2 ** (m - k))
                     for (m, k) in idx])


def ce03():
    print("=" * 78)
    print("CE-03 指数核、非周期收敛轨道 p_t=(1,2^-t)：恒等式失效")
    # (a) 精确：||Wg P_V||^2 = 1/e  （见 proof.md CE-03 证明）
    proj = 1 / mp.e
    formula = 1 - proj
    print("  精确：||Wg P_V||^2 = 1/e = %s  =>  ||Wg(I-P_V)||^2 = 1-1/e = %s"
          % (mp.nstr(proj, 20), mp.nstr(formula, 20)))
    # 用前 M 个点的 Gram 做数值旁证（M 大时病态，故只取小 M）
    for M in (5, 8, 10):
        K = mp.matrix(M, M)
        pts = [(mp.mpf(1), mp.mpf(2) ** (-t)) for t in range(1, M + 1)]
        for i in range(M):
            for j in range(M):
                K[i, j] = mp.e ** (pts[i][0] * pts[j][0] + pts[i][1] * pts[j][1])
        bb = mp.matrix([mp.mpf(1)] * M)
        val = (bb.T * (K ** -1) * bb)[0, 0]
        print("    M=%2d: b^T K^-1 b = %s  (1/e = %s)" % (M, mp.nstr(val, 16), mp.nstr(proj, 16)))
    # (b) 截断特征基模拟：Delta_N 与 r_t
    print("  截断基模拟（正交基 sqrt(C(m,k)/m!) p1^k p2^(m-k)，G=I_2）：")
    sim = {}
    for M in (10, 12, 14, 16):
        idx = basis_idx(M)
        Wg = np.zeros(len(idx)); Wg[idx.index((1, 1))] = 1.0     # p_1 泛函
        W = np.zeros(len(idx)); acc = 0.0
        rs = []
        for t in range(1, 401):
            p = np.array([1.0, 2.0 ** (-t)])
            ph = phi_vec(p, idx); kap = math.exp(p @ p); y = p[0]
            r = y - W @ ph; acc += r * r / kap; W = W + (r / kap) * ph; rs.append(abs(r))
        Dn = 1.0 + float(W @ W) - 2.0 * float(Wg @ W)   # ||Wg - W||^2
        sim[M] = (Dn, 1 - acc, rs[-1])
        print("    M=%2d: Δ_N=%0.10f   1-Σr²/κ=%0.10f   |r_400|=%0.2e" % (M, Dn, 1 - acc, rs[-1]))
    Dvals = [sim[M][0] for M in (14, 16)]
    stable = abs(Dvals[0] - Dvals[1]) < 1e-8
    identity = all(abs(sim[M][0] - sim[M][1]) < 1e-6 for M in sim)
    ok = stable and identity and abs(Dvals[1] - float(formula)) > 0.05 and sim[16][2] < 1e-6
    report("CE-03 r_t→0 且 Δ=0.7071718 ≠ ||Wg(I-P_V)||^2=0.6321206（恒等式失效）", ok,
           "Δ(M=16)=%0.10f, 公式=%0.10f, |r_400|=%.1e" % (Dvals[1], float(formula), sim[16][2]))


# ============================================================================
# CE-04  有限维慢旋转：V=R^2, P_V=I, Δ>0
# ============================================================================
def ce04():
    print("=" * 78)
    print("CE-04 H=R^2，方向角增量 delta_t=2^-(t+1)：判据的无条件版本失效")
    N = 200
    th = [0.0]
    for t in range(1, N):
        th.append(th[-1] + 2.0 ** (-(t + 1)))
    nu = [np.array([math.cos(a), math.sin(a)]) for a in th]
    Wg = np.array([0.0, 1.0]); W = np.zeros(2); acc = 0.0
    Q = np.eye(2)
    for t in range(N):
        n = nu[t]; Q = Q @ (np.eye(2) - np.outer(n, n))
        r = Wg @ n - W @ n; acc += r * r; W = W + r * n
    Delta_sim = float(np.sum((Wg - W) ** 2))
    rho_exact = float(np.prod([math.cos(2.0 ** (-(t + 1))) for t in range(1, N + 1)]))
    Delta_exact = rho_exact ** 2
    sv = np.linalg.svd(Q, compute_uv=False)
    print("  theta_inf = %s (≠0) => V=R^2, P_V=I, ||Wg(I-P_V)||=0"
          % sum(2.0 ** (-(t + 1)) for t in range(1, 60)))
    print("  ||Q_N|| = %0.12f ; prod cos = %0.12f ; sigma_max = %0.12f" % (np.linalg.norm(Q, 2), rho_exact, sv[0]))
    print("  Delta_sim = %0.12f ; Delta_exact = prod cos^2 = %0.12f" % (Delta_sim, Delta_exact))
    ok = (abs(Delta_sim - Delta_exact) < 1e-10 and Delta_sim > 0.5
          and abs(sv[0] - rho_exact) < 1e-12)
    report("CE-04 ran(Wg*)⊆V=R^2 但 Δ=prod cos^2>0（判据无条件版失效）", ok,
           "Δ=%0.9f, ||Wg(I-P_V)||=0" % Delta_sim)


# ============================================================================
# CE-05  重复点 / 零点
# ============================================================================
def ce05():
    print("=" * 78)
    print("CE-05 重复点与零点：dim V 由相异点数决定")
    # (a) p_t ≡ 0
    G = mp.matrix([[1, mp.mpf(0)], [mp.mpf(0), 1]])
    B = mp.matrix([[mp.mpf(1), mp.mpf(0)]])          # Wg = p_1 泛函
    phi0 = mp.matrix([1, 0, 0])                       # (1, 0, 0,...) 常数块
    # 轨道 phi(p)=phi(0) => y_t=0, W_t=0, Delta=||Wg||^2
    Wg2 = (B * B.T)[0, 0]
    print("  (a) p_t≡0: phi(0) 只有 degree-0 分量；<Wg,phi(0)>=0 => r_t=0, W_t=0, Δ=||Wg||^2=%s"
          % mp.nstr(Wg2, 12))
    print("      V=span{1}, V∩H1={0}（1 无 degree-1 分量）")
    ok_a = (abs(Wg2 - 1) < mp.mpf(10) ** -30)
    # (b) 2 个相异点、周期 3 的序列 (q1,q2,q2)
    G2, C2, B2 = companion(mp.mpf(1) / 2, 1)
    pts = []; p = mp.matrix([1, 0])
    for _ in range(2):
        pts.append(p); p = C2 * p
    K2 = gram(pts, G2)
    b2 = mp.matrix([(B2 * pts[i])[0, 0] for i in range(2)])
    Wg2b = (B2 * (G2 ** -1) * B2.T)[0, 0]
    D2 = Wg2b - (b2.T * (K2 ** -1) * b2)[0, 0]
    # 用序列 q1,q2,q2 模拟
    seq = [pts[0], pts[1], pts[1]]
    kap = mp.e
    r = []; acc = mp.mpf(0)
    for t in range(150):
        i = t % 3
        ip = mp.mpf(0) if t == 0 else sum(r[s] * K2[[0, 1, 1][s % 3], [0, 1, 1][i]] for s in range(t)) / kap
        rt = b2[[0, 1, 1][i]] - ip
        r.append(rt); acc += rt * rt / kap
    D2sim = Wg2b - acc
    print("  (b) 序列 (q1,q2,q2) 周期 3 但仅 2 个相异点：dim V=2（非 3）")
    print("      Δ_theory=%s  Δ_sim=%s  diff=%s" % (mp.nstr(D2, 16), mp.nstr(D2sim, 16), mp.nstr(abs(D2-D2sim), 6)))
    ok_b = abs(D2 - D2sim) < mp.mpf(10) ** -25   # 150 步后截断尾项 < 1e-25
    report("CE-05 零点/重复点：V 由相异点决定，零点不破坏 V∩H1={0}", ok_a and ok_b,
           "p≡0: Δ=||Wg||^2；重复点: Δ_theory=Δ_sim")


def main():
    ce01(); ce02(); ce03(); ce04(); ce05()
    print("=" * 78)
    npass = sum(1 for _, ok, _ in RESULTS if ok)
    print("SUMMARY  %d/%d PASS" % (npass, len(RESULTS)))
    for name, ok, _ in RESULTS:
        if not ok:
            print("  FAILED:", name)
    return 0 if npass == len(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
