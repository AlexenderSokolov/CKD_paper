"""Adversarial certificate. Directly sum the uncompressed final fine-grid moment.

The hashed approximation vector comes from the submitted 96-layer solver. Its
error is bounded separately in the verified balance Hilbert norm. Fine kernel
and weights are independently generated without any angular interpolation.
"""
from array import array
from decimal import Decimal,localcontext
from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json,subprocess,sys,tempfile

HERE=Path(__file__).resolve().parent
AUTHOR=HERE.parent/'Bspectral'
N=192; SIZE=N*N; F=2**61; u=Q(1,F); H=2**320

def dyadic(a):return (Q(a)*H//1,-(-Q(a)*H//1))
def plus(a,b):return(a[0]+b[0],a[1]+b[1])
def minus(a,b):return(a[0]-b[1],a[1]-b[0])
def times(a,b):
    v=[x*y for x in a for y in b];return(min(v)//H,-(-max(v)//H))
def root(a):
    assert a[0]>=0
    return isqrt(a[0]*H),isqrt(a[1]*H)+1

def expbound(a):
    # Directed binary-to-decimal conversion, then exp nearest +/- one ULP.
    with localcontext() as c:
        c.prec=110
        p=c.next_minus(Decimal(a[0])/Decimal(H));q=c.next_plus(Decimal(a[1])/Decimal(H))
        return Q(c.next_minus(c.exp(p))),Q(c.next_plus(c.exp(q)))
def ticks(a):
    v=a[0]*F//1
    assert a[1]*F-v<=2
    return v

def make_tables():
    zero,one=dyadic(0),dyadic(1)
    c=dyadic(Q(1,2)) # cos(pi/3); five exact half-angles give cos(pi/96)
    for j in range(5):c=root(times(plus(c,one),dyadic(Q(1,2))))
    quadrant=[one,c]
    for j in range(2,49):quadrant.append(minus(times(times(c,dyadic(2)),quadrant[-1]),quadrant[-2]))
    def cos(j):
        j%=192
        if j>96:j=192-j
        return quadrant[j] if j<=48 else minus(zero,quadrant[96-j])
    factors=[]
    for scale in (2,Q(1,2),Q(1,4)):
        tab=[min(F,ticks(expbound(times(minus(cos(j),one),dyadic(scale))))) for j in range(192)]
        factors.extend(tab)
    w={}
    for i in range(192):
        for j in range(i+1):
            arg=minus(minus(dyadic(-4),cos(i-j)),times(dyadic(Q(1,2)),cos(i+j)))
            w[i,j]=w[j,i]=ticks(expbound(arg))
    b=[w[i,j] for i in range(192) for j in range(192)]
    return factors,b,expbound(dyadic(Q(11,2)))

def write_vectors(path,*vectors):
    with path.open('wb') as f:
        for v in vectors:array('q',v).tofile(f)
def read_vectors(path,count):
    out=[]
    with path.open('rb') as f:
        for j in range(count):
            a=array('q');a.fromfile(f,SIZE);out.append(a)
        assert not f.read(1)
    return out

def out(pair,p):return [pair[0]*10**p//1,-(-pair[1]*10**p//1)]
def upper(x,p):return -(-x*10**p//1)
def su(x):return Q(isqrt(x.numerator*H*H//x.denominator)+1,H)

def run():
    assert sys.byteorder=='little'
    sys.path.insert(0,str(AUTHOR));from proof_inputs import arrays
    fac,b,esc=make_tables()
    with tempfile.TemporaryDirectory(dir=HERE) as td:
        t=Path(td); raw=t/'original';orig=t/'candidate'; direct=t/'direct'
        write_vectors(raw,*arrays(N,53)[:4])
        subprocess.run(['c++','-O3','-std=c++17',str(AUTHOR/'grid_kernel.cpp'),'-o',t/'submitted'],check=True)
        subprocess.run([t/'submitted',raw,orig,t/'path'],stdout=subprocess.DEVNULL,check=True)
        expect='56fd1047a988803df1240ff90f11c71b15ac7bdee91541c2d15d62537b8bd984'
        assert sha256(orig.read_bytes()).hexdigest()==expect
        denold,g,agold=read_vectors(orig,3)
        write_vectors(raw,fac,b)
        subprocess.run(['c++','-O3','-std=c++17',str(HERE/'yourcheck_rows.cpp'),'-o',t/'rows'],check=True)
        subprocess.run([t/'rows',raw,orig,direct],check=True)
        dd,nn=read_vectors(direct,2)
    bm=Q(max(b),F)+2*u; m=Q(max(map(abs,g)),F)
    ed=4*u+16*u*bm
    ez=3*u+(2+16*bm)*u*m
    scale=sum(bb*d for bb,d in zip(b,dd))*Q(1,SIZE*F**2)
    mb=(scale+2*u*(max(dd)*u+ed)+bm*ed)*esc[1]
    D=Q('3.142e-13') # verified cumulative bound for submitted vector
    X=Q('.01990580');r=Q(25,32)**N; eta=14400*r+12*729*81**2*r*r;du=36*r+96*eta
    A0=sum(bb*gg*z for bb,gg,z in zip(b,g,nn))*Q(1,SIZE*F**3)
    N0=sum(bb*gg**2*d for bb,gg,d in zip(b,g,dd))*Q(1,SIZE*F**4)
    J0=A0-X*N0
    trmax=max(abs(Q(z,F)-X*Q(d*gg,F**2)) for z,d,gg in zip(nn,dd,g))
    et=ez+X*m*ed
    inner=2*u*m*(trmax+et)+bm*m*et
    jc=(esc[1]*(J0-inner),esc[0]*(J0+inner)) # both brackets negative
    assert J0+inner<0
    nh=esc[1]*(N0+2*u*m*m*(Q(max(dd),F)+ed)+bm*m*m*ed)
    q=su(nh)+D
    residual=max(abs(Q(z,F)-X*Q(d*gg,F**2))/(Q(d,F)-ed) for z,d,gg in zip(nn,dd,g))+et/(Q(min(dd),F)-ed)
    ds=2*su(mb)*residual*D+D**2
    haar=(2*q+X)*eta+eta**2+2*du*(q+eta)+du**2
    jtrue=(jc[0]-ds-haar,jc[1]+ds+haar)
    assert jtrue[1]<Q('-1.099e-19')
    # Actual agreement of the submitted compressed divisor and final action.
    compden=max(Q(abs(a-d),F) for a,d in zip(denold,dd))+ed
    compact=max(abs(Q(ag,F)-Q(z,d)) for ag,z,d in zip(agold,nn,dd))+(ez+m*ed)/(Q(min(dd),F)-ed)
    print(json.dumps(dict(evaluation='all 192^4 query-source combinations, uncompressed',fraction_bits=61,candidate_digest=expect,
        candidate_direct_J_e28=out(jc,28),true_Haar_J_e28=out(jtrue,28),direct_den_error_up_e24=upper(ed,24),
        direct_numerator_error_up_e24=upper(ez,24),compressed_den_discrepancy_up_e22=upper(compden,22),
        compressed_final_action_discrepancy_up_e20=upper(compact,20),grid_state_contribution_up_e28=upper(ds,28),haar_contribution_up_e28=upper(haar,28),
        residual_sup_up_e14=upper(residual,14),direct_balance_mass_up_e12=upper(mb,12),true_mass_lower_e24=(-jtrue[1]/X)*10**24//1),indent=2))
if __name__=='__main__':run()
