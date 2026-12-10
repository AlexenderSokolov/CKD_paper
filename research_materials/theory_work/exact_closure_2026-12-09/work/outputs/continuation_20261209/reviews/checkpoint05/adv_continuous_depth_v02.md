# Independent adversarial review: continuous depth interface v02

## Decision and exact scope

**ACCEPT.** This is an independent mathematical review by `/root/review05_adversarial`, in the role `adversarial_review`. The coauthors are `/root/matched_joint` and `/root@ckd-20261210-checkpoint05`; neither is acting as this reviewer. I did not read another current reviewer's verdict before reaching this decision and did not edit author artifacts.

Reviewed proof: `outputs/continuation_20261209/Bjoint_completion/continuous_depth_interface_v02.md`, SHA256 `d943bb9418d292b146b0cd277fb41906107c85fae240350f58b8b708af673c18`. The accompanying receipt binds the exact required dependencies, manifests, original questions, and these notes. All eleven current required artifact hashes were independently verified. I also independently compared v01 and v02: only the authorship/version paragraph changed; the mathematical text did not change. The earlier proof hash is `7b4fd37e344ed177c32be134dccb6ac164358bc2001e353dbba34da5d2e68b50`.

The accepted claims are the uniform comparison between the original physical residual at integer depth `floor(s)` and the specified continuous-depth residual, the equivalence of their arbitrary joint convergence assertions, the exact dual row energy identities, and the exact input-output/covariance representation. The implication from equation (19) is conditional. Neither (19), nor the original arbitrary-joint-path assertion, nor a physical counterexample is proved here. B3.3-universal and B3.3-paths remain partial; the original parent closure count is unchanged.

## 1. Actual system, coordinates, and target

The manuscript fixes one genuine compact finite-frequency real AR(2), its actual metric G, its initial state, and its physical output. It keeps the original physical row denominators Z. In particular the normalized matrix is `A = S^{-1} A_phys S = diag(Z)^{-1} Q`, not a matrix with normalized-Gram row sums substituted for Z. The physical relation uses `S = diag(sqrt(kappa_t))`; compactness bounds this gauge and its inverse uniformly.

The source correction is retained exactly. The proposed continuous residual is `r* + exp(-s A_phys)(y-r*)`, with the original fixed point and the original target. Differentiation gives the stated inhomogeneous ODE because `A_phys r* = diag(A_phys)y`. This is a comparison function for the same matrices, not a change of algorithm. Similarity also transfers the matrix exponential exactly. These distinctions remain valid when kappa is nonconstant; no isometry or special arithmetic is assumed.

## 2. Uniform logarithmic coefficient bound

I checked the new coefficient bound rather than treating it as a consequence of the small adjacent increments alone. The required resolvent identity and bounded boundary response are the actual-system interfaces in the accepted `layer_modulus_v02.md` and its dependencies. In the boundary parameter `p=-1/2+iv`, the Jacobian combined with `1+p` gives the stated `dv/p` integrand, up to the harmless orientation and constant. Subtracting the zeroth coefficient is essential to obtaining an absolutely integrable bound uniform in the prefix.

On the unit circle, `w^{-1}-1=1/p`, and telescoping yields `|w^{-n}-1| <= min(2,n/|p|)`. On a bounded v interval, `|p| >= 1/2`; outside it, `|p| >= |v|`. The resulting absolute integral is bounded by a constant times `1 + integral_1^infinity min(1,n/v) dv/v`, hence by `1+log(2+n)`. This estimate holds for every terminal prefix T, not merely for T tending to infinity. At each finite prefix the coefficient formula is an exact resolvent formula, and the subtracted integrand supplies the uniform integrable bound. The bounded original input handles n=0. There is no unsupported exchange of a uniform limit with a conditionally convergent integral.

## 3. Poisson tails and uniform removal of averaging

Equation (7) is an exact finite-matrix identity because `A=I-M`. Its series is absolutely convergent for each finite prefix. It requires no stochastic physical algorithm. Put `l=floor(s)`. On `N_s >= l/2`, every index in the telescoping path between N_s and l is at least `floor(l/2)`. The accepted all-T increment envelope therefore gives equation (8). This inequality also applies when N_s is arbitrarily larger than l; it does not restrict the upper tail to a central-limit window. The exact Poisson first absolute deviation bound `E|N_s-l| <= sqrt(s)+1` controls the whole upper tail at once.

On the remaining lower tail, both coefficient indices are at most l, so the new logarithmic coefficient bound gives a uniform `O(log(2+l))` bound. The Markov estimate on `2^{-N_s}` has the correct sign and constant: its expectation is `exp(-s/2)`, and the threshold contributes `exp(s log(2)/2)`. The result is exponential decay with `c=(1-log 2)/2>0`. Thus the displayed envelope in (10) tends to zero uniformly over all T. Neither a fixed-T norm bound with uncontrolled T dependence nor a missing broad-tail estimate is being used.

