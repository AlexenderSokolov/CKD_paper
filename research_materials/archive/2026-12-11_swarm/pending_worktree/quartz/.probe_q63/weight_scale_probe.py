"""Does a fixed Taylor order J=48 stay negligible relative to the response at higher degrees?"

Compares the weight-error bound with the response scale (control_upper ~ 1.56-1.99).
Reports the degree at which the weight bound would reach 1e-3, 1e-2 of the response.
"""

from fractions import Fraction
from math import factorial

MU = Fraction(32, 55) + Fraction(32, 63)
NU = Fraction(11, 2)


def bound(n, order):
    x = Fraction(1)
    inverse_bound = 14 * factorial(n) * MU ** n
    derivative_square = sum(
        x ** (j - 1) * j * j * NU ** (j - 1) / factorial(j)
        for j in range(1, n + 1, 2)
    )
    tail = 5 * Fraction(3, 2) ** (order + 1) / factorial(order + 1)
    return float(tail * (inverse_bound * derivative_square) ** Fraction(1, 2))


print(f"{'n':>4} {'J=48 weight bound':>20} {'ratio to 1.5':>14} {'J needed for 1e-6':>18}")
for n in (63, 79, 95, 111, 127, 159, 191, 255, 319, 383):
    value = bound(n, 48)
    need = next((j for j in range(40, 400) if bound(n, j) <= 1e-6), None)
    print(f"{n:>4} {value:>20.4e} {value/1.5:>14.2e} {str(need):>18}")
