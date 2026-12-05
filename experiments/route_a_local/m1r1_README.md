# CKD periodic target and frozen recovery experiments

The public reference is AlexenderSokolov/two-lag-ckd-experiments at dc72523e19b0a85f292e5c43cf2267b76b0d5bd8. The local Fig12 runner, its source test, upstream summary, and a fresh execution live in runs/route_a/m1r1_archive. The rerun used T=400 and block size 6. The largest absolute difference across the two cases and all archived numerical fields was 8.89e-16.

## Reproduction

Run at the ICML-transformer project root using PowerShell.

```powershell
$py = "$env:USERPROFILE\.conda\envs\ai_research_torch28_py311\python.exe"
& $py experiments/route_a_local/m1r1_run.py m1
& $py experiments/route_a_local/m1r1_run.py r1
& $py experiments/route_a_local/m1r1_analyze.py
& $py experiments/route_a_local/m1r1_verify.py
```

The runner sets four thread-count variables to one before loading NumPy. Its two manifests identify the active libraries, BLAS thread pool, runtime, code, and inputs by digest. Both jobs verify the source batch against runs/route_a/batch_002/manifest.json. The archived earlier batch supplies the original periodic states, raw/source explicit-feature predictions, trajectories, and previous snapshot estimates. Wall-clock times depend on machine load. The final verifier records hashes of the delivered arrays, tables, figures and scripts.

## M1

The 358 trajectories comprise two integer orbits, 64 energy-normalized starts, the 288-point matched-phase grid and four directed six-period anchors. On the integer anchors all four branches run with the positive affine and exponential kernels. The signed linear and unscaled affine kernels have raw and source branches. The energy-normalized starts have both positive kernels and the full grid uses the affine kernel with denominator 64. All row branches were tested using explicitly row-scaled triangular systems at the first 32 positions. Strictly positive causal row sums were checked over each full path. Raw and row(raw) then reference one shared online residual array, as do the source variants.

The results include 1,704 case/kernel/branch records. The online kernel expansion aggregates previously revealed residual coefficients per phase, predicts, then incorporates the new residual. Prior explicit-feature predictions and independent short triangular predictions agree with it. The largest short-prefix discrepancy across branches was 1.14e-14. The 288 grid cases were all recomputed with 90-decimal arithmetic using the stored binary phase draws and a null basis solved from the first three independent feature rows. Four raw cases triggered singular-value warnings. The largest coordinate difference between FP64 and multiprecision raw phase limits was 7.41e-15.

Raw targets were numerically compatible in all 96 three- and four-period grid cases. All 192 cases with periods 5, 6, 8 or 12 were incompatible for their sampled phases. All 288 source targets were compatible. For the 128 matched nonzero amplitude doublings, the target-mismatch ratio was 8 to output precision. The maximum absolute difference between the cycle-256 raw residual and its limiting value was 0.3173 in the grid, attained at period 12 and amplitude 0.5. The six-period integer exponential kernel had a zero limiting residual and a measured raw residual of up to 8.68e-5 at cycle 256. The finite-cycle values must remain separate from the limit in reporting.

The baseline table gives cycle-specific NMSE and original-unit RMSE for zero, persistence, past-label mean, causal phase lookup and causal least squares. The latter two reproduce future labels from the second cycle and after two revealed labels, respectively, within FP64 tolerance. A grid baseline is computed on the same repeated observations irrespective of CKD branch. The source label at a new time is hidden until after prediction. The six-period directed controls use denominator 64, while the two integer anchors use denominator 16 for the positive affine kernel. See runs/route_a/verify_002 for the prior 80-decimal harmonic check and long directed-anchor traces.

## R1

The 20 decaying points include the archived degenerating example. Adding the persistent trajectory and the constant rank-one control yields 22 distinct trajectories. Each has 399 labeled updates, nine freeze times, and 394 complete six-step windows. Forecasting position t uses the preceding estimator. Freeze N uses labels 1 through N. The extension stores the first unseen next state. Circle means use exactly 64 unit directions and preserve special-axis and diagonal aliases. Additional equal query vectors share one row, and all methods receive the same frozen queries.

The 3,872 case/prefix/method records cover single-pass, oracle, zero, minimum-norm OLS, RLS and matched batch ridge at two ridge strengths, chronological and deterministically shuffled replay from zero, and equal-extra-update interventions on the early pair, late pair and uniformly sampled history. The frozen error has both full-space and prefix-subspace evaluations. The original historical whole-trajectory subspace is kept separately. The 396 RLS/ridge comparisons had a maximum coordinate difference of 1.97e-12. The maximum budget-ledger discrepancy was 6.22e-15.

At N=399 the 20 decaying trajectories had single-pass operator errors from 0.12146 to 2.01045 and a maximum natural continuation error of 4.78e-11. The largest OLS operator error was 5.99e-13. Finite-step 90-digit product predictions matched observed operator errors within 1.78e-15 across the nine snapshots and 20 points. The table reports the product through step 2048 and an analytical bound on the remaining logarithmic contraction. Exact decimal trajectory parameters define this independent reference.

The archived decaying example has operator error 0.487149. After 32 extra updates from the same snapshot, alternating the first pair gives 0.022693, blocked visits to the same pair give 0.390121, and alternating the final pair gives 0.487149. The two early branches have identical multiplicities and the same final visited direction. With FP64 states the first exactly collinear adjacent pair ends at N=27. In the exact recurrence the angle for the final pair at N=399 is approximately 7.692e-279 radians. On the constant control the OLS error on the identifiable line is 1.73e-15 and the error on its orthogonal complement is 0.98995.

## Output layout

Everything below is relative to runs/route_a/m1r1_full.

| File | Contents |
| --- | --- |
| summary.json, verification.json | Measured effect sizes, numerical checks and SHA-256 digests |
| m1_records.json | Kernel and branch diagnostics, rank cutoffs, signed-array keys, warnings, compatibility and numeric checks |
| m1_arrays.npz | Periodic input coordinates, labels, pair distances, per-cycle signed residuals, limiting residuals and baseline predictions |
| m1_finite.npz, m1_precision.json | Finite-layer predictions and independent multiprecision grid references |
| r1_records.json, r1_audit.json | Freeze-specific estimators, coefficient estimates, empirical errors, costs, replay history, finite precision and 90-digit product checks |
| r1_arrays.npz | Full online trajectories, sliding windows, historical-subspace measurements, unique frozen queries, labels, predictions, and randomized visit orders |
| tables/ | 18-cell grid summary, cubic-ratio checks, directed cases, selected signed cycles, causal baselines, recovery anchors and the 20-by-9 decay table |
| figures/ | Nine figures in PNG and PDF, covering integer anchors, finite depth, the grid, initialization, frozen recovery, windows, decay parameters and replay |

R1 prefix and sliding-window product matrices multiply projections in chronological order on the right. Raw window Gram eigenvalues can be slightly negative within FP64 rounding. The historical runner clips its reported window minimum to zero. R1 shuffle uses PCG64 with SeedSequence([12085, sorted_case_index, N]) and the descriptive uniform arm uses [12086, sorted_case_index, N]. The same saved uniform draw is truncated to each budget. R1 replay seconds describe literal update loops under current machine load. The k-update intervention timing also includes its projection-product diagnostic. Descriptive timing comparisons do not estimate hardware-independent throughput.
