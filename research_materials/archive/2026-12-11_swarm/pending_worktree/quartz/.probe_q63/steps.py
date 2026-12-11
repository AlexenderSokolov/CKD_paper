import json

mx = 0
cnt = 0
for line in open(".probe_q63/dropout_run.log", encoding="utf-8", errors="replace"):
    if not line.startswith("::orx::"):
        continue
    d = json.loads(line[7:])
    if "row" in d or "phase" in d:
        continue
    cnt += 1
    mx = max(mx, d.get("step", 0))
print("progress lines", cnt, "max step", mx)
