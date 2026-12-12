# P4 independent mathematical review

**Date:** 2026-12-12  
**Disposition:** **APPROVED after the initialization correction to FH-C9.3 and the notation integration audit. No outstanding mathematical or specification blockers were found in the reviewed P4 scope.**  
**Reviewer:** independent review agent, separate from the P4 author.

The approval concerns the finite-horizon mathematical bridge and its explicitly conditional implementation guarantees. It does not certify an unspecified exp implementation, an actual floating-point arithmetic graph, or a particular fp32/fp64 run. Those remain implementation premises, as the proof itself states.

## 1. Exact reviewed versions and scope

The repository HEAD observed during review was:

07eef70bbfc8187c6c23f9165b038e2a2beefee1

The following are SHA-256 hashes of the files actually read. The final approval binds to the **corrected current proof**, not merely to the earlier review package.

| File | SHA-256 |
| --- | --- |
| briefs/P4.md | 941828933522efdc425123f988bc58e5d28a4f45aa2da75adac53eee9c970133 |
| briefs/P4-report.md | aa70f25bc3034002fb0415f6762e0ffcef7fa14c9a8915fc79f99241d5d72d8a |
| docs/superpowers/specs/2026-12-12-ckd-finite-horizon-process-noise.md | 2108f4ba926ef39dfe9e4666b605bc5e69a83b8b541557f7e15a0ba8439ccee7 |
| research_materials/process_noise_finite_horizon/2026-12-12/04_PRECISION_BRIDGE.md — corrected current proof | **8f70873d6d7a3166509d84d5b9ed9a6a7dfbbe96ca7ad57236367652e615a8c2** |
| research_materials/process_noise_finite_horizon/2026-12-12/reviews/P4_review_package.diff | 573c6fd44f971731decc0502ca1b876b9d505fdacdea6a5117db54a2df56e804 |
| research_materials/process_noise_finite_horizon/2026-12-12/reviews/integration_notation_fix.diff | acebb959fd074140ff7f153bc9e5fa32d916c7615ec7dc8f1d79d6ceab6320f1 |
| evidence/CKD_Noiseless_Unified_2026-12-12.md | c8d64c01037ca8ceafe7cb6bda9fb1442e08d239e68bf951b2e74662eb6b6ae0 |

The proof contained in the review package had SHA-256:

fdb8aa09be217644130b7123f239efb78eb0f31ee94ba03fda40c80d993c79ce

I reconstructed the added files from that package and compared them with the current files. The author report is byte-identical. The current proof differs only by the initialization clarification at line 683 and the notation changes independently checked in §2 below; its line count remains 850. I also reconstructed the final proof from the original package using exactly those declared transformations and obtained the same final SHA-256. The original-source commit recorded by the proof is fcf87735d7104f99476d8081290d318a2044ff94.

The review read and checked the actual FH-C1–FH-C11 statements and arguments. The author report was treated as a navigation aid, not as evidence that its claims were correct. The relevant inherited C0–C9 results, particularly C.2–C.42, were checked against the supplied source where their transfer mattered. No numerical pilot was rerun. No proof, implementation, test, or other project file was edited by this reviewer; this review is the only file written by the reviewer.

## 2. Finding raised during review and its resolution

### P4-R1 — FH-C9.3 omitted the equal-initialization premise

**Initial finding:** The general defect identity FH-C9.1 correctly retains the homogeneous term $\bar M^L d^0$. In the original FH-C9.3 statement, the subsequent feedback bound omitted that term without explicitly requiring $d^0=0$. Its proof likewise began with an inequality that is valid only after the initial discrepancy has been removed.

This is a real statement gap if FH-C9.3 is read as a general affine-map theorem. A concrete counterexample is available within the ideal process geometry:

- Take $d=1$, $\tau=0$, physical $Q=1$, $T=3$, and the identically zero process and labels.
- Then all source weights are one, and the exact source layer matrix is $\bar M=-\operatorname{tril}(\mathbf 1,-1)$.
- Set $\bar X^0=0$ but $\widehat X^0=(0,1,0)^\top$, and execute the layer exactly.
- All local defects vanish, so one can take $\eta_p=\zeta_p=0$ and $\mathcal V=0$; nevertheless $\widehat X^1-\bar X^1=(0,0,-1)^\top$.

