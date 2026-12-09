"""Outward rational enclosures for two true unit-disk CKD errors.

Use the C1 unnormalized compression and circular block identities.
On the rotational/reflection average the orthonormal symmetric HS
coordinates give a finite positive contraction T. The integer array
K approximates T at grid 1/SCALE: entry errors <= 2/SCALE, hence
operator error <= 2*dimension/SCALE. The trace vector is approximated
on that grid and has exact norm sqrt((D+1)(D+2)/2) < 16 at D=20.

An integer square rounds each entry down once, adding dimension/SCALE
to the operator error. If the old operator error is e, squaring adds a
total bound 2*e+e*e+dimension/SCALE. Applied to a vector whose true norm
is <=1, a power with error e and a vector with error v give new error
v+e+e*v+dimension/SCALE. Each recurrence rounds its error bound outwards.
"""

from fractions import Fraction as F
from itertools import product
import json
from math import factorial, isqrt

import numpy as np


DEGREE = 20
HORIZONS = (524288, 655360)
SCALE = 1 << 60
BASE = 1 << 20
ROOT_SCALE = 1 << 90
OUTPUT_SCALE = 10**16


def progress(**fields):
    print("::orx:: " + json.dumps(fields), flush=True)


def round_down(number, scale):
    return number.numerator*scale // number.denominator


def sqrt_box(value):
    bound = isqrt(round_down(value, ROOT_SCALE**2))
    return F(bound, ROOT_SCALE), F(bound+1, ROOT_SCALE)


def positive_product(*boxes):
    lo = hi = F(1)
    for left, right in boxes:
        lo *= left
        hi *= right
    return lo, hi


def moments(power, exponent):
    terms = [F((-exponent)**j, factorial(j)*(j+power+1)) for j in range(66)]
    lower, upper = sum(terms), sum(terms[:-1])
    assert 0 < lower <= upper
    return (F(round_down(lower, ROOT_SCALE), ROOT_SCALE),
            F(round_down(upper, ROOT_SCALE)+1, ROOT_SCALE))


def approximate(lo, hi):
    ticks = round_down((lo+hi)/2, SCALE)
    value = F(ticks, SCALE)
    assert max(hi-value, value-lo) <= F(2, SCALE)
    return ticks


