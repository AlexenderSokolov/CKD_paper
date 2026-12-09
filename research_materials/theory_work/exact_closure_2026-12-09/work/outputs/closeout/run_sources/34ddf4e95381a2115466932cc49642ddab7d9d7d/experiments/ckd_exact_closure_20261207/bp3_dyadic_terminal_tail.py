"""BP.3 Fourier responses at dyadic depths and an all-later-depth tail."""

from fractions import Fraction
from math import floor, isqrt, prod
import json

import numpy as np

from bp3_terminal_fourier_operator import (
    DECAYS, MODE_GRID, PREFIXES, PRINT_GRID, ROW_GRID, build_u,
    ceil_div, character_table, decimal_tick, report, trajectory,
)


LIMB = 2**23
SCALE = LIMB**2
INT64_LIMIT = 2**63


def max_abs(array):
    return max(abs(int(array.min())), abs(int(array.max())))


def rescaled_product(left, right):
    """Exact floor of the signed integer matrix product divided by SCALE."""
    left_hi, left_lo = left // LIMB, left % LIMB
    right_hi, right_lo = right // LIMB, right % LIMB
    size = left.shape[-1]
    a, b = max_abs(left_hi), max_abs(left_lo)
    c, d = max_abs(right_hi), max_abs(right_lo)
    assert size * (a*d + b*c) < INT64_LIMIT
    assert size * b*d + (LIMB-1)*LIMB < INT64_LIMIT
    output_bound = size * a*c + ceil_div(size*(a*d+b*c), LIMB) + size + 2
    assert output_bound < INT64_LIMIT
    cross = (left_hi @ right_lo) + (left_lo @ right_hi)
    carry = ((cross % LIMB) * LIMB + left_lo @ right_lo) // SCALE
    return left_hi @ right_hi + cross // LIMB + carry


def l1_ticks(row):
    return sum(abs(int(value)) for value in row)


def power_norm_ticks(matrix):
    return max(map(l1_ticks, matrix))


def setup_kernel(size):
    states, _ = trajectory(size)

    def row_progress(current, total):
        report(phase="kernel-certified", step=current, of=total, unit="rows", m={"kernel_rows": current})

    columns, masses = build_u(states, row_progress=row_progress)
    matrix = np.zeros((size, size), dtype=np.int64)
    for index, column in enumerate(columns):
        matrix[index:, index] = [value*SCALE // ROW_GRID for value in column]
    inv_mass = []
    for low, high in masses:
        tick = floor(low*SCALE)
        assert high*SCALE <= tick + 2
        inv_mass.append(tick + 1)
    return matrix, inv_mass


def response_bounds(row, error, modes, weights):
    row = tuple(map(int, row))
    radius = error * MODE_GRID + 2*l1_ticks(row)
    scale = SCALE * MODE_GRID
    peaks = [[0, 0, 0] for _ in DECAYS]
    for mode, (re, im) in enumerate(modes):
        re_value = sum(x*y for x, y in zip(row, re))
        im_value = sum(x*y for x, y in zip(row, im))
        center = isqrt(re_value**2 + im_value**2)
        lower, upper = max(0, center-radius), center+radius+1
        for peak, weight in zip(peaks, weights):
            numerator, denominator = weight[mode]
            lo = lower*numerator*PRINT_GRID // (scale*denominator)
            hi = ceil_div(upper*numerator*PRINT_GRID, scale*denominator)
            if lo > peak[0]:
                peak[0], peak[2] = lo, mode
            peak[1] = max(peak[1], hi)
    results = []
    for (a,b), weight, (lo,hi,mode) in zip(DECAYS, weights, peaks):
        num, den = weight[-1]
        tail = ceil_div((l1_ticks(row)+error)*num*PRINT_GRID, SCALE*den)
        results.append({"decay": f"{a}/{b}", "band": [decimal_tick(lo), decimal_tick(hi)],
                        "lower_mode": mode, "omitted_upper": decimal_tick(tail),
                        "full": [decimal_tick(lo), decimal_tick(max(hi,tail))]})
    return results


def scan_prefix(prefix, kernel, inv_mass, modes, last_power):
    power = kernel[:prefix,:prefix].copy()
    partial = np.zeros(prefix, dtype=np.int64)
    partial[-1] = SCALE
    # (I-U^d)Q^-1 = (sum_{k<d} U^k)D^-1 since I-U = D^-1 Q.
    # Apply D^-1 to the columns after summing, in the original operator order.
    # All errors are radii in row-l1 or the induced matrix infinity norm.
    power_error = 2*prefix
    partial_error = 0
    power_upper = []
    samples = []
    weights = [[(a**mode,b**mode) for mode in range(len(modes)+1)] for a,b in DECAYS]
    for exponent in range(last_power+1):
        power_center = power_norm_ticks(power)
        upper = power_center + power_error
        partial_center = l1_ticks(partial)
        row = [int(value)*mass // SCALE for value,mass in zip(partial, inv_mass)]
        row_error = partial_error + ceil_div(partial_center, SCALE) + prefix
        responses = response_bounds(row, row_error, modes, weights)
        samples.append({"depth": 2**exponent, "weights": responses})
        if exponent == last_power:
            break
        delta = rescaled_product(partial, power)
        assert max_abs(partial) + max_abs(delta) < INT64_LIMIT
        partial += delta
        partial_error += ceil_div(partial_error*upper + partial_center*power_error, SCALE) + prefix
        power = rescaled_product(power, power)
        power_error = ceil_div(power_error*(2*power_center+power_error), SCALE) + prefix
        power_upper.append(Fraction(upper, SCALE))
    # For d=2^m, sum ||U^s|| over s<d using the binary expansion bounds.
    # A contracting U^d then bounds every subsequent terminal row difference.
    if upper < SCALE:
        terminal_upper = Fraction(l1_ticks(power[-1])+power_error, SCALE)
        shell_sum = prod(1+value for value in power_upper)
        tail_bound = terminal_upper * shell_sum / (1-Fraction(upper, SCALE))
        tail = decimal_tick(ceil_div(tail_bound.numerator*PRINT_GRID, tail_bound.denominator))
    else:
        tail = None
    return {"T": prefix, "samples": samples, "final_power_norm_upper":
            decimal_tick(ceil_div(upper*PRINT_GRID, SCALE)), "all_later_depth_difference_upper": tail}


def main(prefixes=PREFIXES, last_power=16, max_mode=128):
    report(plan=[{"phase":"kernel-certified","of":max(prefixes),"unit":"rows"},
                 {"phase":"depth-tail","of":len(prefixes),"unit":"prefixes"}])
    kernel, inv_mass = setup_kernel(max(prefixes))
    all_modes = character_table(max(prefixes), max_mode)
    for index, prefix in enumerate(prefixes, start=1):
        modes = [(real[:prefix], imag[:prefix]) for real,imag in all_modes]
        result = scan_prefix(prefix, kernel, inv_mass, modes, last_power)
        print(json.dumps(result), flush=True)
        report(phase="depth-tail", step=index, of=len(prefixes), unit="prefixes",
               m={"prefixes_enclosed": index, "last_prefix": prefix})


if __name__ == "__main__":
    main()
