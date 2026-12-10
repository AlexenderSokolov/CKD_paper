#!/usr/bin/env python3
"""Export the verified initial handoff as a reproducible ZIP and detached receipt."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
HANDOFF = Path(__file__).resolve().parents[1]

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="Destination ZIP outside the repository")
    parser.add_argument("--source-commit", default=None, help="Actual handoff content commit, when known")
    args = parser.parse_args()
    output = args.output.resolve()
    if output.is_relative_to(ROOT.resolve()):
        parser.error("Export outside the repository to keep the source manifest noncircular.")
    if output.exists():
        parser.error("Destination already exists; choose a new export path.")
    proc = subprocess.run([sys.executable, "-B", str(HANDOFF / "tools/verify_handoff.py")],
                          cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
                          env=dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8"))
    if proc.returncode:
        print(proc.stdout)
        print(proc.stderr, file=sys.stderr)
        return proc.returncode
    verification = json.loads(proc.stdout)
    manifest = json.loads((HANDOFF / "MANIFEST.json").read_bytes())
    rootname = manifest["package_root"]
    paths = sorted([item["path"] for item in manifest["files"]] +
                   [(HANDOFF / "MANIFEST.json").relative_to(ROOT).as_posix()])
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for relative in paths:
            data = (ROOT / relative).read_bytes()
            info = zipfile.ZipInfo(rootname + "/" + relative, (2026, 12, 10, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            info.create_system = 3
            archive.writestr(info, data)
    data = output.read_bytes()
    receipt = {
        "schema_version": 1, "artifact": output.name, "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "archive_entries": len(paths), "math_baseline_commit": manifest["math_baseline_commit"],
        "handoff_content_commit": args.source_commit,
        "research_status": "INCOMPLETE", "accepted_original": 53, "original_questions": 62,
        "handoff_ready": True, "swarm_started": False,
        "source_verification": verification,
        "notice": "Detached distribution receipt. This is not the final I0 research delivery receipt."
    }
    receipt_path = output.with_suffix(".receipt.json")
    receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8", newline="\n")
    print(json.dumps({"archive": str(output), "receipt": str(receipt_path),
                      "sha256": receipt["sha256"], "bytes": len(data), "entries": len(paths)},
                     ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
