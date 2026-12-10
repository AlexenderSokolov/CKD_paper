# Adversarial review: all terminal slots on finite orbits, arbitrary actual G

Reviewer: `/root/review05_adversarial`. Role: `adversarial_review`. Date: 2026-12-10. Verdict: **ACCEPT, finite-orbit corollary only**.

The manuscript is `outputs/continuation_20261209/Bsource_exceptional/finite_closure_all_metrics_v01.md`, SHA-256 `926bbc1783fe04bd2032226648d794e040c5ac832f245d486f1b4ec9f56d921c`; its manifest has SHA-256 `feb47a5a4e3833e11093869807f289703bf816034b786f1b5f67e1f13e91ae51`. The author is `/root@ckd-20261210-checkpoint05`. I am a distinct nonauthor, did not derive or author this corollary, and reached this decision without reading the other current reviewer's verdict. The receipt binds every required artifact and this note.

## 1. Exact scope and mathematical increment

The accepted statement concerns one fixed genuine compact conservative AR(2) with finite state period p, arbitrary fixed actual SPD metric G, and nonzero physical output. The original signed source residual has logarithmic growth rate one at all late terminals along every integer schedule `log T << L << T`. It includes every prescribed sublinear power with fixed positive coefficient and exponent strictly between zero and one, and every prescribed finite-orbit starting phase.

The metric is not required to preserve the dynamics. For example, the scalar recurrence `x_(t+1)=-x_(t-1)` with initial pair `(x1,x0)=(0,1)` has a genuine four-cycle, while the actual metric `diag(1,2)` is not invariant under its companion on the orbit span. This is in the present theorem and outside the actual-isometry theorem. The new isometric manuscript is not used as a dependency here.

Relative to the older periodic theorem, the improvement is from a filtered finite combination ensuring bad slots in each late window to a nonzero asymptotic for the unfiltered actual row at every late slot in the specified depth regime. It does not replace the old theorem's stronger coverage of arbitrarily small positive logarithmic slopes. All original parents remain PARTIAL.

## 2. Cycle indexing and physical fixed point

I inspected Sections 1–2 of the frozen periodic_signed_paths_v01 dependency. For `T=pn+j`, with `1<=j<=p`, source phase a occurs earlier in the same cycle exactly when a<j. Its same-cycle contribution therefore appears without z below the cycle-matrix diagonal; all other contributions first occur in an earlier complete cycle and acquire z. Dividing by `1-z` sums the earlier cycles. This reproduces the displayed B(z), M(z), and strict-past orientation, including the diagonal convention.

The input is the array of actual labels `y_j=B_AR z_j`. The transient is `(-1)^L [z^n](M(z)^L V(z))_j`, and the physical fixed point is added afterwards. No constant positive test vector replaces these labels. As an independent indexing boundary check, at p=1 the formulas give `B(z)=z`, `R(z)=Y`, and `M(z)^L V(z)=Y z^(L+1)/(1-z)^(L+1)`. Its n-th coefficient is `Y binom(n-1,L)`, agreeing with the original constant-orbit expression `Y binom(T-2,L)` when T=n+1.

The fixed point decays geometrically in cycle number because the actual normalized Gaussian features span a finite-dimensional space and one full cycle of their complement projections is strictly contractive on that span. A unit vector retaining norm through the whole cycle would be orthogonal to every spanning feature. This proof permits dependent or repeated features and nonminimal periods, and does not require G to be a conserving metric. The physical representer outside that span does not affect orbit evaluations.

## 3. Signed entrance and all terminal rows

The nonidentity of `l(z)Y` is an accepted physical input, not a consequence of positive labels. I checked the weighted-cycle argument: after `z=v^p` and the displayed diagonal similarity, division by v leaves a weighted cyclic matrix. Its positive Perron root is simple, and its left eigenvector has positive components. Transforming back gives the j-th original left coordinate a nonzero leading term of order `v^(j-1)`. The first nonzero actual label therefore contributes the unique lowest power to the vector sum. It cannot be cancelled by later rows.

Analytic continuation along the simple positive branch implies that the vector has a finite zero order h0 at z=1. Multiplication by `H/(1+H)`, which is analytic and tends to one there, leaves that order unchanged. Thus A has exactly the displayed power `h0-1`, in at least one real physical coordinate. The chosen coordinate works for every terminal row because all entries of the right Perron vector are positive at one. There are finitely many rows, so the eventual nonzero leading-coordinate estimates can be made simultaneous across them.

