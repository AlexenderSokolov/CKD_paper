#!/usr/bin/env python3
"""A rigorous finite actual-source bracket. Standard library, integer intervals."""
from fractions import Fraction as F
from hashlib import sha256
from math import factorial
from pathlib import Path
import json


S = 10**38


def floor_scaled(q):
    return (q.numerator * S) // q.denominator


def ceil_scaled(q):
    return -floor_scaled(-q)


class I:
    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi
        assert lo <= hi

    @staticmethod
    def rational(q):
        q = F(q)
        return I(floor_scaled(q), ceil_scaled(q))

    def __add__(self, b):
        b = as_i(b)
        return I(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, b):
        return self + (-as_i(b))

    def __rsub__(self, b):
        return as_i(b) + (-self)

    def __mul__(self, b):
        b = as_i(b)
        vals = [i*j for i in (self.lo, self.hi) for j in (b.lo, b.hi)]
        return I(min(vals)//S, -((-max(vals))//S))

    __rmul__ = __mul__

    def widen(self, q):
        e = ceil_scaled(F(q))
        return I(self.lo-e, self.hi+e)

    def bounds(self):
        return [str(F(self.lo, S)), str(F(self.hi, S))]


def as_i(x):
    return x if isinstance(x, I) else I.rational(x)


def atan_recip(k, terms):
    total = sum((F((-1)**j, (2*j+1)*k**(2*j+1)) for j in range(terms)), F(0))
    next_term = F((-1)**terms, (2*terms+1)*k**(2*terms+1))
    return I(floor_scaled(min(total, total+next_term)),
             ceil_scaled(max(total, total+next_term)))


# Machin's identity; the alternating next term brackets each arctangent.
PI = 16*atan_recip(5, 36) - 4*atan_recip(239, 12)
assert 3*S < PI.lo <= PI.hi < 4*S


def phase(j):
    j = (j+44) % 88 - 44
    v = PI * F(j, 44)
    assert max(abs(v.lo), abs(v.hi)) <= 4*S
    # Degree 48 Taylor polynomials; all real derivatives of sin/cos <=1.
    power = I.rational(1)
    co = I.rational(0)
    si = I.rational(0)
    for d in range(49):
        if d % 2 == 0:
            co += power * F((-1)**(d//2), factorial(d))
        else:
            si += power * F((-1)**((d-1)//2), factorial(d))
        power = power * v
    remainder = F(4**49, factorial(49))
    return co.widen(remainder), si.widen(remainder)


def exp_small(x):
    assert max(abs(x.lo), abs(x.hi)) <= S//8
    # e^(1/8)<2 and |x|<=1/8, Taylor through degree 21.
    ans = I.rational(1)
    power = I.rational(1)
    for d in range(1, 22):
        power = power*x
        ans += power * F(1, factorial(d))
    return ans.widen(F(2, 8**22*factorial(22)))


def residual(start):
    # alpha=2pi/11, theta=2pi*start/88, g=1/64, T=12, L=3.
    # Actual kernel uses z_t^T G z_s = g(2 cos_t cos_s+sin_t sin_s).
    v = [phase(start+8*t) for t in range(13)]
    y = [v[t+1][0] for t in range(12)]
    kernel = []
    for t in range(12):
        ct, st = v[t]
        row = []
        for j in range(t):
            cj, sj = v[j]
            x = (2*(ct-cj)*cj + (st-sj)*sj) * F(1, 64)
            row.append(exp_small(x))
        kernel.append(row)
    r = y
    for _ in range(3):
        r = [y[t] - sum((kernel[t][j]*r[j] for j in range(t)), I.rational(0))
             for t in range(12)]
    return r[-1]


def main():
    left, right = residual(0), residual(7)
    assert -10*S < left.lo <= left.hi < -9*S
    assert 24*S < right.lo <= right.hi < 25*S
    here = Path(__file__).resolve().parent
    proof = here / "physical_schedule_oscillation_v01.md"
    result = dict(status="FINITE_RATIONAL_INTERVAL_BRACKET_PASS",
                  author="/root@ckd-20261210-run06",
                  proof_sha256=sha256(proof.read_bytes()).hexdigest(),
                  checker_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  T=12, revealed_labels=11, L=3, tau="1/11", g="1/64",
                  phase_turns=["0", "7/88"], scale=str(S),
                  pi_bounds=PI.bounds(),
                  left_physical_residual_bounds=left.bounds(),
                  right_physical_residual_bounds=right.bounds(),
                  strict_brackets=[[-10, -9], [24, 25]],
                  conclusion="One fixed rational frequency and actual metric, two phases and identical T,L; continuity gives a true finite physical zero between them.",
                  limitations="Illustrative finite bracket only. This g need not be the generic g of the theorem. No infinite intersection, coefficient asymptotic or path limit is certified by this script.")
    (here / "physical_schedule_oscillation_checks_v01.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
