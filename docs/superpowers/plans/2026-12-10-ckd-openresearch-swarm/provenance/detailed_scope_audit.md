# CKD handoff scope audit: eight independent mathematical workers

Read-only audit of `CKD_paper` at commit `25800133932bd1dd3bc45f2a898d972c6c9c2828`. This document is a scope and evidence map, not a new proof or a mathematical acceptance receipt. No existing project file was changed.

**Path conventions.** `W` is `research_materials/theory_work/exact_closure_2026-12-09/work`. All evidence paths below are relative to `W`. `C` abbreviates `outputs/continuation_20261209`; thus `C/run08/...` expands to that exact directory.

## 1. Controlling snapshot and coverage

The controlling contract is `plan/04_QUESTION_REGISTER.json` with 62 original questions, read together with `tasks/A_L1_L2_ALL_REMAINING.md`, `tasks/B_DEPTH_ALL_REMAINING.md`, and `tasks/99_INTEGRATION.md`. `outputs/CLOSURE_LEDGER.json` has 43 PROVED, 4 FIXED, 4 CLASSIFIED, 2 INTEGRATED, and 9 PARTIAL entries: **53/62 accepted; INCOMPLETE**. Run 08 adds eight scoped packets and zero parent closures. The most current mathematical scope is in `C/run08/integration/{remaining.json,scope_audit.md,accepted_results.json}`. Several prose summaries inside the root closure ledger predate runs 07–08; their omission of newer results does not reopen those results.

The nine remaining original parents are:

| Parent | Unclosed obligation | Proposed workers |
|---|---|---|
| A-L2.3 | Fixed radical endpoint and valley; remaining frozen arithmetic-family regimes | W1, W2, W3 |
| B3.3-universal | Matched-row arbitrary joint limit outside accepted sufficient domains; source universal assertion already refuted | W4 |
| B3.3-paths | Remaining matched-row prescribed paths and source specified-phase power regimes | W4, W5 |
| BP.2 | Same-trajectory physical ordered forcing comparison in remaining growth domains | W6, with W4 interface |
| B3.4 | Necessary/sufficient physical depth on growing prefixes beyond accepted classifications | W7, with W5 interface |
| B3.6 | Matching same-system/algorithm/target/path/precision rates; fixed cubic fine logarithmic envelope | W5–W8; director assembles coverage |
| I0.1 | Seven-volume final mathematical coverage and independent full review | Director/finalizer after mathematics |
| I0.2 | Actual synchronization of final frozen content and receipts | Director/finalizer after mathematics |
| I0.3 | Actual activity handoff/termination, clean replay, archive, external receipt | Director/finalizer in prescribed order |

The 53 accepted parents remain baseline: R0.1–R0.5; A2.1, A2.2, A2.3-pointwise, A2.3-uniform, A2.4; A3.1–A3.5; A4.1–A4.3; A-L2.1, A-L2.2, A-L2.4; B2.1–B2.6; BP.1, BP.3; B3.1, B3.2, B3.5; C1.X.1–C1.X.4; C2.1, C2.2, C2.3-old, C2.3-finite, C2.3-limit, C2.4, C2.6; C3.1–C3.4; C4.0–C4.5. Do not restart these as unproved tasks. The explicit run08 do-not-reopen list additionally calls out Q-EDGE, S-LINE-POS and S-LOG-FIXED.

## 2. Common assumptions that every task card must retain

For B work, fix one real conservative compact finite-frequency AR(2), its actual adjacent initial state, actual fixed SPD metric, and true physical output:

\[
x_{t+1}=A_1x_t+A_2x_{t-1},\quad z_t=(x_t,x_{t-1}),\quad
B=[A_1\ A_2],\quad y_t=Bz_t,\quad W_g=BG^{-1/2}\pi_1.
\]

The actual B-line metric need **not** be conserved by the companion; replacing it with a conserved metric changes the problem. A-family work instead retains its A1 full-companion conservation requirement \(C_{\rm sys}^{\mathsf T}GC_{\rm sys}=G\). Both use the actual Fock kernel and actual readout.

Every natural prefix starts with zero predictions and unit gain. At terminal slot \(T\), exactly \(N=T-1\) labels have been revealed; \(L\) counts computation, not extra labels. Neither carrying state across prefixes nor warm starts, new step sizes, replay, sliding windows, and access to the true terminal label are implicit alternatives. With

\[
Q_{ts}=1_{s\le t}e^{z_t^{\mathsf T}Gz_s-z_s^{\mathsf T}Gz_s},\quad
Z_t=\sum_{s\le t}Q_{ts},\quad A=\operatorname{diag}(Z)^{-1}Q,
\]

