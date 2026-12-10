# Adversarial review: critical-exponent frozen family, version 02

Reviewer: `/root/review05_adversarial`. Role: `adversarial_review`. Date: 2026-12-10. Verdict: **ACCEPT, scoped subtheorem only**.

The reviewed manuscript is `outputs/continuation_20261209/Asharp_completion/sigma2_frozen_family_v02.md`, SHA-256 `b2dd18afb12bf02d0cfe89ae45601629a97e922de91f12c30946b2e11127c203`. Its author is `/root/radical_arithmetic`; the v02 editor `/root@ckd-20261210-checkpoint05` is also excluded from the reviewer set. I did not participate in deriving or authoring the result. I did not read the other current reviewer's verdict before reaching this decision. The companion receipt binds this note, every required packet/dependency byte, and the independent finite checks.

## 1. Exact accepted scope and original contract

I compared the statement with the frozen A-L2.3 register entry and task A §10.1. For each single legal tuple with the displayed geometry, output dimension two, exponent exactly two, and `0 < kappa <= 2^-472`, the original physical family is nonempty and its supremum of `D_N^2/V^2` is comparable to `M_N^4/N` at every sufficiently large integer N. The comparison concerns the original squared visible Hilbert–Schmidt error under chronological, unit-gain, zero-initialized source updates with true labels.

The quantifier order is essential and is correctly preserved: the bounds defining the family and the common arithmetic constant are fixed first; the complete witnessing member can then be chosen separately for the requested integer N. The construction does not prove that one fixed member has this lower bound at all large integers. Although the actual B and G can vary when a new member is selected, neither changes during that member's trajectory. Zero visible target is excluded only from the ratio and has zero visible error.

This is a sufficient region of A-FAMILY. It does not classify all legal nonempty tuples, decide the prescribed radical critical constant, or determine the radical valley exponent. A-L2.3 remains PARTIAL.

## 2. External quantitative theorem and uniform constant

I independently hashed the supplied primary PDF `An_1203_2996v1.pdf`: 206836 bytes, SHA-256 `8bfd44f692e6cfefb9c4f7261094234d9f957d8ea379f5db6b5dbfe460ce282e`. I read its pages 4–5 with text extraction and visually inspected page 4. Equation (3.2) contains the exponent `-2-3/t^2`; it is not a different power of t. Equations (3.3)–(3.7) and Proposition 3.1 provide a regular subtree whose nested intervals avoid all the forbidden rectangles. The manuscript uses this quantitative construction, not only the qualitative winning theorem.

At s=t=1/2, R=256 and l=7/120, the third minimum entry is `2^-115`, below the other two entries uniformly over every line parameter satisfying the stated one-dimensional bound. The initial interval and its closed half interval are fixed independently of N. Thus the chosen limiting points all have the same simultaneous constant; their existence need not be algorithmically effective for this theorem.

The v01 sentence concerning reduction of a nonprimitive triple had its direction reversed. I reported it independently. I inspected the v01-to-v02 diff: the substantive correction is the explicit identity in which the unreduced normalized errors are multiplied by `d^(1+s)` and `d^(1+t)`. That gives the claimed all-denominator consequence. No subsequent estimate, theorem, or scope was changed. The v01 bytes remain preserved.

## 3. Transference and the entire arithmetic range

I checked the determinant-one lattice argument, including the zero-denominator case. For a primitive lattice vector v, the covolume of the perpendicular dual-plane lattice is its Euclidean length. The planar area pigeonhole argument supplies a nonzero dual vector of length less than `2 sqrt(|v|_2)`. With the diagonal scaling in the manuscript, the original short vector has sup norm at most rho, so the dual-vector bound is strictly below `3 sqrt(rho)`.

If its temporal denominator q were zero, the nonzero integer spatial coordinate would require `T < 3 sqrt(rho)`. But `T/sqrt(rho)=u^(-1/2)>3` on the chosen branch. Hence q is nonzero. The simultaneous bound then gives `c0^2 <= |q|e^2 < 27 H sqrt(u)`, and passage to the endpoint yields the claimed dual lower bound. This also excludes an exact integer relation; it is not a finite-height test.

