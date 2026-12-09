"""Project-independent MPFI/Bernstein continuation below the tenth band."""
from fractions import Fraction as Q
from math import ceil
from certify import rows, bernstein, sign, as_strings
import json,sys

# Base endpoints are adjacent exact decimal grid points. This component
# retains its own tail, complex-neighborhood and real-derivative estimates.
def params(l,r):
    for t in range(96,2000):
        D=Q(1,2)*l*(l-1)**2*l**(2*(t-2))
        S=(l**(2*t)-1)/6
        b=int(min(D,S))
        if b<700:continue
        assert b*(l*l-1)>10
        H=Q(2*t,2**b); F=2*r**(t+2)/2**b
        M=Q(10**5)*2**(t-1)
        rad=min((l-1)/12,Q(1,2*t))
        if (r+rad)**(t+1)>10**5:continue
        if H>=Q(1,4):continue
        m=(M+F)/(1-H)
        w=(t+1)*r**(2*t)
        Z=4*w*F+2*w*H*m
        err=max(F+H*m,Z+H*(M/rad+Z)/(1-H))
        if err<Q("1e-75"):return t,rad,M,err
    raise ArithmeticError("increase implementation range")

def use(l,r,nc,degree=40):
    l,r=Q(l),Q(r)
    t,rad,M,tail=params(l,r)
    w=(r-l)/nc
    e=M*rad/(rad-w)*(3*w/2/(rad-w/2))**(degree+1)
    assert rad>w and 2*e/w<Q("1e-12")
    pts=[l+i*w/degree for i in range(nc*degree+1)]
    # Batch cells; endpoint rows are repeated once at adjacent batches.
    roots=[]
    for j in range(0,nc,5):
        k=min(j+5,nc)
        block=pts[j*degree:k*degree+1]
        stores=rows([(x,x,t,75,0) for x in block])
        for z in range(j,k):
            i=(z-j)*degree
            samples=stores[i:i+degree+1]
            a,b=block[i],block[i+degree]
            coeff=bernstein(samples)
            v=min(u[0] for u in coeff)-e-tail,max(u[1] for u in coeff)+e+tail
            dv=(min(y[0]-x[1] for x,y in zip(coeff,coeff[1:]))*degree/w-2*e/w-tail,
                max(y[1]-x[0] for x,y in zip(coeff,coeff[1:]))*degree/w+2*e/w+tail)
            if not sign(v):
                s=sign(dv);assert s,(a,b,as_strings(v),as_strings(dv))
                signs=[sign((row[0]-tail,row[1]+tail)) for row in [samples[0],samples[-1]]]
                assert 0 not in signs
                if signs[0]!=signs[1]:
                    assert signs[-1]==s
                    roots.append([str(a),str(b),s])
            print(json.dumps(dict(range=[str(a),str(b)],U=as_strings(v),dU=as_strings(dv))),flush=True)
    print(json.dumps(dict(T=t,cells=nc,radius=str(rad),roots=roots)),flush=True)
    return roots

if __name__=="__main__":use(*sys.argv[1:3],int(sys.argv[3]))