matched row has \(r^{(0)}=y\) and \(r^{(L+1)}=(I-A)r^{(L)}+\operatorname{diag}(A)y\). Source has \(r^{(L+1)}=y-(Q-I)r^{(L)}\). Their fixed point is shared, their finite-depth behavior is not. The diagonal drive cannot be discarded. All final B conclusions concern the Euclidean true physical terminal residual; auxiliary solver error, entire-prefix energy, Haar norm and feature norm require explicit bridges.

All source divergence assertions require \(y\not\equiv0\) on the actual orbit. A nonzero vector output does not imply that every scalar coordinate is nonzero. Zero physical output gives zero residual at all layers. A-family ratios exclude \(V=0\), where the actual error is zero. Fixed-system lower bounds keep \(A_1,A_2,B,G,z_1\) fixed along their infinite sequence. Family lower witnesses may vary with \(N\) only after the entire parameter tuple is fixed.

## 3. Complete run08 atom-to-parent map

All 23 atoms in `C/run08/integration/remaining.json` are accounted for below. An owner of a preserved atom maintains its accurate scope rather than reproving it.

| Atom | Parents | Current status | Handoff disposition |
|---|---|---|---|
| A-ENDPOINT | A-L2.3 | OPEN | W1 strict target |
| A-VALLEY | A-L2.3 | OPEN | W2 strict target |
| A-FAMILY | A-L2.3 | PARTIAL | W3 strict target |
| M-ALL | B3.3-universal | OPEN | W4 strict target |
| M-PATHS | B3.3-paths | PARTIAL | W4 strict target, separately from M-ALL |
| M-CONTINUOUS-COVARIANCE | B3.3-universal | UNPROVED_OPTIONAL_ROUTE | W4 optional method only |
| M-J | B3.3-universal | UNPROVED_OPTIONAL_ROUTE | W4 optional method only |
| BP-DUHAMEL | BP.2 | PARTIAL | W6 strict target |
| S-LOG-FIXED | B3.3-paths, B3.4, B3.6 | RESOLVED_SCOPED | W5/W7 preserve; do not reopen |
| S-POWER-FIXED | B3.3-paths, B3.4, B3.6 | PARTIAL | W5 strict target |
| S-LINE-POS | B3.3-paths, B3.4, B3.6 | RESOLVED_SCOPED | W5/W7 preserve; do not reopen |
| S-LINE-CRITICAL | B3.3-paths, B3.4, B3.6 | CRITERION_AND_COUNTEREXAMPLES_PROVED | W5/W7 retain accepted criterion and counterexamples; any residual depth claim states its new quantifier |
| Q-EDGE | B3.6 | RESOLVED_SCOPED | W8 preserve \(q_*=1\); do not reopen |
| Q-FINE-RATE | B3.6 | PARTIAL | W8 strict matching-rate target |
| NECESSITY-GROWTH | B3.4, B3.6 | PARTIAL | W7 strict target |
| I-FINAL-COVERAGE | I0.1 | OPEN | Director after all math parent coverage |
| I-FINAL-SYNC | I0.2 | OPEN | Director/finalizer; stage sync is insufficient |
| I-FINAL-RUNTIME | I0.3 | OPEN | Director/finalizer; stage stop/replay is insufficient |
| S-FINITE-POWER-ENTRANCE | B3.3-paths, B3.4, B3.6 | REFUTED_OPTIONAL_ROUTE | W5 preserve counterexample; not a new obligation |
| M-FULL-FACTORIZATION | B3.3-universal, B3.3-paths | REFUTED_OPTIONAL_ROUTE | W4 preserve counterexample; not a disproof of convergence |
| M-PHYSICAL-TANGENT-INTERFACE | B3.3-universal, B3.3-paths | EXACT_INTERFACE_POINTWISE_BOUND_OPEN | W4/W6 optional method; identities P1–P5 already available |
| S-PHYSICAL-OSCILLATION | B3.3-paths, B3.4, B3.6 | RESOLVED_SCOPED | W5/W7 preserve exact residual-system/schedule scope |
| S-TAIL-FIXED | B3.4, B3.6 | RESOLVED_SCOPED | W7 preserve exact all-tail theorem |

## 4. Recommended eight independent worker tasks

Each task starts from a frozen accepted interface, can proceed without a new theorem from another worker, and returns a manuscript, exact last-proved/first-missing statement, coverage delta and independently reviewable dependencies. Cross-task discoveries can be imported only as frozen interfaces. Eight workers is a work decomposition, not a claim that the current platform exposes eight concurrent slots. A seven-worker variant combines W1 and W2; do not combine W4 and W6 in a way that loses BP.2's distinct forcing-error requirement.

### W1 — A-ENDPOINT: the fixed radical ordinary arithmetic endpoint

**Strict target.** Decide the sign of the ordinary endpoint constant for the unchanged radical pair \(\alpha=(\sqrt2-1,2-\sqrt3)\), and therefore the exact pointwise CKD endpoint \(D_N^2=O(M_N^4/N)\). Keep the exact original physical trajectory and target.

