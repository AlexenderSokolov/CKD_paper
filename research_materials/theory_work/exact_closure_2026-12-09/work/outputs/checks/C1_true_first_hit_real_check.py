"""Separate real-coordinate check authored by chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6."""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
import json
from math import factorial
from pathlib import Path


SCALE = 2**256
MAX_DEGREE = 16


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def midpoint_coefficient(lo, hi):
    value = round((lo + hi) * SCALE / 2)
    require(lo >= 0 and hi <= 1, "Coefficient outside [0, 1].")
    require(max(abs(lo * SCALE - value), abs(hi * SCALE - value)) <= 1,
            "Coefficient enclosure exceeds one binary grid unit.")
    return value


@cache
def radial_moment(q, degree):
    order = 112
    exp_lower = sum(F(q**j, factorial(j)) for j in range(order + 1))
    exp_tail = F(q**(order + 1), factorial(order + 1)) / (1 - F(q, order + 2))
    inv_bounds = (1 / (exp_lower + exp_tail), 1 / exp_lower)
    endpoints = []
    for inverse_exp in inv_bounds:
        value = (1 - inverse_exp) / q
        for j in range(1, degree + 1):
            value = (j * value - inverse_exp) / q
        endpoints.append(value)
    return min(endpoints), max(endpoints)


@cache
def moment(q, x_degree, y_degree):
    if x_degree % 2 or y_degree % 2:
        return F(0), F(0)
    u, v = x_degree // 2, y_degree // 2
    angular = F(factorial(2*u) * factorial(2*v),
                4**(u+v) * factorial(u) * factorial(v) * factorial(u+v))
    lo, hi = radial_moment(q, u + v)
    return lo * angular, hi * angular


def coordinate_operators():
    groups = defaultdict(list)
    for a in range(MAX_DEGREE + 1):
        for b in range(MAX_DEGREE + 1 - a):
            groups[(a % 2, b % 2)].append((a, b))

    weights = {}
    pairs = {}
    linear = {}
    radial = {}
    quartic_weights = defaultdict(list)
    for group in groups.values():
        for i in group:
            weights[i] = F(1, factorial(i[0]) * factorial(i[1]))
        for i in group:
            linear[i] = []
            for j in group:
                pair = i, j
                degrees = i[0] + j[0], i[1] + j[1]
                pairs[pair] = group
                lo, hi = moment(1, *degrees)
                linear[i].append((j, midpoint_coefficient(lo * weights[j], hi * weights[j])))
                exact_product = weights[i] * weights[j]
                quartic_weights[degrees].append((pair, midpoint_coefficient(exact_product, exact_product)))
                radial[pair] = degrees

    quadratic = {}
    for a, b in quartic_weights:
        quadratic[a, b] = [
            ((c, d), midpoint_coefficient(*moment(2, a+c, b+d)))
            for c, d in quartic_weights
        ]
    return weights, pairs, linear, radial, quartic_weights, quadratic


def trace_intervals(max_n):
    weights, pairs, linear, radial, quartic_weights, quadratic = coordinate_operators()
    ny = (0, 1)
    matrix = {pair: (SCALE if pair == (ny, ny) else 0) for pair in pairs}
    dimension = len(weights)
    weight_sum_bound = 8
    require(sum(weights.values()) < weight_sum_bound, "Unexpected weight sum.")
    coefficient_bound = 2 * dimension + 2 * dimension**2
    norm_bound = (1 + weight_sum_bound)**2
    entry_error = F(0)

    for n in range(max_n + 1):
        center = sum(weight * matrix[i, i] for i, weight in weights.items()) / SCALE
        radius = weight_sum_bound * entry_error
        yield center - radius, center + radius
        if n == max_n:
            break

        # Intermediates carry all integer products until the complete step is rounded.
        polynomial = {
            degrees: sum(weight * matrix[pair] for pair, weight in terms)
            for degrees, terms in quartic_weights.items()
        }
        fourth = {
            degrees: sum(coeff * polynomial[other] for other, coeff in row)
            for degrees, row in quadratic.items()
        }
        new = {}
        for i, j in pairs:
            left = sum(coeff * matrix[k, j] for k, coeff in linear[i])
            right = sum(coeff * matrix[i, k] for k, coeff in linear[j])
            new[i, j] = (matrix[i, j] * SCALE**2 - (left + right) * SCALE
                         + fourth[radial[i, j]]) // SCALE**2

        max_entry = F(max(map(abs, matrix.values())), SCALE)
        entry_error = norm_bound * entry_error + (coefficient_bound * max_entry + 1) / SCALE
        matrix = new


def main():
    path = Path(__file__).with_name("C1_true_first_hit.json")
    report = json.loads(path.read_text(encoding="utf-8"))
    require(report["model"] == {"A1": "0", "A2": "-1", "B": ["0", "-1"], "G": "I2",
                                "R0": "1", "a0": "1", "gain": "1", "W0": "0",
                                "law": "iid_uniform_disk"}, "Wrong physical model.")
    require(int(report["method"]["max_total_degree"]) == MAX_DEGREE, "Unexpected total degree.")
    author_scale = int(report["method"]["fixed_point_denominator"])
    delta = F(1, 10**7)
    delta_squared = F(MAX_DEGREE + 2, (MAX_DEGREE + 1) * factorial(MAX_DEGREE + 1))
    require(delta_squared < delta**2, "Invalid telescope tail bound.")
    require(F(report["method"]["uniform_squared_tail_bound"]) == delta_squared,
            "Incorrect squared tail bound in saved certificate.")
    require(len(report["steps"]) == 9, "Unexpected scan length.")

    trace_bounds = list(trace_intervals(8))
    for n, (lower, upper) in enumerate(trace_bounds):
        row = report["steps"][n]
        require(int(row["N"]) == n, f"Incorrect step at row {n}.")
        lo, hi = (F(int(value), author_scale) for value in row["finite_b_N_fixed_point"])
        require(lo <= lower <= upper <= hi, f"Real-basis finite trace not inside angular box at {n}.")
        true_lo = lo - n * (n - 1) * delta_squared
        true_hi = hi + n * (2*n - 1) * delta_squared
        saved_lo, saved_hi = (F(int(value), author_scale) for value in row["true_a_N_fixed_point"])
        require(saved_lo <= true_lo <= true_hi <= saved_hi, f"Insufficient tail correction at {n}.")
        display_lo, display_hi = map(F, row["true_a_N_outward"])
        require(display_lo <= saved_lo <= saved_hi <= display_hi, f"Inward display rounding at {n}.")

    for t, n in ((F(1, 2), 4), (F(1, 4), 8)):
        predecessor = trace_bounds[n-1][0] - 4 * (n-1) * delta
        hit = trace_bounds[n][1] + 4 * n * delta
        require(predecessor > t >= hit, f"Independent telescoping interval does not separate {t}.")
        row = report["hits"][str(t)]
        require(int(row["N_true"]) == n, f"Incorrect reported first hit for {t}.")
        require(row["predecessor_true_a_N_outward"] == report["steps"][n-1]["true_a_N_outward"]
                and row["hit_true_a_N_outward"] == report["steps"][n]["true_a_N_outward"],
                f"Wrong endpoint rows for {t}.")
        require(F(row["predecessor_true_a_N_outward"][0]) > t >= F(row["hit_true_a_N_outward"][1]),
                f"Reported endpoints do not separate {t}.")
        print(f"t={t}: N_true={n}, real-coordinate trace and telescope verified.")
    print("All nine angular finite trace boxes contain the independently computed real-basis boxes.")


if __name__ == "__main__":
    main()

