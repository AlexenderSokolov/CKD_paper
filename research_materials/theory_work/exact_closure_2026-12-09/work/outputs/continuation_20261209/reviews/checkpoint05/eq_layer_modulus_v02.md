# Independent equation review: uniform depth modulus v02

Reviewer: `/root/review05_equations`. Role: `equation_review`. Date: 2026-12-10.

**Verdict: ACCEPT for the fixed-system subtheorem.** The author is `/root/matched_joint`. I am a distinct nonauthor, did not derive or edit the result, and only identified the two local v01 presentation errors recorded in the retained review.

Reviewed proof: `outputs/continuation_20261209/Bjoint_completion/layer_modulus_v02.md`, SHA-256 `0463893b38cfa9f333cf5ef45d41a167cabbaba5e505fe4ee26321816264575d`. The receipt binds the proof, dependency checksum file, author manifest, candidate checksum, and all seven direct dependencies.

## 1. Scope, coordinates, and inherited inputs

The original compact finite-frequency AR(2), actual positive definite G, true physical labels, gain one, zero starting predictions, diagonal-inclusive matched-row denominator and T−1 revealed labels are fixed throughout. I read the original universal/path contracts and B task card. The accepted result is sup_T L^(k/2)|Delta_+^k h_(T,L)|→0 for every fixed k≥1, and a true same-terminal residual modulus on sqrt(L)g_L neighboring layers, where g_L→infinity and g_L≤L^(1/4). It is not the arbitrary joint-path convergence statement.

The v01/v02 diff corrects the extra forward-difference sign and explicitly introduces S_T, M_phys,T and its unit-feature similarity. The scalar b and h are normalized, the physical homogeneous output is sqrt(kappa_T)h, and r* in the final decomposition is the original physical source residual. The exact similarity identity now matches both `B3_metric_prefix_to_terminal.md` §1 and `B3_matchedrow_residual_stability.md` §§1–2. No theorem or estimate changed.

I inspected the physical derivative-feature drive and causal resolvent in the prefix-to-terminal dependency; the all-start contiguous product bound in `deep_loglog_v01.md` §2; the all-terminal high-frequency decay in `imaginary_axis_drive_v01.md`; the true-residual correction theorem; and the terminal-layer mean result used only to describe the remaining gap. These inputs are for the actual drive and actual metric, not free scalar forcing.

## 2. Uniform derivatives and their high-frequency tails

For p=−1/2+iv, the actual denominator satisfies |Z_t+p|≥c(t+|v|), since Z_t is comparable to t and Z_t≥1. Differentiating p/(Z_t+p) gives the exact magnitude j!Z_t/|Z_t+p|^(j+1), proving (5). The feature projection has norm one, and U_t is independent of v.

For derivative order zero the contiguous product bound sums to Ct. At higher order the new forcing contains only derivatives of H below the current order. Combining the induction hypothesis with (5) gives s^2/(s+|v|)^(j+1)≤1 for every j≥1, so that forcing is uniformly bounded. The derivative at the initial state is zero. Variation of constants and sum_{s<t}(t/s)^(3/4)≤Ct give the same Ct bound at each fixed derivative order. Differentiating the final denominator then gives (6) uniformly in all T and real v; dependence on derivative order is permitted.

The input (7) is genuinely uniform over every T≥1. The established joint large-T/large-|v| statement is extended to bounded T using the separate CT/(T+|v|) estimate. The manuscript does not differentiate a little-o statement. Its Taylor estimate (8) uses two values of the previous derivative and the separately bounded derivative two orders higher. For |v|≥2V and 0<s≤V both evaluation points stay in the |v|≥V tail. Taking s=sqrt(a_j(V)) proves the next derivative's decay; the identically zero tail is handled separately. This proves (9) for each fixed order without claiming a v-weighted derivative estimate.

## 3. Contour coefficient and integration by parts

For a fixed finite prefix, the matched-row eigenvalues lie in [0,1), so its generating function has no pole on the closed unit disk. The Cayley parametrization has |w|=1 and d(arg w)/dv=−1/(v^2+1/4). Since 1−w=(1+p)^(-1), multiplying R by (1−w)^k gives (10). Thus the coefficient integral has the exact scalar weight in (11), apart from an irrelevant global orientation sign.

The exterior integral beyond V=sqrt(n) is bounded absolutely by a_0(V) times the integrable power v^(−k−1); it is o(n^(−k/2)) for k≥1. No estimate on h itself is used there.

On the central interval, the integration-by-parts operator is b→(Db)' because the oscillatory derivative is in/D times the same exponential. Its scalar coefficient recurrence raises the power by one when the derivative lands on the coefficient and by two when it lands on u. Starting at power −k−1 gives precisely r+j−k−1 for c_(r,j), as in (13). Rational denominators 1/2+iv and v^2+1/4 have no real zeros, so all needed finite-order coefficient derivatives are bounded on compact intervals and have the claimed large-v orders.

At a boundary after r<k integrations, j≤r gives the worst power V^(2r−k+1); multiplying by n^(−r−1) yields n^(−(k+1)/2), which is smaller than the target scale. After k integrations the coefficient exponents are j−1≤k−1. The compact part is O(n^(−k)), while the remaining central tail is bounded by n^(−k/2) times max_{j≤k} a_j(V_0). Taking n→infinity first and then V_0→infinity gives uniform little-o. The proof does not replace a signed growing-corridor integral by an unjustified dominated-convergence limit.

The corrected coefficient identity is exact: [w^(L+k)](1−w)^k R equals Delta_+^k h_L. There is no additional sign. This proves (2) in the stated absolute norm.

## 4. True residual and same-terminal width

The physical factors sqrt(kappa_T) are uniformly bounded on the fixed compact orbit. Applying k=1 coordinatewise gives a finite tail modulus eta_N that tends to zero; finite low n are controlled by the same integrable coefficient formula. The definition (14) then has g_L→infinity, g_L≤L^(1/4), and g_L eta_floor(L/2)→0.

For all permitted m, the intermediate depths are eventually at least L/2 because the window width is at most L^(3/4). Telescoping therefore gives (15), uniformly in T. The precise physical identity is r^(L)=M_phys^L y+r*−M_phys^L r*. The inherited stability result controls the latter correction uniformly over all L at each late T. Subtracting the two endpoint corrections costs at most 2e(T), not |m|e(T). This proves (3) jointly as T,L→infinity.

A fixed positive residual on a candidate bad path must consequently remain positive throughout this wider-than-sqrt(L) block at the same terminal slot. The block is still sublinear in L. It need not satisfy the accepted mean theorem's unknown size requirement delta_L L, so the manuscript correctly refuses to infer full pointwise joint convergence. Equation (16) remains an unproved sufficient next estimate, not an extra frozen contract or a counterexample.

## 5. Verification and limits

The v02 author manifest, candidate/dependency checksum files and all dependency byte hashes match. The author correctly supplies no finite numerical certificate for this analytic theorem. My independent exact finite-series check verifies the forward/backward coefficient identity for 75 cases with k≤5, and four rational Cayley-Jacobian checks verify the contour sign and weight. Those checks helped localize the v01 error; the infinite uniform estimates are justified by the argument reviewed above.

This acceptance gives no explicit rate for eta_N or g_L, no uniformity across different physical systems, no logarithmic-depth modulus, no uniform Dini/Besov estimate, and no assertion about v times the boundary derivative. It does not decide a sparse bad path or close B3.3-universal or B3.3-paths. The original parent statuses and closure count remain unchanged.
