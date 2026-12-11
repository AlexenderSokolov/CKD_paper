"""Compare full-precision min_weighted_coefficient_lower across the two radii."""
import json
import sys

rows = {}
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
    rows[d["degree"], d["block"], d["radius"]] = str(d["min_weighted_coefficient_lower"])

same = diff = 0
for (n, block, radius), value in sorted(rows.items()):
    other = "1/2" if radius != "1/2" else f"1/{2 * n}"
    if other not in [r for (nn, bb, r) in rows if (nn, bb) == (n, block)]:
        continue
    if radius == "1/2":
        continue
    a = rows[n, block, radius]
    b = rows[n, block, "1/2"]
    same += a == b
    diff += a != b
    if a != b:
        print(f"DIFF n={n} block={block}: {a} vs {b}")
print(f"identical strings: {same}, differing: {diff}")