The original displayed FH-C9.3 would give a zero bound for this nonzero last-slot discrepancy. The first row in this counterexample is already zero; the failure is specifically the unaccounted initial discrepancy.

**Required correction:** State $d^0=0$ for FH-C9.3, or include explicit homogeneous initial-error terms in its bounds.

**Applied correction, independently verified:** The current proof now says:

> 更一般地，仍假设相同比较初值，即 $d^0=0$。若所有所需层的精确状态满足 …

With this premise, the displayed feedback proof is valid. This finding is **resolved**. It did not invalidate FH-C1–FH-C8 or the intended primary source algorithm, whose zero initialization was already explicit.

### Integration notation audit

The first corrected proof, containing the initialization fix alone, had SHA-256 1bf8cb370f1779b6726578d974d92d328d1267073596ff4d48ea0b189d30d859. The final proof was subsequently normalized to the project's shared notation. I read its changes in the integration diff and verified the resulting equations:

| Original local notation | Final notation | Mathematical effect |
| --- | --- | --- |
| $P_t=\phi_t\phi_t^*/\kappa_t$ | $\nu_t=\phi_t/\sqrt{\kappa_t}$ and $P_t=I-\nu_t\nu_t^*$ | Complementary projection convention. The update changes from $E_{t-1}(I-P_t)$ to $E_{t-1}P_t$, and the orthogonality statement changes consistently. The operator and energy identity are identical. |
| $a_n$ in dot-product underflow counting | $\alpha_{\rm dot}$ | Scalar rename; counts and bounds unchanged. |
| $a_T,b_T$ for triangular coefficient counts | $\mathfrak a_T,\mathfrak b_T$ | Renames reserve the process-energy and innovation-envelope symbols for their existing meanings. |
| Plain $\lambda$ for basic-operation absolute error | $\lambda_{\rm fp}$ | Rename only; $\lambda_{\exp}$ remains a separate exp error parameter. |
| Plain $G,G^{\rm out}$ in FH-C9.3 | $\mathfrak G,\mathfrak G^{\rm out}$ | Gain rename only; the geometric matrix $G$ is unchanged. |

The final two-head coefficient is correctly $\rho_q\mathfrak b_T$; no occurrence was left using the process amplitude $b_T$. The final hash matches the original reviewed proof with exactly these declared changes and the initialization fix. This audit found no new mathematical issue. Equations in this review use the final notation unless explicitly describing the earlier convention.


## 3. High-risk endpoint and rounding arguments

### 3.1 FH-C3: the noisy residual radius is the correct interface

With $\nu_t=\phi_t/\sqrt{\kappa_t}$ and $P_t=I-\nu_t\nu_t^*$ as in the final proof, the exact online error decomposition is

$$
E_t=E_{t-1}P_t-\xi_t\phi_t^*/\kappa_t.
$$

The two terms are orthogonal in Hilbert–Schmidt inner product because $P_t\phi_t=0$. This is a pathwise algebraic statement; dependence of future features on past innovations does not affect it. Summation gives the clean-error energy budget used in FH-C3. The sequence-space triangle inequality then yields

$$
\left(\sum_{s<T}\frac{\|r_s\|^2}{\kappa_s}\right)^{1/2}
\le \sqrt{a_0+S_{T-1}}+\sqrt{S_{T-1}}=A_T.
$$

This bound is conservative but valid. It contains exactly the already revealed innovations. The artificial final label $Y_T=0$ produces an artificial residual $-v_T^*$ and is correctly excluded by $P_{<T}$. Including that final residual would invalidate the advertised replacement argument.

The label bound

$$
\|U\|_F\le \sqrt{(T-1)a_0}+\sqrt{S_{T-1}}
$$

also follows from the actual noisy labels, rather than a noiseless-label assumption. No martingale or IID hypothesis is used in either bound.

### 3.2 FH-C4: accretivity gives the stated coordinate-wise endpoint constants

For the true exponential-kernel Gram matrix, $\Gamma\succeq0$ and $\Gamma_{tt}=1$, so

