#!/usr/bin/env python3
"""Rational certificate for the correlated tube of the cubic two-frequency row divisor."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import factorial
import json

R = F(17, 8)
S = 2**36
J = 18
HALF_CUTOFFS = (16, 10, 9)
HALF_AMPLITUDES = (F(2), F(1, 2), F(1, 4))


def floor_scaled(value):
    return (S * value.numerator) // value.denominator


def exp_upper(x):
    # Only called with x >= 0. The positive exponential-series tail is geometric-majorized.
    assert 0 <= x < 65
    term = total = F(1)
    for j in range(1, 65):
        term *= x / j
        total += term
    return total + term * x / 65 / (1 - x / 66)


@lru_cache(None)
def bessel_interval(amplitude, order):
    """Power series for I_order(amplitude), including the j=J term in the lower sum."""
    assert amplitude > 0 and order >= 0
    a = amplitude / 2
    term = a**order / factorial(order)
    lower = term
    for j in range(1, J + 1):
        term *= a*a / (j * (j + order))
        lower += term
    omitted = term * a*a / ((J + 1)*(J + 1 + order))
    ratio = a*a / ((J + 2)*(J + 2 + order))
    assert ratio < 1
    return lower, lower + omitted / (1-ratio)


def half_terms():
    # On the first query coordinate shifted by +i log R, each mode n acquires R**(-n).
    tables = []
    for amp, limit in zip(HALF_AMPLITUDES, HALF_CUTOFFS):
        tables.append([(k, R**(-k) * bessel_interval(amp, abs(k))[0])
                       for k in range(-limit, limit+1)])
    terms = []
    for k, own in tables[0]:
        for ell, difference in tables[1]:
            pair = own * difference
            for m, summation in tables[2]:
                rounded = floor_scaled(pair * summation)
                if rounded:
                    # query frequency, source-1 frequency, source-2 frequency, positive ticks
                    terms.append((k+ell+m, -k, m-ell, rounded))
    return terms


def source_table(extent):
    # Tabulate the (p,q) Fourier coefficient of exp[-cos(s1-s2)-cos(s1+s2)/2].
    # This coefficient equals the coefficient at (-p,-q).
    table = []
    for p in range(-extent, extent+1):
        row = []
        for q in range(-extent, extent+1):
            if (p-q) % 2:
                row.append(0)
                continue
            a_low, a_high = bessel_interval(F(1), abs((p-q)//2))
            b_low, b_high = bessel_interval(F(1, 2), abs((p+q)//2))
            ticks = floor_scaled(a_low * b_low)
            assert a_high * b_high - F(ticks, S) < F(2, S)
            row.append(-ticks if p % 2 else ticks)
        table.append(row)
    return table


def certify():
    terms = half_terms()
    half_mass = F(sum(row[3] for row in terms), S)
    half_majorant = exp_upper(sum(HALF_AMPLITUDES) * (R + 1/R) / 2)
    assert half_majorant >= half_mass
    # Reverse all three mode signs in an identical half and swap source planes.
    # This gives the second query shifted by -i log R with the same integer weights.
    mirrored = [(-n, -b, -a, weight) for n, a, b, weight in terms]
    extent = max(abs(a) for _, a, _, _ in terms) + max(abs(b) for _, _, b, _ in terms)
    source = source_table(extent)
    modes = defaultdict(int)
    for n, a, b, weight in terms:
        # Extract source Haar mode (0,0). Source coefficient is even under joint sign reversal.
        # For a fixed n the subtotal is indexed by the other query frequency.
        subtotal = defaultdict(int)
        for m, c, d, other_weight in mirrored:
            subtotal[m] += other_weight * source[extent+a+c][extent+b+d]
        for m, value in subtotal.items():
            modes[n, m] += weight * value
    center = F(modes.pop((0, 0)), S**3)
    off_sum = F(sum(abs(v) for v in modes.values()), S**3)
    kernel_error = exp_upper(F(3, 2)) * (half_majorant**2 - half_mass**2)
    weight_error = half_mass**2 * F(2, S)
    margin = center - off_sum - kernel_error - weight_error
    # This is for e**4 times the physical divisor. All acceptance decisions are rational.
    assert margin > F(1, 2)
    assert R**2 > F(9, 2)

    def lower_decimal(value):
        return (value.numerator * 10**8) // value.denominator

    def upper_decimal(value):
        return -lower_decimal(-value)

    return {
        "certificate": "CKD_Bspectral_edge_correlated_tube_v01",
        "phase_radius": [R.numerator, R.denominator],
        "integer_scale": S, "bessel_last_included_j": J,
        "half_mode_cutoffs": HALF_CUTOFFS, "nonzero_half_terms": len(terms),
        "source_index_extent": extent,
        "scaled_center_exact": str(center), "scaled_off_sum_exact": str(off_sum),
        "outward_decimal_unit": "1e-8",
        "scaled_center_lower_ticks": lower_decimal(center),
        "scaled_off_sum_upper_ticks": upper_decimal(off_sum),
        "scaled_full_kernel_error_upper_ticks": upper_decimal(kernel_error),
        "scaled_source_rounding_error_upper_ticks": upper_decimal(weight_error),
        "scaled_real_part_margin_lower_ticks": lower_decimal(margin),
        "proved_lower_bound_for_real_part_of_exp4_times_divisor": "1/2",
    }


if __name__ == "__main__":
    print(json.dumps(certify(), indent=2))
