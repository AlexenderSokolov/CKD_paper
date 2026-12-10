#!/usr/bin/env python3
"""Exact finite algebra checks for isometric_all_phases_v01.md.

All arithmetic is rational.  The infinite theorem is not inferred from these
checks.  No input or old evidence file is modified by this script.
"""
from fractions import Fraction as F
import json


def poly_add(a, b):
    c = dict(a)
    for key, val in b.items():
        c[key] = c.get(key, F(0)) + val
    return {key: val for key, val in c.items() if val}


def poly_scale(a, value):
    return {key: val * value for key, val in a.items() if val * value}


def poly_mul(a, b):
    c = {}
    for (i, j), ai in a.items():
        for (k, ell), bk in b.items():
            key = i + k, j + ell
            c[key] = c.get(key, F(0)) + ai * bk
    return {key: val for key, val in c.items() if val}


one = {(0, 0): F(1)}
s = {(1, 0): F(1)}
lam = {(0, 1): F(1)}
one_s = poly_add(one, s)
den = poly_add(poly_mul(one_s, one_s), poly_scale(lam, -1))
n0 = poly_mul(s, s)
n1 = poly_mul(s, poly_add(lam, poly_scale(one_s, -1)))
lhs0 = poly_add(poly_mul(one_s, n0), poly_scale(n1, -1))
lhs1 = poly_add(poly_mul(one_s, n1), poly_scale(poly_mul(lam, n0), -1))
assert lhs0 == poly_mul(s, den)
assert lhs1 == poly_scale(poly_mul(s, den), -1)
# The numerator at component zero begins exactly with s^2.  At component
# one the first coefficient is lambda-1.  lambda != 1 is a theorem hypothesis.
assert n0 == {(2, 0): F(1)}
assert n1 == {(1, 1): F(1), (1, 0): F(-1), (2, 0): F(-1)}

# Scalar exceptional phase: use c=cos(alpha/2) as the second indeterminate.
c = lam
c3 = poly_mul(poly_mul(c, c), c)
cos_alpha = poly_add(poly_scale(poly_mul(c, c), 2), poly_scale(one, -1))
y0 = c
y1 = poly_add(poly_scale(c3, 4), poly_scale(c, -3))
scalar_num = poly_mul(
    s,
    poly_add(poly_mul(one_s, y0),
             poly_add(y1, poly_scale(poly_mul(cos_alpha, y0), -2)))
)
assert scalar_num == poly_mul(n0, c)


def rot90(v):
    return -v[1], v[0]


def dot(v, w):
    return sum(a * b for a, b in zip(v, w))


def pow2(n):
    return F(2 ** n) if n >= 0 else F(1, 2 ** (-n))


MAX_T = 20
xs = [(1, 0), (-1, 0)]
for t in range(1, MAX_T + 2):
    xs.append(rot90(xs[t - 1]))
zs = [None] + [xs[t] + xs[t - 1] for t in range(1, MAX_T + 2)]
ys = [None] + [xs[t + 1] for t in range(1, MAX_T + 2)]
assert all(dot(zs[t], zs[t]) == 2 for t in range(1, MAX_T + 2))
assert all(xs[t + 1] == rot90(xs[t - 1]) for t in range(1, MAX_T + 2))

# Actual metric G=2 log(2) I_4.  For these integer states the exact physical
# source kernel is rational: Q_ts=2^(2 z_t.z_s - 4).  It equals the Gaussian
# gauge kernel because the actual self-energy is 4 log(2) at every slot.
def kernel(t, j):
    return pow2(2 * dot(zs[t], zs[j]) - 4)


gauge_checks = 0
convolution_checks = 0
for t in range(1, MAX_T + 1):
    for j in range(1, t + 1):
        distance2 = sum((a - b) ** 2 for a, b in zip(zs[t], zs[j]))
        assert kernel(t, j) == pow2(-distance2)
        gauge_checks += 1
        assert kernel(t, j) == kernel(t - j + 1, 1)
        convolution_checks += 1


def add_shifted_scaled(dst, src, scale):
    """dst += x * scale * src, with finite coefficient arrays."""
    while len(dst) < len(src) + 1:
        dst.append(F(0))
    for degree, val in enumerate(src):
        dst[degree + 1] += scale * val


signed_coordinate_checks = 0
all_positive_coefficients = 0
for T in range(1, MAX_T + 1):
    # Independently compute the original finite-prefix residual recurrence.
    history = [[tuple(F(v) for v in ys[t]) for t in range(1, T + 1)]]
    for depth in range(T + 2):
        prev = history[-1]
        nxt = []
        for t in range(1, T + 1):
            nxt.append(tuple(F(ys[t][d]) - sum(kernel(t, j) * prev[j - 1][d]
                                                  for j in range(1, t))
                             for d in range(2)))
        history.append(nxt)

    # Separate forward polynomial transfers; no residual recurrence used.
    a_values = [[F(1)] for _ in range(T)]
    b_values = [[[F(ys[t][d], 4)] for d in range(2)] for t in range(1, T + 1)]
    for j in range(1, T):
        a_source = a_values[j - 1][:]
        b_source = [b_values[j - 1][d][:] for d in range(2)]
        for t in range(1, T + 1):
            q = kernel(t, j)
            add_shifted_scaled(a_values[t - 1], a_source, q)
            for d in range(2):
                add_shifted_scaled(b_values[t - 1][d], b_source[d], q)
    assert len(a_values[T - 1]) == T
    assert all(value > 0 for value in a_values[T - 1])
    all_positive_coefficients += T
    for L, residual in enumerate(history):
        for d in range(2):
            coeffs = b_values[T - 1][d]
            coefficient = sum(F((-1) ** (L - j)) * coeffs[j]
                              for j in range(min(L, len(coeffs) - 1) + 1))
            recovered = F((-1) ** L) * 4 * coefficient
            assert recovered == residual[T - 1][d]
            signed_coordinate_checks += 1

report = {
    "certificate_version": "v01",
    "status": "PASS_EXACT_FINITE_ALGEBRA_ONLY",
    "arithmetic": "Python fractions.Fraction and exact bivariate polynomial dictionaries",
    "paired_component_symbolic_identities": 4,
    "scalar_exceptional_symbolic_identities": 1,
    "physical_system": {
        "A1": [[0, 0], [0, 0]],
        "A2": [[0, -1], [1, 0]],
        "actual_G": "2*log(2)*I_4",
        "x0": [1, 0],
        "x1": [-1, 0],
        "self_energy": "4*log(2)",
        "finite_test_period": 8,
    },
    "prefixes_checked": list(range(1, MAX_T + 1)),
    "depths_checked_at_prefix_T": "all integers 0 through T+2",
    "gaussian_gauge_checks": gauge_checks,
    "convolution_checks": convolution_checks,
    "positive_polynomial_coefficients_checked": all_positive_coefficients,
    "original_signed_residual_coordinate_checks": signed_coordinate_checks,
    "scope_notice": "Finite algebra checks support the exact identities only. No asymptotic, irrational-rotation, all-phase, or infinite-tail conclusion is inferred from enumeration.",
}
print(json.dumps(report, ensure_ascii=False, indent=2) + "\n", end="")
