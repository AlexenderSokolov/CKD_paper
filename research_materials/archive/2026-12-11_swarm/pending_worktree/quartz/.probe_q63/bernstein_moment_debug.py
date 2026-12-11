"""Where does the moment-route mismatch (A) come from?  Print per (k,i)."""
import sys
from fractions import Fraction
from math import comb, factorial
from runpy import run_path

me = run_path(sys.argv[1])
rate_moments = me["rate_moments"]
beta_mass = me["beta_mass"]
ORDER = 96

for k in range(4):
    for rate in (1, 2):
        rec = rate_moments(k, rate, ORDER)
        for i in range(k + 1):
            alt = comb(k, i) * sum(
                Fraction((-rate) ** j, factorial(j)) * beta_mass(i + j, k - i)
                for j in range(ORDER + 1))
            gap = float(abs(rec[i] - alt))
            if gap > 1e-12:
                print(f"k={k} rate={rate} i={i}  rec={float(rec[i]):.9f}  alt={float(alt):.9f}  gap={gap:.3e}")
print("--- symmetric variant: beta_mass(k-i+j, i) in alt ---")
for k in range(4):
    for rate in (1, 2):
        rec = rate_moments(k, rate, ORDER)
        for i in range(k + 1):
            alt = comb(k, i) * sum(
                Fraction((-rate) ** j, factorial(j)) * beta_mass(k - i + j, i)
                for j in range(ORDER + 1))
            gap = float(abs(rec[i] - alt))
            if gap > 1e-12:
                print(f"k={k} rate={rate} i={i}  rec={float(rec[i]):.9f}  alt={float(alt):.9f}  gap={gap:.3e}")
print("done")
