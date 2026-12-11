#!/usr/bin/env bash
set -euo pipefail
python -B "$(dirname -- "$0")/check_q1_fourier.py"
