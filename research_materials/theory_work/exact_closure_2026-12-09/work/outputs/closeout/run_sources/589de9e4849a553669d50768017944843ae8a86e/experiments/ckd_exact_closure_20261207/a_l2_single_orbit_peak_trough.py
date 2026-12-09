"""Verify exact peak/trough scale inequalities for one repeated-jump orbit."""

from fractions import Fraction
from math import factorial
import json
import sys


KAPPA = Fraction(1, 343)
JUMPS = 6


def initial_convergent():
    previous = (1, 0)
    current = (0, 1)
    for partial in (3, 1, 1, 1, 1, 1, 1):
        previous, current = current, tuple(partial*x+y for x,y in zip(current,previous))
    assert previous == (8,29) and current == (13,47)
    return previous,current


def uniform_contour_checks():
    # At K=48, check the absolute constants in the actual Fock Rouché disk.
    # In subsequent K, p_max/d^j decreases for 0 <= j <= 4,
    # using p_max(K+1)/p_max(K)=1/(2(K+1)) and d proportional to K^-3.
    k=48
    assert Fraction(k+1,k)**12 < 2
    d=4*KAPPA/(7*k)**3
    p_max=Fraction(1,2**k*factorial(k))
    p_min=p_max/8
    tau=Fraction(8,2**(6*k+1)*factorial(6*k+1))
    assert 4096*p_max <= d**4 and 10*p_max <= d
    assert tau+p_max < Fraction(1,2) and tau <= p_min**2
    # tau(K+1)/p_min(K+1)^2 divided by tau(K)/p_min(K)^2
    # is (K+1)^2/(16*prod_{j=2}^7(6K+j)) < 1 for every K >= 1.
    assert 5*p_max <= Fraction(1,(k-1)**3) and 11*p_max < 1
    return Fraction(45,64)


def allowed_second_frequency():
    # For h_2 != 0 use exponent 5/2. A shell at max norm r has at most
    # 8r integer pairs. Exclusions in [0,1] have length 2*kappa*r^-5/2.
    # Identify +/- pairs and sum r^-3/2 <= 1+int_1^infty x^-3/2 dx = 3.
    available=Fraction(1,6)-24*KAPPA
    assert available > 0
    return available


def scale_certificate(previous,current):
    p,q=current
    partial=q*q
    p_next=partial*p+previous[0]
    q_next=partial*q+previous[1]
    assert abs(p_next*q-q_next*p)==1
    assert q_next+q <= 3*q**3  # axis Diophantine bound at all denominators
    assert 16*q*q < q_next     # all main-spectrum differences in the trough window
    assert q_next >= q**3
    axis_lower=Fraction(1,q_next+q)
    mixed_lower=KAPPA/(1024*q**5)  # (16q^2)^(5/2)=1024q^5
    assert axis_lower > mixed_lower
    # Set N=2^n with n=q^2*b, b=bit_length(q).
    # Since 1/2 < log(2) < 1 these fully integer comparisons yield
    # q^2/4 <= log(N)/log(log(N)) <= q^2.
    b=q.bit_length()
    n=q*q*b
    assert n >= (1 << (b+1)) and n <= (1 << (4*b))
    assert q**3 >= 192
    # q^6/(8*96^2*64) is the peak lower factor for N*D_N^2/V^2.
    # Report powers of 2 using 2^(b-1) <= q < 2^b.
    row={
        "q_if_small":q if b<=20 else None,
        "q_floor_log2":b-1,
        "next_q_floor_log2":q_next.bit_length()-1,
        "peak_lower_factor_log2":6*(b-1)-23,
        "trough_binary_exponent_floor_log2":n.bit_length()-1,
        "trough_q_inverse_square_upper_log2":-2*(b-1),
    }
    return (p_next,q_next),row


def report(**record):
    print("::orx:: " + json.dumps(record),flush=True)


def main(smoke=False):
    rouche=uniform_contour_checks()
    measure=allowed_second_frequency()
    previous,current=initial_convergent()
    if smoke:
        successor,row=scale_certificate(previous,current)
        assert successor[1]==103852 and row["trough_binary_exponent_floor_log2"]==13
        return
    print(json.dumps({"one_common_second_frequency_set_length_lower":str(measure),
                      "uniform_peak_rouche_ratio_upper":str(rouche)}),flush=True)
    report(phase="single-orbit-peak-trough",step=0,of=JUMPS,unit="continued-fraction jumps")
    for i in range(1,JUMPS+1):
        successor,row=scale_certificate(previous,current)
        print(json.dumps(row),flush=True)
        report(step=i,of=JUMPS,m={"certified_jumps":i,"denominator_log2":row["q_floor_log2"]})
        previous,current=current,successor


if __name__=="__main__":
    main(smoke=sys.argv[1:]==["--smoke"])
