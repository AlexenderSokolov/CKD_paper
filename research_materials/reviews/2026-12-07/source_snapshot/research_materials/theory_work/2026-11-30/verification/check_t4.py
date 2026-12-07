"""Deterministic recovery checks for T4."""

import json
from fractions import Fraction
from math import acos, comb, cos, e, factorial, sin, sinh, sqrt

import numpy as np


COMMAND = "python verification/check_t4.py"
EPS = np.finfo(np.float64).eps
FLOAT_TOL = 512 * EPS


def record(case_id, claim_ids, inputs, precision, reference, residual, rule, passed):
    return {
        "case_id": case_id,
        "claim_ids": claim_ids,
        "input_definition": inputs,
        "precision": precision,
        "reference": reference,
        "observed_residual": residual,
        "acceptance_rule": rule,
        "outcome": "pass" if passed else "fail",
        "reproduction_command": COMMAND,
    }


def matrix_norm(matrix):
    return float(np.linalg.norm(matrix, ord=2))


def column_product(directions):
    result = np.eye(directions.shape[0])
    for direction in directions.T:
        result = (np.eye(len(direction)) - np.outer(direction, direction)) @ result
    return result


def check_projection_identities():
    directions = np.array([[1.0, 0.6], [0.0, 0.8], [0.0, 0.0]])
    r_product = column_product(directions)
    e0 = np.array([[1.0, -2.0, 3.0], [2.0, 1.0, -4.0]])
    e = e0 @ r_product.T
    projector = np.diag([1.0, 1.0, 0.0])
    complement = np.eye(3) - projector
    decomposition = np.linalg.norm(e, "fro") ** 2 - np.linalg.norm(e0 @ complement, "fro") ** 2
    row_error = decomposition - np.linalg.norm((r_product - complement) @ e0.T, "fro") ** 2

    gram = directions @ directions.T
    triangular = np.triu(directions.T @ directions)
    v = np.column_stack(
        [directions[:, 0], (np.eye(3) - np.outer(directions[:, 0], directions[:, 0]))
         @ directions[:, 1]]
    )
    loss = np.eye(3) - r_product.T @ r_product
    smallest = float(np.linalg.eigvalsh(gram[:2, :2])[0])
    contraction = matrix_norm(r_product[:2, :2])
    violation = max(
        abs(row_error),
        matrix_norm(directions - v @ triangular),
        matrix_norm(loss - v @ v.T),
        (1 - contraction**2) / 4 - smallest,
        smallest - 3 * (1 - contraction**2),
        0.0,
    )
    reversed_order_effect = matrix_norm(e - e0 @ r_product)
    return record(
        "T4-01-projection-identities", ["REC-07", "REC-10"],
        "Two noncommuting projections in span(e1,e2), directions (1,0,0) and "
        "(3/5,4/5,0), output rows (1,-2,3), (2,1,-4).",
        "IEEE binary64, unseeded deterministic matrices",
        "HS Pythagorean identity and same-window triangular Gram and contraction inequalities.",
        {"maximum_equality_or_bound_residual": violation,
         "gram_sum_lambda_min_on_S": smallest, "column_product_norm_on_S": contraction,
         "wrong_row_order_spectral_discrepancy": reversed_order_effect},
        f"Residual <= {FLOAT_TOL:.3g} (512 ulps at unit scale for small matrices and "
        "squared norms up to 35). Wrong order changes row error by > 0.1.",
        violation <= FLOAT_TOL and reversed_order_effect > 0.1,
    )


