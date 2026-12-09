"""New Chebyshev-zero covers of legacy primary signs/slopes, independent
physical-prefix exclusions at all 23 candidate boxes, and all band joins."""
from ast import parse,literal_eval,Assign,Name
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
from functools import lru_cache
from decimal import Decimal as D,localcontext
from concurrent.futures import ProcessPoolExecutor
import json,subprocess
from compact_independent import S,cosunit,header
HERE=Path(__file__).resolve().parent
WORK=HERE.parents[2]; CHECK=WORK/'outputs/checks'
def literal(name,script):
    for node in parse((CHECK/script).read_text()).body:
        if isinstance(node,Assign) and isinstance(node.targets[0],Name) and node.targets[0].id==name:
            return literal_eval(node.value)
    raise KeyError(name)
def specs():
    out=literal('BANDS','A3_higher_lag_certificate.py')
    out[7]=literal('SPEC','A3_near_one_certificate.py')
    out[8]=literal('SPEC','A3_k_ge_8_certificate.py')
    return out
def prefix(exe,nodes,T):
    text=header()+''.join(f'{x} {T}\n' for x in nodes)
    p=subprocess.run([exe],input=text,text=True,capture_output=True,check=True)
    data=[list(map(int,t.split())) for t in p.stdout.splitlines()]
    assert len(data)==len(nodes) and all(len(t)==T and max(map(abs,t))<10*S for t in data)
    return data
def bounds_domain(l,r,T):
    d=min((l-1)/4,Q(1,4*T)); M=(r+d)**(T+1)*2**(T-1)
    assert r**(T-1)<9999 and M/d<Q(10**32)
    return d,M
def tail(L,T,p,M,d):
    # Uses crude complex prefix bounds M and M/d without supposing the
    # true real prefix and its derivative are below 4 and 20.
    B=2*(1+L*L)/5
    DD=B*L*(L-1)**2*L**(2*(T-2))
    assert B*(L**(2*T)-1)/(1+L)>p and DD>p and DD*(L*L-1)>8 and B*(L-1)*L**(2*T)>8
    F=Q(2**(T+3),2**p); H=Q(2*(T-1),2**p); w=(T+1)*4**T
    U=(M+F)/(1-H)
    Dmax=(M/d+3*w*F+2*w*H*U)/(1-H)
    return F+H*U,3*w*F+2*w*H*U+H*Dmax
