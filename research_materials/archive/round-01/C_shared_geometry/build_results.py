#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble results.json for Task C from check_blocks.py's JSON output.

Run after:
    python -I check_blocks.py --json check_blocks_output.json --log check_blocks.log
Then:
    python -I build_results.py

It also re-hashes the paper sources against extract/input_manifest.sha256.json so
the "paper unmodified" claim is reproducible.
"""
import json
import hashlib
import datetime
import os

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.abspath(os.path.join(HERE, "..", "..", "extract"))
ZIP = os.path.abspath(os.path.join(HERE, "..", "..", "inputs",
                                   "CKD_Round01_DeepSeek_Offline_v2.zip"))

cb = json.load(open(os.path.join(HERE, "check_blocks_output.json"), encoding="utf-8"))
manifest = json.load(open(os.path.join(EXTRACT, "input_manifest.sha256.json")))["sha256"]


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


paper = ["paper/ckd_two_lag_revised.tex", "paper/sections/01_introduction.tex",
         "paper/sections/02_framework.tex", "paper/sections/03_main_results.tex",
         "paper/sections/04_numerical_illustration.tex", "paper/sections/appendix_core.tex",
         "paper/sections/geometry_rows.tex", "paper/data/geometry.csv",
         "paper/data/normalization.csv"]
paper_hashes = {}
for rel in paper:
    actual = sha(os.path.join(EXTRACT, rel))
    paper_hashes[rel] = {"sha256": actual, "matches_manifest": actual == manifest[rel]}

findings = [
    dict(id="T3", text="Theorem 3 as stated is true; the manuscript proof is complete once the (1,1) block is verified after substitution, which it omits.",
         status="proved", grade="L1+L3", original_label="thm:geometry", proof="proof.md §3.2",
         checks=["A1", "A2", "B1", "B2", "B3", "C-*", "D1", "D2", "D3", "D4"]),
    dict(id="P1", text="Euclidean orthogonality C^T C = I_{2d} holds iff A1 = 0 and A2 in O(d).",
         status="proved", grade="L3", original_label="01_introduction L53-58 (statement)",
         proof="proof.md §2", checks=["H1", "H2"]),
    dict(id="P2", text="Closed-form defect: if A1 = tau(A2-I) then C^T G_tau C - G_tau = [[tau I],[I]] (A2^T A2 - I) [tau I, I]; hence the (1,1) block is tau^2 times the (2,2) block.",
         status="proved", grade="L3 (new)", original_label="none", proof="proof.md §3.1",
         checks=["B1", "B2", "B3"]),
    dict(id="P3", text="The solution set is exactly {(tau(Q-I), Q) : Q in O(d)}, diffeomorphic to O(d) of dimension d(d-1)/2.",
         status="proved", grade="L3", original_label="03_main_results L115-116 (partial)",
         proof="proof.md §3.3", checks=["C-*"]),
    dict(id="P4", text="Every family member satisfies det C = +-1, is similar to an orthogonal matrix via R = G_tau^{1/2}, hence diagonalizable with spectrum on |z| = 1 and preserves volume; orbits lie on a G_tau ellipsoid.",
         status="proved", grade="L3 (new)", original_label="app:geometry L56 (partial)",
         proof="proof.md §3.4", checks=["H4", "I5"]),
    dict(id="P5", text="For |tau| < 1 every member is diagonalizable; at |tau| = 1 with Q = -I the matrix C is defective and the orbit grows linearly (unbounded).",
         status="proved", grade="L3 (new)", original_label="none", proof="proof.md §3.5",
         checks=["H3", "H4"]),
    dict(id="P6", text="Inside the family the two lag matrices are collinear (A1 = c A2) iff Q in {I, -I}.",
         status="proved", grade="L3 (new)", original_label="none", proof="proof.md §3.6",
         checks=["H5"]),
    dict(id="G1", text="G_tau is symmetric with spectrum {1+tau, 1-tau} (multiplicity d); positive definite iff |tau|<1; affine in tau; not Loewner-monotone; degenerate at |tau|=1.",
         status="proved", grade="L3", original_label="app:geometry L56 (partial)",
         proof="proof.md §4.1", checks=["I1", "I2", "I6"]),
    dict(id="G2", text="Sum/difference decomposition and explicit square root R = [[aI,bI],[bI,aI]]; whitening q = Rp turns the metric into the Euclidean one.",
         status="proved", grade="L3", original_label="none", proof="proof.md §4.2",
         checks=["I3", "I4"]),
    dict(id="G3", text="R C R^{-1} is Euclidean orthogonal for every member, so the whole family is a common linear change of coordinates away from Euclidean isometries.",
         status="proved", grade="L3", original_label="app:geometry L72 (implicit)",
         proof="proof.md §4.2", checks=["I5"]),
    dict(id="G4", text="Along the orbit p_t^T G_tau p_t is constant; the exponential-kernel self-kernel is kappa_t = exp(beta) with beta = s_tau^2 = p_1^T G_tau p_1; after normalisation beta = 1 and kappa = e.",
         status="proved", grade="L3", original_label="app:geometry L71, L79",
         proof="proof.md §4.3", checks=["F-*", "F-paper"]),
    dict(id="G5", text="Under a state change p -> Sp the companion transforms as S C S^{-1} and the metric as S^{-T} G_tau S^{-1}; writing S^T G S is the wrong (dual) tensor law.",
         status="proved", grade="L3", original_label="none", proof="proof.md §4.4",
         checks=["I5"]),
    dict(id="G6", text="G_tau is a fixed metric on the state space R^{2d}; it is not a parameter-space metric, not a Fisher/pullback metric, and not a data covariance.",
         status="proved", grade="L3 (negative fact)", original_label="none",
         proof="proof.md §4.5", checks=[]),
    dict(id="G7", text="G_tau is, up to a positive scalar, the unique symmetric form invariant under the entire family {C_Q}; a single member can have a larger invariant-form space (dim 3 generic, 6 at Q=I for d=2).",
         status="proved", grade="L3 (new)", original_label="none", proof="proof.md §4.6",
         checks=["J1", "J2"]),
    dict(id="B1", text="The candidate identity B_Q G_tau^{-1} B_Q^T = I_d/(1-tau^2) is correct for every Q in O(d).",
         status="proved", grade="L3", original_label="spec C-4 candidate", proof="proof.md §5.1",
         checks=["E-*"]),
    dict(id="B2", text="||B_Q R^{-1}||_F^2 = ||W_g||_HS^2 = d/(1-tau^2), independent of Q.",
         status="proved", grade="L3", original_label="app:geometry L77-79 (assertion only)",
         proof="proof.md §5.2", checks=["E-*", "G-*"]),
    dict(id="B3", text="Uniform residual budget: sum_t ||r_t||^2 <= kappa_max * d/(1-tau^2) with kappa_max = exp(s_tau^2), identical for the whole Q-family; new, not stated in the manuscript.",
         status="proved", grade="L3 (new candidate)",
         original_label="thm:budget + app:geometry (combination)", proof="proof.md §5.4",
         checks=["G-*"]),
    dict(id="B4", text="The budget gap equals lim_N ||W_g - W_N||_HS^2 >= 0; a strictly positive gap with r_t -> 0 is possible inside the family.",
         status="proved", grade="L3", original_label="none", proof="proof.md §5.5",
         checks=["G2", "G3"]),
    dict(id="C2", text="cor:fixedtau's conclusion follows from Theorem 2 and Prop 3 once the diagonal limit is justified, but the attention construction and its error bound are not given; the corollary is conditional.",
         status="conditional", grade="L2", original_label="cor:fixedtau", proof="proof.md §6",
         checks=[]),
    dict(id="R1", text="The reading that kernel correction / the isometry family is necessary is refuted: it is a sufficient mechanism; bounded self-kernels already give residual consistency.",
         status="refuted", grade="L3", original_label="03_main_results L118-121 (wording)",
         proof="statement.md §6.3", checks=[]),
    dict(id="U1", text="A general criterion for a strictly positive budget gap inside the family is not established; only the identity and numerical examples are available.",
         status="unverified", grade="L4", original_label="none", proof="proof.md §5.5",
         checks=["G3"]),
]

status_counts = {}
for f in findings:
    status_counts[f["status"]] = status_counts.get(f["status"], 0) + 1

payload = {
    "task": "CKD Round 01 / Task C (C_shared_geometry) - shared geometry of two-lag systems and independent review of Theorem 3",
    "deliverable": "D4",
    "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "environment": {
        "python": cb["meta"]["python"],
        "numpy": cb["meta"]["numpy"],
        "sympy": cb["meta"]["sympy"],
        "platform": cb["meta"]["platform"],
    },
    "commands": [
        {"cwd": "extract", "cmd": "python -I verify_inputs.py", "exit_code": 0,
         "result": "PASS: 18 fixed input files verified (SHA-256)."},
        {"cwd": "results/C_shared_geometry",
         "cmd": "python -I check_blocks.py --json check_blocks_output.json --log check_blocks.log",
         "exit_code": 0,
         "result": f"{cb['summary']['pass']}/{cb['summary']['total']} assertions PASS"},
        {"cwd": "results/C_shared_geometry", "cmd": "python -I build_results.py",
         "exit_code": 0, "result": "this file"},
    ],
    "inputs": {
        "source_zip_sha256_manifest": manifest.get("source_zip_sha256"),
        "delivered_zip_sha256": sha(ZIP),
        "paper": paper_hashes,
        "paper_unmodified": all(v["matches_manifest"] for v in paper_hashes.values()),
    },
    "script_sha256": {"check_blocks.py": sha(os.path.join(HERE, "check_blocks.py")),
                      "build_results.py": sha(os.path.join(HERE, "build_results.py"))},
    "summary": dict(cb["summary"], status_counts=status_counts),
    "assertions": cb["assertions"],
    "tables": cb["tables"],
    "findings": findings,
    "artifacts": ["SUMMARY.md", "statement.md", "proof.md", "results.json",
                  "check_blocks.py", "limitations.md", "paper_candidate.md",
                  "check_blocks.log", "check_blocks_output.json", "build_results.py"],
}
with open(os.path.join(HERE, "results.json"), "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2, ensure_ascii=False)
print("wrote results.json", os.path.getsize(os.path.join(HERE, "results.json")), "bytes")
print("paper_unmodified:", payload["inputs"]["paper_unmodified"])
print("status_counts:", status_counts)
