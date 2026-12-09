"""Enclose the propagated source fixed-point term on one nonperiodic ellipse."""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as F
import json
from math import floor


PREFIXES = (16, 32, 64, 128, 256)
MAX_LAYER = 256
GRID = 10**300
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
        ctx.prec = 335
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


def kernel_rows(states):
    source, matched = [], []
    count = len(states)
    for t, state in enumerate(states):
        row = [exp_box(exponent(state, old)) for old in states[:t+1]]
        assert row[-1] == (1, 1) and all(0 < low <= high <= 4 for low, high in row)
        lo_mass, hi_mass = (sum(x[k] for x in row) for k in (0, 1))
        qticks = [tick_in_box(low, high) for low, high in row]
        aticks = [tick_in_box(low/hi_mass, high/lo_mass) for low, high in row]
        source.append(qticks)
        matched.append(aticks)
        if t+1 in PREFIXES:
            report(phase="kernel", step=t+1, of=count, unit="rows", m={"kernel_rows":t+1})
    return source, matched


def ceiling_units(ticks):
    return -(-ticks//GRID)


def solve_source(kernel, labels):
    residuals, errors = [], []
    accumulated_error = maximum = 0
    for t, row in enumerate(kernel):
        value = labels[t] - sum(q*r for q,r in zip(row[:-1], residuals))//GRID
        # The unknown source weights are at most 4. Each tick rounding,
        # coefficient error and prior residual error is enclosed separately.
        error = 2 + 4*accumulated_error + t*ceiling_units(maximum)
        residuals.append(value)
        errors.append(error)
        accumulated_error += error
        maximum = max(maximum, abs(value))
    return residuals, errors


def display_box(value, error):
    lower = (value-error)*GRID_PRINT//GRID
    upper = -(-(value+error)*GRID_PRINT//GRID)

    def endpoint(tick):
        sign = "-" if tick < 0 else ""
        integer, digits = divmod(abs(tick),GRID_PRINT)
        return f"{sign}{integer}.{digits:012d}"

    return [endpoint(lower), endpoint(upper)]


def compare_layers(matched, fixed, fixed_error):
    value = fixed[:]
    error = max(fixed_error)
    by_prefix = {T: [] for T in PREFIXES}
    for layer in range(MAX_LAYER+1):
        for T in PREFIXES:
            x = value[T-1]
            absolute_bounds = (max(0,abs(x)-error),abs(x)+error)
            by_prefix[T].append((absolute_bounds,layer,x,error))
        if layer in (0,8,32,128,MAX_LAYER):
            report(phase="propagation",step=layer,of=MAX_LAYER,unit="layers",
                   m={"depths_checked":layer+1})
        if layer == MAX_LAYER:
            break
        # True U=I-A has induced maximum norm at most 2. Each coefficient
        # of A is enclosed to one tick and each product sum is rounded once.
        error = 2*error + len(matched)*ceiling_units(max(map(abs,value))) + 1
        value = [old-sum(a*r for a,r in zip(row,value))//GRID
                 for old,row in zip(value,matched)]
    assert F(error,GRID) < F(1,10**23)

    records = []
    for T, rows in by_prefix.items():
        lower = max(box[0] for box,_,_,_ in rows)
        upper = max(box[1] for box,_,_,_ in rows)
        best_layers = [layer for box,layer,_,_ in rows if box[1] >= lower]
        best = max(rows,key=lambda r:r[0][0])
        _,layer,point,err = best
        initial_value, initial_error = rows[0][2:]
        terminal_value, terminal_error = rows[-1][2:]
        records.append({
            "T":T,"N":T-1,"last_layer":MAX_LAYER,
            "max_magnitude":display_box((lower+upper)//2,(upper-lower+1)//2),
            "candidate_maximizing_layers":best_layers,
            "signed_value_at_best_lower_bound":display_box(point,err),
            "source_residual":display_box(initial_value,initial_error),
            "signed_value_at_last_layer":display_box(terminal_value,terminal_error),
        })
    return records


def main():
    report(plan=[{"phase":"kernel","of":PREFIXES[-1],"unit":"rows"},
                 {"phase":"propagation","of":MAX_LAYER,"unit":"layers"}])
    states, physical_labels = trajectory(PREFIXES[-1])
    source, matched = kernel_rows(states)
    labels = [tick_in_box(y,y) for y in physical_labels]
    fixed,fixed_error = solve_source(source, labels)
    rows = compare_layers(matched, fixed, fixed_error)
    print(json.dumps({
       "A1":str(A1),"A2":str(A2),"initial":[1,0],"G_diagonal":[2,1],
       "observable":"[(I-A)^L r_star]_T","depths":MAX_LAYER+1,"rows":rows,
    }),flush=True)


if __name__ == "__main__":
    main()
