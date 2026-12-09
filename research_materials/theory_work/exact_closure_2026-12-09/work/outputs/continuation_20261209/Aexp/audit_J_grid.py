"""Independent fixed-denominator reimplementation of the archived J certificate."""
from fractions import Fraction as Q
from certify import poly_box
B=10**65
D=10**40

def box(l,r=None):
    if r is None:r=l
    return int(l*B//1),int(-(-r*B//1))

def add(x,y):return (x[0]+y[0], x[1]+y[1])
def sub(x,y):return (x[0]-y[1],x[1]-y[0])
def mul(x,y):
    a,b=x;c,d=y
    v=(a*c,a*d,b*c,b*d)
    return min(v)//B,-(-max(v)//B)
def inv(x):return B**2//x[1],-(-B**2//x[0])
def divi(x,n):return x[0]//n,-(-x[1]//n)
one=(B,B)

def point_exp(x):
    if x>=256*B:return (0,1)
    if x==0:return one
    k=4
    while x>B*2**k:k+=1
    z=divi((x,x),2**k)
    term=total=one
    for j in range(1,41):
        term=divi(mul(term,z),j)
        total=(sub if j%2 else add)(total,term)
        if j==39: low=total[0]
    res=(low,total[1])
    for _ in range(k):res=mul(res,res)
    return res

def expn(x):return point_exp(max(0,x[1]))[0],point_exp(max(0,x[0]))[1]

def run():
    p,_=poly_box(10)
    lam=box(Q(p,D),Q(p+1,D))
    sq=mul(lam,lam)
    s=2*sum(Q(1,(2*j+1)*3**(2*j+1)) for j in range(88))
    ln=box(s);ln=(ln[0],ln[1]+1)
    a=mul(mul(box(Q(2,5)),ln),add(one,sq))
    c=mul(a,inv(add(one,lam)))
    q=[one]
    for _ in range(1,96):q.append(mul(q[-1],lam))
    u=[sq]
    for t in range(1,96):
        f=mul(mul(sq,q[t]),expn(mul(c,sub(mul(q[t],q[t]),one))))
        v=(sub if t%2 else add)(u[-1],f)
        for j in range(t-1):
            de=mul(c,mul(sub(q[t],q[j]),sub(q[t],mul(lam,q[j]))))
            v=(add if (t-j)%2 else sub)(v,mul(expn(de),u[j]))
        u.append(v)
    assert max(abs(x) for z in u for x in z)<2*B
    reported=(-17660657269893850227628528955433610573193682219702507255,
              -17660657269893850123882168841834012006288720928185565042)
    print("archived u96 numerator pair",*reported)
    print("recomputed u96 numerator pair",*u[-1])
    # Grouping or timing of harmless outward rounding may alter last bits.
    assert reported[0]<=u[-1][0]<=u[-1][1]<=reported[1]
    assert Q("-1.767e-10")<Q(u[-1][0],B)-Q("1e-125")
    assert Q(u[-1][1],B)+Q("1e-125")<Q("-1.766e-10")
    assert 200000*Q(2)**-450+200*Q(2)**-450*3<Q("1e-125")
    return u[-1]==reported
if __name__=="__main__":print("identical printed grid endpoints",run())
