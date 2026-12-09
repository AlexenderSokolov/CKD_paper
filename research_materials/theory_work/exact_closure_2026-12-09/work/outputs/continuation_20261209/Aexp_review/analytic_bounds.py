"""Check the two infinite truncations and the disk estimates by rationals."""
from fractions import Fraction as Q
import json

L,R,r,w=map(Q,['1.0682','1.0758','.006','.0002'])
LN_LO=Q(2,3) # first term of the positive atanh series for ln 2
assert Q(2,5)*LN_LO*(1+L*L)>Q(1,2)
assert Q(2,5)*LN_LO*(1+L*L)/(1+R)>Q(1,6)
assert R+r<Q('1.1')
for a,cap in [(L,Q('.0057')),(L-1,Q('.097')),(1+L,Q('.006'))]:
    assert r/(a-r)<cap # atan(y)<=y
assert Q('.018')+2*Q('.097')+192*Q('.0057')<Q(3,2)
assert Q('1.1')**97<10**5 and R**111<10**5 and 10**5*2**95<10**34
assert 1+R-R**2>0

def upward(x,unit):return -(-x/unit//1)

records=[]
for t,b in [(96,600),(110,3800)]:
    d_low=L*(L-1)**2*L**(2*(t-2))/2
    s_low=(L**(2*t)-1)/6
    assert d_low>b and s_low>(50000 if t==96 else 330000)
    alpha=b*(L*L-1)
    assert 4*R**2*Q(1,2**(alpha//1))<Q(1,2)
    F,H=2*R**(t+2)/2**b,Q(2*(t-1),2**b)
    M=Q(10**5*2**(t-1))
    Mstar=(M+F)/(1-H)
    err=F+H*Mstar
    eps=Q('1e-85') if t==96 else Q('1e-300')
    assert err<eps
    rec=dict(T=t,D_lower_integer=d_low//1,S_lower_integer=s_low//1,value_error_lt='1e-140' if t==96 else '1e-1000')
    assert err<Q(rec['value_error_lt'])
    if t==96:
        W=(t+1)*R**(2*t)
        Z=W*(4*F+2*H*Mstar)
        der=Z+H*(Q(10**34)/r+Z)/(1-H)
        assert der<eps and der<Q('1e-130')
        rec['derivative_error_lt']='1e-130'
    records.append(rec)
E=10**34*r/(r-w)*(3*w/(2*r-w))**41
print(json.dumps(dict(tails=records,interpolation_error_up_e24=upward(E,Q('1e-24')),derivative_error_up_e20=upward(2*E/w,Q('1e-20'))),indent=2))
