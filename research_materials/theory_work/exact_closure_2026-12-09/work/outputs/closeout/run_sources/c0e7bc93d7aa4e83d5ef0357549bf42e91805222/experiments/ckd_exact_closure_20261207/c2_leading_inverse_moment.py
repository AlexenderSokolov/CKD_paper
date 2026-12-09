"""Exact cutoff brackets for the true unit-disk resolvent R(delta).

For d=1 and R0=1, twice the unweighted endpoint Christoffel kernel
at radial degree m is (m+1)^2 (m+2)^2. The Jacobi test vector at
degree m has squared Fock norm at most (m+1)(4m+5)^(2m). Testing it in
C+delta I yields the lower bound. In the upper bound, total degrees
above 2m+1 have squared evaluation tail at most 2/(2m+2)!. Multiplying
the finite polynomial by the ell-degree Taylor polynomial for
exp(-u/2) bounds the weighted Christoffel kernel by
(1+1/t)^2 times the unweighted one at radial degree m+ell. Each
case uses delta=2^-t and imposes both errors at most 1/t.
"""

from fractions import Fraction as F
from math import factorial, log
import json


def progress(**fields):
    print("::orx:: " + json.dumps(fields), flush=True)


def christoffel_times_two(degree):
    return (degree+1)**2 * (degree+2)**2


def trial_norm_bound(m):
    # The normalized endpoint extremizer is Q_m^{(2)}/Q_m^{(2)}(0).
    # Its binomial coefficient ratio is at most (2m+2)^k/k!.
    # Multiplying each coefficient by the radial norm 2^k k! sqrt(k+1)
    # and summing gives sqrt(m+1)*(4m+5)^m.
    return (m+1)*(4*m+5)**(2*m)


def first_true(predicate):
    low,high=-1,1
    while not predicate(high):
        low,high=high,2*high
    while high-low>1:
        middle=(high+low)//2
        if predicate(middle):
            high=middle
        else:
            low=middle
    assert predicate(high) and (high==0 or not predicate(high-1))
    return high


def enclosure(t):
    inv_delta=1 << t

    def trial_fails(m):
        return t*christoffel_times_two(m)*trial_norm_bound(m) > inv_delta

    m_low=first_true(trial_fails)-1
    m_high=first_true(lambda m: factorial(2*m+2)>=2*t*inv_delta)
    ell=first_true(lambda j: (1 << (j+1))*factorial(j+1)>=2*t)
    assert 0 <= m_low <= m_high

    L=christoffel_times_two(m_low)
    norm_bound=trial_norm_bound(m_low)
    lower=F(L*inv_delta,inv_delta+L*norm_bound)
    upper=F(t+1,t)**3*christoffel_times_two(m_high+ell)
    assert 0 < lower <= upper
    return lower,upper,m_low,m_high,ell


def decimal_box(lower,upper):
    scale=10**8
    down=lower.numerator*scale//lower.denominator
    up=-(-upper.numerator*scale//upper.denominator)
    return [f"{n//scale}.{n%scale:08d}" for n in (down,up)]


def main():
    exponents=[1 << h for h in range(8,19)]
    progress(plan=[{"phase": "cutoff-checks", "of": len(exponents), "unit": "cutoffs"}])
    progress(phase="cutoff-checks", step=0, of=len(exponents), unit="cutoffs")
    ratios=[]
    for step,t in enumerate(exponents,1):
        low,high,ml,mh,ell=enclosure(t)
        scale=log(2)*t/(2*log(log(2)*t))
        ratio=high/low
        ratios.append(ratio)
        print(json.dumps({
            "t": t, "trial_m": ml, "tail_m": mh, "weight_approximation_degree": ell,
            "R_enclosure": decimal_box(low,high),
            "R_over_asymptotic_scale_approx": [float(low)/scale**4,float(high)/scale**4],
            "exact_upper_over_lower": decimal_box(ratio,ratio),
        }),flush=True)
        progress(step=step,of=len(exponents),unit="cutoffs",m={"verified_cutoffs": step})
    assert ratios[-1] < ratios[0]
    print(json.dumps({"verified_cutoffs": len(exponents),
                      "first_exact_upper_over_lower": decimal_box(ratios[0],ratios[0]),
                      "last_exact_upper_over_lower": decimal_box(ratios[-1],ratios[-1])}),
          flush=True)


if __name__=="__main__":
    main()
