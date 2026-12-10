# Final handoff task-card scope review

**Review kind:** read-only contract, scope, quantifier and evidence-path review. No new mathematical proof work and no edit to repository files.

**Disposition:** the substantive task decomposition is faithful to the original contracts and run08 accepted scope. No original parent obligation is dropped, no optional route is made mandatory in the task cards themselves, and the main displayed formulas and constants agree with the accepted manuscripts. Three concise wording corrections are recommended before freezing the handoff. They make the cards self-contained and remove avoidable ambiguity; they do not require changing any mathematical result.

## Material reviewed

Directory: `docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/`.

Read all nine files in `tasks/`, plus `01_STATE_AND_RESULTS.md` and `02_SWARM_PLAN.md`. Compared them with `provenance/detailed_scope_audit.md`, the frozen question register and original A/B/I task contracts, and the run08 scope and remaining-atom files. The detailed original audit already identifies the exact proof and acceptance interfaces.

All **50 distinct explicitly referenced W/C/work evidence paths** in these eleven documents exist. This check covers those local proof/contract paths; package metadata, platform setup and future-run output directories are not mathematical evidence and are outside this review.

## Recommended corrections

### R1 — State the frozen B domain explicitly in the common card

**Location:** `tasks/00_COMMON.md`, paragraph beginning “B 线使用固定实际正定度量 …” (line 14 in the reviewed version).

That paragraph correctly allows the actual metric not to be conserved, but it omits the dynamics/orbit restriction. Original B §5.3 fixes **real conservative dynamics with a compact finite-frequency orbit**, including resonances, static/sign components and degeneracies. Arbitrary actual SPD G does not imply arbitrary noncompact or unstable AR(2) trajectories are covered.

The original-contract references already control scope, so this is not a demonstrated mathematical overclaim. It should nevertheless be explicit in the shared frozen-object section before workers read “任意实际 G” in M1/P1/D1.

**Suggested replacement opening:**

> B 线冻结为真实守恒动力学、固定相邻初态的紧致有限频 AR(2) 轨道，并使用任意固定实际正定度量 G 和真实物理输出；不要求这个实际 G 本身守恒。共振、有限闭包、静态、负一与零幅退化沿用原合同。

Retain the existing separate A-family requirement for conservation of the entire companion by its actual G.

### R2 — Restore the positive-width gap hypotheses in S1

**Location:** `tasks/S1_SOURCE_POWER.md`, paragraph beginning “间隙条件按源稿原式使用 …” (line 42 in the reviewed version).

The copied gap endpoints are correct, but the displayed restatement never says **fixed \(\delta>0\)** and **\(1-2\beta-\delta>0\)**. Without the latter, one can choose a parameter making the interval empty or reversed and incorrectly regard the test as satisfied. The earlier table refers to the original source equation, so the controlling reference prevents this if read literally, but a stand-alone task card should retain the hypothesis.

**Suggested exact restatement:** for \(0<\beta<1/2\), there is a fixed \(0<\delta<1-2\beta\) and unbounded integers T such that, with \(Q_T=\lfloor T^{\beta+\delta}\rfloor\), every continuous Fourier index \(h\) with \(|h|_1\le2Q_T\) and every torsion index \(0\le\ell<p\) satisfies

\[
\|h\cdot\alpha+\ell b/p\|_{\mathbb R/\mathbb Z}
\notin[T^{-(1-\beta+\delta)},T^{-(1-2\beta-\delta)}],
\]

using the exact closure and step notation of `C/run08/source/clustered_plateaus_v01.md` (3). This also avoids ambiguity between its continuous-index length and M1's different shortest ambient-word-length convention.

### R3 — Avoid suggesting an extra spectral endpoint obligation in the plan table

**Location:** `02_SWARM_PLAN.md`, second-stage Q1 first-deliverable cell: “固定立方谱分段引理及缺失端点” (line 39 in the reviewed version).

Q1 itself is correct: membership of the first output in \(\operatorname{ran}A\) is an optional tool, not an independent contract obligation. “缺失端点” in the master table could be read as requiring that optional endpoint separately.

**Suggested wording:** “固定立方谱尾到真实窗口的传递及首个缺失率命题”. No change to the Q1 card's target is needed.

## Minor clarity improvements, not blockers

- In `tasks/A1_FIXED_RADICAL.md`, the general family cone bound is displayed as a standalone piecewise expression. Prefix it with \(ND_N^2/V^2\ge\) and say “所有成员 V>0、所有充分大整数 N，常数只依赖冻结元组”. This matches the original cone theorem exactly and prevents an unsquared or unnormalized reading.
- In A1a's verbal simultaneous-Pell criterion, writing the two inequalities with absolute values and \(q\in\mathbb Z_{>0}\) would make it unambiguous: \(|p^2-2q^2|<\epsilon\sqrt q\), \(|r^2-3q^2|<\epsilon\sqrt q\). The preceding squared formula and original proof link already identify the intended criterion.

