# Frozen training evaluation

The primary panel uses unseen systems, clean T=32 trajectories, and the last eight prediction positions. NMSE averages the dimensionless SSE/target-energy ratio across conditions, directions, systems and optimization seeds. RMSE and MAE are in the original state units.

| Arm | Tuning complete / planned | Formal complete / planned | Verified intervention files |
| --- | ---: | ---: | ---: |
| T_CONST | 42 / 42 | 35 / 35 | 0 |
| T_VAR | 42 / 42 | 35 / 35 | 1000 |

## Primary results

| Arm | Method | Runs | NMSE | Energy-weighted NMSE | RMSE | MAE |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T_CONST | krr | 1 | 0.00296878 | 0.00287 | 0.020673 | 0.0144195 |
| T_CONST | krr_b1 | 1 | 0.0126363 | 0.0122935 | 0.0427858 | 0.030617 |
| T_CONST | lag2 | 1 | 1.69153 | 1.65844 | 0.49695 | 0.393096 |
| T_CONST | ols | 1 | 2.33586e-30 | 2.32391e-30 | 5.88264e-16 | 3.75942e-16 |
| T_CONST | persistence | 1 | 2.73242 | 2.80424 | 0.646203 | 0.531228 |
| T_CONST | procrustes | 1 | 7.22484e-31 | 6.92253e-31 | 3.21066e-16 | 1.91229e-16 |
| T_CONST | ridge | 1 | 1.12696e-15 | 1.05757e-15 | 1.25492e-08 | 4.59044e-09 |
| T_CONST | row_raw | 1 | 0.109375 | 0.10678 | 0.126098 | 0.100544 |
| T_CONST | row_raw_b1 | 1 | 0.125679 | 0.121999 | 0.134785 | 0.108779 |
| T_CONST | row_raw_d4_b1 | 1 | 0.328475 | 0.324578 | 0.219848 | 0.178929 |
| T_CONST | row_source | 1 | 0.109375 | 0.10678 | 0.126098 | 0.100544 |
| T_CONST | row_source_b1 | 1 | 0.125679 | 0.121999 | 0.134785 | 0.108779 |
| T_CONST | row_source_d4_b1 | 1 | 0.328475 | 0.324578 | 0.219848 | 0.178929 |
| T_CONST | source_depth_T_b1 | 1 | 0.103452 | 0.100173 | 0.122134 | 0.0974386 |
| T_CONST | source_fixedpoint_b1 | 1 | 0.103452 | 0.100173 | 0.122134 | 0.0974386 |
| T_CONST | source_only | 1 | 132.627 | 104.598 | 3.94661 | 1.53722 |
| T_CONST | source_only_b1 | 1 | 629.041 | 525.063 | 8.84235 | 4.5854 |
| T_CONST | tied_exact | 5 | 0.111802 | 0.108383 | 0.12704 | 0.102183 |
| T_CONST | tied_perturbed | 5 | 0.111805 | 0.108386 | 0.127042 | 0.102186 |
| T_CONST | tied_xavier | 5 | 0.190872 | 0.183069 | 0.163256 | 0.130464 |
| T_CONST | transformer_pair | 5 | 0.00623555 | 0.0059474 | 0.0297575 | 0.0225053 |
| T_CONST | transformer_prepared | 5 | 0.00566366 | 0.00540328 | 0.0282563 | 0.0211475 |
| T_CONST | transformer_prepared_small | 5 | 0.527545 | 0.514595 | 0.276759 | 0.221293 |
| T_CONST | transformer_raw | 5 | 0.0054583 | 0.00523566 | 0.0277869 | 0.0210239 |
| T_CONST | zero | 1 | 1 | 1 | 0.385889 | 0.31722 |
| T_VAR | krr | 1 | 0.0141165 | 0.0334371 | 0.0773308 | 0.0353394 |
| T_VAR | krr_b1 | 1 | 0.0529603 | 0.1218 | 0.147592 | 0.0704011 |
| T_VAR | lag2 | 1 | 1.72076 | 1.67497 | 0.54732 | 0.372673 |
| T_VAR | ols | 1 | 2.38611e-30 | 2.37874e-30 | 6.52246e-16 | 3.55506e-16 |
| T_VAR | persistence | 1 | 2.75678 | 2.81868 | 0.710004 | 0.502008 |
| T_VAR | ridge | 1 | 1.47296e-14 | 1.79273e-15 | 1.79059e-08 | 5.337e-09 |
| T_VAR | row_raw | 1 | 0.342938 | 0.232624 | 0.203969 | 0.140695 |
| T_VAR | row_raw_b1 | 1 | 0.342938 | 0.232624 | 0.203969 | 0.140695 |
| T_VAR | row_raw_d4_b1 | 1 | 0.458932 | 0.241351 | 0.20776 | 0.158736 |
| T_VAR | row_source | 1 | 0.286163 | 0.353502 | 0.25144 | 0.156942 |
| T_VAR | row_source_b1 | 1 | 0.309861 | 0.185939 | 0.182357 | 0.132753 |
| T_VAR | row_source_d4_b1 | 1 | 0.481322 | 0.265044 | 0.217719 | 0.166458 |
| T_VAR | source_depth_T_b1 | 1 | 0.232884 | 0.169904 | 0.174317 | 0.121752 |
| T_VAR | source_fixedpoint_b1 | 1 | 0.232884 | 0.169904 | 0.174317 | 0.121752 |
| T_VAR | source_only | 1 | 1310.2 | 153.238 | 5.23505 | 2.38797 |
| T_VAR | source_only_b1 | 1 | 2573.55 | 399.178 | 8.4493 | 4.36229 |
| T_VAR | tied_exact | 5 | 0.270631 | 0.1723 | 0.175542 | 0.127057 |
| T_VAR | tied_perturbed | 5 | 0.271004 | 0.172286 | 0.175534 | 0.127083 |
| T_VAR | tied_xavier | 5 | 0.397379 | 0.243887 | 0.207061 | 0.153195 |
| T_VAR | transformer_pair | 5 | 0.0161215 | 0.0121005 | 0.0465045 | 0.0314221 |
| T_VAR | transformer_prepared | 5 | 0.0131303 | 0.00921409 | 0.0404619 | 0.0275108 |
| T_VAR | transformer_prepared_small | 5 | 0.606977 | 0.521822 | 0.305483 | 0.214556 |
| T_VAR | transformer_raw | 5 | 0.0155508 | 0.0117846 | 0.0458982 | 0.0311255 |
| T_VAR | zero | 1 | 1 | 1 | 0.4229 | 0.298779 |

