"""Print the trend and trend_envelope rows verbatim from my att47 run log."""
import json
import sys

path = sys.argv[1]
trends, envs = [], []
for line in open(path, encoding="utf-8"):
    line = line.strip()
    if not line.startswith("::orx::"):
        continue
    d = json.loads(line[len("::orx::"):])
    row = d.get("row")
    m = d.get("m") or (d if "degree" in d else None)
    if m is None:
        continue
    if row == "trend":
        trends.append(m)
    elif row == "trend_envelope":
        envs.append(m)

KEYS = ("degree", "sector", "doubling_order", "observed_shrinking_max",
        "observed_c_if_beta_zero", "observed_ratio_to_previous")
print("== trend rows ==")
for m in sorted(trends, key=lambda r: (int(r["degree"]), r["sector"])):
    print(" ".join(f"{k}={m[k]}" for k in KEYS if k in m))

print("\n== trend_envelope rows ==")
for m in envs:
    print(json.dumps(m))
