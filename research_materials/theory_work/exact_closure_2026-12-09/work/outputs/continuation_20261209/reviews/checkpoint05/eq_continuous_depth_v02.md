# Independent equation review: continuous-depth interface v02

**Verdict: ACCEPT, within the manuscript's expressly limited scope.**

Reviewer: `/root/review05_equations`; role: independent equation review; date: 2026-12-10. Coauthors excluded from the reviewer role: `/root/matched_joint` and `/root@ckd-20261210-checkpoint05`. I did not derive this manuscript, contribute its continuous-energy argument, edit its mathematical text, or supply a substantive replacement derivation. This review does not close either B3.3 parent or change the checkpoint closure count.

The reviewed proof is `Bjoint_completion/continuous_depth_interface_v02.md`, SHA256 `d943bb9418d292b146b0cd277fb41906107c85fae240350f58b8b708af673c18`. All author-packet and dependency bytes listed in the accompanying JSON receipt were independently hashed and matched. The v01/v02 diff changes only the opening authorship/version paragraph; mathematical text is identical. The author manifest correctly names both contributors.

## Original question and accepted scope

The original B3.3-universal and B3.3-paths questions concern the unchanged physical matched-row residual on arbitrary joint sequences of terminal position and layer depth. This packet proves an interface to that problem, not its solution. Its unconditional conclusions are: (i) the physical residual at layer floor(s) is uniformly over every terminal T asymptotic to the exact same-matrix continuous-depth expression; (ii) exact finite-prefix dual-row differential and integrated energy identities; and (iii) exact feature-drive and covariance representations. The original joint assertion is therefore equivalent to its continuous-depth version. Equation (19) is an unproved sufficient condition, and only the implication from that condition is accepted.

I inspected the original question register and depth task card, the accepted layer-modulus manuscript, the physical prefix-to-terminal and residual-stability proofs, and the relevant dense-approximation and sandwich-reduction arguments. Their precise bytes are recorded as dependencies. The register and task card retain the original physical metric, forcing, terminal evaluation, and joint quantifiers.

## 1. Physical and normalized coordinates

The manuscript consistently distinguishes A_phys = diag(Z)^(-1) Q_phys from A = S^(-1) A_phys S = diag(Z)^(-1) Q. The unit-feature Gram normalization changes Q by the stated similarity but leaves Z as the original physical row denominator. This matters both for the causal dual-row denominator and for restoring the physical output. Compactness supplies fixed-system upper and lower bounds for S and linear bounds for Z_T. The diagonal entries of both generators are 1/Z_j, with Z_j at least one.

The genuine affine residual is r* + M_phys^L(y-r*). Its continuous expression uses exactly the same r*, A_phys, and y. The stated ODE follows from the actual fixed-point equation Q_phys r* = y, so its forcing is diag(A_phys)y rather than an altered feature target. The proof does not substitute a new algorithm or step size for the physical iteration.

## 2. Coefficient bound and uniform removal of the Poisson average

The accepted layer result supplies a uniform bound for u_T(-1/2+iv) and eta_N tending to zero. The extra O(log n) coefficient estimate is justified by subtracting the exact zero coefficient before making a uniform estimate. Under p=w/(1-w), the circle Jacobian together with R=(1+p)u gives the displayed dv/p integrand, up to orientation and a constant of modulus 1/(2 pi). Each finite-prefix coefficient is valid first; subtraction then makes the bound uniform and absolutely integrable. For large |v|, the bound min(1,n/|v|)/|v| integrates to O(1+log n). The bounded initial data handle n=0. No unproved uniform-in-layer bound for h is assumed.

The identity exp(-sA)=exp(-s) sum s^n M^n/n! is exact for each finite prefix. On N_s at least floor(s)/2, every index used in telescoping the first layer differences is at least floor(floor(s)/2). Thus (8) applies to arbitrarily large values of N_s; a separate upper-tail truncation is unnecessary. The expectation of the displacement is at most sqrt(s)+1, and the resulting factor multiplying eta is bounded.

On the complementary lower tail, the logarithmic coefficient estimate bounds both involved coefficients by O(log(2+floor(s))). Markov's inequality for 2^(-N_s), whose expectation is exp(-s/2), gives exactly the positive constant c=(1-log 2)/2. This proves the uniform homogeneous estimate (10). Constants may depend on the one fixed system, as claimed, but not on T or s.

