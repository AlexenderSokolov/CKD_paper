# P5 independent implementation and numerical review

**Date:** 2026-12-12. **Reviewer:** independent numerical-review agent; not the code author.

## Verdict and scope

**The successful frozen 2D pilot passes the core mathematical-implementation review.** I found no wrong dynamics, causal leakage, source-update error, HS coefficient formula error, or mispartition of the measured endpoint preparation and arithmetic errors. The observed numerical output is useful empirical evidence for this fixed system and panel.

**Final scoped acceptance: PASS after the focused N1/N2 corrections below. No unresolved blocking defect remains in the reviewed fixed pilot.** The failure-retention issue did not invalidate the successful records, all of which were finite. It is now corrected for ordinary raised failures in the fresh output directories used here, and current smoke evidence has been verified. N3–N5 remain explicit limitations on the breadth and interpretation of the evidence.

This review covers the frozen configuration, four implementation modules, two unittest modules, supplied red/green logs, completed smoke/pilot outputs, the P5 brief and model specification, and the P4 formulas used by the runner. It does **not** certify an exp implementation, prove the P1–P4 mathematical results, establish a confidence interval for floating-point error, or extend the implementation beyond the deliberately fixed 2D system. I did not edit production code, rerun the main pilot, or publish anything. I independently reran the existing 12 tests and made one targeted same-data shallow-reference check within the approved panel.

## Findings requiring correction or careful interpretation

### N1 — failure records are lost on fail-fast paths (initial blocker; closed)

**Location in the initially reviewed runner:** `scripts/run_pilot.py:48–52, 87–111, 133–135, 152–154, 202–207` (SHA256 `65e5236eb7abd975cd4e90fc4e5b5235f2e19ffda3fdc73c24439bda7d0e3b81`).

`run_statistics` raises for a nonfinite prediction before appending the trajectory summary or hash; its summaries are written only after all cases complete. `run_precision` similarly raises for reference instability or stabilization mismatch before writing its accumulated endpoint, layer, and reference tables. Consequently a failed case has no durable structured record identifying its seed, amplitude, horizon, precision, layer, and failure. Prior successful in-memory rows may also be absent. The P5 brief explicitly requires retaining overflow and failed samples and reporting actual usable counts. Reporting the intended replicate count alone is insufficient on those paths.

**Precise correction:** write a structured per-case status/failure record before propagating an exception, flush completed tables on failure or in `finally`, and distinguish requested, successful, and failed cases in summaries. One forced-failure test should verify retained failure identity and previously completed records. Continuing after failure is optional; a safely recorded fail-fast policy is sufficient. The current successful pilot need not be rerun solely for this control-path correction.

### N2 — smoke output initially belonged to the previous bound schema (evidence issue; closed)

The original `results/smoke/precision_endpoints.csv` used `conditional_endpoint_bound_normal_arithmetic` and omitted the additive-underflow radius, whereas the reviewed current runner uses `conditional_endpoint_bound` and `absolute_arithmetic_radius`. The former CSV SHA256 was `51493af6219e1fe49d51eb9fd0cc47710683dab69642b58b88d63e106a2f9511`. The successful pilot uses the current schema. The author reports preserving the original under `results/smoke_initial` and refreshing `results/smoke`; the review should refer to the refreshed evidence rather than silently treating the original smoke run as a test of the current runner.

### N3 — refinement coverage is stronger for fixed points than for shallow layers (nonblocking limitation)

At the initially reviewed `run_pilot.py:130–137, 150–154`, the ideal and cached **fixed points** are independently computed at 80 and 160 decimal digits. That check at maximum H covers their causal shorter prefixes. In contrast, the nonstable ideal/cached layer values at lines 143 and 193 use only 80 digits. Fixed-point refinement does not by itself establish shallow-layer refinement, especially because synchronous transients here reach about `1.12e17`.

