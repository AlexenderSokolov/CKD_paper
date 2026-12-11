"""Extract and re-verify the 68 source_dropout rows from the #842 run log."""
import json
from collections import defaultdict

ROWS = []
for line in open("dropout_run.log", encoding="utf-8"):
    if '"row": "source_dropout"' not in line:
        continue
    ROWS.append(json.loads(line.split("::orx:: ", 1)[1])["m"])

print(f"rows parsed: {len(ROWS)}")

fails = []


def chk(cond, msg):
    if not cond:
        fails.append(msg)


TAIL = {47: 6, 63: 7}
groups = defaultdict(list)
for m in ROWS:
    groups[(m["degree"], m["block"])].append(m)

chk(len(groups) == 8, f"group count {len(groups)}")
chk(len(ROWS) == 4 * sum(c + 2 for c in TAIL.values()), "row budget")

for (n, block), ms in sorted(groups.items()):
    ms = sorted(ms, key=lambda m: m["source_cutoff"])
    half = 2 * ((n // 2 - 1) // 2) + 1
    near_top = n - 2 * TAIL[n]
    want = [half, *range(near_top, n + 1, 2)]
    chk([m["source_cutoff"] for m in ms] == want, f"cutoffs n={n} b={block}")
    for m in ms:
        chk(m["suffix_groups"] == len(want) - 1 - want.index(m["source_cutoff"]), "suffix")
        chk(m["full_margin_lower"] >= 0, "full margin nonneg")
        chk((m["uniform_radius_lower"] == 1.0) == (m["cut_deficit_upper"] == 0.0), "iff lo")
        chk((m["uniform_radius_upper"] < 1.0) == (m["cut_deficit_lower"] > 0.0), "iff up")
        chk(0 <= m["independent_radius_lower"] <= m["uniform_radius_lower"] <= 1, "ord lo")
        chk(0 <= m["independent_radius_upper"] <= m["uniform_radius_upper"] <= 1, "ord up")
        chk(m["independent_radius_lower"] <= m["independent_radius_upper"], "ind lo<=up")
        chk(m["uniform_radius_lower"] <= m["uniform_radius_upper"], "uni lo<=up")
        chk(m["cut_deficit_mass_lower"] > 0 if m["cut_deficit_lower"] > 0 else True, "mass>0")
        chk((m["cut_certified_points"] > 0) == (m["cut_deficit_mass_lower"] > 0), "pts iff mass")
        chk(m["full_certified_points"] == 0, "full pts 0")
        chk(m["cut_deficit_lower"] <= m["cut_deficit_upper"], "def lo<=up")

print(f"fails: {len(fails)}")
for f in fails[:10]:
    print("  FAIL", f)

print()
print(f"{'n':>3} {'blk':>3} {'cut':>4} {'suf':>3} {'def_lo':>10} {'def_up':>10} "
      f"{'uni_lo':>10} {'uni_up':>10} {'ind_up':>10} {'pts':>4} {'fullM':>9}")
for (n, block), ms in sorted(groups.items()):
    ms = sorted(ms, key=lambda m: m["source_cutoff"])
    for m in ms:
        print(f"{n:>3} {block:>3} {m['source_cutoff']:>4} {m['suffix_groups']:>3} "
              f"{m['cut_deficit_lower']:>10.6f} {m['cut_deficit_upper']:>10.6f} "
              f"{m['uniform_radius_lower']:>10.6f} {m['uniform_radius_upper']:>10.6f} "
              f"{m['independent_radius_upper']:>10.6f} {m['cut_certified_points']:>4} "
              f"{m['full_margin_lower']:>9.6f}")
    print()

# summary facts
half_rows = [m for m in ROWS if m["suffix_groups"] == len({x["source_cutoff"] for x in groups[(m["degree"], m["block"])]}) - 1]
print("half rows (max suffix_groups):", len(half_rows))
worst = max(ROWS, key=lambda m: m["cut_deficit_upper"])
print("worst deficit_upper:", worst["degree"], worst["block"], worst["cut_deficit_upper"])
mn = min(ROWS, key=lambda m: m["full_margin_lower"])
print("min full_margin_lower:", mn["degree"], mn["block"], mn["full_margin_lower"])
print("near-top-or-above rows all radius 1:",
      all(m["uniform_radius_upper"] == 1.0 and m["cut_deficit_lower"] == 0.0
          for m in ROWS if m["source_cutoff"] != min(x["source_cutoff"] for x in groups[(m["degree"], m["block"])])))
cuts = [m["source_cutoff"] for m in ROWS if m["source_cutoff"] == min(x["source_cutoff"] for x in groups[(m["degree"], m["block"])])]
print("half-cutoff rows with positive deficit:",
      sum(1 for m in ROWS if m["source_cutoff"] == min(x["source_cutoff"] for x in groups[(m["degree"], m["block"])]) and m["cut_deficit_lower"] > 0))
