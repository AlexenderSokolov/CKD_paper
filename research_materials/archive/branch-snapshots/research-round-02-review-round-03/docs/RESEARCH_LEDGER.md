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
