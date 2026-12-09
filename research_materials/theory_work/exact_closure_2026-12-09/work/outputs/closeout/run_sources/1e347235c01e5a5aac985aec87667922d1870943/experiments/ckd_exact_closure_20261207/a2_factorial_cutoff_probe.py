"""Exact boundary checks for the A2.1 single-frequency proof choices.

Use kappa=1/3 for the legal golden-ratio rotation; integer sigma >= 1
inherits that small-divisor condition. Each rational s is a fixed
orbit's r**2/2. This checks the handoff from the factorial sequence to
the finite-window proof, using integer comparisons throughout. It
does not evaluate the actual visible error or its sample complexity.
"""

import json
from fractions import Fraction
from math import ceil, factorial


RADII_SQUARED_OVER_TWO = (Fraction(1, 8), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(4))
EXPONENTS = (1, 3)
OFFSETS = (-1, 0, 1)


def progress(**data):
    print("::orx:: " + json.dumps(data), flush=True)


def factorial_term_at_least(s, k, numerator, denominator):
    return denominator * s.numerator**k >= numerator * s.denominator**k * factorial(k)


def first_certified_bit_length(s, sigma, k0, multiplier):
    h = 3
    while s**4 * h**2 > 2**(h + 2):
        h += 1
    n = max(2**h, 2 * (2 * sigma + 1))
    while True:
        minimum_n_samples = 2**(n - 1)
        upper_threshold = multiplier * (8 * n)**(2 * sigma) * n
        tail_start_is_available = factorial_term_at_least(s, k0, upper_threshold, minimum_n_samples)
        two_windows_fit = minimum_n_samples >= 18 * (8 * n)**sigma
        if tail_start_is_available and two_windows_fit:
            return n
        n += 1


def check(s, sigma, k0, multiplier, bit, offset):
    samples = 2**bit + offset
    n = (samples - 1).bit_length()
    h = n.bit_length() - 1
    limit = 2 * ((2 * n + h - 1) // h)
    threshold_numerator = multiplier * (2 * limit)**(2 * sigma) * n

    assert 1 <= threshold_numerator <= samples
    assert s.numerator**limit * (2**n) <= s.denominator**limit * factorial(limit)
    assert limit > k0 and k0 + 1 >= 2 * s
    assert factorial_term_at_least(s, k0, threshold_numerator, samples)
    assert not factorial_term_at_least(s, limit, threshold_numerator, samples)

    low, high = k0, limit
    while high - low > 1:
        middle = (low + high) // 2
        if factorial_term_at_least(s, middle, threshold_numerator, samples):
            low = middle
        else:
            high = middle
    cutoff = low
    assert factorial_term_at_least(s, cutoff, threshold_numerator, samples)
    assert not factorial_term_at_least(s, cutoff + 1, threshold_numerator, samples)
    assert cutoff + 2 >= 2 * s
    assert samples >= 18 * (2 * cutoff)**sigma
    return {"n": n, "h": h, "L": limit, "K": cutoff, "L_minus_K": limit - cutoff}


def main():
    total = len(RADII_SQUARED_OVER_TWO) * len(EXPONENTS) * 4 * len(OFFSETS)
    progress(phase="exact-cutoff", step=0, of=total, unit="cases")
    count = 0
    smallest_gap = None
    for s in RADII_SQUARED_OVER_TWO:
        for sigma in EXPONENTS:
            k0 = ceil(6 * s) + 1
            multiplier = 1296 * 2**ceil(4 * s)  # >= 144*e**(2*s)/kappa**2
            first = first_certified_bit_length(s, sigma, k0, multiplier)
            transition = 2**first.bit_length()
            for bit in (first, transition, transition + 1, 2 * transition - 1):
                for offset in OFFSETS:
                    result = check(s, sigma, k0, multiplier, bit, offset)
                    print(json.dumps({"s": str(s), "sigma": sigma, "bit": bit, "offset": offset, **result}), flush=True)
                    gap = result["L_minus_K"]
                    smallest_gap = gap if smallest_gap is None else min(smallest_gap, gap)
                    count += 1
                    progress(step=count, m={"verified_cases": count, "min_cutoff_gap": smallest_gap})


if __name__ == "__main__":
    main()
