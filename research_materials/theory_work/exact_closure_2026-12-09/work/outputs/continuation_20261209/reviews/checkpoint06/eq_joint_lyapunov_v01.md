# Independent equation review: diagonal Lyapunov metrics and the factorization obstruction

**Decision: ACCEPT within the manuscript's stated scope.** The diagonal Lyapunov family, uniform Euclidean semigroup bound, valid one-sided comparison, conditional implication and gain equivalence, fixed-system failure of the optional reverse factorization, and ordered terminal filter identity are correct. No invalid equation was found. Neither the pointwise terminal covariance bound nor an original joint-convergence assertion is established or refuted by this packet.

Reviewer: `/root/review06_equations`; date: 2026-12-10. Author excluded from the reviewer role: `/root/joint06`. The reviewer did not author, derive, edit, repair, or supply a replacement argument for this manuscript or its author checker. Author artifacts and the ledger remain unchanged.

## 1. Frozen bytes, original contract, and inherited interface

The reviewed manuscript is `Bjoint_run06/lyapunov_factorization_v01.md`, SHA-256 `b9cddfccf478291a2efa54aa777f2c3636b81cab16b78e06bd056859891f098e`. The author manifest is `lyapunov_factorization_author_manifest_v01.json`, SHA-256 `85240827ffaafcaed678fa4c40b8efb1a55f5370e015e99bf39279a2e73a1c9a`. Its `files` field and all declared dependencies were read and checked against the actual bytes, including the repository `AGENTS.md` dependency. In this review receipt, that dependency is expressed relative to WORK as `../../../../AGENTS.md`; the frozen author manifest is preserved.

The original B task and round-two contract distinguish fixed-prefix convergence, prescribed growth paths, arbitrary joint divergence, and all-tail precision questions. The current packet concerns B3.3-universal and the matched-row component of B3.3-paths, with their original digests reproduced in the receipt. It supplies useful exact identities and excludes a proposed sufficient proof route; it does not satisfy either full parent contract.

The continuous-depth dependency was inspected at its exact comparison, dual-energy, covariance, and conditional dense-drive interfaces. Its covariance condition is sufficient and unproved, not an additional required original contract. Its accepted de-Poissonization applies to the same physical system, same actual metric, same row denominators, and true labels. The present proof does not replace those denominators by row sums of the normalized feature Gram matrix. The earlier constant-one covariance-monotonicity obstruction is a different statement, consistent with every new identity here.

## 2. Coordinates and covariance: equations (2)–(3)

In the normalized feature coordinates, \(A=D^{-1}Q\) with \(Q_{ij}=1_{j\le i}\langle f_j,f_i\rangle\) and \(\|f_j\|=1\). The actual row sums remain \(Z_i\). Compactness and positivity of the fixed actual source kernel give \(q_-i\le Z_i\le q_+i\). The physical generator is related by the stated diagonal similarity, with a fixed-system bounded gauge and inverse. The argument uses no isometry assumption in Sections 2–4.

For the prefix feature-drive map \(\mathcal B G\), block \(j\) contributes \(\langle G_j,f_i\rangle/Z_i\) exactly when \(j\le i\). Multiplying this map by its Hilbert adjoint counts precisely \(\min(i,k)\) common blocks. Therefore
\[
C_T(i,k)=\frac{\min(i,k)\langle f_k,f_i\rangle}{Z_iZ_k}
\]
is exact, positive semidefinite, and uses the ordinary Euclidean adjoint on its scalar output coordinates. The feature-space adjoint and the weighted scalar norms appearing later do not alter this covariance formula. The terminal physical protocol still has only \(T-1\) revealed labels; the all-drive covariance is a mathematical comparison object, not a change to the observation protocol.

## 3. Every entry of the Lyapunov family: equations (4)–(8)

For positive nondecreasing \(a_j\), the off-diagonal entries of \(AH_a+H_aA^*\) contain only one triangular term: \(a_j\langle f_j,f_i\rangle/(Z_iZ_j)\) for \(i>j\), and its adjoint for \(i<j\). On the diagonal both triangular terms contribute \(a_i/Z_i^2\). The diagonal of \(C_a\) contributes one copy and \(J_a\) the other. This verifies (4), including the diagonal factor two.

