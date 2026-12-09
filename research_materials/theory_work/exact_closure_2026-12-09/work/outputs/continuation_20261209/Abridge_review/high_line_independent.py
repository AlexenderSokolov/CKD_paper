"""Independent real-integral certificate. No project imports. All enclosures are rational.

Composite Boole on [0,16] uses step 1/128. The quadrature rule is positive
and exact through degree five, so the integral and its quadrature are each
within 16*(2/128)^6*M6/720 of their common panelwise Taylor integrals.
The Gaussian times e^{-sx} has M6<=6e7; see high_review.md.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from math import isqrt
import json

S=1<<128
N=128
HORIZON=16
FREQ=512
SIG=Q(12,5)
ALPHA=Q(747,1000)
QA=Q(1,250)
QD=Q(1,2*FREQ)
def upper_mod(x,y):
    return Q(isqrt(x*x+y*y)+1,S)
def lower_mod(x,y):
    return Q(isqrt(x*x+y*y),S)
def ci(z,w):
    return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def q_mod(z):
    # Component-wise outward conversion before taking the square root.
    x,y=[-(-abs(t)*S//1) for t in z]
    return upper_mod(x,y)
def lower_qmod(z):
    x,y=[abs(t)*S//1 for t in z]
    return lower_mod(x,y)
def sub(z,w): return (z[0]-w[0],z[1]-w[1])
def cinverse(z):
    den=z[0]**2+z[1]**2
    return (z[0]/den,-z[1]/den)
def weights(c):
    with localcontext() as ctx:
        # Arguments are terminating decimals. exp is correctly rounded.
        ctx.prec=85
        c=D(c.numerator)/D(c.denominator)
        out=[]
        for j in range(16*N+1):
            x=D(j)/N
            w=(7 if j in (0,16*N) else (14,32,12,32)[j%4])
            out.append(w*int(S*(-x*x/2-c*x).exp()))
        return out
def root_step(t):
    # cos, sin from their alternating sums through degree nineteen.
    x=Q(t,N*FREQ)
    cr=Q(1); sr=-x
    c=cr; s=sr
    for j in range(1,10):
        cr= -cr*x*x/(2*j*(2*j-1)); sr=-sr*x*x/((2*j+1)*(2*j))
        c+=cr; s+=sr
    # x<=7/128; the first discarded terms are <2^-138.
    assert abs(cr)*x*x/(20*19)<Q(1,1<<138)
    return c*S//1,s*S//1
def boole(t,wa,wb):
    c,s=root_step(t); rx,ix=S,0
    ar=ai=br=bi=0
    for a,b in zip(wa,wb):
        ar+=a*rx; ai+=a*ix; br+=b*rx; bi+=b*ix
        rx,ix=(rx*c-ix*s)//S,(rx*s+ix*c)//S
    sc=Q(2,45*N*S*S)
    return ((ar*sc,ai*sc),(br*sc,bi*sc))
def disk(s,f,d):
    # For the ODE F'=sF-1 over a straight segment, |s+delta|<8.
    # The finite integral and certified rounding are within 0.00004.
    ec=Q(4,100000)
    assert Q(32*60000000,720)*Q(2,N)**6+Q(1,10**17)<ec
    v=q_mod(sub(ci(s,f),(1,0)))+8*ec+d*(q_mod(f)+ec)
    return ec+d*Q(109,100)*v
def main():
    wa=weights(-SIG); wb=weights(-SIG+ALPHA)
    Kmax=Q(0); Amin=Q(9); integr=Q(0)
    for j in range(7*FREQ+1):
        s=(-SIG,Q(j,FREQ)); vs=(s[0]+ALPHA,s[1])
        f,b=boole(j,wa,wb)
        radius=disk(s,f,QD); rb=disk(vs,b,QD+QA)
        flo=lower_qmod(f); fu=q_mod(f)
        r=cinverse(f)
        k=q_mod(sub((0,s[1]),r))+QD+radius/(flo*(flo-radius))
        A=(lower_qmod(s)-QD)*(flo-radius)
        Kmax=max(k,Kmax); Amin=min(Amin,A)
        num=sub(sub((1,0),ci(s,b)),(ALPHA*f[0],ALPHA*f[1]))
        er=QD*q_mod(b)+8*rb+QA*fu+(ALPHA+QA)*radius
        m=Q(79,100)*(q_mod(num)+er)/((ALPHA-QA)*(flo-radius))
        integr+=Q(-(-m*m*10**12//1),10**12)*(QD if j in (0,7*FREQ) else 2*QD)
    assert Kmax<Q('2.8') and Amin>Q('.8')
    all_norm2=(integr+Q('3.4')**2/7)/Q('3.14')
    assert all_norm2<Q('1.037')**2
    print(json.dumps(dict(rule='real Gaussian integrals, positive composite Boole',
        physical_quadrature_nodes=16*N+1,frequency_centers=7*FREQ+1,
        minimum_multiplier_floor_e6=Amin*10**6//1,
        shifted_resolvent_ceiling_e6=-(-Kmax*10**6//1),
        source_compact_integral_ceiling_e6=-(-integr*10**6//1),
        full_source_norm_squared_ceiling_e6=-(-all_norm2*10**6//1)),indent=2))
if __name__=='__main__': main()
