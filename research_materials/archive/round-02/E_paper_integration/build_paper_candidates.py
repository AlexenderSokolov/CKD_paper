#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build the D6 pack.

  1. regenerate status_ledger.csv and claims.json from claims.py (single source of truth);
  2. regenerate the figure from exact rational arithmetic (make_figure.py);
  3. run the independent checks (check_claims.py);
  4. compile paper_candidates.tex twice with pdflatex;
  5. verify that every \\ref resolves, that every label used by claims.py exists in the
     .tex, and that the PDF was produced.

Usage:
    python3 build_paper_candidates.py            # everything
    python3 build_paper_candidates.py --no-checks
    python3 build_paper_candidates.py --tex-only

Exit code 0 iff all steps succeed.
"""

import argparse
import csv
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = "paper_candidates.tex"
PDF = "paper_candidates.pdf"

FIELDS = [
    ("id", "id"),
    ("group", "group"),
    ("label", "paper_label"),
    ("title", "title"),
    ("statement", "statement"),
    ("assume", "assumptions"),
    ("status", "status"),
    ("decision", "paper_position"),
    ("manuscript", "manuscript_E1"),
    ("r01", "r01_claim_E2"),
    ("r02", "r02_verdict_E4"),
    ("evidence", "proof_location"),
    ("verify", "verification_script"),
    ("d4", "d4_verdict"),
    ("note", "notes"),
]


def write_ledger():
    sys.path.insert(0, HERE)
    import claims
    rows = claims.CLAIMS
    csv_path = os.path.join(HERE, "status_ledger.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow([h for _, h in FIELDS])
        for r in rows:
            w.writerow([r.get(k, "") for k, _ in FIELDS])
    with open(os.path.join(HERE, "claims.json"), "w", encoding="utf-8") as fh:
        json.dump(rows, fh, indent=1, ensure_ascii=False)
    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    print(f"ledger: {len(rows)} claims -> status_ledger.csv, claims.json")
    print("        status counts: " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    return rows


def run(cmd, **kw):
    return subprocess.run(cmd, cwd=HERE, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", **kw)


def build_figure():
    r = run([sys.executable, "-I", "make_figure.py"])
    if r.returncode != 0:
        print("figure FAILED\n" + r.stdout + r.stderr)
        return False
    print(r.stdout.strip().replace("\n", "\n        "))
    return True


def run_checks():
    r = run([sys.executable, "-I", "check_claims.py"])
    tail = [ln for ln in r.stdout.splitlines() if ln.startswith("checks:")]
    print("checks: " + (tail[0] if tail else "FAILED"))
    if r.returncode != 0:
        print(r.stdout[-3000:])
    return r.returncode == 0


def check_labels(rows):
    """Every LaTeX label referenced by claims.py must exist in the .tex."""
    tex = open(os.path.join(HERE, TEX), encoding="utf-8").read()
    labels = set(re.findall(r"\\label\{([^}]+)\}", tex))
    refs = set(re.findall(r"\\(?:eq|c|page)?ref\{([^}]+)\}", tex))
    missing_refs = sorted(refs - labels)
    missing_claim_labels = sorted({r["label"] for r in rows if r["label"]} - labels)
    ok = not missing_refs and not missing_claim_labels
    if missing_refs:
        print("  ! refs without label: " + ", ".join(missing_refs))
    if missing_claim_labels:
        print("  ! claim labels absent from the .tex: " + ", ".join(missing_claim_labels))
    print(f"labels: {len(labels)} defined, {len(refs)} referenced, "
          f"{sum(1 for r in rows if r['label'])} claim rows linked")
    return ok


def compile_tex():
    for i in (1, 2):
        r = run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", TEX])
        if r.returncode != 0:
            log = os.path.join(HERE, "paper_candidates.log")
            err = ""
            if os.path.exists(log):
                txt = open(log, encoding="utf-8", errors="replace").read()
                err = "\n".join(ln for ln in txt.splitlines() if ln.startswith("!"))[:2000]
            print(f"pdflatex pass {i} FAILED\n{err}")
            return False
    log = open(os.path.join(HERE, "paper_candidates.log"), encoding="utf-8", errors="replace").read()
    bad = [ln for ln in log.splitlines()
           if "Undefined control sequence" in ln or "There were undefined references" in ln]
    if bad:
        print("LaTeX problems: " + " | ".join(bad[:5]))
        return False
    if not os.path.exists(os.path.join(HERE, PDF)):
        print("no PDF produced")
        return False
    pages = "?"
    r = run(["pdfinfo", PDF])
    for ln in r.stdout.splitlines():
        if ln.startswith("Pages:"):
            pages = ln.split()[-1]
    over = sum(1 for ln in log.splitlines() if ln.startswith("Overfull"))
    print(f"pdflatex: ok, {pages} pages, {over} overfull boxes")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-checks", action="store_true")
    ap.add_argument("--tex-only", action="store_true")
    args = ap.parse_args()

    ok = True
    rows = write_ledger()
    ok &= check_labels(rows)
    if not args.tex_only:
        ok &= build_figure()
        if not args.no_checks:
            ok &= run_checks()
    ok &= compile_tex()
    print("BUILD " + ("OK" if ok else "FAILED"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
