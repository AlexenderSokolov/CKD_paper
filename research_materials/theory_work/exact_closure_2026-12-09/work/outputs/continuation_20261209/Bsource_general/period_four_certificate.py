"""Exact rational enclosures for an actual signed, nonconvolution AR(2)."""
from fractions import Fraction as F
from math import isqrt
import json


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = F(lo if hi is None else hi)
        assert self.lo <= self.hi

    @staticmethod
    def convert(value):
        return value if isinstance(value, Interval) else Interval(value)

    def __add__(self, other):
        other = self.convert(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-self.convert(other))

    def __rsub__(self, other):
        return self.convert(other) - self

    def __mul__(self, other):
        other = self.convert(other)
        products = [a * b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.convert(other)
        assert other.lo * other.hi > 0
        return self * Interval(1 / other.hi, 1 / other.lo)

    def __rtruediv__(self, other):
        return self.convert(other) / self

    def sqrt(self):
        scale = 10**35
        def floor_grid(x):
            return isqrt((x.numerator * scale**2) // x.denominator)
        return Interval(F(floor_grid(self.lo), scale), F(floor_grid(self.hi) + 1, scale))

    def log(self):
        return Interval(log_rational(self.lo).lo, log_rational(self.hi).hi)


def log_unit(x):
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    terms = 38
    poly = sum(2 * z**(2*k+1) / (2*k+1) for k in range(terms))
    tail = 2 * z**(2*terms+1) / ((2*terms+1) * (1-z*z))
    return Interval(poly, poly + tail)


def log_rational(x):
    assert x > 0
    k = 0
    while x < 1:
        x *= 2
        k -= 1
    while x >= 2:
        x /= 2
        k += 1
    return log_unit(x) + k * log_unit(F(2))


def outward(x, units=10**9):
    return [str(F((x.lo * units).__floor__(), units)),
            str(F((x.hi * units).__ceil__(), units))]


def crossing(u):
    u = Interval(u)
    s = u*u
    a, d = s+u/4, s+u/16
    U, D = (s+u)/4, (1+u)/2
    da, dd = 2*u+F(1,4), 2*u+F(1,16)
    dU, dD = (2*u+1)/4, F(1,2)
    sqrt_gap = ((a-d)*(a-d)+4*U*D).sqrt()
    b = (a+d+sqrt_gap)/2
    db = (da+dd+(2*(a-d)*(da-dd)+4*(dU*D+U*dD))/(2*sqrt_gap))/2
    m = u*db/(2*b)+s/(1-s)
    c = 1/(4*m)
    entropy = c*(b/(1-s)).log()-s.log()/4
    return c, entropy


def main():
    states = [(1,0),(0,1),(-1,0),(0,-1)]
    q = [[F(2)**(x*u+2*y*v-u*u-2*v*v) for u,v in states] for x,y in states]
    assert all(q[i][j] == q[(i+2)%4][(j+2)%4] for i in range(4) for j in range(4))
    assert [q[(j+1)%4][j] for j in range(4)] == [F(1,2), F(1,4)]*2
    ys = [-y for _,y in states]
    assert ys == [0,-1,0,1]
    # Direct triangular physical residual versus the exact g(L) polynomial.
    n = 15
    targets = [F(ys[t%4]) for t in range(n)]
    def H(x):
        return [sum(q[t%4][s%4]*x[s] for s in range(t)) for t in range(n)]
    fixed = []
    for t in range(n):
        fixed.append(targets[t]-sum(q[t%4][s%4]*fixed[s] for s in range(t)))
    transient = [x-y for x,y in zip(targets,fixed)]
    residual = targets.copy()
    for layer in range(n+1):
        assert residual == [v+(-1)**layer*u for v,u in zip(fixed,transient)]
        residual = [x-u for x,u in zip(targets,H(residual))]
        transient = H(transient)
    result = []
    for index,u in enumerate([F(13162,100000),F(13164,100000)]):
        c, entropy = crossing(u)
        assert F(604,1000) < c.lo <= c.hi < F(605,1000)
        assert entropy.hi < 0 if index == 0 else entropy.lo > 0
        result.append({"u":str(u),"c_enclosure":outward(c),"entropy_enclosure":outward(entropy)})
    print(json.dumps({"q":[[str(z) for z in row] for row in q],"labels":ys,
                      "physical_recurrence_prefix":n,"trials":result,
                      "critical_slope_open_interval":["0.604","0.605"]},indent=2))


if __name__ == "__main__":
    main()
