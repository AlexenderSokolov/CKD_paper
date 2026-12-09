"""Certified tails beyond fixed depths on actual joint-detuning prefixes."""

from fractions import Fraction as F
from math import ceil, floor, isqrt, pi
import json

import numpy as np

from bp3_dyadic_terminal_tail import SCALE, max_abs, rescaled_product
from bp3_joint_detuning_prefix import GRID, kernel_inputs, quotient
from bp3_near_fourth_resonance import root_for
from bp3_nonperiodic_depth import exp_box
from bp3_periodic_ramp_limit import WEIGHT_GRID, ceil_sqrt
from bp3_terminal_fourier_operator import PRINT_GRID, ceil_div, decimal_tick, report


SIZES = (64,128,256)
DETUNINGS = (1.0,pi/2)


def source_solution(rows,values):
    real,imag = [],[]
    l1_size = residual_squares = 0
    for row,(rhs_real,rhs_imag) in zip(rows,values):
        # The final entry is the unit diagonal, excluded by the shorter paths.
        x = rhs_real-sum(q*v for q,v in zip(row,real))//GRID
        y = rhs_imag-sum(q*v for q,v in zip(row,imag))//GRID
        defect = 4+ceil_div(l1_size,GRID)
        residual_squares += defect**2
        real.append(x)
        imag.append(y)
        l1_size += abs(x)+abs(y)
    # Diagonal similarity to normalized Fock Gram gives the inverse bound 26.
    radius = ceil_div(26*ceil_sqrt(residual_squares)*SCALE,GRID)+1
    matrix = np.array([[x*SCALE//GRID,y*SCALE//GRID] for x,y in zip(real,imag)],dtype=np.int64)
    return matrix,radius


def operator_and_weights(root, rows, masses):
    length = len(rows)
    a1 = F(2*root[0],root[2])
    state = F(1),F(0)
    operator = np.zeros((length,length),dtype=np.int64)
    omega_lo = omega_hi = WEIGHT_GRID
    weights_hi = []
    for index,(q,mass) in enumerate(zip(rows,masses),1):
        lo,hi = mass-index,mass+index
        approximations = []
        for col,value in enumerate(q,1):
            tick = max(0,value-1)*SCALE//hi
            assert (value+1)*SCALE<=(tick+2)*lo
            approximations.append((SCALE if col==index else 0)-(tick+1))
        operator[index-1,:index] = approximations
        energy = 2*state[0]**2+state[1]**2
        assert energy<=5
        dlo,dhi = exp_box(energy)
        weight_lo = omega_lo*lo//ceil(dhi*GRID)
        weights_hi.append(ceil_div(omega_hi*hi,floor(dlo*GRID)))
        if index==1:
            omega_lo = omega_hi = WEIGHT_GRID//2
        else:
            assert lo>GRID
            omega_lo = omega_lo*(lo-GRID)//lo
            omega_hi = ceil_div(omega_hi*(hi-GRID),hi)
        state = a1*state[0]-state[1],state[0]
    assert weight_lo>0
    return operator,weights_hi,weight_lo


def output(ticks, upper):
    num = ticks*PRINT_GRID
    return decimal_tick(ceil_div(num,SCALE) if upper else num//SCALE)


def scan(detuning,size,depths):
    parameter = round(size/detuning)
    root = root_for(parameter)
    rhs,gap2 = quotient(root,size)
    rows,masses,*_ = kernel_inputs(root,rhs)
    state,initial_error = source_solution(rows,rhs)
    operator,weights_hi,last_lo = operator_and_weights(root,rows,masses)
    transfer = ceil_sqrt(ceil_div(sum(weights_hi),last_lo))
    result = []
    checkpoints = set(depths)
    accumulated = initial_error
    for depth in range(1,max(depths)+1):
        # The exact U is non-expansive in the weighted norm. The local
        # infinity defect has a rounding tick plus at most T entry ticks.
        accumulated += 1+ceil_div(size*max_abs(state),SCALE)
        state = rescaled_product(operator,state)
        if depth not in checkpoints:
            continue
        component_error = accumulated*transfer
        x,y = map(int,state[-1])
        center = isqrt(x*x+y*y)
        total = sum(w*(int(x)**2+int(y)**2) for w,(x,y) in zip(weights_hi,state))
        all_later = ceil_sqrt(ceil_div(total,last_lo))+2*component_error
        result.append({"depth":depth,"terminal_transient":[output(max(0,center-2*component_error),False),
                                                           output(center+2*component_error+1,True)],
                       "all_later_terminal_upper":output(all_later,True)})
    return {"detuning":detuning,"T":size,"root":root,"squared_fourth_gap":str(gap2),
            "weighted_to_terminal_factor_upper":transfer,"checkpoints":result}


def main(detunings=DETUNINGS,sizes=SIZES):
    total = len(detunings)*len(sizes)
    report(plan=[{"phase":"certified-tail-cases","of":total,"unit":"detuning-prefix pairs"}])
    count = 0
    for detuning in detunings:
        for size in sizes:
            row = scan(detuning,size,(64,128,4*size,16*size))
            print(json.dumps(row,allow_nan=False),flush=True)
            count += 1
            report(phase="certified-tail-cases",step=count,of=total,unit="detuning-prefix pairs",
                   m={"cases_completed":count})


if __name__=="__main__":
    main()