def interpolate(exe,l,r,T,allcols=False):
    d,M=bounds_domain(l,r,T); rho=1+2*d/(r-l)
    n=10
    while True:
        a=Q(1,rho)
        # sum_{k>=n} k^2 a^k
        t=a**n*(n*n/(1-a)+2*n*a/(1-a)**2+a*(1+a)/(1-a)**3)
        if 8*M*t/(r-l)<Q(1,10**24): break
        n+=1;assert n<300
    nodes=[((l+r)*S+(r-l)*cosunit(2*j+1,2*n))//2 for j in range(n)]
    vals=prefix(exe,nodes,T)
    phases=[[cosunit((2*j+1)*k,2*n) for j in range(n)] for k in range(n)]
    polys=[]
    for t in (range(T) if allcols else [T-1]):
        polys.append([(2 if k else 1)*sum(v[t]*u for v,u in zip(vals,p))//(n*S) for k,p in enumerate(phases)])
    # node error <1e-33; DCT coefficients <3e-33, hence real derivative
    # error <= 2(n^3)*3e-33 / width plus analytic 1e-24.
    ev=Q(1,10**24)+n*Q(3,10**33)
    ed=Q(1,10**24)+2*n**3*Q(3,10**33)/(r-l)
    return n,polys,ev,ed
def derivative(col):
    # x derivative of T_k at cos(theta); U_{k-1} decomposes into cosines.
    return [(1 if j==0 else 2)*sum(k*col[k] for k in range(j+1,len(col),2)) for j in range(len(col)-1)]
def certsign(cs,level,sign):
    w=sum(k*abs(a) for k,a in enumerate(cs)); l1=sum(map(abs,cs))
    stack=[(0,1)]; leaves=0; least=None
    while stack:
        j,g=stack.pop()
        pc=sum(a*cosunit(k*(2*j+1),2*g) for k,a in enumerate(cs))*sign//S
        lo=Q(pc,S)-Q(500*l1,S*S)-Q(11*w,7*g*S)
        if lo>level: leaves+=1;least=lo if least is None else min(lo,least)
        else:
            assert g<2**22,('cannot certify',sign,float(lo),float(level))
            stack.extend(((2*j,2*g),(2*j+1,2*g)))
    return leaves,least-level
def real_expu(x):
    scale=10**70
    if x< -200:return Q(1,scale)
    assert x<=0
    with localcontext() as c:
        c.prec=90; v=(D(x.numerator)/D(x.denominator)).exp()
        return Q(int(v*scale)+2,scale)
def extrema(l,r,n):return (l**n,r**n)
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sub(x,y): return (x[0]-y[1],x[1]-y[0])
def mul(x,y):
    c=[a*b for a in x for b in y];return min(c),max(c)
def wr(x):return (x,x)
def seam(exe,l,r,k,m):
    D,M=bounds_domain(l,r,m+1)
    n,polys,err,_=interpolate(exe,l,r,m+1,True)
    uu=[None]
    for cs in polys:
        st=Q(sum(map(abs,cs[1:])),S)+err
        uu.append((Q(cs[0],S)-st,Q(cs[0],S)+st))
    def valbound(a):return max(abs(a[0]),abs(a[1]))
    def lowerabs(a):
        return max(0,a[0],-a[1])
    l2=(Q('.69314718055994530941723212145817656'),Q('.69314718055994530941723212145817658'))
    lg=sum(Q(2,3**(2*j+1)*(2*j+1)) for j in range(50))
    assert l2[0]<lg and lg+Q(9,4*101*3**101)<l2[1]
    a=mul(mul(wr(Q(2,5)),l2),add(wr(1),extrema(l,r,2)))
    C=mul(a,(1/(1+r),1/(1+l)))
    def F(j):
        x=(1/r**j,1/l**j);return mul(x,sub(wr(1),x))
    n0=m+k;v=mul(a,extrema(l,r,2*(n0-1)))
    def si(i):return mul(C,sub(extrema(l,r,2*(i-1)),wr(1)))
    def factor(j):
        return (r if k-j<0 else l)**(k-j),(l if k-j<0 else r)**(k-j)
    fk=F(k)
    gm=r**k*real_expu(-mul(v,fk)[0]);cut=k+12
    for j in range(1,cut+1):
        if j!=k:gm+=factor(j)[1]*real_expu(-mul(v,sub(fk,F(j)))[0])
    gm+=factor(cut)[1]/(l-1)*real_expu(-mul(v,sub(fk,F(cut+1)))[0])
    assert gm<1
    rm=r**(n0+1)*real_expu(-add(si(m),mul(v,fk))[0])
    for i in range(1,m):
        delta=add(sub(si(m),si(i)),mul(v,sub(fk,F(n0-i))))
        rm+=valbound(uu[i])*real_expu(-delta[0])
    x=lowerabs(uu[m])*(1-gm)-rm
    test=mul(mul(a,sub((l,r),wr(1))),extrema(l,r,2*(m-1)))
    y=lowerabs(uu[m+1])*(1-gm)-rm*r*real_expu(-test[0])
    assert x>Q('8.27e-10') and (k<7 or y>Q('8.55e-11')),(k,m,float(x),float(y))
    return (n,float(x),float(y),1 if uu[m][0]>0 else -1,1 if uu[m+1][0]>0 else -1)
def primary_task(job):
    exe,k,spec=job
    L,T,p,ranges,roots,tie=spec
    L=Q(L);co=[];leaves=0
    prev=None
    for left,right,goal in ranges:
        l,r=Q(left),Q(right);assert (prev is None or l==prev);prev=r
        d,M=bounds_domain(l,r,T); et,etd=tail(L,T,p,M,d)
        N,P,err,errd=interpolate(exe,l,r,T)
        if abs(goal)==1: cs=P[0]; lev=err+et
        else: cs=derivative(P[0]);lev=(r-l)/2*(errd+etd)
        count,margin=certsign(cs,lev,1 if goal>0 else -1);leaves+=count
        co.append({'interval':[left,right],'goal':goal,'points':N,'leaves':count,'margin_floor_e20':margin*10**20//1})
    rt=[]
    for left,right,sign,m,usign,*_ in roots:
        l,r=Q(left),Q(right)
        assert sum(Q(x)<l<r<Q(y) and g==2*sign for x,y,g in ranges)==1
        d,M=bounds_domain(l,r,T);et,_=tail(L,T,p,M,d)
        vals=prefix(exe,[l*S//1,r*S//1],T)
        assert min(-sign*vals[0][-1],sign*vals[1][-1])/Q(S)>et+Q(1,10**33)
        n,first,second,u1,u2=seam(exe,l,r,k,m);assert u1==usign
        rt.append(dict(box=[left,right],m=m,points=n,first_margin=first,first_physical_seam_sign=(-1)**(m-1)*u1,
                       second_margin=second if k>=7 else None,second_physical_seam_sign=(-1)**m*u2 if k>=7 else None))
    tl,tr,tg=tie;lo,hi=Q(tl),Q(tr)
    assert lo**(k+1)-lo-1<0<hi**(k+1)-hi-1
    assert any(Q(x)<lo<hi<Q(y) and goal==tg for x,y,goal in ranges)
    top=Q(ranges[-1][1])
    assert (top==Q('1.6') if k==2 else top**k>1+top)
    return dict(k=k,primary_cover=co,root_exclusions=rt,continuous_leaves=leaves)
def main():
    ss=specs()
    with TemporaryDirectory(dir=HERE) as tmp:
        exe=Path(tmp)/'prefix'
        subprocess.run(['cc','-Wall','-std=c11','-O3',str(HERE/'primary_prefix.c'),'-lgmp','-o',str(exe)],check=True)
        with ProcessPoolExecutor(max_workers=5) as pool:
            for data in pool.map(primary_task,[(exe,k,ss[k]) for k in range(2,9)]):
                print(json.dumps(data),flush=True)
if __name__=='__main__':main()
