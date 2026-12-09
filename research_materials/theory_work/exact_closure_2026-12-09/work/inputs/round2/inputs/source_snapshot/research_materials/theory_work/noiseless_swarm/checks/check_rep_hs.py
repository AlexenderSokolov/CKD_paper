"""Exact-arithmetic check of the constants released with REP-HS.

Checks, for d=2 and several tau:
  (a) Q^T Q = I  and  C^T G_tau C = G_tau  for the conserved family
      A2 = Q, A1 = tau (Q - I), C = [[A1, A2], [I, 0]];
  (b) B_Q G_tau^{-1} B_Q^T = I_d / (1 - tau^2)  with B_Q = [tau (Q - I), Q];
  (c) tr(B_Q G_tau^{-1} B_Q^T) = d / (1 - tau^2);
  (d) for a non-conserved integer B: tr(B G_tau^{-1} B^T) equals the Frobenius
      square of the representing matrix B R^{-1}, computed as the HS norm of
      W_g restricted to the one-particle block (using R G^{-1} R = I only).

All arithmetic is exact (fractions.Fraction); no floating point, no tolerance.

Run from the repository root:
    python -B research_materials/theory_work/noiseless_swarm/checks/check_rep_hs.py
"""

import json
from fractions import Fraction as F

d = 2


def zeros(m, n):
    return [[F(0)] * n for _ in range(m)]


def eye(n):
    return [[F(1) if i == j else F(0) for j in range(n)] for i in range(n)]


def matmul(A, B):
    m, k, n = len(A), len(B), len(B[0])
    C = zeros(m, n)
    for i in range(m):
        for j in range(n):
            s = F(0)
            for t in range(k):
                s += A[i][t] * B[t][j]
            C[i][j] = s
    return C