I checked the largest observed transient case, `seed=0, b=0.05, H=128, L=63`, independently with newly prepared ideal 80/160-digit kernels and with identical cached fp64 weights/labels at both precisions. Maximum coordinate discrepancies over the full layer output were:

| Comparison | Maximum absolute 80/160 discrepancy |
| --- | ---: |
| Ideal shallow layer | `4.81192629124251e-67` |
| Cached-fp64 shallow layer | `1.604641382874384e-67` |

This targeted check found no actual shallow-reference accuracy defect. It covers **one ideal case and one cached-fp64 case**, not all shallow cases or cached fp32 cases. Record that scope accurately; do not label the entire shallow panel as independently refined. Full shallow-panel refinement is optional for this diagnostic pilot if the limitation remains explicit.

### N4 — the endpoint bound is a conditional empirical evaluation, not a numerical certificate

At the initially reviewed `run_pilot.py:144–189`, the formula matches FH-C4.2/FH-C5.3–4: `u=eps/2`, `gamma=(H+1)u/(1−(H+1)u)`, `h_pre=sqrt(H(H−1)/2) rho`, the corresponding `h_op`, the noisy residual radius, label-storage radius, and the gradual-underflow term are correctly assembled for the fixed output dimension two. Half of the smallest subnormal is formed in multiprecision before the additive radius is evaluated.

However, `rho` is measured against an approximate mp reference; kappa, norm budgets, and the final bound are evaluated without outward rounding. The basic-arithmetic rounding/underflow assumptions are stated rather than independently certified, and exp has no certified error contract. The runner's conditional terminology and its `reference_certification` note are therefore appropriate. No result should be described as a proved hardware error bound or a rigorous interval enclosure. The finite-intermediate flags and recorded peaks are observations for these runs, not an a priori exponent-range proof.

### N5 — metric names must retain their actual meaning (reporting conditions)

- `mean_normalized_clean_sq` is `N_H/H`, not the cumulative `N_H`. Multiply by H when comparing it with the strict-past cumulative budget.
- `mean_zero_predictor_sq` is the zero predictor's **clean-signal** error `mean ||mu_t||^2`; it is not its observed-label error.
- `final_hs_error_sq` is the evaluator's coefficient reconstruction after H updates. The Hth label enters that diagnostic update, not the Hth prediction. Small values in this fixed experiment do not establish a general operator-recovery theorem.
- The statistical panel uses fp64 predictions and diagnostics on exactly generated rational states. Its HS expression is an independent exact **mathematical formula evaluated in floating point**, not exact arithmetic or an interval calculation.
- The summary uses trajectory-level standard errors, correctly preserving dependence across time and paired parameter cells. It does not itself output confidence intervals. A smoke cell has one trajectory; the initial runner reports SE zero there, which should be read as a diagnostic placeholder rather than an estimated zero uncertainty. Blank/NaN is preferable for singleton SEs.

## Checks that passed

