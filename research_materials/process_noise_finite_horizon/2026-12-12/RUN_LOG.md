# SDD ledger — plan: docs/superpowers/plans/2026-12-12-ckd-finite-horizon-process-noise.md

## Execution scope
User authorized execution on 2026-12-12; focus is the transformation of noiseless theorems under finite-horizon process innovations.
P0 ongoing. P1/P2/P4 proof authors work in disjoint files. P3 depends on P1/P2. Root owns the numerical runner and integration.

## Rulings
- Ruling: Source is available as connector-backed snapshots, with no local git checkout. Use this isolated local research repository and its research branch; it is not represented as a full CKD_paper checkout.
- Ruling: GitHub currently reports CKD_paper visibility=public; preserve prior unpublished-research confidentiality by delivering new work privately through current research notes and files. No public push this turn.
- Ruling: User approved the scoped pilot after the old AGENTS no-new-experiment phase. Run only the approved finite-horizon tests and pilot, tied to P1–P4.
- Ruling: pytest is unavailable. Use Python unittest with the same meaningful contract/identity assertions; no dependency installation is required.
- Ruling: Proof work is delegated in parallel in disjoint files, as expressly specified in this research plan. Root is sole code integrator. Numerical tests validate implementations and examples, while full arguments and independent reviews establish theorem claims.

## Pre-flight interfaces
- P1 -> P3/P4: query radius vs endpoint radius and actual kappa scales; keep H−1 vs H.
- P2 -> P3/P4: pre-update errors, strict-past budget, observed-label residual radius.
- P4 -> P5: static prepared coefficients, strict-past overwrite, distinct preparation/arithmetic errors.
- P0 -> P5: predictor receives states and past labels only; all outputs must mask future states as well as future labels.
- All tasks: model spec governs notation and assumptions; no iid closure on natural trajectories.

P1 author complete: af4e7451..2a0a6dc5; full proofs FH-S1–S7. Independent review pending.

P0 complete: frozen source head, isolated research branch, exact model interfaces and installed runtime recorded.
P1 complete: independent review PASS, reviewed proof SHA256 4eebf51bc44999098d23ada20f27d8bce9d1311d502dda2389acf501392fd2a2.
P5 code gate: 11 contract tests RED on missing implementation; 11 GREEN after core implementation. Runner test RED then full 12-test suite GREEN. Smoke computation completed; exact rational trajectories and 80/160-decimal reference convergence checked.
Ruling: Run the frozen diagnostic pilot while independent proof/code reviews finish; mathematical acceptance and final reporting remain gated on those reviews. Pilot measurements are independent numerical evidence, not proof.

P4 author complete: ed19fdfa..07eef70b; FH-C1–C11 full proofs. Independent review pending.

P2/P3 complete: commit 45146d0; independent review PASS for FH-L1–L7 and FH-R1–R7. Status-only edits were separately accepted against final proof hashes.
P4 complete: independent review required explicit d0=0 for C9.3; corrected and accepted. Final proof SHA256 8f70873d6d7a3166509d84d5b9ed9a6a7dfbbe96ca7ad57236367652e615a8c2.
Notation integration: reserved a_t for HS energy, b_t for process amplitude, G for physical geometry, and P_t for complementary projection. P1 uses g_t for state cross-term vector; P4 uses lambda_fp, mathfrak a_T/b_T, alpha_dot, and mathfrak G for local computing constants. Reviewers verified exact changes and rebound hashes.

P5 pilot completed successfully in 97.19 s: 1,152 trajectory/horizon cells, 49,152 timestep rows, 36 precision endpoints, 144 layer rows. All recorded endpoint and intermediate flags finite; all stable-depth results matched same-graph forward values bitwise.
P5 independent review identified missing fail-fast evidence retention and stale original smoke bound schema. Preserved original smoke as smoke_initial, refreshed smoke, added EvidenceCheckpoint with case statuses and successful-prefix preservation. Forced statistics/precision failure tests were RED, then full 14-test suite GREEN, independently rerun. Final current-code smoke is smoke_final. Main successful pilot was not rerun because arithmetic and metric paths were unchanged.
P5 limitations retained: fresh output directory required; ideal shallow-reference exception has dtype=reference and L=null; full 80/160 refinement covers fixedpoints, plus only the worst observed shallow ideal/fp64 case independently. Empirical bound evaluations are not interval/exp-certified guarantees.
P5 original executed runner recovered exactly at results/pilot/run_pilot.executed.py; hash matches independent reviewer 65e5236e...; final runner 0ded290c... differs only in retention controls.

P6 ongoing: integration report and CLAIMS register written; final report/numerical table cross-review and persistent delivery pending.

P6 mathematical/report acceptance complete: review PASS bound to 06_INTEGRATION.md hash c25cbbd68b3b03aba8d6706d9dd28ba5621401619cf71b91f0d194932be04fc1. Added explicit D/Y/U/X definitions, step-size arithmetic premise, endpoint graph/depth scope, cache reference definition, and finite-window edge conventions during review.
P6 figure inspection: root viewed both generated PNGs; axes, data scope, and uncertainty labels are legible and consistent with source CSVs.
External synchronization: four full proof pages created via Notion connector, IDs recorded. Subsequent figure upload was rejected by automatic approval review because explicit authorization for the unpublished-research Notion destination was required. No successful upload receipt; no workaround attempted; pending upload preparation credentials removed locally. Continue complete native file delivery and report the precise external-sync block to user.

P5 documentation/postprocessing complete: root read 05_VALIDATION_PROTOCOL.md and 05_VALIDATION_RESULTS.md, inspected plotting source and rendered PNGs. Values, uncertainty labels and precision scope match accepted raw data; figure author confirmed deterministic PNG/SVG redraw hashes. No new pilot/training was run.
P6 first-pass research complete. Final exact review hashes verified locally, all five independent review reports present, full14 test evidence checked. Native theorem/validation reports and both figures saved successfully; complete reproducibility archive prepared for delivery.
