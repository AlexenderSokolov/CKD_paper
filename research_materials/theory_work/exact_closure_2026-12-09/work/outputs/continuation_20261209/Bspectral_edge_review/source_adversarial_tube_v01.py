"""Independent divisor enclosure, by grouping Fourier monomials by source plane."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial
import json

S = 10**10
R = F(17, 8)
CUTOFF = (13, 7, 6)
DEPTH = 14


@lru_cache(None)
def bessel(a, n):
    # Direct sum of factorial fractions, majorize all omitted ratios by 1/2.
    n = abs(n)
    z = F(a, 2)
    assert z*z / ((DEPTH+2)*(n+DEPTH+2)) < F(1, 2)
    term = lambda j: z**(n+2*j) / (factorial(j)*factorial(n+j))
    lower = sum(term(j) for j in range(DEPTH+1))
    return lower, lower+2*term(DEPTH+1)


def exponential_upper(z):
    # Bound exp(z/8) by a short geometric remainder, then raise to the 8th power.
    w = z / 8
    assert 0 <= w < 1
    return (sum(w**j/factorial(j) for j in range(23)) + 2*w**23/factorial(23))**8


def source_plane(own):
    # Each monomial has exactly one source angle. The three factors are
    # cos(query_own-source), cos(query_other-source), cos(query_other+source).
    groups = []
    for lim, amp in zip(CUTOFF, (F(2), F(1, 2), F(1, 4))):
        groups.append([(k,bessel(amp,k)[0]) for k in range(-lim, lim+1)])
    result = []
    for (i,a),(j,b),(l,c) in product(*groups):
        u,v = (i,j+l) if own == 1 else (j+l,i)
        h = -i-j+l
        magnitude = S*R**(v-u)*a*b*c
        tick = magnitude.numerator // magnitude.denominator
        if tick:
            result.append((h,u,v,tick))
    return result


def weight_source(r,s):
    if (r+s)%2:
        return 0
    u, v = (r-s)//2, (r+s)//2
    l1,h1 = bessel(F(1), u)
    l2,h2 = bessel(F(1, 2), v)
    w = (S*l1*l2)//1
    assert h1*h2-F(w,S) < F(2,S)
    return -w if (u+v)%2 else w


def ticks(x):
    return x.numerator * 10**8 // x.denominator


def main():
    first, second = source_plane(1), source_plane(2)
    positive1 = F(sum(k[3] for k in first), S)
    positive2 = F(sum(k[3] for k in second), S)
    height = max(max(abs(row[0]) for row in half) for half in (first, second))
    weights = {r:{s:weight_source(-r,-s) for s in range(-height,height+1)}
               for r in range(-height,height+1)}
    accum = defaultdict(int)
    # Pre-group second source plane by its source harmonic. Distinct from a
    # query-plane contraction; the two harmonics now index the physical B weight.
    by_source = defaultdict(list)
    for s,u,v,k in second:
        by_source[s].append((u,v,k))
    for r,i,j,a in first:
        for s,entries in by_source.items():
            w = a*weights[r][s]
            if w:
                for u,v,b in entries:
                    accum[i+u,j+v] += w*b
    center = F(accum.pop((0,0)), S**3)
    off = F(sum(map(abs,accum.values())), S**3)
    true_kernel_mass = exponential_upper(F(11,4)*(R+1/R)) # two groups together
    err_g = exponential_upper(F(3,2))*(true_kernel_mass-positive1*positive2)
    err_b = F(2, S)*positive1*positive2
    lower = center-off-err_g-err_b
    assert lower > F(1,2)
    print(json.dumps({
        'scope':'Independent rational lower bound for Re(e^4 d) on the correlated boundary.',
        'grouping':'One source plane per Laurent product; direct convolution in both query indices.',
        'scale':S,'radius':str(R),'mode_limits':list(CUTOFF),'power_series_inclusive_depth':DEPTH,
        'counts_by_source_plane':[len(first),len(second)],'source_index_bound':height,
        'center_lower_1e8':ticks(center),'off_mode_upper_1e8':-ticks(-off),
        'kernel_tail_upper_1e8':-ticks(-err_g),'source_weight_error_upper_1e8':-ticks(-err_b),
        'real_part_lower_1e8':ticks(lower),'zero_free_test':'PASS'
    },indent=2))


if __name__ == '__main__':
    main()
