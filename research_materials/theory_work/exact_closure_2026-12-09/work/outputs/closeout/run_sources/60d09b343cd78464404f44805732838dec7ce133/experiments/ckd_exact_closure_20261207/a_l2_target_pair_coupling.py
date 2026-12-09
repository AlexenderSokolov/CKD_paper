"""Certify spectral pair gaps and physical target coupling in the A1 orbit.

Use A1's two scalar oscillators A1_ii=2*cos(2*pi*alpha_i), A2=-I,
x_1=(1,1), x_0=0, and the actual block metrics with unit diagonals
and off-diagonal -cos(2*pi*alpha_i). Here alpha=(sqrt(2)-1,2-sqrt(3)),
r_1=r_2=1, and only k=+/-e_i have nonzero physical coefficients.

In orthonormal spectral coordinates e_k, e_l, the vector
(sqrt(p_l)*e_k - sqrt(p_k)*e_l)/sqrt(p_k+p_l) cancels the two
constant phases. When k is physical and l is outside the target
support, its squared target projection divided by that of e_k is
p_l/(p_k+p_l). For two indices outside the support it is zero.
The pair calculation does not estimate the full projection-product tail.
"""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction
from functools import cache
import json
from math import factorial, isqrt


BOXES = (2, 4, 8, 16, 32, 64)
SUPPORT = ((-1, 0), (0, -1), (0, 1), (1, 0))
SCALE = 10**50
SQRT2 = isqrt(2 * SCALE**2)
SQRT3 = isqrt(3 * SCALE**2)


def gap_bounds(h):
    h1, h2 = h
    # Distance to the nearest integer is 1-Lipschitz.
    phase = h1 * (SQRT2 - SCALE) + h2 * (2 * SCALE - SQRT3)
    residue = phase % SCALE
    distance = min(residue, SCALE - residue)
    error = abs(h1) + abs(h2)
    return max(0, distance - error), distance + error


def candidates(radius):
    for h1 in range(0, 2 * radius + 1):
        for h2 in range(-2 * radius, 2 * radius + 1):
            if h1 or h2 > 0:
                h = (h1, h2)
                yield (*gap_bounds(h), h)


def touching_pairs(h, radius):
    pairs = set()
    for k1, k2 in SUPPORT:
        for sign in (-1, 1):
            other = k1 + sign * h[0], k2 + sign * h[1]
            if max(map(abs, other)) <= radius:
                pairs.add(tuple(sorted(((k1, k2), other))))
    return sorted(pairs)


def target_tail_pairs(h, radius):
    pairs = []
    for k, l in touching_pairs(h, radius):
        if (k in SUPPORT) != (l in SUPPORT):
            pairs.append((k, l) if k in SUPPORT else (l, k))
    return pairs


@cache
def bessel(order):
    """Enclose I_order(1) from its positive factorial series."""
    term = total = Fraction(1, 2**order * factorial(order))
    for j in range(1, 19):
        term /= 4 * j * (order + j)
        total += term
    next_term = term / (4 * 19 * (order + 19))
    return total, total + Fraction(4, 3) * next_term


def unnormalized_mass(k):
    (a, b), (c, d) = [bessel(abs(coordinate)) for coordinate in k]
    return a*c, b*d


def coupling_ratio(k, l):
    lo_k, hi_k = unnormalized_mass(k)
    lo_l, hi_l = unnormalized_mass(l)
    return lo_l / (hi_k + lo_l), hi_l / (lo_k + hi_l)


def decimal_interval(low, high):
    with localcontext() as ctx:
        ctx.prec = 16
        ctx.rounding = ROUND_FLOOR
        left = Decimal(low.numerator) / Decimal(low.denominator)
        ctx.rounding = ROUND_CEILING
        right = Decimal(high.numerator) / Decimal(high.denominator)
        return [str(left), str(right)]


def check(radius):
    ranked = sorted(candidates(radius))
    best, competitor = ranked[:2]
    assert 0 < best[0] <= best[1] < competitor[0]
    physical = [row for row in ranked if target_tail_pairs(row[2], radius)]
    closest_supported, next_supported = physical[:2]
    assert 0 < closest_supported[0] <= closest_supported[1] < next_supported[0]
    contacts = touching_pairs(best[2], radius)
    pairs = target_tail_pairs(closest_supported[2], radius)
    ratios = [coupling_ratio(k, l) for k, l in pairs]
    maximum_ratio = max(r[0] for r in ratios), max(r[1] for r in ratios)
    return {
        "K": radius,
        "closest_difference": best[2],
        "closest_gap": decimal_interval(Fraction(best[0], SCALE), Fraction(best[1], SCALE)),
        "closest_pairs_touching_physical_support": len(contacts),
        "closest_supported_difference": closest_supported[2],
        "closest_supported_gap": decimal_interval(Fraction(closest_supported[0], SCALE),
                                                   Fraction(closest_supported[1], SCALE)),
        "closest_supported_pairs": pairs,
        "largest_relative_pair_coupling": decimal_interval(*maximum_ratio),
    }


def main():
    count = len(BOXES)
    print("::orx:: " + json.dumps({"phase":"pair-coupling", "step":0, "of":count, "unit":"boxes"}), flush=True)
    missed_support = 0
    for step, radius in enumerate(BOXES, start=1):
        result = check(radius)
        missed_support += result["closest_pairs_touching_physical_support"] == 0
        print(json.dumps(result), flush=True)
        print("::orx:: " + json.dumps({"step":step, "m":{"checked_boxes":step,
                          "closest_difference_misses_support":missed_support}}), flush=True)
    print(json.dumps({"checked_boxes":count, "closest_difference_misses_support":missed_support}), flush=True)


if __name__ == "__main__":
    main()
