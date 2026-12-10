# Adversarial review: every isometric physical phase, version 01

Reviewer: `/root/review05_adversarial`. Role: `adversarial_review`. Date: 2026-12-10. Verdict: **ACCEPT, actual-isometry subdomain only**.

The manuscript is `outputs/continuation_20261209/Bsource_exceptional/isometric_all_phases_v01.md`, SHA-256 `49854d765550e72e3aaaa18f5389c5a10e4a057aed32202bee858c0d7e94cfdc`; its manifest is SHA-256 `d4b748bb688514a09afa0449158cdaaa61558d2b8e86c0d46af7495cc2f890cf`. The author is `/root/source_exceptional`. I am a distinct nonauthor and did not participate in its derivation. This decision was reached independently of the other current reviewer's verdict. The receipt binds all required artifacts and this review note.

## 1. Accepted scope and attempted attacks

For a fixed genuine compact finite-frequency AR(2), nonzero physical output, and actual G that is isometric on the orbit span, every fixed initial phase in every finite component has the asserted logarithmic growth rate one whenever `log T << L << T`. A single sufficiently large system-dependent logarithmic slope also suffices; it is not claimed optimal. Arbitrary arithmetic, finite closures, scalar readouts, and mode mixtures in the same output coordinates are included.

I attacked the proof through exact leading cancellation, torsion components, finite closures, zero/DC output, arbitrarily slow Abel convergence, complex relative derivatives, and the error after dividing by the first nonzero physical entrance. None produces a counterexample to the stated scope. The proof is pointwise in the fixed phase; it does not establish a phase-uniform asymptotic for phases selected anew with T.

The theorem uses the given actual G. Replacing it by an available conserving witness would change the kernel and is not permitted; the manuscript does not do so. The actual labels remain Bz, and the signed residual is restored before taking its physical norm.

## 2. Dependency boundary and exact coefficient identity

I inspected generic_phase_all_powers §1 and all_powers_weak_metric §§1 and 4. The used transfer contraction is the arbitrary-positive-kernel block argument, with a fixed relative-activity sector. It depends on a positive kernel lower bound and bounded analytic continuation, not on the cohomological inverse later used in the generic theorem. The guarding-block characteristic bound also uses only these kernel bounds and a bounded first mark. Thus importing these portions does not silently import a Diophantine or weak-metric assumption.

The argument extends to finite components because it is an estimate on actual site and query values; one can use a common phase strip on the finitely many continuous components. A purely finite closure requires no strip in the phase variable.

I checked the original source recurrence and subset expansion. The empty subset has the terminal mark, a nonempty subset has its first selected physical mark, and the last edge ends at the actual terminal query. The factor `1/(1+x)` is required to restore the lower powers and their alternating signs. The finite checker verifies this signed identity, including depths beyond the degree of the transfer polynomial; no absolute-value replacement of the mark occurs in the coefficient identity.

## 3. Group covariance and finite rational entrance

The closure of powers of the actual companion restricted to the orbit span is a compact abelian Lie group with cyclic component group. Its action is faithful on the orbit: an element fixing z1 fixes every companion power of z1 and hence the full span. Thus the chosen phase group does not add fictitious components or remove genuine ones.

Actual isometry makes both the self-energy and Gaussian kernel invariant under simultaneous group translation. The finite normalized functionals therefore obey the stated covariance; passing to their uniformly controlled limit makes D independent of the starting phase, including translations between components. On the positive real axis, `a <= D(x) <= 1`. Sector boundedness comes from the transfer estimate. No convergence rate of D at zero is needed.

With `s=xD(x)`, the first-step equation has constant coefficients in the phase variable. A bounded solution of its homogeneous equation obeys `f(v+n omega)=(1+s)^n f(v)` and is zero when s>0. This proves uniqueness on the entire phase group, without relying on a density argument that might fail between components. The finite character solution (9) is therefore exact at positive x and extends analytically to the sector.

Distinct characters have distinct temporal multipliers because the generator is dense. Once zero coefficients and aliases are merged, evaluation of the numerator polynomial at each of its distinct poles proves it is not the zero vector polynomial at any specified phase. Hence a zero DC coefficient permits an order between one and M, while nonzero DC gives order zero. This is the critical nonflatness step; punctured-sector analyticity alone would not prove it.

The argument permits complete cancellation of the first several physical coefficients. It uses nonvanishing of the finite rational function at the chosen phase, not nonvanishing of one selected mode before summing the actual output.

