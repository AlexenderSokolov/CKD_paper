#!/usr/bin/env bash
set -euo pipefail
python -B "$(dirname -- "$0")/check_cosine_dual.py"
