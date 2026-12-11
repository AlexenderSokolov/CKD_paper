#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
exec python -I -B check_large_root.py
