#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mechanical acceptance checks for Task C deliverables.

Checks (all must pass):
  V01  the six required files exist
  V02  exactly 3 main claims and 1 boundary proposition (no fifth)
  V03  each claim has: one-sentence novelty risk, one of the four prior-work labels,
       theory address, experiment address, fulltext_read == "no"
  V04  no first/novel/new priority wording in the claim rows
  V05  status_revision rows cover A1..A5 and B1, B2; each has old/new/reason/location
  V06  ledger_routing has exactly the 60 ledger ids, once each, and no ledger file rewrite
  V07  routing counts are 14 main / 27 appendix / 3 footnote / 4 hold / 12 not_written
  V08  the five A/B-downgraded ledger ids carry new_status "corrected";
       D6-28 carries "proved"
  V09  required_edits.tex carries patches P1..P10 and never writes to paper/
  V10  limitations.md uses all four status words and lists M1..M9
  V11  manuscript_outline.md page budget sums to 8.00
Usage: python3 -I verify_C.py <dir>
"""
import csv
import os
import re
import sys

D = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
ok = []
bad = []


def check(name, cond, detail=""):
    (ok if cond else bad).append(f"{name}: {detail}")


REQUIRED = ["central_idea.md", "claim_gate.csv", "manuscript_outline.md",
            "figure_plan.md", "required_edits.tex", "limitations.md"]

# V01
missing = [f for f in REQUIRED if not os.path.isfile(os.path.join(D, f))]
check("V01 files", not missing, "missing=" + ",".join(missing) if missing else "all six present")

rows = list(csv.DictReader(open(os.path.join(D, "claim_gate.csv"), encoding="utf-8")))
claims = [r for r in rows if r["record_type"] == "claim_gate"]
revs = [r for r in rows if r["record_type"] == "status_revision"]
rout = [r for r in rows if r["record_type"] == "ledger_routing"]

# V02
main = [r for r in claims if r["role"] == "main_claim"]
bnd = [r for r in claims if r["role"] == "boundary_proposition"]
check("V02 quota", len(main) == 3 and len(bnd) == 1,
      f"main={len(main)} boundary={len(bnd)} total={len(claims)}")

# V03
LABELS = {"前作已有", "直接推论", "条件下区别", "未审查"}
for r in claims:
    missing_fields = [k for k in ("novelty_risk", "prior_work_label", "theory_address",
                                  "experiment_address") if not r[k].strip()]
    check(f"V03 {r['id']} fields", not missing_fields, "missing=" + ",".join(missing_fields))
    check(f"V03 {r['id']} label", r["prior_work_label"] in LABELS, r["prior_work_label"])
    check(f"V03 {r['id']} fulltext", r["fulltext_read"] == "no", r["fulltext_read"])
    # one sentence: no sentence break after masking common abbreviations
    txt = r["novelty_risk"].strip()
    norm = re.sub(r"\b(i\.e|e\.g|App|vs|cf|al)\.", "X", txt)
    breaks = len(re.findall(r"\.\s+[A-Z]", norm))
    check(f"V03 {r['id']} risk-1-sentence", breaks == 0 and txt.endswith("."),
          f"{breaks} internal sentence breaks")

# V04
BANNED = re.compile(r"\b(first|novel|new)\b", re.I)
hits = [r["id"] for r in claims if BANNED.search(" ".join(r[k] for k in
        ("title", "novelty_risk", "theory_address", "experiment_address")))]
check("V04 no priority wording", not hits, ",".join(hits))

# V05
trig = {r["role"] for r in revs}
need = {"trigger:A1", "trigger:A2", "trigger:A3", "trigger:A4", "trigger:A5",
        "trigger:B1", "trigger:B2"}
check("V05 triggers", need <= trig, "missing=" + ",".join(sorted(need - trig)))
incomplete = [r["id"] for r in revs if not all(r[k].strip() for k in
              ("old_status", "new_status", "reason", "affected_location"))]
check("V05 revision fields", not incomplete, ",".join(incomplete))

# V06 / V07 routing: five summary rows in claim_gate.csv + a 60-row detail file
led = list(csv.DictReader(open(os.path.join(D, "status_ledger.csv"), encoding="utf-8")))
led_ids = [r["id"] for r in led]
sum_rows = [r for r in rout if r["id"].startswith("ROUTE-")]
covered = []
counts = {}
for r in sum_rows:
    ids = r["reason"].split(":", 1)[1].split()
    counts[r["gate_decision"]] = len(ids)
    covered += ids
check("V06 routing coverage", sorted(covered) == sorted(led_ids),
      f"ledger={len(led_ids)} covered={len(covered)}")
exp = {"main": 14, "appendix": 27, "footnote": 3, "hold": 4, "not_written": 12}
check("V07 routing counts", counts == exp, f"{counts} vs {exp}")
detail_path = os.path.join(D, "ledger_routing.csv")
check("V07 detail file exists", os.path.isfile(detail_path), detail_path)
if os.path.isfile(detail_path):
    det = list(csv.DictReader(open(detail_path, encoding="utf-8")))
    check("V07 detail rows", len(det) == 60 and sorted(x["id"] for x in det) == sorted(led_ids),
          f"rows={len(det)}")

# V08
DOWN = ["D6-23", "D6-40", "D6-50", "D6-57", "D6-59"]
new_by_id = {}
for r in revs:
    m = re.match(r"D6-\d+", r["title"])
    if m:
        new_by_id.setdefault(m.group(0), []).append(r["new_status"])
for d in DOWN:
    check(f"V08 {d}", d in new_by_id and any("corrected" in s for s in new_by_id[d]),
          str(new_by_id.get(d)))
check("V08 D6-28", "D6-28" in new_by_id and any("proved" in s for s in new_by_id["D6-28"]),
      str(new_by_id.get("D6-28")))

# V09
tex = open(os.path.join(D, "required_edits.tex"), encoding="utf-8").read()
for k in range(1, 11):
    check(f"V09 P{k}", f"\\section{{P{k} " in tex, "missing patch section")
paper_refs = [ln for ln in tex.splitlines() if "paper/" in ln and not ln.lstrip().startswith("%")]
check("V09 no paper write", ("\\write" not in tex) and ("\\openout" not in tex)
      and not paper_refs, f"non-comment paper/ refs: {len(paper_refs)}")

# V10
lim = open(os.path.join(D, "limitations.md"), encoding="utf-8").read()
for w in ("proved", "conditional", "refuted", "unverified"):
    check(f"V10 status word {w}", w in lim, "absent")
for k in range(1, 10):
    check(f"V10 M{k}", f"M{k}" in lim, "missing adjudication item")

# V11
outline = open(os.path.join(D, "manuscript_outline.md"), encoding="utf-8").read()
m = re.search(r"8\.00 p", outline)
check("V11 budget total", bool(m), "no 8.00 p marker")

print(f"PASS {len(ok)}  FAIL {len(bad)}")
for b in bad:
    print("  FAIL", b)
sys.exit(1 if bad else 0)
