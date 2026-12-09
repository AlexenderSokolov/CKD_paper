"""Closed real-parameter cover using exact physical rows and trigonometric interpolation."""
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import json
import subprocess

HERE=Path(__file__).resolve().parent
S=2**256
EPS_TRIG=10**64
LEFT,RIGHT=Q('1.012'),Q('1.0527')
DEPTH=9


def ceilq(x,y):
    return -(-x//y)


def atan_lower(x):
    terms=60
    v=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(terms))
    return v,v+x**(2*terms+1)/(2*terms+1)


@lru_cache(None)
def pi_lower():
    a=atan_lower(Q(1,5))
    b=atan_lower(Q(1,239))
    l,r=16*a[0]-4*b[1],16*a[1]-4*b[0]
    assert r-l<Q(1,S)
    return Q(l*S//1,S)


@lru_cache(12)
def phases(n):
    """Rounded real and imaginary parts of exp(i*pi*j/n), 0<=j<2n."""
    assert 16<n<=100000
    t=pi_lower()/n
    co=sum((-1)**j*t**(2*j)/factorial(2*j) for j in range(22))
    si=sum((-1)**j*t**(2*j+1)/factorial(2*j+1) for j in range(22))
    assert t**44/factorial(44)<Q(1,S)
    c,s=co*S//1,si*S//1
    x,y=S,0
    out=[]
    for j in range(2*n):
        out.append((x,y))
        x,y=(x*c-y*s)//S,(x*s+y*c)//S
    # Each step's phase error <5/S and each multiply rounds by <2/S.
    assert 16*n*EPS_TRIG<S
    return out


def constants():
    text=(HERE/'mesh_prefix.c').read_text()
    for k in [0,16,32,48]:
        x=Q(1,2**k)
        low=sum((-x)**j/factorial(j) for j in range(140))
        high=low+x**140/factorial(140)
        value=low*S//1
        assert value==high*S//1 and format(value,'x') in text
    low=sum(Q(2,(2*j+1)*3**(2*j+1)) for j in range(100))
    hi=low+Q(9,4*201*3**201)
    assert low*S//1==hi*S//1 and format(low*S//1,'x') in text


def partition():
    l=LEFT
    cells=[]
    while l<RIGHT:
        first=next(n for n in range(1,410) if l**(2*(n-1))*(l-1)/l>=36)
        last=first+5
        w=min(RIGHT-l,Q((Q('.07')*10**6/last)//1,10**6))
        r=l+w
        rad=min((l-1)/4,Q(45,100*last))
        assert (r+rad)**(last+1)<500 and r**(last-1)<110
        rho=1+2*rad/w
        M=500*2**(last-1)
        p=next(p for p in range(18,240) if 4*M/rho**p/(rho-1)<Q(1,10**45))
        cells.append((len(cells),l,r,first,last,p))
        l=r
    return cells


def sample_and_interpolate(binary,l,r,first,last,p):
    ph=phases(p)
    nodes=[((l+r)/2*S+(r-l)/2*ph[j][0])//1 for j in range(p+1)]
    data=''.join(f'{x} {first} {last}\n' for x in nodes)
    result=subprocess.run([binary],input=data,capture_output=True,text=True,check=True)
    values=[list(map(int,line.split())) for line in result.stdout.splitlines()]
    assert len(values)==p+1 and all(len(v)==last-first+1 for v in values)
    coeffs=[]
    for col in zip(*values):
        cs=[]
        for k in range(p+1):
            z=sum((1 if j in (0,p) else 2)*y*ph[(j*k)%(2*p)][0] for j,y in enumerate(col))
            cs.append(z//(p*S*(2 if k in (0,p) else 1)))
        coeffs.append(cs)
    return coeffs


def bounds(coeffs,p,g):
    ph=phases(2*g)
    # All coefficient and error calculations below are in signed units of 1/S.
    tab=[[[a*k**t for k,a in enumerate(cs)] for t in range(DEPTH+1)] for cs in coeffs]
    M=[[sum(map(abs,k)) for k in der] for der in tab]
    factors=[(11**j,(7*g)**j*factorial(j)) for j in range(DEPTH+1)]
    target=ceilq(S,10**41)
    minimum=S
    witnesses=[0]*len(coeffs)
    for i in range(g):
        table=[ph[((2*i+1)*k)%(4*g)] for k in range(p+1)]
        partial=[False]*len(coeffs)
        for col,der in enumerate(tab):
            # The derivative alternates signs and switches cos/sin. Only its
            # modulus enters, so these signs can be omitted.
            base=abs(sum(a*c for a,(c,s) in zip(der[0],table)))//S-ceilq(M[col][0],EPS_TRIG)
            for t in range(1,DEPTH+1):
                nn,dd=factors[t]
                lower=base-ceilq(nn*M[col][t],dd)
                if lower>target:
                    partial[col]=True
                    minimum=min(minimum,lower);witnesses[col]+=1
                    break
                if t!=DEPTH:
                    val=abs(sum(a*pair[t%2] for a,pair in zip(der[t],table)))
                    du=ceilq(val,S)+ceilq(M[col][t],EPS_TRIG)
                    base-=ceilq(nn*du,dd)
            if partial[col]:
                break
        if not any(partial):
            return None
    return minimum,witnesses


def verify_cell(task):
    binary,cell=task
    i,l,r,first,last,p=cell
    css=sample_and_interpolate(binary,l,r,first,last,p)
    for subdiv in [2,4,8,16,32,64]:
        out=bounds(css,p,subdiv*p)
        if out is not None:
            minimum,witnesses=out
            return dict(cell=i,closed=[str(l),str(r)],first=first,last=last,degree=p,
                        physical_nodes=p+1,theta_subcells=subdiv*p,witness_counts=witnesses,
                        polynomial_minimum_lower_e45=minimum*10**45//S)
    raise ArithmeticError(f'no physical separation certified on cell {cell}')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--workers',type=int,default=3)
    parser.add_argument('--cell',type=int)
    args=parser.parse_args()
    constants()
    cells=partition()
    if args.cell is not None:
        cells=[cells[args.cell]]
    with TemporaryDirectory(dir=HERE) as td:
        binary=Path(td)/'prefix'
        subprocess.run(['cc','-std=c11','-O3',str(HERE/'mesh_prefix.c'),'-lgmp','-o',str(binary)],check=True)
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            for row in pool.map(verify_cell,[(binary,c) for c in cells]):
                print(json.dumps(row),flush=True)


if __name__=='__main__':
    main()
