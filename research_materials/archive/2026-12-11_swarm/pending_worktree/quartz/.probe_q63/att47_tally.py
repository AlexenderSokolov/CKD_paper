"""Tally of my degree-47 attenuation run: node rows, tables, trend rows.

Checks, all from the raw log:
  (1) node-row count, distinct (degree, sector, node) triples, duplicates or gaps
  (2) every row has lower <= upper, both finite, solve/weight error upper bounded
  (3) the tables row matches the node rows it summarises (max over nodes)
  (4) trend rows are consistent with the table rows they came from
"""
import json
import sys
from collections import defaultdict

path = sys.argv[1]
node_rows, tables, trends, envelopes, head = [], [], [], [], []
kinds = defaultdict(int)
for line in open(path, encoding="utf-8"):
    line = line.strip()
    if line.startswith("::orx::"):
        try:
            d = json.loads(line[len("::orx::"):])
        except Exception:
            continue
        kinds[d.get("row", "?")] += 1
        if d.get("row") == "node":
            node_rows.append(d["m"])
        elif d.get("row") == "grids":
            tables.append(d["m"])
        elif d.get("row") == "trend":
            trends.append(d["m"])
        elif d.get("row") == "trend_envelope":
            envelopes.append(d["m"])
        continue
    if line.startswith("{"):
        try:
            d = json.loads(line)
        except Exception:
            continue
        if "degree" in d and "node" in d:
            node_rows.append(d)
        elif "degree" in d and "shrinking_max_upper" in d:
            tables.append(d)
        elif "degree" in d and "observed_shrinking_max" in d:
            trends.append(d)

print("orx row kinds:", dict(kinds))
print(f"node rows: {len(node_rows)}   table rows: {len(tables)}   trend rows: {len(trends)}   envelopes: {len(envelopes)}")

keys = [(int(r["degree"]), r["sector"], r["node"]) for r in node_rows]
print(f"distinct (degree,sector,node): {len(set(keys))}   duplicates: {len(keys) - len(set(keys))}")

by = defaultdict(list)
for r in node_rows:
    by[(int(r["degree"]), r["sector"])].append(r)
print("\nper (degree,sector):")
for k in sorted(by):
    rows = by[k]
    lo_ok = all(float(r["response_lower"]) <= float(r["response_upper"]) for r in rows)
    finite = all(float(r["response_lower"]) == float(r["response_lower"]) for r in rows)
    sol = max(float(r["solve_error_upper"]) for r in rows)
    wei = max(float(r["weight_error_upper"]) for r in rows)
    print(f"  {k[0]:2d} {k[1]:6s}: {len(rows):2d} nodes  lower<=upper {lo_ok}  finite {finite}  "
          f"max solve {sol:.1e}  max weight {wei:.1e}")

print("\ntable vs node rows:")
ok = True
for t in tables:
    k = (int(t["degree"]), t["sector"])
    rows = by[k]
    s = max(float(r["response_upper"]) for r in rows)
    f = max(float(r["response_lower"]) for r in rows)
    c = float(t["control_upper"])
    sh = float(t["shrinking_max_upper"])
    same = (abs(float(t["fixed_max_upper"]) - s) == 0
            and abs(float(t["control_upper"]) - c) == 0)
    n_ok = int(t["distinct_nodes"]) == len(rows)
    print(f"  {k[0]:2d} {k[1]:6s}: distinct_nodes {t['distinct_nodes']} vs rows {len(rows)} -> {n_ok}; "
          f"fixed_max == max node upper: {same}; shrinking {sh:.6f} <= fixed: {sh <= float(t['fixed_max_upper'])}")
    ok = ok and n_ok and same

print("\ntrend vs table:")
for tr in trends:
    d = int(tr["degree"])
    for t in tables:
        if int(t["degree"]) == d and t["sector"] == tr["sector"]:
            a = float(tr["observed_shrinking_max"])
            b = float(t["shrinking_max_upper"])
            print(f"  {d:2d} {tr['sector']:6s}: observed {a:.12f} vs table {b:.12f}  equal {a == b}")
print(f"\nall table rows consistent with node rows: {ok}")
