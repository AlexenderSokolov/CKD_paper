"""Verify the decomposition: bound ratio = sqrt(M ratio) x sqrt(derivative-sum ratio)."""

from fractions import Fraction
from math import factorial

MU = Fraction(32, 55) + Fraction(32, 63)
NU = Fraction(11, 2)


def derivative_square(n):
    return sum(j * j * NU ** (j - 1) / factorial(j) for j in range(1, n + 1, 2))


def M(n):
    return 14 * factorial(n) * MU ** n


print(f"ds(47) = {float(derivative_square(47)):.6e}")
print(f"ds(63) = {float(derivative_square(63)):.6e}")
print(f"sqrt(ds63/ds47) = {float(derivative_square(63) / derivative_square(47)) ** 0.5:.6e}")
print(f"sqrt(M63/M47)   = {float(M(63) / M(47)) ** 0.5:.6e}")
print(f"product         = {float(M(63) / M(47) * derivative_square(63) / derivative_square(47)) ** 0.5:.6e}")

tail44 = 5 * Fraction(3, 2) ** 45 / factorial(45)
tail48 = 5 * Fraction(3, 2) ** 49 / factorial(49)
print(f"tail ratio J=48/J=44 = {float(tail48 / tail44):.6e}")
