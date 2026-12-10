# Independent CKD portable-handoff delivery review

Date: 2026-12-10. Scope: packaging, startup paths, task-map coverage, clean extraction, fail-closed integrity checks, and preservation of original evidence. No new mathematics was developed or accepted, no Swarm was launched, and no publication was performed by this review.

## Result

**PASS for the reviewed candidate; no packaging blocker found.** The archive passes the complete new initial gate in a clean extraction without a `.git` directory. Both a missing required entry and a one-byte alteration fail closed. All 1,792 original theory-package files remain byte-identical to the frozen Git baseline and to the pre-review snapshot.

This finding binds the candidate archive listed below. The main agent was independently finalizing documentation; later documentation or navigation changes require a refreshed manifest, export, and clean verification before delivery. This report does not claim final publication or final research completion.

## Exact candidate

- Source repository: `CKD_paper`.
- Handoff directory: `docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/`.
- Mathematical baseline: `25800133932bd1dd3bc45f2a898d972c6c9c2828`.
- Archive: `reviews/delivery_checks/candidate_initial.zip`.
- Archive SHA-256: `7e3ef5497c6f22915bf219f30e12686b9afd75328218099ca0f4392b30966e6e`.
- Archive bytes: **13,879,136**; entries: **1,849**.
- Manifest: **1,848 files excluding MANIFEST**, **22,970,398 uncompressed bytes excluding MANIFEST**.
- Manifest SHA-256: `5993fcf5bf5ad07fb05e25c42ee60de93ccf7692cfd64e0083987f34205f96d2`.
- Detached receipt: `candidate_initial.receipt.json`; archive digest and size match it. `handoff_content_commit` is null for this independent working-tree candidate and is not presented as a published commit.
- Extraction root: `reviews/delivery_checks/clean_extraction/CKD_OpenResearch_Swarm_2026-12-10`.

Every ZIP member was checked against the manifest's entry set, byte size, and SHA-256. There were no duplicate entries, omitted entries, byte mismatches, or extra entries. The receipt's verified-file count agrees with the candidate's manifest.

## Files reviewed

Full code review covered `tools/build_metadata.py`, `tools/build_manifest.py`, `tools/verify_handoff.py`, and `tools/export_handoff.py` beneath the handoff directory. Their exact hashes are:

| File | SHA-256 |
|---|---|
| `build_manifest.py` | `908c97c9e8765492a967f289befed96b990327a8007f2d8f62690f82a3bf4daa` |
| `build_metadata.py` | `abde954c51d51143bb285b5a267773ab9dc076ce5cecde9429c0072933753eb8` |
| `export_handoff.py` | `3bccad1bac98c2c2e80bd9e94f6331a7fca7729f91f36d7e1e63c736af83978c` |
| `verify_handoff.py` | `5dfebae5454078a7bf5aa27f60c77e08b3e32ca24e879267bc95ed607806c67f` |

Startup and task-map review covered the repository's `AGENTS.md`, `OPENRESEARCH_START_HERE.md`, `START_HERE.md`, `README.md`, and `docs/CKD_GitHub_Start_Prompt_2026-12-10.md`; the handoff `README.md`, `04_OPENRESEARCH_SETUP.md`, `TASKS.json`, `MANIFEST.json`, `provenance/baseline.json`, `provenance/original_pending_questions.json`, and `provenance/checkpoint08_remaining.json`; and all nine files under the handoff `tasks/` directory (`00_COMMON.md` and the eight stream cards).

Local Markdown-link coverage also included the handoff `01_STATE_AND_RESULTS.md`, `02_SWARM_PLAN.md`, `03_REVIEW_AND_DELIVERY.md`, and `05_START_PROMPT.md`. This was a startup/link and transport review, not an independent reproof or a new external audit of OpenResearch's software behavior.

## Executed tests

The host provided Python **3.12.16**. The new entry point and metadata builder were invoked with `-B -S` from outside the extracted package root. The entry point invokes its included legacy gates with its own `-B` commands. Native Python 3.10 and Windows execution were not available in this review; all four new scripts parse under Python 3.10's grammar, and their imports/API usage were reviewed for standard-library compatibility.

| Test | Observed result |
|---|---|
| Export with `export_handoff.py` to a fresh path outside the source repository | Exit 0; archive and detached receipt created |
| ZIP entry-set and per-file checksum inspection | All 1,849 members match the declared archive structure; all 1,848 inventoried files match their hashes |
| Full clean extraction check | Exit 0; `READY_FOR_SWARM` |
| Remove extracted `OPENRESEARCH_START_HERE.md`, run `--inventory-only` | Exit 1; `HANDOFF_INVALID`; `Missing regular file: OPENRESEARCH_START_HERE.md` |
| Flip one byte in extracted `research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/tail/finite_depth_v01.md`, run `--inventory-only` | Exit 1; `HANDOFF_INVALID`; `Byte mismatch` identifies the exact file |
| Restore both test-copy files, verify inventory | Exit 0; `INVENTORY_VALID_REPLAY_NOT_RUN` |
| Regenerate metadata inside the extraction copy | Exit 0; `TASKS.json` and all three generated provenance outputs are byte-identical to the candidate |
| Resolve local Markdown links in startup/task materials | 41 links across 18 files; zero unresolved destinations |
| Compare original theory files before/after tests and to baseline Git blobs | 1,792 files; zero differences |

The full clean gate reports 53 accepted original questions of 62, nine pending parents, seven mathematical streams, one integration stream, and 23 atomic items. Its included original resume gate returns the expected exit 2 with `integrity_valid=true` and no errors. Checkpoint eight binds eight accepted scoped packets, 16 independent receipts, and 125 unique bound files. Included finite replays report 350 identities, 840 suffix bounds, 17 Hermite degrees, and 800 periodic identities. These are the package's existing finite verification results, not new mathematical acceptance.