| Contract | Review result and evidence |
| --- | --- |
| Exact rational process feedback | `process_fixture.py:7–35` sets the prescribed rational Q, tau, A1 and G, and uses the previously perturbed states at every AR(2) step. Independent Fraction calculations verified `C^T G C=G` and `trace(B G^{-1} B^T)=8/3` exactly. All query and endpoint energies for the b=0, H=128 trajectory equal one exactly. |
| Correct innovation law and nested horizons | Each PCG64 time row supplies a coordinate and independent sign bit. Amplitude multiplication uses Fraction. The 128 saved length-128 streams match regenerated streams exactly. Shorter horizons use prefixes; amplitudes and precision modes reuse the same symbols. |
| T queries, T−1 labels | `ckd_reference.py:6–13, 36–52` rejects other label counts. Predictions use only strictly earlier residuals, even when a batch includes future states and labels. B, Q and innovations are not predictor arguments. The current-label/future-prefix behavioral tests pass; the one-query output is exact zero. |
| Actual source weights | `prepare_weights` computes `q_ts=exp(z_t^T G z_s−z_s^T G z_s)` and forces the diagonal to exactly one. Its fixed per-coordinate multiplication/addition order matches the declared preparation graph. The source implementation needs no row denominator. |
| Correct overwrite graph | `layers_prepared` computes the residual from a complete old snapshot, writes into a new zero buffer, and accumulates source indices in increasing order. The forward recurrence uses the same arithmetic order for each destination. All observed full-depth outputs match the forward outputs element for element. |
| Source/row boundary | The two-row test checks identical fixed points and distinct finite-layer behavior. The production pilot implements source; it does not claim row terminates at T−1. |
| Independent HS reconstruction | With `alpha_s=r_s/sqrt(kappa_s)` and `Gamma_st=exp(−||z_s−z_t||_G^2/2)`, `metrics.py:19–28` directly evaluates `a0−2 sum_s <r_s,mu_s>/kappa_s + sum_st <alpha_s,alpha_t> Gamma_st`. It does not define the HS error by telescoping the energy identity being tested. |
| Strict-past budgets | Cumulative slack uses innovations only through H−1. The suffix physical bound weights injection s by the maximum kappa over later query slots. Both match the declared formulas; the final innovation is excluded from the prediction budget. |
| Same-data precision partition | Exact rational state/label data generate the ideal kernel reference. Actual cached fp32/fp64 weights and labels are passed unchanged to the mp cached recurrence. Thus preparation includes field, score, exp and conversion errors, while arithmetic compares actual recurrence to that cached-data reference. No low-precision physical generator is substituted. |
| Replication and aggregation | Each of the nine statistical cells has 128 trajectory records. Standard errors are calculated from the 128 trajectory-level metrics, not from individual time points. Independent recomputation agrees with the stored means/SEs up to rounding. |
| Test evidence | The supplied red logs fail because implementations or the runner were absent; the supplied green log has 12 passes. Independent rerun of `python -m unittest discover -s research_materials/process_noise_finite_horizon/2026-12-12/tests -v` also passed all 12 tests in 0.051 s. |

## Completed-pilot audit

I read the completed main pilot after it finished; I did not rerun it. It contains 1,152 trajectory/horizon rows, 49,152 per-timestep rows, 36 precision endpoints, 144 layer records, and six maximum-horizon reference records. All six reference trajectory hashes match their statistical counterparts. All endpoint/layer finite flags are true and no stable-depth mismatch is recorded.

| Quantity | Observed value |
| --- | ---: |
| Maximum independent HS energy identity defect | `7.446029470087323e-16` |
| Maximum observed-error identity defect | `4.996003610813204e-16` |
| Minimum strict-past slack | `0.18977719342392962` |
| Maximum ideal fixed-point 80/160 coordinate discrepancy | `1.9716235041753796e-80` |
| Maximum cached fixed-point 80/160 discrepancy | `1.5734103082239082e-80` |
| Maximum fp32 endpoint total numerical error | `5.962332341823398e-7` |
| Maximum fp64 endpoint total numerical error | `7.846815708577509e-16` |
| Maximum fp32 measured error / conditional bound | `0.0030130610006764585` |
| Maximum fp64 measured error / conditional bound | `0.005677019215215315` |
| Maximum fp32 synchronous partial sum | `1.120997115774894e17` |
| Maximum fp64 synchronous partial sum | `1.1209973889960325e17` |

The shallow H=128, L=63 errors are very large even though full depth stabilizes. For seed 0, b=0.05, the ideal shallow endpoint depth error is about `3.725e13`. This is compatible with the theorem's finite termination and should not be mistaken for monotone layer convergence. The observed large transients make it especially important to keep endpoint precision claims separate from shallow-layer accuracy and range observations.

## Reviewed-file hashes

Paths below are relative to `research_materials/process_noise_finite_horizon/2026-12-12/` unless prefixed with the repository-root marker `repo:`. These identify the initial reviewed snapshot; focused correction hashes belong in the closure section.

