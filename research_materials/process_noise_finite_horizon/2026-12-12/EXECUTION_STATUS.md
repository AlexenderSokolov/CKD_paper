# First finite-horizon process-noise pass: execution status

Date: 2026-12-12 (Asia/Shanghai).

| Plan task | Actual deliverable | Final status |
| --- | --- | --- |
| P0 | Approved model/spec, original evidence, environment/source versions, causal interfaces, isolated research branch | Complete |
| P1 | FH-S1–S7 state/kernel proofs and final hash-bound independent review | Complete |
| P2 | FH-L1–L7 source budgets, true dependence, conditional direction/recovery certificates | Complete within stated conditions |
| P3 | FH-R1–R7 physical bounds, observed-prefix certificate, robustness, counterexamples, last-slot interface | Complete |
| P4 | FH-C1–C11 finite-layer/precision bridge; explicit initialization correction; numerical notation unified | Complete within stated arithmetic/function/range contracts |
| P5 | Frozen 2D panel, raw records, exact rational states, selected multiprecision references, plots, 14 tests, independent audit | Complete; empirical/certification scope explicitly retained |
| P6 | 06_INTEGRATION.md, CLAIMS.csv, independent report review, complete private deliverable | Research complete; external synchronization partly blocked |

## Independent acceptance

- P1 proof: `1c55dce8c8966be195da2820873c968424a3635a100a1bce364662e37676510a`.
- P2 proof: `2862d6a0aec03ff380889f97d2954af94a52f2be6d045770e470d1cb413b6664`.
- P3 proof: `f2a0c7fe96b10a4d834bdecb6aebb877841118ccd736273e06e0d6ae96952f08`.
- P4 proof: `8f70873d6d7a3166509d84d5b9ed9a6a7dfbbe96ca7ad57236367652e615a8c2`.
- Integrated result: `c25cbbd68b3b03aba8d6706d9dd28ba5621401619cf71b91f0d194932be04fc1`.

Every acceptance report is under `reviews/`, including initial findings, changes, and final hash bindings. The main pilot's original executed runner and output hashes remain preserved separately from the final failure-retention revision.

## Genuine remaining research questions

General natural-trajectory excitation and complete operator recovery remain open. The explicit finite-window theorem is conditional. Sharp long-horizon or weak-tail physical expectation rates remain separate targets. Certified backend exp/interval guarantees have not been established by the empirical pilot.

## External delivery record

Four proof pages were created in the existing CKD Notion plan, with returned IDs preserved in `notion_proof_receipt.json`. A later direct upload of the two research figures was rejected by automatic approval review: the review required explicit user authorization to send unpublished research data to the Notion destination. No successful figure-upload receipt was returned. No workaround or retry through another route was attempted. Further Notion synchronization was paused; all mathematical, numerical, and reproducible deliverables are included in the downloadable package. No public GitHub push was performed.
