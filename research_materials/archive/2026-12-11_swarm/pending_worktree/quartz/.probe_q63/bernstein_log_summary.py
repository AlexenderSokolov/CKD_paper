"""Summarise the Bernstein sign log: per-degree margins and monotonicity checks."""
import json
import sys
from collections import defaultdict

path = sys.argv[1]
rows = []
for line in open(path, encoding="utf-8"):
    line = line.strip()
    if not line.startswith("{"):
        continue
    try:
        d = json.loads(line)
    except Exception:
        continue
    if "min_weighted_coefficient_lower" not in d:
        continue
    rows.append(d)

print(f"cases: {len(rows)}")
keys = {(d["degree"], d["block"], d["radius"]) for d in rows}
print(f"distinct (degree, block, radius): {len(keys)}")

agg = defaultdict(list)
for d in rows:
    agg[d["degree"]].append((float(d["min_weighted_coefficient_lower"]), d["block"],
                             d["radius"], float(d["signed_mass_upper"]),
                             int(d["positive_coefficients"])))
for n in sorted(agg):
    v = agg[n]
    lo = min(v)
    hi = max(v, key=lambda x: x[3])
    print(f"n={n}: min_lower={lo[0]:.4e} at block {lo[1]} r={lo[2]}; "
          f"max_signed={hi[3]:.4e} at block {hi[1]} r={hi[2]}; "
          f"positive per case {sorted({x[4] for x in v})}")

# radius dependence: same degree and block, compare 1/2n vs 1/2
print("\nradius dependence (min lower, block by block):")
for n in sorted(agg):
    small = min(2 * n, 1)  # second radius may be 1/2
    for block in ("00", "01", "10", "11"):
        pair = {}
        for lo, b, r, sm, pc in agg[n]:
            if b != block:
                continue
            pair[r] = (lo, sm)
        if len(pair) == 2:
            rs = sorted(pair, key=lambda s: eval(s.replace("/", "/")))
            a, b = rs[0], rs[1]
            print(f"  n={n} block {block}: r={a} lower={pair[a][0]:.3e} signed={pair[a][1]:.3e} "
                  f"| r={b} lower={pair[b][0]:.3e} signed={pair[b][1]:.3e}")

# monotonicity in degree of the worst signed mass, per (block, radius-kind)
print("\nworst signed mass by degree:")
for n in sorted(agg):
    print(f"  n={n}: {max(x[3] for x in agg[n]):.6f}")
