"""Exact no-DC endpoint, entrance-mark and switching checks on the in-range sixth turn."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb
import json


BASE = F(1_000_001,1_000_000)
# g=8 log(BASE), lying strictly between 0 and 8e-6. The table represents
# (sqrt(cm)*C/2, sqrt(sm)*S/2), in either of two exact rational coordinate fields.
GRIDS = (((2,1,-1,-2,-1,1),(0,1,1,0,-1,-1),1,3),
         ((1,0,-1,-1,0,1),(1,2,1,-1,-2,-1),3,1))


def check_circle(grid, nsites=14):
    co,si,cm,sm=grid

    def target(i):
        return F(co[(i+1)%6],2), F(si[(i+1)%6],2)

    ell=target(0)

    def project(v):
        return cm*ell[0]*v[0]+sm*ell[1]*v[1]

    assert project(ell)==1
    assert sum(target(i)[0] for i in range(6))==0
    assert sum(target(i)[1] for i in range(6))==0

    @lru_cache(None)
    def edge(i,j):
        def cd(k):
            return cm*(co[(i-k)%6]-co[(j-k)%6])**2
        def sd(k):
            return sm*(si[(i-k)%6]-si[(j-k)%6])**2
        return BASE**(-(2*cd(0)+sd(0)+cd(1)+sd(1)))

    @lru_cache(None)
    def gauge(i):
        return BASE**(8+cm*co[i%6]**2)

    @lru_cache(None)
    def q(i,j):
        return edge(i,j)*gauge(i)/gauge(j)

    a=BASE**-48
    fixed=[]; marks=[]
    for i in range(nsites+1):
        v=target(i)
        prediction=tuple(sum(q(i,j)*fixed[j][m] for j in range(i)) for m in (0,1))
        fixed.append(tuple(v[m]-prediction[m] for m in (0,1)))
        marks.append(tuple(s/gauge(i) for s in prediction))
    assert all(not val for val in marks[0])
    assert marks[1]==tuple(s*q(1,0)/gauge(1) for s in ell)
    assert project(marks[1])>=BASE**-60

    # Forward chain DP with both endpoints retained; there is no
    # fixed-cardinality switching enumeration or approximate Fock computation.
    @lru_cache(None)
    def mass(first,last,card):
        if card==1:
            return F(first==last)
        if last-first+1<card:
            return F(0)
        return sum(mass(first,k,card-1)*edge(last,k)
                   for k in range(first+card-2,last))

    direct=[target(i) for i in range(nsites+1)]
    atom_checks=0; ratio_checks=0; comparator=0
    for d in range(1,nsites):
        direct=[tuple(target(i)[m]-sum(q(i,j)*direct[j][m] for j in range(i))
                      for m in (0,1)) for i in range(nsites+1)]
        groups=[sum(mass(j,k,d)*edge(nsites,k) for k in range(j+d-1,nsites))
                for j in range(nsites)]
        late=sum(groups[2:]); second=groups[1]
        assert d*a**3*late <= (nsites-d-1)*second
        ratio_checks+=1
        free=[]
        for k in (d,d-1,d-2):
            if k<0: free.append(F(0))
            elif k==0:free.append(F(1))
            else:free.append(sum(mass(j,h,k) for j in range(2,nsites)
                                 for h in range(j+k-1,nsites)))
        assert a*a*free[1]<=second and sum(groups)<=free[0]+2*free[1]+free[2]
        comparator+=2
        for coord in (0,1):
            transient=gauge(nsites)*sum(val*b[coord] for val,b in zip(groups,marks))
            assert direct[nsites][coord]==fixed[nsites][coord]+(-1)**d*transient
            atom_checks+=1
        empirical=max(abs(project(b)) for b in marks)
        signed=sum(val*project(b) for val,b in zip(groups,marks))
        assert signed>=second*project(marks[1])-empirical*late
    assert late==0 and signed==second*project(marks[1])>0
    return atom_checks,ratio_checks,comparator


counts=[check_circle(g) for g in GRIDS]
# A separate symbolic interval with elementary exp(z)<=1/(1-z) and
# exp(-z)>=1-z. Bound the whole small-g expression after multiplying by g.
g0=F(1,1_000_000)
# 10*g0 < (1/300)^2.
assert 10*g0<F(1,300)**2
bracket=(1-F(15,2)*g0-
    6*(g0+F(1,300)/(1-F(3,2)*g0))/((1-18*g0)*(1-6*g0)))
assert bracket>F(97,100)
print(json.dumps({'status':'PASS','phase_step':'1/6',
    'phases':['0','1/12'],'scale':'8 log(1000001/1000000) for finite identities',
    'coordinatewise_physical_marked_source_checks':sum(c[0] for c in counts),
    'dynamic_first_mass_switch_checks':sum(c[1] for c in counts),
    'interior_chain_comparison_checks':sum(c[2] for c in counts),
    'analytic_test_interval_g_upper':'1/1000000',
    'exact_uniform_asymptotic_bracket_lower_bound':str(bracket),
    'lower_bound_exceeds':'97/100'},indent=2))
