"""Exact-arithmetic check of the algebraic skeleton of L3-RESTART.

All arithmetic is exact (fractions.Fraction); no floating point, no tolerance.

Checked here:
  (a) the CKD source update with exact labels Y_t = W_g phi_t and gain 1/kappa_t
      coincides with the projection form W_t = W_{t-1} + (W_g - W_{t-1}) nu nu^*
      and satisfies E_t = E_{t-1} (I - nu nu^*);
  (b) the projector Pi_t = I - nu_t nu_t^* is self-adjoint, idempotent, and
      kills phi_t (hence nu_t);
  (c) ||E_t||_F^2 is non-increasing: right multiplication by a projector;
  (d) the Section 4.1 failure boundary: d = 1, G = I_2, B = [0, 1], data
      confined to L = span{e_1}; then ||W_g||^2 = 1, ||W_g Pi_S||^2 = 0,
      W_g Pi_{S^perp} = [0, 1] != 0, and W_g + [0 1] matches every datum in L
      while differing from W_g;
  (e) the unnormalised-direction variant (gain 1, no 1/kappa): the update is
      still E_t = E_{t-1}(I - phi phi^*), which amplifies once kappa > 2.

This does NOT check the almost-sure limit — that is a probabilistic statement
(Kwapien-Mycielski Theorem 1), not an algebraic identity. Only the algebra of
(2.1) and the monotonicity of (2.5) are checked.

Run from the repository root:
    python -B research_materials/theory_work/noiseless_swarm/checks/check_l3_restart.py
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


def main():
    out = {"checks": [], "all_pass": True}

    def rec(name, ok, detail=""):
        out["checks"].append({"name": name, "pass": ok, "detail": detail})
        if not ok:
            out["all_pass"] = False

    # ---- (a)-(c): source update equals the projection update -------------
    d, n = 2, 3
    Wg = [[F(1), F(2), F(0)], [F(0), F(1), F(3)]]          # 2 x 3, arbitrary
    phis = [col([F(1), F(1), F(0)]),
            col([F(0), F(1), F(1)]),
            col([F(2), F(-1), F(1)]),
            col([F(1), F(0), F(-1)])]

    W = zeros(d, n)                                          # W_0 = 0
    E_prev = sub(W, Wg)                                      # E_0 = -W_g
    start = frob2(E_prev)
    for t, phi in enumerate(phis, start=1):
        Phiphi = matmul(phi, transpose(phi))
        kappa = matmul(transpose(phi), phi)[0][0]
        # source step with the exact label Y_t = W_g phi_t
        r = sub(matmul(Wg, phi), matmul(W, phi))
        W = add(W, scale(F(1) / kappa, matmul(r, transpose(phi))))
        E = sub(W, Wg)
        Pi = sub(eye(n), scale(F(1) / kappa, Phiphi))
        E_proj = matmul(E_prev, Pi)
        rec(f"(a) source update = projection form, t={t}", E == E_proj,
            "" if E == E_proj else str(E) + " vs " + str(E_proj))
        rec(f"(b1) Pi^2 = Pi, t={t}", matmul(Pi, Pi) == Pi)
        rec(f"(b2) Pi^T = Pi, t={t}", transpose(Pi) == Pi)
        rec(f"(b3) Pi phi = 0 (so Pi nu = 0), t={t}",
            all(x[0] == F(0) for x in matmul(Pi, phi)))
        rec(f"(c) ||E_t||^2 <= ||E_(t-1)||^2, t={t}",
            frob2(E) <= frob2(E_prev), f"{frob2(E)} <= {frob2(E_prev)}")
        E_prev = E
    rec("(c) strict decrease over the four steps in total",
        frob2(E_prev) < start, f"{frob2(E_prev)} < {start}")

    # ---- (d): the Section 4.1 failure boundary --------------------------
    Wg1 = [[F(0), F(1)]]                                     # B = [0 1], G = I_2
    PiS = [[F(1), F(0)], [F(0), F(0)]]                       # S = span{e_1}
    PiSperp = [[F(0), F(0)], [F(0), F(1)]]
    full = frob2(Wg1)
    part = frob2(matmul(Wg1, PiS))
    rec("(d1) failure instance: ||W_g||^2 = 1", full == F(1), str(full))
    rec("(d2) failure instance: ||W_g Pi_S||^2 = 0 < 1", part == F(0) and part < full,
        f"{part} < {full}")
    rec("(d3) failure instance: W_g Pi_{S^perp} = [0, 1] != 0",
        matmul(Wg1, PiSperp) == [[F(0), F(1)]], str(matmul(Wg1, PiSperp)))
    Fop = [[F(0), F(1)]]                                     # F|_S = 0, F != 0
    W2 = add(Wg1, Fop)
    z = col([F(2), F(0)])                                    # any z in L
    rec("(d4) W_g + F matches every datum in L but differs from W_g",
        matmul(W2, z) == matmul(Wg1, z) and W2 != Wg1,
        f"{matmul(W2, z)} vs {matmul(Wg1, z)}")

    # ---- (e): unnormalised direction, gain 1 ---------------------------
    phi = col([F(2), F(1), F(-1)])                           # kappa = 6
    W0 = zeros(d, n)
    E0 = sub(W0, Wg)
    r = sub(matmul(Wg, phi), matmul(W0, phi))
    W1 = add(W0, matmul(r, transpose(phi)))                  # gain 1, no 1/kappa
    E1 = sub(W1, Wg)
    rec("(e1) unnormalised direction: E_1 = E_0 (I - phi phi^T)",
        E1 == matmul(E0, sub(eye(n), matmul(phi, transpose(phi)))))

    phi3 = col([F(3), F(0), F(0)])                           # kappa = 9 > 2
    E0a = [[F(1), F(0), F(0)]]
    E1a = matmul(E0a, sub(eye(n), matmul(phi3, transpose(phi3))))
    rec("(e2) amplification: ||E_1||_F^2 = 64 > 1 = ||E_0||_F^2",
        frob2(E1a) == F(64) and frob2(E0a) == F(1),
        f"{frob2(E1a)} vs {frob2(E0a)}")

    out["environment"] = "Python exact fractions, no numpy"
    out["n_checks"] = len(out["checks"])
    print(json.dumps(out, ensure_ascii=False, indent=2))
    print("ALL PASS" if out["all_pass"] else "FAIL")


if __name__ == "__main__":
    main()
