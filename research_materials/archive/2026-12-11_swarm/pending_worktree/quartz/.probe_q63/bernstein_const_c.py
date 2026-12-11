"""The constant C vs the exact worst-case right-side bound.

doc: 0 <= v_N <= C b_N with C = 5 e^16, from each layer bounded by
cap_k = 5*16^(2k)/(2k)! and E_{N,k} b_k = b_N.  The honest bound is
sum_{k<=N} cap_k = 5 * sum_{k<=N} 16^(2k)/(2k)! < 5 cosh(16).
Report the ratio for each certified degree and for the tail-free sum.
"""
from fractions import Fraction
from math import factorial, e

for N in (3, 7, 15, 31, 63, 64):
    total = sum(Fraction(5 * 16 ** (2 * k), factorial(2 * k)) for k in range(N + 1))
    print(f"N={N:3d}: sum_(k<=N) cap_k = {float(total):.6e}   C/sum = {5e16 / float(total):.3f}")

print(f"5*cosh(16) = {5 * (e**16 + e**-16) / 2:.6e}   C = 5e16 = {5e16:.6e}")
print(f"5*cosh(16)/C = {5 * (e**16 + e**-16) / 2 / 5e16:.4f}")
