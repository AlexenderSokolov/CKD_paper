# CKD_paper — private research workspace

**Status:** unpublished, confidential manuscript. Target venue: ICML 2027.

This repository is the source of truth for the CKD paper's LaTeX, proof audits, experiments, and AI-agent handoffs. Never copy this unpublished manuscript to a public repository or upload it to an external service outside the project's authorized workflow.

## Workflow
- `main`: reviewed, accepted changes only; retain traceability to the original author files.
- `research/round-XX-...`: one round of exploratory agent work.
- Local agents submit candidate proofs and experiments on a branch; ChatGPT performs claim/evidence review and drafts a PR; human coauthors approve scientific claims before merge.
- AI-generated proof sketches **are hypotheses** until independently verified.
- Keep derivations, original numerical data, and reproduction scripts separate from the camera-ready manuscript.
- Do not modify the archived source in-place without a reversible change and a documented rationale.

## Initial import status
The original LaTeX source was supplied as `Final_version_for_CKD （论文源码）.zip` (2026-11-24). It contains `ckd_two_lag_revised.tex`, `sections/*.tex`, `references.bib`, and `data/*.csv`; it **does not** contain Python experiment-generation scripts. The source import and agent workflow files are tracked as a separate setup task.

## Research scope
Finite-order linear recurrences; state lifting vs. CKD fixed-point semantics; source vs. row normalization; the shared two-lag metric; and the difference between prediction residual convergence and operator recovery. Do not expand into unrelated model-architecture directions.