$$
H_T+H_T^\top=I+\Gamma\succeq I.
$$

For each coordinate, $\|\Delta_i\|_2\le h$ implies

$$
(H_T+\Delta_i)+(H_T+\Delta_i)^\top\succeq(1-2h)I.
$$

Writing $J_i=(H_T+\Delta_i)^{-1}$ and $\alpha=1-2h$ gives

$$
J_i+J_i^\top\succeq\alpha J_iJ_i^\top.
$$

The unit diagonal of $J_i$ is essential: its diagonal entries are exactly one because $\Delta_i$ is strictly lower triangular. Taking a diagonal element therefore proves

$$
\|\mathbf e_t^\top J_i\|_2^2\le 2/\alpha,\qquad
\|\mathbf e_t^\top(I-J_i)\|_2^2\le 2/\alpha-1.
$$

Subtracting the exact and perturbed equations gives exactly FH-C4.4. The last column of every $\Delta_i$ is zero, which legitimizes replacing the full residual by the strictly past residual $w$. Applying the row bounds coordinate by coordinate and then Minkowski across the three error sources gives FH-C4.2. The simplified constants $2$ and $\sqrt3$ for $h\le1/4$ are correct.

The proof permits different effective matrices $\Delta_i$ for different output coordinates. It does not assume that the floating-point computation induces one common matrix, and it does not introduce an unwarranted $\sqrt d$ factor. **FH-C4 is valid.**

### 3.3 FH-C5: actual cache, effective coefficients, and all additive underflow terms

The reference $\bar V$ uses the actual cached $\bar q$ and $\bar Y$, including score rounding, exp error, and final conversion. It is not silently replaced by an ideal exp of stored fields. Consequently the preparation/operation separation uses the correct common computational data.

For one output coordinate, a source contribution travels through a subtraction, multiplication, and a bounded number of sequential additions. The conservative $T+1$ multiplicative-path count is sufficient. Normalization converts each ideal coefficient to $\Gamma_{ts}$, whose absolute value is at most one. Frobenius domination of spectral norm therefore gives

$$
h_{\rm pre}=\mathfrak b_T\rho_q,\qquad
h_{\rm op}=\mathfrak b_T(1+\rho_q)\gamma_{T+1}.
$$

The additive residual error from each subtraction must be multiplied by its cached weight. The proof includes this contribution. Multiplication and accumulation each contribute at most one additional absolute error per source. In normalized coordinates this yields the per-row, per-coordinate bound

$$
|c_{ti}|
\le
\frac{\lambda_{\rm fp}(1+\gamma_{T+1})(3+\rho_q)(t-1)}
{\sqrt{\kappa_-}}.
$$

Squaring and summing over rows and coordinates produces precisely the factor

$$
\sum_{t=1}^{T}(t-1)^2
=T(T-1)(2T-1)/6
$$

in FH-C5.4. The subtraction, multiplication, and sequential-sum absolute underflow terms are all present.

The preparation residual estimate is also correct. It is taken on the first $T-1$ principal block, where

$$
(A_{\rm pre})_{<T}(\bar w-w)_{<T}
=(e_Y)_{<T}-(\Delta_{\rm pre})_{<T}w_{<T}.
$$

The inverse bound gives

$$
\|\bar w\|_F
\le A_T+\frac{2(h_{\rm pre}A_T+\nu_Y)}{1-2h_{\rm pre}}
=\frac{A_T+2\nu_Y}{1-2h_{\rm pre}}.
$$

Subtracting the actual-cache exact equation from the computed equation then gives a forcing $\Delta_{{\rm op},i}\bar w_i+c_i$ and an inverse controlled by the total $h$. This is exactly the claimed operation-only bound FH-C5.6. The preparation-only bound follows from FH-C4 with $c=0$ and $h=h_{\rm pre}$.

Both endpoint separation bounds are used in the stable-depth regime $L\ge T-1$. The joint FH-C4 bound already contains preparation and operation error; the instruction not to add it again to the preparation bound is necessary and correct. **FH-C5 is valid.**

## 4. Preparation graph, explicit precision, and numerical range

### 4.1 FH-C6: the preparation error constants close

