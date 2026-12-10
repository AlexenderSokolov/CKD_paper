#!/usr/bin/env python3
"""Independent finite physical sign bracket by a direct sum over strict chains.

No transcendental library or floating point is used. Trigonometric enclosures
come from isolating all roots of the Chebyshev polynomial U_43. Exponentials
use elementary rational binomial bounds, not a truncated Taylor polynomial.
This does not certify an infinite path or a Baire-category assertion.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
ASSERTIONS = 0


def check(ok):
    global ASSERTIONS
    ASSERTIONS += 1
    assert ok


def sign_u43(x):
    """Sign of U_43(x), evaluated by exact scaled integer recurrence."""
    p, d = x.numerator, x.denominator
    prev, curr = 1, 2 * p
    for _ in range(2, 44):
        prev, curr = curr, 2 * p * curr - d * d * prev
    return (curr > 0) - (curr < 0)


# U_43(cos theta)=sin(44 theta)/sin theta has 43 simple interior roots.
# Exactly 21 are positive; isolate all 21 in disjoint sign-change intervals.
check(sign_u43(F(0)) == 0)
brackets = []
for i in range(1, 256):
    lo, hi = F(i, 256), F(i + 1, 256)
    if sign_u43(lo) * sign_u43(hi) < 0:
        for _ in range(20):
            mid = (lo + hi) / 2
            check(sign_u43(mid) != 0)
            if sign_u43(lo) * sign_u43(mid) < 0:
                hi = mid
            else:
                lo = mid
        check(sign_u43(lo) * sign_u43(hi) < 0)
        brackets.append((lo, hi))
check(len(brackets) == 21)
check(all(brackets[i][1] < brackets[i + 1][0] for i in range(20)))
brackets.reverse()  # largest root is cos(pi/44)


def c(k):
    """Exact enclosing interval for cos(k pi/44)."""
    k %= 88
    k = min(k, 88 - k)
    if k == 0:
        return F(1), F(1)
    if k == 22:
        return F(0), F(0)
    if k > 22:
        a, b = c(44 - k)
        return -b, -a
    return brackets[k - 1]


def plus(a, b):
    return a[0] + b[0], a[1] + b[1]


def times(a, b):
    vals = [x * y for x in a for y in b]
    return min(vals), max(vals)


def scaled(a, x):
    return times(a, (F(x), F(x)))


def exp_enclosure(z):
    # For -N < z < N, (1+z/N)^N <= exp(z) <= (1-z/N)^(-N).
    # Bound the two endpoints separately and round out to a dyadic grid.
    N, out_scale = 256, 2 ** 34
    lo, hi = z
    check(F(-1, 4) < lo <= hi < F(1, 4))
    low = (1 + lo / N) ** N
    high = (1 - hi / N) ** (-N)
    a = (low.numerator * out_scale) // low.denominator
    b = -((-high.numerator * out_scale) // high.denominator)
    check(a <= b)
    return F(a, out_scale), F(b, out_scale)


def exponent(t, j, start):
    # 2 cos(u)cos(v)+sin(u)sin(v) = (3 cos(u-v)+cos(u+v))/2.
    # The source, not query, squared norm is subtracted in Q_tj.
    u, v = start + 8 * t, start + 8 * j
    twice = plus(plus(scaled(c(u - v), 3), c(u + v)), scaled(c(2 * v), -1))
    return scaled(plus(twice, (F(-3), F(-3))), F(1, 128))


def strict_chain_sum(start):
    total = (F(0), F(0))
    counts = []
    for length in range(4):
        count = 0
        for history in combinations(range(11), length):
            chain = history + (11,)
            first_label = c(start + 8 * (chain[0] + 1))
            exponent_sum = (F(0), F(0))
            for j, t in zip(chain, chain[1:]):
                exponent_sum = plus(exponent_sum, exponent(t, j, start))
            contribution = times(first_label, exp_enclosure(exponent_sum))
            total = plus(total, scaled(contribution, (-1) ** length))
            count += 1
        check(count == comb(11, length))
        counts.append(count)
    return total, counts


left, counts = strict_chain_sum(0)
right, other_counts = strict_chain_sum(7)
check(counts == other_counts == [1, 11, 55, 165])
check(-10 < left[0] <= left[1] < -9)
check(24 < right[0] <= right[1] < 25)
result = {
    'reviewer': '/root/review06_equations',
    'proof_sha256': 'd10032580d3555a3f2f5525a351bed01f91823c3f91379973e359ad322b64dfc',
    'checker_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
    'result': 'PASS', 'exact_assertions': ASSERTIONS,
    'arithmetic': 'stdlib integer and Fraction only',
    'independent_route': 'U_43 root isolation; rational binomial exponential bounds; direct signed subset sum with one combined exponent per strict chain',
    'T': 12, 'L': 3, 'revealed_labels': 11, 'tau': '1/11', 'g': '1/64',
    'phase_turns': ['0', '7/88'], 'chain_counts_by_length': counts,
    'left_physical_residual_bounds': [str(v) for v in left],
    'right_physical_residual_bounds': [str(v) for v in right],
    'strict_brackets': [[-10, -9], [24, 25]],
    'limitations': ['One finite rational example only, not a claim about generic g.',
                    'No certification of the infinite Baire intersection, asymptotic equivalents or path conclusions.']
}
(HERE / 'eq_physical_schedule_certificate_v01.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'result': result['result'], 'exact_assertions': ASSERTIONS,
                  'left': result['left_physical_residual_bounds'],
                  'right': result['right_physical_residual_bounds']}))
