import json

last = None
count = 0
for line in open(".probe_q63/dropout_run.log", encoding="utf-8", errors="replace"):
    if not line.startswith("::orx::"):
        continue
    d = json.loads(line[7:])
    if "phase" in d:
        print("phase", d["phase"], "step", d.get("step"), "of", d.get("of"), d.get("unit"))
    if d.get("phase") == "deficit-solves" and "step" in d:
        last = d
        count += 1
print("deficit-solves progress records:", count, "last:", last)
