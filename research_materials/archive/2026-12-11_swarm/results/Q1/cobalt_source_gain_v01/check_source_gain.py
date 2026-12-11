"""Certify Q1 source gains into the exact matching density."""

import json
from fractions import Fraction
from math import factorial
from pathlib import Path
from runpy import run_path


DEGREES = (7, 11, 15)
WEIGHT_ORDER = 24


def even_modes(support):
    return [
        (a, b)
        for a in range(support + 1)
        for b in range(-support + a, support - a + 1)
        if (a > 0 or b >= 0) and (a + abs(b)) % 2 == 0
    ]


def column_kernel_coefficient(kernel, query, mode):
    c, d = mode
    value = kernel.get((*query, c, d), 0)
    if mode != (0, 0):
        value += kernel.get((*query, -c, -d), 0)
    return value


def source_rows(n, m, sign, output_modes, input_modes, powers, denominators):
    terms = [
        (powers[p], denominators[n] // denominators[p]) for p in range(0, m, 2)
    ]
    # The factor 1/2 from multiplication by the label enters the solve denominator.
    return [
        [
            sum(
                scale * (
                    column_kernel_coefficient(kernel, (a - 1, b), mode)
                    + sign * column_kernel_coefficient(kernel, (a + 1, b), mode)
                )
                for kernel, scale in terms
            )
            for mode in input_modes
        ]
        for a, b in output_modes
    ]


def verify_source_rows(rows, n, m, sign, output_modes, coefficients, moments, denominators):
    scaled_label_moments = [
        (
            denominators[n] // denominators[p],
            core["multiply_label_numerator"](moments[p], sign),
        )
        for p in range(0, m, 2)
    ]
    for mode, row in zip(output_modes, rows, strict=True):
        direct = sum(scale * values.get(mode, 0) for scale, values in scaled_label_moments)
        assert sum(a * b for a, b in zip(row, coefficients, strict=True)) == direct


def bounds(transfer, numerator, denominator, n, coefficients, weight_denominator, weight_tail):
    root_bound = transfer["root_bound"]
    # Duplicate the constant column to account for its different Fourier norm.
    normalized = [row + [row[0]] for row in numerator]
    gram = transfer["gram_numerator"](normalized)
    lower, upper = transfer["spectral_bounds"](gram, denominator)
    gain_upper = root_bound(upper, upward=True)
    polynomial_square = Fraction(
        2 * sum(value**2 for value in transfer["multiply"](numerator, coefficients)),
        (denominator * weight_denominator)**2,
    )
    weight_error = gain_upper * weight_tail
    quarter_ratio_square = root_bound(upper**2 / factorial(n), upward=True)
    physical_lower = root_bound(polynomial_square, upward=False) - weight_error
    return {
        "gain_lower": root_bound(lower, upward=False),
        "gain_upper": gain_upper,
        "quarter_ratio_upper": root_bound(quarter_ratio_square, upward=True),
        "physical_lower": max(Fraction(0), physical_lower),
        "physical_upper": root_bound(polynomial_square, upward=True) + weight_error,
        "weight_error_upper": weight_error,
    }


def check_sector(transfer, n, sign, powers, denominators, weight, weight_denominator,
                 weight_tail, moments):
    output_modes = core["odd_representatives"](n)
    matrix = core["reflection_gram"](output_modes, n, sign, powers, denominators)
    systems = []
    for m in (n // 2, n):
        input_modes = even_modes(m - 1)
        assert input_modes[0] == (0, 0) and m % 2 == 1
        coefficients = [weight.get(mode, 0) for mode in input_modes]
        rows = source_rows(n, m, sign, output_modes, input_modes, powers, denominators)
        verify_source_rows(rows, n, m, sign, output_modes, coefficients, moments, denominators)
        systems.append((m, coefficients, rows))

    half_size = len(systems[0][1])
    both = [a + b for a, b in zip(systems[0][2], systems[1][2], strict=True)]
    numerator, denominator = transfer["adjugate_product"](matrix, both)
    blocks = ([row[:half_size] for row in numerator], [row[half_size:] for row in numerator])
    for (m, coefficients, _), block in zip(systems, blocks, strict=True):
        yield m, len(coefficients), bounds(
            transfer, block, 2 * denominator, n, coefficients, weight_denominator, weight_tail
        )


def main():
    transfer = run_path(
        str(Path(__file__).with_name("check_transfer_norm.py")), init_globals={"core": core}
    )
    report = core["report"]
    last = DEGREES[-1]
    print(f"Actual Q1 source operator. Odd degrees={DEGREES}; Taylor order={WEIGHT_ORDER}.")
    powers = [{(0, 0, 0, 0): 1}]
    denominators = [8**n * factorial(n) for n in range(last + 1)]
    report(phase="kernel-coefficients", step=0, of=last, unit="degrees")
    for degree in range(1, last + 1):
        powers.append(core["next_kernel_power"](powers[-1]))
        report(step=degree)
    weight, weight_denominator = core["weight_polynomial"](WEIGHT_ORDER)
    weight_tail = 5 * Fraction(3, 2)**(WEIGHT_ORDER + 1) / factorial(WEIGHT_ORDER + 1)
    moments = {p: core["apply_kernel_integer"](powers[p], weight) for p in range(0, last, 2)}

    total = len(DEGREES) * len(core["SECTORS"])
    report(phase="source-gains", step=0, of=total, unit="sector systems")
    done = 0
    for n in DEGREES:
        for sector, sign, _ in core["SECTORS"]:
            print(f"Solving the half and full source blocks for n={n}, {sector}.", flush=True)
            for m, dimension, metrics in check_sector(
                transfer, n, sign, powers, denominators, weight, weight_denominator,
                weight_tail, moments,
            ):
                cutoff = "half" if m < n else "full"
                row = {
                    "degree": n, "source_degree": m, "sector": sector,
                    "cutoff": cutoff, "input_dimension": dimension, "case": f"{sector} {cutoff}",
                }
                print(json.dumps({
                    **row, **{
                        key: transfer["decimal_bound"](value, upward=not key.endswith("_lower"))
                        for key, value in metrics.items()
                    },
                }), flush=True)
                report(row="source", m={**row, **{key: float(v) for key, v in metrics.items()}})
            done += 1
            report(step=done)
    print(f"Verified {done} exact systems, with {2 * done} source operator intervals "
          f"and {2 * done} actual weighted directions.")


if __name__ == "__main__":
    main()
