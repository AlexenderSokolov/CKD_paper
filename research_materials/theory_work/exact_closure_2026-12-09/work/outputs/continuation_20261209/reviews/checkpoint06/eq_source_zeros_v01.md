# Independent equation review: one fixed physical entrance with accumulating positive zeros

**Decision: ACCEPT, confined to the auxiliary entrance counterexample stated in the manuscript.** No original physical path or depth parent is closed. No invalid equation was found.

Reviewer: `/root/review06_equations`. Date: 2026-12-10. The reviewer did not derive, write, revise, or repair the submitted manuscript, author checker, or author certificate. The effective author set is **`/root/source06` and `/root@ckd-20261210-run06`**, as required by the separately frozen `authorship_addendum_v01.md`; both authors are excluded from the two required nonauthor reviews. This receipt binds that addendum together with the otherwise unchanged original body and manifest.

## 1. Exact object, question, and review boundary

The reviewed body is `Bsource_run06/physical_entrance_zeros_v01.md`, SHA-256 `b27d191b98dc529475d58d056053cd760a400567396e937f253ee1c75f4880ec`. Its manifest is `physical_entrance_zeros_manifest_v01.json`, SHA-256 `144b22bb6d682b9ea2966294152eddbdffb0367527d1487aa4e9f910bf0350c6`. The authorship addendum has SHA-256 `8bcfe05ce16cdd4ede7c8c22458cdb1fd6ca641db68fbb4dfaba1148eeb2af44`.

The original B task, original round-two B contract, frozen question register, review policy, and checkpoint-five audit were checked. The audit's paragraph after its remaining-parent table proposes a phase-specific finite-power lower bound on the normalized source entrance as one possible proof route. It explicitly allows other physical proofs. This packet refutes that proposed universal bound using an actual physical scalar system; it does not answer B3.3-paths, B3.4, or B3.6 in full. The distinction is material: the finite coefficient in equation (3) is the original residual, whereas the limiting normalized entrance is an auxiliary amplitude.

The substantive analytic inputs used here are Section 1 of `Bsource_completion/generic_phase_all_powers_v01.md` and the exact physical subset/coefficient identity in `all_powers_weak_metric_v01.md`. Their positive-kernel transfer statements were independently inspected in this review cycle. No arithmetic, almost-everywhere phase assertion, or weak-metric assumption from later sections is imported into the present construction. The new nonzero-mean theorem is mentioned in the body for scope only; the zero construction does not require that theorem.

## 2. Actual AR(2), metric, gauge, and label: equations (1), (4)–(7), and (13)

For the ordinary rotation matrix \(R_\alpha\), direct multiplication gives
\[
 C_\alpha J_\alpha=J_\alpha R_\alpha,
 \qquad C_\alpha=\begin{pmatrix}2\cos\alpha&-1\\1&0\end{pmatrix}.
\]
Since \(\sin\alpha>0\) throughout the selected compact interval, \(J_\alpha\) is invertible. Thus \(P=J_\alpha^{-T}J_\alpha^{-1}\) is SPD and \(C_\alpha^TPC_\alpha=P\), establishing the original conservative physical model. The actual metric \(G=gJ_\alpha^{-T}\operatorname{diag}(2,1)J_\alpha^{-1}\) is independently SPD, with determinant \(2g^2/\sin^2\alpha\). Its pullback is the anisotropic ellipse metric, and
\[
R_\alpha^THR_\alpha-H=
\begin{pmatrix}-\sin^2\alpha&-\sin\alpha\cos\alpha\\
-\sin\alpha\cos\alpha&\sin^2\alpha\end{pmatrix}\ne0.
\]
Consequently the construction uses a genuinely nonisometric actual metric, not merely a nonisometric change of labels.

The adjacent state is exactly \(z_\alpha(v)=(\cos v,\cos(v-\alpha))\). Evaluating its actual squared norm gives \(gU(v)\), with \(U=1+\cos^2v\). The Gaussian distance kernel in (6) follows from the same actual metric, while the physical one-step target is exactly \(\cos(v+\alpha)\); its first mark is therefore (7). Using a nonsymmetric factor with Gram matrix \(G\) leaves these two actual objects unchanged. The final adjacent initial pair and both companion coefficients in (13) are fixed once, after the nested limits are selected.

## 3. Positive activity continuity and the periodic zero-activity limit

On a compact set of the proposed positive parameters, the Gaussian kernel has a common positive lower bound and a finite upper bound. The inherited normalized positive transfer therefore forgets its terminal condition exponentially in the future length, uniformly in frequency and phase when a positive activity is fixed. Each finite transfer is continuous in those parameters. Their uniform limit is consequently jointly continuous, including as rational frequencies approach an irrational frequency. This use does not assert any continuity estimate uniform as activity tends to zero. None is needed: each nesting stage first fixes one positive activity and then chooses its own frequency neighborhood.

