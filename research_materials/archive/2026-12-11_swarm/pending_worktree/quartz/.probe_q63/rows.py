import json
from collections import Counter

rows = Counter()
phases = Counter()
other = Counter()
for line in open(".probe_q63/dropout_run.log", encoding="utf-8", errors="replace"):
    if line.startswith("::orx::"):
        try:
            d = json.loads(line[7:])
        except Exception:
            other["badjson"] += 1
            continue
        if "row" in d:
            rows[d["row"]] += 1
        if "phase" in d:
            phases[d["phase"]] += 1
        for k in d:
            if k not in ("row", "phase", "m", "step", "of", "unit"):
                other[k] += 1
print("rows", dict(rows))
print("phases", dict(phases))
print("other keys", dict(other))
