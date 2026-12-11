"""Small exact certificates only; never imports or runs the finite-depth scan."""
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import hashlib
import json

def add(a, b):
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
            for i in range(max(len(a), len(b)))]

def scale(a, c):
    return [x*c for x in a]

def mul(a, b):
    c = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c

def power(a, n):
    b = [F(1)]
    for _ in range(n):
        b = mul(b, a)
    return b

def shift(a):
    return [sum(a[k]*comb(k, j)*F(1, 5)**(k-j)
                for k in range(j, len(a))) for j in range(len(a))]

checks = {}
def check(name, predicate):
    assert predicate, name
    checks[name] = True

r, delta = [F(0), F(1)], [F(1), F(-1)]
one_r, one_2r = [F(1), F(1)], [F(1), F(2)]
v_num = add(mul(mul(power(delta, 2), scale(r, 2)), power(one_r, 2)),
            mul(scale(power(r, 2), 4), power(one_2r, 2)))
v_poly = add(scale(v_num, 9), scale(mul(power(one_2r, 2), power(one_r, 2)), -2))
v_expected = [F(1548,3125),F(3072,125),F(2362,25),F(200),F(154),F(18)]
check('V_lower_polynomial_identity', shift(v_poly) == v_expected)
check('V_lower_polynomial_positive_coefficients', all(x > 0 for x in v_expected))
m2_poly = add(scale(mul(r,power([F(1),F(1,3)],3)),6),
              scale(mul(mul(delta,power(one_r,2)),power([F(1),F(1,2)],2)),-1))
m2_expected = [F(1756,28125),F(7649,1125),F(628,75),F(181,36),F(31,18),F(1,4)]
check('A_second_derivative_polynomial_identity', shift(m2_poly)==m2_expected)
check('A_second_derivative_positive_coefficients', all(x > 0 for x in m2_expected))
check('M1_polynomial_minimum', F(7,12)-F(17,72)-F(49,216)==F(13,108))
check('Bernoulli_M3', F(4,5)*F(9,7)**3 < 2)
check('Bernoulli_M4', F(32,25)*F(9,7)**4 < 4)
check('sine_square', F(67,75)**2 > F(3,4))
check('negative_arc', F(29,49)<F(16,25))
check('main_error_below_43', 2*63**2 < 93**2)
check('exponential_lower', sum((F(1,factorial(k)) for k in range(6)),F(0))==F(163,60)>F(19,7))
check('sqrt130',130<F(23,2)**2)
check('positive_arc_seed',F(19,7)**7>F(2139,2))
seed_ratio = F(19,7)**26/(32*30000*130**2*F(23,2))
check('negative_arc_seed',seed_ratio>1)
check('negative_arc_seed_exact_ratio',seed_ratio==F(1768453418076865701195582595329481,1751478531476967407330767824000000))
check('Gaussian_seed', F(3,2)*F(7,19)**7 < F(1,512))
check('dP_decreasing',F(3,260)<F(1,18))
check('dN_decreasing',F(7,260)<F(1,5))
check('dG_decreasing',F(1,130)<F(1,18))
budget=43+65+F(65,16)+F(65,256)
check('budget',budget==F(28753,256)<113)
check('strict_margin',F(7,8)-budget/130==F(367,33280)>0)
check('coefficient_growth', F(49,25)*F(130,131)**5>1)
check('coefficient_seed_power', F(7,5)**10>28 and 28**13>10**18)
check('coefficient_seed_denominator',10**18>3*30000*4*130**2*F(23,2))

support=Path(__file__).resolve().parent
manifest=json.loads((support/'manifest.json').read_text(encoding='utf-8'))
root=support.parents[2]
for entry in manifest:
    frozen=root/entry['snapshot']
    check('frozen_hash:'+entry['source'],hashlib.sha256(frozen.read_bytes()).hexdigest()==entry['sha256'])
print(json.dumps({'all_checks_passed':True,'checks':checks,
                  'V_shift_coefficients':list(map(str,v_expected)),
                  'M2_shift_coefficients':list(map(str,m2_expected)),
                  'negative_seed_ratio':str(seed_ratio),
                  'relative_error_constant':str(budget),
                  'strict_margin':str(F(367,33280))},indent=2))
