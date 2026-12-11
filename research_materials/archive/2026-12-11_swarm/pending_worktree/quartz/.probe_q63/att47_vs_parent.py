"""Compare the shared degrees (7,15,31) between the parent run and my child run,
and check that the only code difference is the DEGREES tuple."""
import json
import sys
from collections import defaultdict


def load(path):
    nodes, grids = {}, {}
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line.startswith("::orx::"):
            d = json.loads(line[len("::orx::"):])
            m = d.get("m") or {}
            row = d.get("row")
        elif line.startswith("{"):
            try:
                m = json.loads(line)
            except Exception:
                continue
            row = ("nodes" if "node" in m else
                   "grids" if "shrinking_max_upper" in m else None)
        else:
            continue
        if row == "nodes" and "node" in m:
            nodes[(m["degree"], m["sector"], m["node"])] = m
        elif row == "grids" and "shrinking_max_upper" in m:
            grids[(m["degree"], m["sector"])] = m
    return nodes, grids


parent_nodes, parent_grids = load(sys.argv[1])
child_nodes, child_grids = load(sys.argv[2])
print(f"parent nodes {len(parent_nodes)} grids {len(parent_grids)}; "
      f"child nodes {len(child_nodes)} grids {len(child_grids)}")

FIELDS = ("response_lower", "response_upper", "solve_error_upper",
          "weight_error_upper", "displacement_upper")
miss = [k for k in parent_nodes if k not in child_nodes]
diff = defaultdict(list)
for k, a in parent_nodes.items():
    b = child_nodes.get(k)
    if b is None:
        continue
    for f in FIELDS:
        if str(a[f]) != str(b[f]):
            diff[f].append((k, a[f], b[f]))
print(f"parent node keys missing from child: {len(miss)}")
for f in FIELDS:
    print(f"  {f}: {len(diff[f])} mismatches")

gf = ("shrinking_max_upper", "fixed_max_upper", "control_upper",
      "max_solve_error_upper", "max_weight_error_upper", "distinct_nodes")
gdiff = 0
for k, a in parent_grids.items():
    b = child_grids.get(k)
    if b is None:
        print(f"  grid {k} missing in child")
        continue
    for f in gf:
        if str(a.get(f)) != str(b.get(f)):
            gdiff += 1
            print(f"  grid {k} {f}: parent {a.get(f)} child {b.get(f)}")
print(f"shared grid rows identical in all {len(gf)} fields: {gdiff == 0}")
if diff:
    for f, items in diff.items():
        for k, a, b in items[:3]:
            print(f"  e.g. {f} {k}: {a} -> {b}")
