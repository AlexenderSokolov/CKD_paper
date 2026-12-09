"""Exact compact-frequency estimates for the full-line preconditioned mesh identity."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"Aexp"))
from continuum_pole import atan_box, cadd, cmul, cscale


def sub(a,b):
    return a[0]-b[0],a[1]-b[1]


def mod(z):
    n = z[0]**2+z[1]**2
    unit = 10**10
    v = isqrt(n.numerator*unit**2//n.denominator)
    return Q(v,unit),Q(v+1,unit)


def inv(z):
    n = z[0]**2+z[1]**2
    return z[0]/n,-z[1]/n


def sample(z):
    even,odd=(Q("1.25331413731549"),0),cscale(-1,z)
    s=cadd(even,odd)
    zz=cmul(z,z)
    for n in range(2,222,2):
        even=cscale(Q(1,n),cmul(even,zz))
        odd=cscale(Q(1,n+1),cmul(odd,zz))
        s=cadd(s,cadd(even,odd))
    assert mod(z)[1]**2<55
    error=(sum(map(abs,even))+sum(map(abs,odd)))/3+21*Q("0.00000000000002")
    # Round the almost-exact center to fixed numerator size. The conversion
    # affects the Euclidean error by less than two units.
    grid=10**24
    return (Q(s[0]*grid//1,grid),Q(s[1]*grid//1,grid)),error+Q(2,grid)


def disk(z,d):
    s,err=sample(z)
    abslo,abshi=mod(s)
    assert d<=Q(1,100) and mod(z)[1]+d<8
    # wF(w)-1 = w(F(w)-F(z)) + zF(z)-1 + (w-z)F(z).
    # e**(8d)<1.09 for d<=.01.
    variation=Q(109,100)*d*(mod(sub(cmul(z,s),(1,0)))[1]+8*err+d*(abshi+err))
    E=err+variation
    assert abslo>E
    return s,abslo,abshi,E


def run():
    a,b=atan_box(Q(1,5)),atan_box(Q(1,239))
    assert Q("1.25331413731549")**2<(16*a[0]-4*b[1])/2<(16*a[1]-4*b[0])/2<Q("1.25331413731551")**2
    n=256
    d=Q(1,2*n)
    ac=Q(".747")
    da=Q(".004")
    maxK=Q(0)
    norm2=Q(0)
    minA=Q(100)
    for j in range(7*n+1):
        z=(-Q(12,5),Q(j,n))
        zs=cadd(z,(ac,0))
        s,sl,su,E=disk(z,d)
        t,tl,tu,Et=disk(zs,d+da)
        K=mod(sub(cadd(z,(Q(12,5),0)),inv(s)))[1]+d+E/(sl*(sl-E))
        maxK=max(maxK,K)
        minA=min(minA,(mod(z)[0]-d)*(sl-E))
        numerator=sub(sub((1,0),cmul(z,t)),cscale(ac,s))
        ernum=d*tu+8*Et+da*su+(ac+da)*E
        val=Q(79,100)*(mod(numerator)[1]+ernum)/((ac-da)*(sl-E))
        # Upward sum avoiding growth of denominators.
        units=10**10
        upper=Q(-(-val**2*units//1),units)
        norm2+=upper*(d if j in (0,7*n) else 2*d)
    assert maxK<Q("2.8") and minA>Q(".8")
    # High-frequency contour estimates in theorem_v1.md bound |F0| by 3.4/tau.
    # Plancherel with both half-lines gives 1/pi times the positive-frequency integral.
    total=(norm2+(Q(34,10)**2/7))/3
    assert total<4
    print(json.dumps(dict(compact_nodes=7*n+1,compact_K_up_e6=-(-maxK*10**6//1),
                          compact_A_low_e6=minA*10**6//1,compact_forcing_integral_up_e6=-(-norm2*10**6//1),
                          total_preconditioned_forcing_norm_squared_up_e6=-(-total*10**6//1)),indent=2))


if __name__=="__main__":
    run()
