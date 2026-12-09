"""Certify all four U-roots of the tenth band and the signed second trace."""
from fractions import Fraction as Q
from pathlib import Path
from certify import HERE, rows, sign

CELLS=[("1.0692","1.0694",1,70),("1.0706","1.0708",-1,69),
       ("1.0724","1.0726",1,67),("1.0742","1.0744",-1,65)]

def negpow2(x):
    assert x>=0
    # Strict outward upper bound on 2**(-x). When x is colossal,
    # a smaller integer exponent also provides an upper bound.
    return Q(1,2**min(x.numerator//x.denominator,4000))

def signed_trace(l,r,m):
    vals=rows([(l,r,m,182,1)])[0]
    P=max(max(abs(z) for z in pair) for pair in vals[:-1])
    assert P<Q(6,5)
    X=vals[-1]
    # gamma / log 2 from A3_expanding_two_scale_separation, (2).
    cb=Q(2,5)*(1+l*l)/(1+l)
    gam=cb*(1-1/l)*(1-1/(l*l))
    A=gam*l**(2*(m-1))
    ratio=negpow2(A*(l*l-1))
    assert ratio<1
    K=negpow2(A)*(2*m*m/(1-ratio)+4/(1-ratio)**3)
    # D_n for H_n is >= gamma*q_n^2 since the minimum long jump
    # costs C*(1-l^-1)*(1-l^-2)*q_n^2 exactly.
    assert K<Q(1,4)
    # Upper bound F_m, also bounds F_(m+1).
    first=l**(2*m)/5
    assert r*negpow2(first*(l*l-1))<Q(1,2)
    F=8*r**(m+2)*negpow2(first)
    N=(P+F)/(1-K)
    delta_bar=cb*(l-1)*(l*l-1)*l**(2*(m-1))
    # log(l)>= (l-1)/l > .06.
    assert (l-1)/l>Q(6,100)
    theta=negpow2(Q(12,100)*delta_bar)
    assert theta<=Q(1,2)
    R=F+10*(m+2)*theta*negpow2(delta_bar)*N
    assert sign((X[0]-R,X[1]+R))
    return X, R

def run():
    ps=list(map(int,(HERE/"band10_locators.txt").read_text().split()))
    assert len(ps)==len(CELLS)
    for p,(a,b,d,m) in zip(ps,CELLS):
        l,r=Q(p,10**160),Q(p+1,10**160)
        assert Q(a)<l<r<Q(b)
        ends=rows([(z,z,110,190,0) for z in [l,r]])
        for e,s in zip(ends,[-d,d]):
            assert sign((e[0]-Q("1e-300"),e[1]+Q("1e-300")))==s
        X,R=signed_trace(l,r,m)
        print(f"root {str(p)[:15]}  m={m}  endpoint signs={-d:+d},{d:+d}  "
              f"X in ({float(X[0]):.15g}, {float(X[1]):.15g}), R< {float(R)*1.0000001:.9g}, "
              f"sign(V)={sign((X[0]-R,X[1]+R)):+d}",flush=True)

if __name__=="__main__": run()
