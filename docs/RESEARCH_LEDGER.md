# CKD research ledger — confidential unpublished manuscript

| Date | Workstream | Status | Evidence | Review gate |
|---|---|---|---|---|
| 2026-11-24 | Original author LaTeX / CSV | **unchanged in main** | `paper/` and `paper/SOURCE_IMPORT_MANIFEST.json`; original import PR #2 | Every later paper edit reviewed separately |
| 2026-11-24 | Round 01 source/proofs | **agent delivered; independently audited, partially pending** | `research/round-01/raw/CKD_R01_RESULTS_v2.zip`, `research/round-01/INDEPENDENT_AUDIT_2026-11-25.md` | R01-B operator recovery proof requires new independent second review |
| 2026-11-25 | Round 02 DeepSeek A/B/C/D/E | **received; code reruns passed; math corrections pending** | `research/round-02/raw/CKD_R02_RESULTS.zip` SHA256 `f7cae64d31931c744259de148c36a0f4ce5cb26d593e80331422a2123cc3805b` | Do NOT treat 47 self-rated proved claims as coauthor approved |
| 2026-11-25 | Round 02 independent audit | **completed; five issues to repair** | `research/round-02/INDEPENDENT_AUDIT_2026-11-25.md` | F3-01 (infinite permutation), F3-02 (condition-number q), F3-03 (rank/injectivity), F3-04 (shape), F3-05 (exact-depth proof scope) |
| 2026-11-25 | Round 03 offline agent tasks | **prepared, not executed** | `agent_tasks/ROUND_03_FULL_SPEC.md`; `CKD_R03_DeepSeek_Offline.zip` passed input-pack self-tests | P0: proof repair, independent review, central-idea freeze; P1: figure/table reproduction, novelty audit |

### Scientific gates

1. Prove/correct individually: Round 02 known false or incomplete claims may **not** enter the paper.
2. Identify the kernel, normalization, row-softmax versus unnormalized exponential heads, fixed point versus finite depth, and exact prepared-token scope for **every** theorem and experiment.
3. Re-run original Fig. 1 and Table 1 from code before claiming reproduction; old Product CKD results are not the source-normalized paper's current results.
4. Preserve all unverified/conditional labels; no first/novel/guaranteed improvement language until the nearest-neighbor prior work is checked.
5. ChatGPT maintains GitHub; user passes self-contained research ZIP to local DeepSeek; mathematical coauthor approves substantive claims before final manuscript merge.

## 2026-11-25 · Round 03 manager audit / Round 04

- Round 03 **raw uploaded ZIP** archived unchanged as `research/round-03/raw/CKD_R03_RESULTS_as_uploaded.zip`, SHA-256 `5c472f07dcf5de1f0247435829f90301c9d6b61f0373d1a24f85fbb243ad508e`; do not confuse with agent's earlier repack SHA `661d79ab...`. Internal manifest 75 file hashes verified.
- Independent replay: Task A 9 sections/6 counterexamples; Task B 33/33 computations (wrapper semantic test fails only on environment metadata); Task C 56/0; Task D four scripts. Fig.1: 400/400 each of six columns bitwise identical with archived source; Table 1 only approximate at floating precision.
- Manager audit: `research/round-03/INDEPENDENT_AUDIT_2026-11-25.md`. Claim statuses **not** elevated to coauthor-approved. The novel PE-5⇒PE-3 result and periodic budget-gap scope require mathematical signoff; C2/C3 priority remains high risk.
- Round 04 offline handoff **prepared, not executed**: `agent_tasks/ROUND_04_FULL_SPEC.md` / `ROUND_04_START_PROMPT.txt`; local agent has no GitHub access. Must complete theory signoff and precise nearest-neighbor comparison first. Optional general failure criterion depends on these gates.
- Nonmath maintenance of the author's `paper/ckd_two_lag_revised.tex` was separately merged to `main` via PR #7; `pdflatex` passed locally; BibTeX missing and full citation compilation still pending.