**Last proved interface.** With \(\beta=(\sqrt2,\sqrt3)\),

\[
\lambda_d=\liminf_{\|h\|_\infty\to\infty}\|h\|_\infty^2\|h\cdot\beta\|_{\mathbb T},\quad
\lambda_s=\liminf_{q\to\infty}q\max(\|q\sqrt2\|,\|q\sqrt3\|)^2,
\quad \lambda_s^2/16\le\lambda_d\le2\sqrt{\lambda_s}.
\]

If \(p_q,r_q\) are nearest integers, then

\[
\lambda_s=\liminf_{q\to\infty}\max\{(p_q^2-2q^2)^2/(8q),\ (r_q^2-3q^2)^2/(12q)\}.
\]

The CKD endpoint fails iff these constants vanish. Equivalently, for every \(\epsilon>0\) infinitely many integer triples have both quadratic remainders smaller than \(\epsilon\sqrt q\). Positivity of the ordinary full infimum and positivity of this liminf agree here because every fixed nonzero integer form has positive distance. Neither sign has been decided.

**First missing claim.** A valid infinite proof of \(\lambda_d>0\) or \(\lambda_d=0\). A further finite height scan, an isolated Pell sequence for one radical, or a family with changing frequency does not supply it.

**Optional routes.** Simultaneous Pell remainders, lattice transference or another exact same-pair argument. The one-way implication from zero ordinary endpoint to the Littlewood conclusion for this pair is not an equivalence; proving a stronger independent multiplicative theorem is not a new CKD obligation.

**Review failures to test.** Ordinary maximum norm silently changed to a product; infimum/liminf swapped without bounded-height argument; finite positive minimum promoted to infinite positivity; one radical approximated without the other; loss of the original physical endpoint equivalence.

**Evidence.** `C/Aarithmetic_run06/endpoint_pell_reduction_v01.md` (1)–(4); `C/integration/A_ENDPOINT_PELL_ACCEPTANCE_v01.json`; `outputs/theory/A_L2_A1_algebraic_endpoint.md` (2); `C/Asharp/radical_endpoint.md` and its original acceptance. The recorded exhaustive height \(\le2^{1024}\) certificate is finite evidence only.

### W2 — A-VALLEY: exact lower logarithmic exponent on the same radical orbit

**Strict target.** Determine the exact value of

\[
\liminf_{N\to\infty}\frac{\log(ND_N^2/V^2)}{\log M_N},\qquad M_N=\log N/\log\log N,
\]

and obtain the matching physical lower/upper behavior with the same all-integer versus subsequence quantifiers. Do not replace this pointwise question with family minimax behavior.

**Last proved formula.** For the original radical orbit, all sufficiently large integers satisfy

\[
ND_N^2/V^2\ge c M_N^{3/2}/(\log M_N)^2,
\qquad 3/2\le\liminf\frac{\log(ND_N^2/V^2)}{\log M_N}\le2,
\qquad \limsup\frac{\log(ND_N^2/V^2)}{\log M_N}=4.
\]

More generally, the cone theorem's all-member family bound is \(cX^{3/2}(\log X)^{-2}\) for \(2\le\sigma<5\), \(cX^{3/2}(\log X)^{-5/2}\) for \(\sigma=5\), and \(cX^{1+2/(\sigma-1)}(\log X)^{-1-2/(\sigma-1)}\) for \(\sigma>5\), with \(X=M_N\). These are established lower bounds, not claimed matching exponents.

**First missing claim.** A sharper upper subsequence or stronger all-integer lower bound that pins down the remaining interval \([3/2,2]\), with the full infinite spectrum and physical numerator retained.

**Review failures to test.** Confusing the known limsup exponent 4 with the liminf; discarding factorial jumps or Bessel tails; assuming physical coupling from an operator worst vector; summing a lower bound without the simultaneous full-spectrum Gram interface; changing a radius with \(N\) on a fixed-orbit task.

**Evidence.** `C/Aarithmetic_run06/cone_valley_lower_v01.md` (2)–(5); `C/integration/A_CONE_VALLEY_ACCEPTANCE_v01.json`; `C/Asharp/curved_mass_band.md`; `outputs/theory/A_L2_fixed_orbit_log_time_valleys.md`; `outputs/theory/A_L2_two_frequency_target_tail_remainders.md`.

### W3 — A-FAMILY: all remaining frozen arithmetic constants and boundary geometries

**Strict target.** For the original fixed tuple \(\mathcal P=(d,g_-,g_+,r_-,r_+,c_+,L,\kappa,\sigma)\), classify the remaining nonempty regimes and their matching normalized and absolute squared visible-error suprema. Preserve extremal common constants and possible boundary-only realizations. A scoped enlargement is progress, not whole-parent closure.

