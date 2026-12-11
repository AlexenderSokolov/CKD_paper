"""Exact finite fits and full Fock upper bounds for the frozen Q1 metric."""

import json
from collections import defaultdict
from fractions import Fraction
from math import factorial, gcd, isqrt, lcm


FIT_DEGREES = (3, 5, 7, 9, 11, 13)
LAST_DEGREE = 25
WEIGHT_DEGREE = 20
RADIUS_SQUARED = Fraction(11, 2)
DECIMAL_SCALE = 10**12
SECTORS = (("cosine", 1, Fraction(32, 55)), ("sine", -1, Fraction(32, 63)))

# The index (k, l) represents e^{i k.theta - i l.phi}. Integer weights use /8.
KERNEL_STEPS = (
    (1, 0, 1, 0, 8), (-1, 0, -1, 0, 8),
    (0, 1, 0, 1, 8), (0, -1, 0, -1, 8),
    (1, 0, 0, 1, 2), (-1, 0, 0, -1, 2),
    (0, 1, 1, 0, 2), (0, -1, -1, 0, 2),
    (1, 0, 0, -1, 1), (-1, 0, 0, 1, 1),
    (0, 1, -1, 0, 1), (0, -1, 1, 0, 1),
)


def report(**fields):
    print("::orx:: " + json.dumps(fields, ensure_ascii=True), flush=True)


def next_kernel_power(previous):
    power = defaultdict(int)
    for (a, b, c, d), coefficient in previous.items():
        for e, f, g, h, weight in KERNEL_STEPS:
            power[a + e, b + f, c + g, d + h] += coefficient * weight
    return dict(power)


def weight_polynomial(order):
    """Exact Fourier numerator for the Taylor polynomial of exp(-r)."""
    shifts = ((1, -1, -2), (-1, 1, -2), (1, 1, -1), (-1, -1, -1))
    denominator = 4**order * factorial(order)
    total = defaultdict(int)
    power = {(0, 0): 1}
    for degree in range(order + 1):
        multiplier = denominator // (4**degree * factorial(degree))
        for k, coefficient in power.items():
            total[k] += multiplier * coefficient
        if degree < order:
            next_power = defaultdict(int)
            for (a, b), coefficient in power.items():
                for c, d, weight in shifts:
                    next_power[a + c, b + d] += coefficient * weight
            power = next_power
    return dict(total), denominator


def apply_kernel_integer(kernel, vector):
    result = defaultdict(int)
    for (a, b, c, d), coefficient in kernel.items():
        value = vector.get((c, d), 0)
        if value:
            result[a, b] += coefficient * value
    return dict(result)


def quadratic_numerator(kernel, vector):
    applied = apply_kernel_integer(kernel, vector)
    return sum(coefficient * applied.get(k, 0) for k, coefficient in vector.items())


def multiply_label_numerator(vector, reflection_sign):
    """Numerator of twice the label product, omitting -i for sine."""
    result = defaultdict(int)
    for (a, b), value in vector.items():
        result[a + 1, b] += value
        result[a - 1, b] += reflection_sign * value
    return dict(result)