The field replacement bound keeps the exact physical $G$ fixed as the comparison object. Storage of $\bar G$ is a preparation perturbation; no change of the model's metric or kernel is made.

The matvec and outer dot-product calculation supports the stated error bound. In particular, the two multiplicative dot-product factors combine using

$$
(1+\gamma_n)^2\le 1+\gamma_{2n},
$$

and the propagated matvec absolute error is multiplied by the outer stored-state amplitude. This is why the term $\alpha_{\rm dot}[1+n\bar B(1+\gamma_n)]$ is required in $E_{\rm dot}$; it is included. The final score subtraction accounts for two dot errors, its own relative error, and its absolute error.

The conversion from a score error to a weight error,

$$
\rho_q=e^{\beta_\sigma}(1+c_{\exp}u)-1+\lambda_{\exp}/q_-,
$$

correctly keeps the exp absolute error separate and divides it by a lower bound on the true positive source weight. The ordinary arithmetic model alone does not justify an exp accuracy claim, and the proof explicitly requires the independent exp contract, including final cache conversion. The label preparation bound uses the true weighted label norm and counts only past label fields.

### 4.2 FH-C7: the closed-form sufficient precision is algebraically sufficient

I checked the constants against FH-C6 and FH-C5, rather than inferring correctness from the inherited formula.

Under $u\le1/K_{\rm src}$ and $\lambda_{\rm fp},\lambda_{\exp}\le u$:

1. $\bar B\le B_0$, $\bar G_1\le G_0$, $\gamma_{2n}\le4nu$, and $\alpha_{\rm dot}\le4nu$.
2. The displayed $C_{\rm dot}$ and $C_\sigma$ bound the complete dot/score error, so $\beta_\sigma\le C_\sigma u\le1/2$.
3. The exponential inequalities on $[0,1/2]$ give $\rho_q\le C_qu\le1/2$.
4. $\gamma_{T+1}\le2(T+1)u\le1$ and $\mathfrak b_T\le T-1$ for $T\ge2$, giving $h\le C_hu$.
5. The separate $4C_h$ requirement gives $h\le1/4$.
6. The physical row-count estimate gives $\nu_{\rm abs}\le C_{\rm abs}u$, while $\nu_Y\le u(U^\sharp+L_Y^\sharp)$.

Substitution into FH-C4.3 yields exactly the final tolerance term in FH-C7.1. The ceiling and maximum therefore provide a sufficient integer choice of $p$ when the accompanying exponent/range and exp-contract premises hold. No hidden noiseless residual radius remains in this calculation.

The process substitutions are valid: the shared $G$-isometry gives $R_T$, $\kappa_t\in[1,e^{R_T^2}]$, and completion of the square gives the sharper source-weight upper bound $e^{R_T^2/4}$. The label coordinate range can use $z_{s+1}$ because $s<T$. The current unrevealed label is unnecessary.

The proof correctly exposes the growth of $e^{R_T^2/2}$ and $q_-^{-1}=e^{2R_T^2}$. The old fixed-scale logarithmic precision statement is not promoted to a uniform natural-process result as $H$ grows.

For V-MDS, the rotated martingale maximal bound and Markov bound give the two stated events; their union bound has the correct failure budget. The precision/range theorem is applied pathwise on the intersection. The proof does not condition on a future-dependent global event and then reuse the original martingale-difference identity.

### 4.3 FH-C8: forward and synchronous ranges are different and both are justified

The gradual-underflow scale $\lambda_{\rm fp}=2^{e_{\min}-p}$ and the sufficient inequality for $e_{\min}$ match the stated effective-precision convention. Flush-to-zero requires a different absolute-error bound, as the proof says. Exp underflow retains its own $\lambda_{\exp}$ premise.

For forward substitution, the completed principal-block equation is

$$
(H+\Delta_i)\widehat w_i=U_i+e_{Y,i}-c_i.
$$

Comparison with the true past-residual equation gives

$$
\|\widehat w\|_F
\le
\frac{A_T+2\nu_Y+2\nu_{\rm abs}}{1-2h}=B_{\rm res}.
$$

The $\nu_{\rm abs}$ term is required and is present. Principal-block restriction preserves the norm upper bounds. The proof bounds a new row using already completed residuals, rather than using the as-yet uncomputed current-row residual to justify its own arithmetic.