**Last proved formulas and exact domains.** For \(\sigma>2\), let \(U\) be the interior of the realizable frequency set before arithmetic and \(b(\alpha)=\inf_{h\ne0}\|h\|_\infty^\sigma\|h\cdot\alpha\|\). If some \(\alpha_0\in U\) has \(b(\alpha_0)>\kappa\) (equivalently \(m(U\cap\{b\ge\kappa\})>0\)), then, for every sufficiently large integer \(N\),

\[
\sup_{\mathfrak F_2(\mathcal P),V>0}D_N^2/V^2\asymp_{\mathcal P}
\sup_{\mathfrak F_2(\mathcal P)}D_N^2\asymp_{\mathcal P}M_N^{2\sigma}/N.
\]

For \(\sigma=2\), if a closed coordinate square of sup radius \(2^{1-m}\), integer \(m\ge4\), lies in \(U\cap(0,1)^2\), the same statement with exponent 4 is accepted for \(0<\kappa\le2^{-6(52+4m)-34}\). Any allowed radius interval, including a singleton, is permitted. At \(m=4\), the bound is \(2^{-442}\). These are family suprema; witnesses may change with \(N\).

Before arithmetic, the complete independent-pair geometric criterion is

\[
d\ge2,\quad L^2\ge d/g_+,\quad
[d\ge4\ \text{or}\ (g_-<g_+\ \text{and}\ L^2>d/g_+)].
\]

This supplies some interior square in each feasible geometry. It does not settle a prescribed larger \(\kappa\).

**First missing claim.** For each remaining frozen nonempty tuple, establish the correct family rate, including \(\sigma=2\) outside accepted small-\(\kappa\) domains and \(\sigma>2\) outside the strict-interior-witness domain. A proof may use different constructions; the tuned-shell witness itself is not a mandatory method.

**Review failures to test.** Treating geometric nonemptiness before arithmetic as nonemptiness for the requested \(\kappa\); claiming all \(\sigma\ge2\) from small-\(\kappa\) results; using summable strip exclusion at the critical exponent two; changing the frozen readout/radius/metric bounds; transferring a minimax lower witness to every fixed member; conserving only an orbit subspace when the A1 contract requires full companion conservation.

**Evidence.** `C/run07/arithmetic/primitive_shell_v01.md` Theorem and (1); `C/run08/arithmetic/critical_primitive_v01.md` (1)–(3), (15), §8; corresponding run07/run08 accepted results and run08 arithmetic equation/adversarial receipts. The earlier `AFAMILY_GENERAL_SIGMA_ACCEPTANCE_v01.json` remains an additional accepted domain.

### W4 — M-ALL and M-PATHS: the remaining matched-row joint and prescribed-path question

**Strict targets.** Decide the original universal statement for matched row: every fixed lawful system has a uniform tail in the independent integers \(T,L\), or exhibit one fixed lawful system and a concrete unbounded violating pair/path. Separately classify the remaining original integer schedules \(L_T=\max(1,\lfloor c\log T\rfloor)\) and \(L_T=\max(1,\lfloor cT^\beta\rfloor)\), fixed \(c>0\), \(0<\beta\le1\). A universal counterexample alone need not classify the prescribed schedules.

**Last proved formulas.** On the actual character quotient, let

\[
D(k)=\max(\{1\}\cup\{|1-\chi(\alpha)|^{-1}:0<|\chi|\le k\}),\quad s_K=K\log(K+2).
\]

With the coefficient budget of joint (4), every actual SPD metric and every frequency relation, including finite factors, satisfies \(\eta_K\le Ce^{-b\sqrt K}\). The two special metric classes in joint §1 have the stronger \(Ce^{-bK}\). Therefore, with \(p=1/2\) generally and \(p=1\) only in those special classes:

\[
\log\log(e+D(k))=o(k^p)\ \Longrightarrow\ \text{uniform fixed-system joint tail},
\]

\[
\log\log\log(e^e+D(k))=o(k^p)\ \Longrightarrow\
\text{success for every diverging }L=O((\log T)^d),\ d>0\text{ fixed}.
\]

All finite exponential inverse-divisor growth rates already lie inside the first general test. Full-torus geometry is no longer a missing assumption: resonant has extended the general estimate to all character relations. Preserve old positive domains too, including finite/conformal/strip/deep-tail and run07 truncated-discrepancy domains.

The quantitative middle-contour interface is

\[
C[(\eta_K+e^{-s_K})\log(2L)+e^{Cs_K}(L^{-1/2}+D(JK)V\log(2T)/T)],
\quad V=\min(L,T^{1-c_0}),
\]

on the specified nondeep range. The other contour terms currently have joint qualitative control. This is not a numerical bound for the entire residual by itself.

