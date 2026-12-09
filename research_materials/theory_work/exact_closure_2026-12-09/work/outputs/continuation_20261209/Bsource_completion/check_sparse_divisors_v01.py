"""Finite exact checks of the truncated-orbit identities on a genuine AR(2)."""
from fractions import Fraction as F
from itertools import product
from math import comb
import json

# AR(2) x[t+1]=-x[t-1], initial x1=1,x0=0,G=diag(2log2,4log2).
states = ((1,0),(0,1),(-1,0),(0,-1))
y = tuple(F(-v) for _,v in states)


def row(t, j):
    a,b = states[t%4]
    u,v = states[j%4]
    return F(2)**(2*a*u + 4*b*v-2*u*u-4*v*v)


def bh(n, z):
    return comb(z,n) if z >= n else 0


def decomposition(c):
    mean = sum(c)/4
    high = [(c[j]+c[(j+2)%4])/2-mean for j in range(4)]
    low = [c[j]-high[j]-mean for j in range(4)]
    return mean,low,high


def inverse(low):
    # Solve g(j+1)-g(j)=low(j) by direct prefix sums and zero-mean normalization.
    vals=[F(0)]
    for v in low[:-1]:
        vals.append(vals[-1]+v)
    avg=sum(vals)/4
    out=[z-avg for z in vals]
    assert all(out[(j+1)%4]-out[j]==low[j] for j in range(4))
    return out


slots=27
expansion=[y]
errors=[F(0)]*slots
actual=[y[t%4] for t in range(slots)]
identities = 0
high_count=0
for k in range(7):
    rep = [sum(bh(n,t)*coef[t%4] for n,coef in enumerate(expansion)) for t in range(slots)]
    assert all(rep[j]+errors[j]==actual[j] for j in range(slots))
    identities+=slots
    next_exp = [[F(0)]*4 for _ in range(k+2)]
    high_new = [F(0)]*slots
    for n,coef in enumerate(expansion):
        for query in range(4):
            G=[row(query,j)*coef[j] for j in range(4)]
            mean, low, high = decomposition(G)
            high_count+=int(any(high))
            next_exp[n+1][query] += mean
            g=inverse(low)
            for ell in range(n+1):
                next_exp[n-ell][query]+=g[query]
                if ell==n:
                    next_exp[0][query]-=g[0]
                else:
                    g=inverse([-g[(j+1)%4] for j in range(4)])
            for t in range(query,slots,4):
                high_new[t]+=sum(bh(n,j)*high[j%4] for j in range(t))
    errors=[high_new[t]+sum(row(t,j)*errors[j] for j in range(t)) for t in range(slots)]
    actual=[sum(row(t,j)*actual[j] for j in range(t)) for t in range(slots)]
    expansion=next_exp

# Direct expansion of the signed box effect on constant Fourier modes.
checks=0
for degree,cut in product(range(1,5),[2,3,4]):
    for n in range(degree+1):
        diff=sum((-1)**(degree-j)*comb(degree,j)*bh(n,11+cut*j) for j in range(degree+1))
        assert diff==(cut**degree if n==degree else 0)
        checks+=1
assert high_count>0
print(json.dumps({'scope':'Finite exact identities on a periodic physical example. Infinite-orbit asymptotics are proved analytically.',
                  'exact_slot_layer_reconstructions':identities,'nonzero_retained_error_summands':high_count,
                  'finite_difference_cases':checks,'selected_low_source_modes':['i','-i'],
                  'discarded_high_source_mode':'-1','exact_assertions':'passed'},indent=2))
