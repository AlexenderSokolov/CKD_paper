#!/usr/bin/env python3
"""Verify the initial portable CKD Swarm handoff without Git or network access."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[5]
HANDOFF = Path(__file__).resolve().parents[1]
PKG = ROOT / "research_materials/theory_work/exact_closure_2026-12-09"
W = PKG / "work"
BASE = "25800133932bd1dd3bc45f2a898d972c6c9c2828"
EXPECTED_PENDING = {"A-L2.3", "BP.2", "B3.3-paths", "B3.3-universal",
                    "B3.4", "B3.6", "I0.1", "I0.2", "I0.3"}

def need(test: bool, message: str) -> None:
    if not test:
        raise ValueError(message)

def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def load_json(path: Path) -> dict:
    return json.loads(path.read_bytes())

def safe_file(relative: str) -> Path:
    posix = PurePosixPath(relative)
    need(not posix.is_absolute() and ".." not in posix.parts
         and "\\" not in relative and posix.as_posix() == relative, f"Unsafe path: {relative}")
    candidate = ROOT.joinpath(*posix.parts)
    need(candidate.is_file() and not candidate.is_symlink(), f"Missing regular file: {relative}")
    need(candidate.resolve().is_relative_to(ROOT.resolve()), f"Outside root: {relative}")
    return candidate

def question_digest(q: dict) -> str:
    return digest(json.dumps(q, ensure_ascii=False, sort_keys=True,
                             separators=(",", ":")).encode("utf-8"))

def run_json(args: list[str], cwd: Path, expected_exit: int) -> dict:
    proc = subprocess.run([sys.executable, "-B", *args], cwd=cwd,
                          capture_output=True, text=True, encoding="utf-8",
                          env=dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8"))
    need(proc.returncode == expected_exit,
         f"Gate {args[0]} returned {proc.returncode}; stdout={proc.stdout[-5000:]}; stderr={proc.stderr[-2000:]}")
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError as error:
        raise ValueError(f"Gate {args[0]} did not return valid JSON: {error}") from error

def verify_inventory() -> tuple[dict, set[str]]:
    manifest = load_json(HANDOFF / "MANIFEST.json")
    need(manifest["math_baseline_commit"] == BASE, "Math baseline changed")
    need(manifest["research_status"] == "INCOMPLETE", "Initial research status changed")
    need(manifest["accepted_parent_count"] == 53 and manifest["original_parent_count"] == 62,
         "Initial contract counts changed")
    names: set[str] = set()
    total = 0
    for item in manifest["files"]:
        name = item["path"]
        need(name not in names, f"Duplicate inventory path: {name}")
        names.add(name)
        data = safe_file(name).read_bytes()
        need(len(data) == item["size"] and digest(data) == item["sha256"], f"Byte mismatch: {name}")
        total += len(data)
    own = (HANDOFF / "MANIFEST.json").relative_to(ROOT).as_posix()
    need(own not in names and manifest["manifest_self_excluded"], "Manifest self-reference")
    need(len(names) == manifest["file_count_excluding_manifest"], "Inventory count mismatch")
    need(total == manifest["bytes_excluding_manifest"], "Inventory byte count mismatch")
    git_inventory = load_json(HANDOFF / "provenance/baseline_git_inventory.json")
    need(git_inventory["math_baseline_commit"] == BASE, "Baseline inventory commit mismatch")
    need(bool(git_inventory["files"]), "Empty baseline inventory")
    for item in git_inventory["files"]:
        need(item["path"] in names, f"Baseline file omitted: {item['path']}")
        if item["preserved_in_handoff"]:
            data = safe_file(item["path"]).read_bytes()
            actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
            need(actual == item["git_blob_sha1"], f"Baseline blob mismatch: {item['path']}")
        else:
            need(item["path"] == "docs/CKD_GitHub_Start_Prompt_2026-12-10.md",
                 f"Unexpected changed baseline: {item['path']}")
    for required in [".gitattributes", "AGENTS.md", "README.md", "START_HERE.md", "OPENRESEARCH_START_HERE.md"]:
        need(required in names, f"Root entry omitted: {required}")
    return manifest, names

def verify_coverage(names: set[str]) -> dict:
    source = load_json(W / "plan/04_QUESTION_REGISTER.json")
    questions = {q["id"]: q for q in source["questions"]}
    snap = load_json(HANDOFF / "provenance/original_pending_questions.json")
    need(len(questions) == 62, "Original question count changed")
    need(set(snap["pending_ids"]) == EXPECTED_PENDING, "Pending snapshot changed")
    need(len(snap["questions"]) == 9, "Pending snapshot count")
    for q in snap["questions"]:
        need(q == questions[q["id"]], f"Contract snapshot changed: {q['id']}")
        need(snap["question_hashes"][q["id"]] == question_digest(q), f"Contract hash mismatch: {q['id']}")
    for field in ("source", "ledger_source"):
        need(digest(safe_file(snap[field]["path"]).read_bytes()) == snap[field]["sha256"],
             f"{field} source mismatch")
    remaining_path = W / "outputs/continuation_20261209/run08/integration/remaining.json"
    need(remaining_path.read_bytes() == (HANDOFF / "provenance/checkpoint08_remaining.json").read_bytes(),
         "Latest remaining snapshot differs")
    remaining = load_json(remaining_path)
    atoms = {a["id"]: a for a in remaining["atomic_items"]}
    tasks = load_json(HANDOFF / "TASKS.json")
    need(tasks["math_baseline_commit"] == BASE and tasks["research_status"] == "INCOMPLETE",
         "TASKS baseline/status changed")
    need(tasks["no_new_contract_obligations"] is True, "Contract expansion marker changed")
    need(set(tasks["pending_parent_ids"]) == EXPECTED_PENDING, "TASKS parent set changed")
    need(tasks["question_hashes"] == snap["question_hashes"], "TASKS contract hashes changed")
    ids = {t["id"] for t in tasks["tasks"]}
    need(len(tasks["tasks"]) == len(ids) == 8, "Task count/uniqueness error")
    need(sum(t["kind"] == "mathematical_research" for t in tasks["tasks"]) == 7, "Math stream count")
    parents = set()
    strict_atoms = set()
    for task in tasks["tasks"]:
        need(task["task_card"] in names, f"Task card absent: {task['id']}")
        for name in task["input_repo_paths"]:
            need(name in names, f"Task input absent from inventory: {name}")
        parents.update(task["parents"])
        strict_atoms.update(task["strict_atoms"])
        need(task["original_question_hashes"] == {q: snap["question_hashes"][q] for q in task["parents"]},
             f"Task contract hashes: {task['id']}")
        need(task["assigned_member_ids"] == [] and task["baseline_status"] == "NOT_STARTED_IN_NEW_SWARM",
             f"Initial task claims a live member/run: {task['id']}")
    need(parents == EXPECTED_PENDING, "Tasks do not cover exactly the nine remaining parents")
    mapped = tasks["atomic_coverage"]
    need(len(atoms) == len(mapped) == 23 and {a["id"] for a in mapped} == set(atoms),
         "Atom coverage changed")
    required_atoms = {a["id"] for a in remaining["atomic_items"] if a["status"] in {"OPEN", "PARTIAL"}}
    need(strict_atoms == required_atoms, "Required tasks omit a target or add an optional/accepted target")
    for mapped_atom in mapped:
        atom = atoms[mapped_atom["id"]]
        need(mapped_atom["parents"] == atom["parents"] and mapped_atom["baseline_status"] == atom["status"]
             and mapped_atom["source_scope"] == atom["exact_remaining_or_accepted_scope"],
             f"Atom scope/status changed: {atom['id']}")
        need(set(mapped_atom["owners"]) <= ids and bool(mapped_atom["owners"]), f"Atom has no valid owner: {atom['id']}")
        evidence = [(W / p).relative_to(ROOT).as_posix() for p in atom["evidence"]]
        need(mapped_atom["evidence_repo_paths"] == evidence, f"Atom evidence changed: {atom['id']}")
        need(all(p in names for p in evidence), f"Atom evidence omitted: {atom['id']}")
    baseline = load_json(HANDOFF / "provenance/baseline.json")
    need(baseline["math_baseline_commit"] == BASE and baseline["new_mathematical_claims_in_this_handoff"] == 0,
         "Provenance baseline changed")
    need(baseline["swarm_started_by_this_handoff"] is False and baseline["run_id"] is None,
         "Provenance claims a live Swarm")
    return {"pending_parents": 9, "math_streams": 7, "integration_streams": 1, "atomic_items": 23}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory-only", action="store_true",
                        help="Check files/contracts/task coverage without replay; never reports READY_FOR_SWARM.")
    args = parser.parse_args()
    try:
        manifest, names = verify_inventory()
        coverage = verify_coverage(names)
        result = {"status": "INVENTORY_VALID_REPLAY_NOT_RUN" if args.inventory_only else "READY_FOR_SWARM",
                  "math_baseline_commit": BASE, "research_status": "INCOMPLETE",
                  "accepted_original": 53, "registered_questions": 62,
                  "verified_files_excluding_manifest": len(names), **coverage}
        if not args.inventory_only:
            original = run_json(["tools/verify_handoff.py", "--phase", "resume"], PKG, 2)
            need(original["integrity_valid"] is True and original["errors"] == [], "Original integrity gate failed")
            gate = original["gate"]
            need(gate["errors"] == [] and gate["schema_valid"] is True, "Original contract gate failed")
            need(len(gate["structurally_accepted"]) == 53 and
                 {q["id"] for q in gate["pending"]} == EXPECTED_PENDING, "Original progress differs from baseline")
            checkpoint = run_json(["work/outputs/continuation_20261209/run08/integration/verify_checkpoint08.py"], PKG, 0)
            need(checkpoint["accepted_scoped_packets"] == 8 and checkpoint["independent_receipts_checked"] == 16,
                 "Checkpoint08 accepted packet/receipt mismatch")
            need(checkpoint["unique_bound_files_checked"] == 125, "Checkpoint08 file binding count")
            result["original_resume_gate"] = {"exit_code": 2, "integrity_valid": True,
                                               "accepted": 53, "pending": 9, "errors": []}
            result["checkpoint08"] = {key: checkpoint[key] for key in (
                "accepted_scoped_packets", "independent_receipts_checked",
                "unique_bound_files_checked", "exact_replay", "tail_replay")}
        result["notice"] = ("Initial file, contract and finite replay checks only. "
                            "This does not prove mathematics, start a Swarm, or close remaining research.")
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as error:
        print(json.dumps({"status": "HANDOFF_INVALID", "error": str(error)}, ensure_ascii=False, indent=2))
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
