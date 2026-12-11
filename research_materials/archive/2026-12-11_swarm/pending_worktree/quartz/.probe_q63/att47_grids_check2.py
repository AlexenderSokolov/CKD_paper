"""Corrected grids check: recompute shrinking/fixed maxima from the emitted node rows
using the same node grids the script defines, and compare trend rows to grid rows.

node_grids(degree): q=(degree-3)//4
  shrinking: i/(2*degree*q), i=0..q
  fixed:     i/(2*q),        i=0..q
plus the bare control node x=1.  So fixed_max <= response at 1/2 < response at 1,
and 'fixed_max == max over ALL nodes' is expected to be FALSE -- the earlier
comparison was the wrong test, not a defect in the run.
"""
import json
import sys
from collections import defaultdict
from fractions import Fraction

path = sys.argv[1]
nodes, grids, trends = [], {}, {}
for line in open(path, encoding="utf-8"):
    line = line.strip()
    if not line.startswith("::orx::"):
        continue
    d = json.loads(line[len("::orx::"):])
    m = d.get("m") or {}
    row = d.get("row")
    if row == "nodes":
        nodes.append(m)
    elif row == "grids":
        grids[(int(m["degree"]), m["sector"])] = m
    elif row == "trend":
        trends[(int(m["degree"]), m["sector"])] = m

by = defaultdict(dict)
for r in nodes:
    by[(int(r["degree"]), r["sector"])][Fraction(r["node"])] = r

print("degree sector  q  shrinking_n fixed_n |  rec_shi == rep_shi  rec_fix == rep_fix  "
      "rep_ctrl == x=1  trend == rep_shi")
allok = True
for k in sorted(grids):
    d, s = k
    q = (d - 3) // 4
    shi = [Fraction(i, 2 * d * q) for i in range(q + 1)]
    fix = [Fraction(i, 2 * q) for i in range(q + 1)]
    tab = by[k]
    rec_shi = max(float(tab[x]["response_upper"]) for x in shi)
    rec_fix = max(float(tab[x]["response_upper"]) for x in fix)
    rep_shi = float(grids[k]["shrinking_max_upper"])
    rep_fix = float(grids[k]["fixed_max_upper"])
    rep_ctrl = float(grids[k]["control_upper"])
    ctrl = float(tab[Fraction(1)]["response_upper"])
    tr = float(trends[k]["observed_shrinking_max"])
    a, b, c, e = rec_shi == rep_shi, rec_fix == rep_fix, rep_ctrl == ctrl, tr == rep_shi
    allok = allok and a and b and c and e
    print(f"{d:2d} {s:6s} {q:2d} {len(shi):2d} {len(fix):2d} |  {a}  {b}  {c}  {e}")

print(f"\nevery grid row recomputed exactly from its node rows: {allok}")
print(f"grids rows {len(grids)}, trends rows {len(trends)}, "
      f"same (degree,sector) keys: {set(grids) == set(trends)}")