No additional historical mathematical test suites were run.

## Task-map coverage

The nine pending parent IDs agree with the original contract snapshot and existing ledger. Their original question hashes are preserved. Task input paths and all atom evidence paths appear in the portable inventory.

| Stream | Original parent questions | Required atomic targets | Input files |
|---|---|---|---:|
| S1 | B3.3-paths, B3.4, B3.6 | S-POWER-FIXED | 23 |
| M1 | B3.3-universal, B3.3-paths | M-ALL, M-PATHS | 19 |
| P1 | BP.2 | BP-DUHAMEL | 13 |
| Q1 | B3.6 | Q-FINE-RATE | 11 |
| D1 | B3.4, B3.6 | NECESSITY-GROWTH | 25 |
| A1 | A-L2.3 | A-ENDPOINT, A-VALLEY | 15 |
| A2 | A-L2.3 | A-FAMILY | 10 |
| I1 | I0.1, I0.2, I0.3 | I-FINAL-COVERAGE, I-FINAL-SYNC, I-FINAL-RUNTIME | 11 |

The 23 atomic entries retain their source scope and status. They partition into **12 required remaining targets**, **three optional methods**, **six preserved accepted-scope entries**, and **two preserved refuted methods**. The union of stream `strict_atoms` is exactly the 12 original OPEN/PARTIAL atoms; optional methods and accepted/refuted branches are not promoted into new mandatory research obligations. Every atomic entry has an existing owner stream.

This verifies transport and execution-map completeness relative to the supplied frozen register and checkpoint-eight remainder map. It does not assert that any open parent has been solved.

## Code and portability assessment

`build_metadata.py` derives the pending snapshots and execution map from the frozen register, ledger, and checkpoint-eight remainder map. It checks the expected counts and pending IDs, retains original question hashes, resolves card input paths, and carries every atomic scope and evidence reference into the map. Its metadata regeneration was deterministic for this candidate.

`build_manifest.py` reads the explicit mathematical baseline commit, compares all included baseline bytes to their Git blob IDs, allows only the identified historical startup document to differ within the baseline `docs` set, rejects symlinks, and excludes the transport manifest from its own inventory. Its authoring workflow needs the original Git baseline. The initial recipient verification does not need Git or network access.

`verify_handoff.py` verifies bytes before invoking included gates, rejects duplicate and unsafe inventory paths, requires the baseline file inventory, validates the exact pending-parent and atomic-target sets, and distinguishes the expected incomplete original gate (exit 2) from errors. `--inventory-only` deliberately does not report readiness for research. Relative package roots derive from the script location; the clean gate worked with a different current working directory.

`export_handoff.py` refuses to write the ZIP inside the source repository or overwrite an existing ZIP. It performs the full preflight, uses stable entry ordering/timestamps/modes, includes the manifest exactly once, and emits a detached archive hash receipt. Final packaging should keep the source quiescent during export and run the same clean extraction check on the delivered archive: preflight validates source bytes before the export reads them, rather than locking the source tree.

The portable archive uses the dedicated `OPENRESEARCH_START_HERE.md` and `START_HERE.md` entries. The broad repository `README.md` is not an archive member, which is consistent with excluding unrelated historical experiments and model weights. Required initial-theory paths and all startup links checked above are present. The archive has no case-fold path collisions or Windows-invalid path characters; its `.gitattributes` protects the original evidence and inventoried documentation from checkout newline conversion.

## Nonblocking delivery notes

1. **Repository README navigation.** The root repository README reviewed here still prominently links the 2026-12-09 startup prompt. Its first link reaches the updated `START_HERE.md`, so the new handoff is discoverable, but a direct prominent link to `OPENRESEARCH_START_HERE.md` would make the current entry unambiguous. The parent was notified and may update this after the candidate review.
2. **Windows extraction location.** The longest repository-relative member is **212 characters**; with the archive's top-level folder, the longest ZIP member is **246 characters** before the extraction destination prefix. Recommend a short destination such as `C:\ckd`, or a long-path-enabled environment, in the setup instructions. This is a measured path-budget concern; no Windows failure was observed on this Linux host.
3. **Final artifact binding.** If documentation changes after this candidate, regenerate the manifest and export again, record the actual handoff-content commit separately from the immutable math baseline, and verify the final extracted archive. The tested candidate is not a substitute for that final artifact check.

## Evidence preservation

The theory root contains **1,792 files / 21,406,644 bytes**. All before/after SHA-256 values match. All 1,792 files also independently match their Git blob hashes at the baseline commit. `git diff` for the theory root is empty. At the end of testing, every source file covered by the candidate manifest still matches the candidate, and repository status is unchanged from the start of the review. The only review writes were the candidate/test artifacts and this report outside the repository.

Detailed logs and machine-readable checks are in `reviews/delivery_checks/`: `test_results.json`, `archive_inspection.json`, `source_integrity_after.json`, `source_math_before.json`, `metadata_regeneration.json`, `coverage_portability.json`, `startup_links.json`, and individual test stdout/stderr files.

## Post-candidate coordination note

After these checks finished, the parent reported that it updated the root README navigation, added `README.md` to the manifest builder's root-file set and the verifier's required-entry checks, and added a short Windows extraction-path recommendation. Those post-candidate edits were not re-tested by this reviewer; the parent will regenerate and clean-verify the final artifact. The exact candidate/tool hashes above remain the scope of this independent execution record.
