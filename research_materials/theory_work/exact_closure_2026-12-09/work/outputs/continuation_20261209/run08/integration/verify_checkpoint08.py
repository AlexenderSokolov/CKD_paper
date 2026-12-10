"""Validate the run08 scoped receipts, then replay the exact finite checks.
This is additional to the contract gates. No proof is certified by hashing.
"""
import json
import subprocess
import sys
from pathlib import Path
from hashlib import sha256

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT.parents[2]
REL = ROOT.relative_to(WORK)
INDEX = ROOT / "integration" / "accepted_results.json"
PACKETS = {"crossing": "/root", "source": "/root/source08",
           "joint": "/root/joint08", "frame": "/root", "resonant": "/root/geometry08",
           "arithmetic": "/root/arith08", "tail": "/root", "spectral": "/root"}
ROLES = {"equation": "/root/eq08", "adversarial": "/root/adv08"}
PENDING = {"A-L2.3", "BP.2", "B3.3-paths", "B3.3-universal", "B3.4",
           "B3.6", "I0.1", "I0.2", "I0.3"}


def require(ok, message):
    if not ok:
        raise ValueError(str(message))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def build():
    ledger = read(WORK / "outputs/CLOSURE_LEDGER.json")
    questions = {x["id"]: x for x in ledger["questions"]}
    require(len(questions) == 62 and ledger["overall_status"] == "INCOMPLETE", "original scope")
    require({i for i, x in questions.items() if x["state"] == "PARTIAL"} == PENDING, "pending set")
    require(digest(WORK / "plan/04_QUESTION_REGISTER.json") == ledger["register_sha256"], "register")
    bound = {}

    def check(rel, expected=None):
        p = (WORK / rel).resolve()
        require(p.is_relative_to(WORK) and p.relative_to(WORK).as_posix() == str(rel), rel)
        actual = digest(p)
        require(expected in (None, actual), "hash mismatch: " + str(rel))
        bound[str(rel)] = actual
        return {"path": str(rel), "sha256": actual}

    packets = {}
    for tag, author in PACKETS.items():
        manifest = check(REL / tag / "manifest.json")
        m = read(WORK / manifest["path"])
        require(m["authors"] == [author] and set(m["parents"]) <= PENDING and m["parents"], tag)
        bindings = {x["path"]: check(x["path"], x["sha256"])["sha256"]
                    for x in m["files"] + m["dependencies"]}
        require(len(bindings) == len(m["files"]) + len(m["dependencies"]), "duplicate binding")
        require(m["proof"] in {x["path"] for x in m["files"]}, "missing proof")
        require("plan/04_QUESTION_REGISTER.json" in bindings, "unbound register")
        for q in m["parents"]:
            require("tasks/" + ("A_L1_L2" if q.startswith("A") else "B_DEPTH") +
                    "_ALL_REMAINING.md" in bindings, "unbound task")
        if tag in {"frame", "resonant"}:
            require(packets["joint"]["proof"]["path"] in bindings and
                    packets["joint"]["manifest"]["path"] in bindings, "unbound joint")
        if tag == "spectral":
            for dep in ("frame", "joint"):
                require(packets[dep]["proof"]["path"] in bindings and
                        packets[dep]["manifest"]["path"] in bindings, "unbound " + dep)
        qhash = {i: questions[i]["question_sha256"] for i in m["parents"]}
        receipts = []
        for role, who in ROLES.items():
            stem = REL / "reviews" / (tag + "_" + role)
            r = check(stem.with_suffix(".json"))
            doc = read(WORK / r["path"])
            note = check(stem.with_suffix(".md"))
            exact = dict(reviewer=who, role=role, non_author=True, authors=[author],
                         question_id=m["parents"], question_sha256=qhash, proof_path=m["proof"],
                         proof_sha256=bindings[m["proof"]], reviewed_artifacts=bindings,
                         manifest_path=manifest["path"], manifest_sha256=manifest["sha256"],
                         verdict="ACCEPT", parent_closed=False, review_note=note)
            for key, value in exact.items():
                require(doc[key] == value, (tag, role, key))
            require(who != author and len(doc["checks"]) >= 3 and doc["scope"], "review completeness")
            require((WORK / note["path"]).stat().st_size >= 400, "insufficient note")
            receipts.append(dict(**r, role=role, reviewer=who, scope=doc["scope"]))
        require(len({x["reviewer"] for x in receipts}) == 2, "reviewer collision")
        packets[tag] = dict(authors=[author], question_sha256=qhash, manifest=manifest,
                            proof=check(m["proof"]), review_records=receipts, parent_closed=False)
    audit = check(REL / "integration/scope_audit.md")
    tail_check = check(REL / "integration/check_tail.py")
    erratum = check(REL / "integration/erratum.md")
    atoms = check(REL / "integration/remaining.json")
    todo = read(WORK / atoms["path"])
    states = {x["id"]: x["status"] for x in todo["atomic_items"]}
    require(states["S-LOG-FIXED"] == "RESOLVED_SCOPED" and states["S-POWER-FIXED"] == "PARTIAL"
            and states["M-ALL"] == "OPEN" and not todo["research_complete"], "coverage")
    require(todo["checkpoint"] == 8 and todo["accepted_parent_count"] == 53
            and todo["new_scoped_packets_this_checkpoint"] == len(PACKETS)
            and todo["independent_mathematical_receipts"] == 2 * len(PACKETS)
            and todo["new_parent_closures_this_checkpoint"] == 0, "scope counts")
    require(len(states) == len(todo["atomic_items"]), "duplicate atom")
    require(states["S-TAIL-FIXED"] == "RESOLVED_SCOPED", "tail scope")
    for item in todo["atomic_items"]:
        for ref in item["evidence"]:
            if ref != INDEX.relative_to(WORK).as_posix():
                check(ref)
    return dict(checkpoint=8, baseline_commit="60547ff67f63c340f4be9db13cbd7e22ab9515b2",
                project_status="INCOMPLETE", original_contracts=62, accepted_original=53,
                pending=sorted(PENDING), new_parent_closures=0, accepted_scoped_packets=len(packets),
                independent_receipts_checked=sum(len(p["review_records"]) for p in packets.values()),
                unique_bound_files_checked=len(bound), independent_scope_audit=audit, remaining=atoms,
                corrections=erratum, supplemental_test=tail_check,
                packets=packets)


def main():
    require(not sys.flags.optimize, "run without -O to keep exact finite assertions active")
    fresh = build()
    require(fresh == read(INDEX), "acceptance index disagrees with current bytes or reviews")
    test = ROOT / "crossing/check_crossing.py"
    result = subprocess.check_output([sys.executable, "-B", str(test)], cwd=test.parent)
    require(result == test.with_suffix(".json").read_bytes(), "finite replay byte mismatch")
    extra = json.loads(subprocess.check_output([sys.executable, "-B", str(ROOT / "integration/check_tail.py")]))
    require(extra["periodic_identities"] == 800 and extra["hermite_degrees"] == 17, "tail mismatch")
    tube = ROOT.parent / "Bspectral_edge/certify_tube_v01.py"
    tube_result = subprocess.check_output([sys.executable, "-B", str(tube)], cwd=tube.parent)
    require(tube_result == (tube.parent / "tube_certificate_v01.json").read_bytes(), "tube mismatch")
    print(json.dumps({**{k: v for k, v in fresh.items() if k != "packets"},
                      "exact_replay": json.loads(result), "tail_replay": extra,
                      "spectral_tube_replay_sha256": sha256(tube_result).hexdigest(),
                      "notice": "Checks binding, scope, independent receipts and finite identities only."},
                     indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
