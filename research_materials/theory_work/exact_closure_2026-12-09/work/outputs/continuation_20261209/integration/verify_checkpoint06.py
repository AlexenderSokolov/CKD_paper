#!/usr/bin/env python3
"""Verify run06 byte bindings and independent review structure, not mathematics.

This is an additive checkpoint validator. It neither changes nor replaces the
original 62-question completion test, or the earlier checkpoint validators.
"""
from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
WORK = HERE.parents[2]
REPO = WORK.parents[3]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def bound_file(relative, expected):
    path = (WORK / relative).resolve()
    require(path.is_relative_to(REPO), f"Path outside repository: {relative}")
    require(path.is_file(), f"Missing file: {relative}")
    require(digest(path) == expected, f"SHA-256 mismatch: {relative}")
    return path


def merge_bindings(target, incoming):
    for path, value in incoming.items():
        require(path not in target or target[path] == value,
                f"Conflicting byte bindings: {path}")
        target[path] = value


def receipt_bindings(receipt):
    result = {}
    for key in ("verified_author_artifacts", "verified_dependencies",
                "review_artifacts", "reviewed_artifacts"):
        merge_bindings(result, receipt.get(key, {}))
    merge_bindings(result, {x["path"]: x["sha256"]
                           for x in receipt.get("required_artifacts", [])})
    for stem in ("proof", "author_manifest", "review_body", "review_note",
                 "authorship_addendum"):
        if stem + "_path" in receipt:
            merge_bindings(result, {receipt[stem + "_path"]:
                                    receipt[stem + "_sha256"]})
    return result


def manifest_bindings(manifest):
    result = {}
    keys = ("artifacts", "files", "dependencies", "required_artifacts")
    package_relative = any(item["path"].startswith("work/")
                           for key in keys for item in manifest.get(key, []))
    for key in keys:
        for item in manifest.get(key, []):
            relative = item["path"]
            # The source and arithmetic authors used package-relative paths;
            # the fixed-prefix author used work-relative paths. Both manifests
            # remain byte-for-byte untouched. Receipts use work-relative paths.
            if relative.startswith("work/"):
                relative = relative[5:]
            elif package_relative:
                relative = "../" + relative
            merge_bindings(result, {relative: item["sha256"]})
    return result


