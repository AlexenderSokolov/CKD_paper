# Frozen experiment design · 2026-12-19

The two-head realization predicts the next physical state given true histories.
At theoretical initialization, the same triangular fixed point should be approached
by two different depth trajectories. Test this by a depth sweep with an independent
triangular solve. For a fixed test trajectory compare the exact source fixed point,
the six-block tied matched-softmax model at initialization and after tuning.
Does reduced continuation MSE accompany reduced one-step loss on new initial states?
We evaluate paired changes within each family and dimension, without assuming a sign.

For each of three families and d in {2,4,8}, run seeds 0..4. Generate a different
system per trajectory and split 4096 draws into independent train/val/test panels
of 2458/819/819. Generate the data in float64. G has identity diagonal blocks
and 0.45 I cross blocks. The initial state is uniform on the G-unit sphere.
Invariant systems have A1=0.45(Q-I), A2=Q with Haar Q in SO(d). Damping
multiplies A1 and A2 by q and q², q uniform on [0.97,0.995]. The third family
has random real orthogonal mode mixing with independent conjugate root pairs,
radii uniform on [0.965,1] and angles uniform on [π/4,3π/4].

One model per family, dimension and seed. T=100 prediction positions, 99 revealed
labels at the last position. Raw x0..x100 are seen causally. Hold out x101.
Train Q,K and two value gains with tied weights in float32 using Adam, lr 0.003,
batch size 64, 20 epochs, all informative positions 2..100. Select by pooled
validation loss including the option to keep epoch 0. The initial model has
matched softmax denominators. Training does not enforce that condition.
No additional labeled query is used to train or select checkpoints.

Primary test at T=100 is per-coordinate MSE on continuation and on an independent
uniform direction of equal G-radius within the same system, preserving every
earlier label. Also report sign reversal and fresh G-unit-radius histories to
diagnose radius collapse. Record curves versus true prefix length, target
energy and error relative to a zero predictor. A held-out query changes only
the last query slot. No feedback or free rollout. These metrics do not measure
full operator recovery. The training grid and loss are fixed before inspection
of any test result from this grid.
