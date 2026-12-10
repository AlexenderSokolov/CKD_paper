# Independent equation review: physical creation-drive identities P1–P5

**Decision: ACCEPT for the five exact identities only.** No invalid equation was found. The actual resolved physical forcing has a constant-label part and an ordered tangent contribution. This conclusion gives no new uniform terminal amplitude estimate, original joint-convergence domain, or fixed-system bad path.

Reviewer: `/root/review06_equations`; date: 2026-12-10. The sole submitted author `/root/joint06` is excluded as reviewer. I did not participate in the submitted derivation, mathematical text, checker, or certificate and did not edit those artifacts.

## 1. Reviewed object and original scope

Body: `Bjoint_run06/physical_drive_checkpoint_v01.md`, SHA-256 `f5cbfc95fba546e6b03ccc1da9241c41dfd6ce14d33fd5d30be1e278d8504e51`. Author manifest: `physical_drive_author_manifest_v01.json`, SHA-256 `9cdc125b0677c54715021fc2c1b3c72da2c5f32ce5d392591ac9f575f5fe0b18`. All `files` and `dependencies` entries, including the repository instructions and the inherited physical resolvent interface, were checked against the actual bytes. The JSON receipt expresses the repository dependency as `../../../../AGENTS.md` relative to WORK, leaving the frozen manifest unaltered.

The original matched-row physical recurrence, actual compact finite-frequency AR(2), actual SPD metric, true label, gain one, zero initial predictions, and terminal observation protocol remain unchanged. The inherited prefix-to-terminal result supplies the exact true derivative-feature drive and the homogeneous scalar resolvent. The new packet refines that representation. It does not replace the homogeneous resolvent by the affine residual, discard the physical fixed-point correction, or deduce convergence from a bound on an arbitrary input. The original B3.3-universal and B3.3-paths questions therefore remain PARTIAL.

## 2. Creation and annihilation: domain, norm and orthogonality (P1)

For one real output, \(y_t=a\cdot w_t\) with \(w_t=G^{1/2}z_t\). The coherent vector is
\[
f(w)=e^{-\|w\|^2/2}\bigoplus_{m\ge0}\frac{w^{\otimes m}}{\sqrt{m!}}.
\]
Its squared degree-\(m\) norm is \(e^{-\|w\|^2}\|w\|^{2m}/m!\). The sum remains finite after multiplication by every fixed polynomial in \(m\). On the symmetric tensors, creation in direction \(a\) increases the degree by one with norm at most \(\sqrt{m+1}\|a\|\), and annihilation is its adjoint. Hence coherent vectors are in the domains of the stated operators and their twofold products. The same polynomial-moment argument covers a first creation derivative. All finite linear combinations and rank-one projections used below preserve the required domain. No bounded-operator extension of creation to the whole Fock space is needed.

Annihilation of each coherent tensor gives \(c_af_t=y_tf_t\). With the state in the linear inner-product argument and real \(y_t\), adjointness yields \(\langle c_a^*f_t,f_t\rangle=y_t\). The coherent-vector commutator gives
\[
\|c_a^*f_t\|^2=\|c_af_t\|^2+\|a\|^2=y_t^2+\|a\|^2.
\]
Subtracting the component \(y_tf_t\) now shows both \(\langle(c_a^*-y_t)f_t,f_t\rangle=0\) and \(\|(c_a^*-y_t)f_t\|=\|a\|\). This also handles \(a=0\), zero labels, repeated feature vectors, and the vacuum state \(w=0\). The commutator identity is used on its coherent-vector domain, not on arbitrary vectors outside the domain.

A separate kernel-level check is useful. The normalized coherent Gram kernel is \(e^{-\|w-v\|^2/2}\). Differentiating in the first argument along \(a\) gives \(\langle(c_a^*-a\cdot w)f(w),f(v)\rangle=(a\cdot v-a\cdot w)\langle f(w),f(v)\rangle\). The mixed derivative in both arguments at equality is \(\|a\|^2\), independently confirming P1 and P5.

## 3. The actual physical denominator and constant-label state (P2)

The unit-feature normalization uses \(\rho_j=\kappa_j^{-1/2}\). Consequently
\[
\rho_j\langle f_j,f_t\rangle
=\rho_t\rho_j^2K_G(z_j,z_t)
=\rho_t K_G(z_t,z_j)/\kappa_j.
\]
Summing through the diagonal gives exactly \(\sum_{j\le t}\rho_j\langle f_j,f_t\rangle=Z_t\rho_t\). This is the original source-normalized row denominator. Replacing it by a normalized-Gram row sum would generally make P2 false when \(\rho_t\) varies.

The constant auxiliary label has drive \(U_{0,t}=\rho_tf_t\), since evaluating its prefix sum and dividing by \(Z_t\) returns normalized input \(\rho_t\). For
\[
H_{0,t}=\rho_tf_t+\frac1{1+p}\sum_{j<t}\rho_jf_j,
\]
the terminal evaluation is \(\rho_t(Z_t+p)/(1+p)\). Multiplication by \(B_t=I-pP_t/(Z_t+p)\) therefore subtracts exactly \(p\rho_tf_t/(1+p)\). Adding the next drive yields the formula at \(t+1\); at \(t=1\) the previous sum is empty. This proves P2, including the base case and the required diagonal factor. The exclusions \(p=-1\) and \(p=-Z_j\) suffice. Coincident excluded values do not require a distinct-eigenvalue assumption.