def main():
    index = json.loads((HERE / "CHECKPOINT_06_ACCEPTED_RESULTS.json").read_text())
    ledger = json.loads((WORK / "outputs/CLOSURE_LEDGER.json").read_text())
    questions = {q["id"]: q for q in ledger["questions"]}
    require(len(questions) == index["registered_parents"] == 62,
            "Original question count changed")
    accepted_parents = sum(q["answers_original_question"] for q in questions.values())
    require(accepted_parents == index["accepted_parents"] == 53,
            "Original accepted-parent count changed")
    require(index["new_parent_closures"] == 0 and not index["research_complete"],
            "Scoped results cannot close original parents")
    expected_ids = {"A_CONE_VALLEY", "A_ENDPOINT_PELL", "B_MATCHED_FIXED_PREFIX",
                    "B_SOURCE_PERRON_MEAN", "B_SOURCE_PHYSICAL_ENTRANCE_ZEROS",
                    "B_JOINT_LYAPUNOV_FACTORIZATION", "B_JOINT_PHYSICAL_TANGENT_DRIVE",
                    "B_SOURCE_PHYSICAL_SCHEDULE_OSCILLATION"}
    require({p["id"] for p in index["accepted_packets"]} == expected_ids,
            "Checkpoint06 packet coverage changed")
    checked, packet_ids, summaries = {}, set(), []
    receipt_count = 0
    for packet in index["accepted_packets"]:
        pid = packet["id"]
        require(pid not in packet_ids, f"Duplicate packet: {pid}")
        packet_ids.add(pid)
        ref = packet["acceptance"]
        acceptance = json.loads(bound_file(ref["path"], ref["sha256"]).read_text())
        checked[ref["path"]] = ref["sha256"]
        require(acceptance["id"] == pid, f"Acceptance id: {pid}")
        require(acceptance["scope"] == packet["scope"]
                and acceptance["result_kind"] == packet["result_kind"],
                f"Index/acceptance scope differs: {pid}")
        require(acceptance["parent_status"] == "PARTIAL"
                and not acceptance["answers_original_contract"]
                and not acceptance["scope_changed"], f"Scope/closure claim: {pid}")
        authors = set(acceptance["authors"])
        require(bool(authors), f"Missing author identity: {pid}")
        manifest_ref = acceptance["author_manifest"]
        manifest = json.loads(bound_file(manifest_ref["path"],
                                         manifest_ref["sha256"]).read_text())
        author_set = set(manifest.get("authors", []))
        if "author" in manifest:
            author_set.add(manifest["author"])
        require(author_set <= authors, f"An author was excluded: {pid}")
        required = manifest_bindings(manifest)
        required[manifest_ref["path"]] = manifest_ref["sha256"]
        for extra in acceptance.get("authorship_addenda", []):
            required[extra["path"]] = extra["sha256"]
        for path, value in required.items():
            bound_file(path, value)
        reviewers, roles, merged = set(), set(), {}
        for review_ref in acceptance["review_records"]:
            receipt = json.loads(bound_file(review_ref["path"],
                                            review_ref["sha256"]).read_text())
            checked[review_ref["path"]] = review_ref["sha256"]
            reviewer = receipt["reviewer"]
            require(reviewer not in authors and reviewer not in reviewers,
                    f"Author or duplicate reviewer: {pid}, {reviewer}")
            require(set(receipt["authors"]) == authors,
                    f"Inconsistent effective author set: {pid}")
            require(receipt["verdict"] == "ACCEPT"
                    and not receipt["answers_original_contract"]
                    and not receipt["parent_closed"], f"Review decision: {pid}")
            require(receipt.get("path_base", "work") == "work",
                    f"Receipt paths must be work-relative: {pid}")
            exclusion = receipt.get("author_participation_exclusion", {})
            require(exclusion.get("reviewer_distinct_from_all_authors") is True
                    and exclusion.get("reviewer_participated_in_derivation") is False
                    and exclusion.get("reviewer_edited_author_files") is False,
                    f"Review independence not recorded: {pid}")
            proof = receipt["proof_path"]
            require(proof in packet["manuscripts"], f"Wrong proof reviewed: {pid}")
            bindings = receipt_bindings(receipt)
            require(all(bindings.get(path) == value for path, value in required.items()),
                    f"A manifest artifact, dependency, or addendum was not bound: {pid}")
            for qid, qhash in receipt["original_question_sha256"].items():
                require(questions[qid]["question_sha256"] == qhash
                        and questions[qid]["state"] == "PARTIAL",
                        f"Original question binding/state: {pid}, {qid}")
            require(set(receipt["original_question_sha256"]) == set(packet["parents"]),
                    f"Different parent coverage in receipt: {pid}")
            for path, value in bindings.items():
                bound_file(path, value)
            merge_bindings(merged, bindings)
            merge_bindings(checked, bindings)
            reviewers.add(reviewer)
            roles.add(receipt["role"])
            receipt_count += 1
        require(len(reviewers) >= 2 and reviewers == set(acceptance["reviewers"]),
                f"Missing distinct independent reviews: {pid}")
        require({"equation_review", "adversarial_review"} <= roles,
                f"Required review roles missing: {pid}")
        require(all(acceptance["reviewed_artifacts"].get(p) == h
                    for p, h in merged.items()), f"Acceptance lost review bindings: {pid}")
        for path, value in acceptance["reviewed_artifacts"].items():
            bound_file(path, value)
        merge_bindings(checked, acceptance["reviewed_artifacts"])
        require(set(acceptance["covered_questions"]) == set(packet["parents"]),
                f"Index/acceptance parent coverage differs: {pid}")
        for qid, qhash in acceptance["covered_questions"].items():
            require(questions[qid]["question_sha256"] == qhash,
                    f"Acceptance original contract hash: {pid}, {qid}")
        summaries.append({"id": pid, "reviewers": sorted(reviewers),
                          "status": "SAME_VERSION_DUAL_NONAUTHOR_ACCEPTED"})
    print(json.dumps({
        "status": "CHECKPOINT06_EVIDENCE_STRUCTURE_PASS",
        "registered_parents": 62, "accepted_parents": 53,
        "new_parent_closures": 0, "research_complete": False,
        "accepted_scoped_packets": len(summaries),
        "independent_receipts_checked": receipt_count,
        "unique_bound_files_checked": len(checked), "packets": summaries,
        "notice": "Validates byte integrity, declared scope and independent receipt structure only. Infinite mathematical claims rely on the explicitly scoped independent reviews; finite checks are not proofs of infinite claims."
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
