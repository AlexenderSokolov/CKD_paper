import json

L = open("E:/openresearch/run-logs/c695af83-fe07-4fd2-aa7e-fa7db76e0870.log",
         encoding="utf-8").read().splitlines()
prefix = "::orx:: "
steps = []
for ln in L:
    if not ln.startswith(prefix):
        continue
    ev = json.loads(ln[len(prefix):])
    if set(ev) == {"step"}:
        steps.append(ev["step"])
print("bare step lines:", len(steps))
print("first:", steps[:4])
print("last:", steps[-4:])
print("monotone:", all(b > a for a, b in zip(steps, steps[1:])))
print("max:", max(steps))
gaps = [(a, b) for a, b in zip(steps, steps[1:]) if b - a != 8]
print("non-8 gaps:", gaps[:5], "count:", len(gaps))
phase = [json.loads(ln[len(prefix):]) for ln in L
         if ln.startswith(prefix) and '"phase"' in ln]
for p in phase:
    print("phase:", p)
