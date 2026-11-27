#!/usr/bin/env bash
# Reproduce every T3 artefact.  No network, no third-party packages beyond numpy.
set -u
cd "$(dirname "$0")"
set -x
python -I counterexamples.py
python -I checks.py
set +x
echo "done: counterexamples.{log,json}, checks.log, results.json"
