"""Time kernel_inputs end to end for a candidate degree list, without solving."""
import sys
import time
from pathlib import Path
from runpy import run_path

here = Path(__file__).with_name
core = run_path(str(here("check_fock_budget.py")), run_name="core")
mod = run_path(str(here("check_attenuated_nodes.py")), init_globals={"core": core})
degrees = tuple(int(x) for x in sys.argv[1:])
print("degrees", degrees, flush=True)
start = time.perf_counter()
weight, weight_den = core["weight_polynomial"](mod["WEIGHT_ORDER"])
print(f"weight_polynomial({mod['WEIGHT_ORDER']}) {len(weight)} terms, "
      f"{time.perf_counter() - start:.1f}s", flush=True)
last_report = [0.0]


def report(**fields):
    now = time.perf_counter()
    if now - last_report[0] > 15:
        last_report[0] = now
        print(f"  t={now - start:.1f}s {fields}", flush=True)


start = time.perf_counter()
denominators, moments, systems = mod["kernel_inputs"](degrees, weight, report)
total = time.perf_counter() - start
for n, (modes, _) in systems.items():
    print(f"n={n} modes={len(modes)}", flush=True)
print(f"kernel_inputs total {total:.1f}s", flush=True)
