"""Certify weighted quadratic forms of the actual joint-detuning tail blocks."""

from fractions import Fraction as F
from math import floor, pi
import json

import numpy as np

from bp3_dyadic_terminal_tail import SCALE, power_norm_ticks, rescaled_product
from bp3_joint_detuning_discrete_tail import operator_and_weights
from bp3_joint_detuning_prefix import GRID, kernel_inputs
from bp3_near_fourth_resonance import root_for
from bp3_nonperiodic_depth import exp_box
from bp3_terminal_fourier_operator import ceil_div, report


DETUNINGS = (1.0,pi/2)
SIZES = (64,128,256)
TAIL_START = 16
SHIFTS = (0,6)
DAMPINGS = (0,2,4)


def energy_boxes(root,size):
    a1 = F(2*root[0],root[2])
    x,y = F(1),F(0)
    boxes = []
    for _ in range(size):
        boxes.append(exp_box(2*x*x+y*y))
        x,y = a1*x-y,x
    return boxes


def weight_ticks(masses, energies, start, shift, damping):
    size = len(masses)
    decay = F(size-damping,size)
    weights = []
    for t in range(start,size+1):
        z = masses[t-1]
        energy_lo,energy_hi = energies[t-1]
        # The weight is Z_t*(1-damping/T)^(t-start)/(K_tt*(t-shift)).
        rational = decay**(t-start)*SCALE/(GRID*(t-shift))
        lo,hi = rational*(z-t)/energy_hi,rational*(z+t)/energy_lo
        tick = floor(lo)
        assert hi<=tick+2
        weights.append(tick+1)
    return weights


def quadratic_form(operator, weights):
    dimension = len(operator)
    assert max(abs(int(operator.min())),abs(int(operator.max())))<=2*SCALE
    weighted = np.array([[w*int(v)//SCALE for v in row]
                         for w,row in zip(weights,operator)],dtype=np.int64)
    form = np.diag(np.array(weights,dtype=np.int64))-rescaled_product(operator.T,weighted)
    form = (form+form.T)//2
    # ||U_exact||_max <= 1, ||U_tick/S||_max <= 2. Each input box
    # has one tick of error. Bound entry errors before summing the row.
    products = dimension*(ceil_div(3*max(weights)+1,SCALE)+2)
    rounded = 2*dimension+3
    return form,dimension*(products+rounded)


def certify(form,error):
    n = len(form)
    numeric = form.astype(float)/SCALE
    try:
        lower = np.linalg.cholesky(numeric)
    except np.linalg.LinAlgError:
        _,basis = np.linalg.eigh(numeric)
        v = [round(x*SCALE) for x in basis[:,0]]
        square = sum(x*x for x in v)
        numerator = sum(v[i]*sum(int(q)*x for q,x in zip(row,v)) for i,row in enumerate(form))
        upper = F(numerator+error*square,SCALE*square)
        return {"certificate":"negative" if upper<0 else "unresolved",
                "rayleigh_upper":str(upper)}
    mapping = np.array(np.rint(np.linalg.solve(lower,np.eye(n))*SCALE),dtype=np.int64)
    transformed = rescaled_product(rescaled_product(mapping,form),mapping.T)
    norm,transpose_norm = power_norm_ticks(mapping),power_norm_ticks(mapping.T)
    gain_error = ceil_div(error*norm*transpose_norm,SCALE**2)
    rounding_error = ceil_div(n*transpose_norm,SCALE)+n
    dd = min(int(row[i])-sum(abs(int(v)) for j,v in enumerate(row) if j!=i)
             for i,row in enumerate(transformed))
    margin = F(dd-gain_error-rounding_error,SCALE)
    # The unrounded matrix is symmetric. Strict positive row dominance
    # certifies positivity there, and therefore also before congruence.
    return {"certificate":"positive" if margin>0 else "unresolved",
            "congruence_margin_lower":str(margin)}


def case(detuning,size,start,shifts=SHIFTS,dampings=DAMPINGS):
    root = root_for(round(size/detuning))
    rows,masses,*_ = kernel_inputs(root,[(0,0)]*size)
    operator,_,_ = operator_and_weights(root,rows,masses)
    energies = energy_boxes(root,size)
    tail = operator[start-1:,start-1:].copy()
    for shift in shifts:
        for damping in dampings:
            weights = weight_ticks(masses,energies,start,shift,damping)
            quadratic,error = quadratic_form(tail,weights)
            yield {"detuning":detuning,"T":size,"tail_start":start,"shift":shift,
                   "damping":damping,"weight_range":[str(F(min(weights)-1,SCALE)),
                                                    str(F(max(weights)+1,SCALE))],
                   "matrix_error_upper":str(F(error,SCALE)),**certify(quadratic,error)}


def main(detunings=DETUNINGS,sizes=SIZES,start=TAIL_START):
    total = len(detunings)*len(sizes)*len(SHIFTS)*len(DAMPINGS)
    report(plan=[{"phase":"harmonic-weights","of":total,"unit":"weight certificates"}])
    index = 0
    for detuning in detunings:
        for size in sizes:
            for record in case(detuning,size,start):
                print(json.dumps(record),flush=True)
                index += 1
                report(phase="harmonic-weights",step=index,of=total,unit="weight certificates",
                       m={"weights_checked":index})


if __name__=="__main__":
    main()
