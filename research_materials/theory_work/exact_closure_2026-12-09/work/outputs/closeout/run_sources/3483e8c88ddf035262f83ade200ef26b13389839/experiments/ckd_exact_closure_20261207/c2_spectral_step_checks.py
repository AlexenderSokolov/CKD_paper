"""Check exact C2.2 step and capped negative-moment identities at p=2."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import factorial, isqrt, prod


def report(**fields):
    print("::orx:: " + json.dumps(fields), flush=True)


def sqrt_upper(square):
    scale = 1 << 20
    quantized = square.numerator * scale**2 // square.denominator
    return F(isqrt(quantized) + 1, scale)


def check_case(radius, k, v):
    # Here a=1/2 and lambda=v^(4m), so lambda^q=v and
    # lambda^(b/2)=v^(2k), all exactly rational.
    m = 2*k + 1
    ell = min(radius, F(1, 2))
    A = 4 * radius / ell
    h = radius / k
    absolute_weights = [
        abs(prod(F(-i*i, j*j-i*i) for i in range(1, k+1) if i != j) / j)
        for j in range(1, k+1)
    ]
    L = sum(absolute_weights)
    M = sum(value*j**m for j, value in enumerate(absolute_weights, 1))
    P_sq = A*L**2
    V_sq = F(factorial(2*m), 2**m * factorial(m)**3)*M**2

    # Compare squared positive terms of h^2 F'(h).
    derivative_magnitude_sq = (2*k*h**m)**2*V_sq
    forcing_magnitude_sq = P_sq*v**(2*m)
    if derivative_magnitude_sq < forcing_magnitude_sq:
        branch = "saturated"
    elif derivative_magnitude_sq > forcing_magnitude_sq:
        branch = "interior"
    else:
        branch = "boundary"

    P = sqrt_upper(P_sq)
    V = sqrt_upper(V_sq)
    step = h*v
    scaled_bound = P*v**m/step + V*step**(2*k)
    norm_constant = P/h + V*h**(2*k)
    if not (0 < k*step <= radius) or scaled_bound != norm_constant*v**(2*k):
        raise ValueError("Scaled step or constant identity failed")

    # Choose gamma=b/2. For J=norm_constant^2, the split substitution
    # y=lambda^(b/2) yields cutoff y0=1/norm_constant.
    J = norm_constant**2
    y0 = 1/norm_constant
    capped = 1 + J*y0 + (1/y0 - 1)
    if not (0 < y0 <= 1 and capped == 2*norm_constant <= 1+J):
        raise ValueError("Capped negative-moment identity failed")
    return branch, capped


def main():
    cases = list(product((F(1,4), F(1), F(4)), (2, 3, 4),
                         (F(1,4), F(1,2), F(3,4), F(1))))
    total = len(cases)
    report(plan=[{"phase": "exact-comparisons", "of": total, "unit": "cases"}])
    report(phase="exact-comparisons", step=0, of=total, unit="cases")
    branches = Counter()
    for count, (radius, k, v) in enumerate(cases, 1):
        branch, capped = check_case(radius, k, v)
        branches[branch] += 1
        report(step=count, m={"verified_cases": count})
        print(json.dumps({
            "p": 2, "radius": str(radius), "k": k, "lambda_root_v": str(v),
            "branch": branch, "rational_target_moment_upper_at_half_exponent": str(capped),
        }), flush=True)
    if not (branches["interior"] and branches["saturated"]):
        raise ValueError("The probe did not exercise both branches")
    print(json.dumps({"verified_cases": total, "branch_counts": dict(branches)}), flush=True)


if __name__ == "__main__":
    main()