Writing \(a_{\min(i,j)}=\sum_{l\le i,j}(a_l-a_{l-1})\) expresses \(C_a\) as a sum of positive Gram forms. Equal neighboring weights produce zero increments and cause no problem; positive definiteness of \(C_a\) is not asserted. \(H_a\) is strictly positive because every \(a_j,Z_j\) is positive.

Differentiation gives
\[
\frac{d}{ds}\bigl(e^{-sA}H_ae^{-sA^*}\bigr)
=-e^{-sA}(C_a+J_a)e^{-sA^*}\preceq0.
\]
The generator commutes with its own exponential, which justifies the displayed factorization without commutation of \(A\) with \(H_a\). Integrating proves (5). If \(F=H_a^{-1/2}e^{-sA}H_a^{1/2}\), (5) says \(FF^*\preceq I\); in the finite scalar output space this is equivalent to \(F^*F\preceq I\). Thus the stated primal norm is exactly the \(H_a^{-1}\) norm, not the \(H_a\) norm.

For \(a_j=j\), \(H_{jj}=j/Z_j\) lies between \(1/q_+\) and \(1/q_-\). The weighted contraction therefore gives
\[
\|e^{-sA}\|_2\le\sqrt{\kappa(H)}\le\sqrt{q_+/q_-}
\]
uniformly over all finite prefixes and every \(s\ge0\). The \(p=0\) convention correctly has \(a_0=0\) and \(a_j=1\) for positive indices; no expression \(0^0\) is needed. The general \(p\ge0\) family follows for the same reason. None of these assertions requires diagonalizability; finite-prefix repeated eigenvalues and Jordan factors do not enter the energy argument.

For (8), the map \(U:x\mapsto(x_jf_j)_j\) is an isometry from scalar sequences into the feature-sequence Hilbert space. Hence \(UU^*\) is the block projection onto those feature directions. With \(B_0=D\mathcal B\), one has \(Q=B_0U\). Because \(H\preceq q_-^{-1}I\),
\[
QHQ^*\preceq q_-^{-1}B_0UU^*B_0^*
\preceq q_-^{-1}B_0B_0^*.
\]
Congruence by \(D^{-1}\) proves \(AHA^*\preceq q_-^{-1}C_T\). This is the correct direction and constant. It gives no reverse comparison.

## 4. Conditional factorization and exact all-drive equivalence: equations (9)–(12)

If \(C_T\preceq K AHA^*\) holds uniformly in \(T\), commutation of \(A\) with its exponential and (5) give
\[
e^{-sA}C_Te^{-sA^*}\preceq K A e^{-sA}He^{-sA^*}A^*
\preceq K AHA^*.
\]
The terminal entry is
\[
(AHA^*)_{TT}=Z_T^{-2}\sum_{j\le T}(j/Z_j)|\langle f_j,f_T\rangle|^2
\le q_-^{-1}T/Z_T^2\le q_-^{-3}/T.
\]
Unit feature norms and the true denominator lower bound justify the two inequalities. Therefore the exact sufficient constant is \(Kq_-^{-3}\), and the inherited dense-drive/de-Poissonization implication applies only conditionally. This argument does not claim that the proposed factorization is necessary for the covariance bound or for physical convergence.

Every finite \(A\) is invertible because its diagonal is \(1/Z_j>0\). Conjugating the proposed factorization by \(H^{-1/2}A^{-1}\) proves precisely the operator-norm condition (10). Conversely that norm condition gives the same Loewner inequality by multiplying back. The norm domain is the Hilbert direct sum of feature drives; the range is the scalar Euclidean space.

The row denominators cancel from \(Ax=\mathcal BG\), leaving \(Qx=B_0G\). With
\[
V_t=\sum_{j\le t}G_j-\sum_{j<t}x_jf_j,
\]
triangular substitution gives \(x_t=\langle V_t,f_t\rangle\) and \(V_{t+1}=(I-P_t)V_t+G_{t+1}\). This proves (11), including its initial value. Since \(H^{-1}_{tt}=Z_t/t\), the norm inequality becomes exactly (12). It is an estimate for **every** finite drive. This quantifier is much stronger than one estimate for the fixed physical derivative-feature drive, and the manuscript retains the distinction.

