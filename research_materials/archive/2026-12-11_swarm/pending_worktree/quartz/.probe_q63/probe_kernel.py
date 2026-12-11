"""Time and size the exact kernel-power growth; stop before it becomes infeasible."""
import sys
import time
from pathlib import Path
from runpy import run_path

core = run_path(str(Path(__file__).with_name("check_fock_budget.py")), run_name="core")
target = int(sys.argv[1])
power = {(0, 0, 0, 0): 1}
start = time.perf_counter()
for p in range(1, target + 1):
    power = core["next_kernel_power"](power)
    if p % 8 == 0 or p == target:
        print(f"p={p} terms={len(power)} t={time.perf_counter()-start:.1f}s", flush=True)
