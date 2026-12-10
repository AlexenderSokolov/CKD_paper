# Independent equation review: finite-orbit source growth for every actual metric

Reviewer: `/root/review05_equations`. Role: `equation_review`. Date: 2026-12-10.

**Verdict: ACCEPT for the finite-orbit subtheorem.** Author: `/root@ckd-20261210-checkpoint05`. I am a distinct nonauthor and did not derive, repair, or edit this manuscript.

Reviewed proof: `outputs/continuation_20261209/Bsource_exceptional/finite_closure_all_metrics_v01.md`, SHA-256 `926bbc1783fe04bd2032226648d794e040c5ac832f245d486f1b4ec9f56d921c`. The author manifest has SHA-256 `feb47a5a4e3833e11093869807f289703bf816034b786f1b5f67e1f13e91ae51`. Every artifact and dependency hash in it matches. This review uses the established periodic-cycle manuscript, not the new isometric all-phase result.

## 1. Frozen object and precise increment

The accepted scope is one fixed original real conservative AR(2) with a genuine nonzero finite state orbit, arbitrary fixed actual SPD G, true physical vector labels, source gain one, zero initial predictions and T−1 revealed labels. The result is the all-terminal logarithmic growth ratio 1 along every schedule log T≪L≪T. It applies to each fixed cyclic starting phase and includes individual zero labels. The identically zero-output case is expressly excluded and has zero residual.

I read the original B3.3-paths/B3.4/B3.6 contracts and the periodic dependency, especially §§1–2. The old finite filter yields a large physical output somewhere in a fixed neighboring set of rows/cycles and consequently in each sufficiently late dyadic window. The present proof retains each original terminal row. It spends the stronger L/log T→infinity assumption to control the spectral complement relative to the possibly vanishing physical Perron amplitude. It does not turn the older all-positive-logarithmic-slope window result into an all-slot result at every slope.

## 2. Exact cycle representation and nontrivial physical amplitude

The matrix B(z) uses the correct strict-past orientation: earlier phases in the same cycle have no z factor; phases at or after the query phase begin one cycle earlier and carry z. Summing prior cycles gives M(z)=B(z)/(1−z). Since B(0) is strictly lower triangular, the formal inverse for R is valid at zero. Equation (2) is the actual source residual, including the fixed-point term and the layer sign. The cycle matrix is explicitly distinguished from the physical AR readout.

The dependency's geometric fixed-point decay is applicable to any actual G. On the finite-dimensional span of the actual normalized features, a complete product of orthogonal-complement projections has norm strictly below one: equality would require a unit vector orthogonal to every spanning feature. The invisible orthogonal complement does not affect physical residual evaluations. Therefore R(z) is analytic on a neighborhood of the closed unit disk and V has at most the one stated pole at 1.

For s>0, every entry of B(s) is positive, so its Perron root is simple, with positive left/right vectors. The finite-dimensional analytic continuation near 1 is legitimate. The original dependency proves nontriviality of the vector l(z)Y from the true signed labels. I checked that argument: at z=v^p, diagonal conjugation and division by v approach a weighted cycle; the simple positive eigenvector has nonzero positive limiting coordinates; transforming the left eigenvector back yields successive orders v^(j−1). The earliest nonzero physical label supplies a unique lowest nonzero vector term. The identity principle consequently forbids l(z)Y from vanishing identically near 1.

Its order h_0 at 1 is therefore finite. The factor H/(1+H)=b(z)/(1−z+b(z)) is analytic and tends to one, so it introduces no extra zero in (3). Equation (4) follows with a nonzero real vector coefficient. One fixed output coordinate has that order, and positive h_j(1) ensures the same coordinate survives in every terminal row. No signed-positivity assumption is used.

## 3. Near-one saddle and the spectral-complement comparison

Since b and its fixed derivatives remain bounded and b(1)>0, differentiating m(s)=sH'(s)/H(s) gives a strictly increasing branch near 1, m(s)~1/(1−s), and s m'(s)~(1−s)^(−2). Thus the saddle for n/L→infinity is unique in that branch, with d=1−s~L/n. This is a large-n/L assertion, not a global saddle uniqueness claim.

