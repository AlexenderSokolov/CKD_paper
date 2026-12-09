#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."
python -B experiments/ckd_exact_closure_20261207/a_l2_a1_box_distance.py
