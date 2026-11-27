# CKD_paper — private research workspace

**Status:** unpublished, confidential manuscript. Target venue: ICML 2027.

This private repository is the source of truth for the CKD paper. **Repository access and edits are handled by ChatGPT; the local DeepSeek research agent receives standalone, offline task archives and has no GitHub tasks or credentials.**

## Author source

- `paper/` contains the 10 original LaTeX/Bib/CSV files imported **byte-for-byte unchanged** from `Final_version_for_CKD （论文源码）.zip` (2026-11-24).
- `paper/SOURCE_IMPORT_MANIFEST.json` records the input archive SHA-256 and each file's hash. Git blobs were independently checked against original local `git hash-object` values.
- The archive contains no Python script that generated the CSVs.
- The original main `.tex` includes a stray `\\` after its title; fix only through a separate, reviewable commit and keep the original snapshot reachable.

## Collaboration workflow

1. ChatGPT manages research planning, GitHub branches, proof review, integration, and manuscript editing.
2. The user gives a standalone task ZIP to a local DeepSeek agent. The agent **does not clone, read, or push to this repository**.
3. Agent generates a self-contained `CKD_R01_RESULTS.zip` with proof statements, exact checks, logs, limitations, and candidate prose, and returns it to the user.
4. The user uploads the results to ChatGPT; ChatGPT independently audits findings, then makes private GitHub commits and draft PRs. Coauthors approve substantive mathematical claims before integration.
5. Unresolved or disproved claims remain explicitly documented rather than silently included in the paper.

## Directories

- `paper/`: original LaTeX/Bib/CSV and adopted revisions (with distinct commits and audit trail)
- `agent_tasks/`: internal task definitions
- `docs/WORKFLOW.md`: operational policy
- `docs/RESEARCH_LEDGER.md`: current task status
- `research/round-XX/`: audited agent outputs after the user returns them
- `experiments/`: future reproduction code and configuration

## Scope

Finite-order linear recurrences; state lifting vs. CKD fixed-point semantics; source and row normalization; shared two-lag geometry; and prediction vs. operator recovery. Avoid unrelated architecture excursions and unverified performance claims.

## Confidentiality

Do not publish this manuscript, push it to public repos, or disclose unpublished content to an unauthorized service. Offline GitHub workflow does not make a remotely hosted DeepSeek API local or confidential by itself; verify its retention and training settings before use.
