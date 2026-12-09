"""Finite exact tests on the signed two-output AR(2) transfer; no floating point."""
import json
from fractions import Fraction as F
from itertools import combinations
from math import prod

base=F(1001,1000)
circle=((1,0),(0,1),(-1,0),(0,-1))
def state(i):
    return circle[i%4]+circle[(i-1)%4]
def energy(v):
    return sum(c*x*x for c,x in zip((2,1,1,1),v))
def gauge(i):
    return base**(2*energy(state(i)))
def edge(i,j):
    return base**(-2*energy([u-v for u,v in zip(state(i),state(j))]))
def output(i):
    return circle[(i+1)%4]
def gaussian(S,T):
    return prod(edge(i,j) for i,j in zip(S,S[1:]+(T,)))
def vecsum(rows):
    return tuple(sum(col) for col in zip(*rows))
def scaled(a,v):
    return tuple(a*x for x in v)
def add(a,b):
    return (a[0]+b[0],a[1]+b[1])
def norm_mark(i):
    return scaled(1/gauge(i),output(i))

identities=subsets=backward_tests=0
for T in range(2,13):
    N=T-1
    unsigned=[]
    marked=[]
    for degree in range(N+1):
        sets=list(combinations(range(1,T),degree))
        coeffs=[gaussian(S,T) for S in sets]
        unsigned.append(sum(coeffs))
        marked.append(vecsum([scaled(v,norm_mark(S[0] if S else T)) for S,v in zip(sets,coeffs)]))
        subsets+=len(sets)
    physical=[output(i) for i in range(1,T+1)]
    simple=[(0,0)]*T
    for L in range(N+1):
        if L:
            simple=[(0,0)]+[vecsum([scaled(edge(t+1,j+1)*gauge(t+1)/gauge(j+1),physical[j])
                                       for j in range(t)]) for t in range(1,T)]
            physical=[add(output(i+1),scaled(-1,simple[i])) for i in range(T)]
        coeff=vecsum([scaled((-1)**(L-j),marked[j]) for j in range(L+1)])
        assert scaled(gauge(T),coeff)==scaled((-1)**L,physical[-1])
        identities+=1
    for x in [F(1,13),F(2,7),F(3,4)]:
        # Backwards normalized (possibly repeated phase) probability mass on four points.
        mu=[F(i==T%4) for i in range(4)]
        product=F(1)
        for j in range(N,0,-1):
            m=sum(mu[d]*edge(d,j) for d in range(4))
            factor=1+x*m
            mu=[(v+(x*m if d==j%4 else 0))/factor for d,v in enumerate(mu)]
            product*=factor
            assert sum(mu)==1 and min(mu)>=0
        px=sum(c*x**d for d,c in enumerate(unsigned))
        marked_px=vecsum([scaled(x**d,term) for d,term in enumerate(marked)])
        assert product==px
        assert vecsum([scaled(mu[i]*px,norm_mark(i)) for i in range(4)])==marked_px
        backward_tests+=1
# Check local unmarked cardinality ratios on an occupied-flank block with
# arbitrary outside selected atoms; untouched exterior edges factor away.
guard_cases=0
for left in range(1,5):
    for right in range(left+2,left+7):
        for x in [F(1,7),F(3,11),F(1,2)]:
            sites=range(left+1,right)
            masses=[]
            for j in range(len(sites)+1):
                masses.append(sum(x**j*gaussian((left,)+s,right) for s in combinations(sites,j)))
            a=base**-24
            assert masses[0]/sum(masses)>=(1+x/a)**(-len(sites))
            assert masses[1]/masses[0]>=len(sites)*a*a*x
            guard_cases+=1
print(json.dumps({'scope':'Finite identities only. The irrational all-slot asymptotic follows from the manuscript.',
                  'physical_system':'zero-DC rotating pair, quarter turn, g=4 log(1001/1000), G=g diag(2,1,1,1)',
                  'enumerated_signed_chain_subsets':subsets,'original_residual_coefficient_checks':identities,
                  'backward_functional_checks':backward_tests,'guard_conditional_probability_tests':guard_cases},indent=2))
