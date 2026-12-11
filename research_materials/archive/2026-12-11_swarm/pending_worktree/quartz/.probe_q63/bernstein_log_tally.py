"""Full tally over all 32 block-radius cases in the Bernstein sign log."""
import json
import sys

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
    m = d.get("m")
    if isinstance(m, dict) and "min_weighted_coefficient_lower" in m:
        rows.append(m)
    elif "min_weighted_coefficient_lower" in d:
        rows.append(d)

print(f"cases: {len(rows)}")
for key in ("negative_coefficients", "unresolved_coefficients",
            "negative_at_zero", "negative_at_right"):
    print(f"  sum {key} = {sum(int(r[key]) for r in rows)}  max = {max(int(r[key]) for r in rows)}")
for key in ("negative_mass_upper", "total_variation_upper", "signed_mass_upper",
            "max_moment_error_upper"):
    vals = [float(r[key]) for r in rows]
    print(f"  {key}: max = {max(vals):.6e}  min = {min(vals):.6e}")
print("  total_variation_upper == signed_mass_upper in every case:",
      all(abs(float(r["total_variation_upper"]) - float(r["signed_mass_upper"])) == 0 for r in rows))
print("  negative_mass_upper exactly 0 everywhere:",
      all(float(r["negative_mass_upper"]) == 0.0 for r in rows))
print("  total_variation_upper < 1/2 everywhere:",
      all(float(r["total_variation_upper"]) < 0.5 for r in rows))
print("  total positive coefficients:", sum(int(r["positive_coefficients"]) for r in rows))
