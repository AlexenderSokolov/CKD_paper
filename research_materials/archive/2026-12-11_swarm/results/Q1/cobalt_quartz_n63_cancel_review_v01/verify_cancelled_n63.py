"""Replay the canceled Q1 run's support counts and its planned weight bounds."""

from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction
from hashlib import sha256
from math import comb, factorial, isqrt
from pathlib import Path
import json


LOG_SHA256 = "99061ac484529f98009773ac67515dde89976309e51f94eaa74dbb8fb6c2abc8"
DEGREES = (7, 15, 31, 39, 47, 63)
MU = Fraction(32, 55) + Fraction(32, 63)
NU = Fraction(11, 2)


def term_count(p):
    """Count reachable Laurent exponents using the actual three term families."""
    return (2*p + 1)*(p + 1)**2 + 16*comb(p + 2, 4) + 4*comb(p + 1, 4)


def first_55_steps(path):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == LOG_SHA256
    lines = raw.decode("utf-8").splitlines()
    assert lines[0] == ("Actual Q1 attenuation nodes. Degrees=(7, 15, 31, 39, 47, 63); "
                        "Taylor=44; fixed-point bits=448.")
    prefix = "::orx:: "
    assert all(line.startswith(prefix) for line in lines[1:])
    entries = [json.loads(line[len(prefix):]) for line in lines[1:]]
    initial, *steps = entries
    assert initial == {"phase": "kernel-coefficients", "step": 0, "of": 63, "unit": "degrees"}
    assert len(steps) == 55
    assert all(entry == {"step": p, "m": {"kernel_terms": term_count(p)}}
               for p, entry in enumerate(steps, 1))
    for p in range(64):
        enumerated = sum(
            (1 if s == 0 else 2)*(1 if t == 0 else 2)*(p-s+1)*(p-t+1)
            for s in range(p+1) for t in range(p-s+1)
        )
        assert enumerated == term_count(p)


def matrix_and_node_sizes(n):
    modes = [(a, b) for a in range(n+1) for b in range(-n+a, n-a+1)
             if (a > 0 or b > 0) and (a+abs(b)) % 2 == 1]
    q = (n-3)//4
    nodes = {Fraction(1)}
    nodes.update(Fraction(i, 2*q) for i in range(q+1))
    nodes.update(Fraction(i, 2*n*q) for i in range(q+1))
    assert len(modes) == (n+1)**2//2 and len(nodes) == 2*q+2
    return len(modes), len(nodes)


def weight_bound_squared(n, x, order):
    weight_tail = 5*Fraction(3, 2)**(order+1)/factorial(order+1)
    derivative_square = sum(x**(j-1)*j**2*NU**(j-1)/factorial(j)
                            for j in range(1, n+1, 2))
    return weight_tail**2 * 14 * factorial(n) * MU**n * derivative_square


def root_upper(value):
    precision = 10**40
    square = value.numerator * precision**2 // value.denominator
    return Fraction(isqrt(square)+1, precision)


def display_bound(value):
    with localcontext() as context:
        context.prec = 60
        context.rounding = ROUND_CEILING
        return f"{Decimal(value.numerator)/Decimal(value.denominator):.13E}"


def main():
    first_55_steps(Path(__file__).with_name("run.log"))
    print(f"55 recorded powers match. Terms at p=55 and p=63: {term_count(55)}, {term_count(63)}.")
    sizes = [matrix_and_node_sizes(n) for n in DEGREES]
    assert sizes[-1] == (2048, 32)
    assert 2*sum(dim for dim, _ in sizes) == 9344
    assert 2*sum(nodes for _, nodes in sizes) == 208
    print("Degree 63: 2048 representatives and 32 nodes per sector. Entire plan: 9344 pivots, 208 nodes.")
    print("x          J44 weight-error upper   J48 weight-error upper   J54 weight-error upper")
    for x in (Fraction(0), Fraction(1, 126), Fraction(1, 2), Fraction(1)):
        bounds = [display_bound(root_upper(weight_bound_squared(63, x, J))) for J in (44, 48, 54)]
        print(f"{str(x):10}", *bounds)


if __name__ == "__main__":
    main()
