# E0 and M3 · causal attention, depth and numerical precision

This CPU run used the two integer anchors, the original-scale constant trajectory A5 and sixteen shared-geometry trajectories. Every shared-geometry trajectory and orthogonal matrix matched its independently generated M2 counterpart bit for bit through the last stored state. Four development systems and four test systems supplied two initial states each. The algorithms saw the observed state prefix and common metric. The last state in each stored sequence is held out for scoring the final position.

## Measurements

| Check | Result |
|---|---:|
| Prompts / prefix lengths / step sizes / main methods | 19 / 5 / 2 / 2 |
| Configurations / requested-depth records / all-layer records | 380 / 3,648 / 38,076 |
| Short-prefix token versus matrix, all layers through 4T | 2.4821e−15 |
| Short-prefix individual head outputs versus matrix terms | 1.9505e−15 |
| Independent positive/negative row denominators, absolute gap | 1.7764e−15 |
| T=8 direct/lifted first-block gap | 5.2156e−16 |
| Short-prefix normalized-kernel conjugacy | 2.3883e−14 |
| Short-prefix constant-self-kernel step-size and row controls | 6.3689e−14 |
| Fixed-point forward substitution, maximum relative backward error | 1.0501e−16 |
| Source versus row(source) fixed point, maximum absolute gap | 2.2204e−15 |

Short-prefix rows pool all 19 prompts, T ≤ 16 and both step sizes. Except where absolute error is specified, numerical gaps divide the largest coordinate difference by one plus the largest absolute reference coordinate. Row(source) uses ordinary softmax with a zero-key, zero-value boundary. Deleting that boundary changed positive-head row mass by one. At T=8 the largest resulting output discrepancy was 3.0337 across the designated controls. Row(raw) is an additional explicitly constructed matrix control, with outputs stored on every prompt. Unit-kernel label conjugacy and constant-kernel raw step-size rescaling are separate comparisons.

The future-label replacement test returned bitwise-identical past and current outputs on all 16 combinations of anchor/vector input and weight convention, across every cut of an eight-position prefix. Matching shorter recomputations were checked separately with the numerical tolerance. Four independent rational OLS cases, including a rank-deficient example, gave exactly zero same-trajectory error after the first 2d observations. In the two-stratum evaluator test, the two methods' equal-stratum NMSEs were 0.1 and 0.5. Pooling target energy gave 20/101 and 1/101.

## Depth and arithmetic

On A5 at step size 1, the integer update reproduced the complete signed binomial vector for 501 prefix/depth combinations. Its first exact full-prefix match occurred at T−1 with zero initialization and T with the all-ones initialization. For T=64 the exact last-position error at depth 31 was 465,428,353,255,261,088. The maximum all-coordinate forward arithmetic errors against integer truth at that layer were 161 in FP64 and 70,731,275,823 in FP32. Both token paths reached the correct value 1 at layer 63 on A5. At layer 64 the row(source) last-position error was 0.0001454335, with spectral radius 63/64.

Across the full stress grid, 19 of 380 configurations exceeded the FP64 tolerance on at least one layer of at least one equivalence control. All 19 used T=64, source sum and step size 1. FP32 token versus FP64 matrix discrepancy exceeded its 2e−5 scaled tolerance in 24 configurations. We recomputed 8,105 layer records in 100-decimal-digit arithmetic from the saved binary inputs. At T=64, depth 63, all 19 strict triangular high-precision iterations had zero measured solver discrepancy. Across those prompts the largest all-coordinate token deviations from that reference were 0.0001593306 in FP64 (S2 test Q0, direction 1) and 160,215.72 in FP32 (six-period anchor). Source-sum termination in exact arithmetic therefore coexists with severe floating-point errors on specific trajectories.

Solver and prediction error can move in opposite directions. For the six-period anchor with T=4, row(source) and step size 1/4, moving from layer 0 to 1 reduced last-position solver error from 0.7550 to 0.5323 and increased prediction error from 1.0000 to 1.2226. The squared-error cross term changed from −2.6499 to −1.8685. All 3,648 readouts retain signed predictions and reconstruct the three norms and cross term from original-unit labels.

## Reproduction

From the project root, use the named Python environment. The first command runs the causal and exact checks in a fresh directory. The second runs the complete numerical experiment. The third verifies hashes, recomputes every reported error norm and cross term from the raw predictions, and rebuilds all figures.

```powershell
$py = Join-Path $env:USERPROFILE '.conda/envs/ai_research_torch28_py311/python.exe'
& $py -B experiments/route_a_local/m3.py e0 --out runs/route_a/m3_e0_repro
& $py -B experiments/route_a_local/m3.py run --out runs/route_a/m3_repro
& $py -B experiments/route_a_local/m3.py rebuild --out runs/route_a/m3_repro
```

- Each prompt NPZ contains physical states, lag pairs, labels, metric, and each requested depth's predictions over all positions and coordinates. S2 also stores the actual Q, Gaussian direction and seed. The manifest defines dimensions and control keys. High-precision outputs stored in NPZ are rounded to FP64. The precision CSV retains full decimal text for the final position, and computes forward discrepancies before rounding the reference.
- The layer CSV gives positive and negative head discrepancies, independent row-denominator diagnostics, conjugacy, direct/lifted checks, numerical peaks and the deliberately incorrect boundary controls. The numerical cases CSV records the first layer crossing each threshold. The fixed checks CSV records matrix conditioning, diagonal ranges and backward errors. A5 exact signed last errors use integer numerators and denominator one.
- The primary heatmap averages the eight held-out trajectories at step size 1. Fixed-point prediction error, solver error and finite-depth prediction error share a color scale. The A5 companions distinguish exact zeros and integer-valued transients from FP32/FP64 arithmetic errors.
- Calculations ran on one CPU BLAS thread. Each precision comparison refers to its CPU implementation. The original six historical E0 scripts were unavailable. The delivered E0 script independently executes the listed algebraic and causality checks. This experiment evaluates a specified construction without training a Transformer.
