#!/usr/bin/env python3
"""Independent finite equation checks by /root/review05_equations.

This file does not import any author checker. No asymptotic, all-height, or
all-phase theorem is inferred from these finite identities.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb
import json


def pow2(n):
    return F(2**n) if n >= 0 else F(1, 2**(-n))


interval = F(5, 12) - F(3, 10)
half = F(93, 240) - F(79, 240)
R = 16 / F(1, 2)**4
c = min(F(3, 10), half/(4*R), F(1, 8)/R**14)
assert interval == 2*half and c == F(1, 2**115)
assert (c**4/F(2916))/F(1, 2**472) == F(1024, 729)

# A primitive/unreduced triple comparison, using the square of the
# equal-weight normalized error so that every operation is rational.
primitive_scaling_checks = 0
theta, x = F(7, 23), F(5, 17)
q, p, r = 3, 1, 1
base = q * max((q*theta-p)**2, (q*x-r)**2)
for d in (2, 3, 7):
    unreduced = d*q * max((d*q*theta-d*p)**2, (d*q*x-d*r)**2)
    assert unreduced == d**3*base and unreduced > base
    primitive_scaling_checks += 1

# Original one-layer strict-past matched-row prediction on a larger finite
# prefix. Q is obtained from the integer adjacent-state dot products.
first_hit_checks = 0
TMAX = 160
labels = [F((-1)**t) for t in range(1, TMAX+1)]
states = [(int((-1)**(t-1)), int((-1)**t)) for t in range(1, TMAX+1)]
rows = []
for t in range(TMAX):
    row = []
    for s in range(t+1):
        dot = sum(a*b for a, b in zip(states[t], states[s]))
        assert (dot-2) % 4 == 0
        row.append(pow2((dot-2)//4))
    rows.append([q/sum(row) for q in row])
    r1 = labels[t] - sum(rows[t][s]*labels[s] for s in range(t))
    T = t+1
    claimed = F(2, 3)+F(4, 3*T) if T % 2 == 0 else F(2*(T+1), 3*T+1)
    assert abs(r1) == claimed and claimed > F(2, 3)
    assert (claimed <= F(3, 4)) == (T >= (16 if T % 2 == 0 else 5))
    first_hit_checks += 3

# Independent direct enumeration of chronological subsets for the true
# constant-energy AR(2) x_(t+1)=R_(pi/2) x_(t-1). These are original labels,
# so the constant Gaussian gauge cancels before the comparison.
def rotate(a):
    return (-a[1], a[0])


xs = [(1, 0), (-1, 0)]
for t in range(1, 10):
    xs.append(rotate(xs[t-1]))
zs = [None] + [xs[t]+xs[t-1] for t in range(1, 10)]
ys = [None] + [tuple(F(a) for a in xs[t+1]) for t in range(1, 10)]


def qsrc(t, s):
    return pow2(2*sum(a*b for a, b in zip(zs[t], zs[s]))-4)


subset_checks = 0
for T in range(1, 9):
    poly = [list(ys[T])] + [[F(0), F(0)] for _ in range(T-1)]
    for degree in range(1, T):
        for subset in combinations(range(1, T), degree):
            weight = qsrc(T, subset[-1])
            for j in range(1, degree):
                weight *= qsrc(subset[j], subset[j-1])
            for coordinate in range(2):
                poly[degree][coordinate] += weight*ys[subset[0]][coordinate]
    residual = [list(ys[t]) for t in range(1, T+1)]
    for L in range(T+3):
        for coordinate in range(2):
            enumerated = sum((-1)**j*poly[j][coordinate] for j in range(min(L,T-1)+1))
            assert enumerated == residual[T-1][coordinate]
            subset_checks += 1
        residual = [[ys[t][d] - sum(qsrc(t,s)*residual[s-1][d] for s in range(1,t))
                     for d in range(2)] for t in range(1,T+1)]

# Independent finite-series check: forward differences equal the (L+k)-th
# coefficient of (1-w)^k R without the extra (-1)^k in the original v01.
sequence = [F((-1)**n*(n*n+3), n+1) for n in range(24)]
difference_checks = 0
for k in range(1, 6):
    differences = sequence[:]
    for _ in range(k):
        differences = [b-a for a,b in zip(differences, differences[1:])]
    for L in range(15):
        coefficient = sum((-1)**r*comb(k,r)*sequence[L+k-r] for r in range(k+1))
        assert coefficient == differences[L]
        difference_checks += 1
assert differences[0] != 0

# Exact rational check of the boundary Jacobian through w'/w. For p=-1/2+iv,
# p(1+p)=-(v^2+1/4); hence d(arg w)/dv=-1/(v^2+1/4).
jacobian_checks = 0
for v in (F(0),F(1,7),F(-2),F(17)):
    real_product = -F(1,4)-v*v
    imag_product = -v/2+v/2
    assert imag_product == 0
    assert 1/real_product == -1/(v*v+F(1,4))
    jacobian_checks += 1

print(json.dumps({
    'reviewer': '/root/review05_equations',
    'status': 'PASS_INDEPENDENT_FINITE_IDENTITIES_ONLY',
    'arithmetic': 'fractions.Fraction; exhaustive finite subset enumeration',
    'An_constant': '2^-115',
    'dual_margin_ratio': '1024/729',
    'primitive_scaling_checks': primitive_scaling_checks,
    'first_hit_prefix_max': TMAX,
    'first_hit_checks': first_hit_checks,
    'source_subset_max_prefix': 8,
    'source_subset_coordinate_checks': subset_checks,
    'forward_difference_checks': difference_checks,
    'boundary_jacobian_checks': jacobian_checks,
    'limitations': 'Finite algebra only. No finite test certifies Diophantine bounds, asymptotic rates, arbitrary phases, transfer limits, or infinite tails.'
}, indent=2)+'\n', end='')
