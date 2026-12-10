# Independent adversarial review: covariance obstruction v01

## Verdict and scope

**ACCEPT**, limited to the stated finite exact obstruction to constant-one, full-matrix Loewner contraction of the proposed covariance. Reviewer: `/root/review05_adversarial`; role: `adversarial_review`; author: `/root/matched_joint`. This reviewer is distinct from the author, did not edit author artifacts, and did not consult another current reviewer's verdict before deciding.

The reviewed proof is `outputs/continuation_20261209/Bjoint_completion/covariance_obstruction_v01.md`, SHA256 `05802242b57bc62de8d8cb46daa09c651911b128c5d6afe24d821ac92fe15106`. The accompanying JSON receipt binds the manuscript, current dependency and candidate manifests, author manifest, exact author checker/certificate, continuous-interface dependency, original questions, and independent checker/certificate.

The obstruction does not answer B3.3-universal or B3.3-paths. It disproves a particular stronger optional route at one fixed terminal prefix and arbitrarily small positive continuous depths. It does not establish failure of the existence of a terminal bound with an arbitrary fixed-system constant, nor failure of the actual physical residual to converge along a diverging path. The original parents remain partial.

## Actual realization and fixed quantities

I checked the domain against the frozen B task card: an arbitrary fixed positive definite actual G is allowed separately from a conserved dynamical metric. For the specified cyclic permutation P, the companion matrix with upper-right block P squared and lower-left block I is orthogonal. It has finite order. Thus the construction is a conservative real compact finite-frequency AR(2), not a manufactured kernel outside the original domain.

Starting from x_0=e_12 and x_1=e_1, the recurrence `x_{t+1}=P^2 x_{t-1}` gives the stated one-based cycle by induction. The consecutive-pair state is exactly `z_t=(e_t,e_{t-1})`; the physical readout `[0,P^2]z_t` is exactly e_{t+1}. The witness never substitutes its test vector q for this label. The prefix T=12 and its eleven revealed past labels follow the original convention.

The state-column Gram matrix is 2I. With v equal to the state-column matrix times u, the proposed metric satisfies `G/log(17/16)=I+vv^T/2`, which is strictly positive definite. Direct substitution gives `z_i^T G z_j=2 log(17/16)(delta_ij+u_i u_j)`. All kernel entries, self-kernels, and physical row denominators in the proof therefore follow from one actual fixed system. The metric is fixed before depth is chosen and is not adjusted with the violating continuous depth.

## Denominators, normalization, and congruence

The physical denominator is the diagonal-inclusive sum `Z_i=sum_{j<=i} K_ij/kappa_j`; the summand at j=i is one. Hence each Z_i is positive and at least one. The physical row matrix has entries `K_ij/(kappa_j Z_i)` below and on its diagonal. The author checker and independent checker both verify its row sums exactly. These are not row sums of a normalized Gram matrix.

The unit-feature Gram matrix is `K_ij/sqrt(kappa_i kappa_j)`. In this example even the square-root gauge is rational: `sqrt(kappa_i)=(17/16)^(1+u_i^2)`. I checked every entry of `A_phys=S A S^{-1}` and `C_phys=S C_T S`, including the one-based minimum in the covariance. It follows that the physical derivative form is congruent, not merely similar, to the normalized derivative form:

`A_phys C_phys+C_phys A_phys^T = S(A C_T+C_T A^T)S`.

Congruence by the invertible positive diagonal S preserves positive semidefiniteness. The normalized test vector corresponding to the manuscript's physical-coordinate q is S q. Treating it as S inverse q would test a different quadratic form; the independent implementation explicitly checks the correct transformed vector. Ordinary transposes are appropriate here, consistently with the covariance definition in the continuous interface. No Z-weighted adjoint is inserted.

## Exact certificate and independent reconstruction

I reran the frozen author checker. Its output was byte-identical to `covariance_obstruction_certificate_v01.json`, SHA256 `5f42ce1282885b839a562d9b496a04b2e509201dfe29c9d698597c276751dbc7`.

The independent implementation is `adv_covariance_obstruction_checks_v01.py`, with its exact output in the corresponding `.json` file in this review directory. It uses only Python integer arithmetic and `fractions.Fraction`. It generates the true states by the recurrence, builds the 24-dimensional metric factor from those states, reconstructs every kernel exponent, and verifies companion orthogonality and state-cycle indexing. It then evaluates the decisive form through a different organization: twice the causal Gram-factor pairing of `A_phys^T q` with q. This is checked against the normalized pairing with S q and against direct physical covariance pairing. It does not construct the author's whole derivative matrix and then reuse the same quadratic-form loop as its sole independent check.

The independent rational result lies strictly in

`(-963537380/1000000000, -963537379/1000000000)`.

Both endpoints are exact rational bounds. In particular the author's interval `(-964/1000,-963/1000)` is verified with ample strict margin. The exact reduced numerator and denominator each have 1701 decimal digits; the independent output records a digest of that exact fraction. No floating-point eigenvalue, truncated feature expansion, or numerical matrix exponential is used to certify the sign.

The finite scope is sufficient for this claim: a universal full-matrix inequality at every finite prefix is refuted by one exactly specified finite prefix. It would not be sufficient to infer an unbounded sequence, arbitrary-joint-path failure, or failure for the physical target.

## Analytic derivative implication and scope attacks

For any fixed q, the exponential covariance difference is an analytic scalar function of s, vanishes at zero, and has derivative equal to the negative of the tested derivative form. The exact strictly negative quadratic form therefore gives a strictly positive derivative at zero. By the definition of derivative, the scalar difference is positive for all sufficiently small positive s. This rigorously contradicts the claimed Loewner nonpositivity; it does not require a numerical choice of a depth or an exponential approximation.

Similarity of the two generators implies the physical exponential sandwich difference is S times the normalized difference times S. Thus the derivative contradiction transfers to exactly the normalized covariance inequality stated in the manuscript. A whole-space quadratic vector is legitimate for disproving a full-matrix Loewner statement, but is not thereby a genuine physical output or residual witness. The manuscript maintains that distinction.

The negative derivative establishes local growth above the constant-one reference. The limitation concerning larger constants should be understood as the absence of a disproof of the existence of some sufficiently large fixed-system constant, not as a theorem that every specified constant greater than one succeeds. Likewise it does not rule out the terminal-only estimate (19), which tests a particular terminal diagonal instead of all quadratic vectors. No diverging T or L has been constructed, and periodic physical convergence is compatible with this finite covariance obstruction.

No blocking defect was found. This is a sound obstruction to one optional proof shortcut, with no promotion of the original parent questions and no new requirement that this shortcut must be repaired.
