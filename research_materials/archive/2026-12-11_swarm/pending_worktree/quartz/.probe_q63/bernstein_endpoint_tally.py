"""Exact tallies of the endpoint counts, mass bounds and error bounds in the log."""
import json
import sys
from collections import Counter

zero = Counter()
right = Counter()
mass = Counter()
tv = Counter()
err = []
fields = 0
for line in open(sys.argv[1], encoding="utf-8"):
    line = line.strip()
    if not line.startswith("{"):
        continue
    try:
        d = json.loads(line)
    except Exception:
        continue
    if "min_weighted_coefficient_lower" not in d:
        continue
    fields += 1
    zero[d["negative_at_zero"]] += 1
    right[d["negative_at_right"]] += 1
    mass[str(d["negative_mass_upper"])] += 1
    tv[str(d["total_variation_upper"])] += 1
    err.append(float(d["max_moment_error_upper"]))

print(f"records: {fields}")
print(f"negative_at_zero: {dict(zero)}")
print(f"negative_at_right: {dict(right)}")
print(f"negative_mass_upper: {dict(mass)}")
print(f"total_variation_upper distinct values: {len(tv)}")
print(f"  min {min(float(k) for k in tv)}, max {max(float(k) for k in tv)}")
print(f"max_moment_error_upper: min {min(err):.4e}, max {max(err):.4e}")
