import json

keys = None
n = 0
for line in open(".probe_q63/dropout_run.log", encoding="utf-8", errors="replace"):
    if not line.startswith("::orx::"):
        continue
    d = json.loads(line[7:])
    if d.get("row") != "source_dropout":
        continue
    m = d["m"]
    n += 1
    keys = list(m) if keys is None else keys

print("rows", n, "cols", len(keys))
for k in keys:
    print(" ", k)