**First missing claim.** Uniform joint decay, or a valid fixed-system violation, outside the union of all accepted arithmetic tests; and the corresponding leftover prescribed schedules and boundary equalities. Failure of a sufficient condition does not establish algorithm failure.

**Optional routes.** A terminal continuous-depth covariance \(C/T\) estimate, finiteness of the sandwich \(J\), and the physical tangent-drive identities. Full-matrix \(C\preceq K AHA^*\) for every prefix is already refuted for one fixed irrational circle, even allowing system-dependent finite \(K\); this does not refute terminal covariance control or matched-row convergence.

**Review failures to test.** Density-one or layer means promoted to pointwise path control; moving to a nearby good layer instead of the original schedule; arithmetic nontrivial characters not merged before taking \(D(k)\); special \(p=1\) extrapolated to arbitrary metrics; diagonal/fixed-point correction omitted; constants silently uniform over a family; new layer/phase varying system mistaken for a fixed example.

**Evidence.** `C/run08/joint/finite_drive_v01.md` (4), (6), (9) and §§1,5; `C/run08/resonant/ideal_localization_v01.md` (1), application paragraph; `C/run08/frame/complex_orbit_v01.md` plus `C/run08/integration/erratum.md`; `C/run07/joint/truncated_discrepancy_v01.md`; `C/integration/B_JOINT_LYAPUNOV_FACTORIZATION_ACCEPTANCE_v01.json`; `C/integration/B_JOINT_PHYSICAL_TANGENT_DRIVE_ACCEPTANCE_v01.json`.

### W5 — S-POWER-FIXED: source power schedules at the remaining specified phases

**Strict target.** Classify failure/success on the remaining specified initial phases/components of the original fixed-system power schedules after subtracting all accepted domains. Retain the true scalar or vector physical target and its signed cancellations. The essential unclassified interval is \(\beta_r\le\beta\le1/2\), subject to old-domain subtraction, with \(\beta_r=[1+(r+1)(r+2)/2]^{-1}\). For rank one retain the stronger old unconditional failure result \(\beta<1/3\), so do not unnecessarily reopen \([1/4,1/3)\).

**Last proved formulas.** For \(L_T=\max(1,\lfloor cT^\beta\rfloor)\), write

\[
\Lambda=\limsup_T\frac{\log\|r_{T,\mathrm{src}}^{(L_T)}\|}{L_T\log(T/L_T)}.
\]

At every specified initial phase/component with nonzero physical output and arbitrary arithmetic, \(\Lambda=1\) for \(1/2<\beta<1\). For \(0<\beta<\beta_r\),
\((1-2\beta)/(1-\beta)\le\Lambda\le1\). The latter positive lower bound also applies to \(0<\beta<1/2\) if source (3)'s gap condition holds at unbounded integer scales. With \(Q_T=\lfloor T^{\beta+\delta}\rfloor\), that condition excludes distances in \([T^{-(1-\beta+\delta)},T^{-(1-2\beta-\delta)}]\) for every character of length \(\le2Q_T\), retaining torsion. It permits even smaller divisors.

For all \(0<\beta<1\), \(\Lambda<1\) implies that every scalar entrance satisfies

\[
|R_h(x)|\le C\exp[-a_1x^{-\beta/(1-\beta)}]\quad\text{for all sufficiently small }x>0.
\]

Thus violating this flatness in one scalar projection proves \(\Lambda=1\); satisfying it does not prove success. \(\beta=1/2\) is not an established algorithmic transition.

**Previously resolved scopes to retain.** Every nondecreasing diverging at-most-polylog schedule has log-limsup 1 for all specified phases and arbitrary actual metric/arithmetic. Positive-pressure linear slopes are settled, and critical linear slopes have accepted all-entrance-order tests plus fixed DC and zero-DC Liouville counterexamples. Retain the run07 common exceptional-set theorem and old actual-isometric, finite-closure, nonzero-Perron-mean, weak-metric, sparse-divisor and physical-oscillation domains. Zero DC is not the same as zero Gaussian-weighted Perron mean.

**First missing claim.** Determine the prescribed schedule on the remaining exceptional specified phases in the unclassified interval, including endpoints not covered by a retained theorem. If only a positive limsup lower bound is achieved, report failure accurately; do not upgrade it to limsup 1 or every-slot divergence. Matching exponents within such domains can support B3.6 but are a distinct claim from failure.

**Optional route already refuted.** A universal finite-power lower bound on the entrance near zero is false: an accepted fixed non-isometric scalar AR(2) has infinitely many positive entrance zeros approaching zero. That fact alone has no prescribed-path success/failure implication.

**Review failures to test.** Haar-almost-every phase upgraded to every specified phase; residual or dense-G-delta set confused with measure one; phase-dependent bad subsequences assumed common across all phases or uncountably many schedules; source normalization changed to row normalization; absolute path sums used as signed lower bounds; nearby plateau depth substituted without a valid transfer; zero target missed.

