"""Independent checks of the Q1 finite Fock budget certificate (@quartz).

Rebuilds the quantitative objects from the frozen metric; imports nothing
from the author's script. Run: python -I -B q1_fock_check_v01.py
"""

import json
import random
from fractions import Fraction
from math import cos, sin, factorial, pi

random.seed(20261211)
OUT = {}


def wvec(t):
    return [cos(t[0]), sin(t[0]), cos(t[1]), sin(t[1])]


# ---------------------------------------------------------------- 1 metric
# G on v = (cos t1, sin t1, cos t2, sin t2): diag 2I, cross diag(3/4, 1/4)
def c_matrix(t, p):
    v, y = wvec(t), wvec(p)
    return (2.0 * (v[0] * y[0] + v[1] * y[1] + v[2] * y[2] + v[3] * y[3])
            + 0.75 * (v[0] * y[2] + v[2] * y[0])
            + 0.25 * (v[1] * y[3] + v[3] * y[1]))


def c_bilinear(t, p):
    s = 2 * (cos(t[0] - p[0]) + cos(t[1] - p[1]))
    s += 0.5 * (cos(t[0] - p[1]) + cos(t[1] - p[0]))
    s += 0.25 * (cos(t[0] + p[1]) + cos(t[1] + p[0]))
    return s


# KERNEL_STEPS of the author, rebuilt as the integer numerator over 8 of c
STEPS = ((1, 0, 1, 0, 8), (-1, 0, -1, 0, 8), (0, 1, 0, 1, 8), (0, -1, 0, -1, 8),
         (1, 0, 0, 1, 2), (-1, 0, 0, -1, 2), (0, 1, 1, 0, 2), (0, -1, -1, 0, 2),
         (1, 0, 0, -1, 1), (-1, 0, 0, 1, 1), (0, 1, -1, 0, 1), (0, -1, 1, 0, 1))


def c_steps(t, p):
    s = 0.0
    for a, b, c, d, w in STEPS:
        s += w * (cos(a * t[0] + b * t[1] - c * p[0] - d * p[1]) / 8.0)
    return s


def normw2(t):
    v = wvec(t)
    return (2.0 * sum(x * x for x in v)
            + 2 * 0.75 * v[0] * v[2] + 2 * 0.25 * v[1] * v[3])


def r_of(t):
    return cos(t[0] - t[1]) + 0.5 * cos(t[0] + t[1])


err_bil = err_steps = 0.0
for _ in range(300):
    t = (random.uniform(-4, 4), random.uniform(-4, 4))
    p = (random.uniform(-4, 4), random.uniform(-4, 4))
    err_bil = max(err_bil, abs(c_matrix(t, p) - c_bilinear(t, p)))
    err_steps = max(err_steps, abs(c_matrix(t, p) - c_steps(t, p)))
OUT["metric_vs_bilinear_max_err"] = err_bil
OUT["metric_vs_kernel_steps_max_err"] = err_steps

gmin, gmax, rerr = 99.0, -99.0, 0.0
N = 180
for i in range(N):
    for j in range(N):
        t = (2 * pi * i / N, 2 * pi * j / N)
        w2 = normw2(t)
        gmin, gmax = min(gmin, w2), max(gmax, w2)
        rerr = max(rerr, abs(w2 - (4.0 + r_of(t))))
OUT["normw2_grid_min"] = gmin
OUT["normw2_grid_max"] = gmax
OUT["normw2_vs_4_plus_r_max_err"] = rerr
OUT["weight_sum_steps"] = sum(s[-1] for s in STEPS)

# ------------------------------------------------- 2 exact weight polynomial
# r = cos(t1-t2) + (1/2)cos(t1+t2);  B_J = sum_{j<=J} (-r)^j / j!
SHIFTS = ((1, -1, 2), (-1, 1, 2), (1, 1, 1), (-1, -1, 1))  # weight/4 of r
WEIGHT_DEGREE = 20


def rstep(state):
    out = {}
    for (a, b), co in state.items():
        for c, d, w in SHIFTS:
            k = (a + c, b + d)
            out[k] = out.get(k, Fraction(0)) + co * Fraction(w, 4)
    return out


state = {(0, 0): Fraction(1)}
weight = {}
for j in range(WEIGHT_DEGREE + 1):
    if j:
        state = rstep(state)
    fac = factorial(j)
    sg = Fraction(-1) ** j
    for k, co in state.items():
        weight[k] = weight.get(k, Fraction(0)) + co * sg / fac

OUT["weight_num_fourier_coeffs"] = len(weight)


def eval_trig(coeffs, te):
    return float(sum(co * cos(a * te[0] + b * te[1])
                     for (a, b), co in coeffs.items()))


def bj_exact(te):
    r = r_of(te)
    return sum((-r) ** j / factorial(j) for j in range(WEIGHT_DEGREE + 1))


err_w, wmin = 0.0, 99.0
for _ in range(200):
    te = (random.uniform(-pi, pi), random.uniform(-pi, pi))
    v = eval_trig(weight, te)
    err_w = max(err_w, abs(v - bj_exact(te)))
    wmin = min(wmin, v)
OUT["BJ_vs_taylor_max_err"] = err_w
OUT["BJ_min_on_samples"] = wmin
OUT["weight_error_const"] = float(300 * Fraction(3, 2) ** 21 / factorial(21))

# --------------------------------------------- 3 parity of the kernel powers
# k_p[(a,b,c,d)] = integer coeff of cos(a th1 + b th2 - c ph1 - d ph2) in c^p
def next_power(prev):
    out = {}
    for (a, b, c, d), co in prev.items():
        for e, f, g, h, w in STEPS:
            k = (a + e, b + f, c + g, d + h)
            out[k] = out.get(k, 0) + co * w
    return out


