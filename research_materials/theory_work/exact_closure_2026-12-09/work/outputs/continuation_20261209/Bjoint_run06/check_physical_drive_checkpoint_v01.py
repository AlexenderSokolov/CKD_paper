#!/usr/bin/env python3
"""Exact finite check of P2-P4, not a joint-convergence certificate."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json

n=7
ks=[F(1),F(1,2),F(1,4),F(1,2)]
g=[[ks[(i-j)%4] for j in range(n)] for i in range(n)]
y=[F([1,0,-1,0][(t+2)%4]) for t in range(n)]
z=[sum(g[t][:t+1],F(0)) for t in range(n)]
reports=[]
for p in [F(0),F(1,3),F(3,2),F(-1,2)]:
    # The actual quarter-turn system has constant rho=1/sqrt(2).
    # Divide all driven states by this one common factor.
    h0=[g[k][0] for k in range(n)]
    ha=[y[k]*g[k][0] for k in range(n)]
    e=[F(0)]*n
    for t in range(n):
        exact0=[g[k][t]+sum((g[k][j] for j in range(t)),F(0))/(1+p)
                for k in range(n)]
        assert h0==exact0
        assert all(ha[k]==y[k]*h0[k]+e[k] for k in range(n))
        assert (1+p)*ha[t]/(z[t]+p)==y[t]+(1+p)*e[t]/(z[t]+p)
        if t+1<n:
            fac=p/(z[t]+p)
            olde=e[t]
            oldha=ha[t]
            oldh0=h0[t]
            e=[e[k]-fac*olde*g[k][t]+p/(1+p)*(y[k]-y[t])*g[k][t]
               for k in range(n)]
            ha=[ha[k]-fac*oldha*g[k][t]+y[k]*g[k][t+1]
                for k in range(n)]
            h0=[h0[k]-fac*oldh0*g[k][t]+g[k][t+1]
                for k in range(n)]
    reports.append({'p':str(p),'slots':n,
                    'exact_checks':'P2,P3,P4 in actual quarter-turn kernel evaluation coordinates'})
out=Path(__file__).parent
body=out/'physical_drive_checkpoint_v01.md'
result={
    'author':'/root/joint06',
    'body_sha256':hashlib.sha256(body.read_bytes()).hexdigest(),
    'status':'FINITE_RATIONAL_PHYSICAL_IDENTITY_CHECKS_PASS',
    'reports':reports,
    'scope':'Finite identity checks only, not a convergence or counterexample certificate.'
}
(out/'physical_drive_checkpoint_checks_v01.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