The same block contraction, with constants retuned on a compact positive-activity interval, gives a complex neighborhood of every positive real activity and hence the stated real analyticity on \((0,\infty)\). Only arbitrarily small positive neighborhoods are used by the proof.

For a fixed odd periodic orbit, write the normalized entrance as a probability \(\lambda_j(x)\) on its finite grid. Its exact first-step identity is
\[
\lambda_jf-\lambda_{j+1}f=xD_j(x)\{f_j-\lambda_jf\},
\qquad D_j(x)=\lambda_{j+1}(x)k_g(\cdot,j).
\]
The kernel bounds imply the left side is \(O(x)\|f\|_\infty\), uniformly in the finitely many positions. Every subsequential limit as \(x\downarrow0\) is therefore the same probability \(\mu\) at every grid position. Summing this exact identity around the finite cycle, dividing by \(x\), and passing to the limit gives \(\mu K=d\mu\), where \(d=\mu K1>0\). Positivity makes every coordinate of this eigenmeasure positive. Symmetry and pairing with the positive Perron eigenvector identify \(d\) with the top eigenvalue; simplicity and probability normalization then give \(\mu=\phi m\). This proves (9) for every fixed periodic approximant, without a rate or a small-divisor estimate.

## 4. The finite-period Taylor coefficient: equations (10) and (11)

For odd \(q\), the shifted grid \(X_{q,v+\pi/q}\) is the half-turn of \(X_{q,v}\), up to permutation. Simultaneous half-turn leaves the kernel unchanged and negates the true mark. Perron uniqueness transports the normalized eigenvector under the same permutation. Hence (10) is exact. The period \(2\pi/q\), real analyticity, and nontriviality imply that both signs occur in every open interval whose length exceeds \(2\pi/q\).

The Taylor calculation was rederived using the full normalized Perron recursion, not just the highest-harmonic shortcut. Let \(K(g)=\sum_lg^lK_l\), \(\phi(g)=\sum_jg^j\phi_j\), and \(d(g)=\sum_jg^jd_j\), with \(\phi_0=d_0=1\) and mean \(\phi_j=0\) for \(j>0\). At order \(j\), define
\[
E_j=\sum_{l=1}^jK_l\phi_{j-l}-\sum_{l=1}^{j-1}d_l\phi_{j-l}.
\]
Then \(d_j=\int E_j\) and \(\phi_j=E_j-d_j\). This establishes the claimed degree induction and keeps the normalization terms explicit. In each source integration at order \(j\), the degree is at most \(2j\). For \(j\le n=(q-1)/2\), it is strictly below \(q\), so every translated grid integral agrees with circle integration. The normalization integral has the same degree bound. Induction therefore identifies the entire finite-grid and circle coefficient recursions through order \(n\), independently of the translated phase.

For \(F_g=\phi_g e^{-gU/2}\), the exact transformed eigenfunction equation is
\[
F_g(t)=d_g^{-1}e^{-gU(t)}\int e^{g[2\cos t\cos s+\sin t\sin s]}F_g(s)\,dm(s).
\]
At order \(j\), the integral and eigenvalue factor together have query degree at most \(j\). If an order \(k<j\) is taken from \(e^{-gU}\), the total degree is at most \(2k+(j-k)=j+k<2j\). Thus only its order-\(j\) term contributes the extremal harmonics \(\pm2j\), with coefficient \((-1)^j/(j!4^j)\). All lower marked orders have degree below \(q\) and zero circle mean by half-turn parity. At order \(n\), only marked harmonics \(\pm q\) survive grid averaging. This yields exactly
\[
M_{p,q}(v,g)=\frac{(-1)^ng^n}{n!4^n}\cos(qv+\alpha)+O_q(g^{n+1}).
\]
There is no missing factor two, phase sign, scalar eigenvalue term, or grid normalization factor. The local remainder is only for each fixed finite \(q\), which is sufficient for the subsequent argument.

At phase zero, \(\cos\alpha>0\) on the chosen frequency interval, so the leading coefficient is nonzero. Finite positivity makes the Perron eigenpair locally real analytic for every \(g>0\); normalization by its positive grid mean is harmless. Analytic continuation on this connected interval and the nonzero coefficient near zero show that its real zero set is discrete. No uniform neighborhood in \(q\) is asserted.

## 5. The fixed metric scale and the single-system nesting

