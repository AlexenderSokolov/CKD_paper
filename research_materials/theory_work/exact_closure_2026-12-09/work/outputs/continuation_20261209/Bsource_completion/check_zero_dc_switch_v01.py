"""Exhaustive fixed-size first-site switching for a genuine zero-mean periodic label."""
from itertools import combinations
from fractions import Fraction as F
from math import prod
import json

# Same zero-DC actual two-output rotation as the theorem, here at quarter turn.
# g=4 log(257/256), making the Gaussian weights and endpoint gauges rational.
base=F(257,256)
circle=((1,0),(0,1),(-1,0),(0,-1))
def state(i):
    return circle[i%4]+circle[(i-1)%4]
def weighted_dot(v,w):
    return sum(a*b*c for a,b,c in zip((2,1,1,1),v,w))
def gauge(i):
    v=state(i)
    return base**(2*weighted_dot(v,v))
def k(i,j):
    delta=tuple(a-b for a,b in zip(state(i),state(j)))
    return base**(-2*weighted_dot(delta,delta))
def weight(S,T):
    return prod(k(i,j) for i,j in zip(S,S[1:]+(T,)))
a=base**-24
switches=cases=0
for N in range(3,12):
    for L in range(1,N):
        sets=list(combinations(range(1,N+1),L))
        W={S:weight(S,N+1) for S in sets}
        good=sum(v for S,v in W.items() if S[0]==2)
        late=sum(v for S,v in W.items() if S[0]>=3)
        back={}
        for S in W:
            if S[0]<3:
                continue
            for v in S:
                target=(2,)+tuple(u for u in S if u!=v)
                assert W[target]>=a**3*W[S]
                back[target]=back.get(target,0)+1
                switches+=1
        assert all(b<=N-L-1 for b in back.values())
        assert L*a**3*late<=(N-L-1)*good
        cases+=1

# Independent explicit uniform scale bound for 0<g<=10^-5 using
# exp(x)<=1/(1-x) and exp(-x)>=1-x. Remove sqrt(g)^(-1) only
# after pairing it with exp(6g)-1<=6g/(1-6g).
g0=F(1,100000)
sqrt10g0=F(1,100)  # sqrt(10 g0)
bound=(1-F(15,2)*g0-
       (g0+sqrt10g0/(1-F(3,2)*g0))*6/((1-18*g0)*(1-6*g0)))
assert bound>F(3,4)
print(json.dumps({'scope':'Finite exact double counts, plus an explicit rational lower bound on the asymptotic signed bracket on 0<g<=10^-5.',
                  'genuine_quarter_turn_density_cases':cases,'explicit_single_site_switches':switches,
                  'uniform_small_scale_maximum':'1/100000','signed_bracket_lower_bound':str(bound),
                  'strictly_above_three_quarters':True},indent=2))
