"""M1 v01 (results/M1/critical_window_v01.md, sha256 a718b86b...e71ee) checks.

Reviewer @quartz.  Nothing is imported from the author.  Section 3's three
algebraic/contour claims are tested on an explicit small matched-row model with
a genuinely varying metric.  Matrices live on the active block t = 1..T
(array index t-1), which is what the manuscript means.

Manuscript objects (section 3):

  Q_ts = 1_{s<=t} exp(w_t^T w_s - ||w_s||^2),  Z_t = sum_{s<=t} Q_ts,
  A = D_Z^-1 Q,   M = I - A,   r^(0) = y,   r^(L+1) = M r^(L) + D_Z^-1 y,
  A r* = D_Z^-1 y  (equivalently Q r* = y),
  (8)  r^(L) = M^L y + r* - (M^L r*),
  D_xi = diag(xi_t),  A~ = D_xi A D_xi^-1,  y~ = D_xi y,
  u_T(p) = [(I + p A~)^-1 y~]_T,  integrand (1+1/p)^L u_T(p) dp/p.

Checks
  A. (8) against the direct recursion, depths 0..6, row T
  B. (I - zeta(I-A~))^-1 = (1+p)(I + p A~)^-1 with p = zeta/(1-zeta)
  C. (1/2 pi i) oint_{|p|=rho} (1+1/p)^L u_T(p) dp/p == (M~^L y~)_T, several rho
  D. structural facts the contour split needs: Z_t >= 1 (so every pole -Z_t of
     (I + p A~)^-1 lies outside |p| < 1), A lower triangular, Q_tt = 1,
     xi not constant (so the conjugation is not a no-op).

Model: w_t = r_t (cos t a, sin t a), 1-based, Q_tt = 1, ||w_t|| growing in t.
"""
import json
import cmath
from math import cos, sin, exp, pi

ANG = 0.7
T = 5
REP = {}

r = [0.0] + [1.0 + 0.1 * t for t in range(1, T + 1)]
w = [(0.0, 0.0)] + [(r[t] * cos(t * ANG), r[t] * sin(t * ANG))
                    for t in range(1, T + 1)]
y = [0.0] + [(-1.0) ** (t - 1) for t in range(1, T + 1)]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def matmul(A, B):
    m = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(m)) for j in range(m)]
            for i in range(m)]


def matvec(A, v):
    return [sum(A[i][k] * v[k] for k in range(len(v))) for i in range(len(A))]


def eye(m):
    return [[1.0 if i == j else 0.0 for j in range(m)] for i in range(m)]


def add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A))] for i in range(len(A))]


def scale(A, c):
    return [[c * A[i][j] for j in range(len(A))] for i in range(len(A))]


def inverse(A):
    m = len(A)
    W = [row[:] + [1.0 if i == j else 0.0 for j in range(m)]
         for i, row in enumerate(A)]
    for col in range(m):
        piv = max(range(col, m), key=lambda i: abs(W[i][col]))
        W[col], W[piv] = W[piv], W[col]
        pv = W[col][col]
        W[col] = [x / pv for x in W[col]]
        for i in range(m):
            if i != col and W[i][col] != 0.0:
                f = W[i][col]
                W[i] = [a - f * b for a, b in zip(W[i], W[col])]
    return [row[m:] for row in W]


def mpow(A, k):
    R = eye(len(A))
    for _ in range(k):
        R = matmul(R, A)
    return R


# ---- model, active block t = 1..T as index t-1 --------------------------
Q = [[0.0] * T for _ in range(T)]
for ti in range(T):                       # ti is 0-based; time t = ti + 1
    for si in range(ti + 1):
        Q[ti][si] = exp(dot(w[ti + 1], w[si + 1]) - dot(w[si + 1], w[si + 1]))
Z = [sum(Q[ti][si] for si in range(ti + 1)) for ti in range(T)]
xi = [exp(-dot(w[ti + 1], w[ti + 1]) / 2.0) for ti in range(T)]

A = [[Q[ti][si] / Z[ti] for si in range(T)] for ti in range(T)]
M = add(eye(T), scale(A, -1.0))
At = [[xi[ti] * A[ti][si] / xi[si] for si in range(T)] for ti in range(T)]
Mt = add(eye(T), scale(At, -1.0))

