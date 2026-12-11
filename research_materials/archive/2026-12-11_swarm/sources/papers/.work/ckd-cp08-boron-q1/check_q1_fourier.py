#!/usr/bin/env python3
"""Compare charge-one and full odd Fourier dual spaces at fixed word radii."""

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
import json
from math import ceil, factorial, floor, isqrt
from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parents[2]
SPECTRAL_CHECK = ROOT / (
    "research_materials/theory_work/exact_closure_2026-12-09/work/outputs/"
    "continuation_20261209/Bspectral_edge/certify_tube_v01.py"
)
REFERENCE = runpy.run_path(str(SPECTRAL_CHECK))
bessel_interval = REFERENCE["bessel_interval"]
exp_upper = REFERENCE["exp_upper"]

RADII = (5, 7)
DEGREE = 34
FACTORIALS = tuple(factorial(n) for n in range(DEGREE + 1))
HALF_DENOMINATOR = FACTORIALS[DEGREE] * 8**DEGREE
KERNEL_DENOMINATOR = HALF_DENOMINATOR**2
WEIGHT_GRID = 10**60
HALF_BOUND = exp_upper(Fraction(11, 4))
WEIGHT_BOUND = exp_upper(Fraction(3, 2))

Mode = tuple[int, int]
Polynomial = dict[Mode, int]


@dataclass(frozen=True)
class Column:
    polynomial: Polynomial
    kernel_tail: Fraction
    moment_lo: Fraction
    moment_hi: Fraction


def convolve(left: Polynomial, right: Polynomial) -> Polynomial:
    product = defaultdict(int)
    for (a, b), left_coefficient in left.items():
        for (c, d), right_coefficient in right.items():
            product[a + c, b + d] += left_coefficient * right_coefficient
    return dict(product)


def reflect(poly: Polynomial) -> Polynomial:
    return {(-a, -b): coefficient for (a, b), coefficient in poly.items()}


@cache
def numerator_power(power: int) -> Polynomial:
    # This is the integer numerator of the coefficient of exp(-i source_1).
    linear = {(1, 0): 8, (0, 1): 2, (0, -1): 1}
    if power == 0:
        return {(0, 0): 1}
    return convolve(numerator_power(power - 1), linear)


