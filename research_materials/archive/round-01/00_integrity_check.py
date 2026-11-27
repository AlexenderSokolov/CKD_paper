#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""D5 integrity scan of the assembled results/ tree.

Read-only.  For every file under results/ it records: size, sha256, UTF-8
decodability, whether the last byte is a newline, and (for .json) whether
json.load succeeds.  For every .py it records the shebang and whether
`python -m py_compile` accepts it.  It also checks that every file the spec
requires is present, that no file is empty, and that the paper/ sources match
input_manifest.sha256.json.

Run:  python3 -I results/00_integrity_check.py <package_root>
Exit code 0 iff no hard failure (missing required file, unreadable file,
unparsable JSON, paper hash mismatch).
"""
from __future__ import annotations

import hashlib
import json
import os
import py_compile
import sys
import tempfile

REQUIRED = {
    "00_WORK_MAP.md": "D1",
    "00_SOURCE_AUDIT.csv": "D1",
    "00_audit_checks.py": "D1",
    "00_audit_checks.json": "D1",
    "ROUND_01_REPORT.md": "D5",
    "00_D5_EXEC_SUMMARY.md": "D5",
    "A_normalization/00_SUMMARY.md": "D2",
    "A_normalization/statement.md": "D2",
    "A_normalization/proof.md": "D2",
    "A_normalization/checks.py": "D2",
    "A_normalization/results.json": "D2",
    "A_normalization/limitations.md": "D2",
    "A_normalization/paper_candidate.md": "D2",
    "A_normalization/run.log": "D2",
    "B_operator_gap/summary.md": "D3",
    "B_operator_gap/statement.md": "D3",
    "B_operator_gap/proof.md": "D3",
    "B_operator_gap/verify_exact.py": "D3",
    "B_operator_gap/verify_numeric.py": "D3",
    "B_operator_gap/results.json": "D3",
    "B_operator_gap/limitations.md": "D3",
    "B_operator_gap/paper_candidate.md": "D3",
    "B_operator_gap/run_all.py": "D3",
    "B_operator_gap/README.md": "D3",
    "B_operator_gap/numeric_verify.log": "D3",
    "B_operator_gap/exact_verify.log": "D3",
    "C_shared_geometry/SUMMARY.md": "D4",
    "C_shared_geometry/statement.md": "D4",
    "C_shared_geometry/proof.md": "D4",
    "C_shared_geometry/check_blocks.py": "D4",
    "C_shared_geometry/results.json": "D4",
    "C_shared_geometry/limitations.md": "D4",
    "C_shared_geometry/paper_candidate.md": "D4",
    "C_shared_geometry/check_blocks.log": "D4",
    "C_shared_geometry/build_results.py": "D4",
}

# Key mathematical markers that must appear in each proof file (formula/label
# spot-checks; deliberately short substrings, LaTeX-agnostic).
MARKERS = {
    "A_normalization/proof.md": ["K(c\\odot r)=h", "h_t=\\kappa_tc_ty_t",
                                 "W_{t-1}\\phi_t", "\\tau_+=\\tau_-"],
    "B_operator_gap/proof.md": ["47/40", "364/(545√2)", "λ", "Δ_s"],
    "C_shared_geometry/proof.md": ["B_QG_\\tau^{-1}B_Q", "\\tau(A_2-I_d)", "1-\\tau^2"],
    "A_normalization/statement.md": ["P6", "P9", "refuted"],
    "B_operator_gap/statement.md": ["9/7", "0.4871488", "unverified"],
    "C_shared_geometry/statement.md": ["conditional", "refuted", "unverified"],
}


def sha(p: str) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    root = sys.argv[1]
    res = os.path.join(root, "results")
    out = {"package_root": root, "files": [], "required": {}, "markers": {},
           "paper": {}, "failures": []}

    for dirpath, _, names in os.walk(res):
        for n in sorted(names):
            p = os.path.join(dirpath, n)
            rel = os.path.relpath(p, res).replace(os.sep, "/")
            if rel == "00_integrity_check.json":   # written after the scan
                continue
            b = open(p, "rb").read()
            rec = {"path": rel, "bytes": len(b), "sha256": sha(p),
                   "empty": len(b) == 0, "ends_with_newline": b.endswith(b"\n")}
            try:
                text = b.decode("utf-8")
                rec["utf8"] = True
            except UnicodeDecodeError as e:
                text = ""
                rec["utf8"] = False
                rec["decode_error"] = str(e)
                out["failures"].append(f"UTF8: {rel}")
            if rel.endswith(".json"):
                try:
                    json.loads(text)
                    rec["json_ok"] = True
                except Exception as e:  # noqa: BLE001
                    rec["json_ok"] = False
                    rec["json_error"] = str(e)
                    out["failures"].append(f"JSON: {rel}: {e}")
            if rel.endswith(".py"):
                rec["shebang"] = text.splitlines()[0] if text else ""
                try:
                    with tempfile.TemporaryDirectory() as td:
                        py_compile.compile(p, cfile=os.path.join(td, "x.pyc"),
                                           doraise=True)
                    rec["py_compile"] = True
                except py_compile.PyCompileError as e:
                    rec["py_compile"] = False
                    rec["py_error"] = str(e)
                    out["failures"].append(f"PYC: {rel}")
            out["files"].append(rec)

    for rel, src in REQUIRED.items():
        ok = os.path.isfile(os.path.join(res, rel))
        out["required"][rel] = {"present": ok, "deliverable": src}
        if not ok:
            out["failures"].append(f"MISSING: {rel}")

    for rel, marks in MARKERS.items():
        p = os.path.join(res, rel)
        text = open(p, encoding="utf-8").read() if os.path.isfile(p) else ""
        out["markers"][rel] = {m: (m in text) for m in marks}
        for m, ok in out["markers"][rel].items():
            if not ok:
                out["failures"].append(f"MARKER: {rel}: {m}")

    man = json.load(open(os.path.join(root, "input_manifest.sha256.json"),
                        encoding="utf-8"))["sha256"]
    for rel, exp in man.items():
        if not rel.startswith("paper/"):
            continue
        p = os.path.join(root, rel)
        act = sha(p) if os.path.isfile(p) else None
        out["paper"][rel] = {"sha256": act, "manifest": exp,
                             "match": act == exp}
        if act != exp:
            out["failures"].append(f"PAPER: {rel}")
    out["paper_unmodified"] = all(v["match"] for v in out["paper"].values())
    out["n_files"] = len(out["files"])   # excludes this script's own JSON
    out["excludes_self"] = True
    out["total_bytes"] = sum(f["bytes"] for f in out["files"])
    out["ok"] = not out["failures"]
    with open(os.path.join(res, "00_integrity_check.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(json.dumps({k: out[k] for k in
                      ("n_files", "total_bytes", "paper_unmodified", "ok",
                       "failures")}, ensure_ascii=False, indent=2))
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
