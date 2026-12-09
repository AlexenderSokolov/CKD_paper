"""Exact finite sanity checks; the infinite-parameter proof is the manuscript."""
from fractions import Fraction as F
from math import isqrt
import json
from pathlib import Path


def rootfloor(x, n):
    lo, hi = 0, 1 << ((x.bit_length() + n - 1)//n)
    while lo + 1 < hi:
        mid = (lo+hi)//2
        if mid**n <= x:
            lo = mid
        else:
            hi = mid
    return lo


def construct(q0, sigma):
    num, den = sigma.numerator, sigma.denominator
    quotients = []
    p0, p1, qprev, qlast = 1, 0, 0, 1
    pairs = []
    while qlast**num < q0**den:
        quotients.append(3)
        p0, p1, qprev, qlast = p1, 3*p1+p0, qlast, 3*qlast+qprev
        pairs.append((qprev, qlast))
    m, mm = qlast, qprev
    a = (q0-mm)//m
    assert a >= 3
    p0, p1, qprev, qlast = p1, a*p1+p0, qlast, a*qlast+qprev
    quotients.append(a)
    pairs.append((qprev, qlast))
    q, p = qlast, p1
    large = rootfloor(q**(num-den), den)
    p0, p1, qprev, qlast = p1, large*p1+p0, qlast, large*qlast+qprev
    quotients.append(large)
    pairs.append((qprev, qlast))
    scale = 10**120
    sq = isqrt(13*scale**2)
    tlo, thi = F(3*scale+sq,2*scale), F(3*scale+sq+1,2*scale)
    ends = [(p1*t+p0)/(qlast*t+qprev) for t in (tlo, thi)]
    lo, hi = min(ends), max(ends)
    assert F(3,10)<lo<=hi<F(1,3)
    errors = [q*lo-p, q*hi-p]
    assert errors[0]*errors[1]>0
    elo, ehi = sorted(abs(x) for x in errors)
    assert elo**den*q**num>F(1,2)**den
    assert ehi**den*q**num<2**den
    for s, sp in pairs:
        if s>=3:
            assert (sp+s)**den <= 2**den*s**num
    assert q0-m<q<=q0
    assert m**num>=q0**den
    assert m**num<4**num*q0**den
    k=7*(sigma-2)/(960*(sigma-1))
    assert 2*k<F(3,10)
    assert 16*k*(1+1/(sigma-2))==F(7,60)
    return dict(sigma=str(sigma),q0=q0,m=m,q=q,next_denominator=qlast,
                kappa_max=str(k),resonance_normalized_bounds=["1/2","2"],
                all_exact_checks=True)


def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def transpose(a):
    return list(map(list,zip(*a)))


def metric_checks():
    for c in [F(0),F(-1,4),F(-1,2),F(-3,4),F(-4,5)]:
        g=[[F(1),-c],[-c,F(1)]]
        companion=[[2*c,F(-1)],[F(1),F(0)]]
        assert mm(mm(transpose(companion),g),companion)==g
        assert 1-c*c>0
    return dict(exact_conservation_checks=5,passed=True)


if __name__ == '__main__':
    result={"notice":"Finite exact checks do not establish the asymptotic theorem.",
            "cases":[construct(q,s) for s in [F(9,4),F(5,2),F(3),F(7,2),F(4),F(8)]
                     for q in [10**6,10**10,10**18]],
            "metric":metric_checks(),"uses_floating_point":False}
    text=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
    Path(__file__).with_suffix('.json').write_text(text)
    print(text)
