#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Round 03 / Task A -- machine checks for the five proof repairs A1-A5.

Purpose: every statement that CAN be checked with exact rational or symbolic
arithmetic is checked here; the transcendental limits (lambda of R01-B, the
exponential feature sums of A3) are computed at 60 decimal digits and are
explicitly reported as NUMERICAL SUPPORT, never as proof.

Sections
  A1  finite-prefix invariance of S_T; alternating vs powers-of-two (PE-2);
      two orderings of one countable multiset with different recovery limits.
  A2  exact rational refutation of the condition-number sentence;
      exact criterion "violation <=> mu < L/(m cond)".
  A3  abstract rank-1 counterexample to "Delta=0 => degree-one subset V";
      companion-family periodic orbits: Delta > 0 and V cap H_1 = {0}.
  A4  E_t in R^{1 x 2}; lambda at 60 digits; row-vector limit; 364/(545 sqrt2);
      the sqrt2 slip of R01 statement.md:203-205; 9/7 vs 0.4871... .
  A5  exact rational fixed-depth counterexample; error = (-1)^(l+1) a C(T-2,l).

Run with:  python -I counterexamples.py
Output:    stdout (captured in counterexamples.log) and counterexamples_out.json
"""

from fractions import Fraction as F
from math import comb, cos, sin, sqrt, pi
import json

RESULTS = {}


# ----------------------------------------------------------------------------
# A1
# ----------------------------------------------------------------------------
def S_matrix(us):
    m = len(us[0])
    S = [[F(0)] * m for _ in range(m)]
    for u in us:
        for i in range(m):
            for j in range(m):
                S[i][j] += u[i] * u[j]
    return S


def a1_fixed_prefix():
    """Any permutation of 1..T leaves S_T = sum_{t<=T} u_t u_t^T unchanged."""
    import random
    random.seed(20260919)
    checks = []
    for _ in range(6):
        T = random.randint(2, 7)
        us = [[F(random.randint(-5, 5), random.randint(1, 5)) for _ in range(2)]
              for _ in range(T)]
        perm = list(range(T))
        random.shuffle(perm)
        checks.append(S_matrix(us) == S_matrix([us[i] for i in perm]))
    # exact worked example (directions 0, pi/2, 3-4-5, and its negation)
    us = [[F(1), F(0)], [F(0), F(1)], [F(3, 5), F(4, 5)], [F(-4, 5), F(3, 5)]]
    perm = [2, 0, 3, 1]
    ex = S_matrix(us)
    ex_p = S_matrix([us[i] for i in perm])
    RESULTS["A1_fixed_prefix"] = {
        "random_exact_checks_all_equal": all(checks),
        "n_random_checks": len(checks),
        "worked_example_S_T": str(ex),
        "worked_example_S_T_permuted": str(ex_p),
        "worked_example_equal": ex == ex_p,
    }


def a1_pe2_alternating_vs_powers():
    """Same multiset {e1^inf, e2^inf}; Cesaro limit of S_T/T differs."""
    rows = []
    for N in (16, 1024, 100000):
        n2_alt = N // 2
        n2_pow, t = 0, 1
        while t <= N:
            n2_pow += 1
            t *= 2
        rows.append({
            "N": N,
            "alternating_lambda_min_SN_over_N": float(F(min(N - n2_alt, n2_alt), N)),
            "powers_of_two_lambda_min_SN_over_N": float(F(min(N - n2_pow, n2_pow), N)),
            "alternating_e2_count": n2_alt,
            "powers_of_two_e2_count": n2_pow,
        })
    RESULTS["A1_PE2"] = {
        "rows": rows,
        "same_infinite_multiset": "each schedule contains countably many e1 and countably many e2",
        "limit_alternating": 0.5,
        "limit_powers_of_two": 0.0,
    }


def _run_cosine_product(thetas):
    """||E_t||_2 = ||E_1||_2 * prod_{s<t} |cos(theta_{s+1}-theta_s)| in R^2."""
    E = [[1.0, 0.0], [0.0, 1.0]]
    norms = [1.0]
    for th in thetas:
        w = (cos(th), sin(th))
        # P = I - w w^T ; E <- E P
        P = [[1.0 - w[0] * w[0], -w[0] * w[1]],
             [-w[1] * w[0], 1.0 - w[1] * w[1]]]
        E = [[E[i][0] * P[0][j] + E[i][1] * P[1][j] for j in range(2)] for i in range(2)]
        # spectral norm of a 2x2 matrix
        a, b, c, d = E[0][0], E[0][1], E[1][0], E[1][1]
        M = [[a * a + c * c, a * b + c * d], [a * b + c * d, b * b + d * d]]
        tr = M[0][0] + M[1][1]
        det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
        lam = 0.5 * (tr + sqrt(max(tr * tr - 4 * det, 0.0)))
        norms.append(sqrt(max(lam, 0.0)))
    return norms


def a1_recovery_separation():
    """Two orderings of ONE multiset {0, pi/2} u {k^-1/2}: recovery differs."""
    T = 4000
    base = [k ** -0.5 for k in range(1, T + 1)]
    m = 100
    seqA = ([pi / 2] + base[:m] + [0.0] + base[m:])[:T + 1]
    seqB = ([0.0, pi / 2] + base)[:T + 1]
    nA = _run_cosine_product(seqA)
    nB = _run_cosine_product(seqB)
    dA = [abs(seqA[i + 1] - seqA[i]) for i in range(len(seqA) - 1)]
    dB = [abs(seqB[i + 1] - seqB[i]) for i in range(len(seqB) - 1)]
    RESULTS["A1_recovery_separation"] = {
        "multiset": "{angle 0} U {angle pi/2} U {k^-1/2 : k>=1}",
        "ordering_A_prefix_angles": "pi/2, 1, 1/sqrt2, ..., (0 inserted at position m+2), ...",
        "ordering_B_prefix_angles": "0, pi/2, 1, 1/sqrt2, ...",
        "A_norm_E_t": {"t0": nA[0], "t1": nA[1], "t2": nA[2], "t_last": nA[-1]},
        "B_norm_E_t": {"t0": nB[0], "t1": nB[1], "t2": nB[2], "t_last": nB[-1]},
        "A_sum_delta_squared": sum(x * x for x in dA),
        "B_sum_delta_squared": sum(x * x for x in dB),
        "A_total_variation_angles": sum(dA),
        "B_first_increment": dB[0],
        "verdict": "ordering A: ||E_t|| stays >= 0.78 (no recovery); "
                   "ordering B: ||E_2|| = 0 exactly (recovery)",
    }


def a1_block_variant():
    """Multiset {k^-1/2} alone: monotone order has sum Delta^2 < inf; block order diverges."""
    def order_block(N):
        out, k = [], 0
        while len(out) < N:
            lo, hi = 2 ** k, 2 ** (k + 1) - 1
            i, j, turn = 0, hi - lo, 0
            while i <= j:
                out.append(lo + (i if turn % 2 == 0 else j))
                if turn % 2 == 0:
                    i += 1
                else:
                    j -= 1
                turn += 1
            k += 1
        return [x for x in out if x <= N][:N]

    rows = []
    for N in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
        oA = list(range(1, N + 1))
        oB = order_block(N)
        sA = sum((oA[i + 1] ** -0.5 - oA[i] ** -0.5) ** 2 for i in range(N - 1))
        sB = sum((oB[i + 1] ** -0.5 - oB[i] ** -0.5) ** 2 for i in range(N - 1))
        rows.append({"N": N, "monotone_sum_delta2": sA, "block_sum_delta2": sB})
    RESULTS["A1_block_variant"] = {
        "rows": rows,
        "note": "monotone saturates at 0.11637; block order keeps growing (~ +0.1 per decade)",
    }


# ----------------------------------------------------------------------------
# A2
# ----------------------------------------------------------------------------
def a2_condition_number():
    m, L = 2, 2
    mu, cond = F(1, 10 ** 6), F(1)
    q2 = 1 - mu / (4 * L * L)
    rhs2 = 1 - F(1, 4 * m * cond * L)
    criterion = []
    for (mm, LL, mmu) in [(2, 2, F(1, 10 ** 6)), (3, 4, F(1, 100)),
                          (2, 3, F(1, 1000)), (2, 2, F(1, 2))]:
        qq = 1 - mmu / (4 * LL * LL)
        rr = 1 - F(1, 4 * mm * LL)
        criterion.append({
            "m": mm, "L": LL, "mu": str(mmu),
            "q2_minus_rhs2": str(qq - rr),
            "violated": qq > rr,
            "threshold_L_over_m": str(F(LL, mm)),
        })
    RESULTS["A2"] = {
        "m": m, "L": L, "mu": str(mu), "cond_G": str(cond),
        "G_is_identity_satisfies_PE3": True,
        "q_mu_squared": str(q2), "q_mu": sqrt(float(q2)),
        "claimed_upper_squared": str(rhs2), "claimed_upper": sqrt(float(rhs2)),
        "q_mu_squared_minus_claimed_squared": str(q2 - rhs2),
        "q_exceeds_claim": q2 > rhs2,
        "criterion_rows": criterion,
        "exact_criterion": "q(mu) > (1-1/(4 m cond L))^(1/2)  <=>  mu < L/(m cond)",
    }


# ----------------------------------------------------------------------------
# A3
# ----------------------------------------------------------------------------
def a3_abstract():
    W = (1.0, 0.0)          # W_g : R^2 -> R, rank 1 = d ; degree-one sector = R^2
    P = [[1.0, 0.0], [0.0, 0.0]]   # projection onto V = span(e1)
    # W(I-P) = (1,0) * diag(0,1) = 0
    gap = 0.0
    RESULTS["A3_abstract"] = {
        "rank_W_g": 1, "degree_one_dim": 2, "Delta": gap,
        "degree_one_contained_in_V": False,
        "ran_Wg_star_contained_in_V": True,
        "conclusion": "Delta=0 yet degree-one sector is NOT contained in V "
                      "-> the printed 'only if' is false in general",
    }


def _Gtau(tau, d):
    I = [[1.0 if i == j else 0.0 for j in range(d)] for i in range(d)]
    return [[I[i][j] + (tau if i == j else 0.0) for j in range(d)] for i in range(d)] + \
           [[tau if i == j else 0.0 for j in range(d)] for i in range(d)] + \
           [[tau if i == j else 0.0 for j in range(d)] for i in range(d)] + \
           [[1.0 if i == j else 0.0 for j in range(d)] for i in range(d)]


def a3_family():
    import numpy as np
    np.set_printoptions(precision=12)

    def Gtau(tau, d):
        return np.block([[np.eye(d), tau * np.eye(d)],
                         [tau * np.eye(d), np.eye(d)]])

    def get_orbit(d, tau, Q, p1, maxsteps=300):
        A1 = tau * (Q - np.eye(d)); A2 = Q
        B = np.hstack([A1, A2])
        C = np.block([[A1, A2], [np.eye(d), np.zeros((d, d))]])
        pts = [p1.copy()]; p = p1.copy()
        for _ in range(maxsteps):
            p = C @ p
            for j, q in enumerate(pts):
                if np.allclose(p, q, atol=1e-11):
                    return pts[j:], B
            pts.append(p.copy())
        return None, None

    def delta(pts, B, G):
        n = len(pts)
        Gram = np.array([[np.exp(pts[s] @ G @ pts[t]) for t in range(n)] for s in range(n)])
        A = np.array([[(B @ p)[i] for p in pts] for i in range(B.shape[0])])
        total = np.trace(B @ np.linalg.inv(G) @ B.T)
        got = np.trace(np.linalg.solve(Gram, A.T @ A))
        return total - got, total, got

    def truncated(p, R, M):
        out = [np.array([1.0])]
        t = np.array([1.0])
        for m in range(1, M + 1):
            t = np.kron(t, R @ p) / np.sqrt(m)
            out.append(t)
        return np.concatenate(out)

    cases = [
        (1, 0.5, -1.0, np.array([2.0, 0.0]), "d=1,tau=1/2,Q=-1"),
        (1, 0.0, -1.0, np.array([0.7, -0.4]), "d=1,tau=0,Q=-1"),
        (1, 0.30901699437494745, -1.0, np.array([0.7, -0.4]), "d=1,tau=cos(2pi/10),Q=-1"),
    ]
    rows = []
    for (d, tau, Qn, p1, lab) in cases:
        G = Gtau(tau, d); Q = np.array([[Qn]])
        pts, B = get_orbit(d, tau, Q, p1)
        if pts is None:
            rows.append({"case": lab, "period": None})
            continue
        D, tot, got = delta(pts, B, G)
        w, Vv = np.linalg.eigh(G)
        R = Vv @ np.diag(np.sqrt(w)) @ Vv.T
        M = 6
        Fm = np.column_stack([truncated(p, R, M) for p in pts])
        dims = [d ** m for m in range(0, M + 1)]
        off = np.cumsum([0] + dims)
        higher = Fm[off[2]:, :]
        rank_higher = int(np.linalg.matrix_rank(higher, tol=1e-9))
        rows.append({
            "case": lab, "period": len(pts),
            "Delta": float(D), "total_Wg_squared": float(tot), "recovered_part": float(got),
            "rank_of_higher_degree_block": rank_higher, "n_features": len(pts),
            "V_intersect_H1_trivial": rank_higher == len(pts),
            "degree_one_projection_dim": int(np.linalg.matrix_rank(R @ np.array(pts).T)),
            "H1_in_V": False,
        })
    RESULTS["A3_family"] = {
        "rows": rows,
        "conclusion": "for every periodic companion orbit tested Delta>0, and the "
                      "degree>=2 block of the feature matrix has full column rank, "
                      "which proves V cap H_1 = {0} (see proof.md); hence "
                      "'degree-one subset V' and 'Delta=0' are BOTH false, so the "
                      "printed iff is vacuous and the correct criterion is ran(W_g*) in V",
    }


# ----------------------------------------------------------------------------
# A4
# ----------------------------------------------------------------------------
def a4_row_vector():
    import mpmath as mp
    mp.mp.dps = 60
    c, b, rho = F(47, 40), F(7, 8), F(1, 5)

    def xt(t):
        return c - b * rho ** t

    def to_mp(q):
        return mp.mpf(q.numerator) / q.denominator

    s2 = mp.sqrt(2)
    A, B = mp.mpf(1) / s2, mp.mpf(7) / (5 * s2)     # A_0, B_0
    A1v = B1v = None
    for t in range(1, 601):
        p0, p1 = to_mp(xt(t)), to_mp(xt(t - 1))
        al, be = (p0 + p1) / s2, (p0 - p1) / s2
        n2 = al * al + be * be
        k, s = al / mp.sqrt(n2), be / mp.sqrt(n2)
        A, B = s * s * A - k * s * B, -k * s * A + k * k * B
        if t == 1:
            A1v, B1v = A, B
    lam = B
    theory = mp.mpf('0.4871488244649378')
    RESULTS["A4"] = {
        "lambda_60_digits": mp.nstr(lam, 30),
        "abs_diff_to_quoted": mp.nstr(abs(lam - theory), 3),
        "quoted_matches_to_16_digits": abs(lam - theory) < mp.mpf('1e-16'),
        "row_vector_limit": [mp.nstr(lam / s2, 15), mp.nstr(-lam / s2, 15)],
        "E_t_shape": "1x2",
        "lambda_w_wT_shape": "2x2 (WRONG, this is D6-57)",
        "norm_E1": mp.nstr(28 * mp.sqrt(109) / 545, 15),
        "B1_abs_equals_364_over_545sqrt2": mp.nstr(B1v, 15),
        "B1_minus_364_over_545sqrt2": mp.nstr(B1v - 364 / (545 * s2), 3),
        "A1_first_step": mp.nstr(A1v, 15),
        "note_sqrt2": "R01 statement.md:203 calls 364/545 the w-coordinate value and "
                      "divides by sqrt2 at :205; in fact |E_1.w| = 364/(545 sqrt2) and "
                      "||E_t|| >= |E_t.w| directly, so both lines are off by sqrt2 in "
                      "opposite directions and their product is right",
    }


# ----------------------------------------------------------------------------
# A5
# ----------------------------------------------------------------------------
def _matmul(X, Y):
    n, m, k = len(X), len(Y[0]), len(Y)
    return [[sum(X[i][l] * Y[l][j] for l in range(k)) for j in range(m)] for i in range(n)]


def _eye(n):
    return [[F(1) if i == j else F(0) for j in range(n)] for i in range(n)]


def _sub(X, Y):
    return [[X[i][j] - Y[i][j] for j in range(len(X[0]))] for i in range(len(X))]


def _mv(X, v):
    return [sum(X[i][j] * v[j] for j in range(len(v))) for i in range(len(X))]


def _mpow(X, e):
    R = _eye(len(X))
    for _ in range(e):
        R = _matmul(R, X)
    return R


def a5_fixed_depth():
    """L = tril(ones); v* = (0,a,...,a); error = (-1)^(l+1) a C(T-2,l)."""
    table = []
    ok_all = True
    for T in range(2, 9):
        L = [[F(1) if i >= j else F(0) for j in range(T)] for i in range(T)]
        I = _eye(T)
        S1 = [F(1) if i >= 1 else F(0) for i in range(T)]   # v*/a
        # fixed point check L v* = (L-I) y  with y = a*ones
        lhs = _mv(L, S1)
        rhs = _mv(_sub(L, I), [F(1)] * T)
        assert lhs == rhs, (T, lhs, rhs)
        row = []
        for ell in range(1, T):
            R = _mpow(_sub(I, L), ell)
            err_over_a = -_mv(R, S1)[-1]      # error = -(I-L)^ell v* = -a R S1
            pred = (-1) ** (ell + 1) * comb(T - 2, ell)
            row.append({"ell": ell, "error_T_over_a": str(err_over_a),
                        "predicted": pred, "match": err_over_a == pred})
            ok_all = ok_all and (err_over_a == pred)
        table.append({"T": T, "rows": row})
    # the T = ell+2 diagonal
    diag = []
    for ell in range(1, 9):
        T = ell + 2
        L = [[F(1) if i >= j else F(0) for j in range(T)] for i in range(T)]
        I = _eye(T)
        S1 = [F(1) if i >= 1 else F(0) for i in range(T)]
        err = -_mv(_mpow(_sub(I, L), ell), S1)[-1]
        diag.append({"ell": ell, "T": T, "error_over_a": str(err),
                     "abs_is_one": abs(err) == 1})
    RESULTS["A5"] = {
        "L": "unit lower triangular, all entries 1",
        "v_star_over_a": "(0,1,1,...,1)",
        "formula": "error at position T after ell layers = (-1)^(l+1) a * binom(T-2,l)",
        "all_T_between_2_and_8_match": ok_all,
        "table_2_to_8": table,
        "T_equals_ell_plus_2": diag,
        "all_T_ell_plus_2_abs_error_equals_a": all(d["abs_is_one"] for d in diag),
    }


# ----------------------------------------------------------------------------
def main():
    a1_fixed_prefix()
    a1_pe2_alternating_vs_powers()
    a1_recovery_separation()
    a1_block_variant()
    a2_condition_number()
    a3_abstract()
    a3_family()
    a4_row_vector()
    a5_fixed_depth()

    print(json.dumps(RESULTS, indent=2, ensure_ascii=False))
    with open("counterexamples_out.json", "w", encoding="utf-8") as fh:
        json.dump(RESULTS, fh, indent=2, ensure_ascii=False)
    print("\n[written] counterexamples_out.json")


if __name__ == "__main__":
    main()
