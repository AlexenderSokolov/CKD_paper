#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
python -I -B check_exact.py
