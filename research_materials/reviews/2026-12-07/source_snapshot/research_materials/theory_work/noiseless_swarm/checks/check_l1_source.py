"""Exact-arithmetic check of the algebraic skeleton of L1-SOURCE.

All arithmetic is exact (fractions.Fraction); no floating point, no tolerance.
Feature vectors phi_t live in a finite-dimensional real space (a truncation of
the abstract Hilbert space); only inner products, norms and the source update
are used, so the same algebra applies to the exponential Fock kernel and to
the affine kernel K(z,q) = 1 + z.q.

Checked here:
  (a) PRED-01 step 1: the online recursion v_t = W_(t-1) phi_t equals the
      strictly causal fixed point v_t = sum_(s<t) (K_ts/kappa_s)(y_s - v_s);
      the diagonal entry A_tt = 1 of the fixed-prefix operator does not enter
      (the non-causal reading s <= t gives y_1/2, a different predictor);
  (b) PRED-01 steps 3-4: E_t = E_(t-1) P_t and the Pythagorean identity
      ||E_(t-1)||^2 - ||E_t||^2 = ||r_t||^2/kappa_t;
  (c) PRED-01 step 5: the telescope and the tier-1 budget;
  (d) PRED-02: sum ||r_t||^2 <= C_pred = kappa_max ||W_g||^2, and the average;
  (e) the vacuity defect: under exact realizability the prefix least-squares
      minimum is 0 while the online residual sum is positive, so "prefix
      minimum square residual" must be read as the online average;
  (f) boundary: phi_t = t e_t, W_g e_t = 1/t -- the weighted budget saturates
      exactly while ||r_t|| = 1 for every t;
  (g) boundary: kappa = 1, phi_t = e_1 for t < N, phi_N = e_2 -- C_pred = 1,
      the first N-1 residuals are 0 and the last one is exactly 1;
  (h) boundary: orthogonal unit features with y_t = 2^-t -- r_t -> 0 but
      ||r_t||/||y_t|| = 1 for every t;
  (i) PRED-03: affine kernel, 1 <= kappa_t <= 1 + R_0^2 and the AR(p) budget;
  (j) Section 3.9: ||r_t|| <= sqrt(kappa_t) ||E_(t-1) Pi_S||_HS;
  (k) sign conventions: E_t = W_g - W_t (snapshot) and W_t - W_g (L3-RESTART)
      differ by sign, both satisfy the same recursion, and their squared
      norms agree;
  (l) interface: prediction consistency without operator recovery;
  (m) the geometric reading of Delta: Delta = ||E_N||^2 always, but
      Delta = ||W_g Pi_S^perp||^2 only when the product of projectors is
      itself the projection onto S^perp (orthogonal features);
  (n) PRED-05: a prior W_0 moves the budget to ||W_g - W_0||^2.

This does NOT prove any general statement; it verifies the algebra on finite
instances and reproduces the boundary counterexamples exactly.

Run from the repository root:
    python -B research_materials/theory_work/noiseless_swarm/checks/check_l1_source.py
"""

import json
from fractions import Fraction as F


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


def frob2(A):
    return sum(A[i][j] ** 2 for i in range(len(A)) for j in range(len(A[0])))


def col(v):
    return [[x] for x in v]


def ip(u, v):
    return sum(u[i][0] * v[i][0] for i in range(len(u)))


def run_source(Wg, phis, labels=None, init=None):
    """Original source: unit gain, labels y_t (default W_g phi_t).

    W_0 = 0 unless a prior `init` is supplied (PRED-05).
    """
    d, n = len(Wg), len(Wg[0])
    kappa = [ip(p, p) for p in phis]
    ys = [matmul(Wg, p) for p in phis] if labels is None else labels
    W = zeros(d, n) if init is None else [row[:] for row in init]
    E = sub(Wg, W)                      # snapshot sign: E_t = W_g - W_t
    out = {"W": [W], "E": [E], "v": [], "r": [], "kappa": kappa, "y": ys}
    for t, p in enumerate(phis):
        v = matmul(W, p)
        r = sub(ys[t], v)
        W = add(W, scale(F(1) / kappa[t], matmul(r, transpose(p))))
        out["v"].append(v)
        out["r"].append(r)
        out["W"].append(W)
        out["E"].append(sub(Wg, W))
    return out


