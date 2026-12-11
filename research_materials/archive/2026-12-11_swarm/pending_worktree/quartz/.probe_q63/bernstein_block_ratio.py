"""Per-block check of f_k <= cap_k b_k, and the block constants lambda_uv.

The doc's right-side bound needs, for every reflection block (u,v),
    f_k(i,j) <= cap_k * b_k(i,j),   cap_k = 5*16^(2k)/(2k)!,
so that sum_k E_{N,k} f_k <= (sum_k cap_k) b_N = 5 cosh(16) b_N <= C b_N.
Also records the k=0 diagonal, which is lambda_uv (block eigenvalues).
"""
import sys
from fractions import Fraction
from math import comb, factorial
from runpy import run_path

h = run_path(sys.argv[1])
table = h["powers_of_P"](128)
rate_moments = h["rate_moments"]
order = 96
factor = sum(Fraction(3, 2) ** j / factorial(j) for j in range(order + 1))

BLOCKS = ((0, 0), (0, 1), (1, 0), (1, 1))
for u, v in BLOCKS:
    worst = Fraction(0)
    arg = None
    for k in range(33):
        cap = Fraction(5 * 16 ** (2 * k), factorial(2 * k))
        scale = Fraction(1, 2 ** (2 * k + 1) * factorial(2 * k + 1))
        first = rate_moments(k, 1, order)
        second = rate_moments(k, 2, order)
        for i in range(k + 1):
            for j in range(k + 1):
                f = table[2 * k + 1][2 * i + u][2 * j + v] * scale * first[i] * second[j] * factor
                bound = cap * comb(k, i) * comb(k, j)
                ratio = f / bound
                if ratio > worst:
                    worst, arg = ratio, (k, i, j)
    print(f"block {u}{v}: max f_k/(cap_k b_k) = {float(worst):.6f} at {arg}")

os = [2 * i for i in range(1)]
print("k=0 diagonal per block (should be 11/2, 9/2, 7/2, 5/2):")
for u, v in BLOCKS:
    d0 = Fraction(table[1][u][v], 2 ** 1 * factorial(1))
    print(f"  block {u}{v}: {d0} = {float(d0)}")

total = sum(Fraction(5 * 16 ** (2 * k), factorial(2 * k)) for k in range(65))
print(f"sum_k cap_k (k<=64) = {float(total):.6e}; C = 5e16 = {5 * 2.718281828459045 ** 16:.6e}")