## 5. Legal fixed system and Fourier eigenvalues: equations (13)–(15)

The frequency \(\alpha=2\pi(\sqrt2-1)\) is fixed and irrational modulo \(2\pi\). Its sine is nonzero. With \(c=\cos\alpha\), \(s=\sin\alpha\), and \(J=\left(\begin{smallmatrix}1&0\\c&s\end{smallmatrix}\right)\), the actual metric in (13) is \(xJ^{-T}J^{-1}\). It is SPD for every fixed \(x>0\), and the companion satisfies \(CJ=JR_\alpha\). Thus the full scalar AR(2) is conservative and the actual metric is isometric. The adjacent initial pair and true one-step labels are exactly those stated in the body.

Writing \(z_t=J(\cos(t\alpha),\sin(t\alpha))^T\) gives \(z_t^TGz_u=x\cos((t-u)\alpha)\). In particular \(\kappa_t=e^x\), so both the actual source kernel and unit-feature Gram kernel are \(k(\theta)=e^{x(\cos\theta-1)}\), with bounds \(e^{-2x}\) and one. All system parameters, including \(x\), remain fixed throughout the obstruction; the integer harmonic \(n\) only changes the auxiliary quadratic-form test.

Expanding the two scalar exponentials in \(e^{-x}e^{(x/2)z}e^{(x/2)z^{-1}}\) gives the strictly positive coefficient formula (14). The double power series converges absolutely; its Fourier coefficients are nonnegative and sum to \(k(0)=1\). Thus \(c_n>0\) for every integer \(n\) and \(c_n\to0\), while \(d=c_0>0\). No asymptotic special-function theorem is required. Irrational character averaging gives \(Z_t/t\to d\) for this same fixed system.

Using the convention linear in the first inner-product argument, \(v_n=\int e^{in\theta}f(\theta)\,dm\) satisfies \(\langle v_n,f(\theta)\rangle=c_ne^{in\theta}\). A second integral gives \(\|v_n\|^2=c_n\), not \(c_n^2\). This distinction is exactly why the two limiting quadratic forms have different powers of \(c_n\). The conjugate convention merely conjugates the chosen character and gives the same real quadratic-form conclusion.

## 6. Uniform suffix means and the obstruction: equations (16)–(21)

The actual feature map is norm continuous because its pairwise Gram kernel is continuous and its norm is one. For each fixed \(n\), the Hilbert-valued function \(e^{in\theta}f(\theta)\) is uniformly approximable by a finite vector-valued trigonometric polynomial. Irrational geometric sums of the retained nonconstant characters tend to zero uniformly in the starting phase. This proves uniform consecutive vector averages, without a Diophantine rate.

To make the suffix statement uniform in \(j\), choose a minimum averaging length for a prescribed error. Longer suffixes satisfy that relative error; shorter suffixes have total size at most that fixed length divided by \(T\). This proves (16). Pairing with the unit vector \(f_j\) preserves the uniform error and yields (17). Here \(n\) is held fixed while \(T\) tends to infinity. Uniformity over all \(n\) is neither asserted nor needed.

The choice \(q_t=(Z_t/T)e^{in\theta_t}\) cancels the denominators exactly in both quadratic forms. The covariance form becomes the sum of squared vector suffix means, giving after division by \(T\)
\[
\frac1Tq^*C_Tq\longrightarrow \|v_n\|^2\int_0^1(1-u)^2\,du=c_n/3.
\]
For the squared-generator form, the suffix is first paired with \(f_j\); its leading scalar amplitude is \(c_n\), so squaring contributes \(c_n^2\). The factor \(H_{jj}=j/Z_j\) tends to \(1/d\) and is uniformly bounded. Removing a fixed finite initial segment and then using the uniform tail convergence of that sequence proves
\[
\frac1Tq^*AHA^*q\longrightarrow c_n^2/(3d).
\]
The common uniform \(o(1)\) errors remain \(o(1)\) after averaging the squared norms because their leading terms are uniformly bounded. The Riemann-sum constant is exactly \(1/3\).

