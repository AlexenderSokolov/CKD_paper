"""Terminal response of the fourth character approaching a four-cycle."""

from fractions import Fraction as F
from math import floor, isqrt
import json

import numpy as np

from bp3_dyadic_terminal_tail import SCALE, l1_ticks, power_norm_ticks, rescaled_product
from bp3_nonperiodic_depth import exp_box, exponent
from bp3_terminal_fourier_operator import PRINT_GRID, ceil_div, decimal_tick, report


PREFIXES = (32, 64, 128)
ROTATIONS = (1, 32, 128, 512)


def root_for(denominator):
    if denominator == 1:
        return 0, 1, 1
    numerator = denominator-1
    return (denominator**2-numerator**2, 2*denominator*numerator,
            denominator**2+numerator**2)


def physical_rows(root, length):
    real, _, denom = root
    a1 = F(2*real, denom)
    current, lag = F(1), F(0)
    states = []
    for _ in range(length):
        states.append((current, lag))
        current, lag = a1*current-lag, current
    matrix = np.zeros((length,length),dtype=np.int64)
    inverse_masses = []
    for t, query in enumerate(states):
        boxes = [exp_box(exponent(query, source)) for source in states[:t]] + [(F(1), F(1))]
        mass_low = sum(low for low,_ in boxes)
        mass_high = sum(high for _,high in boxes)
        row_ticks = []
        for s, (low,high) in enumerate(boxes):
            tick = floor(low*SCALE/mass_high)
            assert high*SCALE/mass_low <= tick+2
            row_ticks.append((SCALE if s==t else 0)-(tick+1))
        matrix[t,:t+1] = row_ticks
        mass_tick = floor(SCALE/mass_high)
        assert SCALE/mass_low <= mass_tick+2
        inverse_masses.append(mass_tick+1)
    return matrix, inverse_masses


def fourth_characters(root, length):
    real, imag, denom = root
    for _ in range(2):
        real, imag, denom = real**2-imag**2, 2*real*imag, denom**2
    rr, ii, dd = 1, 0, 1
    result = []
    for _ in range(length):
        result.append(((rr-dd)*SCALE//dd, ii*SCALE//dd))
        rr, ii, dd = rr*real-ii*imag, rr*imag+ii*real, dd*denom
    gap_squared = F((real-denom)**2+imag**2, denom**2)
    return result, gap_squared


def amplitude_box(real, imag, error):
    center = isqrt(real*real+imag*imag)
    return max(0, center-error), center+error+1


def scan(kernel, masses, chars, last_power):
    size = len(kernel)
    power = kernel.copy()
    power_error = 2*size
    partial = np.zeros(size,dtype=np.int64)
    partial[-1] = SCALE
    partial_error = 0
    constant = [0,0]
    delta = [0,0,0]
    for step in range(last_power+1):
        partial_norm = l1_ticks(partial)
        row = [int(x)*m//SCALE for x,m in zip(partial,masses)]
        row_error = partial_error+ceil_div(partial_norm,SCALE)+size
        const_center = abs(sum(row))
        constant = [max(constant[0],const_center-row_error), max(constant[1],const_center+row_error)]
        real = sum(x*a for x,(a,_) in zip(row,chars))
        imag = sum(x*b for x,(_,b) in zip(row,chars))
        # The response is on chi_4-1, whose modulus is bounded by two.
        error = 2*row_error*SCALE + 2*l1_ticks(row)
        lo,hi = amplitude_box(real,imag,error)
        if lo > delta[0]:
            delta[0], delta[2] = lo, 2**step
        delta[1] = max(delta[1],hi)
        if step == last_power:
            break
        center = power_norm_ticks(power)
        product = rescaled_product(partial,power)
        assert max(map(abs,map(int,partial)))+max(map(abs,map(int,product))) < 2**63
        partial += product
        partial_error += ceil_div(partial_error*(center+power_error)+partial_norm*power_error,SCALE)+size
        power = rescaled_product(power,power)
        power_error = ceil_div(power_error*(2*center+power_error),SCALE)+size
    return {"constant_peak":[decimal_tick(constant[0]*PRINT_GRID//SCALE),
                             decimal_tick(ceil_div(constant[1]*PRINT_GRID,SCALE))],
            "difference_peak":[decimal_tick(delta[0]*PRINT_GRID//SCALE**2),
                               decimal_tick(ceil_div(delta[1]*PRINT_GRID,SCALE**2))],
            "difference_lower_at_depth":delta[2]}


def main(rotations=ROTATIONS, prefixes=PREFIXES, last_power=13):
    total = len(rotations)*len(prefixes)
    report(plan=[{"phase":"resonant-prefixes","of":total,"unit":"rotation-prefix pairs"}])
    counter = 0
    for gap in rotations:
        root = root_for(gap)
        physical, masses = physical_rows(root,max(prefixes))
        phases, gap_squared = fourth_characters(root,max(prefixes))
        if gap_squared == 0:
            assert all(re==im==0 for re,im in phases)
        for length in prefixes:
            result = scan(physical[:length,:length],masses[:length],phases[:length],last_power)
            result.update(T=length, root=root, gap_parameter=gap, depth_limit=2**last_power,
                          squared_fourth_gap=str(gap_squared), coefficient_A1=str(F(2*root[0],root[2])))
            print(json.dumps(result),flush=True)
            counter += 1
            report(phase="resonant-prefixes",step=counter,of=total,unit="rotation-prefix pairs",
                   m={"prefixes_enclosed":counter})


if __name__=="__main__":
    main()
