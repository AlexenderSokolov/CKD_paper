# Adversarial review: physical first-hit depth, version 02

Reviewer: `/root/review05_adversarial`. Role: `adversarial_review`. Date: 2026-12-10. Verdict: **ACCEPT, scoped corollaries only**.

The manuscript is `outputs/continuation_20261209/Bdepth_firsthit/physical_first_hit_v02.md`, SHA-256 `af4d186f23244e5c3299ec9688e5054a03820d3c44c434ff9910cc24008e57f2`. The author is `/root@ckd-20261210-checkpoint05`. I am a distinct nonauthor and did not participate in deriving these corollaries. I reached this verdict without reading the other current reviewer's verdict. All required artifact hashes and this note's hash are bound in the receipt.

## 1. What is accepted

For one fixed real compact finite-frequency AR(2), its actual positive definite G, and its genuine adjacent initial state, every fixed positive physical tolerance has an eventually bounded retrospective first-hit depth under the original matched-row recursion. For every finite depth budget the actual minimum error approaches the corresponding ideal physical profile uniformly along the terminal sequence. Its extrema give the stated limsup and liminf integer brackets; outside the relevant equality levels the eventual integer budget is exact. The stated empirical frequencies hold under the zero-boundary-measure condition, and the finite-error comparisons remain valid for the displayed shrinking-tolerance certificates.

The error is the original Euclidean vector norm. The row denominator includes the diagonal, the prediction label head excludes the current label, and the residual recursion retains the diagonal drive. Defining D_T retrospectively does not give the predictor access to y_T. A first hit is distinct from an all-later threshold or a prescribed growing-depth schedule.

B3.4 and B3.6 remain PARTIAL. In particular this result does not prove arbitrary-joint-path convergence, monotonicity in depth, the least all-later depth, or an unrestricted shrinking-tolerance/adaptive-stopping classification.

## 2. Vector comparison and bounded first hit

I inspected B_METRIC_ORBIT §§3–6 and B2's actual state, kernel, closure, and causal recurrences. The relevant dependency is stronger than a scalar upper bound on total residual. Its displayed difference recursion is

`rho^(L+1)=(I-A_T)rho^L + D_A y + (P_T A_Haar-A_T P_T)f_L`, with `rho^0=0`.

The weighted maximum estimate therefore bounds `r_T^L-f_L(theta_T)` before a norm is taken. This justifies (1), including every vector component and cancellation, simultaneously over a finite budget. The same constants are independent of T and layer number within the stated bound; the geometric sum is nondecreasing in K. At K=0 the comparison is exactly zero.

The nontrivial-character sum decreases to zero by summable domination. Its use does not assume polynomial or exponential inverse-divisor growth. Exact relation identification is needed only for the asserted effective interface, not for qualitative existence at arbitrary fixed parameters. The ideal-layer supremum tends to zero by the physical half-order feature representation and the uniform analytic Fourier tail in the dependency.

Choosing one finite ideal depth with strict margin, followed by one late-prefix threshold at that depth, proves the eventual O(1) first-hit claim. These limits are taken in the correct order: epsilon is fixed first, then a finite K is selected, then T grows. The argument does not use a growing K to evade the exponential comparison factor.

## 3. Extrema, integer boundaries, and recurrence

The map taking a finite list of vector norms to their minimum is 1-Lipschitz in the maximum error. Hence the scalar minimum comparison (3) follows from the vector comparison. The weak inequality for success and strict inequality for failure in (4) have the correct directions. In the failure implication, every depth from zero through K fails at the same terminal slot and for the same physical tolerance.

The actual phase sequence visits every relatively open subset of its compact closure infinitely often. I checked the character/Haar proof in B2, including finite and disconnected closures. Continuity of the finite-minimum profile then gives both extrema in (5). No new initial phase or system is selected along the terminal sequence.

For the eventual integer budget, `U_K > epsilon` yields infinitely many genuine failures of budget K; `U_K < epsilon` yields eventual success by a fixed gap. This proves the bracket `K_le <= B <= K_lt`. Eventual boundedness makes the integer limsup equal to the least eventual budget. The analogous minimum-profile argument gives the liminf bracket. At equality, convergence of values to the threshold is insufficient to decide the inequality in finite prefixes.

I independently inspected the v01-to-v02 diff. It correctly clarifies that a plateau of U_K can leave several candidate integers, so the bracket need not consist of two adjacent values. The exact formulas and proofs were unchanged. The revision also removes any suggestion that an unrestricted new shrinking-tolerance task was part of the original frozen contract.

## 4. Distribution and degeneracies

The frequency formula is a valid squeeze by sublevel sets separated by a positive error margin, followed by a limit through continuity points of the pushforward distribution. The explicitly required zero boundary measure is indispensable: a finite orbit or a constant-norm ideal layer can put positive mass exactly at the tolerance. The manuscript retains these exceptions instead of asserting automatic convergence of the indicator.

The countable-union exception statement is sound because each real probability distribution has at most countably many atoms. On positive-dimensional components, a nonconstant real analytic norm square has null level sets. Since a minimum equal to epsilon requires at least one constituent level equal to epsilon, the listed constant-norm levels cover the possible positive-mass boundaries. The argument does not assert smoothness or analyticity of the minimum itself.

The zero-output case gives D_T=0. Tolerance at or above the actual uniform label bound also gives depth zero, including equality. Isolated zero labels are already included in the finite minimum at L=0. The main theorem assumes epsilon>0 and does not claim a complete zero-tolerance classification. No norm bound is divided by a possibly zero physical label.

## 5. Authentic equality witness and independent finite checks

I recomputed the witness directly from the actual alternating adjacent state and G. With `G=(log 2)/4 I_2`, the self-energy is `(log 2)/2`; the source kernel is exactly 1 at matching parity and 1/2 at opposite parity. The Haar row eigenvalue on the true alternating label is 1/3, so the ideal residual multiplier is 2/3.

For T=2n, the counts are n and n. The original one-layer recursion gives `2/3+2/(3n)=2/3+4/(3T)`. For T=2n+1, the counts are n+1 and n and give `2(n+1)/(3n+2)=2(T+1)/(3T+1)`. T=1 gives residual norm one. Both formulas lie strictly above 2/3 for every finite positive T. Thus the one-layer ideal equality cannot certify a real finite-prefix success. Fixed-depth convergence at layer two gives the eventually exact first hit two.

At epsilon=3/4, the even-slot condition is T>=16 and the odd-slot condition is T>=5. Therefore every slot from T=15 succeeds at one layer, and T=14 fails. This is the exact all-late one-layer start, not the first isolated successful slot and not an all-later-layer claim.

The author checker was run from an exact temporary copy because its normal execution writes its certificate. The generated bytes match the frozen certificate, and no author file was modified. It reports 388 finite exact checks. My separate symbolic count derivation and finite nonisometric-coordinate checker use a different implementation. All nine current required/manifest hashes match. These checks verify indexing and finite identities; the infinite conclusions rest on the comparison and compactness proofs above.

## 6. Decision and remaining parent scope

No blocking defect remains in v02. The accepted result supplies a useful same-system, same-tolerance necessary/sufficient budget interface, while preserving all equality brackets and the explicit quantitative error factor. It does not turn a fixed-epsilon first-hit statement into success on arbitrary deeper layers, and does not close either original parent.
