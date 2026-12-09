"""Re-run the supplied checks without changing the supplied source tree."""
from pathlib import Path
import ast
import hashlib
import json
import os
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "ckd_review_source"
CHECKS = SOURCE / "research_materials/theory_work/noiseless_swarm/checks"
OUTPUT = ROOT / "audit_work" / "fresh_logs"
OUTPUT.mkdir(parents=True, exist_ok=True)
env = dict(os.environ)
env.update(OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
records = []
for script in sorted(CHECKS.glob("check_*.py")):
    start = time.monotonic()
    command = [sys.executable, "-B", str(script)]
    try:
        result = subprocess.run(command, cwd=SOURCE, env=env, capture_output=True, text=True, timeout=60)
        stdout, stderr, code = result.stdout, result.stderr, result.returncode
    except subprocess.TimeoutExpired as error:
        stdout = error.stdout or b""
        stderr = error.stderr or b""
        stdout = stdout.decode(errors="replace") if isinstance(stdout, bytes) else stdout
        stderr = stderr.decode(errors="replace") if isinstance(stderr, bytes) else stderr
        stderr += "\nAUDIT: timeout at 60 seconds.\n"
        code = 124
    text = stdout + ("\nSTDERR:\n" + stderr if stderr else "")
    log = OUTPUT / (script.stem + ".log")
    log.write_text(text)
    tree = ast.parse(script.read_text())
    assertion_count = sum(isinstance(node, ast.Assert) for node in ast.walk(tree))
    require_count = sum(
        isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "require"
        for node in ast.walk(tree)
    )
    last_record = None
    if stdout.splitlines():
        try:
            last_record = json.loads(stdout.splitlines()[-1])
        except json.JSONDecodeError:
            pass
    mode = "explicit_pass_marker" if "ALL PASS" in stdout else "explicit_require_and_json"
    completed = (
        code == 0
        and '"all_pass": false' not in stdout
        and ("ALL PASS" in stdout or (assertion_count + require_count > 0 and isinstance(last_record, dict)))
    )
    record = {
        "script": str(script.relative_to(SOURCE)),
        "sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "returncode": code,
        "checks_completed_without_error": completed,
        "verification_mode": mode,
        "assertion_statements": assertion_count,
        "require_calls": require_count,
        "elapsed_seconds": round(time.monotonic() - start, 3),
        "log": str(log.relative_to(ROOT)),
        "last_lines": stdout.splitlines()[-3:],
    }
    records.append(record)
    print(json.dumps(record, ensure_ascii=False), flush=True)
    (OUTPUT / "summary.json").write_text(json.dumps(records, ensure_ascii=False, indent=2))
print(json.dumps({"total": len(records), "completed_without_error": sum(x["checks_completed_without_error"] for x in records)}, ensure_ascii=False), flush=True)
raise SystemExit(0 if all(x["checks_completed_without_error"] for x in records) else 1)
