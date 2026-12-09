"""Outward integer intervals on a binary grid, including all transcendental inputs."""
from fractions import Fraction
from math import factorial
from functools import lru_cache

S = 1 << 200
F = 1 << 61


def ceildiv(a, b):
    return -((-a) // b)


def box(v):
    v = Fraction(v) * S
    return v.numerator // v.denominator, ceildiv(v.numerator, v.denominator)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def neg(a):
    return -a[1], -a[0]


def mul(a, b):
    ends = [x * y for x in a for y in b]
    return min(ends) // S, ceildiv(max(ends), S)


def ratio(a, b):
    assert b[0] > 0 or b[1] < 0
    corners = [Fraction(x, y) for x in a for y in b]
    return box(min(corners))[0], box(max(corners))[1]


def scale(a, k, d=1):
    a = (a[0] * k, a[1] * k) if k >= 0 else (a[1] * k, a[0] * k)
    return a[0] // d, ceildiv(a[1], d)


def atan_unit(d):
    # Alternating-series endpoints.
    v = sum(Fraction((-1)**k, (2*k+1)*d**(2*k+1)) for k in range(110))
    nxt = Fraction(1, 221*d**221)
    return box(v)[0], box(v+nxt)[1]


PI = add(scale(atan_unit(5), 16), scale(atan_unit(239), -4))
lo, hi = S, 2*S
while hi-lo > 1:
    m = (lo+hi)//2
    if m**3 <= 2*S**3:
        lo = m
    else:
        hi = m
RHO = (lo, hi)
assert lo**3 < 2*S**3 < hi**3

# Taylor derivatives for sine/cosine are bounded by 1 on the real axis.
assert Fraction(7)**91 / factorial(91) < Fraction(1, S)
# exp(6)<3^6 follows from e<3.
assert 3**6 * Fraction(6)**91 / factorial(91) < Fraction(1, S)


def function(x, kind):
    if kind == 'exp':
        assert max(abs(v) for v in x) <= 6*S
        term = total = box(1)
        for k in range(1,91):
            term = scale(mul(term, x), 1, k)
            total = add(total, term)
    else:
        assert max(abs(v) for v in x) <= 7*S
        if kind == 'cos':
            term = total = box(1)
            start = 2
        else:
            term = total = x
            start = 3
        sq = neg(mul(x, x))
        for k in range(start, 91, 2):
            term = scale(mul(term,sq), 1,k*(k-1))
            total = add(total,term)
    return total[0]-1,total[1]+1


@lru_cache(None)
def sin_turn(i, n):
    # i/n turns; exact zero and quadrant symmetry avoid a divided zero.
    i %= n
    if i == 0 or 2*i == n:
        return (0,0)
    if 2*i > n:
        return neg(sin_turn(n-i,n))
    return function(scale(PI,2*i,n),'sin')


@lru_cache(None)
def cos_turn(i, n):
    return sin_turn((4*(i%n)+n)%(4*n),4*n)


def floor_center(a):
    v = a[0]*F//S
    assert (a[1]*F-v*S) <= 2*S
    return v


def arrays(n,c):
    # C odd: D_{(C-1)/2}(2 pi t)/C = sin(C pi t)/(C sin(pi t)).
    interp = []
    for i in range(n):
        for j in range(c):
            k = (i*c-j*n)%(n*c)
            if not k:
                value = box(1)
            else:
                value = ratio(sin_turn((c*k)%(2*n*c),2*n*c),
                              scale(sin_turn(k,2*n*c),c))
            interp.append(floor_center(value))
    factors = []
    for coeff in (Fraction(2), Fraction(1,2), Fraction(1,4)):
        for j in range(c):
            arg = scale(add(cos_turn(j,c),box(-1)),coeff.numerator,coeff.denominator)
            factors.append(min(F,floor_center(function(arg,'exp'))))
    e4 = function(box(-4),'exp')
    weights1 = [function(neg(cos_turn(i,n)),'exp') for i in range(n)]
    weights2 = [function(scale(cos_turn(i,n),-1,2),'exp') for i in range(n)]
    weight = [floor_center(mul(e4,mul(weights1[(i-j)%n],weights2[(i+j)%n])))
              for i in range(n) for j in range(n)]
    phase = mul(scale(PI,2),add(RHO,box(-1)))
    cp,sp = function(phase,'cos'),function(phase,'sin')
    label = [floor_center(add(mul(cp,cos_turn(i,n)),neg(mul(sp,sin_turn(i,n)))))
             for i in range(n)]
    balance_scale = function(box(Fraction(11,2)),'exp')
    return interp,factors,weight,label,balance_scale
