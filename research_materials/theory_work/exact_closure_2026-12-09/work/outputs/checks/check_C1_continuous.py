"""C1.X.1/X.2 interval certificate. Author chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6."""

from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
import json
from math import ceil, factorial, isqrt
from pathlib import Path
import sys


SCALE = 10**40
AUTHOR = "chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6"


@dataclass(frozen=True)
class Box:
    lo: int
    hi: int

    def __add__(self, other):
        return Box(self.lo + other.lo, self.hi + other.hi)

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -other

    def __mul__(self, other):
        products = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Box(min(products)//SCALE, -(-max(products)//SCALE))

    def __truediv__(self, other):
        if other.lo <= 0:
            raise ArithmeticError("Expected a positive divisor enclosure.")
        return self * Box(SCALE**2//other.hi, -(-SCALE**2//other.lo))

    def endpoints(self):
        return [str(F(self.lo, SCALE)), str(F(self.hi, SCALE))]


def bounds(low, high):
    return Box(low.numerator*SCALE//low.denominator,
               -(-high.numerator*SCALE//high.denominator))


def point(value):
    return bounds(F(value), F(value))


ZERO, ONE, TWO, THREE = map(point, (0, 1, 2, 3))
root = isqrt(2*SCALE**2)
C = THREE * (point(F(513, 16)) + TWO * Box(root, root+1))
LOG_TERMS = 48
EXP_ORDER = 48


def reduced_log(u):
    z = (u-ONE)/(u+ONE)
    z_squared = z*z
    term, total = z, ZERO
    for j in range(LOG_TERMS):
        total = total + term/point(2*j+1)
        term = term*z_squared
    m = 2*LOG_TERMS+1
    error = F(2, m*3**m)/(1-F(1, 9))
    return TWO*total + bounds(F(0), error)


LOG_TWO = reduced_log(TWO)


@cache
def log_point(scaled):
    value = F(scaled, SCALE)
    if value <= 0:
        raise ArithmeticError("Expected a positive logarithm argument.")
    exponent = 0
    while value >= 2:
        value /= 2
        exponent += 1
    while value < 1:
        value *= 2
        exponent -= 1
    return reduced_log(point(value)) + point(exponent)*LOG_TWO


def log(box):
    return Box(log_point(box.lo).lo, log_point(box.hi).hi)


@cache
def exp_point(scaled):
    if scaled < 0:
        return ONE/exp_point(-scaled)
    value = F(scaled, SCALE)
    squarings = 0
    while value > 1:
        value /= 2
        squarings += 1
    reduced = point(value)
    term, total = ONE, ONE
    for j in range(1, EXP_ORDER+1):
        term = term*reduced/point(j)
        total = total + term
    error = F(1, factorial(EXP_ORDER+1))/(1-F(1, EXP_ORDER+2))
    total = total + bounds(F(0), error)
    for _ in range(squarings):
        total = total*total
    return total


def exp(box):
    return Box(exp_point(box.lo).lo, exp_point(box.hi).hi)


def b_data(x, active):
    u = ONE/(x-THREE)
    b, first, second = C*u, -C*u*u, TWO*C*u*u*u
    if active:
        v = ONE/(x-TWO)
        coefficient = point(16)
        return (b+coefficient*v, first-coefficient*v*v,
                second+TWO*coefficient*v*v*v)
    return ONE+b, first, second


def derivatives(x, t, h, active):
    b, first_b, second_b = b_data(x, active)
    inverse_x = ONE/x
    ratio = first_b/b
    e = exp(h*x)
    hm = h/(e-ONE)
    first = -inverse_x + log(b/t) + x*ratio + hm
    second = inverse_x*inverse_x+TWO*ratio+x*(second_b/b-ratio*ratio)-hm*hm*e
    return first, second


def length(x, t, h):
    if x.lo < 3*SCALE or x.hi > 18*SCALE:
        raise ArithmeticError("Final witness should lie inside the active branch.")
    b, _, _ = b_data(x, True)
    return TWO+exp(x*log(b/t))*(ONE-exp(-h*x))/x


def cover(lo, hi, t, h, active, target, signed):
    result = []
    pending = [(lo, hi, 0)]
    while pending:
        left, right, depth = pending.pop()
        interval = derivatives(bounds(left, right), t, h, active)[target]
        if (signed > 0 and interval.lo > 0) or (signed < 0 and interval.hi < 0):
            result.append({"x": [str(left), str(right)], "bound": interval.endpoints()})
            continue
        if depth == 20:
            raise ArithmeticError(f"Derivative remains unresolved on {left}, {right}.")
        mid = (left+right)/2
        pending.extend(((mid, right, depth+1), (left, mid, depth+1)))
    return {"active": active, "derivative_order": target+1, "sign": signed, "cells": result}


def solve(t, anchor):
    threshold = point(t)
    h = log(point(anchor/t))
    lo, hi = F(7, 2), F(15, 4)
    partitions = [
        cover(F(97, 32), lo, threshold, h, True, 0, -1),
        cover(lo, hi, threshold, h, True, 1, 1),
        cover(hi, F(18), threshold, h, True, 0, 1),
        cover(F(18), F(64), threshold, h, False, 0, 1),
    ]
    for _ in range(44):
        mid = (lo+hi)/2
        first, _ = derivatives(point(mid), threshold, h, True)
        if first.hi < 0:
            lo = mid
        elif first.lo > 0:
            hi = mid
        else:
            raise ArithmeticError(f"Bisection did not decide the sign at {mid}.")
    endpoints = [derivatives(point(x), threshold, h, True)[0] for x in (lo, hi)]
    if not (endpoints[0].hi < 0 < endpoints[1].lo):
        raise ArithmeticError("Final root bracket lacks opposite signs.")
    x_witness = (lo+hi)/2
    minimum = length(bounds(lo, hi), threshold, h)
    witness_length = length(point(x_witness), threshold, h)
    n = ceil(F(witness_length.hi, SCALE))
    lower_margin = F(minimum.lo, SCALE)-(n-1)
    witness_margin = n-F(witness_length.hi, SCALE)
    if not (lower_margin > 0 and witness_margin >= 0 and n < 6*10**9):
        raise ArithmeticError(f"First integer unseparated at t={t}: "
                              f"root bracket ({lo}, {hi}), margins {lower_margin}, {witness_margin}.")
    return {
        "t": str(t), "U2": str(anchor), "N_first": str(n), "m": "2",
        "partitions": partitions,
        "stationary_x": [str(lo), str(hi)],
        "stationary_gamma": [str(1/hi), str(1/lo)],
        "stationary_endpoint_derivatives": [interval.endpoints() for interval in endpoints],
        "minimum_length_bounds": minimum.endpoints(),
        "x_witness": str(x_witness), "gamma_witness": str(1/x_witness),
        "witness_length_bounds": witness_length.endpoints(),
        "predecessor_length_margin": str(lower_margin),
        "witness_length_margin": str(witness_margin),
    }


def main():
    args = sys.argv[1:]
    if args not in ([], ["--check"]):
        raise SystemExit("Usage: python check_C1_continuous.py [--check]")
    old = F(71356243, 10**8)
    tight = F(713562426230, 10**12)
    rows = {name: [solve(t, anchor) for t in (F(1, 2), F(1, 4))]
            for name, anchor in (("frozen", old), ("tighter_anchor_variant", tight))}
    data = {
        "author": AUTHOR, "status": "author_draft_pending_independent_review",
        "question_ids": ["C1.X.1", "C1.X.2"],
        "registry_sha256": "54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740",
        "input_manifest_sha256": "e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d",
        "arithmetic": {"scale": str(SCALE), "log_terms": LOG_TERMS, "exp_order": EXP_ORDER},
        "analytic_endpoint_exclusions_x": [["3", "97/32"], ["64", "inf"]],
        "analytic_lower_length_at_excluded_endpoints": "6000000000",
        "U0": "1", "U1": str(F(86787945, 10**8)),
        "tight_anchor_source": {
            "path": "outputs/checks/C1_true_first_hit.json", "sha256":
            "6973e2c6317f430f5b087593a05a7f0c7b11996e802a6df49ea0159e396eebdf",
            "N": "2",
        },
        "cases": rows,
    }
    path = Path(__file__).with_name("C1_continuous_certificate.json")
    rendered = (json.dumps(data, indent=2) + "\n").encode()
    if args:
        if rendered != path.read_bytes():
            raise SystemExit("Certificate differs from recomputation.")
    else:
        path.write_bytes(rendered)
    for name, cases in rows.items():
        for row in cases:
            print(name, row["t"], row["N_first"], row["gamma_witness"],
                  "lower/witness margins",
                  float(F(row["predecessor_length_margin"])), float(F(row["witness_length_margin"])),
                  "cells", [len(part["cells"]) for part in row["partitions"]])


if __name__ == "__main__":
    main()

