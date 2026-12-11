from fractions import Fraction as F
from math import sqrt, isqrt

def lam(N,k):
    v=F(1)
    for r in range(k):
        v*=F(N-r,N+2+r)
    return v

for (N,k) in ((31,17),(31,4)):
    v=lam(N,k)
    print(N,k,v, float(v), sqrt(float(v)))

# integer sqrt to 9 digits
def fsq(v):
    n,d=v.numerator,v.denominator
    return sqrt(n/d)
print("lam31_17 exact =", lam(31,17), "num/den =", lam(31,17).numerator, lam(31,17).denominator)
print("sqrt lam31_17 = %.9f" % fsq(lam(31,17)))
print("sqrt lam31_4  = %.9f" % fsq(lam(31,4)))

# weight one-sided claims: weights omega(a) = (|a-N/2+u|+sqrt(N+1))/(N+1)
# min weight is 1/sqrt(D) at the center? check min over a=0..N-1 of omega
for N in (7,15,31,47,63):
    D=N+1
    for u in (0,1):
        c=F(N,2)-u
        vals=[(abs(a-c))/(D) for a in range(N)]
        # omega(a) = (|a-center| + sqrt(D))/D
        mw=min((abs(a-c)+sqrt(D))/D for a in range(N))
        print("N",N,"u",u,"min omega",mw,"1/sqrtD",1/sqrt(D),"ratio min*D^0.5",mw*sqrt(D))
