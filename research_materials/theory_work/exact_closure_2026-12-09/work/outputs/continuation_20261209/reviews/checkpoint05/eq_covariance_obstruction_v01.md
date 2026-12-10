# Independent equation review: covariance obstruction v01

**Verdict: ACCEPT, solely as the stated finite counterexample to constant-one whole-matrix Loewner contraction.**

Reviewer: `/root/review05_equations`; role: independent equation review; date: 2026-12-10. The sole author is `/root/matched_joint`. I did not participate in constructing the system or test vector, derive this result for the author, or edit the frozen packet. This appendix is distinct from the jointly authored continuous-depth manuscript.

Reviewed proof: `Bjoint_completion/covariance_obstruction_v01.md`, SHA256 `05802242b57bc62de8d8cb46daa09c651911b128c5d6afe24d821ac92fe15106`. All five listed dependencies and all six author-packet files match their exact recorded bytes. I also checked the original depth contract and the accepted continuous-depth interface against the normalization used here.

## 1. Actual physical realization

The specified cyclic permutation P is orthogonal. The true companion matrix with blocks 0, P^2, I, 0 is consequently orthogonal on the full 24-dimensional state space. Starting from x_0=e_12 and x_1=e_1, the recurrence produces x_t=e_t with cyclic indices. The period is exactly 12 because the first coordinates are distinct basis vectors over a complete cycle. The actual label is P^2 x_(t-1)=e_(t+1), as required by the original AR(2) contract.

The state columns z_j=(e_j,e_(j-1)) satisfy Zcal^T Zcal=2I. Therefore, for v=Zcal u, the actual metric G=log(17/16)(I+vv^T/2) is positive definite: log(17/16)>0 and the rank-one correction is positive semidefinite. Multiplication gives z_i^T G z_j=2 log(17/16)(delta_ij+u_i u_j), with exactly the factor two stated in the manuscript. This also establishes that the kernel is the actual exponential kernel of this fixed system. The metric does not preserve the orbit norm: the first two squared norms divided by log(17/16) are 20 and 4. The original task permits an actual metric different from the system's conserved metric, so this is within its domain.

My independent checker reconstructs the companion matrix, all 12 state vectors, their labels, the 24-dimensional rank-one metric, and all 144 exponents directly. It verifies these identities exactly rather than assuming the displayed kernel formula.

## 2. Original denominators and gauge

The diagonal kernel values kappa_j and causal row sums Z_i=sum_(j<=i) K_ij/kappa_j match the unchanged physical contract. The diagonal term equals one, so each Z_i is at least one, and every row of A_phys sums to one. These were checked with exact fractions.

Here sqrt(kappa_i)=(17/16)^(1+u_i^2) is itself rational. Thus the entire conversion to unit-feature coordinates can also be checked exactly. I independently formed the normalized Gram entries K_ij/(sqrt(kappa_i)sqrt(kappa_j)), verified their diagonal is one, and verified entry by entry both A_phys=S A S^(-1) and C_phys=S C_T S. The min(i,j) factor uses one-based indices throughout. The covariance congruence and the ordinary Euclidean transposes in equation (7) are correct. No weighted adjoint or normalized row sum is substituted.

## 3. Exact sign and its implication

The author replay uses only standard-library rational arithmetic and exits successfully. Its stdout matches `covariance_obstruction_certificate_v01.json` byte for byte. I additionally wrote a separate checker that does not import the author script. It computes the quadratic as

    2 (A_phys^T q)^T (C_phys q)

rather than constructing the author's full derivative matrix. It confirms the strict rational inequalities

    -964/1000 < q^T(A_phys C_phys+C_phys A_phys^T)q < -963/1000.

The same check in normalized coordinates, using S q as the test vector, gives exactly the same rational number. The independent output retains the complete reduced numerator and denominator. Their combined fraction has SHA256 `224104f4f03ca50e2eccb3b68babdc51468acebdb3bdacf8583d1af6df2c6c08`. Both the author and independent replays were repeated successfully without changing frozen files.

For the fixed physical matrices, the scalar semigroup difference in Section 3 is analytic in s, is zero at s=0, and has derivative equal to the negative of that strictly negative quadratic. Its derivative is therefore strictly positive. It follows that the scalar difference is positive for every sufficiently small positive s. Congruence by the invertible S transfers this violation to the stated normalized Loewner inequality. This is a rigorous finite counterexample, not a floating-point eigenvalue observation.

## 4. Exact scope

A Loewner inequality must hold for every test vector. The supplied q may therefore be an arbitrary nonzero integer vector; it need not be a physical output label. The manuscript correctly makes this distinction. The genuine physical realization is needed to place A and C within the original domain, and it is supplied.

The disproved statement has constant exactly one, concerns the whole matrix, and quantifies over all nonnegative continuous depths. One fixed prefix T=12 and a positive derivative at zero suffice to refute it. This exact finite witness proves the complete finite counterexample stated in the appendix.

It does not establish unboundedness of the terminal diagonal multiplied by T, invalidate equation (19) of the continuous-depth interface, rule out an estimate with another fixed-system constant, produce a diverging bad path, or refute the original physical matched-row convergence assertion. No such inference is accepted. The appendix itself explicitly preserves these distinctions. Both B3.3 parent questions remain PARTIAL, and no closure count changes.

## Receipt and preservation

The accompanying JSON binds the original question hashes, all author files, all listed dependencies, this review, and the independent checker/output. The independent arithmetic is exact and finite; it is sufficient for this narrowly stated counterexample and is not evidence for an infinite-terminal or infinite-depth failure. All previous reviews and frozen author artifacts are preserved. No git commit or push was made.
