#!/usr/bin/env python3
"""Register only final same-version dual reviews; never close original parents."""
import json
from pathlib import Path
import sys

CONT = Path(__file__).resolve().parents[1]
WORK = CONT.parents[1]
INTEGRATION = CONT / "integration"
sys.path.insert(0, str(INTEGRATION))
from verify_checkpoint06 import (bound_file, digest, manifest_bindings,
                                 merge_bindings, receipt_bindings, require)


PACKETS = [
    dict(id="A_CONE_VALLEY", stem="cone_valley",
         folder="Aarithmetic_run06", proof="cone_valley_lower_v01.md",
         manifest="cone_manifest_v01.json", authors=["/root/arithmetic06"],
         parents=["A-L2.3"],
         scope="Every member with V>0 of each original frozen nonempty two-frequency class, every sufficiently large integer N, with constants depending only on the frozen parameters: cone-localized mass-band lower bound with the displayed sigma-dependent logarithmic factors; original radical denominator improves from log(M)^3 to log(M)^2. Exact valley exponent remains unresolved."),
    dict(id="A_ENDPOINT_PELL", stem="endpoint_pell",
         folder="Aarithmetic_run06", proof="endpoint_pell_reduction_v01.md",
         manifest="endpoint_manifest_v01.json", authors=["/root/arithmetic06"],
         parents=["A-L2.3"],
         scope="Quantitative ordinary dual/simultaneous transference for the fixed radical pair, exact Pell-remainder liminf identity and zero-endpoint equivalence, and one-way implication to the exact-pair Littlewood conclusion. Neither endpoint sign is determined."),
    dict(id="B_MATCHED_FIXED_PREFIX", stem="fixed_prefix",
         folder="Bpropagation_run06", proof="fixed_prefix_depth_classification_v01.md",
         manifest="fixed_prefix_manifest_v01.json",
         authors=["/root@ckd-20261210-run06"], parents=["B3.4", "B3.6"],
         scope="Every fixed finite prefix of every original physical compact finite-frequency system: exact true threshold classification, equality boundary, first-hit/tail separation, visible Jordan asymptotics and legal nonisometric witnesses. Constants may depend on fixed T; no joint conclusion or general exact-real decision algorithm."),
    dict(id="B_SOURCE_PERRON_MEAN", stem="source_mean",
         folder="Bsource_run06", proof="perron_mean_arithmetic_free_v01.md",
         manifest="perron_mean_manifest_v01.json", authors=["/root/source06"],
         parents=["B3.3-paths", "B3.4", "B3.6"],
         scope="Every fixed original compact finite-frequency system and actual SPD G with nonzero true Gaussian Haar Perron mean, arbitrary arithmetic and all phases/components: original source all-slot log residual rate one for every L tending to infinity with L/T tending to zero, including all positive logarithmic slopes."),
    dict(id="B_SOURCE_PHYSICAL_ENTRANCE_ZEROS", stem="source_zeros",
         folder="Bsource_run06", proof="physical_entrance_zeros_v01.md",
         manifest="physical_entrance_zeros_manifest_v01.json",
         authors=["/root/source06", "/root@ckd-20261210-run06"],
         addendum="authorship_addendum_v01.md",
         parents=["B3.3-paths", "B3.4", "B3.6"],
         result_kind="REFUTED_OPTIONAL_ENTRANCE_ROUTE",
         scope="Existence of one fixed legal scalar conservative AR(2), one fixed nonisometric actual SPD metric, one fixed Liouville frequency and phase whose true scalar positive-activity entrance has infinitely many zeros accumulating at zero. Refutes only the universal finite-power entrance bound; not an actual source-path counterexample."),
    dict(id="B_JOINT_LYAPUNOV_FACTORIZATION", stem="joint_lyapunov",
         folder="Bjoint_run06", proof="lyapunov_factorization_v01.md",
         manifest="lyapunov_factorization_author_manifest_v01.json",
         authors=["/root/joint06"], parents=["B3.3-universal", "B3.3-paths"],
         result_kind="EXACT_IDENTITIES_AND_REFUTED_OPTIONAL_FACTORIZATION",
         scope="Exact nondecreasing diagonal Lyapunov metrics, uniform continuous semigroup l2 bound, squared-generator comparison, all-drive gain equivalence and terminal filter recursion. One fixed true irrational circle refutes uniform full-matrix C<=K AHA* for every finite K, while original terminal C/T and physical joint convergence remain unresolved."),
    dict(id="B_JOINT_PHYSICAL_TANGENT_DRIVE", stem="physical_drive",
         folder="Bjoint_run06", proof="physical_drive_checkpoint_v01.md",
         manifest="physical_drive_author_manifest_v01.json",
         authors=["/root/joint06"], parents=["B3.3-universal", "B3.3-paths"],
         result_kind="EXACT_PHYSICAL_IDENTITIES_ONLY",
         scope="Exact P1-P5 identities for the original physical first-Fock-block target: coherent tangent norm/orthogonality, constant-label resolvent state with actual row sums, creation commutator and ordered homogeneous tangent-drive representation. No uniform terminal amplitude bound or new joint convergence domain."),
    dict(id="B_SOURCE_PHYSICAL_SCHEDULE_OSCILLATION", stem="physical_schedule",
         folder="Bsource_run06", proof="physical_schedule_oscillation_v01.md",
         manifest="physical_schedule_oscillation_manifest_v01.json",
         authors=["/root@ckd-20261210-run06"],
         parents=["B3.3-paths", "B3.4", "B3.6"],
         result_kind="PHYSICAL_BAD_SLOTS_AND_RETURNS",
         scope="At each stated fixed scale outside a countable exception, a dense G-delta set of fixed irrational Liouville frequency/phase pairs in the specified nonisometric scalar AR(2) family has common physical bad slots for every schedule eventually in the layer band, including all positive logarithmic slopes and sublinear powers. For any preselected countable list of divergent sublinear schedules the same fixed system has individual visits to preselected countably many positive-radius target tubes satisfying (4), log limsup one and log liminf minus infinity. No measure-one or every-system claim.")
]


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def main():
    ledger = json.loads((WORK / "outputs/CLOSURE_LEDGER.json").read_text())
    questions = {q["id"]: q for q in ledger["questions"]}
    prefix = "outputs/continuation_20261209/"
    prepared = []
    for spec in PACKETS:
        manifest_path = prefix + spec["folder"] + "/" + spec["manifest"]
        manifest = json.loads((WORK / manifest_path).read_text())
        bindings = manifest_bindings(manifest)
        bindings[manifest_path] = digest(WORK / manifest_path)
        addenda = []
        if "addendum" in spec:
            relative = prefix + spec["folder"] + "/" + spec["addendum"]
            bindings[relative] = digest(WORK / relative)
            addenda.append(dict(path=relative, sha256=bindings[relative]))
        proof = prefix + spec["folder"] + "/" + spec["proof"]
        required_bindings = dict(bindings)
        records, reviewers = [], []
        for short, role in (("eq", "equation_review"), ("adv", "adversarial_review")):
            relative = prefix + "reviews/checkpoint06/" + short + "_" + spec["stem"] + "_v01.json"
            receipt = json.loads((WORK / relative).read_text())
            require(receipt["verdict"] == "ACCEPT", f"Review not accepted: {relative}")
            require(receipt["role"] == role, f"Review role: {relative}")
            require(set(receipt["authors"]) == set(spec["authors"]),
                    f"Effective author mismatch: {relative}")
            require(receipt["reviewer"] not in spec["authors"],
                    f"Author review: {relative}")
            require(receipt["proof_path"] == proof
                    and receipt["proof_sha256"] == digest(WORK / proof),
                    f"Different proof version: {relative}")
            rb = receipt_bindings(receipt)
            require(all(rb.get(p) == h for p, h in required_bindings.items()),
                    f"Review misses required binding: {relative}")
            merge_bindings(bindings, rb)
            # Another review's own files are not author requirements.
            records.append(dict(path=relative, sha256=digest(WORK / relative)))
            reviewers.append(receipt["reviewer"])
        require(len(set(reviewers)) == 2, f"Duplicate reviewer: {spec['id']}")
        for p, h in bindings.items():
            bound_file(p, h)
        covered = {q: questions[q]["question_sha256"] for q in spec["parents"]}
        acceptance = dict(
            id=spec["id"], date="2026-12-10", timezone="Asia/Shanghai",
            status="SAME_VERSION_DUAL_NONAUTHOR_ACCEPTED",
            authors=spec["authors"], reviewers=reviewers,
            author_manifest=dict(path=manifest_path, sha256=digest(WORK / manifest_path)),
            authorship_addenda=addenda, review_records=records,
            reviewed_artifacts=bindings, covered_questions=covered,
            scope=spec["scope"],
            result_kind=spec.get("result_kind", "SCOPED_POSITIVE_RESULT"),
            parent_status="PARTIAL", answers_original_contract=False,
            scope_changed=False, research_complete=False,
            evidence_notice="The two independent mathematical reviews support only the stated scope. Byte binding and finite exact checks do not prove infinite theorems or close original parents.")
        path = INTEGRATION / (spec["id"] + "_ACCEPTANCE_v01.json")
        prepared.append((spec, path, acceptance))
    # Only after all eight pairs of final reviews are checked are registrations written.
    accepted = []
    for spec, path, acceptance in prepared:
        write_json(path, acceptance)
        accepted.append(dict(id=spec["id"], parents=spec["parents"], scope=spec["scope"],
                             result_kind=acceptance["result_kind"],
                             acceptance=dict(path=str(path.relative_to(WORK)), sha256=digest(path)),
                             manuscripts=[prefix + spec["folder"] + "/" + spec["proof"]]))
    write_json(INTEGRATION / "CHECKPOINT_06_ACCEPTED_RESULTS.json", dict(
        baseline_commit="e0de3a3e6f90db714c519230a4eaff630f1c5704",
        checkpoint=6, registered_parents=62, accepted_parents=53,
        new_parent_closures=0, research_complete=False,
        accepted_packets=accepted, refuted_optional_routes=2,
        additional_candidates_under_review=[],
        infinite_claim_notice="All eight packets retain their scoped conclusions; original completion criteria and earlier accepted proofs are unchanged."))
    print(json.dumps(dict(registered_scoped_packets=len(accepted),
                         original_parent_count_unchanged=62,
                         original_accepted_count_unchanged=53), indent=2))


if __name__ == "__main__":
    main()
