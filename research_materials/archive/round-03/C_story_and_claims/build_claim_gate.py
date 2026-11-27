#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build results/C_story_and_claims/claim_gate.csv (compact, one row per decision).

Three record types:
  claim_gate       -- the frozen 3 main claims + 1 boundary proposition
  status_revision  -- every R02 status change triggered by Task A / Task B
                      (old -> new, reason, affected location).  The R02 ledger file
                      is NOT rewritten; the 60 rows keep their signed status.
  ledger_routing   -- all 60 R02 rows: R02 route -> frozen C route
                      (main / appendix / footnote / hold / not_written)

The file is deliberately terse so that it stays inside a 24k-character reading
window; the full argument for every row is in central_idea.md and limitations.md.

Usage:  python3 -I build_claim_gate.py <status_ledger.csv> <out.csv>
"""
import csv
import sys

A = {"stmt": "art_01M88J938AP41AVTM1WXZQKN25", "proof": "art_01M88J960S40PM87XMWBAH2FAN",
     "res": "art_01M88J98JMQ42QCJ9E0F9BHD6J", "lim": "art_01M88J9DRY21783ZDZBGAK2KKY"}
B = {"mat": "art_01M88JSFCS55G6WPJN5P9G2F3X", "proof": "art_01M88JSG79RQA9BETGDSJJFSSM",
     "lim": "art_01M88JHZZKQQXQ48XW4N65CREZ", "res": "art_01M88JHZ6E05XSBKPXV0979Q1Z"}
LEDGER = "art_01M88BDBXNJTT473E1VD1DGY0N"
PAPER = "art_01M88BDA6Z7RV8QABS3KH04FAC"
FIG = "art_01M88BDM62H9NASPD6BP4KHAQX"

F = ["record_type", "id", "role", "title", "status", "old_status", "new_status",
     "gate_decision", "reason", "affected_location", "novelty_risk", "prior_work_label",
     "fulltext_read", "theory_address", "experiment_address", "evidence_ids"]

CLAIMS = [
    dict(record_type="claim_gate", id="C1", role="main_claim",
         title="Target and source normalisation",
         status="proved", gate_decision="main",
         theory_address="Prop 2.2; Thm 2.4; Lem 5.1; Prop 5.3; Thm 5.2 (App. A.1, A.4)",
         experiment_address="Fig.1 = fig:normalization (normalization.csv, T=400); Task D reproduce_fig1.py not produced",
         novelty_risk="Budget identity and normalisation fix are direct rewrites of the Kaczmarz projection-energy identity: no additional estimator, no improved rate.",
         prior_work_label="直接推论", fulltext_read="no",
         evidence_ids=";".join([A["stmt"], A["proof"], LEDGER, PAPER])),
    dict(record_type="claim_gate", id="C2", role="main_claim",
         title="Second-order dynamics and shared geometry",
         status="proved", gate_decision="main",
         theory_address="Theorem 3 (thm:geometry); Thm 6.1 (X1-X3); Rem 6.4 (App. A.2, A.5)",
         experiment_address="Table 1 = tab:identities (d=4, tau in {.2,.4,.7}, 16 Q); Task D reproduce_table1.py not produced",
         novelty_risk="Construction already in our earlier manuscript App. A.1 and in the crowded 'Transformers implement algorithms' area; only Q-independence and the family-vs-single-network distinction carry weight.",
         prior_work_label="条件下区别", fulltext_read="no",
         evidence_ids=";".join([A["stmt"], A["proof"], LEDGER, PAPER])),
    dict(record_type="claim_gate", id="C3", role="main_claim",
         title="Prediction consistency is not operator recovery",
         status="proved", gate_decision="main",
         theory_address="Thm 4.1(f corrected); Thm 4.2 (last sentence withdrawn); Prop 5.4 (criterion corrected); Prop 7.1 (dimension corrected)",
         experiment_address="Fig.2 = fig:r02-operator-gap (120 exact-rational points); Task D finite_depth_grid.py not produced",
         novelty_risk="Known phenomenon in system identification; the increment is the explicit lambda and the non-asymptotic criterion, and literature priority is unreviewed.",
         prior_work_label="条件下区别", fulltext_read="no",
         evidence_ids=";".join([A["stmt"], A["proof"], B["mat"], B["proof"], FIG])),
    dict(record_type="claim_gate", id="BND", role="boundary_proposition",
         title="No depth independent of T attains the fixed point",
         status="proved", gate_decision="main",
         theory_address="Prop 6.3 (corrected); proof A5-1/A5-2",
         experiment_address="A counterexamples.py::a5_fixed_depth (exact rational, T<=8); Table 1 depth column covers only depth T",
         novelty_risk="Nilpotency (I-L)^T=0 is elementary; it must be framed as the family's boundary, not as a standalone theorem.",
         prior_work_label="直接推论", fulltext_read="no",
         evidence_ids=";".join([A["stmt"], A["proof"], A["res"], LEDGER])),
]

REVS = [
    ("REV-A1-1", "A1", "D6-23 thm:r02-pe-separations(f)", "proved", "corrected", "revise",
     "PE-2 not invariant under infinite permutations (alternating 1/2 vs 2^k 0); same-S_T holds only for fixed T; finite-product differences cannot prove different recovery limits.",
     "Thm 4.1(f) + App. A.3(f); claims.py:307", A["stmt"] + ";" + A["proof"]),
    ("REV-A1-2", "A1", "D6-23N prop:r02-perm-recovery", "(absent)", "proved", "add",
     "Genuine separation proved by A1-5/A1-6 replaces the finite-product argument.",
     "new Prop after Thm 4.1", A["proof"] + ";" + A["res"]),
    ("REV-A2-1", "A2", "Thm 4.2 last sentence", "proved", "refuted_as_stated", "withdraw",
     "q(mu)>(1-1/(4mkL))^{1/2} iff mu<L/(mk); PE-3 gives mu<=lambda_min only; m=L=2,G=I,mu=1e-6: 0.99999997>0.96824584.",
     "Thm 4.2 last 2 sentences; App. A.3 last 2 lines", A["stmt"] + ";" + A["proof"]),
    ("REV-A2-2", "A2", "D6-25 thm:r02-pe-suffices", "proved", "proved", "unchanged",
     "Main bound eq. (10) re-proved and unchanged; the clause was never in D6-25.",
     "D6-25 scope narrowed", A["proof"] + ";" + LEDGER),
    ("REV-A2-3", "A2", "D6-25b prop:r02-pe-cond", "(absent)", "conditional", "add",
     "Valid only with mu_*=inf lambda_min and kappa=sup cond<inf; the assumed mu cannot replace mu_*.",
     "new appendix proposition", A["proof"] + ";" + B["proof"]),
    ("REV-A3-1", "A3", "D6-50 prop:r02-gap", "proved", "corrected", "revise",
     "False in general (W_g=(1,0), V=span(e1): Delta=0, sector not subset V); 2d->d rank-d map is not injective; correct criterion ran(W_g*) subset V; vacuous in the family.",
     "Prop 5.4 last sentence; App. A.4", A["stmt"] + ";" + A["proof"]),
    ("REV-A3-2", "A3", "D6-50b corollary", "(absent)", "proved", "add",
     "Periodic orbits: V cap H_1={0}, so Delta_bud>0; no periodic orbit recovers the operator.",
     "new corollary after Prop 5.4", A["proof"] + ";" + A["res"]),
    ("REV-A4-1", "A4", "D6-57 prop:r02-separation (dim)", "proved", "corrected", "revise",
     "E_t is 1x2; limit lambda w^T=(0.34446624,-0.34446624), not 2x2 lambda w w^T; the paper is already right.",
     "claims.py:735-746", A["stmt"] + ";" + B["proof"]),
    ("REV-A4-2", "A4", "D6-59 sqrt2", "proved", "corrected", "revise",
     "Unify to B_1^(u)=364/(545 sqrt2); the chain ||E_t||>=B_t/sqrt2 is false (0.33394<0.47227); proof.md:229 off by 2.",
     "R01 statement.md:203,205; proof.md:229; no paper edit", B["mat"] + ";" + B["proof"]),
    ("REV-A4-3", "A4", "D6-58 9/7 vs 0.4871", "proved", "proved", "unchanged",
     "Non-similarity of the two companion matrices confirmed.",
     "none (kept as 2-line remark)", A["proof"]),
    ("REV-A5-1", "A5", "D6-40 prop:r02-no-fixed-depth", "proved", "corrected", "revise",
     "Original proof quantifies over arbitrary v^0 while Cor 2 fixes v^0=0; real-family counterexample gives (-1)^{l+1}a C(T-2,l).",
     "Prop 6.3 + App. A.5", A["stmt"] + ";" + A["proof"]),
    ("REV-B1-1", "B1", "D6-57 three corrections", "proved", "corrected", "revise",
     "Main chain accepted; requires sqrt2 unification, 2.03*25^-t unproved, and the 2x2->1x2 dimension fix.",
     "same as REV-A4-1", B["mat"] + ";" + B["lim"]),
    ("REV-B1-2", "B1", "R01 T3(3.6) 2.03*25^-t", "proved", "unverified", "do_not_write",
     "No proof in R01; numeric max (||E_t||-lambda)25^t=0.446 for t<=60.",
     "R01 statement.md:161", B["mat"] + ";" + B["lim"]),
    ("REV-B1-3", "B1", "R01 T6(4) B_t>=B_1 general", "proved", "conditional", "appendix",
     "Only lambda>0 proved for general (c,b,rho); B_t>=B_1 has 30 numeric points.",
     "R01 statement.md:230", B["mat"] + ";" + B["lim"]),
    ("REV-B2-1", "B2", "R02-D eq. (0.1)", "proved", "corrected", "upstream",
     "E_{t+L-1}=E_{t-1}Phi(t,L)^T; projections do not commute; norm bound unaffected; paper App. A.3 already notes it.",
     "R02-D proof.md:24-25; no paper edit", B["mat"] + ";" + B["proof"]),
    ("REV-B2-2", "B2", "D6-28 PE-5=>PE-3", "unverified", "proved", "hold_for_signoff",
     "New proof mu=gamma^2/(2^L-1)^2; PE-3 and PE-5 equivalent as fixed-(L,.) conditions; constant exponentially small in L.",
     "D6-28 / Q-3; appendix proposition", B["proof"] + ";" + B["res"]),
    ("REV-B2-3", "B2", "D6-32 L=L(T)", "conditional", "conditional", "unchanged",
     "No T-uniform rate; confirmed.",
     "none", B["mat"]),
    ("REV-B2-4", "B2", "D6-25 index / block order", "proved", "proved", "unchanged",
     "Index [t,t+L-1] and block order accepted; only the displayed identity was wrong.",
     "none", B["mat"] + ";" + B["proof"]),
    ("REV-B2-5", "B2", "D6-26 optimal q* exists", "proved", "proved", "optional_restore",
     "Quotient accepted; optional restore to appendix.",
     "appendix (optional)", B["mat"]),
]

MAIN = {
    "D6-04": "C1 non-gradient", "D6-11": "C2 isometry", "D6-16": "PE table",
    "D6-17": "C3 PE-3=>PE-2", "D6-18": "C3 log t", "D6-24": "C3 PE-2 insufficient",
    "D6-25": "C3 compression", "D6-37": "C2 realisation", "D6-40": "BND boundary",
    "D6-42": "C2 Q-independence", "D6-48": "C1 two budgets", "D6-49": "C1 scales",
    "D6-57": "C3 separation", "D6-58": "C3 9/7 vs 0.4871",
}
DEMOTE = {
    "D6-12": "detail of Thm 3", "D6-14": "tau=0 footnote", "D6-20": "PE zoo",
    "D6-23": "quantifiers; pointer", "D6-29": "projection-product caveat",
    "D6-30": "projection-product caveat", "D6-52": "one sentence",
}


def route(r):
    rid, pos = r["id"], r["paper_position"]
    if rid in MAIN:
        return "main", MAIN[rid]
    if rid in DEMOTE:
        return "appendix", DEMOTE[rid]
    if rid == "D6-28":
        return "appendix", "upgraded by B; sign-off"
    return {"appendix": ("appendix", "supporting detail"),
            "footnote": ("footnote", "one-line correction"),
            "excluded": ("not_written", "refuted or superseded"),
            "open": ("hold", "open or unverified")}.get(pos, ("hold", "unclassified"))


def main():
    ledger_path, out_path = sys.argv[1], sys.argv[2]
    rows = list(csv.DictReader(open(ledger_path, encoding="utf-8")))
    out = [
        {f: "" for f in F} | dict(record_type="meta", id="META-1", role="quota", status="frozen",
                                  gate_decision="3+1",
                                  reason="Frozen quota: 3 main claims + 1 boundary = 4; boundary counts inside the 4.",
                                  evidence_ids="R03_SPEC_DIGEST.md Sec.6 item 4"),
        {f: "" for f in F} | dict(record_type="meta", id="META-2", role="ledger_discipline",
                                  status="frozen", gate_decision="no_silent_edit",
                                  reason=("R02 status_ledger.csv is not modified (sha256 a4508576...). Every change is a "
                                          "status_revision row; the five route rows list every id and ledger_routing.csv carries the 60-row detail."),
                                  evidence_ids=LEDGER),
        {f: "" for f in F} | dict(record_type="meta", id="META-3", role="counts", status="frozen",
                                  gate_decision="counts",
                                  reason=("Within the 60: 43 proved / 5 corrected / 5 refuted_as_stated / 1 refuted / "
                                          "2 conditional / 3 unverified / 1 definition = 60; plus 3 new rows = 63."),
                                  evidence_ids=LEDGER),
    ]
    out += [{f: "" for f in F} | r for r in CLAIMS]
    for (i, role, title, old, new, gate, reason, loc, ev) in REVS:
        out.append({f: "" for f in F} | dict(
            record_type="status_revision", id=i, role="trigger:" + role, title=title, status=new,
            old_status=old, new_status=new, gate_decision=gate, reason=reason,
            affected_location=loc, evidence_ids=ev))
    # per-route id lists (all 60 ids appear explicitly in claim_gate.csv)
    routes = {}
    detail = []
    for r in rows:
        rt, why = route(r)
        routes.setdefault(rt, []).append(r["id"])
        detail.append(dict(id=r["id"], r02_route=r["paper_position"], c_route=rt,
                           status=r["status"], reason=why))
    assert sum(len(v) for v in routes.values()) == 60, routes
    for rt in ("main", "appendix", "footnote", "hold", "not_written"):
        out.append({f: "" for f in F} | dict(
            record_type="ledger_routing", id=f"ROUTE-{rt}", role=rt,
            status="", gate_decision=rt,
            reason=f"{len(routes[rt])} rows: " + " ".join(routes[rt]),
            affected_location="claim_gate.csv / ledger_routing.csv",
            evidence_ids="noedit"))
    with open(out_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=F, extrasaction="ignore")
        w.writeheader()
        w.writerows(out)
    detail_path = out_path.replace("claim_gate.csv", "ledger_routing.csv")
    with open(detail_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["id", "r02_route", "c_route", "status", "reason"])
        w.writeheader()
        w.writerows(detail)
    print(f"wrote {out_path}: {len(out)} rows; {detail_path}: {len(detail)} rows")


if __name__ == "__main__":
    main()