If one finite \(K\) satisfied the factorization for all prefixes, these two positive limits would require \(K\ge d/c_n\) for each fixed \(n\ge1\). Since those lower bounds diverge, no such \(K\) exists for this one fixed system. Equivalently, for any proposed \(K\), choose one finite \(n\) with \(d/c_n>K\) and then a sufficiently large finite \(T\); that yields a strict violation. The test does not vary the physical system with \(T\) or with \(n\).

The real-matrix reduction is also exact. Writing a complex test as \(u+iv\) splits the quadratic form of a real symmetric difference into the two real forms on \(u\) and \(v\). A negative total forces at least one negative real form. These are legitimate tests of the all-input factorization, not fabricated physical labels. The example lies in a known isometric convergence domain, so this failure cannot be promoted to a physical joint-path counterexample.

## 7. Ordered terminal high-pass identity: equations (22)–(24)

For the actual row \(m=e_T^*e^{-sA}\), direct lower-triangular multiplication gives
\[
m_j'=-\langle K_j,f_j\rangle,
\qquad (K_j-K_{j+1})'=-Z_j^{-1}P_jK_j.
\]
Every \(K_j(0)\), for \(j\le T\), is \(f_T/Z_T\). Thus for \(j<T\), the two initial terms cancel in the Laplace transform, and
\[
(\lambda I+a_jP_j)\widehat K_j=\lambda\widehat K_{j+1}.
\]
The separate terminal equation has initial value \(a_Tf_T\), giving \(\widehat K_T=a_Tf_T/(\lambda+a_T)\). Projector algebra then gives exactly (23), in the correct increasing-index causal order. The terminal case is not incorrectly obtained by cancelling unequal initial conditions at \(j=T+1\).

On the range of \(P_j\), the factor is multiplication by \(\lambda/(\lambda+a_j)\); on its orthogonal complement it is identity. Its norm is at most one when \(\Re\lambda\ge0\), with the written inverse representation requiring \(\lambda\ne0\). The stated imaginary-axis restriction handles that point. This frequency-domain contraction does not supply a uniform time-domain peak bound; no such inference is used.

Finally, (7) integrated along the terminal row gives exactly the inherited identity with total energy \(T/Z_T\). For a finite prefix the exponential tends to zero even with repeated diagonal eigenvalues, since every eigenvalue of \(A\) is positive. The remaining pointwise estimate (24), or a weaker physical-drive estimate, is not established. The new failure of (F) leaves both possibilities logically open.

## 8. Independent finite check, author replay, and evidence limits

The independent `eq_joint_lyapunov_checker_v01.py` uses a different actual system from the author checker: the scalar three-cycle \(\alpha=2\pi/3\), with actual isometric radius \(2\log2/3\), whose unit Gaussian Gram values are exactly one and one half. It constructs the prefix feature-drive map and its Hilbert adjoint using the explicit nonorthogonal Gram basis. It verifies the covariance, unit embedding, four Lyapunov weight families including equal neighboring weights, the valid squared-generator comparison, and every column of the drift gain map by direct inversion of the full generator.

For the terminal filter, it first solves the full generator resolvent and independently compares every feature suffix with the ordered projection product at one positive-real, one right-half-plane complex, and one nonzero imaginary spectral value. It retains the Hilbert metric when checking projection self-adjointness and idempotence. The run passes **142 exact assertions** with SymPy 1.14.0. This verifies finite algebra and indexing; it is not offered as finite evidence for the infinite irrational obstruction.

The author checker and body were copied into a temporary directory before replay. The generated certificate matched the frozen certificate byte for byte, SHA-256 `122719c2f57c57049ce9d68b8b5b3676cae3c077b15dba3ff4fd8158e66ecebe`. All author artifacts retained their original hashes. Every author-manifest dependency and the original question digests were checked, and the accompanying JSON binds this note and the independent checker/certificate as well.

No external primary-source theorem is needed for the new claims: the decisive matrix, projector, Fourier-series, and averaging arguments are supplied and rederived above. No original parent is declared solved. No ledger, author artifact, inherited proof, frozen contract, or earlier receipt was changed.
