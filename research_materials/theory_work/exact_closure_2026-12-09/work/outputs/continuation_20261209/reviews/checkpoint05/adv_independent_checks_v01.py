#!/usr/bin/env python3
"""Independent adversarial finite algebra; never certifies an infinite claim.

Reviewer /root/review05_adversarial.  This does not import author checkers or
modify any author artifact.  Output goes only to stdout.
"""
import hashlib
import json
from fractions import Fraction as F
from math import comb
from pathlib import Path

import sympy as sp


def mv(a, x):
    return [sum((aij * xj for aij, xj in zip(row, x)), F(0)) for row in a]


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


# Formal physical companion, actual conservation, and physical readout norm.
c = sp.symbols('c', real=True)
C = sp.Matrix([[2*c, -1], [1, 0]])
G = sp.Matrix([[1, -c], [-c, 1]])
B = sp.Matrix([[2*c, -1]])
assert sp.simplify(C.T * G * C - G) == sp.zeros(2)
assert sp.simplify((B * G.inv() * B.T)[0] - 1/(1-c*c)) == 0
assert F(1, 2**460 * 2916) / F(1, 2**472) == F(1024, 729)

# Recompute the one-layer first-hit witness from parity counts, symbolically.
n = sp.symbols('n', integer=True, positive=True)
even_z = n + sp.Rational(1, 2)*n
even_ay = (n - sp.Rational(1, 2)*n)/even_z
even_r = 1 - even_ay + 1/even_z
odd_z = (n+1) + sp.Rational(1, 2)*n
odd_ay = ((n+1) - sp.Rational(1, 2)*n)/odd_z
odd_r = 1 - odd_ay + 1/odd_z
assert sp.simplify(even_r-(sp.Rational(2,3)+4/(3*(2*n)))) == 0
assert sp.simplify(odd_r-2*((2*n+1)+1)/(3*(2*n+1)+1)) == 0
assert F(2,3)+F(4,3*14)>F(3,4)
assert F(2*(15+1),3*15+1)<=F(3,4)
assert F(2,3)+F(4,3*16)<=F(3,4)

# Solve the component system independently with symbolic matrix inversion.
s, lam = sp.symbols('s lam')
sol = sp.Matrix([[1+s,-1],[-lam,1+s]]).inv()*sp.Matrix([s,-s])
den = (1+s)**2-lam
assert sp.factor(sol[0]-s*s/den) == 0
assert sp.factor(sol[1]-s*(lam-1-s)/den) == 0
assert sp.limit(sol[0]/s**2,s,0) == 1/(1-lam)
assert sp.simplify(sp.limit(sol[1]/s,s,0)+1) == 0

# Scalar physical entrance from the AR(2) generating function.
z, y0, y1, q = sp.symbols('z y0 y1 q')
gf = (y0+(y1-2*c*y0)*z)/(1-2*c*z+z*z)
abel = sp.factor(s/(1+s)*gf.subs(z,1/(1+s)))
assert sp.factor(abel-s*((1+s)*y0+y1-2*c*y0)/((1+s)**2-2*c*(1+s)+1)) == 0
exceptional = sp.factor(abel.subs({y0:q,y1:4*q**3-3*q,c:2*q*q-1}))
assert sp.factor(exceptional-s*s*q/((1+s)**2-2*(2*q*q-1)*(1+s)+1)) == 0

# Genuine compact four-cycle with nonconstant actual self-kernel.
# x_(t+1)=-x_(t-1), x0=1, x1=0, G=diag(2 log2,4 log2).
# sqrt(kappa_t) is rational (2 or 4), so every equality below is exact.
states = [(0,1),(-1,0),(0,-1),(1,0)]
def energy(v):
    return 2*v[0]*v[0]+4*v[1]*v[1]
def qsource(v,w):
    return F(2)**(2*v[0]*w[0]+4*v[1]*w[1]-energy(w))
coordinate_checks = 0
difference_checks = 0
for T in range(1,13):
    zs = [states[t%4] for t in range(T)]
    y = [F(-v[1]) for v in zs]
    scale = [F(2)**(energy(v)//2) for v in zs]
    Q = [[qsource(zs[t],zs[j]) if j<=t else F(0)
          for j in range(T)] for t in range(T)]
    Z = [sum(row,F(0)) for row in Q]
    A = [[Q[t][j]/Z[t] for j in range(T)] for t in range(T)]
    M = [[F(t==j)-A[t][j] for j in range(T)] for t in range(T)]
    Mt = [[M[t][j]*scale[j]/scale[t] for j in range(T)] for t in range(T)]
    b = [yt/st for yt,st in zip(y,scale)]
    star = []
    for t in range(T):
        star.append(y[t]-sum((Q[t][j]*star[j] for j in range(t)),F(0)))
    assert mv(Q,star)==y
    homogeneous, normalized, propagated, residual = y[:],b[:],star[:],y[:]
    history = []
    for L in range(18):
        history.append(normalized[:])
        assert homogeneous==[scale[t]*normalized[t] for t in range(T)]
        assert residual==add(homogeneous,sub(star,propagated))
        assert residual[0]==y[0]
        coordinate_checks += 3
        homogeneous=mv(M,homogeneous)
        normalized=mv(Mt,normalized)
        propagated=mv(M,propagated)
        residual=add(mv(M,residual),[y[t]/Z[t] for t in range(T)])
    for k in range(1,6):
        for L in range(8):
            forward=sum((F((-1)**(k-j)*comb(k,j))*history[L+j][-1]
                         for j in range(k+1)),F(0))
            coefficient=sum((F((-1)**j*comb(k,j))*history[L+k-j][-1]
                             for j in range(k+1)),F(0))
            assert forward==coefficient
            difference_checks += 1

report = {
    'reviewer':'/root/review05_adversarial',
    'role':'adversarial_review',
    'status':'PASS_FINITE_EXACT_ALGEBRA_ONLY',
    'sympy_version':sp.__version__,
    'formal_conservation_and_readout_norm':True,
    'critical_constant_margin':'1024/729',
    'symbolic_firsthit_parity_formulas':True,
    'firsthit_adjacent_all_late_start':'T=15 passes; T=14 fails at epsilon=3/4',
    'symbolic_scalar_order_two_entrance':True,
    'symbolic_two_component_entrances':True,
    'nonisometric_physical_coordinate_checks':coordinate_checks,
    'forward_backward_difference_checks':difference_checks,
    'nonisometric_system':{
        'A1':0,'A2':-1,'x0':1,'x1':0,
        'actual_G':'diag(2 log(2),4 log(2))',
        'prefixes':'1 through 12','depths':'0 through 17',
        'difference_orders':'1 through 5',
    },
    'scope':'Finite exact algebra and symbolic identities only. No uniform arithmetic, infinite coefficient asymptotic, convergence rate, or parent closure is inferred from this script.',
    'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
print(json.dumps(report,indent=2)+'\n',end='')
