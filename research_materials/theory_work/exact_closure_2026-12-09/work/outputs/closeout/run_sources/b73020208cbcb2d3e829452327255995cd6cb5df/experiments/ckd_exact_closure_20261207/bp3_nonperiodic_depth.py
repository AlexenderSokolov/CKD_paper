"""Enclose source and matched-row residuals on one nonperiodic ellipse."""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as F
import json
from math import floor


PREFIXES = (16, 32, 64, 128)
DEPTHS = (0, 1, 4, 8, 16, 32, 64, 128, 256, 512)
GRID = 10**196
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
        ctx.prec = 230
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


def compare_layers(matched, labels, fixed, fixed_error):
    residual = labels[:]
    error = 1
    label_maximum = ceiling_units(max(map(abs,labels)))
    rows = []
    for layer in range(DEPTHS[-1]+1):
        if layer in DEPTHS:
            for T in PREFIXES:
                pos = T-1
                rows.append({
                    "T":T, "L":layer, "N":T-1,
                    "label":display_box(labels[pos],1),
                    "matched_residual":display_box(residual[pos],error),
                    "source_residual":display_box(fixed[pos],fixed_error[pos]),
                    "gap_to_source":display_box(residual[pos]-fixed[pos],error+fixed_error[pos]),
                })
            report(phase="depth",step=layer,of=DEPTHS[-1],unit="layers",
                   m={"layers_checked":layer,"observations":len(rows)})
        if layer == DEPTHS[-1]:
            break

        previous_size = ceiling_units(max(map(abs,residual)))
        # The true I-A has infinity norm at most 2. Each normalized weight
        # and each label is within one tick of its represented value.
        error = 2*error + len(labels)*previous_size + label_maximum + 2
        residual = [old + (weights[-1]*label - sum(a*r for a,r in zip(weights,residual)))//GRID
                    for old,label,weights in zip(residual,labels,matched)]
    assert F(error+max(fixed_error),GRID) < F(1,10**23)
    return rows


def main():
    report(plan=[{"phase":"kernel","of":PREFIXES[-1],"unit":"rows"},
                 {"phase":"depth","of":DEPTHS[-1],"unit":"layers"}])
    states, physical_labels = trajectory(PREFIXES[-1])
    source, matched = kernel_rows(states)
    labels = [tick_in_box(y,y) for y in physical_labels]
    fixed,fixed_error = solve_source(source, labels)
    rows = compare_layers(matched, labels, fixed, fixed_error)
    print(json.dumps({
        "A1":str(A1),"A2":str(A2),"initial":[1,0],"G_diagonal":[2,1],
        "arithmetic":"directed exponential intervals, integer recursion and propagated error",
        "observations":rows,
    }),flush=True)


if __name__ == "__main__":
    main()
