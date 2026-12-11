"""Exact k=0 layer coefficient per block, and the repaired right-side constant.

The doc's derivation of C = 5e^16 rests on "the layer-k coefficient is at most
5*16^(2k)/(2k)!".  At k=0 that is false in every reading:
  unweighted diagonal d_0 = lambda_uv in {11/2, 9/2, 7/2, 5/2}
  weighted source     f_0 = d_0 * m_1(0) * m_2(0) * e^(3/2)
Compute both exactly, then form the honestly summed bound
  sum_k cap'_k,  cap'_0 = max_block f_0,  cap'_k = 5*16^(2k)/(2k)! (k>=1),
and compare with C = 5e^16.
"""
import sys
from fractions import Fraction
from math import factorial
from runpy import run_path

h = run_path(sys.argv[1])
table = h["powers_of_P"](128)
rate_moments = h["rate_moments"]
ORDER = 96
factor = sum(Fraction(3, 2) ** j / factorial(j) for j in range(ORDER + 1))
BLOCKS = ((0, 0), (0, 1), (1, 0), (1, 1))

print("k=0 layer, exact:")
worst_f = Fraction(0)
for u, v in BLOCKS:
    d0 = Fraction(table[1][u][v], 2 * factorial(1))
    f0 = d0 * rate_moments(0, 1, ORDER)[0] * rate_moments(0, 2, ORDER)[0] * factor
    worst_f = max(worst_f, f0)
    print(f"  block {u}{v}: d_0 = {d0} = {float(d0):.6f};  f_0 = {float(f0):.10f};  "
          f"f_0/5 = {float(f0 / 5):.6f}; f_0/(5*e^(3/2)) = {float(f0 / (5 * factor.limit_denominator(10**40))):.6f}")

print(f"\nworst f_0 = {float(worst_f):.10f}")

# honest sum with cap'_0 = worst f_0, k>=1 unchanged
for N in (7, 15, 31, 63):
    tail = sum(Fraction(5 * 16 ** (2 * k), factorial(2 * k)) for k in range(1, N + 1))
    honest = worst_f + tail
    print(f"N={N:2d}: sum_k cap'_k = {float(honest):.10e}   C/sum = {5 * 2.718281828459045 ** 16 / float(honest):.6e}")

# what the doc's constant must be at least, exactly, and the 5e^16 margin
print(f"\n5e^16 / worst f_0 = {5 * 2.718281828459045 ** 16 / float(worst_f):.6e}")
print(f"exact 5*e^16/(5*cosh16) = {2 / (1 + 2.718281828459045 ** -32):.12f}")
