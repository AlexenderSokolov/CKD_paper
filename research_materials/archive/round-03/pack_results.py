#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pack_results.py -- build results_manifest.json + CKD_R03_RESULTS.zip + .sha256.

Run from the package root:

    python3 pack_results.py

Hard gates (missing -> exit 1):
    results/ROUND_03_REPORT.md
    results/CLAIM_STATUS_DIFF.csv
    results/A_proof_repairs/statement.md
    results/A_proof_repairs/proof.md
    results/B_independent_review/review_matrix.csv
    results/B_independent_review/independent_proofs.md
    results/C_story_and_claims/central_idea.md
    results/C_story_and_claims/claim_gate.csv

`results/NEXT_TASKS.md` is deliberately NOT a hard gate (Round 03 acceptance treats
it as a manual check); the script prints its presence/absence as MANUAL-CHECK.

Guarantees checked before a PASS is printed:
    * every archive member is a regular file under the package root
    * no absolute member path, no ".." component
    * <= 400 members
    * ZipFile.testzip() is None
    * results_manifest.json is inside the archive and matches the archived bytes
    * the manifest lists every other member (one line per file, path -> sha256)
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import sys
import zipfile

ROOT = os.path.abspath(os.path.dirname(__file__))
ZIP_NAME = "CKD_R03_RESULTS.zip"
SHA_NAME = ZIP_NAME + ".sha256"
MANIFEST = "results_manifest.json"
MAX_FILES = 400

GATES = [
    "results/ROUND_03_REPORT.md",
    "results/CLAIM_STATUS_DIFF.csv",
    "results/A_proof_repairs/statement.md",
    "results/A_proof_repairs/proof.md",
    "results/B_independent_review/review_matrix.csv",
    "results/B_independent_review/independent_proofs.md",
    "results/C_story_and_claims/central_idea.md",
    "results/C_story_and_claims/claim_gate.csv",
]
TREES = [
    "results/A_proof_repairs",
    "results/B_independent_review",
    "results/C_story_and_claims",
    "results/D_experiments",
    "results/E_novelty_audit",
]
ROOT_TOOLS = ["pack_results.py", "run_original_A.sh", "run_original_B.sh"]

EXCLUDE_NAMES = {ZIP_NAME, SHA_NAME, MANIFEST, "pre_paper.sha256", "post_paper.sha256"}
EXCLUDE_DIRS = {"__pycache__", ".git", ".ipynb_checkpoints"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(msg):
    print(f"FAIL: {msg}")
    sys.exit(1)


def collect():
    """Sorted list of (arcname, abspath) with every guard applied."""
    out = []
    for base in TREES:
        absbase = os.path.join(ROOT, base)
        if not os.path.isdir(absbase):
            fail(f"missing directory {base}/")
        for dirpath, dirnames, filenames in os.walk(absbase):
            dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDE_DIRS)
            for fn in sorted(filenames):
                if fn in EXCLUDE_NAMES or fn.endswith(".pyc"):
                    continue
                full = os.path.join(dirpath, fn)
                if os.path.islink(full) or not os.path.isfile(full):
                    fail(f"not a regular file: {full}")
                rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
                out.append((rel, full))
    # top-level files of results/ (ROUND_03_REPORT.md, CLAIM_STATUS_DIFF.csv, ...)
    resdir = os.path.join(ROOT, "results")
    if not os.path.isdir(resdir):
        fail("missing results/ directory")
    for fn in sorted(os.listdir(resdir)):
        full = os.path.join(resdir, fn)
        if os.path.isfile(full) and fn not in EXCLUDE_NAMES and not fn.endswith(".pyc"):
            out.append((f"results/{fn}", full))

    for tool in ROOT_TOOLS:
        full = os.path.join(ROOT, tool)
        if os.path.isfile(full):
            out.append((tool, full))
    out.sort(key=lambda t: t[0])
    return out


def main():
    for g in GATES:
        if not os.path.isfile(os.path.join(ROOT, g)):
            fail(f"hard-gate file missing: {g}")
    print(f"PASS: {len(GATES)} hard-gate files present")

    nt = os.path.join(ROOT, "results/NEXT_TASKS.md")
    print(f"MANUAL-CHECK: results/NEXT_TASKS.md "
          f"{'present' if os.path.isfile(nt) else 'MISSING (not a script gate)'}")

    entries = collect()

    for rel, _ in entries:
        if rel.startswith("/") or ".." in rel.split("/") or "\\" in rel:
            fail(f"unsafe member path: {rel}")
    n = len(entries) + 1  # + results_manifest.json
    if n > MAX_FILES:
        fail(f"too many files: {n} > {MAX_FILES}")
    print(f"PASS: {n} files (<= {MAX_FILES}), no absolute path, no '..'")

    manifest = {rel: sha256(full) for rel, full in entries}
    manifest_bytes = json.dumps(manifest, indent=2, sort_keys=True).encode("utf-8") + b"\n"
    with open(os.path.join(ROOT, MANIFEST), "wb") as fh:
        fh.write(manifest_bytes)

    # deterministic archive: sorted members, fixed timestamps, stored compression
    # level fixed so the SHA-256 is reproducible on the same zlib.
    tmp = os.path.join(ROOT, ZIP_NAME + ".tmp")
    with zipfile.ZipFile(tmp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel, full in entries:
            with open(full, "rb") as fh:
                data = fh.read()
            info = zipfile.ZipInfo(rel, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o644 & 0xFFFF) << 16
            zf.writestr(info, data)
        info = zipfile.ZipInfo(MANIFEST, date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = (0o644 & 0xFFFF) << 16
        zf.writestr(info, manifest_bytes)

    # --- audit the archive we just wrote -------------------------------------
    with zipfile.ZipFile(tmp) as zf:
        bad = zf.testzip()
        if bad is not None:
            fail(f"testzip() reported a corrupt member: {bad}")
        names = zf.namelist()
        if MANIFEST not in names:
            fail("results_manifest.json missing from archive")
        for nm in names:
            if nm.startswith("/") or ".." in nm.split("/"):
                fail(f"unsafe member in archive: {nm}")
        for g in GATES:
            if g not in names:
                fail(f"hard-gate file not archived: {g}")
        extra = set(names) - set(manifest) - {MANIFEST}
        missing = set(manifest) - set(names)
        if extra or missing:
            fail(f"manifest/archive mismatch: extra={sorted(extra)} missing={sorted(missing)}")
        archived_manifest = json.loads(zf.read(MANIFEST))
        if archived_manifest != manifest:
            fail("archived manifest does not match the manifest on disk")
        # byte check: every member hash equals the manifest entry
        for nm in names:
            if nm == MANIFEST:
                continue
            if hashlib.sha256(zf.read(nm)).hexdigest() != manifest[nm]:
                fail(f"sha256 mismatch inside archive: {nm}")

    os.replace(tmp, os.path.join(ROOT, ZIP_NAME))
    digest = sha256(os.path.join(ROOT, ZIP_NAME))
    with open(os.path.join(ROOT, SHA_NAME), "w", encoding="utf-8") as fh:
        fh.write(f"{digest}  {ZIP_NAME}\n")

    print(f"PASS: testzip() is None; {len(names)} members; manifest entries {len(manifest)}")
    print(f"PASS: {ZIP_NAME} SHA-256 {digest}")
    print(f"PASS: {SHA_NAME} written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
