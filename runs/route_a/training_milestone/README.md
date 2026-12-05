# Frozen training and evaluation milestone

The selected two-arm configuration contains 1,066,240 optimizer steps across tuning, formal seeds and the small model. The pilot on one RTX 5070 Laptop measured 14 arm/model combinations. This commit preserves pilot evidence, baseline validation choices and the evaluator handoff. Formal test metrics require a completed release and verified checkpoints.

The original baseline freeze is in train_refs_001. The amended train_refs_002 corrects empty-history Procrustes and adds the explicit depth-T diagnostic. The active training specification still pins the original lock. The signed hash pair in training/prereg/refs_amendment.json connects it to the corrected evaluator references. Pilot CSV, hardware/software configuration, all 14 original pilot result JSON files, sealed archive fingerprints and synthetic evaluator acceptance results are included. The ZIP contains the pilot result JSON files by original relative path.

## Reproduce from the repository root

Use a fresh Windows working copy with Git line ending conversion disabled so the code matches the frozen byte hashes. Use the versions in training/environment.json, Python 3.11, the deterministic CUDA 12.8 PyTorch 2.8 environment and the CPU dependencies listed in the CPU milestone. The commands below retain the archived pilot and training specification.

```powershell
$env:OPENBLAS_NUM_THREADS = "1"
$env:OMP_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
$env:NUMEXPR_NUM_THREADS = "1"
$env:CUBLAS_WORKSPACE_CONFIG = ":4096:8"
python runs/route_a/training_milestone/restore_inputs.py
python -m experiments.route_a_local.train_run --dry-run
python experiments/route_a_local/train_eval_verify.py --refs runs/route_a/train_refs_002/lock.json --out runs/route_a/fixture_reproduced
python experiments/route_a_local/train_eval_verify_handoff.py --refs runs/route_a/train_refs_002/lock.json --out runs/route_a/fixture_reproduced/dispatch_acceptance.json
python -m experiments.route_a_local.train_recover --stage all --resume
```

The restoration command verifies all regenerated archives against the recorded byte hashes. It supports --training-only and --out for an isolated rehearsal. A fresh temporary rehearsal verified all eight training and pilot data archives and all fourteen pilot result JSONs. The unmodified test materializer can independently reconstruct the seven blind archives. The evaluator verifies release hashes before scoring.

The final fixture evidence is in train_eval/fixture_final. In a synthetic single-system run, both intentionally mismatched preregistration pins were rejected. The valid handoff produced 233 raw archives, passed the independent audit, and rebuilt four summary artifacts byte for byte. The supplied relative output path was also exercised. No research test scores were used.

The all-stage worker dispatches evaluation after releasing its registered checkpoints. To rerun the evaluator from an existing release or rebuild its tables from saved arrays, use the following commands.

```powershell
python experiments/route_a_local/train_eval_dispatch.py --release runs/route_a/training/release.json --out runs/route_a/train_eval/results --device cuda
python experiments/route_a_local/train_eval_run.py rebuild --out runs/route_a/train_eval/results
python experiments/route_a_local/train_eval_audit.py --out runs/route_a/train_eval/results
```

Training checkpoints, per-run logs and the release registry are produced under runs/route_a/training. Evaluator predictions and tables are produced under runs/route_a/train_eval/results. The candidate reference arrays can be rebuilt using the commands in train_refs_002/README.md. A working copy for reproduction should have access to enough disk space for all training checkpoints.

The independent CPU cache check in train_cache_verify_002 covers 112 combinations of arm, model, context length and precision. It compares full-prefix predictions with incremental execution and with prefill followed by one append. To repeat those fixtures, use a fresh output directory.

```powershell
python experiments/route_a_local/train_cache_bench.py --verify --out runs/route_a/train_cache_verify_reproduced
```
