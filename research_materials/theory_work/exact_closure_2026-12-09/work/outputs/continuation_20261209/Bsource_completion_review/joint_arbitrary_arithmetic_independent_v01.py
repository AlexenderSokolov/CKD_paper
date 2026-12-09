"""Certified finite checks on a connected irrational scalar AR(2), arbitrary SPD row.

Interval endpoints are integers on a 128-bit fractional grid. Every operation
rounds outwards. Exponential bounds use exact rational Taylor sums.
"""
from fractions import Fraction as F
from math import factorial,comb
import json

UNIT=1<<128
def floor_on_grid(z):return z.numerator*UNIT//z.denominator
def ceil_on_grid(z):return -floor_on_grid(-z)
def interval(z):return (floor_on_grid(z),ceil_on_grid(z))
ZERO=(0,0); ONE=(UNIT,UNIT)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def scale(a,n):return (n*a[0],n*a[1]) if n>=0 else (n*a[1],n*a[0])
def mul(a,b):
    vals=[x*y for x in a for y in b]
    return min(vals)//UNIT,-((-max(vals))//UNIT)
def exp_exact(x):
    assert abs(x)<=1
    z=F(1); total=z
    for k in range(1,37):
        z=z*x/k;total+=z
    tail=F(3,factorial(37))
    return floor_on_grid(total-tail),ceil_on_grid(total+tail)
def isum(values):
    total=ZERO
    for v in values:total=add(total,v)
    return total
def maxabs(a):return max(abs(x) for x in a)
def minabs(a):
    return 0 if a[0]<=0<=a[1] else min(abs(x) for x in a)
def sqprod(a,b):return (a[0]*b[0]+2*a[1]*b[1])/16

rot=(F(3,5),F(4,5))
anchors=[(F(1),F(0)),(F(0),F(1)),(F(5,13),F(-12,13))]
counts={'identity_enclosures':0,'adjacent_mandatory_mass_ratio_checks':0,
        'uniform_coefficient_lower_bounds':0,'two_start_anchor_lower_bounds':0}
max_width=0; length=25
for start in anchors:
    seq=[start]
    for _ in range(length+1):
        c,s=seq[-1]
        seq.append((c*rot[0]-s*rot[1],s*rot[0]+c*rot[1]))
    prev=start[0]*rot[0]+start[1]*rot[1]
    z=[(seq[i][0],seq[i-1][0] if i else prev) for i in range(length+1)]
    label=[seq[i+1][0] for i in range(length+1)]
    y=[interval(v) for v in label]
    energy=[sqprod(v,v) for v in z]
    raw=[[exp_exact(sqprod(u,v)-sqprod(v,v)) for v in z] for u in z]
    ker=[[exp_exact(sqprod(u,v)-(sqprod(u,u)+sqprod(v,v))/2) for v in z] for u in z]
    # Positive-chain coefficients via powers of the strict Gaussian matrix
    # applied to a unit impulse at site 0; endpoints stay mandatory.
    chain=[ONE]+[ZERO]*length
    powers=[]
    for depth in range(1,7):
        chain=[isum(mul(ker[i][j],chain[j]) for j in range(i)) for i in range(length+1)]
        powers.append(chain)
    # Two actual independent strict-past recursions starting at original 0 and 1.
    long=y[:];short=[ZERO]+y[1:]
    for depth in range(1,7):
        long=[sub(y[i],isum(mul(raw[i][j],long[j]) for j in range(i))) for i in range(length+1)]
        short=[ZERO]+[sub(y[i],isum(mul(raw[i][j],short[j]) for j in range(1,i))) for i in range(1,length+1)]
        for n in range(max(depth,7),length+1):
            mandatory=isum(scale(powers[j][n],(-1)**(depth-1-j)) for j in range(depth))
            mark=mul(y[0],exp_exact((energy[n]-energy[0])/2))
            diff=sub(scale(sub(long[n],short[n]),(-1)**depth),mul(mandatory,mark))
            assert diff[0]<=0<=diff[1]
            max_width=max(max_width,diff[1]-diff[0]);counts['identity_enclosures']+=1
            a=F(5,8) # e^{-3/8} > 1 - 3/8
            if depth>=2:
                lhs=F(powers[depth-2][n][1],UNIT)*a*a*(n-depth+1)
                rhs=F(powers[depth-1][n][0],UNIT)*(depth-1)
                assert lhs<=rhs
                counts['adjacent_mandatory_mass_ratio_checks']+=1
            if (depth-1)*3<=a*a*(n-depth+1):
                lower=a**depth*comb(n-1,depth-1)/2
                assert F(mandatory[0],UNIT)>=lower
                counts['uniform_coefficient_lower_bounds']+=1
                assert max(minabs(long[n]),minabs(short[n]))*2>=floor_on_grid(
                    lower*abs(label[0])*F(4,5))
                counts['two_start_anchor_lower_bounds']+=1
assert max_width < UNIT//(1<<80)
print(json.dumps({'verdict':'PASS','actual_system':'scalar AR(2) (6/5,-1), rotation (3+4i)/5, metric diag(1/16,1/8)',
                  'connected_circle':'rational trace 6/5 is not an algebraic integer, hence rotation is not a root of unity',
                  'finite_checks':counts,'maximum_absolute_deletion_defect_enclosure_width':'<2^(-80)',
                  'exponential_evaluation':'degree 36 rational Taylor with outward interval and 3/37! error'},indent=2))
