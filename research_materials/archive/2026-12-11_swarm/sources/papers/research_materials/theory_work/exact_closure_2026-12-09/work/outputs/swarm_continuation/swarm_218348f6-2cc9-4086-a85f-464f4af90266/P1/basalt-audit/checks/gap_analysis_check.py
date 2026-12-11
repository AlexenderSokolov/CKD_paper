# P1 gap-analysis structural check (finite, exact, rational). Author: @basalt.
# Purpose: certify ONLY the algebraic identities that the gap analysis rests on.
# It is a finite check on a NEW system, not a closure proof, not a sharpness claim.
#
# System (new, not the four-cycle used by the existing 24-term / 420-assertion
# certificates):  real AR(2)  x_{t+1} = x_t - x_{t-1},  z_t = (x_t, x_{t-1}),
# B = [1, -1],  y_t = B z_t.  Orbit in x: 1,1,0,-1,-1,0 (period 6).
# Actual metric G = diag(log 2, log 3).  G is NOT conserved on this orbit:
# kappa_t = K(z_t,z_t) takes the three values 2, 3, 6.  Hence this is a genuine
# non-conservative, non-convolution instance with rational kernel values.
#
# Checked: (C1) r^(l) + v^(l) = y ;  (C2) r^(L) = U^L y + (sum_{j<L} U^j) D_A y
# (C3) H^(l) = D_A y - (A - Acal) f_l = D_A y + (I-A) f_l - f_{l+1}
# (C4) rho^(L) := r^(L) - f_L = sum_l U^{L-1-l} H^(l) = (II) - Theta
# (C5) formula (2) kernel of U^j equals the direct matrix power U^j
# (C6) first slot: H_1^(l) = y_1 - f_{l+1}(th_1), r_1^(L) = y_1, U row 1 = 0
# All arithmetic in Q.

from fractions import Fraction as F
from itertools import combinations

NPH = 6
xseq = [1, 1, 0, -1, -1, 0]          # x_1 .. x_6 ; x_0 = 0
phases = [(xseq[i], xseq[i - 1] if i >= 1 else 0) for i in range(NPH)]
ylab = [F(a - b) for a, b in phases]


def K(zi, zj):
    return F(2) ** (zi[0] * zj[0]) * F(3) ** (zi[1] * zj[1])


kappa = [K(zi, zi) for zi in phases]
assert kappa == [F(2), F(6), F(3), F(2), F(6), F(3)], kappa
assert len(set(kappa)) == 3          # G is not conserved on the orbit

# Haar (orbit-closure) operator on the 6 phases, with q_G(th,ph) = K/K(ph,ph).
qG = [[K(phases[i], phases[j]) / kappa[j] for j in range(NPH)] for i in range(NPH)]
dG = [sum(qG[i], F(0)) for i in range(NPH)]
Acal = [[qG[i][j] / dG[i] for j in range(NPH)] for i in range(NPH)]

# ideal layers f_l on the closure, f_0 = y, f_{l+1} = (I - Acal) f_l
FL = [ylab[:]]
for _ in range(9):
    g = FL[-1]
    FL.append([g[i] - sum(Acal[i][j] * g[j] for j in range(NPH)) for i in range(NPH)])


def phase_of(t):                     # slot index t = 0..T-1  <->  z_{t+1}
    return t % NPH


def fval(l, t):
    return FL[l][phase_of(t)]


def Afval(l, t):
    i = phase_of(t)
    return sum(Acal[i][j] * FL[l][j] for j in range(NPH))


def mat_id(n):
    return [[F(1) if i == j else F(0) for j in range(n)] for i in range(n)]


def mat_mul(X, Y):
    n, k, m = len(X), len(Y), len(Y[0])
    return [[sum((X[i][l] * Y[l][j] for l in range(k)), F(0)) for j in range(m)]
            for i in range(n)]


def mat_apply(X, v):
    return [sum((X[i][j] * v[j] for j in range(len(v))), F(0)) for i in range(len(X))]


def hpoly(n, bs):
    """complete homogeneous symmetric polynomial of degree n in bs."""
    h = [F(0)] * (n + 1)
    h[0] = F(1)
    cur = [F(1)] + [F(0)] * n        # h_(.) over the empty / processed list
    for b in bs:
        new = [F(0)] * (n + 1)
        for deg in range(n + 1):
            acc = F(0)
            p = F(1)
            for a in range(deg + 1):
                acc += p * cur[deg - a]
                p *= b
            new[deg] = acc
        cur = new
    return cur[n]


def U_power_formula(j, T, A, beta):
    """entrywise matrix of U^j from formula (2) of B_PROPAGATION_FORCING."""
    M = [[F(0)] * T for _ in range(T)]
    for Tt in range(T):
        for s in range(Tt + 1):
            tot = F(0)
            kmax = min(j, Tt - s)
            for k in range(kmax + 1):
                if k == 0:
                    if s != Tt:
                        continue
                    tot += hpoly(j, [beta[Tt]])
                else:
                    for mids in combinations(range(Tt - 1, s, -1), k - 1):
                        chain = [Tt] + list(mids) + [s]
                        prod = F(1)
                        for a in range(k):
                            prod *= A[chain[a]][chain[a + 1]]
                        tot += (-1) ** k * prod * hpoly(j - k, [beta[i] for i in chain])
            M[Tt][s] = tot
    return M