yv = [y[ti + 1] for ti in range(T)]
dzy = [yv[ti] / Z[ti] for ti in range(T)]
rstar = matvec(inverse(A), dzy)
rstar_resid = max(abs(a - b) for a, b in zip(matvec(Q, rstar), yv))
rst_t = [xi[ti] * rstar[ti] for ti in range(T)]
y_t = [xi[ti] * yv[ti] for ti in range(T)]

REP["model"] = {
    "T": T,
    "Z_t": Z,
    "Z_t_ge_1": all(z >= 1.0 for z in Z),
    "Q_tt_is_1": all(abs(Q[ti][ti] - 1.0) < 1e-14 for ti in range(T)),
    "A_lower_triangular": all(A[ti][si] == 0.0 for ti in range(T)
                              for si in range(T) if si > ti),
    "A_tt_is_1_over_Z_t": max(abs(A[ti][ti] - 1.0 / Z[ti])
                              for ti in range(T)),
    "poles_of_I_plus_p_At_at_minus_Z": [-z for z in Z],
    "min_abs_pole": min(Z),
    "min_abs_pole_strictly_gt_1": min(Z) > 1.0,
    "min_abs_pole_eq_1_boundary": abs(min(Z) - 1.0) < 1e-13,
    "xi_range": [min(xi), max(xi)],
    "xi_not_constant": max(xi) - min(xi) > 0.1,
    "rstar_residual_Q_rstar_eq_y": rstar_resid,
}

# ---- A. decomposition (8), row T ---------------------------------------
layers = [yv[:]]
rr = yv[:]
for _ in range(6):
    rr = [a + b for a, b in zip(matvec(M, rr), dzy)]
    layers.append(rr)

REP["A"] = []
for L in range(0, 7):
    Ml = mpow(M, L)
    alt = [a + b - c for a, b, c in zip(matvec(Ml, yv), rstar,
                                       matvec(Ml, rstar))]
    err = abs(layers[L][T - 1] - alt[T - 1])
    REP["A"].append({"L": L, "row_T_err": err, "pass": err < 1e-10})
REP["A_ok"] = all(v["pass"] for v in REP["A"])

# ---- B. resolvent identity around the unit-circle layer variable -------
REP["B"] = []
for zeta in [0.3 + 0.2j, -0.4 + 0.1j, 0.1 - 0.5j, 0.6 - 0.25j]:
    p = zeta / (1.0 - zeta)
    X = add(eye(T), scale(add(eye(T), scale(At, -1.0)), -zeta))
    Ri = inverse(X)
    Yres = scale(inverse(add(eye(T), scale(At, p))), 1.0 + p)
    err = max(abs(Ri[i][j] - Yres[i][j]) for i in range(T) for j in range(T))
    REP["B"].append({"zeta": str(zeta), "maxerr": err, "pass": err < 1e-9})
REP["B_ok"] = all(v["pass"] for v in REP["B"])

# ---- C. Cauchy: the dp/p bookkeeping of section 3 ----------------------
REP["C"] = []
for L in range(0, 5):
    exact_t = matvec(mpow(Mt, L), y_t)[T - 1]
    for rho in (0.05, 0.1, 0.2, 0.5):
        N = 4000
        s = 0.0j
        for j in range(N):
            p = rho * cmath.exp(2.0j * pi * j / N)
            u = matvec(inverse(add(eye(T), scale(At, p))), y_t)
            s += (1.0 + 1.0 / p) ** L * u[T - 1] / p * (1j * p)
        approx = (s * (2.0 * pi / N) / (2.0 * pi * 1j)).real
        REP["C"].append({"L": L, "rho": rho, "approx": approx,
                         "exact": exact_t, "err": abs(approx - exact_t)})
REP["C_max_err"] = max(abs(v["err"]) for v in REP["C"])
REP["C_ok"] = REP["C_max_err"] < 1e-6

# ---- D. the fixed-point correction's a_T --------------------------------
aT = (sum(Z[t] ** 2 * rst_t[t] ** 2 for t in range(1, T)) / T) ** 0.5
REP["D"] = {"a_T_here": aT, "a_T_finite": aT < 1e6,
            "note": "T=5 only compiles the definition; the T->inf rate is "
                    "the actual claim of section 3"}

print(json.dumps(REP, indent=2))
