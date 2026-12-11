"""Neighboring solves on the actual Q1 feature space, with exact weight margins."""

import json
from collections import defaultdict
from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction
from math import factorial, isqrt, lcm


MATCH_DEGREES = tuple(range(3, 18, 2))
WEIGHT_ORDER = 32
ROUNDING_GRID = 10**30


def subtract(left, right):
    left_values, left_denominator = left
    right_values, right_denominator = right
    denominator = lcm(left_denominator, right_denominator)
    left_scale = denominator // left_denominator
    right_scale = denominator // right_denominator
    coefficients = {
        k: left_scale * left_values.get(k, 0) - right_scale * right_values.get(k, 0)
        for k in left_values.keys() | right_values.keys()
    }
    return {k: value for k, value in coefficients.items() if value}, denominator


def select_shell(density, degree, *, new_shell):
    values, denominator = density
    return {
        (a, b): value
        for (a, b), value in values.items()
        if (abs(a) + abs(b) == degree) == new_shell
    }, denominator


def norm_square(density):
    values, denominator = density
    return Fraction(sum(value**2 for value in values.values()), denominator**2)


def sqrt_upper(square):
    numerator = square.numerator * ROUNDING_GRID**2
    denominator = square.denominator
    units = isqrt(numerator // denominator)
    if units**2 * denominator < numerator:
        units += 1
    return Fraction(units, ROUNDING_GRID)


def decimal_ceiling(value):
    with localcontext() as context:
        context.prec = 14
        context.rounding = ROUND_CEILING
        return format(Decimal(value.numerator) / Decimal(value.denominator), "E")


def isotropic_floor(degree):
    return Fraction(5, 8)**degree / factorial(degree)


def weight_remainder(order):
    return 5 * Fraction(3, 2)**(order + 1) / factorial(order + 1)


def density_weight_error(degree, tail):
    return 60 * tail * sqrt_upper(1 / isotropic_floor(degree))


def apply_odd_gram(degree, density, powers, denominators):
    values, density_denominator = density
    denominator = denominators[degree]
    totals = defaultdict(int)
    for n in range(1, degree + 1, 2):
        scale = denominator // denominators[n]
        moment = core["apply_kernel_integer"](powers[n], values)
        for k, value in moment.items():
            totals[k] += scale * value
    return totals, denominator * density_denominator


def highest_defect(degree, density, sign, powers, denominators, moments, weight_denominator):
    values, density_denominator = density
    source = core["multiply_label_numerator"](moments[degree - 1], sign)
    source_denominator = 2 * denominators[degree - 1] * weight_denominator
    fitted = core["apply_kernel_integer"](powers[degree], values)
    fitted_denominator = denominators[degree] * density_denominator
    return subtract((source, source_denominator), (fitted, fitted_denominator))


def get_bounds(degree, sign, prev, full, restricted, powers, denominators,
               moments, weight_denominator):
    jump = subtract(full, prev)
    defect = highest_defect(
        degree, prev, sign, powers, denominators, moments, weight_denominator
    )
    applied = apply_odd_gram(degree, jump, powers, denominators)
    assert not subtract(applied, defect)[0], (degree, sign, "increment equation")

    shell = select_shell(full, degree, new_shell=True)
    old_after = select_shell(full, degree, new_shell=False)
    old_drift = subtract(restricted, prev)
    old_shell_response = subtract(old_after, restricted)

    compensated = highest_defect(
        degree, restricted, sign, powers, denominators, moments, weight_denominator
    )
    compensated = select_shell(compensated, degree, new_shell=True)
    floor = isotropic_floor(degree)
    assert norm_square(compensated) >= floor**2 * norm_square(shell), (
        degree, sign, "shell eigenvalue lower bound"
    )
    rhs_values, rhs_denominator = compensated
    weighted_rhs_square = Fraction(
        sum(value**2 * factorial(abs(a)) * factorial(abs(b))
            for (a, b), value in rhs_values.items()),
        rhs_denominator**2,
    ) / Fraction(5, 8)**degree

    tail = weight_remainder(WEIGHT_ORDER)
    old_error = density_weight_error(degree - 2, tail)
    new_error = density_weight_error(degree, tail)
    nu = core["RADIUS_SQUARED"]
    rhs_error = (nu**(degree - 1) * tail / factorial(degree - 1)
                 + nu**degree * old_error / factorial(degree))

    return {
        "increment_upper": sqrt_upper(norm_square(jump)) + old_error + new_error,
        "shell_upper": sqrt_upper(norm_square(shell)) + new_error,
        "old_drift_upper": sqrt_upper(norm_square(old_drift)) + 2 * old_error,
        "old_response_upper": sqrt_upper(norm_square(old_shell_response)) + old_error + new_error,
        "compensated_rhs_upper": sqrt_upper(norm_square(compensated)) + rhs_error,
        "shell_gram_bound": sqrt_upper(weighted_rhs_square / floor) + rhs_error / floor,
        "weight_error_upper": old_error + new_error,
    }


def main():
    last = MATCH_DEGREES[-1]
    report = core["report"]
    print(f"Actual Q1 mixed kernel. Odd cutoffs={MATCH_DEGREES}; weight Taylor={WEIGHT_ORDER}.")
    powers = [{(0, 0, 0, 0): 1}]
    denominators = [8**n * factorial(n) for n in range(last + 1)]
    weight, weight_denominator = core["weight_polynomial"](WEIGHT_ORDER)
    report(phase="kernel-coefficients", step=0, of=last, unit="degrees")
    for n in range(1, last + 1):
        powers.append(core["next_kernel_power"](powers[-1]))
        report(step=n)
    moments = {
        n: core["apply_kernel_integer"](powers[n], weight)
        for n in range(0, last, 2)
    }
    fit = core["fit_density"]
    total = (len(MATCH_DEGREES) - 1) * len(core["SECTORS"])
    report(phase="adjacent-certificates", step=0, of=total, unit="transitions")
    done = 0
    for sector, sign, _ in core["SECTORS"]:
        prev = fit(MATCH_DEGREES[0], sign, powers, denominators, moments, weight_denominator)
        for degree in MATCH_DEGREES[1:]:
            full = fit(degree, sign, powers, denominators, moments, weight_denominator)
            restricted = fit(
                degree, sign, powers, denominators, moments, weight_denominator,
                support_degree=degree - 2,
            )
            bounds = get_bounds(
                degree, sign, prev, full, restricted, powers, denominators, moments, weight_denominator
            )
            payload = {"new_degree": degree, "sector": sector}
            print(json.dumps({
                **payload, **{key: decimal_ceiling(value) for key, value in bounds.items()}
            }), flush=True)
            done += 1
            report(step=done, row="shells", m={
                **payload, **{key: float(value) for key, value in bounds.items()}
            })
            prev = full
    print(f"Checked {done} exact adjacent identities with bounds for the actual exponential weight.")


if __name__ == "__main__":
    main()
