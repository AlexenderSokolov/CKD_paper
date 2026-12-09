"""Independent exact rational checks of the critical Liouville witness."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial
import json


# r=1/6 is strictly inside the witness interval. For phase zero write the
# planar coordinates as (C/2, sqrt(3)*S/2). For phase 1/12 they are
# (sqrt(3)*C/2,S/2), so every squared anisotropic distance is rational.
grid0 = ((2,1,-1,-2,-1,1),(0,1,1,0,-1,-1),1,3)
grid1 = ((1,0,-1,-1,0,1),(1,2,1,-1,-2,-1),3,1)


def half_square(grid, i, j):
    c, s, cm, sm = grid
    def dc(k):
        return cm*(c[(i-k)%6]-c[(j-k)%6])**2
    def ds(k):
        return sm*(s[(i-k)%6]-s[(j-k)%6])**2
    return F(2*dc(0)+ds(0)+dc(1)+ds(1),8)


def circular_energy(grid, vertices):
    return sum(half_square(grid, i, j) for i, j in zip(vertices, vertices[1:]+vertices[:1]))


def cyclic_hole_taylor(grid, cycles):
    """The orbit's full circular occupancy vs. one free deleted vertex, directly."""
    vertices = list(range(6*cycles))
    full = circular_energy(grid,vertices)
    deleted = [full-circular_energy(grid,vertices[:i]+vertices[i+1:]) for i in vertices]
    return tuple(sum(x**m for x in deleted)/len(deleted)/factorial(m) for m in range(4))


def product(values):
    answer = F(1)
    for v in values:
        answer *= v
    return answer


def physical_check(grid):
    # g=8log(1025/1024) makes all Gaussian edges and original q-coefficients
    # rational and satisfies 5g<log(2). Work in unnormalized physical units.
    base = F(1025,1024)
    assert base**40 < 2
    c, s, cm, sm = grid
    def norm_exp(i):
        return 32+2*cm*c[i%6]**2
    def edge(i,j):
        n=8*half_square(grid,i,j)
        assert n.denominator==1
        return base**(-int(n))
    def gauge(i,j):
        e=F(norm_exp(i)-norm_exp(j),2)
        assert e.denominator==1
        return base**int(e)
    def q(i,j):
        return edge(i,j)*gauge(i,j)
    n=11
    fixed=[]
    for i in range(n+1):
        fixed.append(1-sum(q(i,j)*fixed[j] for j in range(i)))
    assert fixed[0]==1 and all(abs(x)<1 for x in fixed[1:])
    target=[1-x for x in fixed]
    direct=[F(1)]*(n+1)
    checks=0
    for depth in range(1,n+1):
        direct=[1-sum(q(i,j)*direct[j] for j in range(i)) for i in range(n+1)]
        physical=F(0); marked2=F(0); positive=F(0)
        for subset in combinations(range(n),depth):
            vertices=subset+(n,)
            raw=product(edge(i,j) for i,j in zip(vertices,vertices[1:]))
            term=raw*gauge(n,subset[0])*target[subset[0]]
            physical+=term
            if subset[0]==1: marked2+=term
            positive+=raw
        assert physical>=marked2>=0 and positive>0
        assert direct[n]==fixed[n]+(-1)**depth*physical
        if depth<=n-1:
            assert marked2>0
        checks+=1
    return checks


coefdiff=[]
for cycles in (1,2,3,5):
    a=cyclic_hole_taylor(grid0,cycles)
    b=cyclic_hole_taylor(grid1,cycles)
    diff=[x-y for x,y in zip(a,b)]
    assert diff==[0,0,0,F(1,96)]
    coefdiff.append(str(diff[-1]))

# Exact grouped Riemann sum in the simplex of slow drifts, using a periodic
# piecewise affine pressure perturbation of period 1/q. It is a calculation of
# the grouping and endpoint error, independent of the Gaussian kernel checks.
def f(x):
    x=6*x
    v=x-x.numerator//x.denominator
    return F(1,4)-min(v,1-v)


m=3; u=F(1,48)
# The integrand from 0 to 1/48 stays on the descending linear piece.
expected=(u/4-3*u*u)/(m+u)
assert expected>0
previous=None
riemann=[]
for n in (6*64,6*256,6*1024):
    avg=sum(f(F(i,6)+(m+u)*F(i,n)) for i in range(n))/n
    error=abs(avg-expected)
    assert error<=6*(m+u)/n and (previous is None or error<previous)
    riemann.append(str(error)); previous=error

out={'status':'PASS','in_range_rational':'1/6','tested_phases':['0','1/12'],
     'phase_contrast_g0_to_g3':['0','0','0','1/96'],
     'derived_complex_harmonic_u_g3':'1/384','circular_repetitions':[1,2,3,5],
     'exact_marked_physical_depths':sum(physical_check(g) for g in (grid0,grid1)),
     'exact_completed_drift_trials':3,'drift_errors':riemann}
print(json.dumps(out,indent=2))
