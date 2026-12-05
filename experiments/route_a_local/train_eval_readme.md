# Frozen training evaluation

The evaluation materializes sealed physical trajectories before model fitting. Only the fingerprints in `runs/route_a/train_eval/sealed_hashes.json` are shared with the trainer. The pretest reference amendment names the new validation-selected baseline lock and preserves the original lock.

After all locked arms finish, the training worker calls the single-owner dispatcher under its GPU lock. A release must cover every model and seed in the training lock, including recorded failures. The dispatcher verifies checkpoints, baseline hashes and per-system splits, then runs the frozen models with FP32 and disabled TF32. Prefix interventions and statistics run on CPU. The same release can resume from complete atomic prediction files.

```powershell
python experiments/route_a_local/train_eval_verify.py
python experiments/route_a_local/train_eval_verify_handoff.py
python experiments/route_a_local/train_eval_dispatch.py --release runs/route_a/training/release.json --device cuda
python experiments/route_a_local/train_eval_run.py rebuild --out runs/route_a/train_eval/results
python experiments/route_a_local/train_eval_audit.py --out runs/route_a/train_eval/results
```

The first two commands use synthetic data and independent pilot trajectories. The dispatcher opens the sealed files only after release verification. Run the dispatcher from the training environment with one GPU owner. The rebuild command reads saved predictions and training ledgers. The independent audit rehashes the raw archives and final artifacts, checks tuning and formal coverage, validates every planned mechanism intervention for each available checkpoint, and rejects a headline based on missing seeds.

## Design

The main panel uses the final eight of 32 causal prediction positions on the 128 unseen systems. Each system has eight base directions. The variable arm retains all nine decay and amplitude combinations together. The primary score averages per-prompt SSE divided by target energy across conditions, directions, systems and optimization seeds. A zero denominator yields NA for that normalized score. Raw-unit RMSE and MAE include such prompts. A numerical failure suppresses the complete-sample estimate, with a sensitivity comparison on the common valid set.

The four paired differences use fixed source versus same-family KRR, tied Xavier versus tied exact initialization, ordinary prepared versus tied Xavier, and raw versus pair inputs. The matched-beta comparison fixes both kernel temperatures to one. Ten thousand bootstrap replicates resample systems, directions within sampled systems and one global set of optimization seeds. Each arm's draws, five individual seed estimates, fixed-seed intervals and leave-one-seed results are saved.

All registered in-family lengths use the same causal prediction positions. The explicit depth-T baseline is recomputed at each horizon. The seen-system and OOD panels use T=32. The noise panels reuse draws across sigma and methods. Process-noise targets include the noisy label and conditional mean. Observation-noise targets include the noisy observed value and clean latent state. Sigma is 0.01 or 0.05 times the recorded clean training coordinate RMS.

At T=32, each variable-arm query 25–32 gets an independent prefix-local intervention. Lambda zeroing and permutation rebuild the shifted lambda channel. Paired amplitude responses use lawful trajectories sharing system and direction. The correct and hard-zero BOS references, learned head log denominators, tied old-state updates, and raw final predictions are saved. The primary practical difference and the independent development candidate-separation threshold are both 0.01 on their respective scales. Candidate distance uses the original truth energy. Free-hidden-state networks receive output-level comparisons.

## Evidence

The result directory contains `summary.md`, `audit.json`, `primary_table.csv`, `metrics.csv`, `paired_contrasts.json`, `functional_distances.csv`, `position_errors.csv`, `costs.csv`, `training_resources.csv`, the raw checksums, and the paired contrast and cost figures. Each per-method NPZ stores a dense prediction array in Q, direction, condition, time, coordinate order. Matching targets and physical units are described by the panel manifest. Per-seed checkpoint identities are fixed by the release. Prefix permutation arrays, analytic references, old layer states, and per-query intervention results are retained. File hashes, OS process locks, the live progress record and `completed.json` support recovery and verification.

The 6× forward-MAC estimate approximates training matrix-operation FLOPs. Forward MACs use the replayed padded batch sizes and executed architecture. The ledger records full-prefix latency, inference memory, training wall time, and the conservative cumulative GPU time against the 96-hour cap. GPU cache measurements use independently generated development inputs on the post-training device.