The true source correction requires more than pointwise r*_T tending to zero. The accepted residual-stability theorem supplies the stronger q_T = sup_n ||(M_phys^n r*)_T|| tending to zero. The Poisson identity bounds the continuous propagated correction by the same q_T. The difference is therefore small at every late terminal, uniformly in depth. For the finitely many remaining terminal slots, the triangular spectra give ordinary fixed-matrix decay of both propagators, including possible Jordan polynomial factors. This finite-head/late-tail split proves uniformity over all T, rather than merely joint convergence. The bounded physical similarity and the finitely many output coordinates then establish (2). Bounded terminal positions, including T=1, are not omitted.

The equivalence with the continuous joint assertion follows directly from that uniform comparison and floor(s) tending to infinity; the reverse direction can take integer s. Neither direction proves the common joint assertion.

## 3. Exact dual-row energy and integrated budget

I checked (12) componentwise using the lower-triangular A. In m_j'=-sum_(k>=j) m_k <f_j,f_k>/Z_k, the denominator is Z_k, which agrees with K_j. Consequently D_j'=-P_j K_j/Z_j, with D_j in the range of P_j. No transpose in a different weighted norm is silently inserted.

Differentiating the stated energy gives -2 sum a_j <D_j,K_j>. The elementary identity involving K_j, K_(j+1), and D_j then telescopes to (13) with the endpoint a_1||K_1||^2, the differences a_j-a_(j-1), and the positive D terms all having the displayed signs. The initial energy is a_T/Z_T. Since the fixed-prefix exponential tends to zero, integrating gives the equality (14), not merely an inequality. The choices a_j=1 and a_j=j yield both formulas in (15). The physical lower bound for Z_T makes T/Z_T uniformly bounded. No phase average, arithmetic hypothesis, or altered metric enters these finite-dimensional identities.

The comparison identity Q+Q*=I+Gram(f_1,...,f_T) also has the correct diagonal: the diagonal of Q is one, so both sides have diagonal two. Therefore the stated Z-weighted accretivity formula is correct. It proves contraction in that weighted norm; physical conversion still requires S. It supplies no unclaimed terminal estimate by itself.

## 4. Exact covariance and the conditional dense-class route

Finite sum rearrangement proves (17) with K_j summing from k=j to T. The covariance C_T is positive semidefinite as the Gram matrix of block vectors with blocks indexed by ell at most j. Expanding m C_T m* gives sum_j ||K_j||^2 with the factor min(j,k), which confirms (18). The adjoint in this formula is the ordinary Euclidean transpose in the same normalized coordinates. This is distinct from the adjoint implicit in the Z-weighted accretivity statement.

If (19) holds, Cauchy-Schwarz gives sum_j ||K_j|| at most sqrt(T) times the square root of the covariance diagonal, hence a uniform bound on the output for bounded feature drives. I inspected the cited prefix approximation and sandwich reduction: the exact decomposition b=A d+e+b[R] has arbitrarily small sup norm for R, while the A d and e terminal terms have both the required joint integer-depth decay and a uniform bound. Their Poisson averages therefore also vanish jointly: for any fixed depth cutoff, the lower Poisson mass tends to zero, while the remaining mass lies in the established joint-small range. This uses the actual bounds from the dependency, not an assumed de-Poissonization theorem for arbitrary d. Sending the feature remainder norm to zero proves the stated implication from (19), after the already justified physical source correction.

Crucially, the integrated estimate in (15) only bounds the integral over s of the covariance diagonal. It does not bound T times that diagonal at a specified depth. The manuscript states this distinction explicitly. I accept the energy identities and the conditional implication, while recording (19), any related Loewner inequality, and arbitrary-joint-path convergence as unproved here.

## Verification and limitations

All seven listed dependencies, the candidate checksum, the author manifest, and the proof hash matched. The v01/v02 comparison confirmed an authorship-only change. The analytic indexing, source correction, Jacobian, tail, energy, and covariance identities were checked directly. No new finite numerical certificate is required or offered for these analytic conclusions.

Acceptance is for one fixed actual compact finite-frequency system at a time; it supplies neither a uniform rate over systems nor a quantitative rate for eta_N. The continuous comparison is an equivalent analysis of the original outputs. The pointwise covariance estimate remains optional and unproved, and is not promoted to a new mandatory parent obligation. Both original B3.3 parents remain PARTIAL. All earlier review files and frozen author artifacts are preserved; no git commit or push was made.
