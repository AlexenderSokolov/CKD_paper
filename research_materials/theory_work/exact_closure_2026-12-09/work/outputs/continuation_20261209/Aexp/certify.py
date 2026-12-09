"""A3.4 tenth band certificate. Run python3 -B certify.py in this directory."""
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
from decimal import Decimal as Dec, localcontext
import argparse, json, os, subprocess, sys, tempfile

HERE=Path(__file__).resolve().parent
POLY_D=10**40
ND=40
ORDER=ND+1
LEFT=Q("1.0682")
RIGHT=Q("1.0758")
STEP=Q(1,200000)
WIDTH=ND*STEP
RAD=Q(6,1000)
MAG=10**34
BINARY=None

def get_binary():
    global BINARY
    if BINARY is None:
        folder=tempfile.TemporaryDirectory(prefix="ckd_a3_")
        # Keep the temporary directory alive until process exit.
        get_binary.folder=folder
        BINARY=Path(folder.name)/"prefix"
        subprocess.run(["cc","-std=c11","-O2",str(HERE/"certified_prefix.c"),"-o",str(BINARY),
                        "-l:libmpfi.so.0","-l:libmpfr.so.6","-lgmp"],check=True)
    return BINARY

def rows(requests):
    data="".join(f"{Q(l)} {Q(r)} {T:d} {d:d} {tr:d}\n" for l,r,T,d,tr in requests)
    result=subprocess.run([get_binary()],input=data,text=True,capture_output=True,check=True)
    lines=result.stdout.splitlines()
    assert len(lines)==len(requests),result.stderr
    out=[]
    for line,(_,_,T,d,tr) in zip(lines,requests):
        ints=list(map(int,line.split()))
        assert len(ints)==2*(T+1 if tr else 1)
        vals=[(Q(x,10**d),Q(y,10**d)) for x,y in zip(ints[::2],ints[1::2])]
        assert all(x<=y for x,y in vals)
        out.append(vals if tr else vals[0])
    return out

def poly_box(k):
    lo,hi=POLY_D,2*POLY_D
    while hi-lo>1:
        m=(lo+hi)//2
        if m**(k+1)>(m+POLY_D)*POLY_D**k: hi=m
        else: lo=m
    assert lo**(k+1)<(lo+POLY_D)*POLY_D**k
    assert hi**(k+1)>(hi+POLY_D)*POLY_D**k
    return lo,hi

def add(x,y):
    return x[0]+y[0],x[1]+y[1]

def sub(x,y):
    return x[0]-y[1], x[1]-y[0]

def scale(a,x):
    l,r=a*x[0],a*x[1]
    return (l,r) if a>=0 else (r,l)

def bernstein(nodes):
    n=len(nodes)-1
    # Newton expansion in x where node j has x=j/n, followed by an
    # exact power-to-Bernstein change of basis.
    poly=[(Q(0),Q(0)) for _ in nodes]
    term=[Q(1)]
    differences=nodes
    for k in range(n+1):
        for j,c in enumerate(term):
            poly[j]=add(poly[j],scale(c,differences[0]))
        if k<n:
            following=[Q(0)]*(len(term)+1)
            for j,c in enumerate(term):
                following[j]-=c*k/(k+1)
                following[j+1]+=c*n/(k+1)
            term=following
            differences=[sub(y,x) for x,y in zip(differences,differences[1:])]
    return [tuple(sum(scale(Q(comb(i,j),comb(n,j)),poly[j])[p] for j in range(i+1))
                  for p in (0,1)) for i in range(n+1)]

def envelope(lo,hi,nodes):
    width=hi-lo
    assert width<=WIDTH
    eps=Q(MAG)*RAD/(RAD-width)*((3*width/2)/(RAD-width/2))**len(nodes)
    tail=Q(1,10**85)
    b=bernstein(nodes)
    eps0=eps+tail
    eps1=2*eps/width+tail
    vr=min(l for l,r in b)-eps0, max(r for l,r in b)+eps0
    db=[scale(Q(len(b)-1)/width,sub(y,x)) for x,y in zip(b,b[1:])]
    dr=min(l for l,r in db)-eps1,max(r for l,r in db)+eps1
    return vr,dr

def sign(pair):
    return 1 if pair[0]>0 else -1 if pair[1]<0 else 0

def as_strings(pair):
    return [f"{float(x):.13g}" for x in pair]

def audit_old():
    p10,q10=poly_box(10)
    assert p10==10682971889208412763694295883238782820936
    p9,q9=poly_box(9)
    J=(Q(p10,POLY_D),Q(q10,POLY_D))
    I=(Q(15,14)-Q(1,25000),Q(15,14)+Q(1,25000))
    assert LEFT<J[0]<J[1]<I[0]<I[1]<Q(p9,POLY_D)<Q(q9,POLY_D)<RIGHT
    v=rows([(*J,96,64,0)])[0]
    assert Q("-1.767e-10")<v[0]-Q("1e-85")<=v[1]+Q("1e-85")<Q("-1.766e-10")
    nodes=[I[0]+(I[1]-I[0])*i/ND for i in range(ND+1)]
    V,_=envelope(*I,rows([(s,s,96,68,0) for s in nodes]))
    assert Q("-5.20e-10")<V[0]<=V[1]<Q("-4.18e-10")
    print(json.dumps(dict(mu10=p10,mu9=p9,J_u96=as_strings(v),I_U=as_strings(V))),flush=True)

def cover():
    points=[LEFT+i*STEP for i in range(int((RIGHT-LEFT)/STEP)+1)]
    data=rows([(s,s,96,70,0) for s in points])
    crossing=[]
    tail=Q("1e-85")
    for i in range(0,len(points)-1,ND):
        l,r=points[i],points[i+ND]
        v,d=envelope(l,r,data[i:i+ND+1])
        vs,ds=sign(v),sign(d)
        print(json.dumps(dict(range=[str(l),str(r)],U=as_strings(v),dU=as_strings(d))),flush=True)
        if not vs:
            assert ds, (l,r)
            a,b=[sign((z[0]-tail,z[1]+tail)) for z in [data[i],data[i+ND]]]
            assert a*b!=0
            if a!=b:
                assert ds==b
                crossing.append((l,r,ds))
    expected=[(Q(a),Q(b),d) for a,b,d in [("1.0692","1.0694",1),("1.0706","1.0708",-1),
                ("1.0724","1.0726",1),("1.0742","1.0744",-1)]]
    assert crossing==expected
    print("ROOT CELLS",[(str(l),str(r),s) for l,r,s in crossing],flush=True)
    return crossing

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("component",choices=["audit","cover","all"])
    a=parser.parse_args()
    if a.component in ("audit","all"): audit_old()
    if a.component in ("cover","all"): cover()
