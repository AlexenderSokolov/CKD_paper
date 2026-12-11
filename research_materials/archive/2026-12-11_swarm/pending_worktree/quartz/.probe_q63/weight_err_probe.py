"""Reproduce the weight-error upper bound of certify() for (n, J) pairs."""

from fractions import Fraction
from math import factorial

MU = Fraction(32, 55) + Fraction(32, 63)
NU = Fraction(11, 2)


def weight_error(n, order, x):
    inverse_bound = 14 * factorial(n) * MU ** n
    derivative_square = sum(
        x ** (j - 1) * j * j * NU ** (j - 1) / factorial(j)
        for j in range(1, n + 1, 2)
    )
    tail = 5 * Fraction(3, 2) ** (order + 1) / factorial(order + 1)
    value = tail ** 2 * inverse_bound * derivative_square
    return float(value) ** 0.5, tail


for n, order in ((47, 44), (63, 44), (63, 48)):
    for name, x in (("x=1", Fraction(1)), ("x=1/2", Fraction(1, 2))):
        value, tail = weight_error(n, order, x)
        print(f"n={n} J={order} {name:6s} weight_error={value:.6e} tail={float(tail):.3e}")