The normalized absolute-product sum is bounded by

$$
(1+\rho_q)\sqrt{\kappa_+T}\,R_{\rm rnd}.
$$

Including the rounding factors and additive terms gives the stated conservative $M_{\rm fwd}$. This covers differences, products, partial sums, stored states, and their pre-round values.

For synchronous layers, the separate row induction is sound. With $a=2(1+\rho_q)q_+$, the proof obtains

$$
\sup_\ell|\widehat V_t^\ell|
\le (Y_b+3\lambda_{\rm fp})\big[(1+a)^{t-1}-1\big].
$$

The use of $q_+\ge1$ is consistent with bounding the source coefficients including their unit diagonal, and is satisfied by FH-C7.2. The subsequent $M_{\rm sync}$ bounds differences, products, and partial sums. The proof does not apply the forward residual-energy bound to unstable synchronous transients.

The preparation range uses absolute dot-product sums; the displayed $H_{\max}$ also bounds partial outer-dot sums after propagation of the matvec error. The separate exp contract covers the function's internals. The maximum-finite-number tests and the first-possible-overflow induction avoid a circular assumption of finite execution. **The range arguments are sufficient, although deliberately conservative.**

## 5. Algebra, stabilization, transfers, and composition

### FH-C1 and FH-C2

The fixed point is unique because $H_T$ is unit lower triangular. Zero initialization and the fact that the forcing itself contains $N_T$ give the finite series through $N_T^{T-1}U$. This establishes $T-1$ layers; nilpotence alone would only establish the more general $T$-layer statement for arbitrary initialization.

The identity

$$
I-(I-H_T^{-1})(I-H_T^{-1})^\top
=H_T^{-1}\Gamma H_T^{-\top}
$$

proves the normalized fixed-point contraction. The unit diagonal then gives the $\sqrt2$ inverse-row bound and the posterior residual certificate. No positive-definite Gram assumption is needed; positive semidefiniteness is enough.

The floating-point stabilization proof is a deterministic causal-dependency induction. Static caches, the same row expression and accumulation order, old-snapshot reads, and fixed zero first row ensure that equal inputs produce identical bit patterns. It does not infer bitwise equivalence from a real-arithmetic simplification. Its finite-execution premise is supplied separately by FH-C8. Underflow of a cached weight does not invalidate stabilization, although it can prevent a small-error certificate.

### FH-C9 and row(source)

The general affine defect identity is exact, and the source path count bounds both maximum column sum and maximum row sum, justifying the spectral norm bound. For an operation-only comparison, the use of the actual-cache matrix and $\bar\varrho$ is correct.

After the correction in §2, the feedback argument is valid: for equal initial states, the finite-layer maximum error satisfies

$$
E\le \mathfrak G[\eta_p(\mathcal V+E)+\zeta_p],
$$

which closes when $\eta_p\mathfrak G<1$. The endpoint version then uses the same closed defect bound and the endpoint gain.

The independent row bound FH-C9.4 is also valid. In the ordered-word expansion of $M_{\rm row}=D_0+L_0$, words with $j$ strictly lower-triangular factors are bounded by $\rho_0^{k-j}|N_T|^j$ in absolute value. There are at most $\binom{k}{j}$ such placements, and terms with $j\ge T$ vanish even with diagonal factors interspersed. For fixed $T$, the resulting polynomial-times-geometric bound tends to zero. Its conversion to FH-C9.5 uses the already proved fixed-point norm bound.

The two-row formula supplies a genuine non-finite-termination example. It prevents transfer of source's $T-1$ stabilization to row(source). The inherited C.8–C.15 constants depend on positive Gram geometry and common denominators, not on noiseless labels; the replacement by the noisy label norm is therefore legitimate. Prepared row coefficients are not asserted to form a true Gram matrix. The inherited local-defect formulas compare to the appropriate ideal map and retain their denominator and feedback conditions.

### Separate two-head transfer

The C.42 branch remains separate. Its local coefficients depend on the actual label norm, kernel/preparation bounds, and the specified arithmetic graph. Its ideal state envelope follows from the source fixed-point and path bounds for arbitrary labels, so the noisy-label replacement is legitimate. The proof does not grant this graph deterministic finite stabilization or the simplified strict-past endpoint guarantee.

