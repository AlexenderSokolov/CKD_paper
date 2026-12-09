#!/usr/bin/env python3
"""Check evidence structure, never prove mathematics or manufacture completion."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
from verify_package import load_manifest, valid_sha256, verify_package

CLOSED = {"PROVED", "REFUTED_ORIGINAL", "CLASSIFIED", "FIXED", "INTEGRATED"}
OPEN = {"NOT_STARTED", "IN_PROGRESS", "PARTIAL", "BLOCKED", "UNRESOLVED"}


class SchemaError(ValueError):
    """Malformed data must fail closed and receive a controlled CLI error."""


def require_object(value: object, label: str) -> dict:
    if not isinstance(value, dict):
        raise SchemaError(label + " must be an object")
    return value


def require_text(value: object, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise SchemaError(label + " must be a nonempty string")
    return value


def require_list(value: object, label: str) -> list:
    if not isinstance(value, list):
        raise SchemaError(label + " must be a list")
    return value


def string_list(value: object, label: str, allow_empty: bool = False) -> list[str]:
    values = require_list(value, label)
    if not values and not allow_empty:
        raise SchemaError(label + " must not be empty")
    for entry in values:
        require_text(entry, label + " entry")
    if len(values) != len(set(values)):
        raise SchemaError(label + " must contain unique strings")
    return values


def digest_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def question_digest(question: dict) -> str:
    return digest_bytes(json.dumps(question, ensure_ascii=False, sort_keys=True,
                                   separators=(",", ":")).encode("utf-8"))

def output_file(root: Path, name: str) -> Path:
    require_text(name, "Evidence path")
    rel = Path(name)
    if (rel.is_absolute() or not rel.parts or rel.parts[0] != "outputs"
            or ".." in rel.parts or "\\" in name or rel.as_posix() != name):
        raise ValueError("Evidence must be a package-relative path under outputs/")
    output_root = (root / "outputs").resolve()
    path = (root / rel).resolve()
    if (not output_root.is_relative_to(root) or not path.is_relative_to(output_root)
            or not path.is_file()):
        raise ValueError("Evidence file missing or outside outputs/: " + name)
    return path


def artifact_bytes(root: Path, name: str, expected_hash: str) -> bytes:
    if not valid_sha256(expected_hash):
        raise SchemaError("Evidence SHA-256 must contain 64 lowercase hex digits")
    data = output_file(root, name).read_bytes()
    if not data or digest_bytes(data) != expected_hash:
        raise ValueError("Evidence hash mismatch or empty file: " + name)
    return data


def check_artifact_map(root: Path, value: object, label: str) -> dict:
    artifacts = require_object(value, label)
    if not artifacts:
        raise SchemaError(label + " must not be empty")
    for name, expected_hash in artifacts.items():
        artifact_bytes(root, name, expected_hash)
    return artifacts


def check_closed_question(root: Path, question: dict, item: dict) -> None:
    qid = question["id"]
    state = item["state"]
    if state not in CLOSED or state not in question["allowed_outcomes"]:
        raise ValueError("outcome is not allowed by the original question")
    if item.get("answers_original_question") is not True or item.get("scope_changed") is not False:
        raise ValueError("full original scope has not been attested")
    require_text(item.get("answer_summary"), "answer_summary")
    authors = string_list(item.get("author_ids"), "author_ids")
    primary = require_object(item.get("primary_artifact"), "primary_artifact")
    primary_path = require_text(primary.get("path"), "primary_artifact.path")
    primary_hash = primary.get("sha256")
    required = check_artifact_map(root, item.get("required_artifacts"), "required_artifacts")
    if required.get(primary_path) != primary_hash or not valid_sha256(primary_hash):
        raise ValueError("primary_artifact must occur with the same hash in required_artifacts")
    records = require_list(item.get("review_records"), "review_records")
    reviewers = set()
    roles = set()
    seen_paths = set()
    for record in records:
        require_object(record, "review_records entry")
        review_rel = require_text(record.get("path"), "review record path")
        if review_rel in seen_paths:
            raise ValueError("duplicate review record path")
        seen_paths.add(review_rel)
        review_data = artifact_bytes(root, review_rel, record.get("sha256"))
        review = require_object(json.loads(review_data), "review record JSON")
        reviewer = require_text(review.get("reviewer_id"), "reviewer_id")
        role = require_text(review.get("review_role"), "review_role")
        if role not in {"equation_audit", "adversarial_audit"}:
            raise ValueError("unknown independent review role")
        if reviewer in authors:
            raise ValueError("an author cannot independently approve their own result")
        if review.get("verdict") != "PASS" or review.get("independence_confirmed") is not True:
            raise ValueError("review has not independently passed")
        if review.get("answers_original_contract") is not True:
            raise ValueError("review does not attest the full original contract")
        covered = require_object(review.get("covered_questions"), "covered_questions")
        if covered.get(qid) != question_digest(question):
            raise ValueError("review covers a different question contract")
        reviewed = check_artifact_map(root, review.get("reviewed_artifacts"), "reviewed_artifacts")
        if any(reviewed.get(name) != value for name, value in required.items()):
            raise ValueError("review does not cover every required artifact at its current hash")
        note_data = artifact_bytes(root, review.get("review_note_path"),
                                   review.get("review_note_sha256"))
        if not note_data.decode("utf-8").strip():
            raise ValueError("empty mathematical review note")
        findings = require_list(review.get("unresolved_findings"), "unresolved_findings")
        if findings:
            raise ValueError("review still has unresolved findings")
        reviewers.add(reviewer)
        roles.add(role)
    if len(reviewers) < 2:
        raise ValueError("two distinct non-author reviewers required")
    if not {"equation_audit", "adversarial_audit"}.issubset(roles):
        raise ValueError("equation and adversarial review roles required")


def evaluate(root: Path, register: dict, ledger: dict, register_sha256: str) -> dict:
    root = root.resolve()
    errors = []
    pending = []
    accepted = []
    questions = []
    schema_valid = True
    try:
        require_object(register, "Question register")
        questions = require_list(register.get("questions"), "Registered questions")
        if not questions:
            raise SchemaError("Frozen question register must not be empty")
        ids = []
        for question in questions:
            require_object(question, "Registered question")
            ids.append(require_text(question.get("id"), "Question ID"))
            require_text(question.get("contract"), "Question contract")
            outcomes = string_list(question.get("allowed_outcomes"), "allowed_outcomes")
            if not set(outcomes).issubset(CLOSED):
                raise SchemaError("allowed_outcomes contains an unknown outcome")
        if len(ids) != len(set(ids)):
            raise SchemaError("Duplicate question ID in frozen register")
        require_object(ledger, "Closure ledger")
        entries = require_list(ledger.get("questions"), "Ledger questions")
        entry_ids = []
        for entry in entries:
            require_object(entry, "Ledger question")
            entry_ids.append(require_text(entry.get("id"), "Ledger question ID"))
        if len(entry_ids) != len(set(entry_ids)):
            raise SchemaError("Duplicate question ID in ledger")
        if set(entry_ids) != set(ids):
            errors.append("Ledger must contain every registered question exactly once")
        if not valid_sha256(ledger.get("register_sha256")):
            raise SchemaError("register_sha256 must contain 64 lowercase hex digits")
        if ledger["register_sha256"] != register_sha256:
            errors.append("Question register SHA-256 mismatch")
        if require_list(ledger.get("blocking_issues"), "Global blocking_issues"):
            errors.append("Global blocking issues remain")
        mapping = {entry["id"]: entry for entry in entries}
    except SchemaError as error:
        schema_valid = False
        errors.append(str(error))
        mapping = {}
    if not schema_valid:
        return {"evidence_structure_complete": False, "schema_valid": False,
                "registered_questions": len(questions), "structurally_accepted": [],
                "pending": [], "errors": errors,
                "notice": "Malformed structure; no research result has been established."}
    for question in questions:
        qid = question["id"]
        item = mapping.get(qid)
        if item is None:
            pending.append({"id": qid, "state": "MISSING"})
            continue
        try:
            state = require_text(item.get("state"), "state")
            string_list(item.get("author_ids", []), "author_ids", allow_empty=True)
            if item.get("question_sha256") != question_digest(question):
                raise ValueError("original question contract changed")
            if require_list(item.get("blocking_issues"), "blocking_issues"):
                raise ValueError("unresolved blocking issues")
            if state in OPEN:
                pending.append({"id": qid, "state": state})
                continue
            check_closed_question(root, question, item)
            accepted.append(qid)
        except SchemaError as error:
            schema_valid = False
            errors.append(qid + ": invalid schema: " + str(error))
        except (OSError, ValueError, TypeError, KeyError) as error:
            errors.append(qid + ": " + str(error))
    return {
        "evidence_structure_complete": not errors and not pending,
        "schema_valid": schema_valid,
        "registered_questions": len(questions),
        "structurally_accepted": accepted,
        "pending": pending,
        "errors": errors,
        "notice": "This checks contracts, files, hashes and review attestations. It does not establish mathematical truth.",
    }

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--ledger", type=Path, default=Path("outputs/CLOSURE_LEDGER.json"))
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        integrity = verify_package(root)
        if not integrity["passed"]:
            raise ValueError("Frozen package integrity check failed: " +
                             json.dumps(integrity["failures"], ensure_ascii=False))
        register_path = root / "plan/04_QUESTION_REGISTER.json"
        register_data = register_path.read_bytes()
        manifest, _ = load_manifest(root)
        manifest_item = next(x for x in manifest["files"] if x["path"] == "plan/04_QUESTION_REGISTER.json")
        if digest_bytes(register_data) != manifest_item["sha256"]:
            raise ValueError("Frozen question register has changed")
        ledger_path = args.ledger if args.ledger.is_absolute() else root / args.ledger
        result = evaluate(root, json.loads(register_data), json.loads(ledger_path.read_text(encoding="utf-8")),
                          digest_bytes(register_data))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if not result["schema_valid"]:
            return 3
        return 0 if result["evidence_structure_complete"] else 2
    except (OSError, ValueError, KeyError, TypeError, StopIteration) as error:
        print(json.dumps({"evidence_structure_complete": False, "error": str(error)}, ensure_ascii=False))
        return 3

if __name__ == "__main__":
    raise SystemExit(main())

