"""Deduplicated tally: only ::orx:: rows, and head-to-head on fixed_max_upper."""
import json
import sys
from collections import defaultdict

path = sys.argv[1]
nodes, grids, trends = [], {}, {}
raw_dupes = 0
for line in open(path, encoding="utf-8"):
    line = line.strip()
    if line.startswith("::orx::"):
        d = json.loads(line[len("::orx::"):])
        row = d.get("row")
        m = d.get("m")
        if m is None:
            if row in ("nodes", "grids", "trend") and "degree" in d:
                m = d
            else:
                continue
        if row == "nodes":
            nodes.append(m)
        elif row == "grids":
            grids[(int(m["degree"]), m["sector"])] = m
        elif row == "trend":
            trends[(int(m["degree"]), m["sector"])] = m
    elif line.startswith("{"):
        try:
            json.loads(line)
            raw_dupes += 1
        except Exception:
            pass

print(f"::orx:: nodes {len(nodes)}, grids {len(grids)}, trends {len(trends)}; "
      f"bare-json lines duplicating them: {raw_dupes}")

by = defaultdict(list)
for r in nodes:
    by[(int(r["degree"]), r["sector"])].append(r)

print("\ndegree sector  n  max_node_upper        fixed_max_upper      equal  "
      "min_node_lower        control_upper        control==max_upper")
for k in sorted(grids):
    rows = by[k]
    hi = max(float(r["response_upper"]) for r in rows)
    lo = min(float(r["response_lower"]) for r in rows)
    g = grids[k]
    fx = float(g["fixed_max_upper"])
    ct = float(g["control_upper"])
    print(f"{k[0]:2d} {k[1]:6s} {len(rows):2d}  {hi:.17g}  {fx:.17g}  {hi == fx}  "
          f"{lo:.6f}  {ct:.6f}  {ct == hi}")
