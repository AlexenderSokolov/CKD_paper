"""Outward dual bounds on cosine subspaces of the fixed physical cubic orbit."""

from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import runpy


CUTOFFS = (0, 2, 4, 6, 8)
REFERENCE_SHA = "303fe3dedb202da6a8323a6752726ff6cc2c1a1475838d07c29d6962a932779f"


def report(phase, done, total, unit, **metrics):
    row = {"step": done, "of": total, "unit": unit, "m": metrics}
    if done == 0:
        row["phase"] = phase
    print("::orx:: " + json.dumps(row), flush=True)


def cosine_moment(divisor_box, a, b):
    left_lo, left_hi = divisor_box(a - 1, b)
    right_lo, right_hi = divisor_box(a + 1, b)
    return (left_lo + right_lo) / 2, (left_hi + right_hi) / 2


def exchange_columns(reference, k):
    a, b = k + 1, -k
    kernel, tail = reference["kernel_polynomial"]((a, b))
    reflected = reference["reflect"](kernel)
    cosine = {mode: kernel.get(mode, 0) + reflected.get(mode, 0) for mode in kernel.keys() | reflected.keys()}
    swapped = {(j, i): value for (i, j), value in cosine.items()}
    modes = cosine.keys() | swapped.keys()
    plus = {mode: cosine.get(mode, 0) + swapped.get(mode, 0) for mode in modes}
    minus = {mode: cosine.get(mode, 0) - swapped.get(mode, 0) for mode in modes}
    x_lo, x_hi = cosine_moment(reference["divisor_box"], a, b)
    y_lo, y_hi = cosine_moment(reference["divisor_box"], b, a)
    column = reference["Column"]
    return column(plus, 2 * tail, x_lo + y_lo, x_hi + y_hi), column(minus, 2 * tail, x_lo - y_hi, x_hi - y_lo)


def box(outward, lower, upper):
    return [outward(lower), None if upper is None else outward(upper, upper=True)]


def main():
    upstream = Path(__file__).resolve().parents[1] / "ckd-cp08-boron-q1" / "check_q1_fourier.py"
    assert hashlib.sha256(upstream.read_bytes()).hexdigest() == REFERENCE_SHA
    reference = runpy.run_path(str(upstream))
    assert reference["WEIGHT_BOUND"] < Q(9, 2)
    assert Q(12599, 10000)**3 < 2 < Q(63, 50)**3
    assert Q(297, 5000) - Q(2, 25)**3 / 6 > Q(59, 1000)
    physical_factor = Q(59, 1000)**2 / Q(9, 2)

    plus_columns = []
    minus_columns = []
    total_pairs = max(CUTOFFS) + 1
    report("assemble", 0, total_pairs, "mode pairs")
    for k in range(total_pairs):
        plus, minus = exchange_columns(reference, k)
        plus_columns.append(plus)
        minus_columns.append(minus)
        report("assemble", k + 1, total_pairs, "mode pairs")

    outward = reference["outward_decimal"]
    certify = reference["certify_subspace"]
    intervals = []
    report("certify", 0, len(CUTOFFS), "spaces")
    for done, cutoff in enumerate(CUTOFFS, 1):
        dimension = cutoff + 1
        plus_lo, plus_hi, plus_error, _ = certify(plus_columns[:dimension])
        minus_lo, minus_hi, minus_error, _ = certify(minus_columns[:dimension])
        total_lo = plus_lo + minus_lo
        total_hi = None if plus_hi is None or minus_hi is None else plus_hi + minus_hi
        intervals.append((total_lo, total_hi))
        record = {
            "max_k": cutoff,
            "dimension_each_parity": dimension,
            "exchange_even_dual_sq": box(outward, plus_lo, plus_hi),
            "exchange_odd_dual_sq": box(outward, minus_lo, minus_hi),
            "combined_cosine_dual_sq": box(outward, total_lo, total_hi),
            "relative_kernel_error_even_upper": outward(plus_error, upper=True),
            "relative_kernel_error_odd_upper": outward(minus_error, upper=True),
            "conditional_physical_inverse_norm_sq_lower": outward(physical_factor * total_lo),
        }
        print(json.dumps(record), flush=True)
        report(
            "certify", done, len(CUTOFFS), "spaces",
            cosine_dual_sq_lo=float(total_lo), exchange_even_sq_lo=float(plus_lo), exchange_odd_sq_lo=float(minus_lo),
        )

    adjacent = list(zip(intervals, intervals[1:]))
    assert all(upper is None or upper >= last_lo for (last_lo, _), (_, upper) in adjacent)
    result = {
        "dimensions_combined": [2 * (cutoff + 1) for cutoff in CUTOFFS],
        "certified_two_sided_spaces": sum(upper is not None for _, upper in intervals),
        "adjacent_strict_increases": sum(upper is not None and upper < lower for (_, upper), (lower, _) in adjacent),
        "largest_space_combined_cosine_dual_sq": box(outward, *intervals[-1]),
    }
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
