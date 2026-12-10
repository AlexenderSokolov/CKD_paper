# Adversarial review: matched-row depth modulus, version 02

Reviewer: `/root/review05_adversarial`. Role: `adversarial_review`. Date: 2026-12-10. Verdict: **ACCEPT, scoped regularity theorem only**.

The manuscript is `outputs/continuation_20261209/Bjoint_completion/layer_modulus_v02.md`, SHA-256 `0463893b38cfa9f333cf5ef45d41a167cabbaba5e505fe4ee26321816264575d`. Its author is `/root/matched_joint`. I did not author or derive the result and reached this verdict without reading the other current reviewer's verdict. All required manuscript, manifest, dependency and independent-check bytes are bound in the receipt.

## 1. Accepted statement and fixed physical object

For each fixed positive integer k, the k-th forward depth difference of the true normalized homogeneous last-slot output is `o(L^(-k/2))`, uniformly over every positive terminal slot T. After physical normalization and restoration of the true fixed-point correction, the original vector residual has the stated joint same-terminal modulus on a window of radius `floor(sqrt(L) g_L)`, for one fixed-system sequence g_L tending to infinity and bounded by L^(1/4).

The system, adjacent initial state, actual metric, and physical output remain fixed. The same diagonal-inclusive row denominator and strict-past label head are used. Finite components and arbitrary small divisors cause no new assumption. The estimate is not a bound uniform over a class of changing physical systems.

A nonvanishing error along a sparse joint path must therefore persist over a wider-than-sqrt(L) neighboring depth block at the same terminal. This does not imply persistence over a positive fraction of a comparable-depth band. The theorem does not prove arbitrary joint convergence or supply a physical counterexample; both original parents remain open on their uncovered domains.

## 2. Uniformity in small and large terminal slots

I inspected the derivative-feature resolvent in B3_metric_prefix_to_terminal, the residual-stability theorem, the contiguous-product argument in deep_loglog, and the all-T boundary decay in imaginary_axis_drive. The drive U_t is the genuine bounded feature derivative of the physical target; no independently chosen forcing or changing target enters.

The product bound holds for every contiguous subproduct and every real boundary parameter. Its constant depends only on the fixed system. The denominator satisfies `|Z_t+p| >= c(t+|v|)` because Z_t is comparable to t and is at least one, so subtracting one half from its real part causes no small-slot singularity.

Direct differentiation gives the exact rank-one derivative norm in (5). Starting with H1 independent of v, differentiation and variation of constants produce forcing bounded by `s^2/(s+|v|)^(j+1) <= s^(1-j) <= 1`. The sum of the product factors `(t/s)^(3/4)` is O(t), including s=1. This proves each fixed derivative bound on H_t and then on u_T, uniformly in all T and v. The reasoning does not only cover T asymptotically large relative to |v|.

## 3. High-frequency derivatives

The cited boundary-response theorem explicitly upgrades joint T,|v| decay to a supremum over all T; bounded terminal indices are covered by `|u_T| <= CT/(T+|v|)`. Thus a bad sequence with T fixed cannot escape the initial tail bound.

The derivative consequence is obtained by a real finite-difference/Taylor inequality using the globally bounded next two derivatives. It is not obtained by differentiating little-o notation. With |v|>=2V and step at most V, both evaluation points remain in the controlled tail. Choosing the square-root step proves successive derivative tail decay; if the tail supremum is zero, the relevant function is zero on the open tail and its derivative is zero there. The induction is uniform in T for every fixed derivative order. No factor v is supplied by this step, and the manuscript does not claim one.

## 4. Boundary coefficient extraction and all powers

At fixed T the physical and normalized matrices are similar lower-triangular matrices with eigenvalues in `[0,1)`, so the finite resolvent has no pole on the closed unit disk. The boundary parameterization gives the exact activity factor `(1+p)^(-(k-1))` and measure `dv/(v^2+1/4)` in (11). Its two tails are absolutely integrable for every k>=1.

