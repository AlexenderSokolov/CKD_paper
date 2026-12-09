"""Independent fixed-cardinality backward transfer, with the true signed two-output transient."""
from fractions import Fraction as F
import json

# alpha=1/6 is in the actual construction interval. Represent the circle point
# (x,sqrt(3)*y) by (x,y), so all dot products below are rational.
C=[(F(1),F(0)),(F(1,2),F(1,2)),(F(-1,2),F(1,2)),(F(-1),F(0)),
   (F(-1,2),F(-1,2)),(F(1,2),F(-1,2))]
# g=8 log(base), globally less than 8*2^-24, safely within the small-scale regime.
base=F(2**24+1,2**24)
def state(i):
    return C[i%6]+C[(i-1)%6]
def form(s,t):
    return sum(a*b*c for a,b,c in zip(s,t,[2,3,1,3]))
def integral(x):
    assert x.denominator==1
    return x.numerator
def time_dot(i,j):
    return form(state(i),state(j))

Tmax=15
gauge=[base**integral(4*time_dot(i,i)) for i in range(Tmax)]
q=[[base**integral(8*(time_dot(i,j)-time_dot(j,j))) for j in range(Tmax)] for i in range(Tmax)]
k=[[q[i][j]*gauge[j]/gauge[i] for j in range(Tmax)] for i in range(Tmax)]
a=base**-48
assert all(a<=e<=1 for row in k for e in row)
# Independently calculate actual Q from the DC augmented states: two constant
# normal coordinates add the same 2 to both dot and source energy.
assert all(q[i][j]==base**integral(8*((time_dot(i,j)+2)-(time_dot(j,j)+2)))
           for i in range(Tmax) for j in range(Tmax))
y=[C[(i+1)%6] for i in range(Tmax)]
ell=y[0]
def proj(v):
    return ell[0]*v[0]+3*ell[1]*v[1]
assert proj(ell)==1 and all(sum(r[d] for r in C)==0 for d in range(2))
fixed=[]
for i in range(Tmax):
    fixed.append(tuple(y[i][d]-sum(q[i][j]*fixed[j][d] for j in range(i)) for d in range(2)))
b=[tuple((y[i][d]-fixed[i][d])/gauge[i] for d in range(2)) for i in range(Tmax)]
assert b[0]==(0,0) and proj(b[1])==q[1][0]/gauge[1] and proj(b[1])>=base**-60

# Direct original strict-causal row powers, separately from the backward canonical masses.
hp=[[tuple(y[i][d]-fixed[i][d] for d in range(2)) for i in range(Tmax)]]
for L in range(1,Tmax):
    hp.append([tuple(sum(q[i][j]*hp[-1][j][d] for j in range(i)) for d in range(2))
               for i in range(Tmax)])

cases=signed=0
min_high_density=None
for N in (7,10,14):
    M=[[F(0)]*(N+1) for j in range(N)]
    for j in reversed(range(N)):
        M[j][1]=k[N][j]
        for L in range(2,N-j+1):
            M[j][L]=sum(k[m][j]*M[m][L-1] for m in range(j+1,N))
    for L in range(1,N):
        pos=M[1][L]
        assert pos>0
        late=sum(row[L] for row in M[2:])
        assert a**3*L*late <= (N-L-1)*pos
        cases+=1
        value=tuple(sum(row[L]*b[j][d] for j,row in enumerate(M)) for d in range(2))
        assert all(gauge[N]*value[d]==hp[L][N][d] for d in range(2))
        signed+=2
        if L>=N-2:
            ratio=proj(value)/pos
            assert ratio>F(1,2)
            min_high_density=ratio if min_high_density is None else min(min_high_density,ratio)

print(json.dumps({'rotation':'1/6','actual_metric':'g diag(2,1,1,1), g=8 log(1+2^-24)',
                  'max_history':Tmax-1,'canonical_mass_bounds':cases,'exact_signed_scalar_power_checks':signed,
                  'first_mark_lower_bound':'exp(-15g/2)','min_projected_to_first2_mass_at_two_highest_legal_densities_lower_millionths':(min_high_density*10**6).__floor__(),
                  'finite_scope':'Backward first-site cardinality polynomials and separate forward true row powers, with signed rotating labels.'},indent=2))
