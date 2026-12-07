#!/usr/bin/env python3
"""Verify the immutable files of an extracted CKD offline task package."""

import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath, PureWindowsPath

PACKAGE_ROOT = Path(__file__).resolve().parent.parent
INPUT_TREES = {"inputs", "plan", "scripts"}
EXCLUDED = {".git", "__pycache__"}
RESERVED_ROOTS = {"results", "outputs", "INPUT_MANIFEST.json", "RESULT_MANIFEST.json"}
CHUNK = 1 << 20


def safe_path(root, name):
    """Resolve a portable relative package path without following symbolic links."""
    if not isinstance(name, str) or not name:
        raise ValueError(f"invalid file path: {name!r}")
    parts = name.split("/")
    if (any(part in {"", ".", ".."} or ":" in part or "\x00" in part for part in parts)
            or "\\" in name or PureWindowsPath(name).drive):
        raise ValueError(f"invalid package-relative path: {name!r}")
    candidate = root
    for part in parts:
        candidate = candidate / part
        if candidate.is_symlink():
            raise ValueError(f"symbolic link is not a package file: {candidate}")
    if not candidate.resolve().is_relative_to(root):
        raise ValueError(f"path escapes package: {name!r}")
    return candidate


def tree_files(directory):
    """Yield regular files in one named tree. Ignore only repository/cache metadata."""
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError(f"expected package directory: {directory}")
    for entry in sorted(directory.iterdir()):
        if entry.name in EXCLUDED:
            continue
        if entry.is_symlink():
            raise ValueError(f"symbolic link in package tree: {entry}")
        if entry.is_dir():
            yield from tree_files(entry)
        elif entry.is_file():
            yield entry
        else:
            raise ValueError(f"not a regular package file: {entry}")


def stream_digest(source, destination=None):
    digest = hashlib.sha256()
    size = 0
    while block := source.read(CHUNK):
        digest.update(block)
        size += len(block)
        if destination is not None:
            destination.write(block)
    return size, digest.hexdigest()


def load_manifest(raw):
    document = json.loads(raw)
    if not isinstance(document, dict) or not isinstance(document.get("files"), list):
        raise ValueError("INPUT_MANIFEST.json must contain a files array")
    records = {}
    for entry in document["files"]:
        if not isinstance(entry, dict) or not isinstance(entry.get("path"), str):
            raise ValueError("invalid manifest file entry")
        name = entry["path"]
        parts = PurePosixPath(name).parts
        if (not parts or parts[0] in RESERVED_ROOTS or set(parts) & EXCLUDED
                or (len(parts) > 1 and parts[0] not in INPUT_TREES)):
            raise ValueError(f"outside immutable package scope: {name!r}")
        if (type(entry.get("bytes")) is not int or entry["bytes"] < 0
                or not isinstance(entry.get("sha256"), str)
                or re.fullmatch(r"[0-9a-fA-F]{64}", entry["sha256"]) is None):
            raise ValueError(f"invalid manifest size or SHA-256: {name!r}")
        if name in records:
            raise ValueError(f"duplicate manifest path: {name!r}")
        records[name] = (entry["bytes"], entry["sha256"].lower())
    return records


def verify(root):
    report = {"ok": False, "manifest_sha256": None, "files_listed": 0,
              "files_verified": 0, "bytes_verified": 0, "errors": []}
    records = {}
    try:
        raw = safe_path(root, "INPUT_MANIFEST.json").read_bytes()
        report["manifest_sha256"] = hashlib.sha256(raw).hexdigest()
        records = load_manifest(raw)
        report["files_listed"] = len(records)
        for required in ("00_START_HERE.md", "PUBLICATION.json"):
            if required not in records:
                report["errors"].append(f"missing manifest entry: {required}")
        for name, expected in records.items():
            try:
                file = safe_path(root, name)
                if not file.is_file():
                    raise ValueError(f"missing regular file: {name}")
                with file.open("rb") as source:
                    actual = stream_digest(source)
                if actual != expected:
                    raise ValueError(f"size or SHA-256 mismatch: {name}")
                report["files_verified"] += 1
                report["bytes_verified"] += actual[0]
            except (OSError, ValueError) as error:
                report["errors"].append(str(error))
        for tree in sorted(INPUT_TREES):
            for file in tree_files(safe_path(root, tree)):
                name = file.relative_to(root).as_posix()
                if name not in records:
                    report["errors"].append(f"unlisted immutable file: {name}")
    except (OSError, ValueError, RuntimeError) as error:
        report["errors"].append(str(error))
    report["ok"] = not report["errors"]
    return report, records


def main():
    report, _ = verify(PACKAGE_ROOT)
    print(json.dumps(report, ensure_ascii=False))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
