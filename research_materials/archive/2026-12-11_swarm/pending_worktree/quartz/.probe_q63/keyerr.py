from pathlib import Path
from runpy import run_path

mod = run_path(str(Path(".probe_q63/dropout.py")), run_name="dropout_probe")
try:
    mod["partition_source"](7, [], [], None, None)
except KeyError as exc:
    print("partition_source(7, ...) raises KeyError:", exc)
else:
    print("no error")
