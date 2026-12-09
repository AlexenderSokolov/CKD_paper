"""Independent integer-grid evaluation of root signs and secondary traces.

The only nonrational primitive is correctly rounded decimal exp (plus one
ulp each way). ln(2) is bounded independently by the atanh series. Kernels
use powers of the lag, not differences of the full physical slots.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
DIG=245
D=10**DIG
ONE=(D,D)
ZERO=(0,0)

def box(l,r=None):
    if r is None:r=l
    return (Q(l)*D//1,-(-Q(r)*D//1))
def plus(x,y):return (x[0]+y[0],x[1]+y[1])
def minus(x,y):return (x[0]-y[1],x[1]-y[0])
def times(x,y):
    if x[0]>=0 and y[0]>=0: p,q=x[0]*y[0],x[1]*y[1]
    else:
        products=[a*b for a in x for b in y];p,q=min(products),max(products)
    return (p//D,-(-q//D))
def inverse(x):
    assert x[0]>0
    return (D**2//x[1],-(-D**2//x[0]))
def exp_point(a):
    # exp(-3*DIG)<10^-DIG since e^3>10. Underflow is impossible otherwise.
    if a < -3*DIG*D:return (0,1)
    if not a:return ONE
    with localcontext() as ctx:
        ctx.prec=DIG+20
        assert len(str(abs(a)))<=ctx.prec
        x=Decimal(a).scaleb(-DIG)
        v=ctx.exp(x)
        return box(Q(ctx.next_minus(v)),Q(ctx.next_plus(v)))
def exp_interval(x):return exp_point(x[0])[0],exp_point(x[1])[1]
def minus_exp(x):return exp_interval((-x[1],-x[0]))

# 2 sum_{j=0}^infty 3^{-(2j+1)}/(2j+1); tail < first omitted times 9/8.
terms=270
s=2*sum(Q(1,(2*j+1)*3**(2*j+1)) for j in range(terms))
LN=box(s,s+Q(9,4*(2*terms+1)*3**(2*terms+1)))

def finite(l,r,tmax,trace):
    z=box(l,r)
    powers=[ONE]
    for _ in range(2*tmax):powers.append(times(powers[-1],z))
    c=times(times(box(Q(2,5)),LN),times(plus(ONE,powers[2]),inverse(plus(ONE,z))))
    u=[];v=[]
    # A lag-k coefficient factors as C q_s^2 (z^k-1)(z^k-z).
    lag=[times(c,times(minus(x,ONE),minus(x,z))) for x in powers[:tmax]]
    xi=times(c,times(z,minus(z,ONE)))
    for t in range(tmax): # zero-based slot
        source=times(powers[t+2],minus_exp(times(c,minus(powers[2*t],ONE))))
        val=source if t%2==0 else minus(ZERO,source)
        if t:val=plus(val,u[-1])
        for k in range(2,t+1):
            s=t-k
            weighted=times(u[s],minus_exp(times(lag[k],powers[2*s])))
            val=(minus if k%2==0 else plus)(val,weighted)
        u.append(val)
        if trace:v.append(times(val,exp_interval(times(xi,minus(powers[2*t],ONE)))))
    if not trace:return Q(u[-1][0],D),Q(u[-1][1],D)
    ds=times(c,times(minus(z,ONE),times(minus(powers[2],ONE),powers[2*(tmax-1)])))
    d=minus_exp(ds)
    gap=minus(v[-1],times(d,v[-2]))
    peak=Q(max(abs(x) for pair in v for x in pair),D)
    a=times(c,times(minus(ONE,inverse(z)),times(minus(ONE,inverse(powers[2])),powers[2*(tmax-1)])))
    ratio=Q(minus_exp(times(a,minus(powers[2],ONE)))[1],D)
    t=tmax
    k_bound=(Q(minus_exp(a)[1],D)*(t**2/(1-ratio)+2*t*ratio/(1-ratio)**2+ratio*(1+ratio)/(1-ratio)**3))
    log_h_lower=box((l-1)/l)
    theta=Q(minus_exp(times(times(box(2),log_h_lower),ds))[1],D)
    b=times(LN,times(powers[2*t],box(Q(1,5))))
    assert r*Q(minus_exp(times(b,minus(powers[2],ONE)))[1],D)<Q(1,2)
    force=8*r**(t+2)*Q(minus_exp(b)[1],D)
    assert theta<Q(1,2) and k_bound<Q(1,4) and peak<Q(6,5)
    radius=force+10*(t+2)*theta*Q(d[1],D)*(peak+force)/(1-k_bound)
    return (Q(gap[0],D),Q(gap[1],D)),radius,peak,k_bound,theta

def rounded(v,p):return [v[0]*10**p//1,-(-v[1]*10**p//1)]

def run():
    ts=[]
    for j,p in [(10,10682971889208412763694295883238782820936),(9,10757660660868371580595995241652758206925)]:
        a,b=Q(p,10**40),Q(p+1,10**40)
        assert a**(j+1)<1+a and b**(j+1)>1+b
        u=finite(a,b,96,False)
        v=(u[0]-Q('1e-85'),u[1]+Q('1e-85'))
        assert v[1]<0
        ts.append(dict(k=j,p=p,U_e25=rounded(v,25)))
    roots=[]
    numerators=map(int,(HERE.parent/'Aexp/band10_locators.txt').read_text().split())
    for p,(m,sign,vmin,vmax,rmax) in zip(numerators,[
        (70,1,'7.154e-6','7.156e-6','5.85e-12'),(69,-1,'-9.445e-6','-9.443e-6','1.81e-13'),
        (67,1,'1.249e-5','1.250e-5','3.53e-13'),(65,-1,'-1.657e-5','-1.655e-5','6.87e-13')],strict=True):
        l,r=Q(p,10**160),Q(p+1,10**160)
        signed=[]
        for z,s in [(l,-sign),(r,sign)]:
            a,b=finite(z,z,110,False)
            a-=Q('1e-300');b+=Q('1e-300')
            assert a>0 if s==1 else b<0
            signed.append(rounded((a,b),180))
        X,radius,peak,k,theta=finite(l,r,m,True)
        assert Q(vmin)<X[0]<=X[1]<Q(vmax) and radius<Q(rmax)
        enclosure=(X[0]-radius,X[1]+radius)
        assert enclosure[0]>0 if sign==1 else enclosure[1]<0
        roots.append(dict(p=p,m=m,U_endpoint_e180=signed,X_e20=rounded(X,20),V_e20=rounded(enclosure,20),R_up_e20=-(-radius*10**20//1),K_up_e18=-(-k*10**18//1),theta_up_e9=-(-theta*10**9//1),prefix_peak_up_e7=-(-peak*10**7//1)))
    print(json.dumps(dict(grid_digits=DIG,ties=ts,roots=roots),indent=2))

if __name__=='__main__':run()
