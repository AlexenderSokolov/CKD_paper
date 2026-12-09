"""Certify critical weighted contraction or expansion on causal tail blocks."""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as F
import json
from math import floor


PREFIXES = (32, 64, 96, 128)
GRID = 10**28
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
        ctx.prec = 55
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


WINDOWS = ((9,32),(9,64),(17,96),(9,128))
SHIFTS = (0,2,8)


def build_operators(states):
    propagated,mass_ranges,inverse_self = [], [], []
    for t,x in enumerate(states,1):
        boxes=[exp_box(exponent(x,y)) for y in states[:t]]
        mass=(sum(row[0] for row in boxes),sum(row[1] for row in boxes))
        assert boxes[-1]==(1,1)
        ticks=[tick_in_box(a/mass[1],b/mass[0]) for a,b in boxes]
        propagated.append([(GRID if s==t else 0)-a for s,a in enumerate(ticks,1)])
        mass_ranges.append(mass)
        current,lag=x
        inverse_self.append(exp_box(-2*current*current-lag*lag))
        if t in PREFIXES:
            report(phase="physical-kernel",step=t,of=len(states),unit="rows",
                   m={"kernel_rows":t})
    return propagated,mass_ranges,inverse_self


def weighted_slack(U,weights):
    n=len(weights)
    result=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            diagonal=weights[i] if i==j else 0
            product=sum(weights[t]*U[t][i]*U[t][j] for t in range(i,n))
            value=diagonal-product//(GRID*GRID)
            result[i][j]=result[j][i]=value
    # At most one tick in each weight and U entry, plus one tick in
    # assembling an entry. The spectral norm is bounded by the row sums.
    weight_cap=1+max(weights)//GRID
    shift=n*(2+n*(1+3*weight_cap))
    return result,shift


def first_nonpositive_leading_minor(a,shift):
    """Use symmetric fraction-free elimination on a shifted integer matrix."""
    matrix=[row[:] for row in a]
    n=len(matrix)
    for i in range(n):
        matrix[i][i]+=shift
    previous=1
    for k in range(n):
        pivot=matrix[k][k]
        if pivot<=0:
            return k+1,(pivot>0)-(pivot<0)
        for i in range(k+1,n):
            for j in range(k+1,i+1):
                numerator=pivot*matrix[i][j]-matrix[i][k]*matrix[j][k]
                value,remainder=divmod(numerator,previous)
                assert remainder==0
                matrix[i][j]=matrix[j][i]=value
        previous=pivot
    return None,1


def certify_case(propagated,mass_ranges,inverse_self,start,end,c):
    tail=[row[start-1:] for row in propagated[start-1:end]]
    weights=[tick_in_box(mass_ranges[t-1][0]*inverse_self[t-1][0]/(t-c),
                         mass_ranges[t-1][1]*inverse_self[t-1][1]/(t-c))
             for t in range(start,end+1)]
    matrix,ticks=weighted_slack(tail,weights)
    lower_index,lower_sign=first_nonpositive_leading_minor(matrix,-ticks)
    if lower_index is None:
        outcome,upper_index,upper_sign="contractive",None,None
    else:
        upper_index,upper_sign=first_nonpositive_leading_minor(matrix,ticks)
        outcome="expansive" if upper_sign<0 else "rounding_inconclusive"
    return {"first_slot":start,"last_slot":end,"shift_c":c,"result":outcome,
            "matrix_error_upper":str(F(ticks,GRID)),
            "lower_shift_first_nonpositive":lower_index,"lower_shift_sign":lower_sign,
            "upper_shift_first_nonpositive":upper_index,"upper_shift_sign":upper_sign}


def main():
    count=len(WINDOWS)*len(SHIFTS)
    report(plan=[{"phase":"physical-kernel","of":PREFIXES[-1],"unit":"rows"},
                 {"phase":"tail-inertia","of":count,"unit":"weight-window pairs"}])
    states,_=trajectory(PREFIXES[-1])
    U,masses,self_kernel=build_operators(states)
    results=[]
    for start,end in WINDOWS:
        for c in SHIFTS:
            results.append(certify_case(U,masses,self_kernel,start,end,c))
            report(phase="tail-inertia",step=len(results),of=count,unit="weight-window pairs",
                   m={"pairs_checked":len(results)})
    print(json.dumps({
        "A1":str(A1),"A2":str(A2),"initial":[1,0],"G_diagonal":[2,1],
        "weight":"Z_t/[K_tt (t-c)]","tail_block_uses_full_prefix_denominator":True,
        "rows":results,
    }), flush=True)


if __name__ == "__main__":
    main()