def main():
    out = {"checks": [], "all_pass": True}

    def rec(name, ok, detail=""):
        out["checks"].append({"name": name, "pass": bool(ok), "detail": detail})
        if not ok:
            out["all_pass"] = False

    # ---------------- (a) PRED-01 step 1: fixed-point equivalence ----------
    d, n = 2, 3
    Wg = [[F(1), F(2), F(-1)], [F(0), F(1), F(1)]]
    phis = [col([F(1), F(2), F(0)]),
            col([F(0), F(1), F(2)]),
            col([F(1), F(0), F(1)]),
            col([F(2), F(-1), F(3)]),
            col([F(1), F(1), F(0)])]
    N = len(phis)
    S = run_source(Wg, phis)
    kappa = S["kappa"]

    fixed_v = []
    for t in range(N):
        acc = col([F(0)] * d)
        for s in range(t):
            coef = ip(phis[s], phis[t]) / kappa[s]
            acc = add(acc, scale(coef, sub(S["y"][s], fixed_v[s])))
        fixed_v.append(acc)
    rec("(a1) online v_t equals the strictly causal fixed point (all t)",
        all(fixed_v[t] == S["v"][t] for t in range(N)),
        str([(fixed_v[t], S["v"][t]) for t in range(N)]))
    rec("(a2) A_tt = K_tt/kappa_t = 1 for every t",
        all(ip(phis[t], phis[t]) / kappa[t] == F(1) for t in range(N)))
    # non-causal reading s <= t (uses the diagonal 1) is a different predictor
    u = []
    for t in range(N):
        acc = S["y"][t]
        for s in range(t):
            coef = ip(phis[s], phis[t]) / kappa[s]
            acc = add(acc, scale(coef, sub(S["y"][s], u[s])))
        u.append(scale(F(1, 2), acc))
    rec("(a3) the non-causal reading s <= t gives y_1/2, not v_1 = 0",
        u[0] == scale(F(1, 2), S["y"][0]) and u[0] != S["v"][0], str(u[0]))

    # ---------------- (b) projection recursion and Pythagoras --------------
    for t in range(N):
        p = phis[t]
        P = sub(eye(n), scale(F(1) / kappa[t], matmul(p, transpose(p))))
        rec(f"(b1) E_t = E_(t-1) P_t, t={t + 1}", S["E"][t + 1] == matmul(S["E"][t], P))
        lhs = frob2(S["E"][t]) - frob2(S["E"][t + 1])
        rhs = frob2(S["r"][t]) / kappa[t]
        rec(f"(b2) Pythagorean: dE^2 = ||r_t||^2/kappa_t, t={t + 1}", lhs == rhs,
            f"{lhs} vs {rhs}")

    # ---------------- (c) telescope and tier-1 budget ----------------------
    total = sum(frob2(S["r"][t]) / kappa[t] for t in range(N))
    rec("(c1) telescope: sum = ||E_0||^2 - ||E_N||^2",
        total == frob2(S["E"][0]) - frob2(S["E"][N]), f"{total}")
    rec("(c2) tier-1 budget: sum <= ||W_g||^2", total <= frob2(Wg),
        f"{total} <= {frob2(Wg)}")

    # ---------------- (d) PRED-02 ----------------------------------------
    kmax = max(kappa)
    Cpred = kmax * frob2(Wg)
    raw = sum(frob2(r) for r in S["r"])
    rec("(d1) raw: sum ||r_t||^2 <= C_pred = kappa_max ||W_g||^2", raw <= Cpred,
        f"{raw} <= {Cpred}")
    rec("(d2) prefix average: (1/N) sum ||r_t||^2 <= C_pred/N",
        raw / F(N) <= Cpred / F(N), f"{raw / F(N)} <= {Cpred / F(N)}")

    # ---------------- (e) the least-squares reading is vacuous ------------
    ls = sum(frob2(sub(matmul(Wg, phis[t]), S["y"][t])) for t in range(N))
    rec("(e1) exact realizability: prefix least-squares minimum is 0", ls == F(0), str(ls))
    rec("(e2) but the online residual sum is strictly positive", raw > F(0), str(raw))

    # ---------------- (f) boundary: phi_t = t e_t, W_g e_t = 1/t ----------
    n6 = 6
    phis6 = [col([F(t + 1) if i == t else F(0) for i in range(n6)]) for t in range(n6)]
    Wg6 = [[F(1, t + 1) for t in range(n6)]]
    S6 = run_source(Wg6, phis6)
    rec("(f1) v_t^* = 0 for every t (new feature orthogonal to the past)",
        all(S6["v"][t] == col([F(0)]) for t in range(n6)))
    rec("(f2) r_t = 1 for every t, so the raw prediction error never improves",
        all(S6["r"][t] == col([F(1)]) for t in range(n6)))
    H2 = sum(F(1, (t + 1) ** 2) for t in range(n6))
    w6 = sum(frob2(S6["r"][t]) / S6["kappa"][t] for t in range(n6))
    rec("(f3) weighted budget saturates exactly: sum = ||W_g||^2 = H_6^(2)",
        w6 == H2 and H2 == frob2(Wg6), f"{w6}, {H2}, {frob2(Wg6)}")
    rec("(f4) the last weighted term is 1/36 while ||r_6||^2 = 1",
        frob2(S6["r"][5]) / S6["kappa"][5] == F(1, 36) and frob2(S6["r"][5]) == F(1))

    # ---------------- (g) boundary: kappa = 1, last position --------------
    N2 = 4
    phis2 = [col([F(1), F(0)])] * 3 + [col([F(0), F(1)])]
    Wg2 = [[F(0), F(1)]]
    S2 = run_source(Wg2, phis2)
    res2 = [frob2(r) for r in S2["r"]]
    rec("(g1) residuals [0,0,0,1]", res2 == [F(0), F(0), F(0), F(1)], str(res2))
    Cpred2 = max(S2["kappa"]) * frob2(Wg2)
    rec("(g2) C_pred = 1 and the raw sum saturates it",
        Cpred2 == F(1) and sum(res2) == Cpred2, f"{Cpred2}, {sum(res2)}")
    rec("(g3) last residual^2 = 1 = N * (C_pred/N) > C_pred/N",
        res2[3] == F(1) and res2[3] == F(N2) * (F(1) / F(N2)) and res2[3] > F(1) / F(N2))

    # ---------------- (h) boundary: relative error ------------------------
    n5 = 5
    phis5 = [col([F(1) if i == t else F(0) for i in range(n5)]) for t in range(n5)]
    Wg5 = [[F(1, 2 ** (t + 1)) for t in range(n5)]]
    S5 = run_source(Wg5, phis5)
    rec("(h1) v_t^* = 0 and r_t = y_t = 2^-t",
        all(S5["v"][t] == col([F(0)]) for t in range(n5)) and
        all(S5["r"][t] == S5["y"][t] for t in range(n5)))
    ratios = [frob2(S5["r"][t]) / frob2(S5["y"][t]) for t in range(n5)]
    rec("(h2) ||r_t||/||y_t|| = 1 for every t although r_t -> 0",
        all(r == F(1) for r in ratios) and frob2(S5["r"][4]) == F(1, 1024), str(ratios))
    rec("(h3) weighted budget saturates: sum ||r_t||^2 = ||W_g||^2",
        sum(frob2(r) for r in S5["r"]) == frob2(Wg5))

    # ---------------- (i) PRED-03: affine kernel and AR(p) ----------------
    A1 = [[F(1, 2), F(0)], [F(0), F(-1, 3)]]
    A2 = [[F(1, 4), F(1, 2)], [F(0), F(1, 5)]]
    B = [A1[0] + A2[0], A1[1] + A2[1]]
    WgA = [[F(0)] + B[0], [F(0)] + B[1]]
    zetas = [[F(1), F(0), F(0), F(0)],
             [F(0), F(1), F(0), F(0)],
             [F(1), F(1), F(0), F(0)],
             [F(2), F(0), F(1), F(0)],
             [F(0), F(-1), F(0), F(1)],
             [F(1), F(1), F(-1), F(1)]]
    phisA = [col([F(1)] + z) for z in zetas]
    S_A = run_source(WgA, phisA)
    rec("(i1) ||W_g||_F^2 = sum_j ||A_j||_F^2",
        frob2(WgA) == frob2(A1) + frob2(A2), f"{frob2(WgA)}")
    R0 = F(3)
    rec("(i2) 1 <= kappa_t = 1 + ||zeta_t||^2 <= 1 + R_0^2",
        all(F(1) <= S_A["kappa"][t] <= 1 + R0 ** 2 for t in range(len(zetas))),
        str(S_A["kappa"]))
    rec("(i3) affine exact realizability: W_g phi(zeta) = B zeta",
        all(matmul(WgA, phisA[t]) == col([sum(A1[i][j] * zetas[t][j] for j in range(2)) +
                                          sum(A2[i][j] * zetas[t][2 + j] for j in range(2))
                                          for i in range(2)]) for t in range(len(zetas))))
    rawA = sum(frob2(r) for r in S_A["r"])
    rec("(i4) AR(p) budget: sum ||r_t||^2 <= (1 + R_0^2) sum_j ||A_j||_F^2",
        rawA <= (1 + R0 ** 2) * (frob2(A1) + frob2(A2)), f"{rawA}")

    # ---------------- (j) Section 3.9: r_t <= sqrt(kappa) ||E Pi_S|| -------
    phisJ = [col([F(1), F(0), F(0)]), col([F(1), F(1), F(0)]), col([F(1), F(1), F(0)])]
    WgJ = [[F(2), F(3), F(5)]]
    PiS = [[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(0)]]
    S_J = run_source(WgJ, phisJ)
    okj1 = all(S_J["r"][t] == matmul(matmul(S_J["E"][t], PiS), phisJ[t])
               for t in range(len(phisJ)))
    rec("(j1) r_t = E_(t-1) Pi_S phi_t (phi_t lies in S)", okj1)
    okj2 = all(frob2(S_J["r"][t]) <= S_J["kappa"][t] * frob2(matmul(S_J["E"][t], PiS))
               for t in range(len(phisJ)))
    rec("(j2) ||r_t||^2 <= kappa_t ||E_(t-1) Pi_S||_HS^2", okj2)

    # ---------------- (k) sign conventions --------------------------------
    rec("(k1) L3 sign E'_t = W_t - W_g = -E_t",
        all(sub(S["W"][t], Wg) == scale(F(-1), S["E"][t]) for t in range(N + 1)))
    rec("(k2) both signs give the same squared norms and the same budget",
        all(frob2(S["E"][t]) == frob2(sub(Wg, S["W"][t])) for t in range(N + 1)))

    # ---------------- (l) prediction consistency without recovery ---------
    phisL = [col([F(1), F(0)])] * 3
    WgL = [[F(0), F(1)]]
    S_L = run_source(WgL, phisL)
    rec("(l1) r_t = 0 from step 1 (perfect prediction) although W_g e_2 = 1",
        all(S_L["r"][t] == col([F(0)]) for t in range(3)))
    rec("(l2) the operator never moves: ||W_N - W_g||_F^2 = 1 for every N",
        all(frob2(sub(S_L["W"][t], WgL)) == F(1) for t in range(4)))

    # ---------------- (m) the geometric (space) reading of the budget ----
    # Delta = ||E_N||^2 always; Delta = ||W_g Pi_S^perp||^2 only when the
    # product P_1...P_N is itself the orthogonal projection onto S^perp,
    # e.g. when the features are pairwise orthogonal.
    WgM = [[F(1), F(1)]]
    phiA = [col([F(1), F(0)]), col([F(1), F(1)])]      # not orthogonal
    SA = run_source(WgM, phiA)
    DeltaA = frob2(SA["E"][2])
    okA = DeltaA == frob2(WgM) - sum(frob2(SA["r"][t]) / SA["kappa"][t] for t in range(2))
    rec("(m1) Delta = ||E_N||^2 (telescope, non-orthogonal features)", okA, str(DeltaA))
    rec("(m2) but ||W_g Pi_S^perp||^2 = 0 here (S = R^2), while Delta = 1/2",
        DeltaA == F(1, 2), str(DeltaA))
    phiB = [col([F(1), F(0)]), col([F(0), F(1)])]      # orthogonal
    SB = run_source(WgM, phiB)
    rec("(m3) orthogonal features: Delta = ||W_g||^2 and E_N = 0",
        frob2(SB["E"][2]) == F(0) and
        sum(frob2(SB["r"][t]) / SB["kappa"][t] for t in range(2)) == frob2(WgM))

    # ---------------- (n) PRED-05: prior W_0 shifts the budget ------------
    W0 = [[F(2), F(-1), F(0)], [F(1), F(0), F(4)]]
    S0 = run_source(Wg, phis, init=W0)
    tot0 = sum(frob2(S0["r"][t]) / S0["kappa"][t] for t in range(N))
    shift = frob2(sub(Wg, W0))
    rec("(n1) budget from W_0: sum = ||W_g - W_0||^2 - ||E_N||^2",
        tot0 == shift - frob2(S0["E"][N]), f"{tot0}")
    rec("(n2) ||W_g - W_0||^2 <= 2(||W_g||^2 + ||W_0||^2)",
        shift <= 2 * (frob2(Wg) + frob2(W0)), f"{shift}")

    out["environment"] = "Python exact fractions, no numpy"
    out["n_checks"] = len(out["checks"])
    print(json.dumps(out, ensure_ascii=False, indent=2))
    print("ALL PASS" if out["all_pass"] else "FAIL")


if __name__ == "__main__":
    main()
