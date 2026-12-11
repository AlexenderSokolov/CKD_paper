"""Extra checks: interval widths, iff identities, monotonicity in the cutoff."""
import json

ROWS = []
for line in open("dropout_run.log", encoding="utf-8"):
    if '"row": "source_dropout"' in line:
        ROWS.append(json.loads(line.split("::orx:: ", 1)[1])["m"])

for p in ["cut_deficit", "cut_deficit_mass", "uniform_radius", "independent_radius", "cut_tail_min"]:
    eq = sum(1 for m in ROWS if m[f"{p}_lower"] == m[f"{p}_upper"])
    widths = sorted({m[f"{p}_upper"] - m[f"{p}_lower"] for m in ROWS})
    print(f"{p}: lower==upper in {eq}/{len(ROWS)} rows; distinct widths {widths}")

print()
TAIL = {47: 6, 63: 7}
for n, cnt in TAIL.items():
    cuts = sorted({m["source_cutoff"] for m in ROWS if m["degree"] == n})
    ends = (0, *((c + 1) // 2 for c in cuts))
    sizes = [b - a for a, b in zip(ends, ends[1:])]
    print(f"n={n}: cuts={cuts}")
    print(f"       group sizes={sizes} total={sum(sizes)} (n//2+1={n // 2 + 1})")
    print(f"       near_top={n - 2 * cnt}: first tail group holds {sizes[1]} layers, "
          f"so near_top starts at layer {ends[1] - sizes[1] if False else ends[1]}")

print()
bad = 0
groups = {}
for m in ROWS:
    groups.setdefault((m["degree"], m["block"]), []).append(m)
for k in groups:
    groups[k].sort(key=lambda m: m["source_cutoff"])
for key, grp in sorted(groups.items()):
    defs = [m["cut_deficit_upper"] for m in grp]
    if not all(x >= y for x, y in zip(defs, defs[1:])):
        bad += 1
        print("NON-MONOTONE", key, defs)
print("deficit non-increasing in cutoff across all 8 groups:", bad == 0)

print()
for key, grp in sorted(groups.items()):
    z = [m["source_cutoff"] for m in grp if m["cut_deficit_upper"] == 0.0]
    print(f"n={key[0]} blk={key[1]}: deficit vanishes from cutoff {min(z)} on "
          f"(first cutoff {grp[0]['source_cutoff']})")
