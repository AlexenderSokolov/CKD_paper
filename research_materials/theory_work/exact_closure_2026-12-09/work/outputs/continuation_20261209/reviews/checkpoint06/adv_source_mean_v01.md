# Independent adversarial review: arithmetic-free nonzero Perron mean

Reviewer: `/root/review06_adversarial`. Role: `adversarial_review`. Date: 2026-12-10.

**Verdict: ACCEPT under the stated condition m_phys != 0.** First invalid equation: none found. The source theorem is uniform over starting phases of the fixed closure and applies to every schedule L->infinity, L/T->0. It does not classify the remaining zero-Perron-mean systems.

Proof: `outputs/continuation_20261209/Bsource_run06/perron_mean_arithmetic_free_v01.md`, SHA-256 `05ba9b2ab5cf9d1b6aaa08b9ce264fd431a03297669da1a43a474b89c77f2d9b`. Author: `/root/source06`. The separate entrance-zero authorship addendum explicitly retains this sole authorship. I did not participate in either derivation or edit any frozen input. The receipt binds every manifest artifact, dependency, independent check, and this review.

## 1. Protocol and prior transfer hypotheses

The original source iteration has strict causal kernel H, r^(L)=sum_{j=0}^L(-1)^j H^j y, with N=T-1 available history labels. Its Gaussian conjugation contributes the terminal factor exp(u(v_T)/2) and the first mark exp(-u(v)/2)y(v). Expanding chronological subsets gives the signed coefficient (3), including the empty-subset term and the factor 1/(1+x). This is not a positive-subset count substituted for the signed physical vector.

I checked the actual input proofs: `generic_phase_all_powers_v01.md` §1 uses only a strictly positive real kernel lower bound, bounded analytic continuation under common phase displacement, and a block length of order 1/x. Its small-sector block estimate is independent of the cohomological inverse used in the later sections. In particular, the projected ratio oscillation contracts by at least a common-mass factor, and the block quotient derivative is strictly below one in a small total-variation neighborhood. The resulting phase strip, relative-activity disk, and exponentially decaying finite-future error are uniform for fixed system data. A finite component changes neither the real contraction nor the complex translation in continuous coordinates. One must retain the actual generating step across components, as the new manuscript does.

I also checked `all_powers_weak_metric_v01.md` §4 directly. The site-toggle odds lie between a²x and x/a, including boundary insertions. An occupied left and right flank isolate a central block and prevent switching of the first selected mark. Conditional probabilities of central counts zero and one are bounded below, producing true characteristic-function decay over the whole circle, with no prefactor in the unmarked case. This gives the variance lower bound. The arbitrary-kernel block log bound supplies its upper bound and higher derivative bounds; no smallness of G from the older paper is imported into the general theorem.

## 2. Compactness cannot by itself identify the limit

The plausible failure mode is to confuse invariance of a test's limiting phase function with invariance of the measure against the rotation. They are different. The proof first extracts one common subsequence for a countable dense trigonometric test set using equicontinuity on the real closure. For a finite cyclic component, compactness is immediate there; the phase strip is needed on the torus factors. For each selected test, (5) makes the limiting continuous function invariant under the generating step and therefore constant on the entire closure, not separately arbitrary on different components.

The probability norm-one bound extends the limiting functional from the dense set to all continuous tests without exchanging a countable family with an uncontrolled limit. A finite net gives uniformity for compact test families, in particular the source-indexed kernels. Thus D_x converges uniformly along the same subsequence.

The decisive step is the exact integrated balance (9). The Haar integral of the difference in (5) vanishes at each positive x before taking the limit. Dividing the identity by x is legal and does not require differentiability at x=0. The resulting equation mu K=d mu has d>=a>0, implies a continuous strictly positive density by symmetry, and identifies d with the largest eigenvalue by testing against the positive top eigenfunction. Strict positivity and compact self-adjointness give the stated simplicity. This shows every subsequential limit is phi m, proving the full uniform limit without any quantitative small-divisor estimate.

## 3. Very slow depth growth and cancellation

The mean-L tilt exists uniquely once 0<L<N, automatic eventually. Uniform site odds give x comparable to L/N and hence Nx comparable to L, even if L grows more slowly than log T. Positive coefficients of A_N and the guarding-block estimate yield V comparable to L. The analytic relative-activity disk bounds derivatives in log x, not ordinary derivatives at zero, which is exactly what the rescaled Cauchy arc needs.

At t=q/sqrt(V), the mean-centering term cancels the linear log coefficient and the cubic remainder is O(|q|³/sqrt L). The finite-terminal normalized error is exponentially small in L. Since the limiting vector is nonzero, **there is no inverse power of x in this comparison**. The marked far arc becomes O(sqrt L exp(-cL)) after rescaling, still negligible for arbitrarily slow divergent L. The small arc has a uniform integrable Gaussian majorant, and bounded scaled intervals have uniform convergence. This justifies the uniform vector equivalent (17), with its 1/sqrt(2pi V) normalization. No appeal to pointwise convergence alone is needed for the supremum over v.

A fixed real output direction with positive dot product against m_phys then certifies noncancellation in the physical norm. The bounds 1<=A_N<=(1+x)^N and x comparable to L/N give log A_N=O(L), while L log(T/L) dominates L+log L. Switching N=T-1 to T costs O(L/T)=o(1). This proves both the rate one and eventual failure of each fixed positive physical tolerance under the stated hypothesis. For L fixed or L/T approaching a positive constant these estimates are not asserted.

## 4. Physical examples and remainder bookkeeping

A nonzero constant physical coordinate gives a nonzero Perron mark by positivity; the other coordinates may change sign. In the two-coordinate example, the lagged state and true label obey the displayed conservative AR(2), with a separate positive conserving witness. The actual metric gI is nonisometric because U has a nonzero second harmonic. Both true output coordinates have zero Haar mean, so the example tests a nontrivial distinction between ordinary DC and the weighted mark.

The Gaussian derivative at g=0 is -||z(d)-z(v)||²/2. Since the mean of z is zero, subtracting the average from K1 applied to the constant gives 1-U/2. Multiplying the normalized eigenfunction by the physical gauge gives the first-order weight 1-U. The Taylor remainder of the kernel is at most 32g²; the centered equation gives 320g², the reciprocal eigenvalue estimate gives 656g², and the gauge product error is strictly below 661g² in the specified range. At g<=1/8192, the negative first-order margin exceeds 1/8. The explicit irrational example is a fixed Liouville number because truncating the factorial series gives rational approximations of unbounded order; the added rational offset remains fixed.

My independent checker uses exact eight-node trigonometric quadrature to construct the **full first perturbation vector** from the pairwise squared-distance kernel, then tests the true output derivative. The integrands have degree at most six, below the grid aliasing degree. It separately checks three rational normalized first-step balances for signed vector tests. The finite exact result and the temporary author replay both passed; the author certificate was byte-identical. The independent record is `adv_source_mean_certificate_v01.json`.

## 5. Original coverage

The theorem handles arbitrary arithmetic and arbitrary actual SPD G for every phase of each fixed closure **only when its actual Gaussian Perron mean is nonzero**. Uniformity is over starting phases, not across all kernels or all admissible systems. The remaining zero-mean exceptional phases, the other prescribed paths, the matched-row joint question, and the full B3.3-paths/B3.4/B3.6 contracts are not closed. The original count remains unchanged.
