#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
T1REV / Round 04 — independent second review: re-derivation checks.

Every check below is written from the DEFINITIONS (statement of T1-A/T1-B/T1-C
and the definitions they cite), not from any T1 proof.md.  Where a check is
designed to EXPOSE a defect rather than to confirm a claim, it is marked
[EXPECTED-FAIL] : the "failure" is the finding, and the suite still exits 0.

Run:  python3 -I checks.py
"""
import math
import numpy as np
from fractions import Fraction as F

RESULTS = []          # (section, id, status, detail)


def rec(sec, cid, ok, detail, expected_fail=False):
    tag = "EXPECTED-FAIL" if (expected_fail and not ok) else ("PASS" if ok else "FAIL")
    RESULTS.append((sec, cid, tag, detail))
    print(f"[{tag:13s}] {cid:6s} {detail}")


# ----------------------------------------------------------------------------
# A. T1-A : forward bound, backward candidate, PE relations, P4/P5/P6, AR(2)
# ----------------------------------------------------------------------------
def S_L(L):
    return sum((1.0 + math.sqrt(k)) ** 2 for k in range(L))


def gram_and_phi(U):
    """U: m x L, columns u_1..u_L in time order. Returns G, Phi = P_L...P_1."""
    m, L = U.shape
    G = U @ U.T
    Phi = np.eye(m)
    for s in range(L):
        u = U[:, s]
        Phi = (np.eye(m) - np.outer(u, u)) @ Phi
    return G, Phi


def section_A():
    print("\n=== A. T1-A =================================================")

    # A1 : S_L <= 2 L^2  (the whole content of the "improvement to 2L^2")
    bad = [L for L in range(1, 20001) if S_L(L) > 2 * L * L + 1e-9]
    rec("A", "A1", not bad, f"S_L <= 2L^2 for L=1..20000 ; violations={len(bad)}")
    bad2 = [L for L in range(1, 2001) if S_L(L) < L]
    rec("A", "A1b", not bad2, f"S_L >= L (so q is real) ; violations={len(bad2)}")
    print("      S_L: " + ", ".join(f"L={L}:{S_L(L):.3f}" for L in (1, 2, 3, 4, 8, 16))
          + " ;  L^2/2+O(L^1.5) check: "
          + ", ".join(f"L={L}:{(S_L(L)-L*L/2)/L**1.5:.3f}" for L in (16, 64, 256)))

    # A2/A3 : forward bound ||Phi||^2 <= 1 - mu/S_L  and backward mu >= g^2/(2^L-1)^2
    rng = np.random.default_rng(20261125)
    worst_f, worst_b = -1e9, 1e9
    nfail_f = nfail_b = 0
    for _ in range(6000):
        m = int(rng.integers(2, 5))
        L = int(rng.integers(2, 7))
        mode = int(rng.integers(0, 3))
        if mode == 0:
            U = rng.normal(size=(m, L)); U /= np.linalg.norm(U, axis=0, keepdims=True)
        elif mode == 1:                      # nearly parallel
            b = rng.normal(size=m); b /= np.linalg.norm(b)
            U = b[:, None] + rng.normal(scale=0.05, size=(m, L))
            U /= np.linalg.norm(U, axis=0, keepdims=True)
        else:                                # clustered in a random 2-plane
            B = rng.normal(size=(m, 2)); U = B @ rng.normal(size=(2, L))
            U /= np.linalg.norm(U, axis=0, keepdims=True)
        G, Phi = gram_and_phi(U)
        mu = float(np.linalg.eigvalsh(G)[0])
        nrm = float(np.linalg.norm(Phi, 2))
        rhs = 1.0 - mu / S_L(L)
        worst_f = max(worst_f, nrm * nrm - rhs)
        if nrm * nrm > rhs + 1e-12:
            nfail_f += 1
        gam = 1.0 - nrm
        need = gam * gam / (2 ** L - 1) ** 2
        if need > 1e-16:
            worst_b = min(worst_b, mu / need)
        if mu < need - 1e-14:
            nfail_b += 1
    rec("A", "A2", nfail_f == 0,
        f"forward  ||Phi||^2 <= 1-mu/S_L : 6000 random configs, violations={nfail_f}, "
        f"max overshoot={worst_f:.2e}")
    rec("A", "A3", nfail_b == 0,
        f"backward mu >= gam^2/(2^L-1)^2 : violations={nfail_b}, "
        f"min ratio mu/needed={worst_b:.3f} (>>1 : constant very loose)")

    # A4 : L < m  => ||Phi|| = 1 and lambda_min(G) = 0
    ok, seen = True, 0
    for m in (2, 3, 4, 5):
        for L in (1, m - 1) if m >= 2 else []:
            for _ in range(200):
                U = rng.normal(size=(m, L)); U /= np.linalg.norm(U, axis=0, keepdims=True)
                G, Phi = gram_and_phi(U)
                seen += 1
                if abs(np.linalg.norm(Phi, 2) - 1) > 1e-10 or abs(np.linalg.eigvalsh(G)[0]) > 1e-10:
                    ok = False
    rec("A", "A4", ok, f"L<m => ||Phi||=1 and lambda_min(G)=0 : {seen} configs")

    # A5 : X1 (slow rotation N_k = 4^k) : PE-2 holds, PE-3 fails for every fixed L
    th = []
    for k in range(1, 7):
        N = 4 ** k
        th += [2 * math.pi * j / N for j in range(N)]
    th = np.array(th); U = np.vstack([np.cos(th), np.sin(th)])
    pos, mins = 0, []
    for k in range(1, 7):
        pos += 4 ** k
        mins.append(float(np.linalg.eigvalsh((U[:, :pos] @ U[:, :pos].T) / pos)[0]))
    pe2 = min(mins) > 0.12
    Ls = {}
    for L in (2, 3, 4):
        Ls[L] = min(float(np.linalg.eigvalsh(U[:, t:t + L] @ U[:, t:t + L].T)[0])
                    for t in range(0, U.shape[1] - L))
    pe3 = all(v > 1e-3 for v in Ls.values())
    rec("A", "A5", (pe2 and not pe3),
        f"X1: min_T lambda_min(S_T/T)={min(mins):.4f}>0 (PE-2 OK); "
        f"min_t lambda_min(G_t,L) = " + ", ".join(f"L={L}:{v:.1e}" for L, v in Ls.items())
        + " (PE-3 fails)")

    # A6 : X2 (dwell blocks) : PE fails, but the error still tends to 0
    Us = []
    for k in range(2, 61):
        e1 = np.array([1.0, 0.0]); uk = np.array([(k - 1) / k, math.sqrt(2 * k - 1) / k])
        Us += [e1] * k + [uk] * k
    V = np.array(Us).T
    minlam = min(float(np.linalg.eigvalsh(V[:, t:t + 3] @ V[:, t:t + 3].T)[0])
                 for t in range(V.shape[1] - 3))
    prod = 1.0
    for k in range(2, 61):
        e1 = np.array([1.0, 0.0]); uk = np.array([(k - 1) / k, math.sqrt(2 * k - 1) / k])
        prod *= np.linalg.norm((np.eye(2) - np.outer(e1, e1)) @ (np.eye(2) - np.outer(uk, uk)), 2)
    rec("A", "A6", (minlam < 1e-12 and abs(prod - 1 / 60) < 1e-12),
        f"X2: min_t lambda_min(G_t,3)={minlam:.1e} (PE-3 fails) but prod||M_k||={prod:.6f}=1/60 "
        f"(recovery holds)")

    # A7 : P5 identities  U = A T, G = A TT^T A^T, I - Phi^T Phi = A A^T
    err = 0.0
    for (m, L) in [(2, 3), (2, 4), (3, 3), (3, 4), (4, 4)]:
        for _ in range(50):
            U = rng.normal(size=(m, L)); U /= np.linalg.norm(U, axis=0, keepdims=True)
            A = np.zeros((m, L))
            for s in range(L):
                v = U[:, s].copy()
                for r in range(s - 1, -1, -1):        # apply P_{s-1} first ... P_0 last
                    v = (np.eye(m) - np.outer(U[:, r], U[:, r])) @ v
                A[:, s] = v
            T = np.eye(L)
            for r in range(L):
                for s in range(r + 1, L):
                    T[r, s] = U[:, r] @ U[:, s]
            G, Phi = gram_and_phi(U)
            H = np.eye(m) - Phi.T @ Phi
            err = max(err, np.linalg.norm(U - A @ T), np.linalg.norm(G - A @ T @ T.T @ A.T),
                      np.linalg.norm(H - A @ A.T))
    rec("A", "A7", err < 1e-11, f"P5: max deviation over 250 configs = {err:.2e}")

    # A8 : P6 numerical maximum of ||T^{-1}|| in 2D (claim: 2 cos(pi/(2L+1)))
    print("      P6: sup ||T^{-1}|| ; all-parallel config vs 2cos(pi/(2L+1))")
    ok8 = True
    for L in range(2, 7):
        best = 0.0
        for _ in range(1500):
            t = np.sort(rng.uniform(0, math.pi, L))
            Tm = np.eye(L)
            for r in range(L):
                for s in range(r + 1, L):
                    Tm[r, s] = math.cos(t[s] - t[r])
            best = max(best, float(np.linalg.norm(np.linalg.inv(Tm), 2)))
        Tall = np.triu(np.ones((L, L)))
        allp = float(np.linalg.norm(np.linalg.inv(Tall), 2))
        pred = 2 * math.cos(math.pi / (2 * L + 1))
        ok8 = ok8 and (best <= 2.0 + 1e-9) and abs(allp - pred) < 1e-9
        print(f"        L={L}: random max={best:.6f}  all-parallel={allp:.6f}  "
              f"2cos(pi/(2L+1))={pred:.6f}")
    rec("A", "A8", ok8, "P6: sup ||T^{-1}|| <= 2 confirmed (2D, L<=6); all-parallel attains 2cos(pi/(2L+1))")

    # A9 : AR(2) counterexample X3 (a=3/2, b=-1/2, x0=x1=1)
    W = np.array([[0.0, 0.0]]); Ws = np.array([[1.5, -0.5]])
    x = [1.0, 1.0]
    ok9 = True
    for t in range(1, 8):
        x.append(1.5 * x[-1] - 0.5 * x[-2])
        p = np.array([[x[-1], x[-2]]])
        r = (Ws @ p.T) - (W @ p.T)
        W = W + (r * p) / float(np.squeeze(p @ p.T))
        if t >= 2 and abs(r[0, 0]) > 1e-14:
            ok9 = False
    ok9 = ok9 and np.allclose(W, [[0.5, 0.5]]) and np.allclose(x, 1.0)
    rec("A", "A9", ok9,
        f"AR X3: x_t==1, r_t==0 for t>=2, W_t stays (1/2,1/2) != W*=(3/2,-1/2); "
        f"||E||=sqrt2, G rank 1")

    # A10 : scale claim mu ~ L(L^2-1)/12 * Delta^2, gamma ~ (L-1)/2 * Delta^2
    ok10 = True
    for L in (4, 5, 8):
        D = 1e-3
        t = np.arange(L) * D
        U = np.vstack([np.cos(t), np.sin(t)])
        G, Phi = gram_and_phi(U)
        mu = float(np.linalg.eigvalsh(G)[0]); gam = 1 - float(np.linalg.norm(Phi, 2))
        ok10 = ok10 and abs(mu / D ** 2 - L * (L * L - 1) / 12) < 1e-3 and abs(gam / D ** 2 - (L - 1) / 2) < 1e-3
    rec("A", "A10", ok10, "scale: mu/Delta^2 = L(L^2-1)/12 and gamma/Delta^2 = (L-1)/2 for L=4,5,8")


# ----------------------------------------------------------------------------
# B. T1-B
# ----------------------------------------------------------------------------
def section_B():
    print("\n=== B. T1-B =================================================")

    # B1 : the L-4 step.  Claimed: ||P z||=||z||  =>  z in ker(I-P) = span{nu}.
    #      Truth:   ||P z||=||z||  <=>  z in ker P = span{nu}^perp ; and
    #               ker(I-P) = span{nu}^perp  (NOT span{nu}).
    nu = np.array([1.0, 0.0])
    P = np.eye(2) - np.outer(nu, nu)
    z = np.array([0.0, 1.0])                     # z perpendicular to nu
    lhs = abs(np.linalg.norm(P @ z) - np.linalg.norm(z)) < 1e-15
    in_kerIP = np.linalg.norm((np.eye(2) - P) @ z) < 1e-15
    in_span = abs(abs(z @ nu) - 1.0) < 1e-15
    rec("B", "B1", (lhs and in_kerIP and not in_span),
        f"[EXPECTED-FAIL] equality case: ||Pz||=||z||={lhs}, z in ker(I-P)={in_kerIP}, "
        f"z parallel to nu={in_span}  -> the proof's 'ker(I-P)=span{{nu}}' is false "
        f"(ker(I-P)=nu^perp; ker P = span{{nu}})", expected_fail=True)

    # B2 : rank / kernel dimensions of B_Q and W_g|_{H_1}
    rng = np.random.default_rng(4)
    ok = True
    for d in (1, 2, 3):
        Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
        tau = 0.5
        B = np.hstack([tau * (Q - np.eye(d)), Q])
        ok = ok and np.linalg.matrix_rank(B) == d
        ok = ok and (2 * d - np.linalg.matrix_rank(B)) == d
        ok = ok and np.linalg.matrix_rank(np.hstack([B, np.zeros((d, d))])) == d
    rec("B", "B2", ok, "rank B_Q = d, dim ker = d for d=1,2,3 => W_g|_{H_1} never injective")

    # B3 : budget identity  ||W_g - W_N||^2 = ||W_g||^2 - sum r_t^2/kappa_t
    d, n, T = 1, 12, 30
    rng = np.random.default_rng(9)
    phi = rng.normal(size=(T, n)); Wg = rng.normal(size=(d, n))
    W = np.zeros((d, n)); budget = np.linalg.norm(Wg) ** 2; ok3 = True
    for t in range(T):
        p = phi[t]; kap = float(p @ p)
        r = Wg @ p - W @ p
        W = W + np.outer(r, p) / kap
        budget -= float(r @ r) / kap
        ok3 = ok3 and abs(np.linalg.norm(Wg - W) ** 2 - budget) < 1e-10
    rec("B", "B3", ok3, "budget identity: exact at every step (finite-dim random instance)")

    # B4 : periodic orbit, Fock kernel e^{p.q}, G=I, d=1: Delta = ||W_g(I-P_V)||^2
    def phiF(p, M):
        v = []
        for m in range(M + 1):
            for k in range(m + 1):
                v.append(p[0] ** k * p[1] ** (m - k) / math.sqrt(math.factorial(k) * math.factorial(m - k)))
        return np.array(v)

    def idx(m, k):
        return m * (m + 1) // 2 + k

    M = 8
    dim = (M + 1) * (M + 2) // 2
    pts = [np.array([1.0, 0.5]), np.array([0.3, 2.0]), np.array([-1.0, 1.0])]
    Ph = [phiF(p, M) for p in pts]
    Qb, _ = np.linalg.qr(np.stack(Ph, axis=1))
    PV = Qb @ Qb.T
    e1 = np.zeros(dim); e1[idx(1, 1)] = 1.0
    E = e1.copy()
    for k in range(6000):
        nu = Ph[k % 3] / np.linalg.norm(Ph[k % 3])
        E = E - (E @ nu) * nu
    D = float(np.linalg.norm(E) ** 2)
    pred = float(np.linalg.norm((np.eye(dim) - PV) @ e1) ** 2)
    rec("B", "B4", abs(D - pred) < 1e-10, f"period-3 Fock orbit: Delta={D:.10f} vs ||W_g(I-P_V)||^2={pred:.10f}")

    # B5 : CE-03  p_t=(1,2^-t), G=I -> Delta ~ 0.7071718 != 1-1/e
    M14 = 14
    dim14 = (M14 + 1) * (M14 + 2) // 2
    E = np.zeros(dim14); E[idx(1, 1)] = 1.0
    for t in range(1, 500):
        p = np.array([1.0, 2.0 ** (-t)])
        ph = phiF(p, M14); nu = ph / np.linalg.norm(ph)
        E = E - (E @ nu) * nu
    Del = float(np.linalg.norm(E) ** 2)
    rec("B", "B5", abs(Del - 0.7071718) < 1e-6 and abs(Del - (1 - 1 / math.e)) > 0.05,
        f"CE-03: Delta={Del:.10f} ; ||W_g(I-P_V)||^2 = 1-1/e = {1-1/math.e:.10f} -> identity FAILS "
        f"(genuine counterexample)")

    # B6 : CE-04  H=R^2, delta_t = 2^-(t+1), Delta = prod cos^2(delta_t)
    prod = 1.0
    for t in range(1, 200):
        prod *= math.cos(2.0 ** (-(t + 1))) ** 2
    rec("B", "B6", abs(prod - 0.9193954) < 1e-7,
        f"CE-04: Delta = prod cos^2(2^-(t+1)) = {prod:.10f} (=0.9193954) while V=R^2 so "
        f"||W_g(I-P_V)||=0 -> unconditional criterion refuted")

    # B7 : T1B-5 quantitative gap Delta >= (1-c^2)||W_g||^2
    C = None
    H1 = np.zeros((dim, 2)); H1[idx(1, 1), 0] = 1; H1[idx(1, 0), 1] = 1
    C = H1.T @ PV @ H1
    c2 = float(np.linalg.eigvalsh(C)[-1])
    rec("B", "B7", D >= (1 - c2) - 1e-12,
        f"T1B-5: Delta={D:.6f} >= (1-c^2)||W_g||^2 = {1-c2:.6f} (c^2={c2:.6f})")

    # B8 : C^T G_tau C = G_tau  <=>  A_2 in O(d), A_1 = tau(A_2 - I_d)   (exact rationals)
    def hh(v):
        """rational Householder: I - 2 vv^T/(v.v)  is orthogonal with rational entries"""
        n = len(v); M = [[F(1) if i == j else F(0) for j in range(n)] for i in range(n)]
        vv = sum(x * x for x in v)
        return [[M[i][j] - 2 * v[i] * v[j] / vv for j in range(n)] for i in range(n)]
    def mm(X, Y):
        n, m, p = len(X), len(Y), len(Y[0])
        return [[sum(X[i][k] * Y[k][j] for k in range(m)) for j in range(p)] for i in range(n)]
    ok8 = True
    for d in (1, 2, 3):
        Q = hh([F(1)] + [F(k + 2) for k in range(d - 1)])
        for tau in (F(1, 2), F(-3, 4), F(0)):
            I = [[F(1) if i == j else F(0) for j in range(d)] for i in range(d)]
            A1 = [[tau * (Q[i][j] - I[i][j]) for j in range(d)] for i in range(d)]
            A2 = Q
            # C = [[A1,A2],[I,0]],  G = [[I, tau I],[tau I, I]]
            C = [rowA1 + rowA2 for rowA1, rowA2 in zip(A1, A2)] + \
                [list(I[i]) + [F(0)] * d for i in range(d)]
            G = [[F(1) if i == j else F(0) for j in range(2 * d)] for i in range(2 * d)]
            for i in range(d):
                G[i][d + i] = tau; G[d + i][i] = tau
            CT = [[C[j][i] for j in range(2 * d)] for i in range(2 * d)]
            lhs = mm(mm(CT, G), C)
            ok8 = ok8 and lhs == G
    rec("B", "B8", ok8,
        "T1B-7 coverage: C^T G_tau C = G_tau exactly (rational Householder Q, d=1..3, tau in {1/2,-3/4,0})")


# ----------------------------------------------------------------------------
# C. T1-C
# ----------------------------------------------------------------------------
def section_C():
    print("\n=== C. T1-C =================================================")
    import mpmath as mp
    mp.mp.dps = 120

    N = 80
    x = [F(47, 40) - F(7, 8) * F(1, 5 ** t) for t in range(N + 2)]
    # closed form satisfies the recursion and the initial data
    ok1 = all(x[t + 1] == F(6, 5) * x[t] - F(1, 5) * x[t - 1] for t in range(1, 60)) \
        and x[0] == F(3, 10) and x[1] == 1
    rec("C", "C1", ok1, "T1C-1: x_t = 47/40 - (7/8)5^-t satisfies x_0=3/10, x_1=1 and the recursion (exact)")

    A = [F(1)]; B = [F(7, 5)]
    for t in range(1, N + 1):
        al = x[t] + x[t - 1]; be = x[t] - x[t - 1]; kap = al * al + be * be
        k2, s2, ks = al * al / kap, be * be / kap, al * be / kap
        Ap, Bp = A[-1], B[-1]
        A.append(s2 * Ap - ks * Bp); B.append(k2 * Bp - ks * Ap)

    def mpf(f):
        return mp.mpf(f.numerator) / mp.mpf(f.denominator)

    rec("C", "C2", A[1] == F(-196, 545) and B[1] == F(364, 545),
        f"T1C-3: A_1 = {A[1]}/sqrt2 = {mp.nstr(mpf(A[1])/mp.sqrt(2),18)}, "
        f"B_1 = {B[1]}/sqrt2 = {mp.nstr(mpf(B[1])/mp.sqrt(2),18)} (= 364/(545 sqrt2))")
    E1 = mp.sqrt((mpf(A[1]) ** 2 + mpf(B[1]) ** 2) / 2)
    rec("C", "C2b", abs(E1 - 28 * mp.sqrt(109) / 545) < mp.mpf('1e-40'),
        f"||E_1|| = {mp.nstr(E1,18)} = 28 sqrt(109)/545")

    mono = all(B[t + 1] > B[t] for t in range(1, N)) and all(A[t] < 0 for t in range(1, N + 1))
    strict_dec = all(A[t] ** 2 + B[t] ** 2 > A[t + 1] ** 2 + B[t + 1] ** 2 for t in range(1, N))
    rec("C", "C3", mono and strict_dec,
        "B_t strictly increasing, A_t < 0, ||E_t|| strictly decreasing (t<=80, exact rationals)")

    t = 60
    bB = mpf(B[t]) / mp.sqrt(2)
    e = mp.sqrt((mpf(A[t]) ** 2 + mpf(B[t]) ** 2) / 2)
    w = e - bB
    claimed = "0.487148824464937867947365430250639933026564563348807452857404"
    rec("C", "C4", (mp.nstr(bB, 60) == claimed) and w <= mp.mpf(11.4) * mp.power(25, -60),
        f"sandwich: B_60 = {mp.nstr(bB,60)} ; ||E_60|| = {mp.nstr(e,60)} ; width={mp.nstr(w,3)} "
        f"<= 11.4*25^-60={mp.nstr(mp.mpf(11.4)*mp.power(25,-60),3)}")

    lam = mp.mpf(claimed)
    ratio = lam / (mp.mpf(364) / (545 * mp.sqrt(2)))
    rec("C", "C5", abs(ratio - mp.mpf('1.03150604')) < mp.mpf('1e-8'),
        f"T1C-3: lambda/c_0 = {mp.nstr(ratio,12)} > 1 -> 364/(545 sqrt2) sharp for |E_t w|, NOT for ||E_t||")

    # C6 : Theorem 8.4 combinatorial formula, exact
    from math import comb

    def Cmb(n, k):
        return 0 if (k < 0 or n < 0 or k > n) else comb(n, k)

    maxerr = 0
    for T in range(2, 13):
        L = np.array([[F(1) if s <= tt else F(0) for s in range(T)] for tt in range(T)], dtype=object)
        for a in (F(1), F(3, 7)):
            yh = np.array([a] * T, dtype=object)
            vstar = np.array([F(0)] + [a] * (T - 1), dtype=object)
            for l in range(1, T + 2):
                v = np.array([F(0)] * T, dtype=object)
                for _ in range(l):
                    v = v - (L @ v - (L - np.eye(T, dtype=object)) @ yh)
                dev = v - vstar
                for tt in range(2, T + 1):
                    maxerr = max(maxerr, abs(dev[tt - 1] - ((-1) ** (l + 1)) * a * Cmb(tt - 2, l)))
    rec("C", "C6", maxerr == 0, f"T1C-5 (Thm 8.4): max |actual - (-1)^(l+1) a C(t-2,l)| = {maxerr} "
                                 f"for T<=12, l<=T+1, a in {{1,3/7}} (exact)")

    # C7 : (D1) vs (D2) table at T=6
    T = 6; a = F(1)
    L = np.array([[F(1) if s <= tt else F(0) for s in range(T)] for tt in range(T)], dtype=object)
    yh = np.array([a] * T, dtype=object); vstar = np.array([F(0)] + [a] * (T - 1), dtype=object)
    def dev_at(l):
        v = np.array([F(0)] * T, dtype=object)
        for _ in range(l):
            v = v - (L @ v - (L - np.eye(T, dtype=object)) @ yh)
        return v - vstar
    d4 = dev_at(4)
    D1_fail = any(d4 != 0)
    D2_hold = all(d4[i] == 0 for i in range(T - 1))
    rec("C", "C7", D1_fail and D2_hold,
        f"T1C-6 at T=6,l=4: deviation={[str(q) for q in d4]} -> (D1) fails, (D2) holds "
        f"[but see review_matrix C-07: this separation depends on the t<->y_t readout convention]")

    # C8 : alignment-free separation: pre-update residual r_t -> 0 while ||E_t|| -> lambda > 0
    rr = []
    for t in range(1, N + 1):
        al = x[t] + x[t - 1]; be = x[t] - x[t - 1]
        rr.append((A[t - 1] * al + B[t - 1] * be) / 2)
    tot = sum(mpf(r) ** 2 / mpf(F(2 * (x[t] * x[t] + x[t - 1] * x[t - 1]), 1) / 2) for t, r in zip(range(1, N + 1), rr))
    # budget: sum r_t^2/kappa_t = ||E_0||^2 - lambda^2
    rhs = mp.mpf(37) / 25 - lam ** 2
    rmax = max(abs(mpf(r)) for r in rr[40:])
    rec("C", "C8", abs(tot - rhs) < mp.mpf('1e-40') and rmax < mp.mpf('1e-20'),
        f"AR(2): r_t -> 0 (max|r_t| for t>=41: {mp.nstr(rmax,3)}) and sum r^2/kappa = "
        f"{mp.nstr(tot,20)} = ||E_0||^2 - lambda^2 ; ||E_t|| -> lambda={mp.nstr(lam,12)}>0")


# ----------------------------------------------------------------------------
def main():
    section_A()
    section_B()
    section_C()
    print("\n=== SUMMARY =================================================")
    fails = [r for r in RESULTS if r[2] == "FAIL"]
    exp = [r for r in RESULTS if r[2] == "EXPECTED-FAIL"]
    print(f"checks: {len(RESULTS)}   PASS: {len(RESULTS)-len(fails)-len(exp)}   "
          f"EXPECTED-FAIL(by design, = findings): {len(exp)}   FAIL: {len(fails)}")
    for f in fails:
        print("  FAIL:", f[1], f[3])
    return 0 if not fails else 1


if __name__ == "__main__":
    raise SystemExit(main())
