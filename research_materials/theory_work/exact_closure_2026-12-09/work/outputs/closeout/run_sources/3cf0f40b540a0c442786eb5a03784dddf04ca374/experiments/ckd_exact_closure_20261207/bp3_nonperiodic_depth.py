"""Enclose the first ideal Haar forcing preimage on a nonperiodic ellipse.

The physical angular parametrization is (cos u+3 sin u/4,5 sin u/4).
The G-energy and derivative G-energy are <=5. In the source-variable strip
|Im u|<=1/4, the modulus of q is <=exp(5/4+5*sinh(1/4)^2)<9, by completing
the square in its real exponent. The physical label has modulus <4 there.
A positive real denominator is >=exp(-10)>2^-16 both on the mesh and in
Haar average. Fourier coefficients of q and q*y have respective upper
bounds 9*exp(-|k|/4) and 36*exp(-|k|/4) by contour translation.
Only nonzero multiples of 256 remain in the quadrature difference. Accounting
for the quotient gives an error <=144*2^16 exp(-64)/(1-exp(-64)) < 2^-64.
"""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as F
import json
from math import ceil, floor, isqrt


PREFIXES = (16, 32, 64, 128, 256)
GRID = 10**34
GRID_PRINT = 10**12
A1 = F(6, 5)
A2 = F(-1)


def report(**fields):
    print("::orx:: " + json.dumps(fields), flush=True)


def trajectory(count):
    # A root of unity and its inverse would sum to an algebraic integer.
    # Here their sum is 6/5, so the rotation is nonperiodic.
    x, lag = F(1), F(0)
    states, labels = [], []
    for _ in range(count):
        label = A1*x + A2*lag
        states.append((x, lag))
        labels.append(label)
        x, lag = label, x
    assert len(set(states)) == count
    return states, labels


def exponent(query, source):
    x, lag = query
    y, past = source
    return 2*y*(x-y) + past*(lag-past)


def exp_box(value):
    if value == 0:
        return F(1), F(1)
    with localcontext() as ctx:
        ctx.prec = 65
        ctx.rounding = ROUND_FLOOR
        low_arg = Decimal(value.numerator)/Decimal(value.denominator)
        ctx.rounding = ROUND_CEILING
        high_arg = Decimal(value.numerator)/Decimal(value.denominator)
        # Decimal.exp is correctly rounded to nearest, so one adjacent value
        # on each side encloses the exponential of the directed arguments.
        return F(low_arg.exp().next_minus()), F(high_arg.exp().next_plus())


def tick_in_box(low, high):
    tick = floor((low+high)*GRID/2 + F(1,2))
    assert F(tick-1, GRID) <= low <= high <= F(tick+1, GRID)
    return tick


MESH = 256
NODE_GRID = 10**54
BOX_GRID = 10**25
QUADRATURE_ERROR = F(1,2**64)


def root_box(lo,hi,grid):
    return F(isqrt(floor(lo*grid**2)),grid),F(isqrt(floor(hi*grid**2))+1,grid)


def rounded_tick(box,grid):
    lo,hi=box
    nearest=floor((lo+hi)*grid/2+F(1,2))
    assert F(nearest-1,grid)<=lo<=hi<=F(nearest+1,grid)
    return nearest