## 4. Slow Abel limits and the relative derivative

Write the exact rational entrance as `s^m(c_v+O_v(s))` with nonzero real vector c_v. Since real s is between ax and x, its norm has a fixed-phase lower bound comparable to x^m. On a relative complex disk, bounded D gives the upper bound O_v(|x|^m). Cauchy's estimate on that disk gives the log-activity derivative O_v(|x|^m).

This reasoning remains valid if D has arbitrarily slow Abel convergence or no asserted differentiability at the endpoint zero. It does not differentiate an unproved expansion of D. Nor does it require a complex lower bound on D; the lower bound is needed only at the positive real saddle, and the complex estimate is an upper bound.

The optional Abel representation is consistent with the backward recursion, but its rate is not used. The only denominator minimum used to restrict the activity domain is the minimum over the finite physical spectrum, which is positive on a fixed system. It is not an infinite-kernel small-divisor bound.

## 5. Signed saddle and discarded arcs

For the actual mean-L tilt, the positive subset odds give x comparable to L/N, and the variance is comparable to L. The log-activity derivative bounds supply the centered Gaussian expansion. On the principal sector arc, the finite-functional error divided by x^m is bounded by an exponential in minus L times x to the power minus m. The Gaussian characteristic estimate remains available to integrate that error on the saddle scale.

For a fixed rescaled q, the derivative estimate makes `R(v,x exp(iq/sqrt(V)))-R(v,x)` equal to O_v(x^m |q|/sqrt(V)). The main integral is consequently the actual real vector R(v,x), with additive error o_v(x^m). It is legitimate to choose a physical coordinate of minimum order and then take the norm; the proof does not divide by a component which might vanish.

On the nonprincipal arc, the **marked** full-circle bound is needed. After division by the physical saddle scale, the bound is `C_v sqrt(L) x^(-m) exp(-b2 L)`, exactly as stated. It tends to zero when L/log T tends to infinity. For the logarithmic addendum, the finite common order bound m<=M and a sufficiently large C0 absorb this factor and the corresponding principal-arc terminal error. Constants c_v affect the eventual time but not the common sufficient slope. This is why the addendum can cover every fixed phase without asserting uniform phase-wise convergence.

Finally, `1 <= A_N(x) <= (1+x)^N`, x comparable to L/N, and the finite-order entrance yield the logarithmic identity (18). Dividing its error by `L log(T/L)` gives zero in every claimed regime. The elementary unsigned bound independently confirms the upper logarithmic scale; it is not substituted for the signed lower asymptotic.

## 6. Physical cancellation witnesses and exact replays

For the scalar cosine orbit, I independently checked actual conservation with `G=gamma[[1,-cos(alpha)],[-cos(alpha),1]]` and constant energy `gamma sin^2(alpha)`. The AR(2) generating function gives precisely the displayed rational numerator. At the specified phase `theta=-alpha/2`, it becomes `s^2 cos(alpha/2)` over a denominator nonzero at s=0, so the order is exactly two. This is a genuine scalar physical cancellation and remains admissible for arbitrary irrational frequency arithmetic.

For `A1=0, A2=R_alpha, G=I4`, the companion is orthogonal and the two stated adjacent-state circles are disjoint for rho!=1. The true labels on the two circles are opposite at the common coordinate theta. Independently solving the two-by-two entrance system gives exactly (23): the entire first component has order two, while the second has order one. Both temporal frequencies occupy the same real output plane. Thus the new component result is not inherited merely from a separated-plane noncancellation assumption.

The author checker was replayed unchanged and its stdout matches the frozen certificate: 540 signed residual-coordinate equalities, 210 gauge checks, 210 translation-invariance checks, 210 positive coefficients, and five symbolic identities. Its rational test is an authentic periodic physical system with a stated metric; it does not numerically verify an irrational limit. My independent symbolic matrix/AR generating-function checks recover both entrance identities by a separate implementation. All 14 required packet/dependency/manifest hashes match.

## 7. Decision and unresolved parents

No blocking defect was found in v01. The proof resolves specified phases and all finite components on the actual-isometry subdomain in its stated depth ranges. It does not establish finite-order entrance for phase-dependent D under general nonisometric G, classify every smaller positive logarithmic slope, decide first-hit depths, or prove a matched-row conclusion. B3.3-paths, B3.4, and B3.6 remain PARTIAL; the existing parent count is unchanged.