def compact_operator(degree):
    """Return T on twice-reflected circular blocks in a scaled integer grid."""
    m1 = [moments(k,1) for k in range(degree+1)]
    m2 = [moments(k,2) for k in range(2*degree+1)]
    coordinates, covariances = [], []
    sqrt_half = sqrt_box(F(1,2))
    sqrt_two = sqrt_box(F(2))
    one = (F(1),F(1))
    zero = (F(0),F(0))
    for frequency in range(degree+1):
        orders = list(range(frequency, degree+1, 2))
        weights = [F(1, 2**d * factorial((d+frequency)//2) * factorial((d-frequency)//2))
                   for d in orders]
        covariances.append([
            [positive_product(sqrt_box(wi*wj), m1[(ni+nj)//2])
             for nj,wj in zip(orders, weights)] for ni,wi in zip(orders, weights)
        ])
        multiplicity = 1 if frequency == 0 else 2
        for i, ni in enumerate(orders):
            for j in range(i, len(orders)):
                nj = orders[j]
                support = ((i,i),) if i == j else ((i,j),(j,i))
                normalization = one if i == j else sqrt_half
                radial_weight = sqrt_box(multiplicity*len(support)*weights[i]*weights[j])
                trace = zero if i != j else (one if frequency == 0 else sqrt_two)
                initial = sqrt_half if i == j and ni == frequency == 1 else zero
                coordinates.append((frequency, support, normalization,
                                    radial_weight, (ni+nj)//2, trace, initial))

    size = len(coordinates)
    T = np.empty((size,size), dtype=np.int64)
    for i, (freq, supp, norm, radius, power, _, _) in enumerate(coordinates):
        for j in range(i+1):
            freq2, supp2, norm2, radius2, power2, _, _ = coordinates[j]
            lo, hi = positive_product(radius, radius2, m2[power+power2])
            if freq == freq2:
                C = covariances[freq]
                terms = []
                for (r,c),(r2,c2) in product(supp, supp2):
                    if c == c2:
                        terms.append(C[r][r2])
                    if r == r2:
                        terms.append(C[c2][c])
                anti_lo, anti_hi = positive_product(
                    norm, norm2, (sum(a for a,_ in terms), sum(b for _,b in terms)))
                lo, hi = lo-anti_hi, hi-anti_lo
            T[i,j] = T[j,i] = approximate(lo+int(i==j), hi+int(i==j))
    trace = [approximate(*row[5]) for row in coordinates]
    vector = np.array([[approximate(*row[6])] for row in coordinates], dtype=np.int64)
    return T, trace, vector


def limbs(matrix):
    assert matrix.dtype == np.int64 and int(np.max(np.abs(matrix))) < 2*SCALE
    low = matrix % BASE
    quotient = matrix // BASE
    return (low, quotient % BASE, quotient // BASE)


def dyadic_product(left, right, square=False):
    """Compute floor(left @ right / SCALE) using bounded int64 products."""
    a, b = limbs(left), limbs(right)
    shape = (left.shape[0], right.shape[1])
    # Each limb <=2*BASE in absolute value. Bound every partial dot and
    # convolution sum, allowing a carry of the same order.
    assert 8*left.shape[1]*(2*BASE)**2 < 1 << 63
    carry = np.zeros(shape, dtype=np.int64)
    value = np.zeros(shape, dtype=np.int64)
    for index in range(5):
        for j in range(3):
            k = index-j
            if 0 <= k < 3:
                if square and j > k:
                    continue
                term = a[j] @ b[k]
                carry += term
                if square and j < k:
                    carry += term.T
        if index >= 3:
            value += (carry % BASE) << (20*(index-3))
        carry //= BASE
    assert int(np.max(np.abs(carry))) < 1 << 22
    return value + (carry << 40)


def error_product_units(left_error, right_error):
    return (left_error*right_error + SCALE-1)//SCALE


def scaled_endpoint(value, upper):
    ticks = -round_down(-value, OUTPUT_SCALE) if upper else round_down(value, OUTPUT_SCALE)
    return f"{ticks//OUTPUT_SCALE}.{ticks%OUTPUT_SCALE:016d}"


def print_box(lo, hi):
    return [scaled_endpoint(lo, False), scaled_endpoint(hi, True)]


def main():
    limit = max(HORIZONS).bit_length()
    progress(plan=[{"phase": "moment-intervals", "of": 1, "unit": "matrix"},
                   {"phase": "exact-squaring", "of": limit-1, "unit": "powers"},
                   {"phase": "true-enclosures", "of": len(HORIZONS), "unit": "points"}])
    progress(phase="moment-intervals", step=0, of=1, unit="matrix")
    power, trace, initial = compact_operator(DEGREE)
    size = len(trace)
    err = 2*size
    vectors = {n: initial.copy() for n in HORIZONS}
    errors = {n: 2*size for n in HORIZONS}
    progress(step=1, of=1, unit="matrix")
    progress(phase="exact-squaring", step=0, of=limit-1, unit="powers")
    for bit in range(limit):
        for n in HORIZONS:
            if n & (1 << bit):
                vectors[n] = dyadic_product(power,vectors[n])
                errors[n] += err + error_product_units(err,errors[n]) + size
        if bit+1 < limit:
            assert np.array_equal(power,power.T)
            power = dyadic_product(power,power,square=True)
            err = 2*err + error_product_units(err,err) + size
            progress(step=bit+1, of=limit-1, unit="powers")

    progress(phase="true-enclosures", step=0, of=len(HORIZONS), unit="points")
    tau_sq = F(DEGREE+2, (DEGREE+1)*factorial(DEGREE+1))
    scaled = []
    for step,n in enumerate(HORIZONS,1):
        center = F(sum(t*int(v[0]) for t,v in zip(trace,vectors[n])), SCALE**2)
        eps_v = F(errors[n],SCALE)
        eps_trace = F(2*size,SCALE)
        arithmetic = 16*eps_v + eps_trace*(1+eps_v)
        lo = center-arithmetic-n*(n-1)*tau_sq
        hi = center+arithmetic+n*(2*n-1)*tau_sq
        assert 0 < lo <= hi
        scaled.append((n*lo,n*hi))
        print(json.dumps({
            "N": n, "dimension": size, "degree": DEGREE,
            "true_mse_enclosure": print_box(lo,hi),
            "scaled_true_mse_enclosure": print_box(n*lo,n*hi),
            "arithmetic_error_upper": scaled_endpoint(arithmetic,True),
            "truncation_width": scaled_endpoint(n*(3*n-2)*tau_sq,True),
        }), flush=True)
        progress(step=step, of=len(HORIZONS), unit="points")
    first,second = scaled
    assert second[1] < first[0]
    change = 1-second[1]/first[0], 1-second[0]/first[1]
    print(json.dumps({"certified_points": len(HORIZONS),
                      "strict_scaled_mse_drop_fraction": print_box(*change)}), flush=True)


if __name__ == "__main__":
    main()
