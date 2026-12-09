"""Independent finite height checks with rational Farey brackets; stdout is the receipt."""
from fractions import Fraction as F
from math import floor
import json


def floor_power(n, a, b):
    target = n**a
    lo, hi = 0, 1
    while hi**b <= target:
        hi *= 2
    while hi - lo > 1:
        k = (lo+hi)//2
        if k**b <= target:
            lo = k
        else:
            hi = k
    return lo


def case(q0, a, b):
    # Form convergents by unimodular numerator/denominator pairs. Bound the quadratic
    # tail with two final adjacent convergents, without evaluating a quadratic root.
    old, cur = (1, 0), (0, 1)
    def advance(digit):
        nonlocal old, cur
        old, cur = cur, (digit*cur[0]+old[0], digit*cur[1]+old[1])
        assert abs(old[0]*cur[1]-cur[0]*old[1]) == 1
    while cur[1]**a < q0**b:
        advance(3)
    m = cur[1]
    advance((q0-old[1])//m)
    p, q = cur
    advance(floor_power(q,a-b,b))
    qp = cur[1]
    advance(3)
    advance(3)
    lo, hi = sorted((F(*old), F(*cur)))
    assert lo > F(3,10) and hi < F(1,3)
    assert q0-m < q <= q0
    assert min(abs(q*lo-p),abs(q*hi-p))**b * q**a > F(1,2)**b
    assert max(abs(q*lo-p),abs(q*hi-p))**b * q**a < 2**b
    # Exhaust all intervening nonconvergents, testing the sharper bound for u>=3.
    for u in range(3,q+32):
        left, right = u*lo, u*hi
        assert floor(left) == floor(right)
        d = min(left-floor(left), floor(right)+1-right)
        assert (2*d)**b * u**a > 1
    sigma=F(a,b)
    k=7*(sigma-2)/(960*(sigma-1))
    assert 16*k*(1+1/(sigma-2)) == F(7,60)
    return dict(sigma=str(sigma),q0=q0,m=m,q=q,next=qp,checked_u_through=q+31)


if __name__ == '__main__':
    # At c_i=−3/5,−5/13 independently check the exact row norm with G inverse.
    physical = F(0)
    for c in (F(-3,5), F(-5,13)):
        u, v = 2*c, -1
        physical += (u*u+2*c*u*v+v*v)/(1-c*c)
    assert physical == 1/(1-F(3,5)**2)+1/(1-F(5,13)**2)
    print(json.dumps({'cases':[case(19007,75,37),case(7351,13,5),case(26011,23,4)],
                      'physical_squared_norm_for_two_test_blocks':str(physical),
                      'arithmetic':'integer and Fraction, no quadratic-root oracle'},indent=2))
