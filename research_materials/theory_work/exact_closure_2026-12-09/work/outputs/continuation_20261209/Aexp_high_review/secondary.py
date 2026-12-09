"""Use the pre-existing independent fixed-grid engine, at 305 digits and a new cutoff."""
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
AUTHOR = HERE.parent/"Aexp"
SOURCE = HERE.parent/"Aexp_review"/"endpoints.py"
spec = importlib.util.spec_from_file_location("fixed_grid",SOURCE)
eng = importlib.util.module_from_spec(spec)
spec.loader.exec_module(eng)
eng.DIG = 305
eng.D = 10**eng.DIG
eng.ONE = (eng.D,eng.D)
terms = 350
s = sum(Q(2,(2*j+1)*3**(2*j+1)) for j in range(terms))
eng.LN = eng.box(s,s+Q(9,4*(2*terms+1)*3**(2*terms+1)))

TIES = {11:10621691678642551484589442761431269231465,
        12:10570505752212283848816867278047539300461,
        13:10527109201475582227135069345532572152050}
TVAL = {11:118,12:129,13:140}


def sign(lo,hi):
    return 1 if lo>0 else (-1 if hi<0 else 0)


def check(k):
    D = 10**40
    p = TIES[k]
    assert p**(k+1)<(p+D)*D**k and (p+1)**(k+1)>(p+1+D)*D**k
    cells = json.loads((AUTHOR/f"band{k}_cover.log").read_text().splitlines()[-1])["roots"]
    ids = list(map(int,(AUTHOR/f"band{k}_locators.txt").read_text().split()))
    T = TVAL[k]
    results = []
    for p,(lo,hi,direction) in zip(ids,cells,strict=True):
        l,r = Q(p,10**220),Q(p+1,10**220)
        assert Q(lo)<l<r<Q(hi)
        b = int(min(l*(l-1)**2*l**(2*(T-2))/2,(l**(2*T)-1)/6))
        assert b*(l*l-1)>10 and r**(T+2)<10**5
        H,F = Q(2*T,2**b),2*r**(T+2)/2**b
        tail = F+H*(10**5*2**(T-1)+F)/(1-H)
        assert tail < Q(1,10**300)
        ends = []
        for x,sign_at_x in [(l,-direction),(r,direction)]:
            a,b = eng.finite(x,x,T,False)
            assert sign(a-tail,b+tail)==sign_at_x
            ends.append(eng.rounded((a-tail,b+tail),245))
        delta_base = Q(2,5)*(1+l*l)/(1+l)*(l-1)*(l*l-1)
        first = next(j for j in range(3,250) if delta_base*l**(2*(j-1))>=52)
        m = first-1
        X,radius,peak,K,theta = eng.finite(l,r,m,True)
        V = (X[0]-radius,X[1]+radius)
        assert sign(*V)==direction and min(map(abs,V))>Q(1,10**10)
        results.append(dict(cell=[lo,hi],m=m,sign=direction,U_endpoints_e245=ends,
            X_e22=eng.rounded(X,22),V_e22=eng.rounded(V,22),R_e22_up=-(-radius*10**22//1),
            K_e18_up=-(-K*10**18//1),theta_e12_up=-(-theta*10**12//1)))
    print(json.dumps(dict(band=k,grid_digits=eng.DIG,endpoint_rows=T,tie_lower_numerator=TIES[k],
                          tie_denominator=str(D),roots=results),indent=2))


if __name__=="__main__":
    check(int(sys.argv[1]))