The fixed integer coordinate transformation has height at most twice the original height, so its squared loss is four. The final constant is `2^-460/2916`, strictly greater than `2^-472` by the exact factor `1024/729`. The margin includes the allowed equality `kappa=2^-472`.

For the continued-fraction construction, I checked every category of successor denominator: ordinary digits 3, the first inserted digit, and the large digit q. The global bound `s'+s <= 2s^2` applies at every convergent denominator at least three, including the infinite tail. Best approximation fills the integers between convergents. The exceptional integers one and two are covered separately by `3/10 < xi < 1/3`. Thus the line parameter is controlled at all denominators with a constant independent of the chosen N; checking only the designed resonance would not have sufficed.

## 4. All-integer factorial scale and authentic physical witness

The greatest factorial index q0 exists for every sufficiently large requested integer N. Its adjacent ratio gives `q0 ~ M_N/2`. The auxiliary denominator m is of order sqrt(q0), so the inserted denominator q differs from q0 by only `O(sqrt(q0))`. Consequently `log(N/B_q)=o(q)`, uniformly across every integer between successive factorial thresholds. There is no hidden subsequence selection.

The companion blocks and actual metric satisfy `C_i^T G_i C_i=G_i`. I rechecked this algebra independently, together with

`(2c,-1) G_i^(-1) (2c,-1)^T = 1/(1-c^2)`.

The allowed angle interval places the metric eigenvalues inside `[1/8,2]`, the whitened radii inside `[1,sqrt(3)]`, and the physical readout norm below the stipulated bound. The genuine adjacent initial state is `(x1,x0)` with x0=0. The labels are the actual next coordinates of the stated AR(2), and their nonzero physical frequency coefficients make V positive.

The Bessel bounds are uniform over the entire fixed radius interval. At its two endpoints, the logarithmic factorial mismatch `o(q)` is dominated by the exponential factors `(1/2)^(2q-1)` and `(3/2)^(2q-1)`. Continuity therefore supplies the required radius at each N while remaining inside the same frozen class.

## 5. Physical numerator and full-spectrum dependency

I inspected the accepted full-spectrum proof at the interfaces actually used: its uniform zero/radial formula, Hardy-tail lower bound, and fixed-class upper bound. Its background sum b_k is a **finite** box sum through height 6K. Consequently the manuscript's `O(q^2)` inverse separation in the remaining background is legitimate; it is not a claim of uniform separation from every infinite-spectrum atom. The factorial remainder outside the box is controlled by the accepted zero theorem.

For the small-index part of the background, the common dual condition and the uniformly bounded Bessel second moment yield a bounded remainder after removal of the target pole. The tail beyond `floor(log q)` is factorially small even after multiplication by q squared. This establishes `|b_k|` comparable to `t_k^(-1)` with constants independent of the slice point.

I also checked the normalized physical coefficient calculation in (21). Since the two reciprocal sine squares lie in `[1,4]`, the chosen coefficient has squared ratio at least `p1/10`, and `p1 >= e^-6/2`. Other physical poles have uniformly separated angles by the common arithmetic condition on bounded coefficient differences. Their entire vector contribution is O(V), so it cannot cancel the diverging chosen physical pole. This checks the true target, not an arbitrary bad operator direction.

The selected zero has `delta_k` comparable to `p_k t_k^2`, while `Np_k=q^4` and `t_k` is comparable to `q^-2`. Thus `N delta_k` stays bounded, and one actual zero in the true Hardy-tail lower bound already gives `D_N^2/V^2 >= c q^4/N`. Together with the accepted uniform upper bound this proves precisely the asserted envelope.

## 6. Evidence and remaining limitations

The v02 constant checker was replayed independently; its stdout equals the frozen certificate bytes. All 15 current packet, manifest, and local-dependency hashes match. The independent review checker additionally verifies the conservation and readout identities and the exact constant margin. Those computations certify finite algebra and byte bindings only. The infinite arithmetic assertion comes from the cited quantitative subtree theorem plus transference; the all-integer rate comes from the proof just reviewed.

No blocking defect remains in v02. The acceptance does not extend the arithmetic constant beyond the displayed sufficient value, relax any geometry restriction, establish an effective numerical N threshold, or promote the parent closure count.
