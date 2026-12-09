#!/usr/bin/env python3
"""Read-only verification of this frozen handoff package."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

CORE_FILES = {
    "00_START_HERE.md", "START_SWARM_PROMPT.md",
    "plan/00_SCOPE_AND_SUCCESS.md", "plan/01_EXECUTION_PLAN.md",
    "plan/02_SWARM_RUNTIME.md", "plan/03_REVIEW_AND_CLOSURE.md",
    "plan/04_QUESTION_REGISTER.json",
    "tasks/00_REPAIRS_AND_BASELINE.md", "tasks/A_L1_L2_ALL_REMAINING.md",
    "tasks/B_DEPTH_ALL_REMAINING.md", "tasks/C_L3_L4_ALL_REMAINING.md",
    "tasks/99_INTEGRATION.md",
    "templates/CLOSURE_LEDGER.json", "templates/REVIEW_RECORD.json",
    "templates/REVIEW_NOTE.md", "templates/THEOREM_RESULT.md", "templates/CLAIMS.csv",
    "scripts/verify_package.py", "scripts/check_completion.py",
    "scripts/test_completion_gate.py",
}


def valid_sha256(value: object) -> bool:
    return (isinstance(value, str) and len(value) == 64
            and all(char in "0123456789abcdef" for char in value))


def load_manifest(root: Path) -> tuple[dict, bytes]:
    data = (root / "PACKAGE_MANIFEST.json").read_bytes()
    manifest = json.loads(data)
    if not isinstance(manifest, dict):
        raise ValueError("Package manifest must be an object")
    if not isinstance(manifest.get("package_id"), str) or not manifest["package_id"].strip():
        raise ValueError("Package manifest requires a nonempty package_id")
    items = manifest.get("files")
    if not isinstance(items, list) or not items:
        raise ValueError("Package manifest files must be a nonempty list")
    paths = set()
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("Every manifest entry must be an object")
        name = item.get("path")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Every manifest entry requires a nonempty path")
        rel = Path(name)
        if (rel.is_absolute() or ".." in rel.parts or "\\" in name
                or rel.as_posix() != name or name == "PACKAGE_MANIFEST.json"):
            raise ValueError("Unsafe, noncanonical or self-referential manifest path: " + name)
        if name in paths:
            raise ValueError("Duplicate manifest path: " + name)
        paths.add(name)
        size = item.get("bytes")
        if type(size) is not int or size < 0:
            raise ValueError("Manifest bytes must be a nonnegative integer: " + name)
        if not valid_sha256(item.get("sha256")):
            raise ValueError("Manifest SHA-256 must contain 64 lowercase hex digits: " + name)
    missing = sorted(CORE_FILES - paths)
    if missing:
        raise ValueError("Package manifest omits core files: " + ", ".join(missing))
    return manifest, data


def verify_package(root: Path) -> dict:
    root = root.resolve()
    manifest, manifest_data = load_manifest(root)
    failures = []
    for item in manifest["files"]:
        name = item["path"]
        target = (root / name).resolve()
        if not target.is_relative_to(root):
            failures.append({"path": name, "reason": "outside package"})
            continue
        if not target.is_file():
            failures.append({"path": name, "reason": "missing"})
            continue
        data = target.read_bytes()
        if name in CORE_FILES and not data.strip():
            failures.append({"path": name, "reason": "empty core file"})
        if len(data) != item["bytes"] or hashlib.sha256(data).hexdigest() != item["sha256"]:
            failures.append({"path": name, "reason": "size or SHA-256 mismatch"})
    return {
        "package": manifest["package_id"],
        "files_checked": len(manifest["files"]),
        "required_core_files": len(CORE_FILES),
        "failures": failures,
        "passed": not failures,
        "manifest_sha256": hashlib.sha256(manifest_data).hexdigest(),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        result = verify_package(args.root)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["passed"] else 2
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(json.dumps({"passed": False, "error": str(error)}, ensure_ascii=False))
        return 3

if __name__ == "__main__":
    raise SystemExit(main())