At V=sqrt(n), the tail contribution is `O(a0(V) n^(-k/2))`. On the central interval, the integration-by-parts recurrence multiplies each coefficient by D and then differentiates it. Starting from order `-(k+1)`, this gives the stated exponent `r+j-k-1` for the coefficient multiplying the j-th derivative. Coefficient derivatives have the corresponding lower orders because they are rational functions with no real pole.

For the r-th boundary term, the largest possible power is `V^(2r-k+1)`. Multiplication by `n^(-r-1)` gives `n^(-(k+1)/2)` for every r<k, which is smaller than the claimed scale. The remaining central integral is first split at a fixed V0. The compact part is O(n^(-k)); on the outer central interval its scaled size is at most a fixed constant times the maximum of the first k derivative tail suprema at V0. Taking n to infinity and then V0 to infinity proves the claimed little-o uniformly in T.

This uses fixed k before the limit. It does not justify letting derivative order grow with L, nor a stronger depth rate from unspecified dependence of the constants on k.

## 5. Revision checks: sign and physical normalization

In v01 I identified two literal issues: the declared forward difference equaled the coefficient at n=L+k directly, without the extra sign; and physical versus unit-feature matrix coordinates were not distinguished in the final correction. I reported both without changing the author's files or supplying a new proof.

I independently diffed v02. It explicitly sets `M_tilde=S^(-1) M_phys S`, `b=S^(-1)y`, and `h_phys=sqrt(kappa_T)h=(M_phys^L y)_T`. It also states the fixed-point correction in physical coordinates and its equivalent normalized form. The forward-difference coefficient reindexing now has the correct sign. These are the only mathematical clarifications in the revision; the estimates and theorem are unchanged.

The independent exact checker uses an actual nonisometric four-cycle with `A1=0`, `A2=-1`, `x0=1`, `x1=0`, and `G=diag(2 log(2),4 log(2))`. Its self-kernels are nonconstant, while their square roots are rational. It verifies 648 exact coordinate/recursion/decomposition equalities over prefixes 1–12 and depths 0–17, plus 480 forward/backward difference equalities for orders 1–5. Thus the coordinate clarification was tested on a physical instance where it matters, not only on a constant-self-kernel case. These finite checks support the algebra, not the infinite uniform theorem.

## 6. Window widening and residual restoration

Applying k=1 to finitely many output coordinates and the uniformly bounded physical scaling gives the tail modulus eta_N tending to zero. Finite small depth differences are uniformly bounded as well by the coefficient integral and the uniform u bound, so the supremum defining eta_N is finite.

Both terms in the minimum defining g_L tend to infinity. Moreover `g_L eta_floor(L/2) <= sqrt(eta_floor(L/2))`, up to an even smaller denominator correction, so their product tends to zero. The cap L^(1/4) makes the radius at most L^(3/4), eventually below L/2. Every intermediate depth used in either direction of the telescope is consequently nonnegative and at least floor(L/2).

The telescope gives the stated uniform homogeneous difference. The accepted stability estimate controls the physical correction at each endpoint uniformly in depth. Subtracting two endpoints costs at most `2e(T)`, not the length of the depth window times e(T). This proves the joint T,L limit for the actual residual. It would not follow merely from a normalized homogeneous statement without this final comparison.

## 7. Scope, evidence, and verdict

All candidate and dependency hash manifests were replayed independently, covering 11 current artifacts including the manifests themselves. This packet has no author numerical asymptotic certificate and does not need one: the new result is analytic. The independent finite check is explicitly limited to exact identities.

The accepted terminal-layer mean theorem can permit a bad block of this sublinear width. Its exceptional fraction may decrease more slowly than the new width divided by L. Therefore the manuscript correctly retains the general joint-path problem and the missing positive-fraction depth modulus as unresolved. No blocking defect remains in v02, and no parent completion count is changed.
