"""Independent degree-44 centered cardinal interpolation and interval-Horner cover.

Shares the frozen MPFI prefix executable only. No author Python imports.
Invoke with band number 11, 12 or 13. The integer matrix has one denominator.
"""
from fractions import Fraction as Q
from itertools import pairwise
from math import comb, factorial
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent
AUTHOR = HERE.parent / "Aexp"
N = 44
SCALE = 10**80
BLOCKS = {11: ("1.0621","1.0682",50,108),
          12: ("1.057","1.0621",60,119),
          13: ("1.0527","1.057",60,130)}


def centered_basis():
    denom = 2**N*factorial(N)
    matrix = []
    for j in range(N+1):
        cs = [(-1)**(N-j)*comb(N,j)]
        for k in range(N+1):
            if j == k:
                continue
            cs = [(N-2*k)*a+N*b for a,b in zip(cs+[0],[0]+cs)]
        for k in range(N+1):
            # Evaluate numerator polynomial at centered abscissa (2k-N)/N.
            y, p = 0, 1
            for c in reversed(cs):
                y = y*(2*k-N) + p*c
                p *= N
            assert y == int(j==k)*denom*N**N
        matrix.append(cs)
    return denom,list(zip(*matrix))


def sign(v):
    return 1 if v[0]>0 else (-1 if v[1]<0 else 0)


def horner(coef, a, b):
    lo = hi = 0
    for l,r in reversed(coef):
        products = [lo*a,lo*b,hi*a,hi*b]
        lo,hi = min(products)+l,max(products)+r
    return lo,hi


def interval_hull(coef):
    bounds = [horner(coef,Q(k,4),Q(k+1,4)) for k in range(-4,4)]
    return min(l for l,r in bounds),max(r for l,r in bounds)


def node_rows(points, cutoff):
    with TemporaryDirectory(dir=HERE) as td:
        binary = Path(td)/"prefix"
        subprocess.run(["cc","-O2","-std=c11",str(AUTHOR/"certified_prefix.c"),
                        "-o",str(binary),"-l:libmpfi.so.0","-l:libmpfr.so.6","-lgmp"],check=True)
        data = ''.join(f"{x} {x} {cutoff} 80 0\n" for x in points)
        proc = subprocess.run([binary],input=data,capture_output=True,text=True,check=True)
    rows = [tuple(map(int,line.split())) for line in proc.stdout.splitlines()]
    assert len(rows)==len(points) and all(len(v)==2 and v[0]<=v[1] for v in rows)
    return rows


def run(k):
    left,right,num,T = BLOCKS[k]
    left,right = Q(left),Q(right)
    width,rad = (right-left)/num,Q(1,2*T)
    M = 10**5*2**(T-1)
    assert rad <= (left-1)/12 and (right+rad)**(T+1)<10**5
    assert (2*T+3)*rad+Q(2,11)<Q(3,2)
    b = int(min((left**(2*T)-1)/6,left*(left-1)**2*left**(2*(T-2))/2))
    assert b >= 700 and b*(left**2-1)>10
    F,H = 2*right**(T+2)/2**b, Q(2*T,2**b)
    M_inf = (M+F)/(1-H)
    w = (T+1)*right**(2*T)
    dz = w*(4*F+2*H*M_inf)
    vtail = F+H*M_inf
    dtail = dz+H*(M/rad+dz)/(1-H)
    assert max(vtail,dtail)<Q(1,10**75)
    E = M*rad/(rad-width)*(3*width/(2*rad-width))**(N+1)
    Ev,Ed = E+vtail,2*E/width+dtail
    grid = [left+width*i/N for i in range(N*num+1)]
    assert grid[-1]==right
    vals = node_rows(grid,T)
    denom,mat = centered_basis()
    denominator = denom*SCALE
    expected = json.loads((AUTHOR/f"band{k}_cover.log").read_text().splitlines()[-1])["roots"]
    roots,cells = [],[]
    for cell in range(num):
        pts = vals[cell*N:cell*N+N+1]
        cs = [(sum(c*(lo if c>=0 else hi) for c,(lo,hi) in zip(row,pts)),
               sum(c*(hi if c>=0 else lo) for c,(lo,hi) in zip(row,pts))) for row in mat]
        raw = interval_hull(cs)
        vr = (raw[0]/denominator-Ev,raw[1]/denominator+Ev)
        dcs = [(j*l,j*r) for j,(l,r) in enumerate(cs) if j]
        raw = interval_hull(dcs)
        dr = (2*raw[0]/denominator/width-Ed,2*raw[1]/denominator/width+Ed)
        ends = [sign((Q(v[0],SCALE)-vtail,Q(v[1],SCALE)+vtail)) for v in (pts[0],pts[-1])]
        assert all(ends) and (sign(vr) or sign(dr)),(cell,vr,dr)
        if ends[0]!=ends[1]:
            assert not sign(vr) and sign(dr)==ends[-1]
            roots.append([str(grid[cell*N]),str(grid[(cell+1)*N]),sign(dr)])
        def outward(v):
            return [v[0]*10**30//1,-((-v[1]*10**30)//1)]
        cells.append(dict(i=cell,U_e30=outward(vr),dU_e30=outward(dr),end_signs=ends))
    assert roots==expected
    print(json.dumps(dict(band=k,T=T,r=str(rad),cells=num,nodes=len(grid),degree=N,
                          exponent_floor=b,roots=roots,cell_certificates=cells),indent=2))


if __name__=="__main__":
    run(int(sys.argv[1]))
