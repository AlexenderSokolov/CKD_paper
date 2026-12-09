#!/usr/bin/env python3
"""Read-only continuation checks. A valid unfinished research handoff exits 2.

This validates transport and evidence structure, not mathematical truth.
Requires Python 3.10+, standard library only. Do not use -O for proof scripts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def safe_file(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative or "\\" in relative:
        raise ValueError("Invalid relative path: " + repr(relative))
    rel = PurePosixPath(relative)
    if rel.is_absolute() or ".." in rel.parts or rel.as_posix() != relative:
        raise ValueError("Unsafe or non-canonical path: " + relative)
    candidate = root.joinpath(*rel.parts)
    if any(p.is_symlink() for p in [candidate, *candidate.parents] if p != root.parent):
        raise ValueError("Symlink in evidence path: " + relative)
    path = candidate.resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError("File missing or outside package: " + relative)
    return path


def run_json(command: list[str], cwd: Path) -> tuple[int, dict, str]:
    proc = subprocess.run(command, cwd=cwd, text=True, encoding="utf-8",
                          capture_output=True, check=False)
    try:
        value = json.loads(proc.stdout)
    except (json.JSONDecodeError, TypeError) as exc:
        raise ValueError("Checker did not return JSON: " + proc.stdout[:1000]) from exc
    if not isinstance(value, dict):
        raise ValueError("Checker returned a non-object")
    return proc.returncode, value, proc.stderr


def evaluate(root: Path, phase: str) -> tuple[dict, int]:
    root = root.resolve()
    errors: list[str] = []
    notices: list[str] = []
    checked = 0
    source_count = 0
    gate: dict = {}
    gate_exit = None
    reopened: list[str] = []
    try:
        manifest = json.loads(safe_file(root, "TRANSFER_MANIFEST.json").read_text(encoding="utf-8"))
        if manifest.get("schema_version") != 1:
            raise ValueError("Unsupported transfer manifest version")
        entries = manifest.get("files")
        if not isinstance(entries, list) or not entries:
            raise ValueError("Transfer manifest has no entries")
        paths = [entry.get("path") for entry in entries]
        if any(not isinstance(p, str) for p in paths) or len(set(paths)) != len(paths):
            raise ValueError("Invalid or duplicate manifest paths")
        if "TRANSFER_MANIFEST.json" in paths:
            raise ValueError("Manifest must not include its own hash")
        if manifest.get("file_count") != len(entries):
            raise ValueError("Transfer manifest file_count mismatch")
        for entry in entries:
            rel = entry["path"]
            expected_sha = entry.get("sha256")
            if (not isinstance(expected_sha, str) or len(expected_sha) != 64
                    or any(c not in "0123456789abcdef" for c in expected_sha)):
                raise ValueError("Invalid SHA-256 in manifest: " + rel)
            mode = entry.get("mode")
            if mode not in {"immutable", "mutable_working_state"}:
                raise ValueError("Unknown manifest mode: " + rel)
            if entry.get("original_uploaded_file") is True:
                source_count += 1
            if phase == "resume" and mode == "mutable_working_state":
                # A working document can change its bytes, not silently disappear.
                try:
                    safe_file(root, rel)
                except (ValueError, OSError) as exc:
                    errors.append(str(exc))
                continue
            try:
                path = safe_file(root, rel)
                if path.stat().st_size != entry.get("size_bytes") or sha256(path) != expected_sha:
                    errors.append("File bytes changed: " + rel)
                checked += 1
            except (ValueError, OSError) as exc:
                errors.append(str(exc))
        if phase == "intake":
            actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
            expected = set(paths) | {"TRANSFER_MANIFEST.json"}
            if actual != expected:
                errors.append("Intake file-set mismatch: " + json.dumps({
                    "extra": sorted(actual - expected), "missing": sorted(expected - actual)}, ensure_ascii=False))
        if errors:
            raise ValueError("Transport validation failed; original scripts were not executed")
        imported = json.loads(safe_file(root, "provenance/IMPORTED_STATE.json").read_text(encoding="utf-8"))
        baseline = json.loads(safe_file(root, "audit/IMPORTED_GATE_RESULT.json").read_text(encoding="utf-8"))
        if source_count != imported["source_archive"]["file_count"] or source_count != 969:
            raise ValueError("Original uploaded file count mismatch")
        work = root / "work"
        register = safe_file(root, "work/plan/04_QUESTION_REGISTER.json")
        if sha256(register) != imported["frozen_register_sha256"]:
            raise ValueError("Frozen original register changed")
        gate_script = safe_file(root, "work/scripts/check_completion.py")
        gate_exit, gate, stderr = run_json([sys.executable, "-B", str(gate_script)], work)
        if stderr.strip():
            notices.append("Original checker stderr: " + stderr.strip())
        if gate_exit not in (0, 2) or gate.get("errors") or gate.get("schema_valid") is not True:
            errors.append("Original completion gate reports invalid evidence structure")
        accepted = gate.get("structurally_accepted", [])
        pending = gate.get("pending", [])
        if not isinstance(accepted, list) or not isinstance(pending, list):
            raise ValueError("Invalid completion output lists")
        if gate.get("registered_questions") != 62:
            errors.append("Original question count must remain 62")
        if phase == "intake":
            if accepted != baseline["structurally_accepted"] or pending != baseline["pending"]:
                errors.append("Imported ledger does not match the verified 51/62 snapshot")
        else:
            reopened = sorted(set(baseline["structurally_accepted"]) - set(accepted))
            if reopened:
                record = json.loads(safe_file(root, "work/outputs/continuation_20261209/REOPENED_ITEMS.json").read_text(encoding="utf-8"))
                items = record.get("items")
                if not isinstance(items, list) or any(not isinstance(v, dict) for v in items):
                    raise ValueError("Reopened items require an object list")
                item_ids = [v.get("id") for v in items]
                if len(item_ids) != len(set(item_ids)):
                    raise ValueError("Duplicate reopened item record")
                mapping = {v.get("id"): v for v in items}
                for qid in reopened:
                    item = mapping.get(qid, {})
                    reason = item.get("reason")
                    evidence = item.get("evidence_paths")
                    if not isinstance(reason, str) or not reason.strip() or not isinstance(evidence, list) or not evidence:
                        errors.append("No substantive reopening record for " + qid)
                        continue
                    for path in evidence:
                        if not isinstance(path, str) or not path.startswith("outputs/"):
                            raise ValueError("Reopening evidence must be work-relative outputs/ paths")
                        if not safe_file(root, "work/" + path).read_bytes().strip():
                            errors.append("Empty reopening evidence for " + qid)
                notices.append("Previously closed original questions were reopened; reasons require mathematical review.")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        errors.append(str(exc))
    integrity_valid = not errors
    structure_complete = bool(integrity_valid and gate_exit == 0
                              and gate.get("evidence_structure_complete") is True)
    status = ("INVALID_HANDOFF_OR_EVIDENCE" if errors else
              "EVIDENCE_STRUCTURE_COMPLETE_FINAL_REVIEW_STILL_REQUIRED" if structure_complete else
              "HANDOFF_VALID_RESEARCH_INCOMPLETE")
    result = {
        "status": status,
        "phase": phase,
        "integrity_valid": integrity_valid,
        "checked_file_count": checked,
        "original_uploaded_file_count": source_count,
        "gate_exit_code": gate_exit,
        "gate": gate,
        "reopened_imported_questions": reopened,
        "errors": errors,
        "notices": notices,
        "notice": "Transport and evidence-structure checks only. This does not prove mathematics, authorize publication, or certify final runtime/sync completion."
    }
    return result, 1 if errors else 0 if structure_complete else 2


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("intake", "resume"), required=True)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    result, code = evaluate(args.root, args.phase)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
