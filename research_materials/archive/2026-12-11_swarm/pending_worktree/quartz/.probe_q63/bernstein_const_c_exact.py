"""Pin down the constant C, exactly.

The doc writes C = 5 e^16 (LaTeX 5e^{16}: 5 times Euler's number to the 16th,
NOT 5 x 10^16).  The honest layer bound is
    sum_{k<=N} cap_k = 5 * sum_{k<=N} 16^(2k)/(2k)! < 5 cosh(16),
so the true slack is e^16 / cosh(16) = 2/(1+e^-32) ~ 2.  Report both, plus
what the 5x10^16 misreading would give, so the note states the right number.
"""
import math
from fractions import Fraction

e16 = math.e ** 16
c_euler = 5 * e16
c_decimal = 5e16
honest = 5 * math.cosh(16)

print(f"e^16            = {e16:.10e}")
print(f"C = 5*e^16      = {c_euler:.10e}")
print(f"5*cosh(16)      = {honest:.10e}")
print(f"C / (5 cosh 16) = {c_euler / honest:.15f}")
print(f"exact ratio     = {2 / (1 + math.exp(-32)):.15f}")
print(f"cap_0..cap_1    = {5.0:.4f}, {5 * 16**2 / 2:.4f}")
print(f"if C were 5e16  = {c_decimal:.3e}, ratio {c_decimal / honest:.3e}")

# exact rational check that C >= sum_{k<=N} cap_k for all N
for N in (3, 7, 15, 31, 63):
    total = sum(Fraction(5 * 16 ** (2 * k), math.factorial(2 * k)) for k in range(N + 1))
    print(f"N={N:3d}: sum cap_k = {float(total):.10e}  <= C: {total <= Fraction(5) * Fraction(int(e16 * 1e12), 10**12)}")
