"""Verify the manifest of the extracted, read-only CKD stage handoff."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath


MANIFEST = "outputs/RESULT_MANIFEST.json"


def verify(root: Path) -> dict:
    root = root.resolve()
    manifest = json.loads((root / MANIFEST).read_bytes())
    expected = {}
    casefolded = set()
    errors = []

    for item in manifest["files"]:
        name = item["path"]
        relative = PurePosixPath(name)
        if (not relative.parts or relative.is_absolute() or ".." in relative.parts
                or "\\" in name or ":" in name or relative.as_posix() != name
                or name == MANIFEST or name.casefold() in casefolded):
            errors.append(f"Invalid or repeated manifest path: {name}")
            continue
        casefolded.add(name.casefold())
        expected[name] = item

    actual = set()
    payload_bytes = 0
    for file in root.rglob("*"):
        name = file.relative_to(root).as_posix()
        if file.is_symlink() or not file.resolve().is_relative_to(root):
            errors.append(f"Path leaves the payload or is a link: {name}")
            continue
        if not file.is_file() or name == MANIFEST:
            continue
        actual.add(name)
        if name not in expected:
            errors.append(f"Unlisted file: {name}")
            continue
        data = file.read_bytes()
        payload_bytes += len(data)
        item = expected[name]
        if len(data) != item["bytes"] or hashlib.sha256(data).hexdigest() != item["sha256"]:
            errors.append(f"Size or SHA-256 mismatch: {name}")

    errors.extend(f"Missing file: {name}" for name in sorted(expected.keys() - actual))
    return {
        "package_id": manifest["package_id"],
        "files_checked": len(actual),
        "payload_bytes_checked": payload_bytes,
        "passed": not errors,
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    try:
        result = verify(args.root)
    except (OSError, ValueError, KeyError, TypeError) as error:
        result = {"passed": False, "errors": [str(error)]}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["passed"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
