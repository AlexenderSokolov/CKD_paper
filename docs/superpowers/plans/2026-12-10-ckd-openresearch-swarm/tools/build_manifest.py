#!/usr/bin/env python3
"""Rebuild the initial transport inventory, verifying all baseline proof bytes."""
from __future__ import annotations
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
HANDOFF = Path(__file__).resolve().parents[1]
BASE = "25800133932bd1dd3bc45f2a898d972c6c9c2828"
PKG = "research_materials/theory_work/exact_closure_2026-12-09"
MUTABLE_DOCS = {"docs/CKD_GitHub_Start_Prompt_2026-12-10.md"}
ROOT_FILES = [".gitattributes", "AGENTS.md", "README.md", "START_HERE.md", "OPENRESEARCH_START_HERE.md"]

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def git_blob(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def main() -> None:
    raw = subprocess.run(
        ["git", "ls-tree", "-r", "-z", "--full-tree", BASE, "--", PKG, "docs"],
        cwd=ROOT, check=True, capture_output=True).stdout
    baseline = []
    paths = set(ROOT_FILES)
    for row in raw.split(b"\0"):
        if not row:
            continue
        info, path_bytes = row.split(b"\t", 1)
        mode, kind, oid = info.decode().split()
        path = path_bytes.decode("utf-8")
        if kind != "blob":
            raise ValueError(f"Unsupported baseline object: {path}")
        p = ROOT / path
        if not p.is_file() or p.is_symlink():
            raise ValueError(f"Baseline file missing or symlink: {path}")
        data = p.read_bytes()
        unchanged = git_blob(data) == oid
        if not unchanged and path not in MUTABLE_DOCS:
            raise ValueError(f"Unexpected baseline modification: {path}")
        baseline.append({"path": path, "git_blob_sha1": oid,
                         "role": "math_baseline" if path.startswith(PKG + "/") else "supporting_baseline",
                         "preserved_in_handoff": unchanged})
        paths.add(path)
    inv = HANDOFF / "provenance/baseline_git_inventory.json"
    inv.write_text(json.dumps({"math_baseline_commit": BASE, "files": baseline},
                             ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    manifest_path = HANDOFF / "MANIFEST.json"
    for path in HANDOFF.rglob("*"):
        if path.is_file() and path != manifest_path and "__pycache__" not in path.parts:
            if path.is_symlink():
                raise ValueError(f"Symlink in handoff: {path}")
            paths.add(path.relative_to(ROOT).as_posix())
    baseline_map = {item["path"]: item for item in baseline}
    files = []
    for path in sorted(paths):
        p = ROOT / path
        if not p.is_file() or p.is_symlink():
            raise ValueError(f"Invalid inventory file: {path}")
        data = p.read_bytes()
        original = baseline_map.get(path)
        role = original["role"] if original and original["preserved_in_handoff"] else "handoff"
        files.append({"path": path, "size": len(data), "sha256": sha(data), "role": role})
    manifest = {
        "schema_version": 1, "as_of_date": "2026-12-10", "timezone": "Asia/Shanghai",
        "math_baseline_commit": BASE, "package_root": "CKD_OpenResearch_Swarm_2026-12-10",
        "scope": "Complete exact theory package, repository navigation and new Swarm handoff",
        "research_status": "INCOMPLETE", "accepted_parent_count": 53,
        "original_parent_count": 62,
        "manifest_self_excluded": True,
        "file_count_excluding_manifest": len(files),
        "bytes_excluding_manifest": sum(item["size"] for item in files),
        "files": files,
        "notice": "Hashes preserve this initial snapshot; they do not establish mathematical truth or future research completion."
    }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                             encoding="utf-8", newline="\n")
    print(json.dumps({k: manifest[k] for k in
                      ("file_count_excluding_manifest", "bytes_excluding_manifest", "math_baseline_commit")}))

if __name__ == "__main__":
    main()
