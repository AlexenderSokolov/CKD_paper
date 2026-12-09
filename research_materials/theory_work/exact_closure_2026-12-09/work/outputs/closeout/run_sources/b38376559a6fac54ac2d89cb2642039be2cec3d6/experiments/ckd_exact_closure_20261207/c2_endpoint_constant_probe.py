"""Enclose C2 pure-power endpoint constants on the frozen unit disk."""

from fractions import Fraction as F
from functools import cache
import json
from math import factorial, prod


GRID = 1 << 42


def emit(**fields):
    print("::orx:: " + json.dumps(fields), flush=True)


def root_ticks(value, degree):
    target = value.numerator * GRID**degree // value.denominator
    low = 0
    high = 1 << ((target.bit_length() + degree - 1) // degree)
    while high-low > 1:
        middle = (low+high) // 2
        if middle**degree <= target:
            low = middle
        else:
            high = middle
    return low


def power_interval(bounds, exponent):
    n, d = exponent.numerator, exponent.denominator
    lo, hi = bounds
    return F(root_ticks(lo**n, d), GRID), F(root_ticks(hi**n, d)+1, GRID)


@cache
def target_norm_constant(j):
    m = 2*j + 1
    h = F(1, j)
    weights = [
        abs(prod(F(-i*i, index*index-i*i) for i in range(1, j+1) if i != index) / index)
        for index in range(1, j+1)
    ]
    L = sum(weights)
    M = sum(weight * index**m for index, weight in enumerate(weights, 1))
    P_sq = 8*L**2
    V_sq = F(prod(range(1, 2*m, 2)), factorial(m)**2)*M**2
    assert (2*j*h**m)**2 * V_sq <= P_sq  # s_j=h for these unit-disk orders
    P = power_interval((P_sq, P_sq), F(1, 2))
    V = power_interval((V_sq, V_sq), F(1, 2))
    return tuple(Pi/h + Vi*h**(2*j) for Pi, Vi in zip(P, V))


def decimals(interval):
    scale = 10**8
    lo, hi = interval
    lo_ticks = lo.numerator*scale // lo.denominator
    hi_ticks = -(-hi.numerator*scale // hi.denominator)
    return [f"{ticks//scale}.{ticks%scale:08d}" for ticks in (lo_ticks, hi_ticks)]


def main():
    total = sum(12-k for k in range(1, 7))
    emit(plan=[{"phase": "rational-enclosures", "of": total, "unit": "cases"}])
    emit(phase="rational-enclosures", step=0, of=total, unit="cases")
    count = 0
    improvements = []
    for k in range(1, 7):
        # k=1 names the C0 endpoint a*2/3; k>=2 names the finite b_k endpoint.
        gamma = F(k, 2*k + 1)
        sample_power = power_interval((F(8), F(8)), 2*gamma)
        sample_addition = tuple(max(0, (2*k+1)*bound-2) for bound in sample_power)
        candidate = {}
        for j in range(k+1, 13):
            b = F(j, 2*j + 1)
            target_power = power_interval(target_norm_constant(j), 2*gamma/b)
            candidate[j] = tuple(b/(b-gamma)*moment+sample
                                 for moment, sample in zip(target_power, sample_addition))
            count += 1
            emit(step=count, m={"certified_candidates": count})
        best = min(candidate, key=lambda j: candidate[j][1])
        lower, upper = candidate[best]
        assert all(upper < others[0] for j, others in candidate.items() if j != best)
        first = candidate[k+1]
        comparison = (F(1), F(1)) if best == k+1 else (first[0]/upper, first[1]/lower)
        if best > k+1:
            improvements.append(k)
        print(json.dumps({"endpoint_k": k, "gamma": str(gamma), "best_order_through_12": best,
                          "B_best": decimals((lower, upper)), "B_first": decimals(first),
                          "B_first_over_best": decimals(comparison)}), flush=True)
    print(json.dumps({"certified_candidates": count,
                      "endpoint_k_strictly_improved_by_higher_order": improvements}), flush=True)


if __name__ == "__main__":
    main()
