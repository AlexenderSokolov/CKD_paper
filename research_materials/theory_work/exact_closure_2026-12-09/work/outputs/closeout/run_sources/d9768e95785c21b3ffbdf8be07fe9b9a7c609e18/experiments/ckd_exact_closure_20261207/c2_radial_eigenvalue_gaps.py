"""Certify physical radial spectral weights by true residual after inverse iteration."""

from decimal import Decimal, localcontext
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


def sqrt_ticks(value):
    lower=isqrt(value.numerator*GRID**2//value.denominator)
    return lower,lower+1


def covariance(matrix,weights):
    roots=[sqrt_ticks(F(1,w)) for w in weights]
    return [[product(product(roots[i],roots[j]),box)
             for j,box in enumerate(row)] for i,row in enumerate(matrix)]


def dec(q):
    return Decimal(q.numerator)/Decimal(q.denominator)


def factor(A):
    swaps=[]
    for k in range(SIZE):
        pivot=max(range(k,SIZE),key=lambda j:abs(A[j][k]))
        A[k],A[pivot]=A[pivot],A[k]
        swaps.append(pivot)
        assert A[k][k]
        for i in range(k+1,SIZE):
            A[i][k]/=A[k][k]
            for j in range(k+1,SIZE):
                A[i][j]-=A[i][k]*A[k][j]
    return swaps


def solve(A,swaps,rhs):
    vec=rhs[:]
    for k,i in enumerate(swaps):
        vec[k],vec[i]=vec[i],vec[k]
    for i in range(1,SIZE):
        vec[i]-=sum(A[i][j]*vec[j] for j in range(i))
    for i in reversed(range(SIZE)):
        vec[i]=(vec[i]-sum(A[i][j]*vec[j] for j in range(i+1,SIZE)))/A[i][i]
    return vec


def trial(boxes,shift,index):
    with localcontext() as ctx:
        ctx.prec=145
        A=[[dec(F(lo+hi,2*GRID)) for lo,hi in row] for row in boxes]
        for i in range(SIZE):
            A[i][i]-=dec(shift)
        pivots=factor(A)
        u=[Decimal(int(i==index)) for i in range(SIZE)]
        for _ in range(20):
            u=solve(A,pivots,u)
            norm=sum(v*v for v in u).sqrt()
            u=[v/norm for v in u]
    return list(map(F,u))


def dot_box(intervals,weights):
    lo=hi=F(0)
    for (a,b),w in zip(intervals,weights):
        left,right=sorted((w*a,w*b))
        lo+=left
        hi+=right
    return lo,hi


def spectral_weight(d,j,matrix,weights,boxes):
    lower,upper=find_enclosure(d,matrix,weights,j)
    degree=2*SIZE-1
    tau_sq=F(degree+2,(degree+1)*factorial(degree+1))
    defect=F(2*sqrt_ticks(tau_sq)[1],GRID)
    cut_low,cut_high=lower/2,2*upper
    assert cut_low>defect
    assert inertia(matrix,weights,cut_low-defect)==j+1
    assert inertia(matrix,weights,cut_high+defect)==j

    u=trial(boxes,(lower+upper)/2,j)
    norm_sq=sum(v*v for v in u)
    norm_lo,norm_hi=(F(n,GRID) for n in sqrt_ticks(norm_sq))
    Cu=[tuple(q/GRID for q in dot_box(row,u)) for row in boxes]
    lo,hi=dot_box(Cu,u)
    center=(lo+hi)/(2*norm_sq)
    gap=min(center-cut_low,cut_high-center)
    assert lower<=center<=upper and gap>0 and hi>0
    residual=sum(max((a-center*v)**2,(b-center*v)**2)
                 for (a,b),v in zip(Cu,u))
    residual+=tau_sq*hi  # full Fock tail bound from Cauchy-Schwarz
    amplitude_error=F(2*sqrt_ticks(residual)[1],GRID)/(gap*norm_lo)
    amplitude_low=abs(u[0])/norm_hi-amplitude_error
    amplitude_high=abs(u[0])/norm_lo+amplitude_error
    assert 0<amplitude_low<=amplitude_high
    assert amplitude_high/amplitude_low<F(1001,1000)
    wl,wh=amplitude_low**2,amplitude_high**2
    normalizer=j**(2*d+1)
    return {
        "p": 2*d, "radial_index": j,
        "true_lambda_interval": [str(lower),str(upper)],
        "true_weight_interval": [str(wl),str(wh)],
        "weight_display": [float(wl),float(wh)],
        "weight_over_lambda_j_power_p_plus_1":
            decimal_ratio(wl/(upper*normalizer),wh/(lower*normalizer)),
        "amplitude_error_upper": float(amplitude_error),
    }


def main():
    pairs=[(d,j) for d in (1,2) for j in (2,6,10)]
    report(plan=[{"phase": "weights","of": len(pairs),"unit": "spectral atoms"}])
    report(phase="weights",step=0,of=len(pairs),unit="spectral atoms")
    tested=0
    for d in (1,2):
        matrix=moments(d)
        weights=inverse_weights(d)
        boxes=covariance(matrix,weights)
        for j in (2,6,10):
            print(json.dumps(spectral_weight(d,j,matrix,weights,boxes)),flush=True)
            tested+=1
            report(step=tested,of=len(pairs),unit="spectral atoms",m={"verified_weights":tested})
    print(json.dumps({"verified_weights":tested,"finite_trial_dimension":SIZE}),flush=True)


if __name__=="__main__":
    main()
