#!/usr/bin/env python3
"""Exact finite indexing checks for the physical first-hit theorem.
Uses the strict-past prediction update; it does not certify infinite limits.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json

TMAX=128
LMAX=5
y=[F((-1)**(t+1)) for t in range(TMAX)]
q=[[F(1) if (t-s)%2==0 else F(1,2) for s in range(t+1)]
   for t in range(TMAX)]
A=[[z/sum(row) for z in row] for row in q]
v=[F(0)]*TMAX
residuals=[[y[t]-v[t] for t in range(TMAX)]]
for depth in range(1,LMAX+1):
    # Same original physical prefix; each row uses strictly past labels.
    vnew=[v[t]+sum(A[t][s]*(y[s]-v[s]) for s in range(t+1))
                  -A[t][t]*y[t] for t in range(TMAX)]
    v=vnew
    residuals.append([y[t]-v[t] for t in range(TMAX)])
    assert v[0]==0
checks=0
for t in range(1,TMAX+1):
    expected=(F(2,3)+F(4,3*t)) if t%2==0 else F(2*(t+1),3*t+1)
    assert abs(residuals[1][t-1])==expected
    assert expected>F(2,3)
    assert abs(residuals[0][t-1])==1
    checks+=3
assert abs(residuals[1][13])>F(3,4)
assert all(abs(residuals[1][t-1])<=F(3,4) for t in range(15,TMAX+1))
checks+=2
first_hit={}
for eps in (F(2,3),F(3,4)):
    hits=[]
    for t in range(TMAX):
        hits.append(next((l for l in range(LMAX+1)
                          if abs(residuals[l][t])<=eps),None))
    first_hit[str(eps)]={'last_16_observed_depths':hits[-16:],
        'no_hit_through_Lmax_count':sum(x is None for x in hits)}
assert first_hit['2/3']['last_16_observed_depths']==[2]*16
assert first_hit['3/4']['last_16_observed_depths']==[1]*16
checks+=2
out={
 'status':'PASS_FINITE_EXACT_CHECKS','checks':checks,
 'T_max':TMAX,'L_max':LMAX,'arithmetic':'fractions.Fraction',
 'system':{'A1':0,'A2':1,'x0':-1,'x1':1,'G':'log(2)/4 * I2',
           'Q_same_parity':'1','Q_opposite_parity':'1/2'},
 'checks_covered':['strict-past prediction and immutable first slot',
                   'one-layer exact physical formulas for both parities',
                   'equality epsilon=2/3 fails at one layer for all tested T',
                   'adjacent one-layer epsilon=3/4 start T=15 with failure T=14'],
 'first_hit':first_hit,
 'infinite_claims':'Analytic proof in physical_first_hit_v01.md; finite tests alone are not infinite certification.',
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
}
target=Path(__file__).with_name('certificate_v01.json')
target.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))