## 4. The true derivative drive and commutator (P3)

The unnormalized coherent derivative feature of the inherited physical representation is \(\Psi_{a,w_t}=c_a^*\Phi(w_t)\). Multiplication by \(\kappa_t^{-1}=\rho_t^2\) gives exactly \(U_{a,t}=\rho_tc_a^*f_t\). This is the true label drive, not a freely selected sequence of tangent vectors. The constant-label auxiliary state is used only for the algebraic decomposition.

For each vector in the domain of \(c_a^*\), adjointness with \(c_af_t=y_tf_t\) proves \(P_tc_a^*=y_tP_t\). With the commutator ordered as \(B_tc_a^*-c_a^*B_t\),
\[
[B_t,c_a^*]=\frac{p}{Z_t+p}(c_a^*-y_t)P_t.
\]
The sign is positive in this order. Subtracting the two driven updates cancels their newly added derivative drive exactly. Substituting P2 into the commutator term then cancels \(Z_t+p\) and gives
\[
E_1=0,\qquad E_{t+1}=B_tE_t+\frac{p\rho_t}{1+p}(c_a^*-y_t)f_t.
\]
The forcing's squared norm is \(|p/(1+p)|^2\rho_t^2\|a\|^2\), and it is perpendicular to \(f_t\) at the emitting slot. It is not necessarily perpendicular to later feature tests. This calculation remains valid for complex \(p\) because the state is in the inner product's linear argument and the original physical labels are real.

## 5. Exact ordered resolvent and finite evaluation (P4–P5)

Iterating P3 from zero, a forcing emitted at slot \(j\) first enters \(E_{j+1}\). Its subsequent factors through \(E_t\) are exactly \(B_{t-1}\cdots B_{j+1}\), with the earliest applied factor on the right. There is no \(B_j\) or \(B_t\) in this product, and the product is empty for \(j=t-1\). This ordering is essential for noncommuting projectors.

The inherited homogeneous resolvent satisfies \(R_t(w)=(1+p)\langle H_{a,t},f_t\rangle/(Z_t+p)\), \(p=w/(1-w)\). Equivalently, \((I-wM)^{-1}=(1+p)(I+pA)^{-1}\) for the same normalized generator. Since \(\langle c_a^*H_{0,t},f_t\rangle=y_t\langle H_{0,t},f_t\rangle\), the constant-state contribution is exactly \(\rho_ty_t=b_t\). The \(1+p\) from the resolvent cancels the denominator in the iterated forcing. The remaining term is precisely
\[
\frac{p}{Z_t+p}\sum_{j<t}\rho_j\left\langle B_{t-1}\cdots B_{j+1}(c_a^*-y_j)f_j,f_t\right\rangle.
\]
This verifies P4 with the full physical label term, normalization, factor order, and endpoint convention. When \(t=1\) or \(p=0\), the extra term vanishes as required. At \(w=1\) the stated change of variables has no finite value; the identity needs no assertion at that excluded parametrization endpoint.

Finally, adjointness gives \(\langle c_a^*f_j,f_k\rangle=y_k\langle f_j,f_k\rangle\). Subtracting the emitting component gives the exact difference \((y_k-y_j)\langle f_j,f_k\rangle\), with the sign in P5. This is also the direct derivative of the normalized Gaussian kernel from Section 2. The difference vanishes at equal labels, including \(k=j\); it does not in general vanish after propagation and testing at another slot. P5 permits direct finite evaluation of P4 without assigning an arbitrary feature direction at the emitting slot.

## 6. Independent exact check, author replay, and scope of acceptance

The independent `eq_physical_drive_checker_v01.py` uses a conservative scalar quarter-turn AR(2) with the **nonisometric** actual metric \(G=\operatorname{diag}(\log4,\log16)\), giving unequal gauges \(1/2\) and \(1/4\). It explicitly checks that the physical row denominator and normalized-Gram row sum differ on this example. It computes the derivative identities by mixed normalized-Gaussian differentiation, solves the unnormalized original physical matrix resolvent directly, and compares the result, after the exact similarity, with the chronological product of emitting-slot tangent evaluations. It checks every terminal up to seven at two real parameters, including zero, and one complex boundary-line parameter. The run passed **142 exact assertions** with SymPy 1.14.0. This route is independent of the author's constant-gauge driven-state recursion.

The author checker and body were copied to a temporary directory for replay. The run exited successfully, and the regenerated certificate matched the frozen `physical_drive_checkpoint_checks_v01.json` byte for byte, SHA-256 `cc8ad1e4482c316ddc5f8b9ddafb6f91ef26070420a14bc06a2df9d98d442f0c`. All author artifacts retained their pre-replay hashes. The attached receipt binds the author manifest, all declared files and dependencies, original question hashes, this review note, and the independent checker and certificate.

The finite checks do not verify an infinite Fock-domain claim, a uniform terminal bound, or a joint asymptotic. Those domain questions needed for P1–P5 are justified analytically above. The exploratory random calculations and allpass remarks in the manuscript are not used as theorem evidence. The orthogonality in P1/P3 is local to the emitting feature, and neither it, an integrated dual energy estimate, nor a frequency-domain contraction supplies the missing pointwise bound in time. The packet correctly leaves the original physical question open. No ledger, frozen contract, author proof, or earlier accepted receipt was changed.
