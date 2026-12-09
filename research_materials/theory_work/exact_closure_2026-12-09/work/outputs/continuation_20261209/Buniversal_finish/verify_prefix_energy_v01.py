"""Exact rational check on the same nonconserving quarter-turn physical system.

Choose weights Z_t/t^2 so the two Abel identities have rational coefficients.
Both identities are algebraic for every alpha>0; the theoretical rate uses
the weights with alpha in (1,3/2), as proved separately.
"""
from fractions import Fraction as F
from math import isqrt
import json
# A physical metric giving rational kernel and rational normalized features' Gram.
states = ((0,1),(-1,0),(0,-1),(1,0))
Glog = (2,4)  # actual metric = diag(log(2^2),log(2^4))
cases = 0
for T in range(1,20):
    z = [states[t%4] for t in range(T)]
    y = [-v[1] for v in z]
    K = [[F(2)**sum(g*xj*vj for g,xj,vj in zip(Glog,x,v)) for v in z] for x in z]
    roots = [isqrt(K[t][t].numerator) for t in range(T)]
    assert all(roots[t]**2==K[t][t] for t in range(T))
    H = [[K[t][s]/(roots[t]*roots[s]) for s in range(T)] for t in range(T)]
    Z = [sum(K[t][s]/K[s][s] for s in range(t+1)) for t in range(T)]
    weight = [F(1,(t+1)**2) for t in range(T)]
    x = [F((-1)**(t//3)*(t+2),2*t+1) for t in range(T)]
    volume = [sum(x[j]*x[k]*H[j][k] for j in range(t+1) for k in range(t+1))
              for t in range(T)]
    real_energy = 2*sum(weight[t]*x[t]*sum(H[t][j]*x[j] for j in range(t+1)) for t in range(T))
    telescope = weight[-1]*volume[-1]+sum((weight[t]-weight[t+1])*volume[t] for t in range(T-1))
    telescope += sum(weight[t]*x[t]**2 for t in range(T))
    assert real_energy == telescope
    # <f_j,U_s>= y_j K_{js}/(sqrt(kappa_j) kappa_s), exact derivative drive.
    def block(t,s):
        return sum(x[j]*y[j]*sum(K[j][k]/(roots[j]*K[k][k]) for k in range(s+1))
                   for j in range(t+1))
    reduced = weight[-1]*block(T-1,T-1)
    reduced += sum(weight[t]*block(t,t)-weight[t+1]*block(t,t+1) for t in range(T-1))
    assert reduced == sum(weight[t]*Z[t]*x[t]*y[t]/roots[t] for t in range(T))
    cases += 2
print(json.dumps(dict(exact_abel_identities=cases, model="quarter turn, actual G=diag(log 4,log 16)"),indent=2))
