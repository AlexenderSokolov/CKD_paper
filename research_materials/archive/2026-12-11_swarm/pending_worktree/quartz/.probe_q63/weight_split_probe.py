"""Split the weight-error growth into a degree factor and a Taylor-order factor."""

from fractions import Fraction
from math import factorial, log

MU = Fraction(32, 55) + Fraction(32, 63)
NU = Fraction(11, 2)


def bound(n, order, x=Fraction(1)):
    inverse_bound = 14 * factorial(n) * MU ** n
    derivative_square = sum(
        x ** (j - 1) * j * j * NU ** (j - 1) / factorial(j)
        for j in range(1, n + 1, 2)
    )
    tail = 5 * Fraction(3, 2) ** (order + 1) / factorial(order + 1)
    return float(tail * (inverse_bound * derivative_square) ** Fraction(1, 2))


a = bound(47, 44)
b = bound(63, 44)
c = bound(63, 48)
print(f"n=47 J=44 {a:.6e}")
print(f"n=63 J=44 {b:.6e}   degree factor b/a = {b/a:.4e}")
print(f"n=63 J=48 {c:.6e}   order factor  c/b = {c/b:.4e}")
print(f"final/parent c/a = {c/a:.4e}")
print(f"M_63/M_47 = {float(14*factorial(63)*MU**63/(14*factorial(47)*MU**47)):.4e}"
      f"   sqrt = {float(14*factorial(63)*MU**63/(14*factorial(47)*MU**47))**0.5:.4e}")
