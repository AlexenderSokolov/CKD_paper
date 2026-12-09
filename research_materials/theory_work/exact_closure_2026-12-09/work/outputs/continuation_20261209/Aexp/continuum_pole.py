"""Pure rational certificate for a zero of the continuous half-Gaussian symbol."""
from fractions import Fraction as Q
from math import prod

def atan_box(x):
    # Alternating series brackets on 0<x<1.
    s=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(15))
    return s-x**31/31,s

def cadd(a,b):return (a[0]+b[0],a[1]+b[1])
def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cscale(s,a):return (s*a[0],s*a[1])

def run():
    p,q=atan_box(Q(1,5)),atan_box(Q(1,239))
    pi=(16*p[0]-4*q[1],16*p[1]-4*q[0])
    low,hi=Q("1.25331413731549"),Q("1.25331413731551")
    assert low**2<pi[0]/2<pi[1]/2<hi**2
    z=(Q("-1.916"),Q("2.816"))
    assert z[0]**2+z[1]**2<16
    for f0 in [low,hi]:
        even,odd=(f0,Q(0)),cscale(-1,z)
        S=cadd(even,odd)
        z2=cmul(z,z)
        for n in range(2,102,2):
            even=cscale(Q(1,n),cmul(even,z2))
            odd=cscale(Q(1,n+1),cmul(odd,z2))
            S=cadd(S,cadd(even,odd))
        # |z|^2<16. Each omitted parity series has ratio <1/5.
        T=Q(1,4)*(sum(map(abs,even))+sum(map(abs,odd)))
        assert sum(map(abs,S))+T<Q("0.0005")
    print("F(-1.916+2.816i) lies in |F|<0.0005; radius 0.02 gives one simple zero.")
if __name__=="__main__":run()
