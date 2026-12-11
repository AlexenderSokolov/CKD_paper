"""Check f_k <= cap_k * b_k entrywise, which is what makes v_N <= C b_N.

b_k entry (i,j) = binom(k,i) binom(k,j); f_k is the real source layer
coefficient d_k * moments(i) * moments(j) * e^(3/2) (truncated Taylor).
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

worst = Fraction(0)
arg = None
for k in range(33):
    cap = Fraction(5 * 16 ** (2 * k), factorial(2 * k))
    scale = Fraction(1, 2 ** (2 * k + 1) * factorial(2 * k + 1))
    first = rate_moments(k, 1, order)
    second = rate_moments(k, 2, order)
    for i in range(k + 1):
        for j in range(k + 1):
            f = table[2 * k + 1][2 * i][2 * j] * scale * first[i] * second[j] * factor
            bound = cap * comb(k, i) * comb(k, j)
            ratio = f / bound
            if ratio > worst:
                worst, arg = ratio, (k, i, j)
print(f"max f_k/(cap_k b_k) over k<=32: {float(worst):.6f} at {arg}")
# and the cosine-hyperbolic sum that replaces C = 5e^16 by 5*cosh(16)
total = sum(Fraction(5 * 16 ** (2 * k), factorial(2 * k)) for k in range(33))
print(f"partial sum of cap_k, k<=32: {float(total):.6e}   (5*cosh(16) = {5*2.2204e6:.4e})")
