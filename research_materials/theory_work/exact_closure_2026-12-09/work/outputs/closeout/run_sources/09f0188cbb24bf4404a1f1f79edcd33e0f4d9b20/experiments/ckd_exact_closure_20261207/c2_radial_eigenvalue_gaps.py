"""Exact count and isolation of first-angular covariance eigenvalues.

For p=2d the radius-one angular block is C_ij = c_i c_j M_ij, with
c_i^2=1/(4^i i! (d+1)_i) and M_ij=integral(u^(d+i+j) exp(-u),u=0..1)/2.
The shift C-xI is congruent to M-x*diag(c_i^(-2)). Interval Schur
complements certify its inertia without rounding any eigenvectors.
An outward full Fock tail bound then transfers each bracket by Weyl.
"""

from fractions import Fraction as F
from math import comb, factorial, isqrt
import json


SIZE=32
GRID=10**120
INDEXES=(2,3,6,7,10,11)
STEPS=18


def report(**fields):
    print("::orx:: "+json.dumps(fields),flush=True)


def ceildiv(a,b):
    return -(-a//b)


def ticks(x):
    return x.numerator*GRID//x.denominator,ceildiv(x.numerator*GRID,x.denominator)


def product(a,b):
    corners=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return min(corners)//GRID,ceildiv(max(corners),GRID)


def inverse(interval):
    lo,hi=interval
    assert lo>0 or hi<0
    return GRID**2//hi,ceildiv(GRID**2,lo)


def moments(d):
    signs=[F((-1)**j,2*factorial(j)) for j in range(146)]
    boxes=[]
    for power in range(d,d+2*SIZE-1):
        low=sum(a/(power+j+1) for j,a in enumerate(signs))
        high=low-signs[-1]/(power+len(signs))
        assert 0<low<=high
        boxes.append((ticks(low)[0],ticks(high)[1]))
    return [[boxes[i+j] for j in range(SIZE)] for i in range(SIZE)]


def inverse_weights(d):
    return [4**j*factorial(j)*(factorial(j+d)//factorial(d)) for j in range(SIZE)]


def inertia(matrix,weights,shift):
    """Only nonzero interval pivots give a certified positive count."""
    work=[row[:] for row in matrix]
    for i,q in enumerate(weights):
        low,high=ticks(shift*q)
        a,b=work[i][i]
        work[i][i]=a-high,b-low
    positive=0
    for k in range(SIZE):
        pivot=work[k][k]
        if pivot[0]<=0<=pivot[1]:
            return None
        positive+=int(pivot[0]>0)
        reciprocal=inverse(pivot)
        for i in range(k+1,SIZE):
            factor=product(work[i][k],reciprocal)
            for j in range(i,SIZE):
                a,b=work[j][i]
                lo,hi=product(factor,work[j][k])
                work[j][i]=a-hi,b-lo
    return positive


def monic_scale(d,j,weight):
    return F(1,2*weight*(2*j+d+1)*comb(2*j+d,j)**2)


def find_enclosure(d,matrix,weights,j):
    scale=monic_scale(d,j,weights[j])
    lo,hi=scale/16,scale*64
    count_lo,count_hi=inertia(matrix,weights,lo),inertia(matrix,weights,hi)
    assert count_lo is not None and count_lo>j
    assert count_hi is not None and count_hi<=j
    for _ in range(STEPS):
        shift=(lo+hi)/2
        count=inertia(matrix,weights,shift)
        if count is None:
            shift=(2*lo+hi)/3
            count=inertia(matrix,weights,shift)
        assert count is not None
        if count>j:
            lo=shift
        else:
            hi=shift
    # The compressed approximation includes total first-angular degrees <= 63.
    degree=2*SIZE-1
    tau_sq=F(degree+2,(degree+1)*factorial(degree+1))
    ticks_sq=tau_sq.numerator*GRID**2//tau_sq.denominator
    norm_defect=F(2*(isqrt(ticks_sq)+1),GRID)
    assert lo>norm_defect
    return lo-norm_defect,hi+norm_defect


def decimal_ratio(a,b):
    scale=10**10
    step=(a.numerator*scale//a.denominator,ceildiv(b.numerator*scale,b.denominator))
    return [f"{value//scale}.{value%scale:010d}" for value in step]


def main():
    total=2*len(INDEXES)
    report(plan=[{"phase": "radial-inertia","of":total,"unit":"eigenvalues"}])
    report(phase="radial-inertia",step=0,of=total,unit="eigenvalues")
    count=0
    for d in (1,2):
        matrix=moments(d)
        weights=inverse_weights(d)
        brackets={}
        for j in INDEXES:
            lo,hi=find_enclosure(d,matrix,weights,j)
            brackets[j]=lo,hi
            assert (hi-lo)/lo<F(1,25)
            count+=1
            print(json.dumps({"p":2*d,"index":j,"eigenvalue_exact_rational":[str(lo),str(hi)],
                              "eigenvalue_display":[float(lo),float(hi)]}),flush=True)
            report(step=count,of=total,unit="eigenvalues",m={"verified_eigenvalues":count})
        for j in INDEXES[::2]:
            al,ah=brackets[j]
            bl,bh=brackets[j+1]
            assert bh<al
            normalized=(j*j*bl/ah,j*j*bh/al)
            print(json.dumps({"p":2*d,"index":j,"j_squared_times_adjacent_ratio":
                              decimal_ratio(*normalized)}),flush=True)
    print(json.dumps({"eigenvalues":count,"gap_brackets":6}),flush=True)


if __name__=="__main__":
    main()
