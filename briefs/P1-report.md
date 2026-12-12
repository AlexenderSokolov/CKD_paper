# P1 execution report

**Date:** 2026-12-12. **Owned deliverable:** `research_materials/process_noise_finite_horizon/2026-12-12/01_STATE_KERNEL.md`.

## Completed theorems

| ID | Proved result | Status |
| --- | --- | --- |
| FH-S1 | Full block-algebra proof of $C^\top GC=G$, $J^\top GJ=I$; norm equivalence; exact lifted trajectory; whitened orthogonal dynamics and rotated sum | Complete, author checked; independent review pending |
| FH-S2 | Exact one-step and fully expanded path energy, including initial/noise and noise/noise cross terms; conditional injection coefficient $1$; exact expected energy | Complete, author checked; independent review pending |
| FH-S3 | Query radius using only $s<H$; endpoint radius using $s\le H$; actual $\kappa$, raw kernel, and source-weight ranges; explicit Euclidean and physical-output $\tau$ constants | Complete, author checked; independent review pending |
| FH-S4 | Square-integrable rotated martingale under V-MDS; elementary maximal inequality; simultaneous query bound $r_0+\sqrt{V_{H-1}/\alpha}$ | Complete, author checked; independent review pending |
| FH-S5 | New bounded-MDS maximal exponential bound, proved from a scalar conditional exponential supermartingale and finite net; radius $r_0+(8/7)\sqrt{2\mathsf B_{H-1}(2d\log5+\log(1/\alpha))}$ | Complete, author checked; independent review pending |
| FH-S6 | Correct fixed-$H$ versus all-$H$ quantifiers; explicit confidence allocation; stronger common radii under finite total variance or amplitude-square budgets | Complete, author checked; independent review pending |
| FH-S7 | Gaussian integral proof of exact exponential-moment threshold; arbitrarily small finite-variance heavy-tail counterexample | Complete, author checked; independent review pending |

## Interfaces

- $L_n^b=\sum_{s\le n}b_s$, $\mathsf B_n=\sum_{s\le n}b_s^2$, $V_n=\sum_{s\le n}\sigma_s^2$, all zero at $n=0$.
- Deterministic query radius: $R_H^{\rm qry}=r_0+L_{H-1}^b$. Endpoint radius: $R_H^{\rm end}=r_0+L_H^b$.
- B-MDS confidence radius can take the minimum of the deterministic, variance-only, and finite-net increment thresholds because they are deterministic thresholds for the same scalar maximum. Confidence remains $1-\alpha$.
- Any valid query-radius event $R_*$ gives $1\le\kappa_t\le e^{R_*^2}$ and $e^{-2R_*^2}\le q_{ts}\le e^{R_*^2/4}$ for $s\le t\le H$, with $q_{tt}=1$ exactly.
- $\|z_t\|_2\le R_*/\sqrt{1-|\tau|}$; each lag and the clean output are bounded by $R_*/\sqrt{1-\tau^2}$.
- Each query and endpoint probability statement individually has its stated confidence; using distinct tight radii jointly requires allocation of the failure probability, or use one larger endpoint radius for the whole prefix.

## Checks and limitations

Analytic checks include zero noise, $H=1$, a pulse at any $k\le H$, deterministic bounded forcing, and energy decrease under both a chosen perturbation and a valid centered two-point innovation. All checks are written out; no numerical experiment substitutes for a proof.

The new main-contract bound improves the dominant term of the high-probability log-kernel envelope from order $H^2b^2$ to $Hb^2[d+\log(1/\alpha)]$ at fixed horizon. It remains exponential after converting back to kernel scale and is not, by itself, a physical-risk decay or consistency theorem. The finite-net dimension dependence is not claimed optimal. V-MDS alone does not ensure exponential kernel moments, even for an arbitrarily small positive variance budget. Fixed-horizon probability bounds are not asserted to hold on one event for all horizons without the additional FH-S6 construction.

No tests or runner files were edited, no experiments were run, no external services were contacted, and no commit was made. All evidence used was the supplied local specification and historical research copies.
