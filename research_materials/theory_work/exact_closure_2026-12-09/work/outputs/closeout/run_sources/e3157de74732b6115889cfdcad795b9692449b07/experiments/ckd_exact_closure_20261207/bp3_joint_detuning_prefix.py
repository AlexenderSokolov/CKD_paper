"""Certified finite-depth response on two joint detuning-prefix paths."""

from fractions import Fraction as F
from math import floor, isqrt
import json

from bp3_near_fourth_resonance import root_for
from bp3_nonperiodic_depth import exp_box, exponent
from bp3_terminal_fourier_operator import PRINT_GRID, ceil_div, decimal_tick, report


GRID = 10**46
SCALES = (32,64,128,256)


def quotient(root, size):
    real, imag, denominator = root
    for _ in range(2):
        real, imag, denominator = real**2-imag**2, 2*real*imag, denominator**2
    powers = []
    re, im, den = 0,0,1
    for _ in range(size):
        powers.append((re*GRID//den,im*GRID//den))
        re,im,den = re*real-im*imag+den*denominator, re*imag+im*real, den*denominator
    gap_squared = F((denominator-real)**2+imag**2,denominator**2)
    return powers,gap_squared


def kernel_inputs(root, values):
    real,_,denominator = root
    a1 = F(2*real,denominator)
    state = (F(1),F(0))
    trajectory = []
    rows, masses, rhs_re, rhs_im = [],[],[],[]
    norm_defect = rhs_defect = 0
    for t,(value_re,value_im) in enumerate(values,1):
        row = []
        for source in trajectory:
            lo,hi = exp_box(exponent(state,source))
            tick = floor(lo*GRID)
            assert hi*GRID<=tick+2
            row.append(tick+1)
        row.append(GRID)
        trajectory.append(state)
        state = (a1*state[0]-state[1],state[0])
        total = sum(row)
        low_mass = total-t
        assert low_mass>0
        rows.append(row)
        masses.append(total)
        rhs_re.append(value_re*GRID//total)
        rhs_im.append(value_im*GRID//total)
        # Each q entry is within one tick. Convert normalized row-l1
        # and the two force-component errors to the same grid.
        norm_defect = max(norm_defect,ceil_div(2*t*GRID,low_mass))
        largest_value = max(abs(value_re),abs(value_im))
        error = 1+ceil_div(GRID*(total+t*largest_value),low_mass*total)
        rhs_defect = max(rhs_defect,error)
    return rows,masses,rhs_re,rhs_im,norm_defect,rhs_defect


def boxed_norm(re, im, component_error):
    center = isqrt(re**2+im**2)
    return max(0,center-2*component_error),center+1+2*component_error


def display(lo,hi):
    return [decimal_tick(lo*PRINT_GRID//GRID),decimal_tick(ceil_div(hi*PRINT_GRID,GRID))]


def scan(root, base_size, depth):
    size = base_size+3
    values,gap_squared = quotient(root,size)
    rows,masses,rhs_re,rhs_im,norm_defect,rhs_defect = kernel_inputs(root,values)
    u_re,u_im = [0]*size,[0]*size
    error = 0
    stats = [{"peak_lo":0,"peak_hi":0,"candidate_layer":0} for _ in range(4)]
    for layer in range(1,depth+1):
        largest = max(max(map(abs,u_re)),max(map(abs,u_im)))
        error = 2*error+1+rhs_defect+ceil_div(norm_defect*largest,GRID)
        # v_{j+1}=U v_j+D^-1 P b, with b the fourth-character quotient.
        u_re = [v+b-sum(q*x for q,x in zip(row,u_re))//mass
                for v,b,row,mass in zip(u_re,rhs_re,rows,masses)]
        u_im = [v+b-sum(q*x for q,x in zip(row,u_im))//mass
                for v,b,row,mass in zip(u_im,rhs_im,rows,masses)]
        for slot,s in enumerate(stats,base_size-1):
            lo,hi = boxed_norm(u_re[slot],u_im[slot],error)
            if layer==1:
                s["first_layer"] = display(lo,hi)
            if lo>s["peak_lo"]:
                s["peak_lo"],s["candidate_layer"] = lo,layer
            s["peak_hi"] = max(s["peak_hi"],hi)
    assert error*10**18<GRID
    results = []
    for slot,s in enumerate(stats,base_size-1):
        results.append({"T":slot+1,"terminal_phase":slot%4,"first_layer":s["first_layer"],
                        "peak":display(s["peak_lo"],s["peak_hi"]),"candidate_layer":s["candidate_layer"]})
    return {"base_size":base_size,"root":root,"squared_fourth_gap":str(gap_squared),
            "depths":depth,"phases":results}


def main(scales=SCALES, depth=64):
    total = 2*len(scales)
    report(plan=[{"phase":"joint-detuning","of":total,"unit":"path-scale pairs"}])
    counter = 0
    for size in scales:
        for name,parameter in (("finite_scaled_gap",size),("vanishing_scaled_gap",size**2)):
            result = scan(root_for(parameter),size,depth)
            print(json.dumps({"path":name,**result}),flush=True)
            counter += 1
            report(phase="joint-detuning",step=counter,of=total,unit="path-scale pairs",
                   m={"prefixes_enclosed":4*counter})


if __name__=="__main__":
    main()
