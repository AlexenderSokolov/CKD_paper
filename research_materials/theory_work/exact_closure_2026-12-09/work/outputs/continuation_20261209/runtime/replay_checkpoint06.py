#!/usr/bin/env python3
"""Reproduce the finite certificates from a temporary copy of a clean checkout.

This script prints JSON. It never writes to the supplied checkout. External
math dependencies: SymPy for the symbolic checks; the structural gates use
only Python's standard library.
"""
from hashlib import sha256
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile


CONT = Path(__file__).resolve().parents[1]
WORK = CONT.parents[1]
PKG = WORK.parent
REPO = WORK.parents[3]


def sha(p):
    return sha256(p.read_bytes()).hexdigest()


def main():
    import sympy
    scripts = []
    for folder in ("Bpropagation_run06", "Bjoint_run06", "Bsource_run06"):
        scripts.extend(sorted((CONT / folder).glob("check_*_v01.py")))
    reviews = CONT / "reviews/checkpoint06"
    scripts.extend(sorted(reviews.glob("*_checker_v01.py")))
    scripts.append(reviews / "adv_review_checks_v01.py")
    output = []
    with tempfile.TemporaryDirectory(prefix="ckd06_replay_") as tmp:
        root = Path(tmp) / "repository"
        pkg = root / PKG.relative_to(REPO)
        shutil.copytree(PKG, pkg)
        shutil.copy2(REPO / "AGENTS.md", root / "AGENTS.md")
        tc = root / CONT.relative_to(REPO)
        # Before an author replay the corresponding frozen result is removed
        # only in the disposable copy. Thus a skipped write cannot pass.
        for script in scripts:
            rel = script.relative_to(CONT)
            dst = tc / rel
            if script.name == "adv_review_checks_v01.py":
                certs = [p for p in sorted(reviews.glob("adv_*_certificate_v01.json"))
                         if p.name != "adv_physical_schedule_certificate_v01.json"]
            elif script.name.endswith("_checker_v01.py"):
                certs = [script.with_name(script.name.replace("_checker_v01.py",
                                                               "_certificate_v01.json"))]
            elif script.name == "check_fixed_prefix_depth_v01.py":
                certs = [script.with_name("fixed_prefix_depth_certificate_v01.json")]
            else:
                certs = [script.with_name(script.name.removeprefix("check_").replace(
                    "_v01.py", "_checks_v01.json"))]
            for cert in certs:
                (tc / cert.relative_to(CONT)).unlink()
            result = subprocess.run([sys.executable, "-B", str(dst)], cwd=dst.parent,
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                    timeout=120)
            if result.returncode:
                raise RuntimeError(f"{rel}: {result.stderr.decode()[-1800:]}")
            checked = {}
            for cert in certs:
                new = tc / cert.relative_to(CONT)
                if new.read_bytes() != cert.read_bytes():
                    raise ValueError(f"Certificate bytes differ: {cert.name}")
                checked[str(cert.relative_to(CONT))] = sha(cert)
            output.append(dict(script=str(rel), script_sha256=sha(script),
                               returncode=result.returncode,
                               byte_identical_certificates=checked))
    print(json.dumps(dict(
        status="DETERMINISTIC_FINITE_REPLAY_PASS",
        python=platform.python_version(), sympy=sympy.__version__,
        scripts_replayed=len(output),
        certificates_recreated=sum(len(r["byte_identical_certificates"]) for r in output),
        checks=output,
        notice="Temporary copies only. Recreated certificate bytes confirm only the declared finite checks. The analytic proofs and independent reviews address infinite claims."),
        indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
