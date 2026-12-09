"""Exact constants for target-resonant two-frequency A1 witnesses.

Each row is uniform over the nonempty set of second frequencies certified
by a strip union bound. The first frequency has a prescribed continued
fraction jump and then an all-one tail. No frequency grid is used.
"""

from fractions import Fraction
from math import factorial
import json
import sys


KAPPA = Fraction(1, 7**3)
ONES_COUNTS = (6, 7, 8, 9, 10, 11)


def convergent(prefix):
    num_before, num = 1, 0
    den_before, den = 0, 1
    for coefficient in prefix:
        num_before, num = num, coefficient*num+num_before
        den_before, den = den, coefficient*den+den_before
    assert abs(num*den_before-num_before*den) == 1
    return num, den, den_before


def log2_floor(value):
    power = value.numerator.bit_length()-value.denominator.bit_length()
    threshold = Fraction(2)**power
    return power if threshold <= value else power-1


def report(**record):
    print("::orx:: " + json.dumps(record), flush=True)


def certify(ones_count):
    # [0; 3, 1,...,1, q^2, 1,1,...] lies in [1/4,1/3].
    # Every q_(n+1)+q_n <= 3 q_n^3 after the initial (1,3) pair.
    numerator, q, old_q = convergent([3] + [1]*ones_count)
    assert q > 4
    axis_floor = Fraction(1,4)
    # At most 8r signed integer pairs in shell r. For a nonzero second
    # coordinate each exclusion in [0,1] has measure 2*kappa/r^3.
    # Sum over shells and use sum(1/r^2) < 2 after identifying +/- pairs.
    mixed_exclusion = 16*KAPPA
    available_length = Fraction(1,6)-mixed_exclusion
    assert axis_floor > KAPPA and available_length > 0
    # Tail immediately after q is in (q^2, q^2+1).
    nearest_lower = Fraction(1, q**3+q+old_q)
    nearest_upper = Fraction(1, q**3+old_q)

    # Target the physical atom e1: k=(q+1,0). Within the 6K box
    # distinct unit phases are at least 4*kappa/(7K)^3 apart from it.
    k = q+1
    chord = 4*KAPPA/(7*k)**3
    mass_hi = Fraction(1,2**k*factorial(k))
    mass_lo = mass_hi/8
    omitted = Fraction(8,2**(6*k+1)*factorial(6*k+1))
    assert omitted+mass_hi < Fraction(1,2)
    assert 4096*mass_hi <= chord**4
    assert 10*mass_hi <= chord
    assert omitted <= mass_lo**2
    assert mass_hi <= Fraction(1,25)

    # In x=z/zeta_k-1, radius 512p^2/chord^2 about p/b_k:
    # nonlinear and exterior-tail errors <= 90p^2/chord^2, while
    # the affine comparison has modulus >= 128p^2/chord^2 there.
    rouche_upper = Fraction(90,128)
    delta_lo = mass_lo*chord**2/4
    delta_hi = 11*mass_hi
    assert delta_hi < 1
    # The physical first output has a simple pole at zeta_e1.
    # Its coefficient has modulus >= 1/6, the opposite contribution
    # is <= 2, and the distance is <= 2pi/q^3+5p <= 8/q^3.
    assert 5*mass_hi <= Fraction(1,q**3)
    assert Fraction(8,q**3) < Fraction(1,2)
    assert Fraction(q**3,48)-2 >= Fraction(q**3,96)
    # V^2 <= 64, from four nonzero Fourier labels and p_support >= 1/16.
    # For N=ceil(1/delta), N*delta*(1+delta)^(-N) >= 1/8.
    normalized_lower = Fraction(q**6,8*96**2*64)

    return {
        "q":q, "convergent":f"{numerator}/{q}", "inserted_partial_quotient":q**2,
        "scaled_frequency_gap": [str(nearest_lower*q**3),str(nearest_upper*q**3)],
        "second_frequency_allowed_length_lower":str(available_length),
        "rouche_ratio_upper":str(rouche_upper),
        "radial_delta_negative_log2_range":[-log2_floor(delta_hi)-1,-log2_floor(delta_lo)],
        "resonant_label_count_log2_range":[log2_floor(1/delta_hi),log2_floor(1/delta_lo+1)+1],
        "N_times_relative_squared_Hardy_tail_lower":str(normalized_lower),
    }


def main(smoke=False):
    if smoke:
        assert convergent([3,1,1])==(2,7,4)
        assert log2_floor(Fraction(3,4))==-1 and log2_floor(Fraction(7,2))==1
        assert certify(ONES_COUNTS[0])["q"]==47
        return
    report(phase="fixed-family-target-resonances",step=0,of=len(ONES_COUNTS),unit="convergents")
    for i,count in enumerate(ONES_COUNTS,1):
        answer=certify(count)
        print(json.dumps(answer),flush=True)
        report(step=i,of=len(ONES_COUNTS),m={"certified_witnesses":i,"convergent_q":answer["q"]})


if __name__=="__main__":
    main(smoke=sys.argv[1:]==["--smoke"])
