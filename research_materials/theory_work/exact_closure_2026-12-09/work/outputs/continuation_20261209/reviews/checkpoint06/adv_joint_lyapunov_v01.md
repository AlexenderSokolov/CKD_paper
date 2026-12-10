# Independent adversarial review: weighted Lyapunov identities and factorization obstruction

Reviewer: `/root/review06_adversarial`. Role: `adversarial_review`. Date: 2026-12-10.

**Verdict: ACCEPT for the matrix identities, sufficient implication, all-drive equivalence and fixed-circle counterexample to (F).** First invalid equation: none found. The optional terminal-diagonal estimate and the actual matched-row joint question remain undecided.

Proof: `outputs/continuation_20261209/Bjoint_run06/lyapunov_factorization_v01.md`, SHA-256 `b9cddfccf478291a2efa54aa777f2c3636b81cab16b78e06bd056859891f098e`. Author: `/root/joint06`. I did not participate in the derivation or edit the author submission. The receipt binds the author manifest, all four entries under `files`, all declared dependencies (including the repository AGENTS file in WORK-relative coordinates), and all review artifacts.

## 1. Coordinates and original scope

The original matched-row rule uses the physical source kernel divided by its actual diagonal-inclusive causal row sum. In unit-feature coordinates Q is the causal Gram matrix, but Z remains the physical row sum. I checked this distinction against the accepted `continuous_depth_interface_v02.md` §§1,4,5 and `B3_metric_prefix_to_terminal.md` §1. The physical similarity has the orientation S A S^(-1). The ordinary Euclidean adjoint in the terminal covariance is not interchangeable with a weighted adjoint. All calculations in this packet have the right orientation.

The actual joint contract asks for convergence of the true terminal physical output on every joint path or one fixed-system bad path. A full-matrix inequality for arbitrary feature drives is strictly more information than the proposed terminal-diagonal sufficient bound. An auxiliary test vector disproving that matrix inequality cannot itself be called the physical residual. The manuscript consistently respects that distinction.

## 2. Weighted identities and the direction of domination

For each i>j, the (i,j) entry of A H_a is a_j<f_j,f_i>/(Z_i Z_j), while H_a A* supplies zero there. The diagonal sum is 2a_i/Z_i², so the separate J_a term is necessary. The covariance C_a decomposes into a sum of masked Gram matrices with nonnegative weights a_l-a_(l-1). This works even for plateaus of the nondecreasing sequence and for the p=0 branch with a_0=0. The manuscript assumes strictly positive a_j when using an inverse norm.

Differentiating exp(-sA)H_a exp(-sA*) uses commutation of A only with its own exponential, not with H_a or C_a. Thus the derivative is the negative congruence of C_a+J_a. The matrix inequality implies contraction in the inverse-H primal norm. At a_j=j, H_jj lies in [1/q_+,1/q_-], yielding the stated Euclidean bound with the square root of the condition number. This does not imply contraction of C_T; the prior actual twelve-cycle counterexample concerns a different covariance.

Writing Q=B0 U with U a blockwise isometric embedding gives A H A*<=q_-^(-1) C_T. The reversed direction is not a consequence of positivity or of the same compression. In the optional direction C_T<=K A H A*, commutation with the exponential gives a terminal bound of order K q_-^(-3)/T. The accepted continuous-depth bridge then gives the original joint implication **conditionally**. Nothing in (4)-(8) supplies that condition.

Conjugating by the invertible finite-prefix A and H^(-1/2) yields the exact norm form (10). The triangular inverse removes D, leaving Qx=B0G. The recurrence with V_t is exactly the residual of the running feature sum after subtracting all earlier projected components. Its physical weight Z_t/t is H^(-1)_tt. The equivalence has all feature inputs and all prefixes under one K, and is not silently reduced to a fixed input direction.

## 3. Is the counterexample a legal fixed system?