| File | SHA256 |
| --- | --- |
| `repo:briefs/P5.md` | `ee8a0df952ec56a87442e859aa674cf847879c581d66adca8343ea685c64f785` |
| `repo:docs/superpowers/specs/2026-12-12-ckd-finite-horizon-process-noise.md` | `2108f4ba926ef39dfe9e4666b605bc5e69a83b8b541557f7e15a0ba8439ccee7` |
| `configs/pilot.json` | `f78597975aefa909d2da13f3b7da2b3b2de994d33d38b0f12488d2f3bb46e56a` |
| `scripts/ckd_reference.py` | `91a8f9360684205f4bcfcbcf295e6498736f27d9c36c614a4eece66707d23b40` |
| `scripts/metrics.py` | `dba3affc9ab34b0497a508131c50549f8b88f2970449a397a553bd0eee00a416` |
| `scripts/process_fixture.py` | `382dbe39f8b0e0dc6dfb920e23ae6dc600d0e6c907c73f313cfd9e7683df7f3e` |
| `scripts/run_pilot.py` | `65e5236eb7abd975cd4e90fc4e5b5235f2e19ffda3fdc73c24439bda7d0e3b81` |
| `tests/test_contracts.py` | `35794b02878df264c96a64068aafe1733e9326ecc516fdca4d635ac85d8c565a` |
| `tests/test_runner.py` | `1451c171913d93085e840004d73e2e6b6ef2b81dd8bd716e6a1b462779840495` |
| `04_PRECISION_BRIDGE.md` | `fdb8aa09be217644130b7123f239efb78eb0f31ee94ba03fda40c80d993c79ce` |
| `reviews/numerical_review_package.diff` | `1cffa886d58b7fc57022e19d89cd3a28dac14dec0fc500ea5c4382a62b5383e5` |
| `results/tests_red.log` | `c995dd568933dbea15fd464dc2680e8191aa75c1654889c1b80abbbff9ec42d4` |
| `results/runner_red.log` | `ddaaca29b81ba7776eb0c7abc642261feef4f50f469d148a700e9a7600eefc77` |
| `results/tests_green.log` | `203f6e95397a095fd2b819d2e48c93d5fa42c5bedebb518844c0b9f6eba12ce4` |
| `results/smoke_run.log` (original) | `9948ff4b52d3ad49269b192ec2f489759a4c9f5bc9d5341f21c79b071510d6de` |
| `results/pilot/innovation_streams.json` | `b26f08510a5dde05f960d65580975f3f7d97e28d73a1287c9d86092b45e9ab42` |
| `results/pilot/trajectory_hashes.jsonl` | `0a9f299b340f3b9073025fa0401214c6ac2ef6c0a217e282b8725840185aa5ef` |
| `results/pilot/per_timestep.csv.gz` | `3132b3a3d36bdb36dd9c3d7fba05795673313481b60d8636660c46165f2fe83c` |
| `results/pilot/statistics.csv` | `80bc8e0b493fb6294f46d3092bae461e96db501a4387eff48e1a8402b65c9104` |
| `results/pilot/statistics_summary.csv` | `98b0ad8029ea4ac59c7a28e1c4ac4be8a383adb9925aafbbb9560cda3c63a7ba` |
| `results/pilot/statistics_checks.json` | `70d59ae77fe70e2e07241a8e4449c3a374390943be7dda72575dcebb7cbaf6bb` |
| `results/pilot/reference_stability.csv` | `75ff44d20a1aed446a91571bf2f25e7e97a8fc0cecec67f81d63b705a5df13fb` |
| `results/pilot/precision_endpoints.csv` | `7af575449566b723422d7e6a945b8ae68f73a974f5f48dc1ac646c6f639ed73b` |
| `results/pilot/precision_layers.csv` | `6b14fda2635266dbea1885de4b539826e851c0574417754dc2d81af60b603ece` |

