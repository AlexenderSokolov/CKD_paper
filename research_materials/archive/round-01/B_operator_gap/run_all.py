#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_all.py -- run both verifiers and assemble results.json (Task B).

    python -I run_all.py            # from results/B_operator_gap/
    python -I run_all.py --seed 20261124 --skip-run   # only re-assemble

It executes
    python -I verify_exact.py   --out results/exact_verify.json
    python -I verify_numeric.py --out results/numeric_verify.json --seed <seed>
and merges both logs into results.json, together with the statement of the
task-level conclusions (status labels: proved / conditional / unverified /
refuted / blocked).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
ZIP = os.path.abspath(os.path.join(HERE, "..", "..", "inputs",
                                   "CKD_Round01_DeepSeek_Offline_v2.zip"))

CONCLUSIONS = [
    {"id": "T1", "status": "proved",
     "claim": "x_t = 47/40 - (7/8)5^{-t}; 3/10 <= x_t < 47/40; det[p1,p2]=329/500 != 0 so rank P_T = 2 for T>=2",
     "evidence": ["exact E1-E4"]},
    {"id": "T2", "status": "proved",
     "claim": "r_t = E_{t-1}p_t, E_t = E_{t-1}(I-u_tu_t^T), sum r_t^2/kappa_t = 37/25 - ||E_N||^2",
     "evidence": ["proof.md §3", "exact E5-E8"]},
    {"id": "T3", "status": "proved",
     "claim": "r_t -> 0 but ||E_t||_2 -> lambda = 0.4871488244649378... > 0 (prediction consistency without operator recovery)",
     "evidence": ["proof.md §4", "exact E5-E18", "numeric N1"]},
    {"id": "T4", "status": "proved",
     "claim": "2D exact identity ||E_t||_2 = ||E_1||_2 prod|cos Delta_s|; recovery <=> sum Delta_s^2 = infinity",
     "evidence": ["proof.md §5", "exact E13", "numeric N3"]},
    {"id": "T5", "status": "proved",
     "claim": "||E_t||_2 >= 364/(545 sqrt2) for all t>=1; the candidate constant equals B_1 = |E_1 w|; NOT sharp (sharp constant is lambda, not attained)",
     "evidence": ["proof.md §6", "exact E9-E12, E14"]},
    {"id": "T6", "status": "proved",
     "claim": "family x_t=c-b rho^t: lambda>0 for every c>b>0, 0<rho<1 (no recovery); boundary lambda->0 at (rho->0, c/b->1)",
     "evidence": ["proof.md §7", "numeric N4, N5, N10"]},
    {"id": "T6-uniform-bound", "status": "refuted",
     "claim": "no uniform positive lower bound for lambda on the open parameter region",
     "evidence": ["proof.md §7(6)", "numeric N5"]},
    {"id": "P7", "status": "proved",
     "claim": "covariance persistence of excitation (lambda_min >= 0.276) does NOT imply operator recovery; counter-example phi_t = log t",
     "evidence": ["proof.md §8.1", "numeric N7, N8"]},
    {"id": "P8", "status": "proved",
     "claim": "angular-coverage / block-contraction condition DOES imply geometric operator recovery",
     "evidence": ["proof.md §8.2", "numeric N6"]},
    {"id": "P9", "status": "proved",
     "claim": "general d: asymptotic subspace confinement with small total deviation keeps ||E_inf|| > 0 (conditional quantitative form)",
     "evidence": ["proof.md §8.3"]},
    {"id": "N1-provenance", "status": "unverified",
     "claim": "historical derivation of 364/(545 sqrt2): no script or note in the package; the constant itself is reconstructed exactly as B_1",
     "evidence": ["limitations.md §3"]},
    {"id": "N2-json-fields", "status": "unverified",
     "claim": "definitions of projection_product_coverage / final_block_min_eigenvalue in the old JSON; projection_product_norm itself is reproduced as ||prod(I-uu^T)||_2",
     "evidence": ["limitations.md §3", "numeric N2"]},
    {"id": "N3-novelty", "status": "candidate",
     "claim": "novelty of the exact 2D cosine-product criterion and of the PE-insufficiency example is a candidate pending literature confirmation",
     "evidence": ["statement.md §9 (limitations.md §5)"]},
]


def run(cmd: list[str]) -> tuple[int, str]:
    p = subprocess.run(cmd, cwd=HERE, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def sha256(path: str) -> str | None:
    try:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=20261124)
    ap.add_argument("--skip-run", action="store_true")
    args = ap.parse_args()
    os.makedirs(RES, exist_ok=True)

    t0 = time.time()
    logs = {}
    if not args.skip_run:
        for name, cmd in [
            ("exact", [sys.executable, "-I", "verify_exact.py",
                       "--out", "results/exact_verify.json"]),
            ("numeric", [sys.executable, "-I", "verify_numeric.py",
                         "--out", "results/numeric_verify.json", "--seed", str(args.seed)]),
        ]:
            rc, out = run(cmd)
            logs[name] = {"returncode": rc, "log_tail": out[-4000:]}
            with open(os.path.join(RES, f"{name}_verify.log"), "w", encoding="utf-8") as f:
                f.write(out)
            if rc != 0:
                raise SystemExit(f"{name} verifier failed (rc={rc})")

    def load(p):
        with open(os.path.join(HERE, p), encoding="utf-8") as f:
            return json.load(f)

    ex = load("results/exact_verify.json")
    nu = load("results/numeric_verify.json")

    out = {
        "task": "B · prediction consistency vs operator recovery (old Fig.12)",
        "status": "all checks pass" if ex["n_fail"] == 0 and nu["n_fail"] == 0 else "FAILURES PRESENT",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "numpy": nu["numpy"],
        },
        "inputs": {
            "package_zip": ZIP,
            "package_zip_sha256": sha256(ZIP),
            "paper_labels_used": ["prop:counterexample (contrast only)", "thm:budget", "thm:geometry"],
            "old_evidence_files": ["evidence/fig12_residual_operator_summary.json",
                                   "evidence/fig12_original_old.png"],
        },
        "commands": {
            "exact": "python -I verify_exact.py --out results/exact_verify.json",
            "numeric": f"python -I verify_numeric.py --out results/numeric_verify.json --seed {args.seed}",
            "assemble": "python -I run_all.py",
            "runtime_s": round(time.time() - t0, 2),
        },
        "seeds": {"numeric_random": args.seed,
                  "note": "all theorems are deterministic; the seed only drives N10's random family draws"},
        "exact_checks": {"n": ex["n_checks"], "pass": ex["n_pass"], "fail": ex["n_fail"],
                         "lambda_bracket": ex["lambda_bracket"],
                         "candidate_constant": ex["candidate_constant_364_over_545sqrt2"],
                         "items": ex["checks"]},
        "numeric_checks": {"n": nu["n_checks"], "pass": nu["n_pass"], "fail": nu["n_fail"],
                           "headline_numbers": nu["headline_numbers"],
                           "items": nu["checks"]},
        "conclusions": CONCLUSIONS,
        "version": "B_operator_gap v1.0 (2026-11-24)",
        "not_proved_here": [
            "the limit statements are proved analytically in proof.md; the scripts check finite prefixes",
            "novelty is a candidate, pending literature confirmation (limitations.md §5)",
            "no closed form is known for lambda (numeric N9); lambda is given by an exact infinite product",
        ],
    }
    with open(os.path.join(HERE, "results.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"wrote results.json  (status: {out['status']}, "
          f"exact {ex['n_pass']}/{ex['n_checks']}, numeric {nu['n_pass']}/{nu['n_checks']})")


if __name__ == "__main__":
    main()
