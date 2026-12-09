"""Four-cycle response to the limiting fourth-character difference quotient."""

from fractions import Fraction as F
from math import isqrt
import json

from bp3_nonperiodic_depth import exp_box, exponent
from bp3_terminal_fourier_operator import PRINT_GRID, ceil_div, decimal_tick, report


SCALE = 10**32
WEIGHT_GRID = 10**80
PREFIXES = (64, 65, 66, 67, 256, 257, 258, 259, 1021, 1022, 1023, 1024)
STATES = ((1, 0), (0, 1), (-1, 0), (0, -1))


def ceil_sqrt(value):
    return isqrt(value-1)+1 if value else 0


def bounds(value):
    low,high = exp_box(F(value))
    return (low*SCALE).__floor__(), (high*SCALE).__ceil__()


def setup(length):
    kernel = []
    for query in STATES:
        row = []
        for source in STATES:
            power = exponent(query,source)
            if power == 0:
                row.append(SCALE)
            else:
                lo,hi = bounds(power)
                assert hi-lo<=2
                row.append(lo+1)
        kernel.append(row)
    diagonal = [bounds(2*x*x+y*y) for x,y in STATES]
    counts = [0]*4
    masses, weight_lo, weight_hi = [], [], []
    omega_lo = omega_hi = WEIGHT_GRID
    for i in range(length):
        phase = i%4
        counts[phase] += 1
        center = sum(q*n for q,n in zip(kernel[phase],counts))
        lo,hi = center-(i+1),center+(i+1)
        masses.append(center)
        energy_lo,energy_hi = diagonal[phase]
        weight_lo.append(omega_lo*lo//energy_hi)
        weight_hi.append(ceil_div(omega_hi*hi,energy_lo))
        if i==0:
            omega_lo = omega_hi = WEIGHT_GRID//2
        else:
            assert lo>SCALE
            omega_lo = omega_lo*(lo-SCALE)//lo
            omega_hi = ceil_div(omega_hi*(hi-SCALE),hi)
        assert weight_lo[-1]>0
    return kernel,masses,weight_lo,weight_hi


def initial_solution(kernel, length):
    coefficients = [0]*4
    path = []
    used_l1 = 0
    max_defect = 0
    for i in range(length):
        phase = i%4
        previous = sum(q*v for q,v in zip(kernel[phase],coefficients))
        value = i*SCALE - previous//SCALE
        max_defect = max(max_defect,1+ceil_div(used_l1,SCALE))
        coefficients[phase] += value
        path.append(value)
        used_l1 += abs(value)
    # The similarity to the normalized Fock Gram inverse gives ||Q^-1||_2 <= 26.
    return path,26*ceil_sqrt(length)*max_defect


def advance(row, kernel, masses):
    c = [0]*4
    result = []
    append = result.append
    for i,(value,mass) in enumerate(zip(row,masses)):
        phase = i%4
        c[phase] += value
        a,b,d,e = kernel[phase]
        append(value-(a*c[0]+b*c[1]+d*c[2]+e*c[3])//mass)
    return result


def main(prefixes=PREFIXES, last_depth=12288):
    length = max(prefixes)
    kernel,masses,weight_lo,weight_hi = setup(length)
    initial,initial_error = initial_solution(kernel,length)
    ratios = [ceil_sqrt(ceil_div(sum(weight_hi[:t]),weight_lo[t-1])) for t in prefixes]
    frozen = [{"lo":0,"hi":0,"candidate_layer":0} for _ in prefixes]
    approximate = initial.copy()
    summed_defects = 0
    report(plan=[{"phase":"ramp-propagation","of":last_depth,"unit":"integer layers"}])
    for layer in range(1,last_depth+1):
        # Row-normalization perturbation is bounded by 2*max(q-error)/min(q).
        # All actual q_G are >= exp(-4)>1/55 on the fixed four-cycle.
        local = 1+ceil_div(110*max(map(abs,approximate)),SCALE)
        summed_defects += local
        approximate = advance(approximate,kernel,masses)
        for t,ratio,stats in zip(prefixes,ratios,frozen):
            # The diagonal weighted norm makes the exact U nonexpansive.
            error = initial_error+ratio*(initial_error+summed_defects)
            center = abs(initial[t-1]-approximate[t-1])
            lower = max(0,center-error)
            if lower>stats["lo"]:
                stats["lo"],stats["candidate_layer"] = lower,layer
            stats["hi"] = max(stats["hi"],center+error)
        if layer%128==0 or layer==last_depth:
            report(phase="ramp-propagation",step=layer,of=last_depth,unit="integer layers",
                   m={"prefixes_enclosed":len(prefixes) if layer==last_depth else 0})
    weighted_squares = []
    total = 0
    for value,weight in zip(approximate,weight_hi):
        total += weight*value**2
        weighted_squares.append(total)
    for t,ratio,stats in zip(prefixes,ratios,frozen):
        eventual_error = (ceil_sqrt(ceil_div(weighted_squares[t-1],weight_lo[t-1]))
                          +ratio*(initial_error+summed_defects))
        fixed_center = abs(initial[t-1])
        later_upper = fixed_center+initial_error+eventual_error
        print(json.dumps({
            "T":t,"terminal_phase":(t-1)%4,"depths":last_depth,
            "dense_peak":[decimal_tick(stats["lo"]*PRINT_GRID//SCALE),
                          decimal_tick(ceil_div(stats["hi"]*PRINT_GRID,SCALE))],
            "candidate_layer":stats["candidate_layer"],
            "fixed_point_abs":[decimal_tick(max(0,fixed_center-initial_error)*PRINT_GRID//SCALE),
                               decimal_tick(ceil_div((fixed_center+initial_error)*PRINT_GRID,SCALE))],
            "later_upper":decimal_tick(ceil_div(later_upper*PRINT_GRID,SCALE)),
            "all_depth_upper":decimal_tick(ceil_div(max(stats["hi"],later_upper)*PRINT_GRID,SCALE)),
        }),flush=True)


if __name__=="__main__":
    main()