## Focused closure and final acceptance

I reviewed `reviews/P5_failure_retention_fix.diff` and the resulting runner/tests, then independently reran the full suite: **14 tests passed in 0.051 s**. The two added tests fail against the old runner and now demonstrate that a forced second-trajectory exception retains the first trajectory and the failing case, and a forced L=1 exception retains its endpoint, completed L=0 layer, reference table, and failing precision/layer identity. `_EvidenceCheckpoint` writes the error before re-raising and flushes accumulated successful tables/hash records. Normal finite and nonfinite precision statuses are recorded. **N1 is closed for the scoped runs.** A failed statistical case does not lead to a completed statistical aggregate, and `main` does not create a new completion marker after a propagated exception; a later precision failure may appropriately retain a previously completed statistics phase.

The fresh `results/smoke_final` output has both `absolute_arithmetic_radius` and `conditional_endpoint_bound`, the current conditional-bound note, successful endpoint/layer statuses, and a completed marker. Its additive radii are `2.286630332096722e-44` for fp32 and approximately `8e-323` for fp64. The original smoke remains preserved under `results/smoke_initial`. **N2 is closed.**

The correction changes evidence retention and its tests; the process, CKD, and metric module hashes are unchanged. Inspection of the runner diff found no change to the successful arithmetic formulas, layer selections, or statistical aggregation. Therefore the completed successful main pilot remains applicable without rerunning it. Its original code hash and raw-output hashes above remain part of the provenance; the fresh smoke tests the final runner.

Two nonblocking runner details are left explicit. Output directories should be fresh, as in the reviewed runs: status records append and an old completion file is not removed on a failed rerun into the same directory. Also an exception while constructing an **ideal** shallow layer is logged with `dtype=reference` and `L=null`; setting the audit context's L immediately before that ideal-layer call would retain the exact failing layer too. Neither issue affected the saved pilot or either forced-failure test.

| Focused closure artifact | SHA256 |
| --- | --- |
| `scripts/run_pilot.py` (final reviewed) | `0ded290cf9dac86a5c6eae303c33abd5834a671ee8110ab3964ad386f6b8b329` |
| `tests/test_runner.py` (final reviewed) | `76cb6df65b68b57902069eb4919aee43db95c9fd96c0628f8dcedde14d267995` |
| `reviews/P5_failure_retention_fix.diff` | `fbb8529969fa7e8215449abda125978e1cebd76dd7075677313c2346ea85f274` |
| `results/failure_retention_red.log` | `f9c0c1b7079325c11542492f2a4dcd0aada09c7a8a99404e1c67560f76b9e4b3` |
| `results/tests_final_green.log` | `893e84578ce54b67e402475941e283dd741d42ff999d8dc7866f7882eb46aa59` |
| `results/smoke_final/case_status.jsonl` | `b654f6c2edbb65bfed0ff6dc4aa6b22a4a95ac069804193e8579bbb10d6de577` |
| `results/smoke_final/precision_endpoints.csv` | `21a899ca04bedfc72bcb8ac7464f2a9c2f5abb9d5ebb092e140239b2ece51e82` |
| `results/smoke_final/precision_layers.csv` | `d92226ab86a553e1ba26a68b9b4812605e1950cdaceae353bafd358e4f927a5b` |
| `results/smoke_final/reference_stability.csv` | `f2b2d66ed9d08b08c27e92f01b5e35bdf506cc4d0ac653a38158891e3e01ce44` |
| `results/smoke_final/run_completion.json` | `a1b951ba578caf25ec6ae423c779a52716d6c3b29ec07160690a0405414e0779` |

**Final conclusion:** the fixed-pilot numerical/causal implementation and its completed empirical evidence are accepted, with the stated precision-certification, shallow-reference coverage, metric-interpretation, and output-directory limits. The source equations and successful pilot arithmetic require no correction based on this review.
