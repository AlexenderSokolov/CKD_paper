#!/usr/bin/env bash
# run_original_B.sh -- run the ORIGINAL Task-B/D2 script exactly at its declared interface.
#
# The D2 original (checks.py) takes no arguments, resolves its output path from
# __file__ and writes results.json NEXT TO ITSELF, then exits with 0 iff every
# check passed (docstring: "Run: python -I checks.py").  Running it from the
# package root therefore overwrites results/B_independent_review/results.json.
#
# To keep the delivered D2 artifact byte-identical, this wrapper snapshots it to
# results.original_D2.json before the run, lets the run write results.json at the
# real interface, then stores the fresh output as results.rerun.json and restores
# the delivered bytes to results.json.  Neither the script nor any original is edited.
#
# Usage (from the package root):  bash run_original_B.sh
# Exit status: exit code of the original script; non-zero also if the rerun
#              output fails to match the delivered results.json (outside metadata).

set -u
set -o pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIR="$HERE/results/B_independent_review"
SCRIPT="$DIR/checks.py"
ORIG="$DIR/results.original_D2.json"

echo "== run_original_B.sh =="
echo "cwd: $HERE"
echo "cmd: python3 -I results/B_independent_review/checks.py"
echo

if [ ! -f "$ORIG" ]; then
  cp "$DIR/results.json" "$ORIG"
  echo "[snapshot] results.json -> results.original_D2.json"
fi
ORIG_SHA=$(sha256sum "$ORIG" | cut -d' ' -f1)
echo "sha256(results.original_D2.json)=$ORIG_SHA"
echo

python3 -I "$SCRIPT" 2>&1 | tee "$DIR/original_run.log"
RC=${PIPESTATUS[0]}

echo
echo "exit_code=$RC"

# keep the freshly produced output separately, restore the delivered bytes
if [ -f "$DIR/results.json" ]; then
  mv "$DIR/results.json" "$DIR/results.rerun.json"
fi
cp "$ORIG" "$DIR/results.json"

python3 -I - "$DIR" "$RC" <<'PY'
import json, sys, hashlib, pathlib
d = pathlib.Path(sys.argv[1]); rc = int(sys.argv[2])

rerun = json.loads((d / "results.rerun.json").read_text(encoding="utf-8"))
orig  = json.loads((d / "results.original_D2.json").read_text(encoding="utf-8"))

VOLATILE = ("generated_utc",)
def stable(x):
    return {k: v for k, v in x.items() if k not in VOLATILE}

checks = rerun["checks"]
npass = sum(1 for c in checks if c["passed"])
nfail = len(checks) - npass
print(f"checks={len(checks)}  passed={npass}  failed={nfail}  script_exit_code={rerun['exit_code']}")
nb1 = sum(1 for c in checks if c["part"] == "B1")
nb2 = sum(1 for c in checks if c["part"] == "B2")
print(f"by_part=B1:{nb1},B2:{nb2}")
print("ids=" + ",".join(c["id"] for c in checks))
if nfail:
    print("FAILED: " + ", ".join(c["id"] for c in checks if not c["passed"]))
print(f"prefixes={sorted({c['id'].split('-')[0] for c in checks})}")

print(f"rerun_equals_delivered_except_generated_utc={stable(rerun) == stable(orig)}")
print(f"generated_utc rerun={rerun.get('generated_utc')} delivered={orig.get('generated_utc')}")
print(f"sha256(results.original_D2.json)={hashlib.sha256((d/'results.original_D2.json').read_bytes()).hexdigest()}")
print(f"sha256(results.rerun.json)={hashlib.sha256((d/'results.rerun.json').read_bytes()).hexdigest()}")
print(f"sha256(checks.py)={hashlib.sha256((d/'checks.py').read_bytes()).hexdigest()}")
ok = (stable(rerun) == stable(orig)) and rc == 0 and rerun["exit_code"] == 0
sys.exit(0 if ok else 1)
PY
CMP=$?
echo "comparison_rc=$CMP"
if [ "$RC" -ne 0 ] || [ "$CMP" -ne 0 ]; then
  echo "RESULT: FAIL"
  exit 1
fi
echo "RESULT: PASS"
exit 0
