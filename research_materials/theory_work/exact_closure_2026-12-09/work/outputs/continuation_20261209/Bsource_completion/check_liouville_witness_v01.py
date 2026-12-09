"""Exact finite checks of the periodic matrix/phase and drift ingredients."""
import json
from fractions import Fraction as F
from math import gcd
from itertools import product

base=F(257,256)
assert base**20 < 2   # g=4 log(base) gives 5g<log 2


def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def plus(a,b):
    return [[x+y for x,y in zip(row,other)] for row,other in zip(a,b)]


def tr(a):
    return sum(row[i] for i,row in enumerate(a))


def phase_check(points,norm):
    # Each real coordinate of the current rotation is stored after multiplication
    # by sqrt(norm); all square distances can be recovered exactly.
    source=[]
    for k,(c,s) in enumerate(points):
        p,q=points[k-1]
        source.append((c,s,p,q))
    def k(i,j):
        a=source[i%4]; b=source[j%4]
        sq=sum(w*(v-u)**2 for w,v,u in zip((2,1,1,1),a,b))
        power=F(-2*sq,norm)
        assert power.denominator==1
        return base**power.numerator
    I=[[F(i==j) for j in range(4)] for i in range(4)]
    Z=[[F(0) for _ in range(4)] for _ in range(4)]
    H,dH=I,Z
    for j in range(4):
        M=[[k(i,j)*F(l==j) for l in range(4)] for i in range(4)]
        H,dH=mm(M,H),plus(H,mm(M,dH))
    full=tr(H)
    shortcut=sum(k(i+1,i-1)/(k(i,i-1)*k(i+1,i)) for i in range(4))/4
    assert tr(mm(H,H))==full**2
    det_slope=tr(plus(mm(H,dH),mm(dH,H)))/(8*full**2)
    assert det_slope==shortcut
    return full,shortcut

phase0=phase_check([(1,0),(0,1),(-1,0),(0,-1)],1)
phase1=phase_check([(1,1),(-1,1),(-1,-1),(1,-1)],2)
assert phase0[0]==phase1[0]
assert phase0[1]>phase1[1]
resonant_checks=0
for q in range(3,31):
    d=q//gcd(q,2)
    for a in range(1,q):
        if gcd(a,q)>1:
            continue
        assert all((2*a*j)%q!=0 for j in range(1,d))
        assert (2*a*d)%q==0
        resonant_checks+=1

# A sum along a complete slow drift vanishes for a centered triangular
# one-period function. A partial arc has positive excess.
def tent(x):
    y=x-x.numerator//x.denominator
    return F(1,4)-min(y,1-y)

u=F(1,8)
# Trapezoidal integration is exact on this aligned piecewise affine grid.
def integrate(n):
    points=[tent(F(i,8)) for i in range(n+1)]
    return sum((a+b)/16 for a,b in zip(points,points[1:]))
reference=integrate(1)
assert reference>0
for m in range(1,70):
    assert integrate(8*m+1)==reference
    assert integrate(8*m)==0

print(json.dumps({'scope':'Finite exact identities only. The generic metric and irrational final member come from the proof.',
                  'true_periodic_AR2':'(1,cos,sin), quarter rotation, g=4 log(257/256), physical diagonal metric',
                  'DC_energy_strict':True,'equal_full_occupation_eigenvalue':str(phase0[0]),
                  'period_four_first_deletion_phase0':str(phase0[1]),
                  'period_four_first_deletion_phase_pi_over_four':str(phase1[1]),
                  'nonconstant_periodic_derivative':True,'resonant_order_checks':resonant_checks,
                  'completed_slow_cycles_checked':69,'exact_signed_partial_arc':str(reference)},indent=2))