The all-T source correction is another nontrivial quantifier issue. The accepted stability statement only gives `q_T -> 0` as T grows. The manuscript correctly separates the large-T tail from the finitely many bounded prefixes. In the tail, the exact Poisson identity bounds the continuous propagated correction by q_T, while the discrete propagated correction is already bounded by q_T. At each bounded prefix, A_phys has strictly positive diagonal eigenvalues `1/Z_j` and M_phys has eigenvalues in `[0,1)`. Possible triangular Jordan terms do not obstruct decay. The maximum over a finite set of such prefixes tends to zero. This proves uniformity over every T rather than silently replacing a late-T statement by an all-T assertion. At T=1, for example, the full residual can remain equal to its fixed point; the theorem compares the two residuals and does not assert that either vanishes at that fixed prefix.

Bounded physical scaling then proves (2). Taking real depth s=L proves one direction of the joint-path equivalence; using `floor(s) -> infinity` proves the other. The equivalence keeps the same fixed physical system, phase, metric, and output. It does not prove either joint convergence assertion by itself.

## 4. Independent derivation of the weighted dual identity

I independently checked the row orientation, denominator index, signs, and endpoint terms. For the ordinary row `m=e_T^* exp(-sA)`, causal multiplication gives

`m_j' = -sum_{k>=j} m_k <f_k,f_j>/Z_k = -<K_j,f_j>`.

The denominator in K_j is Z_k, as required by the row normalization of A. With `D_j=m_j f_j/Z_j`, differentiation gives `D_j'=-P_j K_j/Z_j`. Consequently `E_a'=-2 sum_j a_j <D_j,K_j>`. The identity

`2<D_j,K_j> = ||K_j||^2-||K_{j+1}||^2+||D_j||^2`

and finite summation by parts produce exactly equation (13). The first endpoint is `a_1||K_1||^2`, and the other endpoint vanishes because `K_{T+1}=0`. Nonnegative nondecreasing weights make every dissipation term nonnegative. The initial energy is `a_T/Z_T`, since only D_T is nonzero initially and f_T is unit length. At every fixed finite prefix, positive diagonal spectrum implies decay of the exponential and hence vanishing final energy. This validates the exact equality (14), including both specializations in (15). The identities are more general finite algebra, but their application in this packet uses the actual physical Z and actual unit features.

I also checked (16): lower-triangular Q with unit diagonal satisfies `Q+Q^*=I+Gram(f_1,...,f_T)`. It therefore gives the stated accretivity in the Z-weighted norm. This is not a claim that the same expression is the unweighted physical norm; the manuscript explicitly retains S in the physical conversion.

## 5. Covariance representation and the conditional dense-class argument

Finite rearrangement of the sums gives the input-output identity (17) with exactly the K_j above. Expanding `sum_j ||K_j||^2` counts the overlap of two suffixes as `min(k,l)`, so the covariance matrix has entries `min(j,k)<f_j,f_k>/(Z_j Z_k)`. The proposed vectors give an explicit Gram representation, proving positivity. Equation (18) uses the ordinary Euclidean transpose, correctly matching the ordinary row m; it is not the Z-weighted adjoint from the norm discussion.

If (19) is separately supplied, Cauchy-Schwarz gives `|sum_j <G_j,K_j>| <= sqrt(T) sup_j||G_j|| sqrt(sum_j||K_j||^2)`, hence a terminal bound with a constant independent of T and s. I inspected the accepted dense approximation in `prefix_maximal_v01.md` and the already-proved dense-part consequences in `sandwich_reduction_v01.md`. The decomposition is for the same actual physical input after the declared normalization. For each fixed approximation, its A d and e parts have uniform bounds and converge jointly for all diverging integer depths. Their exact Poisson averages therefore also converge jointly: the bounded-depth tail has vanishing Poisson probability, and the rest is controlled by joint convergence. This argument does not apply the new physical comparison theorem to an arbitrary auxiliary input without proof. The small remainder is controlled by the hypothesized pointwise bound, after which its approximation size can tend to zero. Physical scaling and the accepted source correction finish only this conditional implication.

The manuscript correctly stops at that point. The integral of the covariance terminal expression is bounded by T/Z_T, which is a fixed-system constant. This does not yield an `O(1/T)` bound at each specified depth, does not establish a Loewner sandwich, and does not imply the original universal convergence assertion. No such inference is hidden in the dense-class step. Equation (19) is an optional sufficient route, not a newly imposed necessary condition or an added original contractual obligation.

## Evidence and unresolved obligations

This verdict is analytic. No new finite numerical experiment was needed or used as evidence for an infinite uniform limit. Hash checks certify the exact reviewed bytes, not the truth of the theorem. The earlier accepted layer-modulus proof and its actual-system interfaces were independently reviewed in this reviewer's separate bound receipt; the other listed interfaces were inspected at the statements and arguments used here.

No blocking defect was found in v02. The original general matched-row arbitrary-joint convergence problem, or a genuine fixed-system counterexample, remains open at this packet's boundary. The pointwise covariance bound (19) and any claimed stronger operator inequality require independent proof or disproof. Nothing in this acceptance promotes either original parent.
