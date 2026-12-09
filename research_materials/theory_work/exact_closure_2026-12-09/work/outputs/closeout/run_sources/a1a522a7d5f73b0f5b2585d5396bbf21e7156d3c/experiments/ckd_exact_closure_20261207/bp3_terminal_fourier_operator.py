"""Certified finite prefixes of the BP.3 analytic-input terminal operator."""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction
from math import floor, isqrt
import json

from bp3_nonperiodic_depth import PREFIXES, exponent, report, trajectory


ROW_GRID = 10**190
MODE_GRID = 10**32
PRINT_GRID = 10**18
DECAYS = ((63, 64), (31, 32), (15, 16), (7, 8))


def ceil_div(numerator, denominator):
    return -(-numerator // denominator)


def exp_enclosure(value):
    with localcontext() as ctx:
        ctx.prec = 212
        ctx.rounding = ROUND_FLOOR
        left = Decimal(value.numerator) / Decimal(value.denominator)
        ctx.rounding = ROUND_CEILING
        right = Decimal(value.numerator) / Decimal(value.denominator)
        # Decimal.exp is correctly rounded. Expand both rounded endpoints.
        return Fraction(left.exp().next_minus()), Fraction(right.exp().next_plus())


def build_u(states):
    columns = [[] for _ in states]
    inverse_masses = []
    for index, query in enumerate(states):
        boxes = [exp_enclosure(exponent(query, source)) for source in states[:index]]
        boxes.append((Fraction(1), Fraction(1)))
        mass_low = sum(low for low, _ in boxes)
        mass_high = sum(high for _, high in boxes)
        for column, (low, high) in enumerate(boxes):
            a_low = low / mass_high
            a_high = high / mass_low
            tick = floor(a_low * ROW_GRID)
            assert a_high * ROW_GRID <= tick + 2
            columns[column].append((ROW_GRID if column == index else 0) - (tick + 1))
        inverse_masses.append((1 / mass_high, 1 / mass_low))
        report(type="progress", stage="physical-kernel", current=index+1, total=len(states), unit="causal rows")
    return columns, inverse_masses


def character_table(length, max_mode):
    # z=(3+4i)/5 generates the real AR(2) trajectory with theta_1=0.
    real, imag, denominator = 1, 0, 1
    powers = []
    for _ in range((length - 1) * max_mode + 1):
        powers.append((real * MODE_GRID // denominator, imag * MODE_GRID // denominator))
        real, imag = 3 * real - 4 * imag, 4 * real + 3 * imag
        denominator *= 5
    return [tuple(zip(*(powers[position * mode] for position in range(length))))
            for mode in range(max_mode + 1)]


def decimal_tick(tick):
    whole, fraction = divmod(tick, PRINT_GRID)
    return f"{whole}.{fraction:018d}"


def scan_prefix(length, depth, modes, columns, mass):
    # w_j=e_T^T(I-U^j)Q^-1 obeys w_{j+1}=w_j U + e_T^T/Z_T.
    forcing = floor(mass[0] * ROW_GRID)
    assert mass[1] * ROW_GRID <= forcing + 2
    forcing += 1
    block = [column[:length-index] for index, column in enumerate(columns[:length])]
    row = [0] * length
    error = 0
    stats = [[0, 0, 0, 0, 0, 0] for _ in DECAYS]
    weights = [[(a**mode, b**mode) for mode in range(len(modes)+1)] for a, b in DECAYS]
    scale = ROW_GRID * MODE_GRID
    max_row_size = 0
    for layer in range(1, depth + 1):
        previous_size = sum(map(abs, row))
        row = [sum(x*y for x, y in zip(row[index:], column)) // ROW_GRID
               for index, column in enumerate(block)]
        row[-1] += forcing
        # ||U||_infty <= 2. Each matrix-entry box has radius <= one tick.
        # Add one tick for each coordinate's rounding and the source mass.
        error = 2*error + ceil_div(length * previous_size, ROW_GRID) + length + 1
        row_size = sum(map(abs, row))
        max_row_size = max(max_row_size, row_size + error)
        response_radius = error * MODE_GRID + 2 * row_size
        for mode, (re, im) in enumerate(modes):
            center_re = sum(x*y for x, y in zip(row, re))
            center_im = sum(x*y for x, y in zip(row, im))
            magnitude = isqrt(center_re**2 + center_im**2)
            low = max(0, magnitude - response_radius)
            high = magnitude + response_radius + 1
            if layer == 1:
                # K_{T,1}=e_T^T/Z_T, so every mode has the same magnitude.
                assert low <= mass[1] * scale and high >= mass[0] * scale
            for summary, weight in zip(stats, weights):
                numerator, denominator = weight[mode]
                lo_tick = low * numerator * PRINT_GRID // (scale * denominator)
                hi_tick = ceil_div(high * numerator * PRINT_GRID, scale * denominator)
                if lo_tick > summary[0]:
                    summary[0], summary[2], summary[3] = lo_tick, layer, mode
                summary[1] = max(summary[1], hi_tick)
                if layer == depth:
                    summary[4] = max(summary[4], lo_tick)
                    summary[5] = max(summary[5], hi_tick)
    assert error * 10**23 < ROW_GRID
    summaries = []
    for (a, b), weight, summary in zip(DECAYS, weights, stats):
        lower, upper, best_layer, best_mode, last_lower, last_upper = summary
        # For every omitted |h|, |sum_s w_j[s] z^((s-1)h)| <= ||w_j||_1.
        num, den = weight[-1]
        tail = ceil_div(max_row_size * num * PRINT_GRID, ROW_GRID * den)
        summaries.append({"decay": f"{a}/{b}",
                          "band_peak": [decimal_tick(lower), decimal_tick(upper)],
                          "peak_lower_bound_at": [best_layer, best_mode],
                          "last_depth_band": [decimal_tick(last_lower), decimal_tick(last_upper)],
                          "omitted_band_upper": decimal_tick(tail),
                          "all_frequencies_peak": [decimal_tick(lower), decimal_tick(max(upper, tail))]})
    return {"T": length, "weighted": summaries}


def main(prefixes=PREFIXES, depth=512, max_mode=64):
    states, _ = trajectory(max(prefixes))
    columns, masses = build_u(states)
    results = []
    for index, length in enumerate(prefixes, start=1):
        modes = character_table(length, max_mode)
        result = scan_prefix(length, depth, modes, columns, masses[length-1])
        results.append(result)
        report(type="progress", stage="fourier-operator", current=index, total=len(prefixes), unit="prefixes")
        report(type="metric", name="prefixes_enclosed", value=index, step=length)
        print(json.dumps(result), flush=True)
    print(json.dumps({"root": [3, 4, 5], "A1": "6/5", "A2": "-1", "G_diagonal": [2, 1],
                      "initial": [1, 0], "depth_range": [1, depth], "mode_range": [-max_mode, max_mode],
                      "complex_modes_enclosed_up_to_conjugacy": len(prefixes) * depth * (max_mode + 1),
                      "prefix_results": results}), flush=True)


if __name__ == "__main__":
    main()
