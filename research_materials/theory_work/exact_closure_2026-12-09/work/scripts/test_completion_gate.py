#!/usr/bin/env python3
"""Small synthetic tests of the gate; synthetic results are not research evidence."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from check_completion import evaluate, question_digest
from verify_package import CORE_FILES, verify_package


def main():
    with tempfile.TemporaryDirectory() as name:
        root = Path(name)
        (root / "outputs/reviews").mkdir(parents=True)
        artifact = "outputs/theorem.md"
        certificate = "outputs/certificate.txt"
        extra = "outputs/reviewed_lemma.md"
        initial_files = {
            artifact: b"Synthetic artifact for gate logic only.\n",
            certificate: b"Synthetic certificate, not research evidence.\n",
            extra: b"Synthetic extra reviewed dependency.\n",
        }
        sha = lambda data: hashlib.sha256(data).hexdigest()
        h = sha(initial_files[artifact])
        q = {"id": "SYNTHETIC", "contract": "Gate test only", "allowed_outcomes": ["PROVED"]}
        register = {"questions": [q]}
        register_data = json.dumps(register).encode("utf-8")
        register_hash = sha(register_data)
        qh = question_digest(q)
        required = {artifact: h, certificate: sha(initial_files[certificate])}
        review_records = []
        for i, role in enumerate(("equation_audit", "adversarial_audit")):
            note = f"outputs/reviews/note{i}.md"
            initial_files[note] = b"Synthetic review for parser testing; no mathematical claim.\n"
            review = {
                "reviewer_id": f"reviewer{i}", "review_role": role, "verdict": "PASS",
                "independence_confirmed": True, "answers_original_contract": True,
                "covered_questions": {"SYNTHETIC": qh},
                "reviewed_artifacts": {**required, extra: sha(initial_files[extra])},
                "review_note_path": note, "review_note_sha256": sha(initial_files[note]),
                "unresolved_findings": [],
            }
            review_path = f"outputs/reviews/review{i}.json"
            initial_files[review_path] = json.dumps(review).encode("utf-8")
            review_records.append({"path": review_path, "sha256": sha(initial_files[review_path])})
        item = {
            "id": "SYNTHETIC", "state": "PROVED", "question_sha256": qh,
            "answers_original_question": True, "scope_changed": False,
            "answer_summary": "Synthetic schema acceptance", "author_ids": ["author"],
            "primary_artifact": {"path": artifact, "sha256": h},
            "required_artifacts": required, "review_records": review_records,
            "blocking_issues": [],
        }
        ledger = {"register_sha256": register_hash, "questions": [item], "blocking_issues": []}
        gate_tests = []
        package_tests = []

        def reset_files():
            for path, data in initial_files.items():
                (root / path).write_bytes(data)

        def check(name, mutate=None, expected=False):
            reset_files()
            reg, value = copy.deepcopy(register), copy.deepcopy(ledger)
            if mutate:
                mutate(reg, value)
            result = evaluate(root, reg, value, register_hash)
            if result["evidence_structure_complete"] is not expected:
                raise AssertionError(name + ": " + json.dumps(result))
            gate_tests.append(name)

        def set_item(field, value):
            return lambda reg, data: data["questions"][0].__setitem__(field, value)

        def rewrite_review(data, replacement):
            ref = data["questions"][0]["review_records"][0]
            encoded = json.dumps(replacement).encode("utf-8")
            (root / ref["path"]).write_bytes(encoded)
            ref["sha256"] = sha(encoded)

        check("valid synthetic evidence structure", expected=True)
        for state in ("NOT_STARTED", "IN_PROGRESS", "PARTIAL", "BLOCKED", "UNRESOLVED", "REFUTED_ORIGINAL"):
            check("reject outcome " + state, set_item("state", state))
        check("missing registered question", lambda reg, data: data.__setitem__("questions", []))
        check("changed scope", set_item("scope_changed", True))
        check("author self review", set_item("author_ids", ["reviewer0"]))
        check("wrong primary hash", set_item("primary_artifact", {"path": artifact, "sha256": "0" * 64}))
        check("duplicate reviewer record", set_item("review_records", [review_records[0]] * 2))
        check("wrong register hash", lambda reg, data: data.__setitem__("register_sha256", "0" * 64))
        check("empty register and ledger", lambda reg, data: (reg.__setitem__("questions", []), data.__setitem__("questions", [])))
        for path in (certificate, extra, "outputs/reviews/note0.md", review_records[0]["path"]):
            check("changed evidence " + path,
                  lambda reg, data, path=path: (root / path).write_text("Changed after review.\n", encoding="utf-8"))

        def omit_dependency(reg, data):
            review = json.loads(initial_files[review_records[0]["path"]])
            del review["reviewed_artifacts"][certificate]
            rewrite_review(data, review)

        check("review omits required dependency", omit_dependency)
        check("primary omitted from required artifacts", set_item("required_artifacts", {certificate: required[certificate]}))
        check("author_ids wrong type", set_item("author_ids", "a"))
        check("author_ids contains nonstring", set_item("author_ids", [{"id": "author"}]))
        check("review JSON wrong type", lambda reg, data: rewrite_review(data, []))
        check("empty question contract", lambda reg, data: reg["questions"][0].__setitem__("contract", ""))
        check("empty allowed outcomes", lambda reg, data: reg["questions"][0].__setitem__("allowed_outcomes", []))

        reset_files()
        for path in CORE_FILES:
            target = root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("Synthetic package file; not an executable research result.\n", encoding="utf-8")
        (root / "plan/04_QUESTION_REGISTER.json").write_bytes(register_data)
        manifest = {"package_id": "synthetic_gate_fixture", "files": [
            {"path": path, "bytes": (root / path).stat().st_size, "sha256": sha((root / path).read_bytes())}
            for path in sorted(CORE_FILES)]}

        def check_package(name, value, expected=False):
            (root / "PACKAGE_MANIFEST.json").write_text(json.dumps(value), encoding="utf-8")
            try:
                actual = verify_package(root)["passed"]
            except ValueError:
                actual = False
            if actual is not expected:
                raise AssertionError(name)
            package_tests.append(name)

        check_package("valid nonempty core manifest", manifest, expected=True)
        check_package("empty manifest", {"package_id": "synthetic", "files": []})
        incomplete = copy.deepcopy(manifest)
        incomplete["files"].pop()
        check_package("omitted core file", incomplete)
        duplicate = copy.deepcopy(manifest)
        duplicate["files"].append(copy.deepcopy(duplicate["files"][0]))
        check_package("duplicate manifest path", duplicate)

        # Exercise the public CLI once: malformed identities must be JSON errors,
        # not unhandled exceptions or a successful completion code.
        (root / "PACKAGE_MANIFEST.json").write_text(json.dumps(manifest), encoding="utf-8")
        malformed = copy.deepcopy(ledger)
        malformed["questions"][0]["author_ids"] = [{"id": "author"}]
        (root / "outputs/CLOSURE_LEDGER.json").write_text(json.dumps(malformed), encoding="utf-8")
        completed = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("check_completion.py")),
                                    "--root", str(root)], capture_output=True, text=True)
        response = json.loads(completed.stdout)
        if completed.returncode != 3 or response["evidence_structure_complete"] or completed.stderr:
            raise AssertionError("Malformed author CLI did not fail cleanly")
        gate_tests.append("malformed author CLI returns JSON and exit 3")
        print(json.dumps({"synthetic_gate_tests_passed": len(gate_tests),
                          "synthetic_package_tests_passed": len(package_tests),
                          "research_questions_proved": 0}))


if __name__ == "__main__":
    main()