## Paired differences

Differences subtract the second method from the first. Each marginal 95% interval uses 10,000 paired draws of systems, within-system directions and global training seeds. The nine variable-arm conditions share a direction draw. The practical difference threshold is 0.01 NMSE.

| Arm | First | Second | Difference | Marginal 95% interval |
| --- | --- | --- | ---: | --- |
| T_CONST | source_only | krr | 132.624 | 61.847, 242.929 |
| T_CONST | tied_xavier | tied_exact | 0.0790701 | 0.0259735, 0.132845 |
| T_CONST | transformer_prepared | tied_xavier | -0.185208 | -0.237712, -0.132492 |
| T_CONST | transformer_raw | transformer_pair | -0.000777255 | -0.00182196, 0.00019059 |
| T_CONST | source_only_b1 | krr_b1 | 629.029 | 432.608, 879.797 |
| T_VAR | source_only | krr | 1310.19 | 1049.02, 1606.74 |
| T_VAR | tied_xavier | tied_exact | 0.126748 | 0.0283854, 0.226007 |
| T_VAR | transformer_prepared | tied_xavier | -0.384248 | -0.481848, -0.286655 |
| T_VAR | transformer_raw | transformer_pair | -0.000570786 | -0.00183, 0.000697632 |
| T_VAR | source_only_b1 | krr_b1 | 2573.5 | 2111.06, 3088.49 |

## Scope and supporting data

The release recorded 0 failed formal runs. Each trained-method headline requires all five planned seeds. Zero-energy prompts have no normalized score. Numerical failures suppress the complete-sample estimate. Deterministic references contribute one prediction per trajectory.

The functional distance table uses true target energy to normalize output differences. Its development-set separation flag uses a distinct threshold of 0.01. Prefix-local lambda modifications probe trained-model output dependence. A mechanism interpretation requires distinguishable references, consistent legal-input responses, and compatible interventions. Free-hidden-state Transformers have no designated CKD update state.

The secondary panels cover lengths 16, 64 and 128, seen systems with new trajectories, variable-arm parameter extrapolation, and constant-arm noise. Process-noise comparisons use the noisy next state and conditional mean. Observation-noise comparisons use noisy and clean next states.

The inference costs include full-prefix feature construction and dense forward execution, with ten warmups and thirty timed repeats. Training-resource rows separate measured run time, exact dense forward MAC counts, and estimated training matrix-operation FLOPs. Runtime and memory depend on the recorded hardware.

See metrics.csv, position_errors.csv, functional_distances.csv, paired_contrasts.json, costs.csv, training_resources.csv and audit.json for the underlying measurements.
