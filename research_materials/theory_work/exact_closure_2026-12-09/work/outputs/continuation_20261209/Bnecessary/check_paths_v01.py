"""Rational interval and finite physical checks for the two source papers."""
from fractions import Fraction as Q
from math import factorial
import json


def grid(x, denominator, upper=False):
    scaled = x * denominator
    n = -((-scaled.numerator)//scaled.denominator) if upper else scaled.numerator//scaled.denominator
    return Q(n, denominator)


def exp_minus_bounds(x):
    # e^(-x) = (e^(-x/16))^16 and 0<=x/16<=1/2.
    a, b = grid(x, 10**9)/16, grid(x, 10**9, True)/16
    def series(z, n):
        return sum((-z)**j / factorial(j) for j in range(n+1))
    return grid(series(b, 15)**16, 10**12), grid(series(a, 16)**16, 10**12, True)


def critical_bracket():
    limit = 155
    coeff = []
    x, y, z, w = 1, 0, 1, 0
    for k in range(1, limit+1):
        x, y = 3*x-4*y, 4*x+3*y
        z, w = 5*z-12*w, 12*z+5*w
        coeff.append(exp_minus_bounds(2*(2-Q(x, 5**k)-Q(z, 13**k))))
    def bound(s):
        power, h_lo, h_hi, d_lo, d_hi = Q(1), Q(0), Q(0), Q(0), Q(0)
        for k, (lo, hi) in enumerate(coeff, 1):
            power *= s
            h_lo += power*lo
            h_hi += power*hi
            d_lo += k*power*lo
            d_hi += k*power*hi
        tail = power*s/(1-s)
        h_hi += tail
        d_hi += tail*(limit+1+s/(1-s))
        return grid(h_lo,10**10),grid(h_hi,10**10,True),d_lo/h_hi,d_hi/h_lo
    outs = []
    for c, lo, hi, positive in [
        (Q(33,200),Q(83299,100000),Q(83304,100000),True),
        (Q(83,500),Q(83218,100000),Q(83223,100000),False)]:
        hl = bound(lo)
        hh = bound(hi)
        assert hl[3] < 1/c < hh[2]
        if positive:
            assert hl[0]**c.numerator > hi**c.denominator
        else:
            assert hh[1]**c.numerator < lo**c.denominator
        outs.append(dict(c=str(c),s_lower=str(lo),s_upper=str(hi),
                         H_lower=str(hl[0]),H_upper=str(hh[1]),
                         Lambda_sign=1 if positive else -1))
    return outs


def matched_row():
    # Rotate y1 to the first real axis, which preserves all norms.
    y2 = [Q(3,5), Q(4,5)]
    result = []
    for q in [Q(1,2), Q(3,5), Q(3,4)]:
        f = [y2[0]-q, y2[1]]
        residual = y2[:]
        rate = q/(1+q)
        values = []
        for layer in range(9):
            excess = sum(t*t for t in residual)-sum(t*t for t in f)
            assert excess == 2*q*(Q(3,5)-q)*rate**layer+q*q*rate**(2*layer)
            values.append(excess)
            residual = [t+rate*(z-t) for t,z in zip(f,residual)]
        result.append(dict(q=str(q),lambda_slow=str(rate),excess_at_8=str(values[-1])))
    return result


def delayed_label():
    # x_{t+1}=-x_{t-1}; (x_1,x_0)=(1,0); G=log(2) diag(2,4).
    states=[(1,0),(0,1),(-1,0),(0,-1)]*3
    for t in range(1,13):
        K=[]
        r=[]
        for i,(a,b) in enumerate(states[:t]):
            row=[Q(2)**(2*a*c+4*b*d-2*c*c-4*d*d) for c,d in states[:i]]
            K.append(row)
            r.append(-b-sum(k*v for k,v in zip(row,r)))
        transient=[-b-rr for (a,b),rr in zip(states,r)]
        flags=[]
        for layer in range(t+1):
            flags.append(transient[-1]!=0)
            transient=[sum(a*b for a,b in zip(row,transient)) for row in K]
        assert max((k+1 for k,flag in enumerate(flags) if flag), default=0)==max(0,t-2)
    return dict(s=2, prefixes=12, last_all_later_threshold=10)


if __name__ == '__main__':
    print(json.dumps(dict(critical_bracket=critical_bracket(), matched_row=matched_row(),
                          delayed_label=delayed_label()),indent=2,sort_keys=True))