**Evidence.** `C/run08/crossing/last_crossing_v01.md` (1)–(2); `C/run08/source/clustered_plateaus_v01.md` (1)–(3); `C/run07/phase/common_exception_v01.md`; `C/Bsource_completion/sparse_divisors_v01.md`; `C/integration/B_SOURCE_PHYSICAL_ENTRANCE_ZEROS_ACCEPTANCE_v01.json`; other retained acceptance paths listed explicitly in run08 remaining.json.

### W6 — BP-DUHAMEL: complete the true forcing comparison, with its own lower bounds

**Strict target.** Control the actual same-trajectory ordered sum

\[
\rho_T^{(L)}=\left[\sum_{j=0}^{L-1}(I-A)^{L-1-j}H^{(j)}\right]_T
\]

with a computable full finite \((T,L)\) envelope, useful improved bounds in still-uncovered growing-depth domains and the interfaces required by the frozen B3 schedules. Any assertion of tightness requires a lower bound for this same difference, not a lower bound on the total prediction error.

**Last proved interface.** For the fixed cubic system in W8 and its actual physical first coordinate,

\[
|[r_t^{(L)}]_1-f_L(\theta_t)|\le C_1 L/t+C_2L(L-1)/(2\sqrt t)
\le C(L/t+L^2/\sqrt t)
\]

for all integers \(t\ge1,L\ge0\). General same-system finite-depth comparisons and the run08 middle-contour formula in W4 are also accepted. The latter does not furnish a fully quantitative whole-residual bound without the remaining contour contributions and physical correction.

**First missing claim.** A complete ordered forcing-difference bound on the still-uncovered general-metric/arithmetic/growth domains, with correct constants and rounding, followed by same-object lower bounds wherever optimality or non-improvability is claimed. Source fixed-point convergence, matched-row convergence, and a spectral window lower bound do not by themselves supply this.

**Review failures to test.** Replacing correlated physical \(H^{(j)}\) by independently chosen worst inputs; reversing chronological products; dropping first-slot, diagonal, negative-frequency, query-normalization or boundary terms; counting only the middle contour; an arbitrary maximizing vector being called physically realizable; using the old incorrectly labeled spectral norm instead of the actual weighted induced maximum norm.

**Evidence.** `tasks/B_DEPTH_ALL_REMAINING.md` §6.2; `outputs/theory/B_PROPAGATION_FORCING.md`; `C/Bwindow/short_log_half_window_v01.md` (5)–(8); `C/run08/joint/finite_drive_v01.md` (6)–(9); `C/run08/resonant/ideal_localization_v01.md`; `C/run08/integration/erratum.md` (cross-block equality must be read as the stated inequality).

### W7 — NECESSITY-GROWTH: distinguish first hit, given depth and the all-deeper tail

**Strict target.** Pair sufficient and necessary depths on the same growing prefixes, fixed system, metric, target, accuracy and original path. Address the remaining first-hit/equality/critical-single-layer/shrinking-accuracy cases while preserving exact accepted fixed-prefix and all-tail classifications. Include the physical fixed-point floor and cancellation; do not redefine the error as solver error.

**Last proved source all-tail formula.** For a fixed nonconstant orbit and nonzero physical output, arbitrary actual SPD metric and arithmetic, define

\[
n_T(\epsilon_T)=\min\{l\ge0:\sup_{j\ge l}\|r_T^{(j)}\|\le\epsilon_T\}.
\]

If \(|\log\epsilon_T|=o(T)\) and \(\|r_T^*\|=o(\epsilon_T)\), the accepted positive-saddle test \(J_l\) gives

\[
n_T(\epsilon_T)=\min\{l\in I_T:J_l\le\epsilon_T\}+O(1),\qquad n_T/T\to c_*.
\]

Its foundation is \(\max(\|g_T(l)\|,\|g_T(l+1)\|)\asymp\sup_{j\ge l}\|g_T(j)\|\asymp J_l\), with \(r_T^{(l)}=r_T^*+(-1)^lg_T(l)\). If pressure and derivative discrepancies are both \(O(1)\), fixed positive tolerance has

\[
n_T(\epsilon)=\begin{cases}
c_*T-(k+1)\log T/(2t)+O(1),&k\ \mathrm{even},\\
c_*T-(k+2)\log T/(2t)+(\log\log T)/t+O(1),&k\ \mathrm{odd}.
\end{cases}
\]

Here \(t>0\) is the pressure optimizer and \(k\) its physical entrance order. Subexponential inverse divisors suffice for both bounded discrepancies. Formula \(n_T/T\to c_*\) does not need that arithmetic hypothesis. Constant orbits are not in this pressure-root theorem.