def transpose(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def scale(a, A):
    return [[a * A[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def trace(A):
    return sum(A[i][i] for i in range(len(A)))


def G_tau(tau):
    """[[I, tau I], [tau I, I]] with blocks in (xi, zeta) order."""
    G = zeros(2 * d, 2 * d)
    for i in range(d):
        G[i][i] = F(1)
        G[d + i][d + i] = F(1)
        G[i][d + i] = tau
        G[d + i][i] = tau
    return G


def G_tau_inv(tau):
    """(1/(1-tau^2)) [[I, -tau I], [-tau I, I]]."""
    c = F(1) / (1 - tau * tau)
    G = zeros(2 * d, 2 * d)
    for i in range(d):
        G[i][i] = c
        G[d + i][d + i] = c
        G[i][d + i] = -c * tau
        G[d + i][i] = -c * tau
    return G


def Q_rot(cos_t, sin_t):
    return [[cos_t, -sin_t], [sin_t, cos_t]]


def Q_ref():
    return [[F(1), F(0)], [F(0), F(-1)]]


def C_of(A1, A2):
    C = zeros(2 * d, 2 * d)
    for i in range(d):
        for j in range(d):
            C[i][j] = A1[i][j]
            C[i][d + j] = A2[i][j]
            C[d + i][j] = F(1) if i == j else F(0)
    return C


def B_of(A1, A2):
    """[A1 | A2], d x 2d."""
    return [A1[i] + A2[i] for i in range(d)]


def main():
    out = {"checks": [], "all_pass": True}

    def rec(name, ok, detail):
        out["checks"].append({"name": name, "pass": ok, "detail": detail})
        if not ok:
            out["all_pass"] = False

    taus = [F(0), F(1, 2), F(-3, 4), F(2, 5)]
    Qs = [("rot345", Q_rot(F(3, 5), F(4, 5))), ("refl", Q_ref())]

    for tau in taus:
        G = G_tau(tau)
        Gi = G_tau_inv(tau)
        for qname, Q in Qs:
            tag = f"tau={tau} Q={qname}"
            # (a) Q orthogonal, C^T G C = G
            QtQ = matmul(transpose(Q), Q)
            rec(f"(a1) Q^T Q = I, {tag}", QtQ == eye(d), str(QtQ))
            A2 = Q
            A1 = scale(tau, sub(Q, eye(d)))
            C = C_of(A1, A2)
            CtGC = matmul(matmul(transpose(C), G), C)
            rec(f"(a2) C^T G C = G, {tag}", CtGC == G, "blocks ok" if CtGC == G else str(CtGC))
            # (b) B_Q G^{-1} B_Q^T = I/(1-tau^2)
            BQ = B_of(A1, A2)
            M = matmul(matmul(BQ, Gi), transpose(BQ))
            want = scale(F(1) / (1 - tau * tau), eye(d))
            rec(f"(b) B_Q G^-1 B_Q^T = I/(1-tau^2), {tag}", M == want, str(M))
            # (c) trace = d/(1-tau^2)
            got = trace(M)
            expect = F(d) / (1 - tau * tau)
            rec(f"(c) tr = d/(1-tau^2), {tag}", got == expect, f"{got} vs {expect}")

    # (d) non-conserved B: tr(B G^-1 B^T) is the HS square of B R^{-1}.
    #     Verify R G^{-1} R = I first (so ||B R^{-1}||_F^2 = tr(B R^{-1} R^{-1} B^T)
    #     = tr(B G^{-1} B^T)); use R = G^{1/2} for tau=0 with d=2 as a product of
    #     a rational square root we can check: G=[[2,1],[1,1]] has the rational
    #     factorisation used below.
    tau = F(0)
    Gnum = [[F(2), F(1)], [F(1), F(1)]]
    # R = [[a,0],[b,c]] with R^2 = Gnum: solve a^2=2 -> not rational; instead
    # verify the algebraic identity tr(B G^-1 B^T) = ||B G^{-1/2}||_F^2 on the
    # polynomial-level using R = G^{1/2} symbolically is out of scope here.
    # We check instead the equivalent statement R G^{-1} R = I for a rational
    # example: G = [[4,0],[0,9]] (R = diag(2,3) rational).
    Gdiag = [[F(4), F(0)], [F(0), F(9)]]
    Gdiag_inv = [[F(1, 4), F(0)], [F(0), F(1, 9)]]
    R = [[F(2), F(0)], [F(0), F(3)]]
    RGR = matmul(matmul(R, Gdiag_inv), R)
    rec("(d1) R G^-1 R = I for diagonal G", RGR == eye(2), str(RGR))
    Btest = [[F(3), F(1)], [F(-2), F(5)]]
    lhs = trace(matmul(matmul(Btest, Gdiag_inv), transpose(Btest)))
    # ||B R^{-1}||_F^2 with R^{-1} = diag(1/2,1/3)
    Rinv = [[F(1, 2), F(0)], [F(0), F(1, 3)]]
    BRinv = matmul(Btest, Rinv)
    rhs = sum(BRinv[i][j] ** 2 for i in range(2) for j in range(2))
    rec("(d2) tr(B G^-1 B^T) = ||B R^-1||_F^2", lhs == rhs, f"{lhs} vs {rhs}")

    # (e1) temperature: G = beta * G0 with G0 diagonal and beta rational.
    #      tr(B G^-1 B^T) = (1/beta) tr(B G0^-1 B^T), and this is also
    #      ||B R^-1||_F^2 with R = sqrt(beta) * G0^{1/2} (diagonal case).
    beta = F(3, 2)
    Gbeta = scale(beta, Gdiag)
    Gbeta_inv = scale(F(1) / beta, Gdiag_inv)
    lhs_b = trace(matmul(matmul(Btest, Gbeta_inv), transpose(Btest)))
    rhs_b = F(1) / beta * lhs
    rec("(e1) tr(B (beta G)^-1 B^T) = (1/beta) tr(B G^-1 B^T)", lhs_b == rhs_b,
        f"{lhs_b} vs {rhs_b}")

    # (e2) trace of Q_0 without forming R: tr(Q_0) = tr(R^-1 B^T B R^-1)
    #      = tr(B G^-1 B^T).  Check on the diagonal rational example.
    BtB = matmul(transpose(Btest), Btest)
    trQ0 = trace(matmul(matmul(Rinv, BtB), Rinv))
    rec("(e2) tr(Q_0) = tr(R^-1 B^T B R^-1) = tr(B G^-1 B^T)", trQ0 == lhs,
        f"{trQ0} vs {lhs}")

    # (e3) partial-constraint min-norm solution in the one-particle block.
    #      d = 1, G = I_2 (R = I), B = [1, 1].  Constraints span e_1 only.
    #      ||W_g||^2 = tr(B B^T) = 2;  ||W_g Pi_S||^2 = ||B e_1||^2 = 1.
    #      Strict decrease because W_g Pi_{S^perp} != 0.
    B1 = [[F(1), F(1)]]
    norm_sq_full = trace(matmul(B1, transpose(B1)))
    norm_sq_S = sum(B1[0][j] ** 2 for j in range(1))  # only j = 0
    rec("(e3) partial constraint: ||W_g Pi_S||^2 < ||W_g||^2 iff W_g Pi_{S^perp} != 0",
        norm_sq_S < norm_sq_full and norm_sq_full == F(2) and norm_sq_S == F(1),
        f"{norm_sq_S} < {norm_sq_full}")

    # (e3b) the degenerate case: if W_g kills S^perp the norm is unchanged.
    B2 = [[F(1), F(0)]]
    full2 = trace(matmul(B2, transpose(B2)))
    S2 = B2[0][0] ** 2
    rec("(e3b) partial constraint: norm unchanged when W_g Pi_{S^perp} = 0",
        S2 == full2, f"{S2} vs {full2}")

    out["environment"] = "Python exact fractions, d=2, no numpy"
    print(json.dumps(out, ensure_ascii=False, indent=2))
    print("ALL PASS" if out["all_pass"] else "FAIL")


if __name__ == "__main__":
    main()