The scalar companion with A1=2cos(alpha), A2=-1 and adjacent initial pair (cos(alpha),1) produces the stated real trajectory and true next labels. The given SPD metric has positive eigenvalues because |cos(alpha)|<1 and a positive radial scale. It realizes z_t^T G z_s=x cos((t-s)alpha), with one fixed irrational alpha/(2pi)=sqrt(2)-1 and constant self-kernel. Thus the physical source and unit-feature Gram kernels coincide **in this example**, not by replacing the general physical denominator. The lower kernel constant e^(-2x) is fixed for the entire prefix sequence.

The Fourier coefficients c_n are positive, sum absolutely to one, and tend to zero; d=c_0>0. The physical feature map is norm-continuous because its squared increment is 2-2k(delta). The vector integral v_n therefore exists. Direct use of the Gram kernel yields ||v_n||²=c_n and its evaluation against f(theta) equals c_n exp(in theta) with the linear-first convention. A conjugate convention changes phases consistently and leaves both quadratic forms unchanged.

## 4. Infinite quantifiers and uniform suffixes

Fix n first. Approximation of a continuous Hilbert-valued periodic map by finite vector trigonometric polynomials is uniform, e.g. by convolution with the nonnegative Fejer kernels. Each nonconstant character averages to zero uniformly in the starting phase by the finite geometric sum, since the chosen rotation is irrational. The same argument applied to the scalar source kernel gives Z_j/j->d. No uniform-in-n equidistribution rate is used.

For suffixes of length at least m0, the relative average error is uniformly small and multiplication by length/T preserves that control. For shorter suffixes the absolute scaled error is O(m0/T). Thus (16) is uniform in j even at the terminal edge. Testing with the unit vector f_j preserves the error in (17).

The Z_t/T weight in the test vector cancels the exact denominators in the two quadratic forms. The covariance form is a sum of squared suffix-vector norms; the A H A* form is a sum of squared scalar suffix projections weighted by j/Z_j. All scaled suffixes are bounded, so uniform o(1) errors remain o(1) after averaging their squares. The j/Z_j limit passes by deleting a fixed finite head and using uniform boundedness on that head. The common normalized Riemann sum is (T+1)(2T+1)/(6T²)->1/3. Thus the limits are c_n/3 and c_n²/(3d), respectively.

If a single K worked for all T for this system, it would have to dominate d/c_n for every fixed n. Sending n to infinity **after** the T limit contradicts finiteness. Neither n nor T changes the chosen underlying system. Complex auxiliary vectors disprove the real symmetric inequality as well, since the real and imaginary quadratic forms add. These tests do not manufacture physical labels.

## 5. Terminal filters and prior evidence

The accepted causal differentiation gives K_j'-K_(j+1)'=-P_j K_j/Z_j. The initial values agree for j<T; the final value is handled separately. Taking the Laplace transform therefore yields the ordered high-pass factor (23) for j<T, with the separate terminal exponential transform. It is a contraction on the specified frequency domain by its eigenvalues one and lambda/(lambda+a_j). As the manuscript states, this is not a pointwise time-domain amplitude estimate. The previously accepted integrated identity in the continuous-depth interface remains a separate weaker conclusion.

The independent checker proves a symbolic four-slot Lyapunov identity with six formal off-diagonal Gram entries, four independent positive denominators and general positive weight increments. It also verifies the normalized Laplace filter directly from a finite resolvent on a different legal scalar six-cycle with radial energy 2 log(2), and checks the Riemann normalization. The author checker was replayed only in a temporary copy and reproduced the original certificate exactly. All declared files and dependencies matched before and after replay. The independent record is `adv_joint_lyapunov_certificate_v01.json`.

## 6. Decision boundary

The packet eliminates the specific uniform full-matrix factorization (F), its equivalent all-input gain bound, and use of that factorization as a universal proof route. It does not eliminate a fixed-system constant for the terminal covariance, a weaker genuine-drive bound, or actual joint convergence. It supplies no bad physical joint path. B3.3-universal and the outstanding matched-row part of B3.3-paths remain PARTIAL; the original count is unchanged.