## 4. Complementary spectrum at the moving saddle

The near-one saddle is well defined for large n/L because its mean is `1/(1-s)+O(1)` and its derivative is positive in a fixed neighborhood of one. The hypotheses imply `L=o(n)` since p is fixed, and consequently `d=1-s` is comparable to L/n and tends to zero.

I checked the contour estimate (6). A fixed circle can enclose the full complementary spectrum of B(1) while excluding its Perron eigenvalue. It continues to do so for z in a sufficiently small fixed neighborhood. The complementary resolvent is uniformly bounded on this circle; its power integral is bounded by a constant times the fixed radius to the L. Shrinking the neighborhood makes that radius less than `gamma b(s)` for a fixed gamma<1. Jordan blocks in the complementary spectrum cause no exception to this contour bound.

The Cauchy contribution of that complement is bounded using `||V(z)||<=C/|1-z|`. The integral of `(d^2+c t^2)^(-(L+1)/2)` is `O(d^(-L)/sqrt(L))`, including the Jacobian from `t=d u`. Therefore the complementary coefficient is bounded by `C s^(-n) H(s)^L gamma^L/sqrt(L)`.

The principal physical coefficient has scale `H(s)^L s^(-n) d^h0/sqrt(L)`. The ratio is exactly the important quantity `O(gamma^L d^(-h0))`. Its logarithm is at most a negative constant times L plus `O(h0 log T)`, and hence tends to minus infinity under `L/log T -> infinity`. This explicitly handles entrance cancellation of any fixed finite order. An absolute spectral-gap bound without this relative comparison would have been insufficient.

## 5. Principal and outer arcs

On the principal arc, analyticity provides the centered saddle expansion with third derivative `O(d^(-3))`; the rescaling `t=d u/sqrt(L)` makes its cubic error `O(|u|^3/sqrt(L))`. The entrywise modulus bound on B implies `|b(s exp(it))|<=b(s)`. Combining it with the finite entrance power supplies the integrable majorant from the accepted periodic proof. This covers h0=0 as well, by combining the negative powers of `|1-z|` rather than treating the amplitude as uniformly bounded.

The leading amplitude at row j is `h_j(s)A(s)`, with nonzero selected physical coordinate. The resulting additive vector error is small relative to its first surviving power. It is legitimate to take the physical norm only after this signed expansion.

On the outer fixed arc, the positive right Perron vector of B(s) defines a uniformly equivalent weighted norm. It bounds the full matrix power, not merely the Perron part, by `C b(s)^L`. The vector V is bounded there because its only possible unit-circle pole is at one. Division by the principal scale leaves `C sqrt(L) d^(-h0)(C1 d)^L`, which tends to zero for any L tending to infinity and d tending to zero. No additional hidden relation between L and n is needed for this outer estimate.

## 6. Physical residual, rate, and phases

The assembled unfiltered coefficient is nonzero at every sufficiently late row and has logarithm `L log(n/L)+O(L+log L+log(n/L))`. The geometrically decaying physical fixed point cannot cancel a vector whose norm tends to infinity; the factor `(-1)^L` changes only its sign. Because `n=T/p+O(1)`, changing the main logarithm to `log(T/L)` costs O(L), negligible after division by `L log(T/L)`.

A prescribed starting phase on a finite closure is a cyclic shift of the same genuine adjacent trajectory. Applying the same argument to that fixed shift retains its actual labels and metric. The proof never chooses a new phase or readout at each terminal. Individual zero labels and sign changes are covered by the finite-order entrance argument; the identically zero output is correctly excluded and has zero residual.

## 7. Evidence and decision

All six required manuscript/dependency/manifest hashes were checked independently. There is no new numerical certificate, and none is claimed. The review uses the accepted exact cycle identities and an independent examination of the new spectral-complement, outer-arc, and physical-restoration comparisons.

No blocking defect was found. The result is a valid strengthening on finite orbits with arbitrary actual metrics, independent of the new isometric packet. Infinite nonisometric specified phases, the smaller logarithmic all-slot region, and the remaining original minimum-depth comparisons are not resolved. No parent is promoted.
