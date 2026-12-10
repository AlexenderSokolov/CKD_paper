# Read-only OpenResearch runtime audit

Reviewed on 2026-12-10:

- `docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/03_REVIEW_AND_DELIVERY.md`
- `docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/04_OPENRESEARCH_SETUP.md`
- `docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/05_START_PROMPT.md`

Repository: `CKD_paper`. The review made no repository changes and did not execute Swarm. It checked runtime compatibility, not mathematical correctness or the truth of later publication receipts.

## Verdict

**No blocking OpenResearch v0.2.32 factual error found in the three reviewed documents.** The seven logical streams, with A1 split into two authors, consistently imply eight research authors; ten members plus the separate Director if both reviewer roles are fully staffed. Flexible scheduling on fewer members remains valid.

The files correctly describe:

- Existing-folder and clean-ZIP setup; ZIP is not a native `.orx` session import.
- New member worktrees starting from the configured baseline branch, with explicit handoff-file visibility checks.
- `/swarm` or natural-language preparation, `propose_swarm`, editable card, and the actual **Start swarm** launch action.
- Normal Director selection from the planning/source chat, without inventing a fixed model.
- The stable 48-member server cap and 12-copies-per-model-row UI limit.
- Experimental run concurrency being distinct from reasoning-agent count.
- Role descriptions needing concrete assignments in shared kickoff instructions and board messages.
- Commit-based artifact exchange, distinct authors/reviewers, explicit integration, local resume and portable file checkpoints.
- Later Director/context/question features being version-dependent.

## Delivery dependencies still absent at audit time

These are **packaging gates**, not errors in the runtime explanation. The parent appears to be assembling them concurrently. At inspection, `rg` could not find:

1. Repository-root `OPENRESEARCH_START_HERE.md` (required by 04:7 and 05:8).
2. Packet `TASKS.json` (required by 05:15, 05:35).
3. Packet `tools/verify_handoff.py` (required by the startup/README intake sequence).

Ensure all exist and are committed in the baseline used for final delivery. Do not treat this observation as a request to stop work or ask permission.

The claim in 04:7 that this handoff is published to both existing branches is outside this read-only runtime audit. It must match actual publication verification before final delivery, or be phrased as a pending action until then.

## Minor improvements, not blockers

1. **Use exact paths in the board/restart snippets.** 05:35 says `TASKS.json`, and 05:41 says `state/checkpoint.md`, `task_board.json`, `run_state.json`. These are understandable from context, but member worktrees start at the repository root. A repo-relative packet path plus the actual output root/ID avoids a fresh member reading the wrong similarly named file. 04:49 would also be clearer if it explicitly names `R/state/checkpoint.md` and the locations of the two JSON files.

2. **Check the visible proposal defaults against the authorized policy.** Stable's blank form initializes two hours and $25 limit inputs; these are software defaults, not the user's research limits. 04:35 already says to use confirmed actual limits. An optional short sentence can instruct the preparer to verify the resulting card has not silently inherited an unintended time/budget default. No new permission ceremony is needed.

3. **Make integration-level consistency review explicit even without a Git conflict.** 04:43 already correctly requires final review of the integration commit. If refining 03:25, say that cross-file assumptions, definitions and dependency bindings are checked on the integrated snapshot; a conflict-free merge alone is not a mathematical consistency check. This is clarification rather than a missing review requirement.

4. **Use the launched Swarm's real identifier consistently.** 03:64 and 05:27 correctly avoid inventing an ID. The Director should define the actual output-root variable once in kickoff/board state, and all task/review/checkpoint paths should inherit it.

## Pinned evidence used

- Stable release v0.2.32, commit `67fde0c6ce5432fe41e6c44a3d8cf1a64064b5a6`.
- [Stable Swarm skill](https://github.com/alphaXiv/OpenResearch/blob/v0.2.32/agent-skills/orx-swarm/SKILL.md).
- [Stable Swarm implementation](https://github.com/alphaXiv/OpenResearch/blob/v0.2.32/src/local/swarm.rs): `MAX_SWARM_MEMBERS`, `resolve_companion_session`, `build_kickoff_prompt`, `control_swarm`.
- [Stable worktree implementation](https://github.com/alphaXiv/OpenResearch/blob/v0.2.32/src/local/git.rs): `ensure_session_worktree`, `add_worktree`.
- [Stable proposal UI](https://github.com/alphaXiv/OpenResearch/blob/v0.2.32/ui/src/components/swarm/SwarmProposalDock.tsx).
- [Stable configuration](https://github.com/alphaXiv/OpenResearch/blob/v0.2.32/ui/src/components/swarm/swarmConfig.ts): row limits, defaults, role serialization.
- [Official project documentation](https://openresearch.sh/docs/experiments).
- [Director change after stable](https://github.com/alphaXiv/OpenResearch/pull/1292).

No invented CLI/API, unnecessary permission gate, or demand for a fixed fully concurrent roster is recommended.
