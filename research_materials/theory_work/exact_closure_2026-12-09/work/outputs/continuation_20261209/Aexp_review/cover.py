"""Rebuild the 38-cell cover via projective Lagrange cardinal polynomials.

The MPFI prefix node evaluator is shared with the author; this checker does
not import the author's Python algorithms. Outputs use integer outward units.
"""
from fractions import Fraction as Q
from itertools import pairwise
from math import comb, prod
from pathlib import Path
import json
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
AUTHOR = HERE.parent/'Aexp'
N = 40
L, R, W, RAD = (Q(s) for s in ['1.0682','1.0758','.0002','.006'])
SCALE = 10**70
TAIL = Q(1,10**85)


def nodes(points):
    with tempfile.TemporaryDirectory(dir=HERE) as td:
        exe = Path(td)/'prefix'
        subprocess.run(['cc','-O2','-std=c11',str(AUTHOR/'certified_prefix.c'),'-o',str(exe),
                        '-l:libmpfi.so.0','-l:libmpfr.so.6','-lgmp'],check=True)
        lines = ''.join(f'{x} {x} 96 70 0\n' for x in points)
        response = subprocess.run([exe],input=lines,text=True,capture_output=True,check=True)
    out = [tuple(map(int,line.split())) for line in response.stdout.splitlines()]
    assert len(out) == len(points) and all(len(v)==2 and v[0]<=v[1] for v in out)
    return out


def weights():
    matrix = [[] for _ in range(N+1)]
    for j in range(N+1):
        coefficients = [1]
        other = [k for k in range(N+1) if k!=j]
        den = prod(j-k for k in other)
        for k in other:
            coefficients = [-k*a+(N-k)*b for a,b in zip(coefficients+[0],[0]+coefficients)]
        for i,c in enumerate(coefficients):
            matrix[i].append(Q(c,den*comb(N,i)))
    assert all(sum(row)==1 for row in matrix)
    for j in range(N+1):
        x=Q(j,N)
        bern=[comb(N,i)*x**i*(1-x)**(N-i) for i in range(N+1)]
        assert all(sum(row[k]*b for row,b in zip(matrix,bern))==int(j==k) for k in range(N+1))
    return matrix


def hull(matrix,node_values,error):
    lower,upper=[],[]
    for row in matrix:
        lower.append(sum(a*(lo if a>=0 else hi) for a,(lo,hi) in zip(row,node_values))/SCALE)
        upper.append(sum(a*(hi if a>=0 else lo) for a,(lo,hi) in zip(row,node_values))/SCALE)
    return min(lower)-error, max(upper)+error


def outward(bounds,scale):
    left,right=bounds
    return [left*scale//1,-((-right*scale)//1)]


def sign(bounds):
    return 1 if bounds[0]>0 else (-1 if bounds[1]<0 else 0)


def run():
    grid=[L+i*W/N for i in range(38*N+1)]
    old=Q(15,14)-Q(1,25000)
    oldw=Q(2,25000)
    oldgrid=[old+oldw*j/N for j in range(N+1)]
    assert grid[-1]==R
    values=nodes(grid+oldgrid)
    basis=weights()
    diffs=[[N*(y-x)/W for x,y in zip(a,b)] for a,b in pairwise(basis)]
    def eps(w):return Q(10**34)*RAD/(RAD-w)*(3*w/(2*RAD-w))**(N+1)
    records=[]
    root_ids=[]
    for i in range(38):
        cell=values[N*i:N*i+N+1]
        v=hull(basis,cell,eps(W)+TAIL)
        der=hull(diffs,cell,2*eps(W)/W+TAIL)
        ends=[sign((Q(lo,SCALE)-TAIL,Q(hi,SCALE)+TAIL)) for lo,hi in [cell[0],cell[-1]]]
        assert all(ends)
        if not sign(v):
            assert sign(der)
            if ends[0]!=ends[1]:
                assert ends[-1]==sign(der)
                root_ids.append(i)
        records.append(dict(cell=i,range=[str(grid[N*i]),str(grid[N*(i+1)])],value_e20=outward(v,10**20),derivative_e15=outward(der,10**15),end_signs=ends))
    assert root_ids==[5,12,21,30]
    i_old=hull(basis,values[len(grid):],eps(oldw)+TAIL)
    assert Q('-5.083e-10')<i_old[0]<=i_old[1]<Q('-4.683e-10')
    result=dict(node_count=len(grid),degree=N,root_cell_indices=root_ids,old_I_e25=outward(i_old,10**25),cells=records)
    print(json.dumps(result,indent=2))

if __name__=='__main__':run()
