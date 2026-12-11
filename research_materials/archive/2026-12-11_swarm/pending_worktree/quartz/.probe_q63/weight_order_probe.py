"""Which Taylor order J would bring the n=63 weight bound back to 1e-15?"""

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


for n, target in ((63, 1.42e-15), (79, 1.42e-15), (95, 1.42e-15)):
    best = None
    for order in range(40, 140):
        if bound(n, order) <= target:
            best = order
            break
    print(f"n={n}: J needed for <= {target:.2e} is {best} "
          f"(value {bound(n, best):.3e}, J-1 gives {bound(n, best - 1):.3e})")