**Last proved matched-row first-hit formula.** For each fixed \(\epsilon>0\), \(D_T(\epsilon)=\min\{L:\|r_T^{(L)}\|\le\epsilon\}\) is eventually bounded. For \(f_L=(I-A_{\rm Haar})^Ly\), \(U_K=\max_\theta\min_{0\le L\le K}\|f_L(\theta)\|\),

\[
\min\{K:U_K\le\epsilon\}\le\limsup_T D_T(\epsilon)\le\min\{K:U_K<\epsilon\}.
\]

The bounds coincide away from the countable equality set; an equality bracket can span several integers. Every fixed prefix separately has an accepted exact physical exponential-polynomial depth classification, including the floor and repeated eigenvalues. Source permanent exact termination is \(\max(0,T-s)\), where its first nonzero physical label has \(s\in\{1,2\}\); earlier isolated equality can occur.

**First missing claim.** Uniform growing-prefix versions for the uncovered precision/path/equality regimes, with paired necessity and sufficiency. First-hit source depth can be smaller than its all-tail depth; bounded matched-row first hit does not establish safety of every larger layer. Tolerances merely comparable to the fixed-point floor are outside the source all-tail hypothesis.

**Review failures to test.** Treating individual errors or \(J_l\) as monotone; equating all-tail minimum with first hit; assigning the \(O(1)\) localization formula to an exact finite integer; deriving the adjacent-layer difference by subtracting two unrelated \(O(T^{-1/2})\) expansions; omitting the \(y_i-r_i^*\) first mark; claiming an analytic zero order is decidable by finite-precision oracle; dropping constant/zero-target/equality branches.

**Evidence.** `C/run08/tail/finite_depth_v01.md` (1)–(5) and tail review pair; `C/Bdepth_firsthit/physical_first_hit_v02.md` (1)–(7), its later tolerance sections, and `C/integration/BMATCHED_FIRST_HIT_ACCEPTANCE_v01.json`; `C/Bpropagation_run06/fixed_prefix_depth_classification_v01.md` and `C/integration/B_MATCHED_FIXED_PREFIX_ACCEPTANCE_v01.json`; `C/Bnecessary/physical_termination_v01.md`.

### W8 — Q-FINE-RATE: the fixed cubic physical logarithmic window envelope

**Strict target.** Determine the remaining exact logarithmic exponent and matching envelope for the already frozen cubic system and original matched-row logarithmic schedule. Keep window and subsequence quantifiers explicit. The \(q_*=1\) spectral edge is established and is not the target.

**Last proved formula.** For \(\rho=\sqrt[3]2\), \(\alpha_j=2\pi(\rho^j-1)\), \(x_{t,j}=\cos((t-1)\alpha_j)\), use the actual phase-plane metric with diagonal blocks \(2I_2\) and cross-block \(\operatorname{diag}(3/4,1/4)\). For fixed \(c>0\), let \(E_c(T)\) be the maximum first-coordinate absolute residual, or the maximum two-output Euclidean residual, over \(\lceil T/2\rceil\le t\le T\) at \(L(t)=\max(1,\lfloor c\log t\rfloor)\). With \(H_T=\log\log T/\log\log\log T\),

\[
E_c(T)\le C_c(\log T)^{-1/2}e^{-b_0\sqrt{H_T}}\quad\text{for all sufficiently large integer }T,
\]

\[
\forall a>\tfrac12\log(9/2):\quad\limsup_{T\to\infty}(\log T)e^{aH_T}E_c(T)=\infty.
\]

Thus \(\liminf_T[-\log E_c(T)]/\log\log T\in[1/2,1]\). The lower assertion is a subsequence obstruction for window maxima; it is not a uniform lower envelope for every window or slot. Any pure-logarithmic all-window upper exponent above 1 is impossible. For the first coordinate, \(y\notin\operatorname{ran} A^{1+\epsilon}\) and \(\int\lambda^{-2-2\epsilon}\,d\nu_y=\infty\) for every \(\epsilon>0\).

**First missing claim.** Pin down the exact remaining exponent and compatible matching upper/lower rates with the original physical window quantifiers. An upper/lower mismatch cannot be called optimal. Do not demand every-slot lower bounds unless making a new stronger claim.

**Optional method.** Whether \(y\in\operatorname{ran}A\) is unresolved but expressly not an additional original contract obligation. It can be studied if it resolves the physical rate. The former finite-positive-\(c\) condition \(c\log(1/q_*)=1/2\) is empty because \(q_*=1\).

**Review failures to test.** Squared versus unsquared error or norm; first coordinate versus whole vector; Haar profile substituted for actual sampled terminal residual; subsequence lower obstruction promoted to all windows; replacing the actual metric; unverified range endpoint inference from moments just above order two; copying obsolete \(q_*<1\) critical-slope language.