### FH-C10

The endpoint decomposition uses the same physical trajectory, query, exact metric, and physical output units. The preparation and operation terms are neither collapsed into the physical innovation nor added twice. Source stable depth eliminates only the finite-depth term.

The RMS result is the sequence-space triangle inequality. Squaring the sum preserves the necessary cross terms. The proof properly distinguishes an average-learning bound from a specified last-slot-learning guarantee.

The bounded-process statistical bound uses the strict-past energy estimate

$$
\sum_{t\le H}\|e_t\|^2/\kappa_t\le a_0+S_{H-1},
$$

followed by the deterministic kernel-scale conversion. This supports FH-C10.3 and makes no long-horizon consistency assertion.

The noisy next-state identity requires a causal numerical predictor, causal precision selection, and the relevant second moments. Those premises are stated. The current innovation's conditional cross term then vanishes, giving exactly one additional $s_t^2$ term. A bound certified only on a high-probability range event is correctly not promoted to an unconditional expected physical risk.

### FH-C11

The storage sum is correct: the listed buffers contribute

$$
m_T+2nT+n^2+(4T-1)d+T.
$$

The preparation cost, per-layer cost, and distinction between $O(dT^3)$ direct synchronous execution and $O(dT^2)$ same-graph forward substitution follow from the stated loop counts. The proof does not claim that forward substitution removes the quadratic cached-weight storage. Exponent storage is explicitly distinct from the effective precision $p$.

## 6. Specification compliance

| Requirement | Review conclusion |
| --- | --- |
| One natural finite-horizon process; future inputs depend on earlier innovations | Satisfied. All central precision results are pathwise on the realized prefix. |
| Exact $G_\tau$, actual exponential kernel, fixed $W_g$ | Satisfied. Stored metric/field discrepancies are preparation errors relative to these fixed objects. |
| Source online gain $\omega_t=1$, layer step $\eta=1$ | Satisfied. No unstated online-gain or solver change appears. |
| Query $T$ uses only $T-1$ revealed labels | Satisfied. The final zero is an explicit placeholder; residual and label budgets exclude the current innovation. |
| $H=1$ behavior | Satisfied. Zero output needs neither a label nor an exponent weight nor a layer. |
| No IID second-moment closure on the natural trajectory | Satisfied. None is used or asserted. |
| Correct noise residual substitution and state/rounding feedback | Satisfied by FH-C3–FH-C8. |
| Preparation versus operation reference uses actual cached weights | Satisfied in definitions, equations, and the operation-only bound. |
| Explicit $H$-dependent precision and exponent conditions | Satisfied. Precision, underflow, overflow, and exp-function accuracy remain separate premises. |
| Source, row(source), and self-slot two-head graphs distinguished | Satisfied. Their depth and floating-point guarantees are not interchanged. |
| Same-prefix endpoint and time-RMS physical errors | Satisfied. Squared risk includes cross terms; current innovation variance is counted once. |
| Random-radius events and failure budgets | Satisfied. V-MDS uses a stated intersection event; no unsupported unconditional exponential-moment conclusion is made. |
| Learning-bound limitation cannot be cured merely by increasing $p$ | Correctly stated as a limitation of the sufficient certificate, not as a lower bound on the actual error. |
| Independent review status and implementation limitations | Accurately separated. This review supplies mathematical approval for the exact corrected version above. |

## 7. Final disposition and remaining scope limits

**Approve the corrected P4 mathematical deliverable.** FH-C1–FH-C11 and the stated transfers are valid under their declared premises after the FH-C9.3 equal-initialization correction and the verified notation integration. The originally identified gap is closed, and no additional blocking correction is required.

This approval does not extend to unverified implementation claims. A concrete implementation still needs its actual exp/conversion contract, underflow mode, finite arithmetic graph, range check, and numerical-parameter inequality to be established before it is described as certified. Matching high-precision reference runs or matching synchronous/forward fixtures can provide implementation evidence but cannot replace those premises. These limits are already stated in the approved proof and are not unresolved mathematical defects.
