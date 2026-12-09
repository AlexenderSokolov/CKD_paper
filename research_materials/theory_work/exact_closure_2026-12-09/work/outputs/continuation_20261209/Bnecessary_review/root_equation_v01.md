# Independent equation audit of the physical source and necessity subtheorems

Reviewer: `/root`. Author: `/root/review_bfixed_full`. I did not participate in these three author proofs. This audit accepts their stated subtheorems and does not close B3.4 or B3.3-paths. The linked JSON receipts bind the exact author texts, dependencies and independent calculation.

## Permanent termination and the fixed-prefix physical floor

I independently derived the first nonzero source transient from the strictly lower physical matrix H=Q-I. Invertibility of the conservative companion implies that the first nonzero next-output label is y_s with s in {1,2}. The first nonzero entry of y-r* is Q_{s+1,s}y_s. At the maximal nonzero power T-s-1 there is exactly one increasing path to the terminal slot, giving the stated nonzero product. At power T-s every path has disappeared. Consequently T-s is the exact **all-later** equality threshold. Earlier isolated zeros are not excluded. The independent swap-companion example in the adversarial note supplies an actual early hit followed by a miss, so substituting “first exact hit” would be false.

Writing each adjacent kernel as exp((u_i-u_{i-1}-||w_i-w_{i-1}||^2)/2) telescopes the endpoint terms. The squared displacement is a finite trigonometric polynomial. Its sum equals (T-s)D+O(1) on each fixed system, including resonant frequencies; the nontrivial finite geometric sums have finite system-dependent constants. The zero mean-square displacement case is precisely a constant orbit. This proves the last nonzero transient's exponential behavior, not an arbitrary positive-tolerance necessity statement about the total residual.

For the generic rotating family I checked the analytic dependence at each finite prefix and layer and the nonzero constant-orbit boundary value. Removing the countable collection of nontrivial analytic zero sets gives the claimed generic first-equality property. It does not remove the explicitly allowed exceptional parameters.

For a fixed physical prefix, the actual matched-row matrix has positive real eigenvalues 1-1/Z_t after its zero eigenpart. The primary polynomial projections give a finite sum of vector polynomial-exponentials for the transient. Squaring the **total** residual introduces both its cross term with r* and all products of transient eigenvalues. These bases must be merged before selecting the largest surviving base. If the leading coefficient is positive, solving D L^k theta^L approximately equal to the positive excess above the floor gives the stated log(1/nu)+k log log(1/nu) formula divided by -log theta. A negative leading coefficient instead gives eventual approach from below and a bounded all-later tolerance threshold. I checked the separate zero-polynomial case and the absence of a general exact-real equality oracle. The physical two-slot examples have the three advertised signs at q=1/2,3/5,3/4.

## Aperiodic convolutional paths

The precise physical class is a fixed collection of real rotating planes with the stated orbit-isometric actual metric. Its kernel coefficients q_k are positive, uniformly bounded below, and have a positive Fourier measure with a strictly dominant DC mass. This class is narrower than arbitrary actual G; the acceptance retains that restriction.

I rederived the source generating function (-1)^L[z^(T-1)]H(z)^L V_j(z). At a fixed linear slope c in (0,1), the positive increment law q_k s^k/H(s) has span one and nonzero variance. Its mean equation is s H'/H=1/c. The local central limit estimate therefore gives the nonzero physical multiplier V_j(s), T^(-1/2) prefactor and exponent Lambda(c). The derivative Lambda'(c)=log H(s_c) is strictly decreasing. Lambda is positive near zero and negative at one, so its unique interior zero is on the falling branch. A logarithmic displacement from that zero changes the polynomial exponent by a D*, including the half-power critical displacement. At the critical slope the dyadic mean-square statement uses the square summability of r*; it does not incorrectly assert a pointwise r*=o(T^(-1/2)).

For sublinear positive powers I checked the varying saddle law: q_k>=q_min supplies a fixed geometric mixture and hence a uniform off-central characteristic-function bound. The third moments after scaling by 1-s are bounded. The condition L>=C log T makes the exponentially small outer characteristic integral negligible relative to the central scale, while every positive power eventually satisfies it. Its coefficient lower bound diverges. The source fixed point tends to zero, so it cannot cancel that physical divergence.

For fixed and logarithmic depths, the additional atom-gap condition is essential. The two specified Gaussian-prime ratios are multiplicatively independent and give an exponential lower bound on truncated distinct-atom separations, which satisfies that condition. I checked the two leading atom contributions, the absolute Cauchy bounds, the nonleading-atom suppression, and the extra logarithmic factor at c log(w_0/w_j)=1. This equality belongs to the DC-dominant case. The separately tuned logarithmic-logarithmic crossover is not claimed. Floors change bounded factors only in the stated fixed-slope and critical-displacement estimates.

## Arbitrary actual metrics at shallow source depth

For the third proof I checked the induction based on weighted orbit averages of q(theta,phi) f_k(phi). Uniformity in the query follows from a finite continuous net or finite character approximation. Partial summation gives the factorial and the uniform late-slot error. Source convergence removes the initial r* term.

The operator K is symmetric and positive on the physical pushforward of dmu/kappa. Its Fock expansion and density of polynomials make its quadratic form strictly positive on the nonzero actual linear label. Jensen applied to the label's positive spectral measure gives ||K^k y||^2 >= ||y||^2 lambda_0^(2k). Thus no unphysical sign-definite label is substituted for the actual outputs.

For the polynomial divisor subclass I rederived the bounded **sum** discrepancy and the induction

    ||k! g_k(t)-t^k f_k(theta_t)|| <= A_1 D_1^k t^(k-eta).

The previous error costs at most 2 q_max A_1 D_1^k, and the new discrepancy costs at most (k+1)(2C+1)YS^(k+1). The choices D_1>=4q_max, D_1>=2S and A_1>=(2C+1)YS leave the required slack. At k=floor(c log t), both the coefficient error and the empirical square-mean error are negligible for the strict c<c_0. A sufficiently long constant-depth plateau exists in every late dyadic window. This gives a diverging actual output on at least one slot of each such window, not every slot.

**Finite-orbit clarification:** the phrase “rank zero” in the discrepancy paragraph is accepted only as zero ambient phase variables / a one-point orbit. A nontrivial finite orbit has nontrivial finite-order characters and can have nonzero discrepancy on an incomplete period. Those characters must remain in the displayed character sum. This is the same reading expressly stated in the independent adversarial receipt; none of the accepted conclusions assumes their discrepancy vanishes.

## Computational evidence and limits

I read the author's rational exponential enclosure, positive-series saddle bracket and finite physical recurrence tests. The alternating exponential series is used at arguments at most one half, with outward grids before and after its sixteenth power. The positive tails bound both H and its first weighted derivative. I replayed both the author script and the independently written adversarial script: both outputs agree byte for byte with their bound JSON certificates. The independent script uses different Chebyshev recurrences, reciprocal positive Taylor enclosures, truncation length and saddle bisection, and certifies 0.165<c*<0.166. Its direct physical tests also cover delayed labels, the three floor signs and a nonconvolutional shallow example.

No finite test proves the infinite asymptotic statements; their proof is the analysis above. The remaining general nonconvolutional path classifications, equality or larger logarithmic slopes outside the stated class, and growing-prefix matched-row necessary rates are not accepted by this audit.
