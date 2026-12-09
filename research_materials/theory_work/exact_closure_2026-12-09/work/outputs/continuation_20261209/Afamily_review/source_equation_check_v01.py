"""Independent rational enclosures and direct small-denominator search."""
import json
from fractions import Fraction as F


def finite_cf(digits, far=None):
    value = far
    for a in digits[::-1]:
        value = F(a) if value is None else a + 1 / value
    return 1/value


def rational_power_floor(n, top, bottom):
    # Built using incremental binary digits rather than a pre-sized root interval.
    value = 0
    bit = 1
    while bit**bottom <= n**top:
        bit *= 2
    while bit:
        if (value + bit)**bottom <= n**top:
            value += bit
        bit //= 2
    return value


def check_cf(sigma, q0):
    top, bottom = sigma.as_integer_ratio()
    digits = [3]
    while finite_cf(digits).denominator**top < q0**bottom:
        digits.append(3)
    m = finite_cf(digits).denominator
    prev = finite_cf(digits[:-1]).denominator if len(digits) > 1 else 1
    digits.append((q0-prev)//m)
    q = finite_cf(digits).denominator
    digits.append(rational_power_floor(q, top-bottom, bottom))
    remainder = [3]*4
    end1, end2 = [finite_cf(digits+remainder, z) for z in (F(3), F(4))]
    lo, hi = sorted((end1, end2))
    assert F(3,10) < lo < hi < F(1,3)
    for u in range(3, 2*q+2):
        # Check distance to nearest integer directly, without using the
        # best-approximation inequality or a convergent-error formula.
        nearest = (u*(lo+hi)/2 + F(1,2)) // 1
        a, b = u*lo-nearest, u*hi-nearest
        assert a*b > 0 and max(abs(a), abs(b)) < F(1,2)
        assert min(abs(a), abs(b))**bottom * u**top > F(1,2)**bottom
        if u == q:
            assert max(abs(a), abs(b))**bottom * q**top < 2**bottom
    return {'sigma':str(sigma),'q0':q0,'q':q,'tested_denominators':2*q-1}


def physical_norm(c):
    # G inverse applied to the actual row (2c,-1); solve in rationals.
    v = (c/(1-c*c), (2*c*c-1)/(1-c*c))
    assert v[0]-c*v[1] == 2*c
    assert v[1]-c*v[0] == -1
    assert 2*c*v[0]-v[1] == 1/(1-c*c)
    y, z = F(3,2), F(0)
    for _ in range(21):
        assert y*y-2*c*y*z+z*z == F(9,4)
        y, z = 2*c*y-z, y


if __name__ == '__main__':
    cases = [check_cf(s,q) for s,q in [(F(33,16),401),(F(11,5),782),(F(18,7),1203),(F(22,5),1001)]]
    for c in [F(0),F(-3,5),F(-4,5),F(-5,6),F(-6,7)]:
        physical_norm(c)
    print(json.dumps({'scope':'Exact finite reviewer checks. Asymptotic proof audited separately.',
                      'independent_cf':cases,'brute_distance_inequalities':sum(x['tested_denominators'] for x in cases),
                      'metric_trajectory_points':5*21,'sharp_dual_physical_norm_identity_cases':5},indent=2))
