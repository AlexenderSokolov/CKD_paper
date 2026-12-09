"""Independent exact tests of sparse-cutoff source expansion and filtering.

Polynomials are reconstructed by interpolation in each orbit residue, without
using a cohomological inverse or the author's coefficient recursion.
"""
from fractions import Fraction as F
from math import comb
from collections import Counter, defaultdict
from functools import lru_cache
import json


z = [(1, 0)]
for _ in range(6):
    x, old = z[-1]
    z.append((x - old, x))
assert z.pop() == z[0]
p = len(z)
y = [F(x - old) for x, old in z]


def bil(u, v):
    return 3*u[0]*v[0] + u[0]*v[1] + u[1]*v[0] + 2*u[1]*v[1]


kernel = [[F(2) ** (bil(u, v) - bil(v, v)) for v in z] for u in z]
rho = [F(2) ** (-bil(v, v)) / p for v in z]
dagger = [p * r * value for r, value in zip(rho, y)]
# Twice the cosine and 2/sqrt(3) times the sine on sixth roots.
cos2 = (2, 1, -1, -2, -1, 1)
sin2 = (0, 1, 1, 0, -1, -1)


def retained(values):
    # Fourier projection to DC and the conjugate ±1 pair.
    return [sum((1 + cos2[(j-s) % p]) * values[s] for s in range(p)) / p
            for j in range(p)]


def interpolated_binom(query, degree, slots):
    """B_n(1+x) Newton coefficients of one degree-d polynomial."""
    nodes = [query+p*j for j in range(degree+1)]
    vals = []
    for x in range(degree+1):
        total = F(0)
        for k, a in enumerate(nodes):
            basis = F(1)
            for b in nodes:
                if b != a:
                    basis *= F(x-b, a-b)
            total += slots[k] * basis
        vals.append(total)
    out = []
    while vals:
        out.append(vals[0])
        vals = [b-a for a, b in zip(vals, vals[1:])]
    return out


def evolve(terms, length):
    degree = len(terms)
    result = [[F(0)] * p for _ in range(degree+1)]
    omitted = [F(0)] * length
    for i in range(p):
        full = [[kernel[i][j] * f[j] for j in range(p)] for f in terms]
        low = [retained(v) for v in full]
        vals = []
        for k in range(degree+1):
            x = i + p*k
            vals.append(sum(comb(s,n) * v[s % p]
                            for n,v in enumerate(low) for s in range(x)))
        coeff = interpolated_binom(i, degree, vals)
        for n, a in enumerate(coeff):
            result[n][i] = a
        for x in range(i, length, p):
            omitted[x] = sum(comb(s,n) * (full[n][s % p] - low[n][s % p])
                             for n in range(degree) for s in range(x))
    return result, omitted


length = 39
terms = [y]
runtime = [y[x % p] for x in range(length)]
defect = [F(0)] * length
haar_top = y
acc_physical = [F(0)] * length
acc_rep = [F(0)] * length
acc_def = [F(0)] * length
rayleigh = None
coverage = Counter()
for k in range(8):
    polynomial = [sum(comb(x,n) * f[x % p] for n, f in enumerate(terms))
                  for x in range(length)]
    assert terms[-1] == haar_top
    coverage["independent_leading_coefficient_coordinates"] += p
    moment = sum(r * f * g for r,f,g in zip(rho,y,haar_top))
    if k == 0:
        base = moment
        assert base > 0
    if k == 1:
        rayleigh = moment / base
        assert rayleigh > 0
    if k:
        assert moment >= base * rayleigh ** k
        coverage["true_label_moment_lower_checks"] += 1
    for x in range(length):
        assert polynomial[x] + defect[x] == runtime[x]
        acc_physical[x] += (-1)**k * runtime[x]
        acc_rep[x] += (-1)**k * polynomial[x]
        acc_def[x] += (-1)**k * defect[x]
        assert dagger[x % p] * acc_physical[x] == dagger[x % p] * (acc_rep[x] + acc_def[x])
        coverage["raw_and_signed_slot_checks"] += 2
    def apply_h(v):
        return [sum(kernel[x % p][j % p]*v[j] for j in range(x)) for x in range(length)]
    terms, missed = evolve(terms, length)
    coverage["nonzero_omitted_slot_contributions"] += sum(bool(x) for x in missed)
    defect = [a + b for a,b in zip(apply_h(defect), missed)]
    runtime = apply_h(runtime)
    haar_top = [sum(kernel[i][j]*haar_top[j] for j in range(p))/p for i in range(p)]
