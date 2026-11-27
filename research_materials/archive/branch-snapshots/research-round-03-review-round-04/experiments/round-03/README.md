# Round 03 experiment sources — editable private copy

The six files here are exact Git-blob matches to the local DeepSeek Round 03 results archive and were independently tested on 2026-11-25. **These are research artifacts, not proof of trained-model performance.**

- `reproduce_fig1.py`: regenerated author-paper Figure 1 (raw/source/invariant metric, 400 positions) and matched **all 6 numeric columns × 400 rows bitwise** against the author's archived CSV in the review environment.
- `reproduce_table1.py`: reconstructs Appendix Table 1 from the written protocol, not the missing original generator; floating-point values agree to approximate numerical precision, **not** bitwise.
- `matched_affine_counterexample.py`: exact rational certificate of a same-affine-kernel six-period failure (raw ±4/5) and source-repair check.
- `finite_depth_grid.py`: separates finite-depth error, fixed-point one-step prediction, and operator error; the A5 exact combinatorial probe is **only** a no-exact-fixed-point finite-depth boundary.
- `PROTOCOL.md`, `RESULTS.md`: methods, commands, tables and scope limitations.

Raw unchanged archive: `research/round-03/raw/CKD_R03_RESULTS_as_uploaded.zip`, SHA-256 `5c472f07dcf5de1f0247435829f90301c9d6b61f0373d1a24f85fbb243ad508e`. The text files in this directory were individually checked against the corresponding Git blob hashes from the source archive.

## Example reproduction

From this directory, with NumPy, SymPy and Matplotlib installed:

```bash
python reproduce_fig1.py --outdir outputs --reference ../../paper/data/normalization.csv
python reproduce_table1.py --outdir outputs --ensemble --reference ../../paper/data/geometry.csv
python matched_affine_counterexample.py --help
python finite_depth_grid.py --help
```

Use `--help` and `PROTOCOL.md` for complete options. Do not edit the original source-archive CSV in `paper/data/`.

The source paper's initial Figure 1 concerns fixed-point prediction, not necessarily the output of a fixed-depth model. Table 1's `10^{-16}`-scale discrepancies should be reported with exact environment and tolerance, not as universal bitwise reproducibility.