@cache
def axis_polynomial(mode: int) -> Polynomial:
    if mode < 0:
        return reflect(axis_polynomial(-mode))
    result = defaultdict(int)
    for m in range((DEGREE - mode) // 2 + 1):
        term = convolve(numerator_power(mode + m), reflect(numerator_power(m)))
        denominator = FACTORIALS[mode + m] * FACTORIALS[m]
        multiplier = (FACTORIALS[DEGREE] // denominator) * 8 ** (DEGREE - mode - 2*m)
        for query, coefficient in term.items():
            result[query] += multiplier * coefficient
    return dict(result)


@cache
def axis_tail(mode: int) -> Fraction:
    n = abs(mode)
    first_omitted = (DEGREE - n) // 2 + 1
    amplitude = Fraction(11, 8)
    first = amplitude ** (n + 2*first_omitted) / (
        factorial(n + first_omitted) * factorial(first_omitted)
    )
    ratio = amplitude**2 / ((n + first_omitted + 1) * (first_omitted + 1))
    assert 0 < ratio < 1
    return first / (1 - ratio)


def kernel_polynomial(mode: Mode) -> tuple[Polynomial, Fraction]:
    a, b = mode
    second_axis = {(v, u): c for (u, v), c in axis_polynomial(b).items()}
    poly = convolve(axis_polynomial(a), second_axis)
    return poly, HALF_BOUND * (axis_tail(a) + axis_tail(b))


@cache
def weight_ticks(mode: Mode) -> tuple[int, int]:
    a, b = mode
    if (a - b) % 2:
        return 0, 0
    p = abs((a - b) // 2)
    q = abs((a + b) // 2)
    low_diff, high_diff = bessel_interval(Fraction(1), p)
    low_sum, high_sum = bessel_interval(Fraction(1, 2), q)
    low = floor(WEIGHT_GRID * low_diff * low_sum)
    high = ceil(WEIGHT_GRID * high_diff * high_sum)
    return (-high, -low) if a % 2 else (low, high)


@cache
def divisor_coefficient(mode: Mode) -> tuple[Fraction, Fraction]:
    poly, tail = kernel_polynomial(mode)
    lo = hi = 0
    for query, coefficient in poly.items():
        weight_lo, weight_hi = weight_ticks(query)
        lo += coefficient * weight_lo
        hi += coefficient * weight_hi
    scale = KERNEL_DENOMINATOR * WEIGHT_GRID
    error = tail * WEIGHT_BOUND
    return Fraction(lo, scale) - error, Fraction(hi, scale) + error


def divisor_box(a: int, b: int) -> tuple[Fraction, Fraction]:
    # The Haar divisor is invariant under swapping the two planes and under reflection.
    return divisor_coefficient(max((a, b), (b, a), (-a, -b), (-b, -a)))


def moment_box(a: int, b: int, parity: str) -> tuple[Fraction, Fraction]:
    minus_lo, minus_hi = divisor_box(a - 1, b)
    plus_lo, plus_hi = divisor_box(a + 1, b)
    if parity == "cosine":
        return (minus_lo + plus_lo) / 2, (minus_hi + plus_hi) / 2
    return (minus_lo - plus_hi) / 2, (minus_hi - plus_lo) / 2


def modes_at_radius(radius: int) -> list[Mode]:
    return [
        (a, b)
        for a in range(-radius, radius + 1)
        for b in range(-radius, radius + 1)
        if a > b and 0 < a + b and (a + b) % 2 == 1 and abs(a) + abs(b) <= radius
    ]


def assemble_pair(mode: Mode) -> dict[str, tuple[Column, Column]]:
    a, b = mode
    kernel, tail = kernel_polynomial(mode)
    reflected = reflect(kernel)
    pairs = {}
    for parity, reflection_sign in (("sine", -1), ("cosine", 1)):
        # The common denominator is 2D on cosine columns and 2iD on sine
        # columns. Either phase cancels in each real Parseval Gram entry.
        poly = {
            query: kernel.get(query, 0) + reflection_sign * reflected.get(query, 0)
            for query in kernel.keys() | reflected.keys()
        }
        swap = {(j, i): coefficient for (i, j), coefficient in poly.items()}
        queries = poly.keys() | swap.keys()
        even = {query: poly.get(query, 0) + swap.get(query, 0) for query in queries}
        odd = {query: poly.get(query, 0) - swap.get(query, 0) for query in queries}
        lo, hi = moment_box(a, b, parity)
        swap_lo, swap_hi = moment_box(b, a, parity)
        pairs[parity] = (
            Column(even, 2*tail, lo + swap_lo, hi + swap_hi),
            Column(odd, 2*tail, lo - swap_hi, hi - swap_lo),
        )
    return pairs


def gram_entry(left: Column, right: Column) -> Fraction:
    product = sum(
        coefficient * right.polynomial.get(query, 0)
        for query, coefficient in left.polynomial.items()
    )
    return Fraction(product, (2 * KERNEL_DENOMINATOR)**2)


def inverse_gram(gram: list[list[Fraction]]) -> list[list[Fraction]]:
    size = len(gram)
    augmented = [
        row + [Fraction(i == j) for j in range(size)]
        for i, row in enumerate(gram)
    ]
    for i in range(size):
        pivot = augmented[i][i]
        if pivot <= 0:
            raise ValueError(f"Truncated Gram has a nonpositive pivot at index {i}")
        augmented[i] = [entry / pivot for entry in augmented[i]]
        for j in range(size):
            if j != i:
                multiplier = augmented[j][i]
                augmented[j] = [
                    entry - multiplier * pivot_entry
                    for entry, pivot_entry in zip(augmented[j], augmented[i])
                ]
    return [row[size:] for row in augmented]


def root_box(value: Fraction) -> tuple[Fraction, Fraction]:
    assert value >= 0
    grid = 10**42
    integer = isqrt(floor(value * grid**2))
    return Fraction(integer, grid), Fraction(integer + 1, grid)


def certify_subspace(
    columns: list[Column],
) -> tuple[Fraction, Fraction | None, Fraction, Fraction]:
    inverse = inverse_gram([[gram_entry(left, right) for right in columns] for left in columns])
    coordinate_factors = [root_box(row[i])[1] for i, row in enumerate(inverse)]
    centers = [(column.moment_hi + column.moment_lo) / 2 for column in columns]
    kernel_error = sum(factor * column.kernel_tail for factor, column in zip(coordinate_factors, columns))
    moment_error = sum(
        factor * (column.moment_hi - column.moment_lo) / 2
        for factor, column in zip(coordinate_factors, columns)
    )
    approximate = sum(
        center * sum(entry * other for entry, other in zip(row, centers))
        for center, row in zip(centers, inverse)
    )
    norm_lo, norm_hi = root_box(approximate)
    lower = max(Fraction(0), norm_lo - moment_error) / (1 + kernel_error)
    upper = None
    if kernel_error < 1:
        upper = ((norm_hi + moment_error) / (1 - kernel_error))**2
    return lower**2, upper, kernel_error, moment_error


def outward_decimal(value: Fraction, upper: bool = False) -> str:
    grid = 10**16
    scaled = value * grid
    ticks = ceil(scaled) if upper else floor(scaled)
    whole, remainder = divmod(ticks, grid)
    return f"{whole}.{remainder:016d}"


def certify_exchange_blocks(pairs: list[tuple[Column, Column]]) -> tuple[Fraction, Fraction | None]:
    even = certify_subspace([pair[0] for pair in pairs])
    odd = certify_subspace([pair[1] for pair in pairs])
    lower = even[0] + odd[0]
    upper = None if even[1] is None or odd[1] is None else even[1] + odd[1]
    return lower, upper


def decimal_box(lower: Fraction, upper: Fraction | None) -> list[str | None]:
    return [outward_decimal(lower), None if upper is None else outward_decimal(upper, upper=True)]


def main() -> None:
    modes = modes_at_radius(max(RADII))
    columns = {}
    for step, mode in enumerate(modes, start=1):
        columns[mode] = assemble_pair(mode)
        print("::orx:: " + json.dumps({
            "phase": "assemble", "step": step, "of": len(modes), "unit": "mode pairs",
        }), flush=True)
    strict = two_sided = step = 0
    for radius in RADII:
        within_radius = [mode for mode in modes if abs(mode[0]) + abs(mode[1]) <= radius]
        charge_one = [mode for mode in within_radius if sum(mode) == 1]
        for parity in ("sine", "cosine"):
            base_lo, base_hi = certify_exchange_blocks([columns[mode][parity] for mode in charge_one])
            all_lo, all_hi = certify_exchange_blocks([columns[mode][parity] for mode in within_radius])
            assert all_hi is None or all_hi >= base_lo
            gain_lo = Fraction(0) if base_hi is None else max(Fraction(0), all_lo - base_hi)
            gain_hi = None if all_hi is None else all_hi - base_lo
            strict += gain_lo > 0
            two_sided += base_hi is not None and all_hi is not None
            step += 1
            print(json.dumps({
                "radius": radius, "reflection_component": parity,
                "charge_one_dimension": 2*len(charge_one), "all_odd_dimension": 2*len(within_radius),
                "charge_one_dual_squared": decimal_box(base_lo, base_hi),
                "all_odd_dual_squared": decimal_box(all_lo, all_hi),
                "dual_squared_gain": decimal_box(gain_lo, gain_hi),
            }), flush=True)
            print("::orx:: " + json.dumps({
                "phase": "certify", "step": step, "of": 2*len(RADII), "unit": "pairs",
                "m": {"charge_one_dual_sq_lo": float(base_lo), "all_odd_dual_sq_lo": float(all_lo),
                      "extra_charge_gain_lo": float(gain_lo)},
            }), flush=True)
    print(json.dumps({
        "word_radii": list(RADII), "paired_comparisons": step,
        "two_sided_comparisons": two_sided, "strict_extra_charge_gains": strict,
    }), flush=True)


if __name__ == "__main__":
    main()
