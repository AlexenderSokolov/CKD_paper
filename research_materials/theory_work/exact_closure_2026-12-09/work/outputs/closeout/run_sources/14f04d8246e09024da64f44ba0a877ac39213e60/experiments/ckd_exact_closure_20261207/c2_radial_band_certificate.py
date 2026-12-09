"""Enclose one-octave differences of the true covariance resolvent.

For the physical unit disk, the two first angular blocks are identical.
Write C_ij = sqrt(gamma_i gamma_j) M_ij in one block, where
M_ij = integral(s**(i+j+1) exp(-s), s=0..1). The unit first-degree
target is g=e_0 in these coordinates for its spectral measure.

For a trial u solve (M + delta Gamma**(-1)) u approximately and put
f_i = u_i / sqrt(gamma_0 gamma_i). All trial expressions are rational.
If H=C+delta I then R=<g,H^-1 g> differs from 2<f,g>-<f,H f> by
<g-Hf,H^-1(g-Hf)>, bounded above by ||g-Hf||^2/delta. The tail of C f
has squared norm at most tau^2 <f,C f> from Cauchy-Schwarz on samples
and the full C1 compression tail. Decimal is used only for proposing u.
"""

from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import factorial
import json


SIZE = 30
DEGREE = 2*SIZE-1
EXACT_GRID = 10**160
PRINT_GRID = 10**12


def report(**fields):
    print("::orx:: " + json.dumps(fields), flush=True)


def floor_scaled(value, scale):
    return value.numerator*scale // value.denominator


def moment_boxes():
    terms = [F((-1)**j, factorial(j)) for j in range(182)]
    result = [None]
    for d in range(1,2*SIZE):
        total = sum(c/(d+j+1) for j,c in enumerate(terms))
        upper = total-terms[-1]/(d+len(terms))
        assert 0 < total <= upper
        result.append((F(floor_scaled(total, EXACT_GRID), EXACT_GRID),
                       F(floor_scaled(upper, EXACT_GRID)+1, EXACT_GRID)))
    return result


def dec(value):
    return Decimal(value.numerator)/Decimal(value.denominator)


def approximate_trial(matrix, gamma, delta):
    with localcontext() as ctx:
        ctx.prec = 160
        A = [[dec((lo+hi)/2) for lo,hi in row] for row in matrix]
        y = [Decimal(int(i==0)) for i in range(SIZE)]
        for i in range(SIZE):
            A[i][i] += dec(delta/gamma[i])
        for i in range(SIZE):
            pivot = A[i][i]
            assert pivot > 0
            for j in range(i+1,SIZE):
                factor = A[j][i]/pivot
                for k in range(i+1,SIZE):
                    A[j][k] -= factor*A[i][k]
                y[j] -= factor*y[i]
        u = [Decimal(0)]*SIZE
        for i in range(SIZE-1,-1,-1):
            u[i] = (y[i]-sum(A[i][j]*u[j] for j in range(i+1,SIZE)))/A[i][i]
    return list(map(F,u))


def sign_scale(box, x):
    a,b = (x*value for value in box)
    return min(a,b),max(a,b)


def add_boxes(boxes):
    lo = hi = F(0)
    for a,b in boxes:
        lo += a
        hi += b
    return lo,hi


def enclosure(matrix,gamma,delta):
    u = approximate_trial(matrix,gamma,delta)
    M_u = [add_boxes(sign_scale(box,c) for box,c in zip(row,u)) for row in matrix]
    energy_lo,energy_hi = add_boxes(sign_scale(box,c/gamma[0]) for box,c in zip(M_u,u))
    assert energy_hi > 0
    norm_squared = sum(c*c/g for c,g in zip(u,gamma))/gamma[0]
    residual_sq = F(0)
    for i,((lo,hi),g,c) in enumerate(zip(M_u,gamma,u)):
        center = int(i==0)-delta*c/g
        residual_sq += g/gamma[0] * max((center-lo)**2,(center-hi)**2)
    tau_sq = F(DEGREE+2,(DEGREE+1)*factorial(DEGREE+1))
    base = (2*u[0]/gamma[0])-delta*norm_squared
    lower = base-energy_hi
    upper = base-energy_lo+(residual_sq+tau_sq*energy_hi)/delta
    assert 0 < lower <= upper
    return lower,upper


def outward(box):
    ticks = [floor_scaled(box[0],PRINT_GRID), -floor_scaled(-box[1],PRINT_GRID)]
    return [f"{tick//PRINT_GRID}.{tick%PRINT_GRID:012d}" for tick in ticks]


def main():
    exponents = range(8,161,4)
    report(plan=[{"phase": "radial-certificates","of": len(exponents),"unit": "bands"}])
    report(phase="radial-certificates",step=0,of=len(exponents),unit="bands")
    moments = moment_boxes()
    matrix = [[moments[i+j+1] for j in range(SIZE)] for i in range(SIZE)]
    gamma = [F(1, 2**(2*i+1)*factorial(i)*factorial(i+1)) for i in range(SIZE)]
    boxes = []
    for step,t in enumerate(exponents,1):
        delta = F(1,1 << t)
        rl,rh = enclosure(matrix,gamma,delta)
        sl,sh = enclosure(matrix,gamma,delta/2)
        band = sl-rh, sh-rl
        assert 0 < band[0] <= band[1]
        assert band[1]-band[0] < F(1,10**12)
        metric = t*band[0]/rh, t*band[1]/rl
        boxes.append((t,metric))
        print(json.dumps({"exponent": t, "R": outward((rl,rh)), "increment": outward(band),
                          "scaled_increment_over_R": outward(metric)}),flush=True)
        report(step=step,of=len(exponents),unit="bands",
               m={"verified_bands":step,"scaled_increment_over_R":float(metric[0])})

    late = [entry for entry in boxes if entry[0]>=80]
    low = min(late,key=lambda entry:entry[1][1])
    high = max(late,key=lambda entry:entry[1][0])
    assert high[1][0] > low[1][1]
    print(json.dumps({"bands": len(boxes),"late_low_exponent":low[0],
                      "late_low_ratio":outward(low[1]),"late_high_exponent":high[0],
                      "late_high_ratio":outward(high[1])}),flush=True)


if __name__ == "__main__":
    main()
