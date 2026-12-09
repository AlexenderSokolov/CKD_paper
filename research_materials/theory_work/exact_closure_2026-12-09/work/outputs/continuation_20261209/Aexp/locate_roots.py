"""Generate decimal locators for the four narrow boxes. certify_traces.py
uses only exact rational endpoints and recertifies every locator."""
from decimal import localcontext, Decimal as D
from fractions import Fraction as Q
from certify import rows

def value(x):
    l,r=rows([(Q(x),Q(x),110,197,0)])[0]
    mid=(l+r)/2
    return D(mid.numerator)/D(mid.denominator)

with localcontext() as ctx:
    ctx.prec=186
    for x in map(D,["1.0692244105","1.0707977931","1.0724562906","1.0742074268"]):
        a,b=x,x+D("1e-8")
        fa,fb=value(a),value(b)
        while abs(b-a)>D("1e-168"):
            c=b-fb*(b-a)/(fb-fa)
            a,fa,b,fb=b,fb,c,value(c)
        print(int(b*(D(10)**160)),flush=True)
