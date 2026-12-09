"""Verify complex activity on a genuine signed trial and simultaneous conditional guards."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from sympy import QQ, QQ_I
import json

circle=[(F(1),F(0)),(F(1,2),F(1,2)),(F(-1,2),F(1,2)),(F(-1),F(0)),(F(-1,2),F(-1,2)),(F(1,2),F(-1,2))]
base=F(2**18+1,2**18)
def s(i):return circle[i%6]+circle[(i-1)%6]
def dot(i,j):return sum(v*w*a for v,w,a in zip(s(i),s(j),(2,3,1,3)))
def ip(x):
    assert x.denominator==1
    return x.numerator
def k(i,j):return base**ip(-4*(dot(i,i)-2*dot(i,j)+dot(j,j)))
def gauge(i):return base**ip(4*dot(i,i))
def h(i,comp):return circle[(i+1)%6][comp]/gauge(i)
def gauss(v):return QQ_I(QQ(v.numerator,v.denominator))
def abs_sq(x):return x.x*x.x+x.y*x.y

# Compare complex backward normalized measures against an independent finite
# generating-function transfer for A and both signed real physical coordinates.
T=13
complex_checks=0
for x in (QQ_I(QQ(1,20),QQ(1,400)), QQ_I(QQ(1,40),QQ(-1,800))):
    targets=[lambda i: F(1),lambda i:h(i,0),lambda i:h(i,1)]
    def forward(shape):
        f=[gauss(shape(i)) for i in range(6)]
        for j in range(T-1):
            old=f[j%6]
            f=[f[i]+x*gauss(k(i,j))*old for i in range(6)]
        return f[(T-1)%6]
    actual=[forward(fn) for fn in targets]
    mu=[QQ_I(int(i==(T-1)%6)) for i in range(6)]
    normal=QQ_I.one
    for j in reversed(range(T-1)):
        m=sum(w*gauss(k(d,j)) for d,w in enumerate(mu))
        den=1+x*m
        # Check strict nonvanishing in the sector without a floating square root.
        assert abs_sq(den) > 1
        mu=[(w+(x*m if d==j%6 else 0))/den for d,w in enumerate(mu)]
        assert sum(mu)==QQ_I.one
        normal*=den
    assert normal==actual[0]
    for comp in range(2):
        assert sum(w*gauss(h(d,comp)) for d,w in enumerate(mu))*normal==actual[comp+1]
    complex_checks+=3

# Two successful guard triples, six fixed real blocks of length 3, both middle
# blocks unknown. Compute the *joint* bivariate count probabilities directly.
m=3;x=F(1,3);a=base**-48
N=6*m
middle1=range(m,2*m)
middle2=range(4*m,5*m)
def subsets(positions):
    return [u for n in range(len(positions)+1) for u in combinations(positions,n)]
def weight(S):
    return x**len(S)*prod(k(i,j) for i,j in zip(S,S[1:]+(N,)))
guard_checks=0
for exterior in [(0,6,9,15),(1,2,7,11,16,17),(2,6,8,10,15,16),(0,1,8,9,11,17)]:
    mass=[[F(0)]*(m+1) for i in range(m+1)]
    for U,V in product(subsets(middle1),subsets(middle2)):
        S=tuple(sorted(exterior+U+V))
        assert S[0]==exterior[0]
        mass[len(U)][len(V)]+=weight(S)
    total=sum(sum(row) for row in mass)
    left=[sum(row) for row in mass]
    right=[sum(mass[i][j] for i in range(m+1)) for j in range(m+1)]
    for i,j in product(range(m+1),repeat=2):
        assert mass[i][j]*total==left[i]*right[j]
        guard_checks+=1
    for marginal in (left,right):
        assert marginal[0]/total >= (1+x/a)**(-m)
        assert marginal[1]/marginal[0]>=m*a*a*x
# On an unperturbed orbit k=1, the exact infinite entrance is x*h/(1+x-zeta).
# Verify the homogeneous boundary remainder by a finite geometric sum at zeta=i.
x=QQ_I(QQ(1,31),QQ(1,620));zeta=QQ_I(0,1)
R=x/(1+x-zeta)
for n in range(1,20):
    direct=(zeta/(1+x))**n+sum(x*zeta**j/(1+x)**(j+1) for j in range(n))
    assert direct-R==(zeta/(1+x))**n*(1-R)
print(json.dumps({'physical_rotation':'1/6, g=8 log(1+2^-18), G=g diag(2,1,1,1)',
                  'true_two_output_complex_activity_comparisons':complex_checks,
                  'two_conditioned_guard_factorization_entries':guard_checks,
                  'zero_metric_geometric_entrance_checks':19,'passed':True},indent=2))
