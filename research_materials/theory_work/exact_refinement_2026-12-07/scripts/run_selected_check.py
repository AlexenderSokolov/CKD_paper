#!/usr/bin/env python3
"""Run one manifest-listed original check from the offline source snapshot."""

import argparse
import json
import re
import subprocess
import sys
import tempfile
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
from verify_inputs import PACKAGE_ROOT, safe_path, stream_digest, verify

SOURCE = "inputs/source_snapshot"
TIMEOUT_SECONDS = 60


def select_check(root, query, records):
    source = safe_path(root, SOURCE)
    path = safe_path(source, query)
    if not re.fullmatch(r"check_[A-Za-z0-9_-]+\.py", path.name):
        raise ValueError("specify a check_*.py filename or its source-relative path")
    prefix = SOURCE + "/"
    if "/" in query:
        candidates = [prefix + query] if prefix + query in records else []
    else:
        candidates = [name for name in records if name.startswith(prefix) and Path(name).name == query]
    if len(candidates) != 1:
        raise ValueError(f"expected one listed check, found {len(candidates)}: {candidates}")
    return source, safe_path(root, candidates[0]), candidates[0]


@contextmanager
def single_writer(lock):
    """An OS lock is released even when the wrapper is interrupted."""
    with lock.open("a+b") as handle:
        if sys.platform == "win32":
            import msvcrt
            if not handle.tell():
                handle.write(b"\0")
                handle.flush()
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def run(root, query):
    report, records = verify(root)
    if not report["ok"]:
        raise ValueError(f"input verification failed: {json.dumps(report, ensure_ascii=False)}")
    source, check, entry = select_check(root, query, records)
    result_dir = safe_path(root, "results/checks")
    result_dir.mkdir(parents=True, exist_ok=True)
    output_dir = safe_path(root, "outputs")
    output_dir.mkdir(exist_ok=True)
    lock = safe_path(root, f"outputs/.ckd-running-{check.stem}.lock")
    command = [sys.executable, "-B", str(check)]
    with single_writer(lock), tempfile.TemporaryDirectory(dir=output_dir, prefix=".ckd-pending-") as temp:
        log = Path(temp) / f"{check.stem}.log"
        receipt = Path(temp) / f"{check.stem}.json"
        started = datetime.now(timezone.utc).isoformat()
        start = time.monotonic()
        with log.open("wb") as stream:
            try:
                result = subprocess.run(command, cwd=source, stdin=subprocess.DEVNULL,
                                        stdout=stream, stderr=subprocess.STDOUT,
                                        timeout=TIMEOUT_SECONDS, check=False)
                status = "exited"
                exit_code = result.returncode
            except subprocess.TimeoutExpired:
                status = "timed_out"
                exit_code = 124
            except OSError as error:
                stream.write(f"Failed to start selected check: {error}\n".encode())
                status = "launch_error"
                exit_code = 1
        elapsed = time.monotonic() - start
        with log.open("rb") as stream:
            log_size, log_digest = stream_digest(stream)
        data = {
            "source_relative_path": check.relative_to(source).as_posix(),
            "script_sha256": records[entry][1], "input_manifest_sha256": report["manifest_sha256"],
            "cwd": SOURCE, "command": command, "started_utc": started,
            "elapsed_seconds": round(elapsed, 3), "timeout_seconds": TIMEOUT_SECONDS,
            "status": status, "exit_code": exit_code,
            "log": f"results/checks/{log.name}", "log_bytes": log_size, "log_sha256": log_digest,
            "scope": "records this program's execution and assertions only",
        }
        receipt.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        log.replace(safe_path(root, data["log"]))
        receipt.replace(safe_path(root, f"results/checks/{receipt.name}"))
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("check", help="manifest-listed filename or path relative to inputs/source_snapshot/")
    args = parser.parse_args()
    try:
        data = run(PACKAGE_ROOT, args.check)
        print(json.dumps(data, ensure_ascii=False))
        return data["exit_code"] if 0 <= data["exit_code"] <= 255 else 1
    except (OSError, ValueError, RuntimeError) as error:
        print(f"run_selected_check: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
