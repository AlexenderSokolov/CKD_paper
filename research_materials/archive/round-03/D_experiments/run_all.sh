#!/usr/bin/env bash
# Reproduce every D_experiments artefact.  Fixed seeds; writes only outputs/.
set -u
cd "$(dirname "$0")"

status=0
for cmd in \
  "python -I reproduce_fig1.py --outdir outputs" \
  "python -I reproduce_table1.py --outdir outputs --ensemble" \
  "python -I matched_affine_counterexample.py --outdir outputs" \
  "python -I finite_depth_grid.py --outdir outputs"
do
  echo "=== $cmd"
  $cmd || status=1
  echo
done

echo "=== outputs"
find outputs -maxdepth 2 -type f | sort

exit $status
