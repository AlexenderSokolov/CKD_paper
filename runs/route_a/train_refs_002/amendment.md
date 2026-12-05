# Pretest correction to the deterministic training references

The initial validation lock is retained at `../train_refs_001/lock.json` with SHA256 `0fef29c591473c9266229143bc9cb7103a8b5bee74e4f47b210475b384c40d9f`. The correction was initiated before formal training and before access to held-out system identities, states, or outcomes by this reference runner.

The orthogonal Procrustes baseline starts with the identity transformation when there are zero history pairs. Its first prediction is therefore the preceding state x₀. Version 1 initialized the first prediction to the zero vector. Versions use the same SVD extension for every nonempty history. Validation at T=32 compares positions 25–32, so this boundary correction leaves the selection window unchanged.

The existing β=1 triangular fixed point is retained. Version 2 additionally exports an explicit depth-T reference that executes T causal layers with the unit diagonal cancelled algebraically before each subtraction. This fixed reference has no candidate hyperparameters. The original floating-point update, its large transients and its numerical discrepancy at T=128 are retained in the precision panel. The fixed-depth low-budget family uses the original finite-layer update in both versions.

Both versions use the identical held-in candidate grid, validation split, selection metric, candidate separation threshold and development tasks. The complete held-in grid was rerun to verify the correction and the frozen method mapping. There is no additional hyperparameter search or test access. The new lock supplies the causal references to the eventual evaluator. Model optimizer schedules, training data and model selection are independent of these baselines.
