#!/usr/bin/env python3
"""Exact rational certificate for one optional Loewner route obstruction.

This is not a counterexample to physical matched-row convergence.
No floating-point computation or external package is used in this replay.
"""
from fractions import Fraction as F
import json


def main():
    period = 12
    u = [-3, 1, 3, 0, 2, 1, 4, -5, -4, -3, -4, -5]
    test = [-1, 0, 0, 0, -1, 0, 0, 5, 3, 2, -2, -7]
    base = F(17, 16)
    H = [[2 * (int(i == j) + u[i] * u[j])
          for j in range(period)] for i in range(period)]
    kernel = [[base ** H[i][j] for j in range(period)]
              for i in range(period)]
    kappa = [kernel[i][i] for i in range(period)]
    row = [sum((kernel[i][j] / kappa[j] for j in range(i + 1)), F(0))
           for i in range(period)]
    A = [[kernel[i][j] / kappa[j] / row[i] if j <= i else F(0)
          for j in range(period)] for i in range(period)]
    C = [[F(min(i + 1, j + 1)) * kernel[i][j] / row[i] / row[j]
          for j in range(period)] for i in range(period)]
    derivative_form = [[
        sum((A[i][k] * C[k][j] + C[i][k] * A[j][k]
             for k in range(period)), F(0))
        for j in range(period)] for i in range(period)]
    quadratic = sum((F(test[i] * test[j]) * derivative_form[i][j]
                     for i in range(period) for j in range(period)), F(0))
    lower = F(-964, 1000)
    upper = F(-963, 1000)
    assert lower < quadratic < upper < 0
    assert all(sum(A[i], F(0)) == 1 for i in range(period))
    assert all(row[i] >= 1 for i in range(period))
    assert all(H[i][j] == H[j][i] for i in range(period) for j in range(period))
    assert all(C[i][j] == C[j][i] for i in range(period) for j in range(period))
    result = {
        "status": "PASS_EXACT_RATIONAL_ROUTE_OBSTRUCTION",
        "arithmetic": "fractions.Fraction only",
        "period": period,
        "terminal_prefix_T": period,
        "base": str(base),
        "metric_vector_u": u,
        "physical_coordinate_test_vector": test,
        "kernel_formula": "K_ij=(17/16)^[2(delta_ij+u_i*u_j)]",
        "actual_row_denominator": "Z_i=sum_{j<=i}K_ij/K_jj",
        "tested_matrix": "A_phys*C_phys+C_phys*A_phys^transpose",
        "C_phys_formula": "C_phys(i,j)=min(i,j)*K_ij/(Z_i*Z_j), one-based indices",
        "strict_quadratic_lower": str(lower),
        "strict_quadratic_upper": str(upper),
        "exact_negative_quadratic_verified": True,
        "row_stochasticity_verified": True,
        "positive_diagonal_inclusive_row_sums_verified": True,
        "refuted_route": "Full-matrix Loewner contraction with constant one for this C_T",
        "not_claimed": [
            "Failure of a terminal diagonal C/T estimate with an arbitrary fixed-system constant",
            "Failure of the optional operator sandwich condition",
            "Failure of physical matched-row convergence or B3.3-universal",
        ],
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