**Evidence.** `C/run08/spectral/log_envelope_v01.md` (1)–(3) and §4; `C/Bspectral_edge/physical_spectral_edge_v01.md`; `C/Bwindow/short_log_half_window_v01.md` (8), (10); `C/run08/frame/complex_orbit_v01.md` with the norm-square correction in `C/run08/integration/erratum.md`; run08 spectral equation/adversarial receipts.

## 5. Report overstatement checks and exact corrections

The previous chat report itself was not provided to this auditing worker, so these are concrete tests against its wording, not asserted quotations from it.

1. **“The critical \(\sigma=2\) family is solved.”** Correct only for the accepted interior-square/small-common-\(\kappa\) regimes (and older accepted subsets). The geometric iff in arithmetic (15) is before imposing the requested common arithmetic constant. Neither all larger \(\kappa\) nor all extremal \(\sigma>2\) cases is settled.
2. **“The two-frequency rate is \(M_N^4/N\).”** That can mean a family supremum at \(\sigma=2\). It does not decide the original fixed radical endpoint, whose effective known arithmetic input is \(\sigma=3\) and whose exact ordinary endpoint remains open. Fixed radical upper log-limsup 4 is not the same as a uniform \(O(M_N^4/N)\) endpoint.
3. **“Source fails at every power/depth/phase.”** The general all-specified-phase theorem gives limsup 1 only on \(1/2<\beta<1\); low powers have positive lower-limsup results on stated domains. The remaining specified exceptional phases and interval endpoints persist. Limsup failure is not every-slot divergence. The all-log result is already complete in its actual scope.
4. **“The source depth threshold is \(c_*T\).”** This describes the smallest depth after which every deeper layer of the same prefix succeeds, under nonconstant-orbit/nonzero-output and tolerance/floor hypotheses. It is not a universal first-hit statement; the logarithmic corrections need two additional bounded-discrepancy assumptions.
5. **“Matched row is proved for arbitrary metric and arithmetic.”** Arbitrary actual metric and all resonances are now covered geometrically, but the new general convergence claims still have the double-/triple-log arithmetic tests. The \(p=1\) strengthening remains restricted to the two special metric classes.
6. **“The spectral window is between powers 1/2 and 1.”** The accepted upper bound is all sufficiently large windows; the accepted lower obstruction holds on an unbounded subsequence of windows and includes \(e^{-aH_T}\). No pure \(1/\log T\) lower bound has been proved for every window. The exact lower-limit exponent remains in \([1/2,1]\).
7. **“All initial conditions/initializations are covered.”** Fixed actual adjacent states and specified phases are within the frozen orbit/system statements. Algorithmic initialization remains zero, with gain one and no carried prefix state. Such a phrase must not imply arbitrary initial predictors or warm-start recurrences. A results require their own full-conservation domain.
8. **“The optional factorization/entrance route failed, so the parent is refuted.”** False. Those accepted counterexamples negate only their named optional assertions. M-ALL, M-PATHS, and the leftover source path classification stay open.
9. **“Run08 completed eight problems.”** It accepted eight scoped packets with 16 mathematical receipts and closed zero original parents. Overall remains 53/62 and INCOMPLETE. A verification script establishes its specified structural/replay facts, not infinite mathematics or full contract coverage.

## 6. Handoff review and completion gates

For each new main theorem or counterexample, `plan/03_REVIEW_AND_CLOSURE.md` requires two distinct nonauthors: independent equation reconstruction and adversarial review. The director counts as an author if it helped derive the proof. Both reviews bind the exact proof and dependencies, retain the contract question hash and complete claimed domain, and give the first failure or precise acceptance scope. A proof-dependency change requires re-review. Finite computation supports only its stated finite coverage unless an actual infinite tail certificate closes the remainder.

Every worker result should return: fixed/varying objects; exact accepted inputs; last proved equation; first missing equation; failed optional routes; new claim and full quantifiers; corresponding parent/atom delta; manuscript and certificate paths; remaining cases. The director should keep the union of accepted domains explicit, not restart completed domains or declare closure from task-card completion alone.

I0 finalization must retain the noncircular order in `tasks/99_INTEGRATION.md`: freeze mathematics and coverage; actually synchronize frozen content and collect receipts; stop or legally hand off all other activities while retaining named finalizer and two nonauthor final reviewers; obtain same-version I0 reviews, record their subsequent actual status externally; run the completion check; create the manifest/archive and verify a clean extraction; then write the external delivery receipt and close/hand off the finalizer. No self-referential archive/ledger/hash dependencies. Stage synchronization, stage cleanup and run08 acceptance cannot substitute for final coverage, synchronization and closure.

This handoff should remain explicitly INCOMPLETE until all six mathematical parents and the three I0 parents meet their original contracts. A fully self-contained transfer can still be complete as a transfer without pretending the research is complete.