assert coverage["nonzero_omitted_slot_contributions"] > 0
# Independently count positive integer weights in the signed-shift/box filter.
for order in range(1,6):
    for s in (3,4,5):
        for m in (1,2):
            boxes = (m+1)*order
            mass = Counter({0:1})
            for _ in range(boxes):
                nxt = Counter()
                for offset,weight in mass.items():
                    for j in range(s):
                        nxt[offset+j] += weight
                mass = nxt
            filt = defaultdict(int)
            for k in range(order+1):
                a = (-1)**(order-k) * comb(order,k)
                for offset,weight in mass.items():
                    filt[k*s+offset] += a*weight
            norm = s**boxes
            assert sum(abs(w) for w in filt.values()) <= 2**order * norm
            x0 = 13
            ymax = x0 + max(filt)
            for n in range(order+1):
                plain = F(sum(w*comb(x0+x,n) for x,w in filt.items()),norm)
                assert plain == (s**order if n==order else 0)
                re = F(sum(w*comb(x0+x,n)*cos2[(x0+x)%p] for x,w in filt.items()),2*norm)
                im = F(sum(w*comb(x0+x,n)*sin2[(x0+x)%p] for x,w in filt.items()),2*norm)
                bound = 2**order * comb(ymax,n)*F(2,s)**(m*order)
                assert re*re + 3*im*im <= bound*bound
                coverage["paired_constant_and_nonconstant_box_checks"] += 2

def dist_bound(lo, hi):
    assert lo <= hi
    floor_lo = lo.numerator//lo.denominator
    if floor_lo+1 <= hi or lo==floor_lo:
        return F(0)
    return min(lo-floor_lo,floor_lo+1-hi)

# Use whole CF cylinders with consecutive convergents at their exact endpoints
# p alpha in [a_j/q_j,(a_j+a_{j-1})/(q_j+q_{j-1})] (or reversed).
# Every infinite continued-fraction extension belongs to their interiors.
prev, cur = (1,0), (0,1)
for a in (2,3,1,7,11):
    prev,cur = cur,(a*cur[0]+prev[0], a*cur[1]+prev[1])
    u,d = cur
    u0,d0 = prev
    left,right = sorted((F(u,d),F(u+u0,d+d0)))
    for torsion,step in ((2,1),(5,2),(6,5)):
        for h in range(1,d):
            for ell in range(torsion):
                l = (h*left+ell*step)/torsion
                r = (h*right+ell*step)/torsion
                assert dist_bound(l,r) >= F(1,torsion*(d+d0))
                coverage["mixed_character_divisor_interval_bounds"] += 1
        for ell in range(1,torsion):
            val = F(ell*step,torsion)
            assert dist_bound(val,val) >= F(1,torsion)
            coverage["pure_torsion_bounds"] += 1

for tau in (F(0),F(1),F(2),F(13,3)):
    endpoint = 1/(tau+2)
    for proportion in (F(1,10), F(9,10), F(999,1000)):
        beta = endpoint*proportion
        exponent = (tau/(1-2*beta) + 1/beta) / 2
        delta = 1-2*beta-tau/exponent
        m = int((tau/exponent+beta)/delta)+1
        assert exponent*beta<1 and delta>0 and tau/exponent+beta-m*delta<0
        coverage["simultaneous_power_exponents"] += 1
print(json.dumps({"physical_ar2":"x[t+1]=x[t]-x[t-1], G=log(2)*((3,1),(1,2)), initial (1,0)",
                  "verdict":"PASS", "counts":dict(sorted(coverage.items()))}, indent=2))
