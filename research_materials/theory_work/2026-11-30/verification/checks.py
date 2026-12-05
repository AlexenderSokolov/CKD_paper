"""Run and validate the five CKD proof checks from the result directory."""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import importlib
import json
from pathlib import Path
import platform

import mpmath
import numpy

MODULES = tuple(f"check_t{index}" for index in range(1, 6))
FIELDS = {
    "case_id", "claim_ids", "input_definition", "precision", "reference",
    "observed_residual", "acceptance_rule", "outcome", "reproduction_command",
}


def run_suite(name):
    return importlib.import_module(name).run()


def main():
    with ProcessPoolExecutor(max_workers=len(MODULES)) as pool:
        cases = [case for suite in pool.map(run_suite, MODULES) for case in suite]

    identifiers = set()
    for case in cases:
        missing = FIELDS - case.keys()
        if missing:
            raise ValueError(f"Verification case has missing fields: {missing}")
        identifier = case["case_id"]
        if identifier in identifiers:
            raise ValueError(f"Duplicate verification case: {identifier}")
        identifiers.add(identifier)
        if case["outcome"] not in {"pass", "fail"}:
            raise ValueError(f"Invalid outcome in {identifier}: {case['outcome']}")

    passed = sum(case["outcome"] == "pass" for case in cases)
    result = {
        "execution": "python verification/checks.py",
        "versions": {
            "python": platform.python_version(),
            "numpy": numpy.__version__,
            "mpmath": mpmath.__version__,
        },
        "passed": passed,
        "total": len(cases),
        "cases": cases,
    }
    output = Path(__file__).with_name("results.json")
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print(f"{passed}/{len(cases)} verification cases passed")
    if passed != len(cases):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