count = 0
for T in range(1, 10):
    # prefix data, slots t = 1..T (0-based index t-1)
    zi = [phases[t % NPH] for t in range(T)]
    yv = [ylab[t % NPH] for t in range(T)]
    Q = [[F(0)] * T for _ in range(T)]
    for t in range(T):
        for s in range(t + 1):
            Q[t][s] = K(zi[t], zi[s]) / kappa[s % NPH]
    Z = [sum(Q[t][:t + 1], F(0)) for t in range(T)]
    A = [[Q[t][s] / Z[t] if s <= t else F(0) for s in range(T)] for t in range(T)]
    DA = [[A[i][i] if i == j else F(0) for j in range(T)] for i in range(T)]
    U = [[(F(1) if i == j else F(0)) - A[i][j] for j in range(T)] for i in range(T)]
    beta = [F(1) - A[t][t] for t in range(T)]
    DAy = mat_apply(DA, yv)

    # (C6) first slot: A_11 = 1
    assert A[0][0] == 1 and U[0] == [F(0)] * T
    count += 2

    # recursions: v^(0) = 0, r^(0) = y, v^(l+1) = U v^(l) + (A - D_A)y,
    # r^(l+1) = U r^(l) + D_A y  (matched row, B-contract)
    vs = [[F(0)] * T]
    rs = [yv[:]]
    for _ in range(7):
        vnew = [sum((U[i][j] * vs[-1][j] for j in range(T)), F(0))
                + sum((A[i][j] - DA[i][j]) * yv[j] for j in range(T)) for i in range(T)]
        rnew = [sum((U[i][j] * rs[-1][j] for j in range(T)), F(0)) + DAy[i]
                for i in range(T)]
        vs.append(vnew)
        rs.append(rnew)

    # (C1)
    for l in range(8):
        assert [rs[l][i] + vs[l][i] for i in range(T)] == yv
        count += 1

    for L in range(0, 8):
        # (C2)
        UL = mat_id(T)
        for _ in range(L):
            UL = mat_mul(UL, U)
        S = [[F(0)] * T for _ in range(T)]
        P = mat_id(T)
        for j in range(L):
            if j > 0:
                P = mat_mul(P, U)
            S = [[S[i][k] + P[i][k] for k in range(T)] for i in range(T)]
        rhs = [sum((UL[i][j] * yv[j] for j in range(T)), F(0))
               + sum((S[i][j] * DAy[j] for j in range(T)), F(0)) for i in range(T)]
        assert rhs == rs[L], (T, L)
        count += 1

        # forcing, (C3) and (C4)
        Hl, Wl = [], []
        for l in range(L):
            h = []
            w = []
            for t in range(T):
                Af = sum((A[t][s] * fval(l, s) for s in range(t + 1)), F(0))
                w.append(Af - Afval(l, t))
                h.append(DAy[t] - w[t])
            Hl.append(h)
            Wl.append(w)
            # (C3) equivalent form
            for t in range(T):
                alt = DAy[t] + fval(l, t) - sum((A[t][s] * fval(l, s)
                                                 for s in range(t + 1)), F(0)) - fval(l + 1, t)
                assert alt == h[t], (T, L, l, t)
                count += 1
        # rho by recursion identity
        rho = [rs[L][i] - fval(L, i) for i in range(T)]
        acc = [F(0)] * T
        accW = [F(0)] * T
        for l in range(L):
            Pl = mat_id(T)
            for _ in range(L - 1 - l):
                Pl = mat_mul(Pl, U)
            acc = [acc[i] + sum((Pl[i][j] * Hl[l][j] for j in range(T)), F(0))
                   for i in range(T)]
            accW = [accW[i] + sum((Pl[i][j] * Wl[l][j] for j in range(T)), F(0))
                    for i in range(T)]
        assert acc == rho, (T, L, "Duhamel")
        count += 1
        II = [sum((S[i][j] * DAy[j] for j in range(T)), F(0)) for i in range(T)]
        assert [II[i] - accW[i] for i in range(T)] == rho, (T, L, "split")
        count += 1
        # (C6) first slot
        assert rho[0] == rs[L][0] - fval(L, 0)
        assert rs[L][0] == yv[0]
        count += 2

    # (C5) formula (2) versus the direct power, j = 0..7
    Pw = [mat_id(T)]
    for j in range(1, 8):
        Pw.append(mat_mul(Pw[-1], U))
    for j in range(8):
        assert U_power_formula(j, T, A, beta) == Pw[j], (T, j)
        count += 1

print("PASS: %d exact assertions over T=1..9, L=0..7, j=0..7" % count)