## Coverage confirmation

| Original parent | Owner(s) in cards | Review result |
|---|---|---|
| A-L2.3 | A1a/A1b and A2 | Fixed endpoint, exact valley and all remaining frozen-family domains retained; family versus fixed-member quantifiers kept separate |
| B3.3-universal | M1 | Source refutation inherited; arbitrary matched-row joint question remains explicit outside accepted sufficient domains |
| B3.3-paths | M1 and S1 | Prescribed logarithmic/power paths, positive constants and power linear endpoint retained; source resolved domains subtracted rather than restarted |
| BP.2 | P1 | True same-trajectory forcing difference remains distinct from total physical error; full envelope and growth/tightness interfaces retained |
| B3.4 | D1 with S1 interfaces | First hit, prescribed layer and all-tail minimum are separate; actual physical target, floor and cancellations retained |
| B3.6 | Q1/D1 and integrated P1/S1 results | Fixed cubic matching-rate task and same-system/target/accuracy matching obligations retained |
| I0.1 | I1 | Full original coverage and seven-volume independent final review retained |
| I0.2 | I1 | Actual final frozen-version repository/Notion synchronization and receipts retained |
| I0.3 | I1 | Actual activity closure/handoff, named finalizer, clean replay and external archive receipt retained |

The seven streams with optional A1 split reproduce the eight-worker decomposition in the original scope audit. Atom maintenance is coherent: A-ENDPOINT/A-VALLEY/A-FAMILY go to A1/A2; M-ALL/M-PATHS to M1; BP-DUHAMEL to P1; S-POWER-FIXED to S1; NECESSITY-GROWTH and S-TAIL-FIXED to D1; Q-FINE-RATE and Q-EDGE to Q1; the three I-FINAL atoms to I1. Resolved source log/linear/oscillation scopes and the two refuted optional routes are explicitly inherited. M1 correctly treats covariance, sandwich J and tangent-drive approaches as optional methods.

## Claims and constants checked

- Counts are correct: R0 5/5, A 16/17, B 11/16, C 21/21, I0 0/3; overall 53/62, six mathematical and three integration parents remain. Run08's eight scoped packets are not presented as eight parent closures.
- A1 preserves \(\lambda_s^2/16\le\lambda_d\le2\sqrt{\lambda_s}\), the simultaneous quadratic-remainder identity, fixed radical \([3/2,2]\) liminf interval, and limsup exponent 4. It does not conflate fixed radical endpoint with family minimax rate.
- A2 preserves the strict interior witness at \(\sigma>2\), the critical square radius \(2^{1-m}\), \(\kappa\le2^{-6(52+4m)-34}\), \(m=4\Rightarrow2^{-442}\), singleton radius allowance, and exact pre-arithmetic geometry criterion. It retains the larger-\(\kappa\)/extremal/boundary gaps.
- M1 retains the general \(p=1/2\) and special \(p=1\) sufficient tests, defines D(k) on merged actual characters, and labels joint (9) as only the middle contribution. No failure conclusion is drawn from a failed sufficient test.
- S1 retains every-specified-phase versus generic-phase distinctions, the \(1/2<\beta<1\) limsup theorem, low-power positive bound, stronger old rank-one \(\beta<1/3\) domain, one-way entrance flatness implication, and prior log/linear results. It does not assert an algorithmic transition at \(1/2\).
- P1 retains the exact fixed-cubic finite-depth difference bound \(C_1L/t+C_2L(L-1)/(2\sqrt t)\), correlated forcing and ordered products. It does not use total-error spectral lower bounds as propagation-difference lower bounds.
- D1 retains nonconstant orbit/nonzero-output and both tolerance hypotheses for the source all-tail theorem, parity-dependent logarithmic corrections under the two additional bounded discrepancies, matched-row first-hit brackets, constant orbit and floor boundaries, and the distinction between asymptotic O(1) localization and exact finite integer answers.
- Q1 retains the fixed actual cubic metric and half-window definition; the all-window upper bound versus subsequence lower obstruction; \(a>\frac12\log(9/2)\); exponent interval \([1/2,1]\); and optional range endpoint. It does not reopen \(q_*=1\) or the now-empty finite-c critical-slope branch.
- I1 retains the original noncircular finalization order by direct reference and its six steps. Stage uploads, stage stopping and old process identities are not used as final completion evidence.

**Conclusion:** with R1–R3 incorporated, the reviewed mathematical handoff text is suitable to freeze as a faithful continuation plan. This review approves scope fidelity only; it is not one of the required independent mathematical reviews of any future theorem or counterexample.
