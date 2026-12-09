"""Exact finite saddle and return-grid identities. Asymptotics are analytic."""
import json
from fractions import Fraction as F
from math import comb, gcd


def floor(x):
    return x.numerator//x.denominator


def grid_distance(x):
    f = x-floor(x)
    return min(f,1-f)


# On the actual constant AR(2) trajectory x[t+1]=x[t-1]=1, G=I,
# the positive endpoint polynomial is (1+x)^(T-1) exactly.
slope=F(3,7)
norms=[]
for T in range(15,85):
    N=T-1
    L=floor(slope*T)
    opt=F(L,N-L)
    coeffs=[comb(N,j)*opt**j for j in range(N+1)]
    total=sum(coeffs)
    mean=sum(j*w for j,w in enumerate(coeffs))/total
    var=sum((j-mean)**2*w for j,w in enumerate(coeffs))/total
    assert total==(1+opt)**N
    assert mean==L
    assert var==F(L*(N-L),N)
    # Positive D_T squared, multiplied by 2*pi, is exactly rational.
    norms.append(total**2/(opt**(2*L)*var))
ratios=[max(a/b,b/a) for a,b in zip(norms,norms[1:])]
assert max(ratios)<9
# Return-grid discrepancy for the 1-Lipschitz function ||t|| on R/Z,
# whose circle integral is 1/4, with generic rational small perturbations.
grid_cases=0
for q in [3,7,11,23,41]:
    for a in range(1,q):
        assert gcd(a,q)==1
        for shift in [F(0),F(3,17),F(1,2),F(26,31)]:
            for epsilon in [F(2,3*q*q),F(-3,5*q*q)]:
                gamma=F(a,q)+epsilon
                sums=[sum(grid_distance(shift+j*alpha) for j in range(q))
                      for alpha in [gamma,F(a,q)]]
                assert abs(sums[0]-sums[1])<=q*q*abs(epsilon)
                assert abs(sums[1]-q*F(1,4))<=1
                assert abs(sums[0]-q*F(1,4))<=2
                grid_cases+=1
print(json.dumps({'scope':'Finite rational optimizer checks on a true constant orbit and exact checks of the return-grid lemma. No finite check proves (2).',
                  'exact_optimizer_slots':len(norms),'neighbor_saddle_squared_ratio_checks':len(ratios),
                  'max_symmetric_ratio_upper_integer':9,'exact_circle_return_cases':grid_cases},indent=2))
