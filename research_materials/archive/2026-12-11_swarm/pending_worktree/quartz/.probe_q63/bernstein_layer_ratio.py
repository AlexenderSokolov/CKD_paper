"""Per-k ratio of the weighted layer coefficient to the doc's cap 5*16^(2k)/(2k)!.

The doc's "layer k coefficient at most 5*16^(2k)/(2k)!" is used to get the
right side bound v_N <= C b_N.  Two readings:
  (a) the raw diagonal layer coefficient d_k,
  (b) the weighted source coefficient f_k = d_k * moments * e^(3/2).
Report both, per k, so the constant 5 can be checked where it is tightest.
"""
import sys
from fractions import Fraction
from math import factorial
from runpy import run_path

helpers = run_path(sys.argv[1])
powers_of_P = helpers["powers_of_P"]
rate_moments = helpers["rate_moments"]

table = powers_of_P(128)
order = 96
factor = sum(Fraction(3, 2) ** j / factorial(j) for j in range(order + 1))

for k in (0, 1, 2, 3, 4, 8, 16, 32):
    cap = Fraction(5 * 16 ** (2 * k), factorial(2 * k))
    scale = Fraction(1, 2 ** (2 * k + 1) * factorial(2 * k + 1))
    first = rate_moments(k, 1, order)
    second = rate_moments(k, 2, order)
    best_d = Fraction(0)
    best_f = Fraction(0)
    arg_d = arg_f = None
    for i in range(k + 1):
        for j in range(k + 1):
            d = table[2 * k + 1][2 * i][2 * j] * scale
            f = d * first[i] * second[j] * factor
            if abs(d) / cap > best_d:
                best_d, arg_d = abs(d) / cap, (i, j)
            if abs(f) / cap > best_f:
                best_f, arg_f = abs(f) / cap, (i, j)
    print(f"k={k:2d}  max|d_k|/cap={float(best_d):.4f} at {arg_d}   "
          f"max|f_k|/cap={float(best_f):.4f} at {arg_f}")