powers = [{(0, 0, 0, 0): 1}]
for _ in range(6):
    powers.append(next_power(powers[-1]))
OUT["kernel_terms_by_degree"] = [len(p) for p in powers]
OUT["kernel_weight_sum_p1"] = sum(powers[1].values())

# matrix element of C_p between odd-word-length modes u, v:
#   k_p[u,v] + refl*k_p[u,-v]   (refl=+1 for the cosine sector)
def elem(p, u, v, refl=1):
    return (powers[p].get((u[0], u[1], v[0], v[1]), 0)
            + refl * powers[p].get((u[0], u[1], -v[0], -v[1]), 0))


def wlen(u):
    return abs(u[0]) + abs(u[1])


pairs = [((1, 0), (1, 0)), ((1, 0), (0, 1)), ((1, 0), (3, 0)),
         ((0, 1), (0, 1)), ((2, 1), (1, 0)), ((3, 0), (1, 2))]
even_vals, odd_vals = [], []
for u, v in pairs:
    assert wlen(u) % 2 == 1 and wlen(v) % 2 == 1
    even_vals.append([elem(p, u, v) for p in (2, 4)])
    odd_vals.append([elem(p, u, v) for p in (1, 3)])
OUT["even_p_matrix_elements"] = even_vals
OUT["odd_p_matrix_elements"] = odd_vals
OUT["even_p_all_zero"] = all(x == 0 for row in even_vals for x in row)

# representative count, exactly as the author builds it, and its half-check
def reps(deg):
    return [(a, b) for a in range(deg + 1)
            for b in range(-deg + a, deg - a + 1)
            if (a > 0 or b > 0) and (a + abs(b)) % 2 == 1]


def shell_count(deg):
    return sum(1 for a in range(-deg, deg + 1) for b in range(-deg, deg + 1)
               if abs(a) + abs(b) <= deg and (abs(a) + abs(b)) % 2 == 1)


OUT["reps_vs_halfshell"] = {d: [len(reps(d)), shell_count(d)] for d in (3, 5, 7)}
OUT["reps_half_ok"] = all(2 * len(reps(d)) == shell_count(d) for d in (3, 5, 7, 9, 11, 13))

# ---------------------------------------- 4 the two tail series at P = 25
NU = Fraction(11, 2)
P = 25
START = P + 1


def geometric_tail(term_ratio_at, first_term):
    # ratio r_n = term_{n+1}/term_n evaluated at n = START, nonincreasing
    r = term_ratio_at(START)
    assert r < 1
    return first_term / (1 - r)


feature_ratio = lambda n: NU / (n + 1)
derivative_ratio = lambda n: NU * (n + 1) / (n * n)
feature_square = geometric_tail(feature_ratio, NU ** START / factorial(START))
derivative_square = geometric_tail(derivative_ratio, (START ** 2) * NU ** (START - 1) / factorial(START))
OUT["feature_tail_square"] = float(feature_square)
OUT["derivative_tail_square"] = float(derivative_square)
OUT["derivative_over_feature_sqrt"] = (5 * float(derivative_square / feature_square) ** 0.5)

# the author's beyond_last, recomputed at both published budgets
def sqrt_up(x):
    return Fraction(int((float(x)) ** 0.5 * 10 ** 15) + 1, 10 ** 15)


for name, h2 in (("cosine", Fraction("1.9944433062420097") ** 2),
                 ("sine", Fraction("1.560673741922") ** 2)):
    beyond = sqrt_up(h2 * feature_square) + 5 * sqrt_up(derivative_square)
    OUT["beyond_last_" + name] = float(beyond / 50)
    OUT["feature_part_share_" + name] = float(sqrt_up(h2 * feature_square) / beyond)
OUT["unseen_tail_M_independence"] = float(5 * sqrt_up(derivative_square) / 50)

# ------------------------------------------------- 5 the sharpened pair
def exp_partial(x, n):
    # exact rational partial sum of exp(x) through the term x^n / n!
    return sum(Fraction(x) ** k / factorial(k) for k in range(n + 1))


inv_half6 = 1 / exp_partial(Fraction(1, 2), 6)
inv_four12 = 1 / exp_partial(Fraction(4), 12)
OUT["inv_exp_half_6"] = float(inv_half6)
OUT["inv_exp_four_12"] = float(inv_four12)
OUT["exp_neg_half"] = 2.718281828459045 ** -0.5
OUT["exp_neg_four"] = 2.718281828459045 ** -4

b13 = Fraction("1.9944433062420097")
r13 = Fraction("0.0005641631351005858")
OUT["sharpened_budget_exp_half"] = float(b13 * inv_half6)
OUT["sharpened_budget_exp_neg_four"] = float(b13 * 2.718281828459045 ** -4)
# the archived residual already carries the /50 relaxation; undo it before
# replacing the relaxation 1/50 by the outward bound inv_four12 for e^{-4}
residual_undivided = r13 * 50
OUT["residual_undivided"] = float(residual_undivided)
OUT["sharpened_residual_exp_four_12"] = float(residual_undivided * inv_four12)
OUT["sharpened_residual_exp_neg_four"] = float(residual_undivided * 2.718281828459045 ** -4)
OUT["residual_times_1_over_50_over_e_neg4"] = float((Fraction(1, 50)) / (2.718281828459045 ** -4))

print(json.dumps(OUT, indent=1, default=str))
