"""Enclose the weighted source fixed-point preimage on one nonperiodic ellipse."""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as F
import json
from math import floor, isqrt


PREFIXES = (16, 32, 64, 128, 256)
GRID = 10**270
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
        ctx.prec = 305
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


BOX_GRID = 10**25


def kernel_rows(states):
    source = []
    inverse_self_kernel = []
    for t,state in enumerate(states):
        row = [exp_box(exponent(state, old)) for old in states[:t+1]]
        assert row[-1] == (1,1) and all(0 < lo <= hi <= 4 for lo,hi in row)
        source.append([tick_in_box(lo,hi) for lo,hi in row])
        x,lag = state
        inverse_self_kernel.append(exp_box(-2*x*x-lag*lag))
        if t+1 in PREFIXES:
            report(phase="kernel",step=t+1,of=len(states),unit="rows",m={"kernel_rows":t+1})
    return source,inverse_self_kernel


def ceiling_units(ticks):
    return -(-ticks//GRID)


def triangular_solve(kernel, rhs, rhs_errors):
    """Solve Qx=b with diagonal one and componentwise interval errors."""
    values, errors = [], []
    error_sum, maximum = 0, 0
    for t,row in enumerate(kernel):
        value=rhs[t]-sum(q*r for q,r in zip(row[:-1],values))//GRID
        error=rhs_errors[t]+1+4*error_sum+t*ceiling_units(maximum)
        values.append(value)
        errors.append(error)
        error_sum += error
        maximum=max(maximum,abs(value))
    return values,errors


def sqrt_box(integer):
    root=isqrt(integer*BOX_GRID**2)
    return F(root,BOX_GRID),F(root+1,BOX_GRID)


def collect_preimage(kernel, fixed, fixed_errors):
    masses=[sum(row) for row in kernel]
    rhs=[mass*residual//GRID for mass,residual in zip(masses,fixed)]
    rhs_errors=[4*t*error+t*ceiling_units(abs(residual))+1
                for t,(residual,error) in enumerate(zip(fixed,fixed_errors),1)]
    return masses,triangular_solve(kernel,rhs,rhs_errors)


def display(lo, hi):
    def endpoint(ticks):
        whole, fractional=divmod(abs(ticks),GRID_PRINT)
        sign="-" if ticks<0 else ""
        return f"{sign}{whole}.{fractional:012d}"
    return [endpoint(floor(lo*GRID_PRINT)),endpoint(-floor(-hi*GRID_PRINT))]


def report_preimage(masses,inverse_self,fixed,fixed_errors,preimages,preimage_errors):
    lower_sum=upper_sum=0
    records=[]
    for t,(mass,inv_k,value,error) in enumerate(zip(masses,inverse_self,preimages,preimage_errors),1):
        sqrt_low,sqrt_high=sqrt_box(t)
        magnitude_low=F(max(0,abs(value)-error),GRID)
        magnitude_high=F(abs(value)+error,GRID)
        weight_low=F(mass-t,GRID)*inv_k[0]/t/sqrt_high
        weight_high=F(mass+t,GRID)*inv_k[1]/t/sqrt_low
        assert weight_low>0
        lower_sum+=floor(weight_low*magnitude_low**2*BOX_GRID)
        upper_sum+=-floor(-weight_high*magnitude_high**2*BOX_GRID)
        if t in PREFIXES:
            low=F(lower_sum,BOX_GRID)/sqrt_high
            high=F(upper_sum,BOX_GRID)/sqrt_low
            assert high-low < F(1,10**17)
            recorded_fixed=display(F(fixed[t-1]-fixed_errors[t-1],GRID),
                                   F(fixed[t-1]+fixed_errors[t-1],GRID))
            records.append({"T":t,"N":t-1,"weighted_preimage_squared":display(low,high),
                            "source_residual":recorded_fixed})
            report(phase="preimage",step=len(records),of=len(PREFIXES),unit="prefixes",
                   m={"prefixes_checked":len(records)})
    return records


def main():
    report(plan=[{"phase":"kernel","of":PREFIXES[-1],"unit":"rows"},
                 {"phase":"preimage","of":len(PREFIXES),"unit":"prefixes"}])
    states,labels=trajectory(PREFIXES[-1])
    kernel,inverse_self=kernel_rows(states)
    rhs=[tick_in_box(y,y) for y in labels]
    fixed,fixed_errors=triangular_solve(kernel,rhs,[1]*len(rhs))
    masses,(preimages,preimage_errors)=collect_preimage(kernel,fixed,fixed_errors)
    rows=report_preimage(masses,inverse_self,fixed,fixed_errors,preimages,preimage_errors)
    print(json.dumps({"A1":str(A1),"A2":str(A2),"initial":[1,0],"G_diagonal":[2,1],
                      "observable":"T^(-1/2) sum Z_t |Q^-1(Z r_star)_t|^2/(t^(3/2) K_tt)",
                      "rows":rows}),flush=True)


if __name__=="__main__":
    main()
