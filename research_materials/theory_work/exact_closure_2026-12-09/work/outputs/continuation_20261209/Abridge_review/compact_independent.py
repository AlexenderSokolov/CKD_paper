"""Chebyshev zeros (shifted sampling) plus a global first derivative cover.
Uses the author's rational cell endpoints only. Independent C prefix engine.
Run: python3 -B compact_independent.py --workers 4 > compact_independent.jsonl
"""
from fractions import Fraction as Q
from math import factorial
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory
from concurrent.futures import ProcessPoolExecutor
import json,subprocess,argparse

HERE=Path(__file__).resolve().parent
S=1<<256
def arctan(x):
    v=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(64))
    return v,v+x**129/129
a,b=arctan(Q(1,5)),arctan(Q(1,239))
PI=(16*a[0]-4*b[1])*S//1
assert (16*a[1]-4*b[0])*S//1==PI
@lru_cache(200000)
def positive_cos(index,den):
    # [0,pi/2] with 48 terms. Rounding of x^2 and the term recurrence
    # accumulates <210/S; the tail is less than 1/S. Use 500/S globally.
    x=PI*index//den
    v=x*x//S
    term=S
    value=S
    for j in range(1,48):
        term=term*v//(S*(2*j-1)*(2*j))
        value+=(-1 if j%2 else 1)*term
        if term==0:break
    return value
def cosunit(index,den):
    j=index%(2*den)
    if j>den: j=2*den-j
    if 2*j>den: return -positive_cos(den-j,den)
    return positive_cos(j,den)
def header():
    l=sum(Q(2,3**(2*j+1)*(2*j+1)) for j in range(100))
    assert (l+Q(9,4*201*3**201))*S//1==l*S//1
    out=[l*S//1]
    for k in (8,24,40):
        x=Q(1,2**k)
        lo=sum((-x)**j/factorial(j) for j in range(44))
        assert lo*S//1==(lo+x**44/factorial(44))*S//1
        out.append(lo*S//1)
    return ' '.join(map(str,out))+'\n'
def covers(coeffs):
    # |P'| <= sum k|a_k| everywhere. Adaptive dyadic theta cells cover [0,pi].
    w=[sum(k*abs(a) for k,a in enumerate(v)) for v in coeffs]
    l1=[sum(map(abs,v)) for v in coeffs]
    stack=[(0,1)]; nums=[0,0]; worst=S; maxparts=0
    while stack:
        j,g=stack.pop()
        phases=[cosunit((2*j+1)*k,2*g) for k in range(len(coeffs[0]))]
        for i,col in enumerate(coeffs):
            # P at center units S, slope times half-width <= (11/7g)*w.
            val=abs(sum(x*y for x,y in zip(col,phases)))//S
            val-=(500*l1[i]+S-1)//S+(11*w[i]+7*g-1)//(7*g)
            if val*10**39>S:
                nums[i]+=1; worst=min(worst,val); maxparts=max(maxparts,g); break
        else:
            assert g<2**22, 'uniform derivative bound insufficient at this scale'
            stack.extend(((2*j,2*g),(2*j+1,2*g)))
    return nums,worst*10**45//S,maxparts
def process(args):
    exe,key,l,r=args
    first=next(n for n in range(1,410) if l**(2*n-2)*(l-1)/l>=36)
    T=first+1
    rad=min((l-1)/4,Q(45,100*T))
    assert (r+rad)**(T+1)<500 and r**(T-1)<110
    rho=1+2*rad/(r-l); mass=500*2**(T-1)
    # Higher accuracy target than the frozen proof; do not reuse degrees.
    n=next(k for k in range(16,260) if 4*mass*rho**(1-k)/(rho-1)<Q(1,10**47))
    nodes=[((l+r)*S+(r-l)*cosunit(2*j+1,2*n))//2 for j in range(n)]
    # These are roots of T_n, thus disjoint from an endpoint-including grid.
    assert all(l< Q(t,S)<r for t in nodes)
    inp=header()+''.join(f'{v} {first}\n' for v in nodes)
    out=subprocess.run([exe],input=inp,text=True,capture_output=True,check=True)
    data=[tuple(map(int,row.split())) for row in out.stdout.splitlines()]
    assert len(data)==n and all(len(a)==2 for a in data)
    coeffs=[]
    for values in zip(*data):
        coeffs.append([(2 if k else 1)*sum(b*cosunit((2*j+1)*k,2*n) for j,b in enumerate(values))//(n*S) for k in range(n)])
    counts,worst,parts=covers(coeffs)
    return dict(cell=key,closed=[str(l),str(r)],indices=[first,first+1],nodes=n,
                leaves=sum(counts),witness_counts=counts,max_dyadic_denominator=parts,
                polynomial_lower_floor_e45=worst)
def main():
    options=argparse.ArgumentParser()
    options.add_argument('--workers',type=int,default=4)
    options.add_argument('--cell',type=int)
    args=options.parse_args()
    cells=[json.loads(x)['closed'] for x in (HERE.parent/'Abridge'/'compact.log').read_text().splitlines()]
    cells=[tuple(map(Q,z)) for z in cells]
    assert cells[0][0]==Q('1.012') and cells[-1][1]==Q('1.0527')
    assert all(l<r and (i==0 or l==cells[i-1][1]) for i,(l,r) in enumerate(cells))
    with TemporaryDirectory(dir=HERE) as td:
        exe=Path(td)/'solve'
        subprocess.run(['cc','-std=c11','-Wall','-Wextra','-O3',str(HERE/'independent_prefix.c'),'-lgmp','-o',str(exe)],check=True)
        jobs=[(exe,i,l,r) for i,(l,r) in enumerate(cells) if args.cell is None or i==args.cell]
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            for row in pool.map(process,jobs): print(json.dumps(row),flush=True)
if __name__=='__main__':main()
