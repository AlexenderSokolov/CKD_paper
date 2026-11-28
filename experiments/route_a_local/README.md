# Route A, first CPU batch

Run from the repository root using Python 3.11 with NumPy, SciPy, Matplotlib and mpmath. On the measured Windows machine these commands used the ai_research_torch28_py311 interpreter, FP64, and single-threaded BLAS.

```console
python experiments/route_a_local/first_batch.py --out runs/route_a/batch_002
python experiments/route_a_local/verify_batch.py --input runs/route_a/batch_002 --out runs/route_a/verify_002
```

Use a fresh output directory for each execution. The scripts per run save input states, full online residuals, reference limits, frozen query errors, diagnostics and figures. The committed summary and manifest correspond to batch_002. The manifest records what was pending *at the end of the first script*. The verification script subsequently checked the harmonic mismatch of all 288 cells at 80 digits and extended the two diagnostic anchors to 4,096 cycles. Other kernels, baselines, window diagnostics, M2/M3 and the GPU study are outside this starting batch.

The field single_preupdate_residual denotes the one-pass CKD error before the last observed update, shared as context across estimator records. next_error is estimator-specific and uses a new query after freezing.
