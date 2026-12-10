#!/usr/bin/env python3
"""Build transport metadata from frozen CKD contracts; never edit mathematics."""
from __future__ import annotations
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
HANDOFF = Path(__file__).resolve().parents[1]
PKG = ROOT / "research_materials/theory_work/exact_closure_2026-12-09"
W = PKG / "work"
C = W / "outputs/continuation_20261209"
BASE = "25800133932bd1dd3bc45f2a898d972c6c9c2828"
PENDING = ["A-L2.3", "BP.2", "B3.3-paths", "B3.3-universal", "B3.4",
           "B3.6", "I0.1", "I0.2", "I0.3"]

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()

def main() -> None:
    register_path = W / "plan/04_QUESTION_REGISTER.json"
    ledger_path = W / "outputs/CLOSURE_LEDGER.json"
    remaining_path = C / "run08/integration/remaining.json"
    register = json.loads(register_path.read_bytes())
    ledger = json.loads(ledger_path.read_bytes())
    remaining = json.loads(remaining_path.read_bytes())
    questions = {q["id"]: q for q in register["questions"]}
    states = {q["id"]: q for q in ledger["questions"]}
    assert len(questions) == 62
    assert {q["id"] for q in ledger["questions"] if q["state"] == "PARTIAL"} == set(PENDING)
    assert remaining["accepted_parent_count"] == 53
    hashes = {
        qid: sha(json.dumps(questions[qid], ensure_ascii=False, sort_keys=True,
                            separators=(",", ":")).encode("utf-8"))
        for qid in PENDING
    }
    assert all(states[qid]["question_sha256"] == value for qid, value in hashes.items())
    provenance = HANDOFF / "provenance"
    write_json(provenance / "original_pending_questions.json", {
        "schema_version": 1,
        "source": {"path": rel(register_path), "sha256": sha(register_path.read_bytes())},
        "ledger_source": {"path": rel(ledger_path), "sha256": sha(ledger_path.read_bytes())},
        "pending_ids": PENDING,
        "question_hashes": hashes,
        "questions": [questions[qid] for qid in PENDING],
        "note": "Original question objects are preserved verbatim as JSON values. The historical task_card_sha256 remains original; current task-card bytes are bound separately by the transport manifest and checked by the original resume gate."
    })
    (provenance / "checkpoint08_remaining.json").write_bytes(remaining_path.read_bytes())
    write_json(provenance / "baseline.json", {
        "schema_version": 1,
        "as_of_date": "2026-12-10",
        "timezone": "Asia/Shanghai",
        "repository": "https://github.com/AlexenderSokolov/CKD_paper",
        "math_baseline_commit": BASE,
        "math_package_root": rel(PKG),
        "handoff_root": rel(HANDOFF),
        "current_checkpoint": 8,
        "original_parent_count": 62,
        "accepted_parent_count": 53,
        "pending_parent_ids": PENDING,
        "accepted_scoped_packets_at_checkpoint08": 8,
        "independent_mathematical_receipts_at_checkpoint08": 16,
        "new_parent_closures_at_checkpoint08": 0,
        "research_status": "INCOMPLETE",
        "new_mathematical_claims_in_this_handoff": 0,
        "swarm_started_by_this_handoff": False,
        "accepted_results_path": rel(C / "run08/integration/accepted_results.json"),
        "scope_path": rel(C / "run08/integration/scope_audit.md"),
        "erratum_path": rel(C / "run08/integration/erratum.md"),
        "run_id": None,
        "notice": "This is a file transfer and execution plan, not a new proof acceptance or a live Swarm session."
    })
    specs = [
        ("S1", "source 规定幂深度余域", "S1_SOURCE_POWER.md",
         ["B3.3-paths", "B3.4", "B3.6"], ["S-POWER-FIXED"]),
        ("M1", "matched row 全联合与规定路径", "M1_MATCHED_JOINT.md",
         ["B3.3-universal", "B3.3-paths"], ["M-ALL", "M-PATHS"]),
        ("P1", "实际有序强迫差", "P1_PHYSICAL_PROPAGATION.md", ["BP.2"], ["BP-DUHAMEL"]),
        ("Q1", "固定立方物理窗口率", "Q1_SPECTRAL_RATE.md", ["B3.6"], ["Q-FINE-RATE"]),
        ("D1", "必要深度与精度边界", "D1_DEPTH_NECESSITY.md",
         ["B3.4", "B3.6"], ["NECESSITY-GROWTH"]),
        ("A1", "固定根式端点与谷底", "A1_FIXED_RADICAL.md",
         ["A-L2.3"], ["A-ENDPOINT", "A-VALLEY"]),
        ("A2", "冻结算术参数族余域", "A2_ARITHMETIC_FAMILY.md",
         ["A-L2.3"], ["A-FAMILY"]),
        ("I1", "七卷整编和最终交付", "I1_INTEGRATION.md",
         ["I0.1", "I0.2", "I0.3"],
         ["I-FINAL-COVERAGE", "I-FINAL-SYNC", "I-FINAL-RUNTIME"])
    ]
    owners = {
        "A-ENDPOINT": ["A1"], "A-VALLEY": ["A1"], "A-FAMILY": ["A2"],
        "M-ALL": ["M1"], "M-PATHS": ["M1"],
        "M-CONTINUOUS-COVARIANCE": ["M1"], "M-J": ["M1"],
        "BP-DUHAMEL": ["P1"], "S-LOG-FIXED": ["S1", "D1"],
        "S-POWER-FIXED": ["S1", "D1"], "S-LINE-POS": ["S1", "D1"],
        "S-LINE-CRITICAL": ["S1", "D1"], "Q-EDGE": ["Q1"],
        "Q-FINE-RATE": ["Q1"], "NECESSITY-GROWTH": ["D1"],
        "I-FINAL-COVERAGE": ["I1"], "I-FINAL-SYNC": ["I1"],
        "I-FINAL-RUNTIME": ["I1"], "S-FINITE-POWER-ENTRANCE": ["S1"],
        "M-FULL-FACTORIZATION": ["M1"],
        "M-PHYSICAL-TANGENT-INTERFACE": ["M1", "P1"],
        "S-PHYSICAL-OSCILLATION": ["S1", "D1"], "S-TAIL-FIXED": ["D1"]
    }
    atom_map = []
    for item in remaining["atomic_items"]:
        status = item["status"]
        if status in {"OPEN", "PARTIAL"}:
            disposition = "required_remaining_target"
        elif status == "UNPROVED_OPTIONAL_ROUTE" or status == "EXACT_INTERFACE_POINTWISE_BOUND_OPEN":
            disposition = "optional_method_not_new_contract"
        elif status == "REFUTED_OPTIONAL_ROUTE":
            disposition = "preserve_refuted_method"
        else:
            disposition = "preserve_accepted_scope"
        atom_map.append({
            "id": item["id"], "parents": item["parents"],
            "baseline_status": status, "owners": owners[item["id"]],
            "disposition": disposition,
            "source_scope": item["exact_remaining_or_accepted_scope"],
            "evidence_repo_paths": [rel(W / p) for p in item["evidence"]]
        })
    tasks = []
    for tid, title, card_name, parents, atoms in specs:
        card = HANDOFF / "tasks" / card_name
        content = card.read_text(encoding="utf-8")
        inputs = set()
        for short in re.findall(r"`((?:W|C)/[^`\n]+)`", content):
            p = (W if short.startswith("W/") else C) / short[2:]
            if not p.exists():
                raise FileNotFoundError(str(p))
            if p.is_dir():
                inputs.update(rel(child) for child in p.rglob('*') if child.is_file())
            else:
                inputs.add(rel(p))
        for atom in atom_map:
            if tid in atom["owners"]:
                inputs.update(atom["evidence_repo_paths"])
        inputs.add(rel(W / "plan/04_QUESTION_REGISTER.json"))
        inputs.add(rel(C / "run08/integration/remaining.json"))
        inputs.add(rel(HANDOFF / "tasks/00_COMMON.md"))
        for parent in parents:
            inputs.add(rel(W / questions[parent]["task_card"]))
        tasks.append({
            "id": tid, "title": title,
            "kind": "director_integration" if tid == "I1" else "mathematical_research",
            "task_card": rel(card), "parents": parents,
            "original_question_hashes": {qid: hashes[qid] for qid in parents},
            "strict_atoms": atoms,
            "baseline_status": "NOT_STARTED_IN_NEW_SWARM",
            "assigned_member_ids": [],
            "optional_split": ["A1a:A-ENDPOINT", "A1b:A-VALLEY"] if tid == "A1" else [],
            "input_repo_paths": sorted(inputs),
            "output_repo_pattern": rel(W) + "/outputs/swarm_continuation/{run_id}/" + tid + "/",
            "required_delivery": ["gap_analysis.md", "proof_vNN.md or integration evidence",
                                  "manifest_vNN.json", "progress.md"],
            "review_roles": ["equation_audit", "adversarial_audit"],
            "new_proof_reviewers_must_be_distinct_nonauthors": True,
            "parent_closure_requires_entire_original_contract": True
        })
    write_json(HANDOFF / "TASKS.json", {
        "schema_version": 1, "math_baseline_commit": BASE,
        "handoff_status": "PREPARED_NOT_STARTED",
        "research_status": "INCOMPLETE", "original_parent_count": 62,
        "accepted_parent_count": 53, "pending_parent_ids": PENDING,
        "question_hashes": hashes, "tasks": tasks, "atomic_coverage": atom_map,
        "no_new_contract_obligations": True,
        "note": "TASKS is an execution map, not a replacement closure ledger. Optional methods and accepted scopes keep their original status."
    })
    print(json.dumps({"pending_parents": len(PENDING), "tasks": len(tasks),
                      "math_streams": 7, "atoms": len(atom_map)}, ensure_ascii=False))

if __name__ == "__main__":
    main()