def solve_integer_system(matrix, rhs):
    """Exact symmetric positive definite system by fraction-free elimination."""
    rows = [row + [value] for row, value in zip(matrix, rhs, strict=True)]
    size = len(rows)
    previous_pivot = 1
    for pivot_index in range(size - 1):
        pivot_row = rows[pivot_index]
        pivot = pivot_row[pivot_index]
        assert pivot > 0
        for row_index in range(pivot_index + 1, size):
            row = rows[row_index]
            multiplier = row[pivot_index]
            for col in range(pivot_index + 1, size + 1):
                value = pivot * row[col] - multiplier * pivot_row[col]
                row[col], remainder = divmod(value, previous_pivot)
                assert remainder == 0
            row[pivot_index] = 0
        previous_pivot = pivot
    assert rows[-1][-2] > 0
    solution = [Fraction(0)] * size
    for i in range(size - 1, -1, -1):
        remainder = rows[i][-1] - sum(rows[i][j] * solution[j] for j in range(i + 1, size))
        solution[i] = Fraction(remainder, rows[i][i])
    denominator = lcm(*(value.denominator for value in solution))
    numerator = [value.numerator * (denominator // value.denominator) for value in solution]
    for row, target in zip(matrix, rhs, strict=True):
        assert sum(a * b for a, b in zip(row, numerator, strict=True)) == denominator * target
    return numerator, denominator


def odd_representatives(support):
    return [
        (a, b)
        for a in range(support + 1)
        for b in range(-support + a, support - a + 1)
        if (a > 0 or b > 0) and (a + abs(b)) % 2 == 1
    ]


def reflection_gram(representatives, degree, reflection_sign, powers, denominators):
    matrix_terms = [
        (powers[p], denominators[degree] // denominators[p])
        for p in range(1, degree + 1, 2)
    ]
    return [
        [
            sum(
                scale * (kernel.get((a, b, c, d), 0)
                         + reflection_sign * kernel.get((a, b, -c, -d), 0))
                for kernel, scale in matrix_terms
            )
            for c, d in representatives
        ]
        for a, b in representatives
    ]


def fit_density(degree, reflection_sign, powers, denominators, moments, weight_denominator,
                *, support_degree=None):
    support = degree if support_degree is None else support_degree
    representatives = odd_representatives(support)
    matrix = reflection_gram(representatives, degree, reflection_sign, powers, denominators)
    head_denominator = denominators[degree - 1]
    rhs = []
    for a, b in representatives:
        rhs.append(
            sum(
                (head_denominator // denominators[p])
                * (moments[p].get((a - 1, b), 0)
                   + reflection_sign * moments[p].get((a + 1, b), 0))
                for p in range(0, degree, 2)
            )
        )

    values, denominator = solve_integer_system(matrix, rhs)
    scale = Fraction(denominators[degree], 2 * head_denominator * weight_denominator)
    values = [value * scale.numerator for value in values]
    denominator *= scale.denominator
    common_factor = gcd(denominator, *values)
    result = {}
    for (a, b), value in zip(representatives, values, strict=True):
        result[a, b] = value // common_factor
        result[-a, -b] = reflection_sign * result[a, b]
    return result, denominator // common_factor


def sqrt_upper(square):
    assert square >= 0
    numerator = square.numerator * DECIMAL_SCALE**2
    denominator = square.denominator
    units = isqrt(numerator // denominator)
    if units**2 * denominator < numerator:
        units += 1
    return Fraction(units, DECIMAL_SCALE)


def decimal_upper(value):
    scaled = value.numerator * DECIMAL_SCALE
    units = (scaled + value.denominator - 1) // value.denominator
    return f"{units // DECIMAL_SCALE}.{units % DECIMAL_SCALE:012d}"


def tail_bounds(last_degree):
    start = last_degree + 1
    nu = RADIUS_SQUARED
    feature_ratio = nu / (start + 1)
    derivative_ratio = nu * (start + 1) / start**2
    assert feature_ratio < 1 and derivative_ratio < 1
    feature_square = nu**start / factorial(start) / (1 - feature_ratio)
    derivative_square = start**2 * nu ** (start - 1) / factorial(start) / (1 - derivative_ratio)
    return feature_square, derivative_square


def evaluate_density(degree, sign, density, density_denominator,
                     powers, denominators, moments, source_squares, weight_denominator):
    norm_square = Fraction(sum(value**2 for value in density.values()), density_denominator**2)
    explicit_tail_square = Fraction(0)
    for n in range(degree + 2, LAST_DEGREE + 1, 2):
        synth_square = Fraction(
            quadratic_numerator(powers[n], density),
            density_denominator**2 * denominators[n],
        )
        label_moment = moments[n - 1]
        cross = Fraction(
            sum(
                coefficient * (label_moment.get((a - 1, b), 0)
                               + sign * label_moment.get((a + 1, b), 0))
                for (a, b), coefficient in density.items()
            ),
            2 * density_denominator * weight_denominator * denominators[n - 1],
        )
        degree_residual_square = source_squares[n] + synth_square - 2 * cross
        assert degree_residual_square >= 0, (degree, sign, n)
        explicit_tail_square += degree_residual_square

    feature_tail, derivative_tail = tail_bounds(LAST_DEGREE)
    beyond_last = sqrt_upper(norm_square * feature_tail) + 5 * sqrt_upper(derivative_tail)
    weight_error = 300 * Fraction(3, 2) ** (WEIGHT_DEGREE + 1) / factorial(WEIGHT_DEGREE + 1)
    explicit_tail = sqrt_upper(explicit_tail_square)
    return {
        "budget_upper": sqrt_upper(norm_square),
        "explicit_block_upper": explicit_tail / 50,
        "unseen_tail_upper": beyond_last / 50,
        "weight_error_upper": weight_error / 50,
        "residual_upper": (explicit_tail + beyond_last + weight_error) / 50,
    }


def main():
    assert LAST_DEGREE % 2 == 1 and max(FIT_DEGREES) < LAST_DEGREE
    assert sum(step[-1] for step in KERNEL_STEPS) == 44
    print(f"Actual mixed kernel. M={FIT_DEGREES}; degree tail={LAST_DEGREE}; weight Taylor={WEIGHT_DEGREE}")

    denominators = [8**n * factorial(n) for n in range(LAST_DEGREE + 1)]
    powers = [{(0, 0, 0, 0): 1}]
    report(phase="kernel-coefficients", step=0, of=LAST_DEGREE, unit="degrees")
    for degree in range(1, LAST_DEGREE + 1):
        powers.append(next_kernel_power(powers[-1]))
        report(step=degree, m={"kernel_terms": len(powers[-1])})

    weight, weight_denominator = weight_polynomial(WEIGHT_DEGREE)
    label_weights = {name: multiply_label_numerator(weight, sign) for name, sign, _ in SECTORS}
    moments = {}
    source_squares = {name: {} for name, _, _ in SECTORS}
    report(phase="source-moments", step=0, of=(LAST_DEGREE + 1) // 2, unit="degrees")
    for done, n in enumerate(range(1, LAST_DEGREE + 1, 2), 1):
        p = n - 1
        moment = moments[p] = apply_kernel_integer(powers[p], weight)
        first_term = Fraction(
            sum(value * moment.get(k, 0) for k, value in weight.items()),
            weight_denominator**2 * denominators[p],
        )
        for name, _, direction_norm_square in SECTORS:
            second_term = Fraction(0)
            if n >= 2:
                second_term = Fraction(
                    quadratic_numerator(powers[n - 2], label_weights[name]),
                    4 * weight_denominator**2 * denominators[n - 2],
                )
            source_squares[name][n] = direction_norm_square * first_term + second_term
        report(step=done)

    total = len(FIT_DEGREES) * len(SECTORS)
    report(phase="full-fock-certificates", step=0, of=total, unit="fits")
    done = 0
    for degree in FIT_DEGREES:
        combined = {}
        for name, sign, _ in SECTORS:
            density, denominator = fit_density(
                degree, sign, powers, denominators, moments, weight_denominator
            )
            bounds = evaluate_density(
                degree, sign, density, denominator, powers, denominators, moments,
                source_squares[name], weight_denominator,
            )
            print(json.dumps({
                "degree": degree, "sector": name,
                **{key: decimal_upper(value) for key, value in bounds.items()},
            }))
            done += 1
            report(step=done, row="sectors", m={
                "degree": degree, "sector": name,
                **{key: float(value) for key, value in bounds.items()},
            })
            for key in ("budget_upper", "residual_upper"):
                combined[key] = max(combined.get(key, Fraction(0)), bounds[key])
        print(json.dumps({
            "degree": degree, "sector": "physical_combination",
            **{key: decimal_upper(value) for key, value in combined.items()},
        }))
        report(row="physical", m={
            "degree": degree,
            "physical_budget_upper": float(combined["budget_upper"]),
            "physical_residual_upper": float(combined["residual_upper"]),
        })
    print(f"Certified full Fock upper bounds for {done} sector fits and {len(FIT_DEGREES)} physical combinations.")


if __name__ == "__main__":
    from pathlib import Path
    from runpy import run_path

    entry = Path(__file__).with_name("check_physical_layer_dropout.py")
    run_path(str(entry), init_globals={"core": globals()}, run_name="__main__")