def phase_mesh():
    cos_box=(F(-1),F(-1))
    root_grid=NODE_GRID*10**10
    for _ in range(7):
        low,high=cos_box
        sin_box=root_box((1-high)/2,(1-low)/2,root_grid)
        cos_box=root_box((1+low)/2,(1+high)/2,root_grid)
    step_cos=rounded_tick(cos_box,NODE_GRID)
    step_sin=rounded_tick(sin_box,NODE_GRID)
    real,imag=NODE_GRID,0
    points=[]
    for _ in range(MESH):
        assert max(abs(real),abs(imag)) <= 2*NODE_GRID
        points.append((F(4*real+3*imag,4*NODE_GRID),F(5*imag,4*NODE_GRID)))
        real,imag=((real*step_cos-imag*step_sin)//NODE_GRID,
                   (real*step_sin+imag*step_cos)//NODE_GRID)
    # The exact rotation preserves the Euclidean norm of accumulated error.
    # A step adds at most 8 ticks; the physical coordinate map costs <=2.
    coordinate_error=F(16*MESH,NODE_GRID)
    assert all(max(map(abs,point))+coordinate_error<2 for point in points)
    return points,coordinate_error


def product_box(first,second):
    values=[a*b for a in first for b in second]
    return min(values),max(values)


def haar_sample(query,mesh,labels,error):
    mass_low=mass_high=numerator_low=numerator_high=F(0)
    pad_low,pad_high=error
    for source,y in zip(mesh,labels,strict=True):
        lo,hi=exp_box(exponent(query,source))
        lo,hi=lo*pad_low,hi*pad_high
        mass_low+=lo
        mass_high+=hi
        a,b=product_box((lo,hi),y)
        numerator_low+=a
        numerator_high+=b
    low,high=product_box((numerator_low,numerator_high),(1/mass_high,1/mass_low))
    return low-QUADRATURE_ERROR,high+QUADRATURE_ERROR


def build_rows(states):
    mesh,error=phase_mesh()
    kernel_pad=(exp_box(-32*error)[0],exp_box(32*error)[1])
    label_error=3*error
    mesh_labels=[(A1*x+A2*lag-label_error,A1*x+A2*lag+label_error) for x,lag in mesh]
    kernel,masses,inverse_energy,averages=[],[],[],[]
    count=len(states)
    for t,state in enumerate(states):
        row=[exp_box(exponent(state,source)) for source in states[:t+1]]
        assert row[-1]==(1,1) and all(0<lo<=hi<=4 for lo,hi in row)
        kernel.append([tick_in_box(lo,hi) for lo,hi in row])
        masses.append(tuple(sum(item[i] for item in row) for i in (0,1)))
        x,lag=state
        inverse_energy.append(exp_box(-2*x*x-lag*lag))
        averages.append(haar_sample(state,mesh,mesh_labels,kernel_pad))
        if t+1 in PREFIXES:
            report(phase="haar",step=t+1,of=count,unit="rows",m={"rows_enclosed":t+1})
    return kernel,masses,inverse_energy,averages


def preimage(kernel,masses,ideals,labels):
    # Q^-1(Z P A_H y-Qy)=Q^-1(Z P A_H y)-y.
    boxes=[product_box(Z,value) for Z,value in zip(masses,ideals,strict=True)]
    rhs=[floor((lo+hi)*GRID/2+F(1,2)) for lo,hi in boxes]
    rhs_error=max(ceil(max(abs(F(v,GRID)-lo),abs(F(v,GRID)-hi))*GRID)
                  for v,(lo,hi) in zip(rhs,boxes,strict=True))
    solved=[]
    for v,row in zip(rhs,kernel,strict=True):
        solved.append(v-sum(q*u for q,u in zip(row[:-1],solved))//GRID)
    size=len(kernel)
    max_size=-(-max(map(abs,solved))//GRID)
    # Q_tilde+Q_tilde^*=I+Gram gives ||Q_tilde^-1||_2<=2.
    # M^2<=5 and e^(5/2)<13 yield ||Q^-1||_infinity<=26*size.
    error_ticks=26*size*(rhs_error+1+size*max_size)+1
    return [(F(v-y-error_ticks,GRID),F(v-y+error_ticks,GRID))
            for v,y in zip(solved,labels,strict=True)]


def display(lo,hi):
    def endpoint(ticks):
        whole,fraction=divmod(abs(ticks),GRID_PRINT)
        return f"{'-' if ticks<0 else ''}{whole}.{fraction:012d}"
    return [endpoint(floor(lo*GRID_PRINT)),endpoint(ceil(hi*GRID_PRINT))]


def prefix_values(masses,inverse_energy,values,averages):
    sum_lo=sum_hi=0
    results=[]
    for t,(Z,inv_K,value) in enumerate(zip(masses,inverse_energy,values,strict=True),1):
        root_lo,root_hi=root_box(F(t),F(t),BOX_GRID)
        magnitude_lo=0 if value[0]<=0<=value[1] else min(map(abs,value))
        magnitude_hi=max(map(abs,value))
        sum_lo+=floor(BOX_GRID*Z[0]*inv_K[0]*magnitude_lo**2/(t*root_hi))
        sum_hi+=ceil(BOX_GRID*Z[1]*inv_K[1]*magnitude_hi**2/(t*root_lo))
        if t in PREFIXES:
            lo,hi=F(sum_lo,BOX_GRID)/root_hi,F(sum_hi,BOX_GRID)/root_lo
            assert hi-lo < F(1,10**7)
            results.append({
                "T":t,"weighted_first_forcing_preimage_squared":display(lo,hi),
                "signed_haar_layer_zero_at_T":display(*averages[t-1]),
                "signed_first_forcing_preimage_at_T":display(*value),
            })
            report(phase="preimage",step=len(results),of=len(PREFIXES),unit="prefixes",
                   m={"prefixes_checked":len(results)})
    return results


def main():
    report(plan=[{"phase":"haar","of":PREFIXES[-1],"unit":"rows"},
                 {"phase":"preimage","of":len(PREFIXES),"unit":"prefixes"}])
    states,labels=trajectory(PREFIXES[-1])
    kernel,masses,inverse_energy,averages=build_rows(states)
    values=preimage(kernel,masses,averages,[tick_in_box(y,y) for y in labels])
    print(json.dumps({
        "A1":str(A1),"A2":str(A2),"initial":[1,0],"G_diagonal":[2,1],
        "mesh":MESH,"quadrature_error":str(QUADRATURE_ERROR),
        "observable":"T^(-1/2) sum Z_t |[Q^-1 Z P_T A_H y-y]_t|^2/(t^(3/2) K_tt)",
        "rows":prefix_values(masses,inverse_energy,values,averages),
    }),flush=True)


if __name__=="__main__":
    main()
