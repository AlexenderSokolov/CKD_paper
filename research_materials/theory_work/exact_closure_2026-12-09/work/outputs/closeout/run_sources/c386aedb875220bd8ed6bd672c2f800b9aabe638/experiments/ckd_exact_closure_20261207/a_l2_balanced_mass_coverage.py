"""Probe balanced spectral mass coverage for the fixed physical A1 orbit.

The orbit has alpha=(sqrt(2)-1, 2-sqrt(3)) and white radii 1. With
b_n=2**(-n)/n!, p_(i,j)=exp(-2)*I_i(1)*I_j(1), the log mass exceeds
log(exp(-2)*b_i*b_j) by at most 1/(4(i+1))+1/(4(j+1)). Examine positive
indices (i,j) with i+j=degree. The common leading factorial mass of
the center at the next degree defines the bottom of each tested range.

Phase screening uses exact integer square-root and nearest-integer
enclosures. The omitted background denominator is bounded by the same
power-weighted factorial tail as the physical lower-bound proof. The
mass selection and reported decimal log gaps are a floating diagnostic.
"""

from fractions import Fraction
from functools import cache
import json
from math import factorial, isqrt, log


DEGREES = (32, 64, 128, 256, 512, 1024, 2048, 4096)
PHASE_GRID = 10**40
SQRT2 = isqrt(2*PHASE_GRID**2)
SQRT3 = isqrt(3*PHASE_GRID**2)
ARC_DENOMINATOR = 4096


def radial_tail_cap(degree, radius):
    # sum_Z b_n*(1+|n|)**3 < 24 from the degree-three Poisson moments.
    # Outside a box, one coordinate contributes a geometric tail <=4*b_(L+1)*(L+2)**3.
    first = radius+1
    moment_tail = Fraction(192*(first+1)**3, 2**first * factorial(first))
    return Fraction(343, 2)*(degree+1)**3*moment_tail


@cache
def excluded_arcs(radius):
    result = []
    for i in range(-radius,radius+1):
        for j in range(-radius,radius+1):
            a,b = abs(i),abs(j)
            mass_denominator = 2**(a+b)*factorial(a)*factorial(b)
            ticks_squared = PHASE_GRID**2//(ARC_DENOMINATOR**2*mass_denominator)
            result.append((i,j,isqrt(ticks_squared)+1))
    return result


def certified_background(k, radius):
    for i,j,lemma_radius in excluded_arcs(radius):
        a,b = k[0]-i,k[1]-j
        if (a,b) == (0,0):
            return False
        phase = (a*(SQRT2-PHASE_GRID)+b*(2*PHASE_GRID-SQRT3)) % PHASE_GRID
        lo = min(phase,PHASE_GRID-phase) - abs(a) - abs(b)
        if lo < lemma_radius:
            return False
    return True


def sample(degree):
    tail_radius = max(3,int(log(degree)))
    while radial_tail_cap(degree,tail_radius) > 1:
        tail_radius += 1

    center = (degree+1)//2
    width = log(2*(degree//2+1))
    knots = [-i*width/8 for i in range(9)]
    log_ratio = 0.0
    candidates = []
    screened = 0
    for i in range(center,degree+1):
        j = degree-i
        if log_ratio + 0.5 < -width-1:
            break
        # Symmetric indices have identical mass intervals and different phases.
        orientations = ((i,j),) if i == j else ((i,j),(j,i))
        correction = 1/(4*(i+1)) + 1/(4*(j+1))
        screened += len(orientations)
        good = [k for k in orientations if certified_background(k,tail_radius)]
        if good:
            candidates.append((log_ratio,log_ratio+correction,good[0]))
        if i < degree:
            log_ratio += log(j)-log(i+1)

    if not candidates:
        raise ArithmeticError(f"No phase-certified atom at degree {degree}")
    errors = [min((max(abs(lo-t),abs(hi-t)),k) for lo,hi,k in candidates) for t in knots]
    worst = max(errors)
    return {"degree":degree,"tested_phases":screened,
            "usable_mass_levels":len(candidates),"background_tail_radius":tail_radius,
            "background_tail_cap":float(radial_tail_cap(degree,tail_radius)),
            "center_to_next_center_log_width":width,
            "largest_sampled_log_mass_distance":worst[0],"worst_selected_atom":worst[1]}


def emit(**record):
    print("::orx:: " + json.dumps(record,allow_nan=False),flush=True)


def main():
    emit(phase="balanced-mass",step=0,of=len(DEGREES),unit="shells")
    for n,degree in enumerate(DEGREES,1):
        row=sample(degree)
        print(json.dumps(row,allow_nan=False),flush=True)
        emit(step=n,m={"checked_shells":n,
                       "largest_sampled_log_mass_distance":row["largest_sampled_log_mass_distance"]})
    print(json.dumps({"checked_shells":len(DEGREES),"targets_per_shell":9,
                      "phase_screening":"exact", "log_mass_display":"floating with analytic Bessel remainder"}),
          flush=True)


if __name__ == "__main__":
    main()
