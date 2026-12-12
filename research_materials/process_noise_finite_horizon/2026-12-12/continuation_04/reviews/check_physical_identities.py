"""Independent R3 checks; no author implementation imports and no random draws.

The finite tree below is an exhaustive, deliberately small algebraic fixture,
not an added panel sample or coverage experiment. Symbolic identities use
generic matrices so orientation and normalization do not cancel accidentally.
"""
from itertools import product
from pathlib import Path
import json
import math

import numpy as np
import sympy as sp


def main():
    a, b, c, e = sp.symbols("a b c e", real=True)
    m11, m12, m21, m22 = sp.symbols("m11 m12 m21 m22", real=True)
    s11, s12, s22 = sp.symbols("s11 s12 s22", real=True)
    sigma = sp.symbols("sigma", positive=True)
    A = sp.Matrix([[a, b], [c, e]])
    M = sp.Matrix([[m11, m12], [m21, m22]])
    S = sp.Matrix([[s11, s12], [s12, s22]])
    shifted = A - M * S.inv() / sigma
    raw = sp.trace(A.T * M) / sigma - sp.trace(A.T * A * S) / 2
    square = -sp.trace(shifted * S * shifted.T) / 2
    remainder = sp.trace(M * S.inv() * M.T) / (2 * sigma**2)
    assert sp.simplify(raw - square - remainder) == 0

    lam = sp.Rational(3, 2)
    q = sp.Matrix([[sp.Rational(3, 5), -sp.Rational(4, 5)],
                   [sp.Rational(4, 5), sp.Rational(3, 5)]])
    R = sp.Matrix([[1, sp.Rational(1, 2)], [sp.Rational(1, 3), 2], [-1, 1]])
    X = sp.Matrix([[sp.Rational(1, 10), 0], [0, -sp.Rational(1, 10)],
                   [sp.Rational(1, 20), sp.Rational(1, 20)]])
    U = R * q.T + X
    design = lam * sp.eye(2) + R.T * R
    moment = X.T * R
    qhat = U.T * R * design.inv()
    assert sp.simplify(qhat - q - moment * design.inv() + lam * q * design.inv()) == sp.zeros(2)
    direction = sp.Matrix([sp.Rational(2, 3), -sp.Rational(7, 5)])
    bias = lam * q * design.inv() * direction
    unrotated = lam * design.inv() * direction
    assert sp.simplify((bias.T * bias)[0] - (unrotated.T * unrotated)[0]) == 0
    # Two output rows each contribute det(S/lambda)^(-1/2).
    integrated_prior_factor = lam**2 / design.det()
    expected_factor = 1 / (design / lam).det()
    assert sp.simplify(integrated_prior_factor - expected_factor) == 0

    # Degenerate design and no observations retain the orthogonal ridge bias.
    rank_one = sp.eye(2) + sp.Matrix([[2, 0], [0, 0]])
    assert (rank_one.inv() * sp.Matrix([1, 0])).norm() == sp.Rational(1, 3)
    assert (rank_one.inv() * sp.Matrix([0, 1])).norm() == 1
    assert (lam * (lam * sp.eye(2)).inv() * sp.Matrix([3, 4])).norm() == 5

    # Exhaustively average the d=2 Gaussian mixture over an adapted two-step
    # four-point noise tree. The second input depends on the first innovation.
    amplitude = .25
    innovations = np.array([[amplitude, 0.], [-amplitude, 0.],
                            [0., amplitude], [0., -amplitude]])
    mixture_values = []
    directional_excess = []
    for i, j in product(range(4), repeat=2):
        xi1, xi2 = innovations[i], innovations[j]
        r1 = np.array([1., .5])
        r2 = np.array([1. + xi1[0], -.5 + xi1[1]])
        rf = np.vstack([r1, r2])
        xf = np.vstack([xi1, xi2])
        sf = float(lam) * np.eye(2) + rf.T @ rf
        mf = xf.T @ rf
        logdet = np.linalg.slogdet(sf / float(lam))[1]
        norm_sq = np.trace(mf @ np.linalg.solve(sf, mf.T))
        mixture_values.append(math.exp(-logdet + norm_sq / (2 * amplitude**2)))
        # A deliberately postselected direction depends on both innovations.
        selected = np.array([xi1[0] + 2 * xi2[1] + 1., xi1[1] - xi2[0]])
        lhs = np.linalg.norm(mf @ np.linalg.solve(sf, selected))
        rhs = math.sqrt(norm_sq * float(selected @ np.linalg.solve(sf, selected)))
        directional_excess.append(lhs - rhs)
    assert float(np.mean(mixture_values)) <= 1. + 1e-14
    assert max(directional_excess) <= 1e-14

    result = {
        "reviewer": "/root/visible_independent_review",
        "status": "PASS",
        "new_random_draws": 0,
        "panel_samples_added": 0,
        "symbolic_generic_2x2_completed_square": True,
        "exact_rational_ridge_identity": True,
        "exact_orthogonal_directional_bias": True,
        "exact_two_output_row_determinant_factor": True,
        "rank_deficient_and_empty_design_checks": True,
        "adapted_finite_tree_branches": len(mixture_values),
        "adapted_matrix_mixture_expectation": float(np.mean(mixture_values)),
        "maximum_postselected_direction_excess": max(directional_excess),
        "limits": "Algebraic and finite-tree checks supplement the analytic review; they do not prove general coverage or floating-point outward rounding."
    }
    out = Path(__file__).with_name("physical_identity_checks.json")
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