The countable union of the finite-matrix zero sets is countable. A scale \(g_*\in(1/100,1/50)\) outside it therefore exists and is fixed before any frequency or phase is chosen. The proposed nested rational-interval description also defines such a scale: each finite collection of analytic zero sets has an open dense complement, so a closed nondegenerate rational subinterval can be chosen inside that complement and the previous interior. Its length tends to zero. The unique intersection lies in every earlier zero-free closed interval. This is an exact existence and parameter specification; the manuscript does not promise an effective real-number decision algorithm or give a numerical representation of the final scale.

At each subsequent stage an arbitrarily large prime denominator supplies a reduced rational in the current frequency interval. Its phase period can simultaneously be made shorter than the current phase interval. Nontriviality and antiperiodicity then provide the required sign. Equation (9) is used at this one fixed finite orbit to choose a sufficiently small positive activity; it is not used uniformly over growing denominators.

Continuity at that positive activity gives an open rectangle of the same strict sign. Closed nondegenerate next-stage frequency and phase intervals can be chosen inside it, within the prior interiors, and with the prescribed small lengths. Intersecting the frequency rectangle with the approximation neighborhood still leaves an open interval. Removing the current rational and finitely many enumerated rationals leaves a nonempty open subinterval. The next-stage closed interval can therefore satisfy every stated requirement.

The nested interval lengths tend to zero, giving one limiting frequency and one limiting phase. Every rational in the initial frequency interval is excluded at a finite stage, so the limit is irrational. Membership in every approximation interval gives the strict nonzero estimates \(0<|\tau_*-p_n/q_n|<q_n^{-n}\); increasing denominators and unbounded exponents imply the Liouville property. The final point belongs to each closed rectangle already contained in a strict sign region, so the alternating signs in (12) survive at the limit. There is no boundary-loss argument or exchange of the limits \(x\downarrow0\) and \(q\to\infty\).

The activities decrease by at least a factor four. Continuity in positive activity and alternating strict signs give an exact zero in each disjoint interval \((x_{n+1},x_n)\). The selected zeros are positive, strictly decreasing, and tend to zero; the nonzero values at \(x_n\) also show that the entrance is not identically zero. Thus no positive finite-power lower bound can hold at every sufficiently small activity. This is a counterexample to that universal route statement even though its final parameters are specified through an existence construction.

## 6. Symmetry and physical scope at the final parameters

The irrational final orbit has full circle closure. Its positive Perron function is invariant under half-turn by uniqueness; the true mark is odd under half-turn. Its actual physical Perron mean is exactly zero. The nonisometry shown in Section 2 remains true at the final frequency. This places the example in the zero-mean, infinite, nonisometric class for which the optional entrance bound was proposed.

The identity (3) continues to involve a finite signed coefficient. An entrance zero at an activity does not annihilate that coefficient, its saddle-window derivatives, the nonprincipal arcs, or the finite-transfer correction. The body explicitly preserves this distinction. No successful physical schedule, no physical path counterexample, no all-slot residual limit, and no depth optimality conclusion is inferred from the auxiliary zeros. The original B parents remain PARTIAL.

## 7. Exact computation, replay, and preservation

The independent `eq_source_zeros_checker_v01.py` uses standard-library rational arithmetic to construct every coefficient of the normalized eigenfunction and eigenvalue through order six. It directly checks the coefficientwise eigen-equation, normalization, parity, query-degree bounds, absence of earlier finite-grid aliases, and the complete marked grid averages for odd grid sizes 3, 5, 7, 9, 11, and 13. These sizes are algebraic checks of the formula; the construction itself uses admissible prime denominators in the stated frequency interval. The checker additionally constructs an exact rational instance of the physical companion, conserving witness, actual SPD metric, pullback, and nonisometry. It records **4,655 exact assertions**. The count includes every explicit no-alias assertion in the finite recursion.

The author checker was copied with its body into a temporary directory and replayed there. It exited successfully, and its generated certificate matched the frozen author certificate byte for byte: SHA-256 `05d8943da8ed336e9c66949332da654aa971b3eaeb7b3ed6009f99d23684eb64`. All manifest-declared dependencies and artifacts matched their actual hashes. The body, manifest, author checker, author certificate, and authorship addendum retained their pre-replay hashes.

Finite checking supports only the listed algebraic orders and matrix identities. The all-order Taylor statement, uniform positive-activity limit, fixed-scale selection, infinite nesting, and exact accumulating zeros are accepted on the analytic arguments above. No finite run is presented as a certificate of the infinite construction. The accompanying JSON binds the proof, manifest, addendum, original question hashes, inspected dependencies, this review note, both checkers, and both certificates using WORK-relative paths. No author file, inherited proof, frozen contract, acceptance ledger, or parent status was modified.
