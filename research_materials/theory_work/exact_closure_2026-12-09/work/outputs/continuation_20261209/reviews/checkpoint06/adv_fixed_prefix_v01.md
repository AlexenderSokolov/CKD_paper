# Independent adversarial review: physical depth at a fixed prefix

Reviewer: `/root/review06_adversarial`. Role: `adversarial_review`. Date: 2026-12-10.

**Verdict: ACCEPT for every fixed finite T, including equality tolerances and repeated visible modes.** First invalid equation: none found. No growing-prefix contract is thereby closed.

Frozen proof: `outputs/continuation_20261209/Bpropagation_run06/fixed_prefix_depth_classification_v01.md`, SHA-256 `0228b3596f0b4cfd84b9a9264e4d5e2535661bffe069c49b72e9ee48f7f07e3d`. Author: `/root@ckd-20261210-run06`. I am a distinct nonauthor and did not participate in the derivation or any repair. I checked `B2.md` §5, the original B task/register, the historical constant-system comparison, and the prior growing-prefix first-hit result against the new body. The receipt binds the exact author and review files.

## 1. The actual target and the fixed-prefix boundary

The original two-head matched-row identity is r^(L+1)=(I-A)r^(L)+diag(A)y, starting at r^(0)=y. Because Q has diagonal one and A=diag(Z)^(-1)Q with the actual diagonal-inclusive row sums, the fixed point is exactly Q^(-1)y. The terminal source label remains unrevealed to prediction: writing the full y in the residual identity introduces no additional prediction information. T=1, L=0, and zero outputs are handled separately.

The difference propagated by M^L is the actual w=y-r*, not an arbitrary worst direction. The theorem concerns a fixed T. In particular its first-hit and all-later budgets are retrospective physical quantities; their dependence on T is unrestricted. It cannot resolve the existing growing-prefix Haar equality bracket or the general matched-row joint limit by exchanging limits.

## 2. Eigenvalue multiplicities and visibility

The strict positivity of all earlier kernel entries forces Z_t>1 for t>=2, leaving the diagonal value zero of M simple and all other values strictly between zero and one. The CRT polynomials modulo the complete characteristic polynomial produce the spectral projectors, including the simple zero projector. No diagonalizability is assumed. Even if the minimal polynomial has smaller powers, specifying the CRT residue class modulo the characteristic polynomial is unambiguous and valid.

On a generalized mu-space, the binomial expansion gives the exact coefficient of binom(L,k)mu^(L-k). The nilpotent term is applied before taking the physical terminal coordinate. Repeated diagonal entries can remain invisible if the relevant terminal vectors vanish. I specifically checked that the asserted effective degree uses the surviving vector polynomial, rather than the full algebraic multiplicity or the matrix spectral radius.

Combining identical bases after squaring is necessary: products can coincide with single eigenvalues, and vector inner products can cancel. The leading coefficient in the threshold polynomial need not have the same base or sign as the leading solving-error term. The body combines them before any comparison.

## 3. Finite crossings, equality, and decidability

For a finite sum of nonzero polynomials times distinct positive exponentials, the largest-exponent term dominates asymptotically after removal of lower bases, so the sum cannot be identically zero. Multiplying by a nonzero exponential preserves zeros and their multiplicities. Differentiation lowers the selected polynomial degree by one and does not eliminate the leading term of a distinct nonzero exponent. Rolle's theorem with multiplicities gives the dimension-minus-one bound on every finite collection of real zeros, hence on the whole line. The zero-expression branch and the separate integer L=0 branch are both needed.

I tested the cutoff argument at degree zero, no lower bases, and a lower base with a larger polynomial degree. After division by nu0^x x^d, the lower-degree terms at the top base are bounded by A0/x, and every smaller base is bounded by B0 x^k exp(-delta x). The constant Ck is the exact maximum of x^k exp(-delta x/2) on the nonnegative axis (with k=0 separated). Conditions (5) make the two errors at most |c|/4 each. The sign cannot change after the certified integer cutoff. A finite prefix search then separates isolated equality hits, first hits, and starts of permanent success. This depends on certified sign/equality information; the author expressly does not claim a general arbitrary-computable-real zero test.

For epsilon=||r_T*||, both eventual signs and the identically equal case are admitted. No monotonicity assumption is used to infer first success from a tail bound. The statement at epsilon=0 is also consistent: a zero threshold can only pass at an actual zero.

## 4. Solving error versus physical first hit

Exponential separation gives a matching vector asymptotic for the highest surviving base. The error norm follows by continuity at the nonzero leading vector. The expansion for small-tolerance depth uses log(C/epsilon) followed by +d log log(C/epsilon)-d log a, divided by a=-log(mu_*). Substitution in aL-d log L=log(C/epsilon) leaves a bounded error; rounding changes only the O_T(1) term.

An early exact zero invalidates a naive first-hit asymptotic even if the surviving tail is nonzero. The manuscript isolates this case and still obtains the all-later asymptotic from the eventual two-sided comparison. When the fixed-point terminal residual is nonzero, (8) is applied only to the solving error and threshold decisions are made using the squared physical residual. This distinction meets the fixed-prefix portion of the B3.4 contract.

## 5. Legal realization and independent algebra

For the stated three-cycle, the actual adjacent embedding has Gram 2I before applying G. The orthogonal companion maps each embedded state to the next, with physical output labels e2,e3,e1. The displayed G is positive on the orbit subspace and on its orthogonal complement and has prescribed orbit Gram log(2) times the integer matrix. Its lack of cyclic invariance makes it an actual nonisometric example. Conjugating both lag blocks by C and pulling back the metric keeps Q unchanged while producing the true transformed labels and the intended H norm. These are legal fixed systems, not different norms imposed after evaluating one physical experiment.

My independent checker proves the three-slot residual candidate satisfies the original affine recurrence **symbolically** for arbitrary depth, by treating v=3^(-L) as an indeterminate and checking the transition (L,v)->(L+1,v/3) together with the exact base case. It checks the nilpotent order, constructs the full six-dimensional metric, derives all three threshold-polynomial identities, and checks the polynomial inequalities used in the all-depth sign comparisons. In particular the true threshold success sets are {0,1,2}, all positive depths only, and the empty set, respectively. The latter example has a nonzero transient but no linear cross term in its squared norm.

The author checker also ran in an isolated temporary copy and reproduced the certificate byte for byte. All declared files and dependencies were checked before and after replay. The reviewer certificate is `adv_fixed_prefix_certificate_v01.json`.

## 6. Decision boundary

The exact classification holds at each fixed finite prefix in the declared original domain, with the supplied exact-real qualification. It is not a T-uniform bound, a source classification for exceptional phases, or a solution of B3.4/B3.6 as entire original contracts. Those parents remain PARTIAL, and no original closure count changes.