def linear_case(q_mat, tau, a, z1, expected_rank, count=20):
    d = len(q_mat)
    identity = np.eye(d)
    zero = np.zeros((d, d))
    geometry = np.block([[identity, tau * identity], [tau * identity, identity]])
    eigenvalues, eigenvectors = np.linalg.eigh(geometry)
    root = (eigenvectors * np.sqrt(eigenvalues)) @ eigenvectors.T
    damping = np.diag([a] * d + [1] * d)
    similarity = damping @ np.linalg.inv(root)
    companion1 = np.block([[tau * (q_mat - identity), q_mat], [identity, zero]])
    target = np.column_stack([a * tau * (q_mat - identity), a**2 * q_mat])
    companion = np.vstack([target, np.column_stack([identity, zero])])
    rotation = root @ companion1 @ np.linalg.inv(root)

    orbit = [np.linalg.solve(similarity, z1)]
    direct = [z1]
    for _ in range(1, count):
        orbit.append(rotation @ orbit[-1])
        direct.append((companion / a) @ direct[-1])
    white = np.column_stack(orbit)
    physical = similarity @ white
    directions = physical / np.linalg.norm(physical, axis=0)
    krylov = white[:, :expected_rank]
    svals = np.linalg.svd(krylov, compute_uv=False)
    mu = float((svals[-1] / (np.linalg.cond(similarity) * np.linalg.norm(white[:, 0])))**2)
    basis, singular, _ = np.linalg.svd(physical[:, : 2 * d], full_matrices=False)
    rank = int(np.count_nonzero(singular > FLOAT_TOL * singular[0]))
    basis = basis[:, :expected_rank]
    c_r = expected_rank * (expected_rank + 1) / 2
    q_bound = sqrt(max(0.0, 1 - mu / c_r))
    gram_min = float("inf")
    product_norm = 0.0
    for t in range(count - expected_rank + 1):
        window = basis.T @ directions[:, t:t + expected_rank]
        gram_min = min(gram_min, float(np.linalg.eigvalsh(window @ window.T)[0]))
        product_norm = max(product_norm, matrix_norm(column_product(window)))

    e_t = target.copy()
    initial_visible = float(np.linalg.norm(e_t @ basis, "fro"))
    largest_rate_violation = 0.0
    for iteration, direction in enumerate(directions.T, start=1):
        e_t = e_t @ (np.eye(2 * d) - np.outer(direction, direction))
        rhs = q_bound**(iteration // expected_rank) * initial_visible
        largest_rate_violation = max(
            largest_rate_violation, float(np.linalg.norm(e_t @ basis, "fro")) - rhs
        )
    summary = {
        "rank": rank,
        "normalized_krylov_sigma_min": float(svals[-1] / np.linalg.norm(white[:, 0])),
        "gram_min": gram_min,
        "gram_bound": mu,
        "product_norm": product_norm,
        "product_bound": q_bound,
        "static_hs_squared": float(np.linalg.norm(target @ (np.eye(2 * d) - basis @ basis.T), "fro")**2),
        "end_visible_hs": float(np.linalg.norm(e_t @ basis, "fro")),
        "comparison_residual": max(0.0, matrix_norm(rotation.T @ rotation - np.eye(2 * d)),
                                  matrix_norm(physical - np.column_stack(direct)),
                                  mu - gram_min, product_norm - q_bound, largest_rate_violation),
    }
    return summary


def check_linear_family():
    epsilon = 1 / 1000
    full = linear_case(np.array([[-1.0]]), 0.0, 0.8, np.array([1.0, 0.0]), 2)
    proper = linear_case(np.array([[1.0]]), 0.0, 0.8, np.array([0.8, 1.0]), 1)
    near = linear_case(np.array([[1.0]]), 0.0, 1.0, np.array([1.0, 1.0 + epsilon]), 2)
    nontrivial = linear_case(np.array([[0.6, -0.8], [0.8, 0.6]]), 0.3, 0.8,
                             np.array([0.7, -0.4, 1.1, 0.3]), 4)
    analytic_smallest = epsilon**2 / (2 + 2 * epsilon + epsilon**2)
    residual = max(
        *(case["comparison_residual"] for case in [full, proper, near, nontrivial]),
        abs(full["gram_min"] - 1.0), full["product_norm"], full["static_hs_squared"],
        abs(proper["static_hs_squared"] - 4096 / 25625), proper["end_visible_hs"],
        abs(near["gram_min"] - analytic_smallest),
        abs(near["product_norm"] - (1 - analytic_smallest)),
    )
    return record(
        "T4-02-linear-shared-family", ["T4-LIN-FRAME", "T4-LIN-STRUCT", "REC-10"],
        {"windows": "All contiguous rank-length windows of 20 unscaled direction steps.",
         "full": "d=1, Q=-1, tau=0, a=4/5, z1=(1,0).",
         "proper": "d=1, Q=1, tau=0, a=4/5, z1=(4/5,1).",
         "near": "d=1, Q=1, tau=0, a=1, z1=(1,1001/1000).",
         "nontrivial": "d=2, Q=((3/5,-4/5),(4/5,3/5)), tau=3/10, a=4/5, "
                      "z1=(7/10,-2/5,11/10,3/10)."},
        "IEEE binary64, deterministic spectral, Frobenius and Euclidean norms",
        "Physical companion recurrence, white Krylov frame inequality at every checked window, "
        "block error bound, exact Gram and static gap for scalar examples.",
        {"maximum_residual": residual, "full": full, "proper": proper,
         "near": near, "nontrivial": nontrivial},
        f"Residual <= {FLOAT_TOL:.3g} (512 ulps at unit scale for matrices of size <=4, "
        "20 companion and projection steps). Ranks must be 2,1,2,4.",
        residual <= FLOAT_TOL and [case["rank"] for case in [full, proper, near, nontrivial]]
        == [2, 1, 2, 4],
    )


def r1_exact(rho, count):
    target = (1 + rho, -rho)
    state = (Fraction(1), Fraction(3, 10))
    y_1 = sum(b * x for b, x in zip(target, state))
    y_2 = target[0] * y_1 + target[1]
    det = 1 - state[1] * y_1
    ols = ((y_1 - state[1] * y_2) / det, (y_2 - y_1**2) / det)
    error = target
    for _ in range(count):
        current, previous = state
        kappa = current**2 + previous**2
        residual = sum(entry * x for entry, x in zip(error, state))
        error = tuple(entry - residual * x / kappa for entry, x in zip(error, state))
        state = (target[0] * current + target[1] * previous, current)
    upper_squared = sum(entry**2 for entry in error)
    lower_squared = (error[0] - error[1])**2 / 2
    return ols == target, det, lower_squared, upper_squared


def check_r1():
    count = 60
    rho = Fraction(1, 5)
    ols_ok, det, low_squared, high_squared = r1_exact(rho, count)
    decimal_lo = Fraction("0.487148824464937867947365430250639933")
    decimal_hi = Fraction("0.487148824464937867947365430250639934")
    anchor_ok = decimal_lo**2 < low_squared <= high_squared < decimal_hi**2
    regime = {}
    for other in [Fraction(1, 100), Fraction(1, 2), Fraction(99, 100)]:
        batch_ok, det_other, _, upper_other = r1_exact(other, 12)
        # cos(theta_1) = 13/sqrt(218); first error = (3 + 13 rho)/sqrt(109).
        analytic_low_squared = (3 + 13 * other)**2 * Fraction(169, 109 * 218)
        regime[str(other)] = batch_ok and det_other > 0 and upper_other >= analytic_low_squared
    return record(
        "T4-03-R1-full-prefix", ["REC-01", "REC-02", "REC-03", "REC-07", "T4-R1-INTERVAL"],
        "x0=3/10, x1=1, B=(1+rho,-rho), rho=1/5 with 60 updates; "
        "rho=1/100,1/2,99/100 with 12 updates. Zero online initial readout.",
        "Exact rational updating, same-history OLS, comparison of squared positive rational bounds",
        "Positive limit between E_N w and Euclidean norm of E_N by the remaining angle; "
        "batch identifiability follows from nonzero determinant and exact labels.",
        {"anchor_determinant": str(det),
         "certified_decimal_bracket": ["0.487148824464937867947365430250639933",
                                        "0.487148824464937867947365430250639934"],
         "anchor_exact_ols": ols_ok, "anchor_exact_bracket": anchor_ok,
         "non_anchor_regression": regime},
        "Exact squared prefix brackets must lie within the squared decimal endpoints, "
        "positive rank and exact OLS for all cases, and the analytic lower bound must "
        "respect all tested finite prefixes.",
        det == Fraction(329, 500) and ols_ok and anchor_ok and all(regime.values()),
    )


def check_fock_shell():
    dimensions = {}
    for dimension in [2, 4]:
        v = list(range(1, dimension + 1))
        norm_v_squared = sum(entry**2 for entry in v)
        white = [3, 4] + [0] * (dimension - 2)
        symmetric = [
            (i, j, k, Fraction((i == j) * v[k] + (i == k) * v[j] + (j == k) * v[i], 3))
            for i in range(dimension) for j in range(dimension) for k in range(dimension)
        ]
        tensor_norm_squared = sum(entry**2 for _, _, _, entry in symmetric)
        cubic = sum(entry * white[i] * white[j] * white[k] for i, j, k, entry in symmetric)
        linear = sum(a * b for a, b in zip(v, white))
        shell_residual = cubic - 25 * linear
        norm_residual = 3 * tensor_norm_squared - (dimension + 2) * norm_v_squared
        dimensions[str(dimension)] = {
            "shell_polynomial": str(shell_residual), "tensor_norm_residual": str(norm_residual),
            "fock_linear_block_inner_product": str(-25 * norm_v_squared),
        }
    passed = all(s["shell_polynomial"] == "0" and s["tensor_norm_residual"] == "0"
                 for s in dimensions.values())
    return record(
        "T4-04-Fock-shell-witness", ["REC-06"],
        "White coordinates, n=2,4, radius 5, w=(3,4,0,...), v=(1,2,...,n).",
        "Exact rational tensor contraction and tensor norm",
        "The product (||w||^2-s^2)<v,w> has vanishing evaluations and a nonzero linear "
        "block inner product, with cubic tensor squared norm (n+2)||v||^2/3.",
        dimensions, "Polynomial and squared tensor norm residuals must both be exactly zero.",
        passed,
    )


def check_exponential_orbit():
    # The scalar companion with Q=-1 and tau=0 rotates e1 through the four axes.
    axes = np.array([[1.0, 0.0, -1.0, 0.0], [0.0, 1.0, 0.0, -1.0]])
    target = np.array([0.0, -1.0, 0.0, 1.0])
    kernel = np.exp(axes.T @ axes)
    visible_squared = float(target @ np.linalg.solve(kernel, target))
    static_squared = 1.0 - visible_squared
    lower = 1 / 9  # s=1, n=2
    # A scalar Q=-1, tau=1/3 companion is a white rotation of this angle.
    tau = 1 / 3
    angle = acos(-tau)
    orbit = [np.array([1.0, 0.0])]
    for _ in range(1, 17):
        current, previous = orbit[-1]
        orbit.append(np.array([-2 * tau * current - previous, current]))
    columns = np.column_stack(orbit)
    geometry = np.array([[1.0, tau], [tau, 1.0]])
    normalized = np.exp(columns.T @ geometry @ columns - 1.0)
    degree = 16
    moment_error = 0.0
    for k in range(17):
        moment = sum(
            comb(m, j) * cos((m - 2 * j) * k * angle) / (e * 2**m * factorial(m))
            for m in range(degree + 1) for j in range(m + 1)
        )
        moment_error = max(moment_error, abs(moment - normalized[0, k]))
    shift_residual = float(np.max(np.abs(normalized[1:, 1:] - normalized[:-1, :-1])))
    periodic_residual = abs(static_squared - (1 - 1 / sinh(1)))
    omitted_mass_bound = (1 / (e * factorial(17))) * (18 / 17)
    maximum = max(periodic_residual, shift_residual, moment_error - omitted_mass_bound)
    return record(
        "T4-05-exponential-stationarity", ["REC-06", "T4-EXP-LIMIT"],
        "d=1, Q=-1, a=1, z1=(1,0), G_tau exponential; tau=0 four-point periodic "
        "gap and tau=1/3 first 17 orbit positions and first 17 spectral moments.",
        "IEEE binary64; finite Gram checks and deterministic spectral-moment truncation",
        "Linear target (0,-1), squared static gap 1-1/sinh(1). In the nonperiodic "
        "comparison, spectral masses by finite binomial expansion on the unit circle.",
        {"maximum_bound_residual": maximum, "periodic_static_gap_squared": static_squared,
         "shell_bound_squared": lower, "gram_shift_residual": shift_residual,
         "moment_residual": moment_error, "exact_tail_upper_bound_evaluated": omitted_mass_bound},
        f"Residual <= {FLOAT_TOL:.3g} (512 ulps at unit scale for 17 steps and <=153 "
        "finite spectral terms). The periodic gap must exceed the shell lower bound.",
        maximum <= FLOAT_TOL and static_squared >= lower,
    )


def run():
    return [
        check_projection_identities(), check_linear_family(), check_r1(),
        check_fock_shell(), check_exponential_orbit(),
    ]


if __name__ == "__main__":
    results = run()
    print(json.dumps(results, ensure_ascii=False, indent=2))
    raise SystemExit(any(result["outcome"] != "pass" for result in results))
