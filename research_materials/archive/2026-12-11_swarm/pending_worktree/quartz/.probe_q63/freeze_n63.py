"""Author-side freeze receipt for run c695af83 (degree 63, Taylor order 48).

Reads only the frozen run log; recomputes the weight-error upper bound for all
64 node rows from the published formula; checks pivot accounting, node coverage,
and the pairwise separation of adjacent nodes.
"""

import hashlib
import json
import re
from fractions import Fraction
from math import factorial

LOG = r"E:/openresearch/run-logs/c695af83-fe07-4fd2-aa7e-fa7db76e0870.log"
MU = Fraction(32, 55) + Fraction(32, 63)
NU = Fraction(11, 2)
DEGREE = 63
ORDER = 48

raw = open(LOG, "rb").read()
print("log bytes:", len(raw))
print("log sha256:", hashlib.sha256(raw).hexdigest())

lines = raw.decode("utf-8", "replace").splitlines()
orx = [json.loads(ln[len("::orx:: "):]) for ln in lines if ln.startswith("::orx:: ")]
print("::orx:: lines:", len(orx))

tables = {}
for item in orx:
    if "row" in item:
        tables.setdefault(item["row"], []).append(item["m"])
for name, rows in tables.items():
    print(f"  table {name}: {len(rows)} rows")

pivot_marks = [ln for ln in lines if "completed pivots" in ln]
print("pivot progress lines:", len(pivot_marks))
pivots = sorted({json.loads(ln[len("::orx:: "):])["of"] for ln in pivot_marks})
print("pivot totals reported:", pivots)

grids = tables.get("grids", [])
nodes = tables.get("nodes", [])
print("degrees in grids:", sorted({g["degree"] for g in grids}))
print("sectors in grids:", sorted({g["sector"] for g in grids}))
for g in grids:
    print("  grids", g["sector"], "distinct_nodes", g["distinct_nodes"])

keyed = {}
for row in nodes:
    keyed.setdefault(row["sector"], []).append(row)
for sector, rows in keyed.items():
    xs = [row["node_x"] for row in rows]
    print(f"  nodes {sector}: {len(rows)} rows, distinct x={len(set(xs))}, "
          f"x=1 present={'yes' if 1.0 in xs else 'no'}, "
          f"x=0 present={'yes' if 0.0 in xs else 'no'}")

# Recompute the weight-error upper bound from the formula in certify().
def weight_bound(n, order, x):
    inverse_bound = 14 * factorial(n) * MU ** n
    derivative_square = sum(
        x ** (j - 1) * j * j * NU ** (j - 1) / factorial(j)
        for j in range(1, n + 1, 2)
    )
    tail = 5 * Fraction(3, 2) ** (order + 1) / factorial(order + 1)
    value = tail ** 2 * inverse_bound * derivative_square
    return float(Fraction(value.numerator, value.denominator)) ** 0.5

worst = 0.0
mismatch = []
for row in nodes:
    x = Fraction(row["node"]).limit_denominator(10 ** 12)
    if abs(float(x) - row["node_x"]) > 1e-15:
        mismatch.append((row["sector"], row["node"], float(x), row["node_x"]))
        continue
    mine = weight_bound(DEGREE, ORDER, x)
    logged = row["weight_error_upper"]
    ratio = mine / logged if logged else float("inf")
    worst = max(worst, abs(ratio - 1))
print("node string vs node_x mismatches:", mismatch)
print(f"worst |recomputed/logged - 1| over {len(nodes)} rows: {worst:.3e}")

# Adjacent-node separation of the response intervals.
sep_ok = 0
sep_bad = []
for sector, rows in keyed.items():
    ordered = sorted(rows, key=lambda r: r["node_x"])
    for left, right in zip(ordered, ordered[1:]):
        if left["response_upper"] < right["response_lower"]:
            sep_ok += 1
        else:
            sep_bad.append((sector, left["node"], right["node"]))
    covered = sum(1 for left, right in zip(ordered, ordered[1:])
                  if left["response_upper"] < right["response_lower"])
    print(f"  separation {sector}: {covered}/{len(ordered) - 1} adjacent pairs")
print("separation total:", sep_ok, "bad:", sep_bad)

# The headline numbers.
for row in grids:
    print("headline", row["sector"],
          f"shrinking={row['shrinking_max_upper']:.16f}",
          f"fixed={row['fixed_max_upper']:.16f}",
          f"control={row['control_upper']:.16f}",
          f"max_solve={row['max_solve_error_upper']:.3e}",
          f"max_weight={row['max_weight_error_upper']:.6e}")
