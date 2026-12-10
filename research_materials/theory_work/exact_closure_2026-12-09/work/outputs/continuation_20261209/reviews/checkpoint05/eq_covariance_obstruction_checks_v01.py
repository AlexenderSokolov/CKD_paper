#!/usr/bin/env python3
"""Independent exact finite verification; no author checker is imported.

Rebuilds the companion orbit and metric before constructing the kernel.
Uses the bilinear identity 2 (A^T q)^T (C q), rather than assembling
the author's derivative matrix, and verifies the normalized gauge too.
"""
from fractions import Fraction as F
import hashlib
import json


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)), F(0))


def mv(a, x):
    return [dot(row, x) for row in a]


def transpose(a):
    return [list(row) for row in zip(*a)]


def mm(a, b):
    return [[dot(row, col) for col in transpose(b)] for row in a]


def main():
    n = 12
    u = [-3, 1, 3, 0, 2, 1, 4, -5, -4, -3, -4, -5]
    q = [-1, 0, 0, 0, -1, 0, 0, 5, 3, 2, -2, -7]
    basis = [[int(i == j) for i in range(n)] for j in range(n)]
    p = [[int(i == (j + 1) % n) for j in range(n)] for i in range(n)]
    p2 = mm(p, p)
    companion = [
        [0] * n + p2[i] if i < n
        else basis[i - n] + [0] * n
        for i in range(2 * n)
    ]
    identity24 = [[int(i == j) for j in range(2 * n)] for i in range(2 * n)]
    assert mm(transpose(companion), companion) == identity24

    orbit = []
    z = basis[0] + basis[-1]
    for t in range(n):
        assert z == basis[t] + basis[(t - 1) % n]
        assert mv(p2, z[n:]) == basis[(t + 1) % n]
        orbit.append(z)
        z = mv(companion, z)
    assert z == orbit[0]
    assert len({tuple(state) for state in orbit}) == n
    assert [[dot(x, y) for y in orbit] for x in orbit] == [
        [2 * int(i == j) for j in range(n)] for i in range(n)
    ]

    # G=log(17/16)*g0; positivity is exact from I + vv^T/2.
    v = [sum(u[j] * orbit[j][i] for j in range(n)) for i in range(2 * n)]
    g0 = [[F(int(i == j)) + F(v[i] * v[j], 2)
           for j in range(2 * n)] for i in range(2 * n)]
    h = [[dot(x, mv(g0, y)) for y in orbit] for x in orbit]
    assert all(h[i][j] == 2 * (int(i == j) + u[i] * u[j])
               for i in range(n) for j in range(n))
    assert all(h[i][j].denominator == 1 for i in range(n) for j in range(n))
    assert h[0][0] != h[1][1]  # The actual G is not an orbit isometry.
    base = F(17, 16)
    kernel = [[base ** int(exponent) for exponent in row] for row in h]
    scale = [base ** (1 + u[i] ** 2) for i in range(n)]
    diagonal = [kernel[i][i] for i in range(n)]
    assert all(scale[i] ** 2 == diagonal[i] for i in range(n))
    rows = [sum((kernel[i][j] / diagonal[j] for j in range(i + 1)), F(0))
            for i in range(n)]
    physical_a = [[kernel[i][j] / (rows[i] * diagonal[j]) if j <= i else F(0)
                   for j in range(n)] for i in range(n)]
    physical_c = [[F(min(i, j) + 1) * kernel[i][j] / (rows[i] * rows[j])
                   for j in range(n)] for i in range(n)]
    gram = [[kernel[i][j] / (scale[i] * scale[j]) for j in range(n)]
            for i in range(n)]
    normalized_a = [[gram[i][j] / rows[i] if j <= i else F(0)
                     for j in range(n)] for i in range(n)]
    normalized_c = [[F(min(i, j) + 1) * gram[i][j] / (rows[i] * rows[j])
                     for j in range(n)] for i in range(n)]
    assert all(sum(row, F(0)) == 1 for row in physical_a)
    assert all(value >= 1 for value in rows)
    assert all(gram[i][i] == 1 for i in range(n))
    assert all(physical_a[i][j] == scale[i] * normalized_a[i][j] / scale[j]
               for i in range(n) for j in range(n))
    assert all(physical_c[i][j] == scale[i] * normalized_c[i][j] * scale[j]
               for i in range(n) for j in range(n))
    assert physical_c == transpose(physical_c)

    value = 2 * dot(mv(transpose(physical_a), q), mv(physical_c, q))
    normalized_q = [scale[i] * q[i] for i in range(n)]
    normalized_value = 2 * dot(mv(transpose(normalized_a), normalized_q),
                               mv(normalized_c, normalized_q))
    assert normalized_value == value
    assert F(-964, 1000) < value < F(-963, 1000) < 0
    derivative_at_zero = -value
    assert derivative_at_zero > 0

    # Retain the complete exact witness, not a rounded approximation.
    rational_text = str(value)
    result = {
        "reviewer": "/root/review05_equations",
        "status": "PASS_EXACT_FINITE_WITNESS",
        "author_code_imported": False,
        "arithmetic": "fractions.Fraction; no numerical eigensolver",
        "prefix_T": n,
        "true_companion_orthogonality_verified": True,
        "true_period_and_labels_verified": True,
        "state_columns_gram_2I_verified": True,
        "actual_metric_exponents_verified_from_24d_states": True,
        "actual_metric_not_orbit_isometric": True,
        "physical_row_stochasticity_and_denominators_verified": True,
        "physical_normalized_similarity_and_covariance_congruence_verified": True,
        "quadratic_recomputed_without_derivative_matrix": True,
        "normalized_and_physical_quadratic_values_equal": True,
        "exact_quadratic_numerator": str(value.numerator),
        "exact_quadratic_denominator": str(value.denominator),
        "exact_rational_sha256": hashlib.sha256(rational_text.encode()).hexdigest(),
        "strict_lower": "-964/1000",
        "strict_upper": "-963/1000",
        "scalar_semigroup_difference_derivative_at_zero_positive": True,
        "scope": "This one exact finite witness refutes constant-one whole-matrix Loewner contraction only.",
        "does_not_refute": [
            "Terminal covariance bound with an arbitrary fixed-system constant",
            "Equation (19) of the continuous interface",
            "Physical matched-row joint convergence or a diverging joint path",
        ],
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
