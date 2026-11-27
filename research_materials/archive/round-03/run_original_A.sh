#!/usr/bin/env bash
# run_original_A.sh -- run the ORIGINAL Task-A/D1 script exactly at its declared interface.
#
# The D1 original (counterexamples.py) takes no arguments, writes
# counterexamples_out.json into the CURRENT working directory, and prints the
# same JSON to stdout (docstring: "Run with: python -I counterexamples.py").
# Therefore this wrapper cds into results/A_proof_repairs and runs it there.
# It does NOT modify the original script or its delivered log.
#
# Usage (from the package root):  bash run_original_A.sh
# Exit status: exit code of the original script; non-zero also if the rerun
#              output fails to match the delivered D1 stdout JSON.

set -u
set -o pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIR="$HERE/results/A_proof_repairs"
SCRIPT="$DIR/counterexamples.py"

echo "== run_original_A.sh =="
echo "cwd: $DIR"
echo "cmd: python3 -I counterexamples.py"
echo

cd "$DIR" || exit 2
python3 -I counterexamples.py 2>&1 | tee original_run.log
RC=${PIPESTATUS[0]}

echo
echo "exit_code=$RC"

# --- structural report + comparison against the delivered D1 stdout ----------
python3 -I - "$DIR" "$RC" <<'PY'
import json, sys, re, hashlib, pathlib
d = pathlib.Path(sys.argv[1]); rc = int(sys.argv[2])

out = json.loads((d / "counterexamples_out.json").read_text(encoding="utf-8"))

# delivered D1 stdout = counterexamples.log (bytes as delivered), with the
# trailing "[written] counterexamples_out.json" banner removed.
raw = (d / "counterexamples.log").read_text(encoding="utf-8")
cut = raw.rfind("\n[written]")
delivered = json.loads(raw[:cut] if cut != -1 else raw)

# count scalar evidence leaves
def leaves(x):
    if isinstance(x, dict):
        for v in x.values(): yield from leaves(v)
    elif isinstance(x, list):
        for v in x: yield from leaves(v)
    else:
        yield x

def bools(x):
    if isinstance(x, dict):
        for v in x.values(): yield from bools(v)
    elif isinstance(x, list):
        for v in x: yield from bools(v)
    elif isinstance(x, bool):
        yield x

secs = list(out.keys())
nleaf = sum(1 for lv in leaves(out) if not isinstance(lv, (dict, list)))
tf = list(bools(out))

COUNTEREXAMPLES = {
    "A1_PE2": "PE-2 对无限重排不变（否证）",
    "A1_recovery_separation": "同一多重集两种排序的恢复极限分离",
    "A1_block_variant": "block order 的 ΣΔ² 发散（单调序饱和）",
    "A2": "条件数上界 q≤(1−1/(4m·cond·L))^{1/2}（精确否证）",
    "A3_abstract": "秩一抽象反例：Δ=0 但 degree-one sector ⊄ V",
    "A3_family": "伴随族周期轨道 Δ>0 且 V∩H₁={0}",
}

print(f"sections={len(secs)}  {secs}")
print(f"scalar_evidence_fields={nleaf}  boolean_fields={len(tf)} (true={sum(tf)}, false={len(tf)-sum(tf)})")
print(f"counterexample_items={len(COUNTEREXAMPLES)}")
for k, v in COUNTEREXAMPLES.items():
    print(f"  [{'reproduced' if k in out else 'MISSING'}] {k}: {v}")

same = out == delivered
print(f"rerun_json_equals_delivered_D1_stdout={same}")
if not same:
    # localise the first difference
    def walk(a, b, p=""):
        if isinstance(a, dict) and isinstance(b, dict):
            for k in sorted(set(a) | set(b)):
                if k not in a or k not in b:
                    print(f"  key-only {p}/{k}"); continue
                yield from walk(a[k], b[k], f"{p}/{k}")
        elif isinstance(a, list) and isinstance(b, list):
            if len(a) != len(b): print(f"  length {p}: {len(a)} vs {len(b)}")
            for i, (u, v) in enumerate(zip(a, b)): yield from walk(u, v, f"{p}[{i}]")
        elif a != b:
            print(f"  DIFF {p}: {a!r} vs {b!r}")
    list(walk(out, delivered))

print(f"sha256(counterexamples.py)={hashlib.sha256((d/'counterexamples.py').read_bytes()).hexdigest()}")
print(f"sha256(counterexamples_out.json)={hashlib.sha256((d/'counterexamples_out.json').read_bytes()).hexdigest()}")
sys.exit(0 if (same and rc == 0) else 1)
PY
CMP=$?
echo "comparison_rc=$CMP"
if [ "$RC" -ne 0 ] || [ "$CMP" -ne 0 ]; then
  echo "RESULT: FAIL"
  exit 1
fi
echo "RESULT: PASS"
exit 0
