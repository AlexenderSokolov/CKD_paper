"""Enclose full uniform-ball covariance counts in 18 fixed-ratio bands."""

from fractions import Fraction
from itertools import product
from math import comb, factorial, prod
import json
import sys

from mpmath import iv


DIMENSIONS = (2, 4, 8)
SQUARED_RADII = (Fraction(1, 4), Fraction(4))
BAND_EXPONENTS = (40, 80, 120)
iv.dps = 90


def interval(value):
    return iv.mpf(value.numerator) / value.denominator


def degree_and_tail(rho, smallest_cut):
    degree = 0
    while True:
        ratio = rho / (degree + 2)
        if ratio < 1:
            # Supremum of the feature norm in degrees above degree.
            # Dropping e^(-rho) only enlarges the Poisson-tail bound.
            bound = rho**(degree + 1) / factorial(degree + 1) / (1 - ratio)
            if bound < smallest_cut / 2**32:
                return degree, bound
        degree += 1


def radial_moments(rho, degree, half_dimension):
    # The Taylor polynomials stopping at 99 and 100 sandwich e^(-rho*u)
    # for all 0 <= u <= 1, by the sign of the integral remainder.
    coefficient = [(-rho)**k / factorial(k) for k in range(101)]
    moments = []
    for power in range(half_dimension - 1, half_dimension + degree):
        lower = sum(term / (power + k + 1) for k, term in enumerate(coefficient[:-1]))
        upper = lower + coefficient[-1] / (power + 101)
        moments.append(iv.mpf([interval(lower).a, interval(upper).b]))
    return moments


def angular_block(ell, degree, d, rho, moments):
    size = (degree - ell) // 2 + 1
    norms = [
        iv.sqrt(interval(rho**(ell + 2*j) /
                         (2**(ell + 2*j) * factorial(j) * prod(range(d, d + ell+j)))))
        for j in range(size)
    ]
    return [
        [d * norms[i] * norms[j] * moments[ell+i+j] for j in range(i+1)]
        for i in range(size)
    ]


def angular_multiplicity(p, ell):
    whole = comb(p + ell - 1, p - 1)
    radial = comb(p + ell - 3, p - 1) if ell >= 2 else 0
    return whole - radial


def positive_inertia(block, shift):
    """Count positive shifted eigenvalues by interval Schur complements."""
    size = len(block)
    matrix = [row.copy() for row in block]
    threshold = interval(shift)
    for i, row in enumerate(matrix):
        row[i] -= threshold
    positive = 0
    for k, pivot_row in enumerate(matrix):
        pivot = pivot_row[k]
        if pivot.a > 0:
            positive += 1
        elif pivot.b >= 0:
            return positive, positive + size - k
        for i in range(k+1, size):
            multiplier = matrix[i][k] / pivot
            for j in range(k+1, i+1):
                matrix[i][j] -= multiplier * matrix[j][k]
    return positive, positive


def count_at_least(blocks, cutoff, tail):
    # On sample L2, the full covariance Gram operator equals that of
    # the degree projection plus a positive operator of norm <= tail.
    # Their nonzero spectra match their respective Fock covariances.
    lo = hi = 0
    for block, multiplicity, trace in blocks:
        if trace.b < interval(cutoff-tail).a:
            continue
        lo += multiplicity * positive_inertia(block, cutoff)[0]
        hi += multiplicity * positive_inertia(block, cutoff-tail)[1]
    return [lo, hi]


def case(p, rho, exponents):
    d = p // 2
    degree, tail = degree_and_tail(rho, Fraction(1, 2**max(exponents)))
    moments = radial_moments(rho, degree, d)
    blocks = []
    for ell in range(degree+1):
        matrix = angular_block(ell, degree, d, rho, moments)
        blocks.append((matrix, angular_multiplicity(p, ell),
                       sum(row[j] for j, row in enumerate(matrix))))
    assert sum(len(block) * weight for block, weight, _ in blocks) == comb(p+degree,p)
    cutoff = [count_at_least(blocks, Fraction(1, 2**k), tail) for k in exponents]
    cutoff_twice = [count_at_least(blocks, Fraction(2, 2**k), tail) for k in exponents]
    for k, lower_half, upper_half in zip(exponents, cutoff, cutoff_twice):
        yield {
            "p": p, "R_squared": str(rho), "log2_inverse_cutoff": k,
            "max_fock_degree": degree, "fock_compression_dimension": comb(p+degree,p),
            "tail_relative_to_cutoff_upper": str(interval(tail * 2**k).b),
            "at_least_cutoff": lower_half,
            "at_least_twice_cutoff": upper_half,
            "band_count": [max(0, lower_half[0]-upper_half[1]),
                           lower_half[1]-upper_half[0]],
        }


def main(smoke=False):
    if smoke:
        assert positive_inertia([[iv.mpf(1)], [iv.mpf(2), iv.mpf(1)]], Fraction(0)) == (1, 1)
        assert list(case(2, Fraction(1,4), (20,)))[0]["at_least_cutoff"][0] > 1
        return
    parameters = list(product(DIMENSIONS, SQUARED_RADII))
    total = len(parameters)*len(BAND_EXPONENTS)
    print("::orx:: " + json.dumps({"phase": "full-angular-spectral-bands",
                                  "step": 0, "of": total, "unit": "spectral bands"}), flush=True)
    completed = exact = 0
    for p, rho in parameters:
        for result in case(p, rho, BAND_EXPONENTS):
            print(json.dumps(result), flush=True)
            completed += 1
            exact += result["band_count"][0] == result["band_count"][1]
            print("::orx:: " + json.dumps({"step": completed, "of": total,
                                          "m": {"band_counts": completed,
                                                "exact_band_counts": exact}}), flush=True)
    assert completed == total


if __name__ == "__main__":
    main(smoke=sys.argv[1:] == ["--smoke"])
