#!/usr/bin/env python3
"""Create a verified, self-contained checkpoint or final CKD results archive."""

import argparse
import json
import re
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
from verify_inputs import PACKAGE_ROOT, safe_path, stream_digest, tree_files, verify

REQUIRED_RESULTS = (
    "results/01_claims.csv", "results/02_tasks.csv", "results/FINAL_REPORT.md",
    "results/RUN_LOG.md", "results/NEXT_STEPS.md",
)


def check_final_records(archive):
    entries = set(archive.namelist())
    for name in REQUIRED_RESULTS:
        if name not in entries or not archive.read(name).strip():
            raise ValueError(f"final package requires nonempty {name}; use --checkpoint for a draft")
    if not re.search(rb"\bstop_status\b", archive.read("results/RUN_LOG.md"), re.IGNORECASE):
        raise ValueError("final RUN_LOG.md needs a human-recorded stop_status marker")


def pack(root, checkpoint):
    report, records = verify(root)
    if not report["ok"]:
        raise ValueError(f"input verification failed: {json.dumps(report, ensure_ascii=False)}")
    files = set(records) | {"INPUT_MANIFEST.json"}
    results = safe_path(root, "results")
    if results.exists():
        files.update(file.relative_to(root).as_posix() for file in tree_files(results))
    if not checkpoint:
        for name in REQUIRED_RESULTS:
            if name not in files:
                raise ValueError(f"final package requires {name}; use --checkpoint for a draft")

    output = safe_path(root, "outputs")
    output.mkdir(exist_ok=True)
    now = datetime.now(timezone.utc)
    kind = "CHECKPOINT" if checkpoint else "RESULTS"
    target = output / f"CKD_EXACT_REFINEMENT_{kind}_{now:%Y%m%dT%H%M%S%fZ}.zip"
    file_records = []
    with tempfile.NamedTemporaryFile(dir=output, prefix=".ckd-pending-", delete=False) as temp:
        pending = Path(temp.name)
    try:
        with zipfile.ZipFile(pending, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for name in sorted(files):
                path = safe_path(root, name)
                with path.open("rb") as source, archive.open(name, "w", force_zip64=True) as dest:
                    size, digest = stream_digest(source, dest)
                if name in records and (size, digest) != records[name]:
                    raise ValueError(f"immutable file changed during packaging: {name}")
                if name == "INPUT_MANIFEST.json" and digest != report["manifest_sha256"]:
                    raise ValueError("INPUT_MANIFEST.json changed during packaging")
                file_records.append({"path": name, "bytes": size, "sha256": digest})
            if not checkpoint:
                check_final_records(archive)
            manifest = {
                "kind": "checkpoint" if checkpoint else "final",
                "created_utc": now.isoformat(),
                "input_manifest_sha256": report["manifest_sha256"],
                "files": file_records,
                "note": "files lists every member except RESULT_MANIFEST.json itself",
            }
            archive.writestr("RESULT_MANIFEST.json", json.dumps(manifest, indent=2, ensure_ascii=False))
        with zipfile.ZipFile(pending) as saved:
            bad_member = saved.testzip()
            if bad_member is not None:
                raise ValueError(f"archive read-back failed for {bad_member}")
        pending.replace(target)
    finally:
        pending.unlink(missing_ok=True)
    return {
        "archive": str(target), "kind": manifest["kind"], "file_count": len(file_records),
        "input_manifest_sha256": report["manifest_sha256"],
        "stop_status_marker_required": not checkpoint,
        "stop_status_independently_verified_by_packer": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkpoint", action="store_true",
                        help="label a draft archive CHECKPOINT and allow incomplete results")
    args = parser.parse_args()
    try:
        print(json.dumps(pack(PACKAGE_ROOT, args.checkpoint), ensure_ascii=False))
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile) as error:
        print(f"pack_results: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