The complementary eigenvalues of the strictly positive B(1) lie inside a circle of radius strictly below b(1). A fixed contour around them remains separated under sufficiently small complex perturbations of z. The complementary matrix-power contour formula therefore gives C times that fixed radius to the L, even if a complementary eigenvalue has a Jordan block. Shrinking the neighborhood permits a common gamma<1 with that radius≤gamma b(s). This establishes (6) uniformly on the local integration arc.

The vector V(z) is O(|1−z|^(−1)). In the local complement integral, the estimate |1−se^(it)|^2≥d^2+c t^2 and the substitution t=du give

    integral |1−se^(it)|^(−L−1) dt = O(d^(−L)/sqrt(L)).

Multiplication by b(s)^L gamma^L gives exactly the scale in (7), with no missing d factor. The principal term has prefactor 1/sqrt(L v(s)) comparable to d/sqrt(L), and amplitude comparable to d^(h_0−1). Its scale is consequently H(s)^L s^(−n)d^h_0/sqrt(L). The relative complementary estimate is precisely gamma^L d^(−h_0). Because log(1/d)=O(log T), the given L/log T→infinity condition makes its logarithm tend to minus infinity. This is the decisive additional comparison; an absolute spectral gap alone would not suffice.

## 4. Principal saddle, outer arc, and recovery of every row

On the local arc, b(z) is an eigenvalue of B(z), and entrywise modulus is bounded by B(s); the Perron weighted norm therefore gives |b(z)|≤b(s). The analytic amplitude h_j(z)A(z) has the same fixed power h_0−1 at z=1. Under t=du/sqrt(L), the exact saddle cancels the linear phase, the quadratic term approaches −u^2/2, and the fixed-u cubic remainder is O(|u|^3/sqrt(L)). The relative amplitude approaches one in the chosen nonzero physical coordinate.

The accepted §2 domination carries over with bounded analytic h_j and the same fixed exponent: after combining numerator and denominator powers, an integrable bound follows from (1+c u^2/L)^(-(L−h_0+1)/2) for large L. This also covers h_0=0. There are finitely many rows, so their constants and remainders can be taken uniform. Equation (8) is the local principal contribution to the Cauchy integral; no global single-valued Perron branch inside the disk is required.

Away from the fixed local arc, the denominator is bounded away from zero, V is bounded, and the positive Perron weighted norm bounds every actual B(z)^L by Cb(s)^L. This gives (10). Its relative size sqrt(L)d^(−h_0)(C_1d)^L tends to zero when L→infinity and d→0. Thus both discarded contributions are negligible relative to the first surviving physical coordinate. Equation (11) consequently holds for the original unfiltered row, and taking its vector norm preserves the leading nonzero term.

Taking logarithms yields (12): the terms L log b(s) and −n log s are O(L), while the fixed amplitude order and Gaussian factor cost only O(log(n/L)+log L). Since n=T/p+O(1) with fixed p, replacing log(n/L) by log(T/L) changes the numerator by O(L), negligible relative to L log(T/L). The principal norm diverges, so the geometrically decaying fixed-point residual in (2) cannot cancel it. This proves (1) at every sufficiently late actual terminal, including all residue classes.

## 5. Verification and limitations

This is an analytic corollary; no new numerical evidence is needed or claimed. I verified all five listed artifact/dependency bindings and the manifest's own hash. I also verified the 21 artifact/review bindings in the inherited general-source acceptance record; all matched. I inspected the old cycle identities and the full near-one filtered saddle argument directly, rather than accepting its status label as a proof.

The result does not cover an infinite nonisometric orbit, every small positive logarithmic slope at every terminal, linear-depth boundaries, first-hit tolerance depth, or arbitrary adaptive paths. No effective computation of h_0 from black-box reals is asserted. Finite period and actual physical data remain fixed, and all constants may depend on them. B3.3-paths, B3.4 and B3.6 remain PARTIAL; no original-parent closure or completion-count increase is authorized by this receipt.
