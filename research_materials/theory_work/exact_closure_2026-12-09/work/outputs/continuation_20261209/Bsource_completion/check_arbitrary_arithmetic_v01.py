"""Exact two-start identity and mandatory-endpoint coefficient ratios."""
from fractions import Fraction as F
from itertools import combinations
from math import comb,prod
import json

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
def q(i,j):
    return gauge(i)*edge(i,j)/gauge(j)
def residual(start,t,L):
    ys=[circle[(j+1)%4] for j in range(start,t+1)]
    r=list(ys)
    for _ in range(L):
        r=[tuple(ys[i][a]-sum(q(start+i,start+j)*r[j][a] for j in range(i)) for a in (0,1))
           for i in range(len(r))]
    return r[-1]

a=base**-24
pair_checks=toggle_checks=positive_lower=0
for N in range(3,12):
    T=N+1
    for v in range(4):
        # Index v corresponds to the reference start, terminal at v+N.
        weights=[]
        for j in range(N):
            c=F(0)
            for selected in combinations(range(v+1,v+N),j):
                full=(v,)+selected+(v+N,)
                c+=prod(edge(i,l) for i,l in zip(full,full[1:]))
            weights.append(c)
            assert c>=a**(j+1)*comb(N-1,j)
            if j:
                assert weights[j-1]*(N-j)<=a**-2*j*c
                toggle_checks+=1
        for L in range(1,min(4,N)+1):
            j=L-1
            coeff=sum((-1)**(j-s)*weights[s] for s in range(j+1))
            r=residual(v,v+N,L)
            rshort=residual(v+1,v+N,L)
            assert tuple((-1)**L*(u-w)/gauge(v+N) for u,w in zip(r,rshort))==tuple(
                coeff*coord/gauge(v) for coord in circle[(v+1)%4])
            pair_checks+=1
            if a**-2*F(j,N-j)<=F(1,3):
                assert coeff>=a**L*comb(N-1,j)/2
                positive_lower+=1

print(json.dumps({'scope':'Exact checks of the two-start transfer, endpoint insertion ratios and lower-coefficient comparison, on a real anisotropic zero-DC AR(2). No finite check proves the analytic strip or almost-everywhere limit.',
                  'true_quarter_turn_two_start_checks':pair_checks,'adjacent_positive_coefficient_ratios':toggle_checks,
                  'certified_geometric_lower_bounds':positive_lower,
                  'metric':'4 log(1001/1000) diag(2,1,1,1)'},indent=2))
