# S1 gap analysis — prescribed initial phase, physical component, intermediate and half powers

Author `@argon`. Baseline `6004e0199e28be877ad0c91f58640f66c2473783`.
Task card `docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/tasks/S1_SOURCE_POWER.md`.
This file is a bookkeeping document, not a theorem. Nothing below closes a parent question.

**Revision v02.** Supersedes v01 (`546e8a3`, SHA-256 `c3d6fc01…`). Repairs, per the coordinator's correction:
(i) §6's half-power proposition is restated in the equivalent $\limsup$ form — v01 wrote "unbounded above", which is strictly stronger and not equivalent to the negation of the Gaussian flatness bound and therefore cannot be used as such;
(ii) §6 and §4 now record the "some component" and "every nonzero component" coverage separately;
(iii) §8 item 2's rank-two critical power is corrected from `1/4` to `1/7`.
The old file is kept at its own commit; nothing here deletes it.

## 1. Frozen parents and their hashes

| parent | contract SHA-256 | contract (frozen wording, abridged) |
| --- | --- | --- |
| `B3.3-paths` | `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4` | Fixed `L`; `max(1,floor(c logT))`; `max(1,floor(cT^β))` with `c>0,0<β≤1` fixed first; fixed-point-gated large-`L` full tail; source `T−1` boundary. Same-domain sufficient/necessary regions and critical equalities. Not all adaptive paths. |
| `B3.4` | `e3d939ad00a496b2f8b7da0af90dd1dab65b2b2b2e2aa8966f617de9ab03456d` | Physical necessity witness for the source `T−1` termination boundary; matched row analysed independently; compare rotation / multi-frequency / general `G` in the frozen compact domain. Any-matrix nilpotency index is forbidden as a physical lower bound. |
| `B3.6` | `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8` | Pair sufficient and necessary results per frozen system domain, algorithm, path and precision quantifier; "optimal / necessary / threshold" only with both ends. |

Task card hash shared by all three: `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6`.

S1's own charter restricts it to the **source** line at a **prescribed** initial phase and a physical component: it does not own matched-row rates (→ `M1`/`D1`), nor the same-system necessity direction (→ `D1`), nor the B3.6 "system–algorithm–target–quantifier" table (→ coordinator).

## 2. Fixed objects (unchanged from the frozen contract)

`x_{t+1}=A_1x_t+A_2x_{t-1}`, `z_t=(x_t,x_{t-1})`, `y_t=Bz_t`, real conservative compact finite-frequency orbit closure `X = T^r × Z/p`, actual fixed `G ≻ 0`, `w=G^{1/2}z`, `q(d,a)=exp(w(d)·w(a)−u(a))` with `u=‖w‖²`, `Q=I+H`, `H_{ts}=1{s<t}q(v_t,v_s)`, zero initial prediction, unit gain, exactly `t−1` revealed labels, `r_t^{(L)}=Σ_{k=0}^{L}(−1)^k(H^ky)_t`, `L(t)=max(1,⌊c t^β⌋)`.

Target quantity: `Λ = limsup_T log‖r_{T,src}^{(L_T)}‖ / (L_T log(T/L_T))`, with the schedule fixed **before** `T→∞`, at a **specified** phase `v` (not a.e.) and for **every** physical component (not just one nonzero direction). Divergence must be measured on the true physical output, and `y≡0` is excluded by hypothesis rather than by convention.

**Two different component quantifiers live in this file and are never to be conflated** (the card's review focus lists "单个与共用子序列" alongside the phase quantifiers):

* **(Q-some)** there is one fixed physical component (one fixed real unit output direction `dir`) for which the asserted property holds;
* **(Q-every)** the asserted property holds for every nonzero physical component simultaneously (one common phase, one common schedule, witness slots allowed to depend on the phase).

`Λ=1` is a statement about the norm `‖r‖`, so it is *vector-level*: (Q-some) at the level of "which entrance violates flatness" already delivers it (see §6). (Q-every) is strictly stronger and is *not* implied; §7 lists the reason.

## 3. Coverage union of old results (subtracted before any new claim)

R = rank of the continuous frequency group; `D_r=(r+1)(r+2)/2`; `β_r = 1/(1+D_r)`.

| # | result (source file, SHA-256) | scope actually obtained | quantifier / hypothesis |
| --- | --- | --- | --- |
| O1 | `continuation_20261209/run08/crossing/last_crossing_v01.md` `e2980e7d…` eq (1) | `1/2<β<1` ⇒ `Λ=1` | (Q-every) at the norm level: every specified phase, every component, arbitrary arithmetic, real conservative compact finite frequency |
| O2 | same, eq (2) | `Λ<1` ⇒ every scalar entrance `|R_h(x)|≤C exp(−a₁x^{−β/(1−β)})` for all `0<β<1`; and "even at `β≤1/2`, any **one** scalar projection violating this flatness condition suffices for (1)'s limsup conclusion" | one-way implication, but its contrapose is (Q-some)-triggered: one bad component gives `Λ=1` for the whole norm |
| O3 | `run08/source/clustered_plateaus_v01.md` `12db80bd…` Thm eq (2) | `0<β<β_r` ⇒ `(1−2β)/(1−β) ≤ Λ ≤ 1` | (Q-every), every specified phase, every component, arbitrary arithmetic |
| O4 | same, eq (3) gap condition | `0<β<1/2` plus the `Q_T` divisor-gap condition at unbounded `T` ⇒ same two-sided bound | allows arbitrarily small nonzero divisors below the gap; no equality at the lower endpoint |
| O5 | `run07/phase/common_exception_v01.md` `471beadf…` | one common `E`, `dim_H E ≤ r−1`, every `v∉E` has `Λ=1` for all `c>0`, `0<β<1` | dense-`G_δ` complement, not every phase; measure-zero exception, not a specified-phase statement |
| O6 | `Bsource_completion/sparse_divisors_v01.md` `68af57c7…` | `Ψ(Q)≤DQ^τ` at unbounded `Q` ⇒ divergence along a subsequence for `L=⌊c log t⌋` and `0<β<1/(τ+2)` | rank one always has `τ=1`, hence `β<1/3`; Liouville `α=Σ10^{−n!}` exceeds every fixed `τ` |
| O7 | `BSOURCE_ALL_SUBLINEAR_WEAK_METRIC` `a1047029…` | fixed Diophantine rotation, `G=g·diag(2,1,1,1)` with `0<g<g₀(α)`, every fixed phase: divergence at every late slot for `log T≪L(T)≪T`, all `c>0`, `0<β<1` | one metric family; no all-metric or Liouville extension |
| O8 | `BSOURCE_GENERIC_PHASE_ALL_POWERS` `8f209522…` | subexponential inverse divisors on a fixed connected closure: every phase outside one proper real-analytic zero set, all-slot divergence on every `log T≪L≪T` | one zero set works for all paths; prescribed phases **in** the zero set undecided; nonzero Gaussian Perron mean removes the exception |
| O9 | `BSOURCE_ARBITRARY_ARITHMETIC_GENERIC` `6e9b21f8…` | no divisor hypothesis: `Λ=1` for Haar-a.e. fixed phase on every fixed log/sublinear-power schedule; same-start two-slot max has rate one in Haar measure | exceptional null set may depend on the path; no all-slot, no every-phase |
| O10 | `BSOURCE_ISOMETRIC_ALL_PHASES` `a2b43101…` | `G` isometric on the orbit span: every specified phase, every component, `Λ=1` for `log T≪L≪T` and all sufficiently large fixed log slopes | no arithmetic assumption; metric restricted to the isometric case |
| O11 | `BSOURCE_FINITE_ALL_METRICS` `c662dfdf…` | one fixed nonzero finite-orbit conservative system, arbitrary fixed SPD `G`, each fixed cyclic phase: last-slot rate 1 along every `log T≪L≪T` | finite orbit only; does not cover positive-dimensional closures |
| O12 | `B_SOURCE_PERRON_MEAN` `47187197…` | nonzero true Gaussian Haar Perron mean `m_phys = ∫_X φ e^{−u/2}Bz dm ≠ 0` ⇒ all-slot rate one for every integer `L→∞`, `L/T→0`, every phase, arbitrary arithmetic | scoped positive result; parent left PARTIAL; the theorem is stated for the vector mark, and its hypothesis is `m_phys ≠ 0` (not `m_phys ≠ 0` in each component) |
| O13 | `B_SOURCE_PHYSICAL_SCHEDULE_OSCILLATION` `b8d769eb…` | nonisometric scalar family: dense `G_δ` of Liouville frequency/phase pairs with common physical bad slots for every layer-band schedule, plus visits to prescribed tubes, `limsup` one and `liminf` minus infinity | countable exception; no measure-one, no every-system claim; shows components/entrances need not share behaviour |
| O14 | `B_SOURCE_PHYSICAL_ENTRANCE_ZEROS` `8f68d5d9…` | negative result: infinitely many positive entrance zeros on a fixed system | refutes only the *optional* general finite-power entrance lower bound; do not re-derive from it |

## 4. Exact remaining domain

**Step 0 — subtract the nonzero-Perron-mean class (O12).** If `m_phys ≠ 0` the frozen `max(1,⌊cT^β⌋)` problem is *closed* at every phase, every component and arbitrary arithmetic, for every integer schedule with `L→∞`, `L/T→0`. So every statement below is about the **zero-Perron-mean class only**. That class is nonempty and physically realised: a centrally symmetric state orbit with its true odd physical target has `φ` even and `m_phys=0` (O12 §6). Also "zero DC" is strictly weaker than "zero Perron mean": O12 Example 5.2 has both coordinates zero-DC, `G=gI₄`, and `(m_phys)_2 ≤ −g/8 ≠ 0`, so the two hypotheses must be handled separately.

In that class `λ_v(x)h → 0` uniformly in `v` with **no rate**; the theorem gives neither a finite-power entrance bound nor a flatness exclusion. This is exactly why the half-power entrance question is the correct single target. O12 §6 states this boundary verbatim; it is not my reading.

**Step 1 — the gaps.** Subtracting §3 leaves, at a **specified** phase:

* **Gap A (rank one, Q-every).** `1/3 ≤ β ≤ 1/2`. O1 covers `β>1/2`; O3 with `r=1`, `D_1=3` covers `β<1/4`; O6 with `τ=1` covers `β<1/3`; O4 is conditional. Nothing unconditional covers `[1/3,1/2]`. The card forbids re-listing `[1/4,1/3)` as a general gap, and that interval must indeed be attributed to O6 rather than counted open.
* **Gap B (rank `r≥2`, Q-every).** `β_r ≤ β ≤ 1/2` with `β_r=1/[1+(r+1)(r+2)/2]`; concretely `β_2=1/7`, `β_3=1/11`, `β_4=1/16`. O3 gives `β<β_r`; O4 conditional only; O5/O9 are non-specified-phase; O10/O11 need extra metric or finiteness hypotheses; O8 excludes the analytic zero set.
* **Gap C (`β=1/2`).** Undecided at every rank, in the zero-Perron-mean class. O2 hands a necessary flatness condition but no contradiction; O3's lower bound degenerates to `0` exactly at `β=1/2` because its lower margin is `1−2β`; O1 stops strictly above.
* **Gap D (Q-every, all `β`).** Every specified-phase lower bound above is proved at the norm level (so (Q-every) is satisfied for `Λ=1`) **except** the two results whose trigger is a single entrance: O2's contrapose (used in §6) is (Q-some) in its hypothesis, and the component-wise refinement of O12 is open. Consequently the `β=1/2` route via flatness delivers (Q-some) plus the norm-level `Λ=1`, and a statement of the form "this particular component diverges" needs the per-component version, which is not in the record.

Out of S1 scope but needed for the parents: `L=⌊c log T⌋` critical equalities and the four-plus-one path boundary (`β=1`), matched-row rates, same-system necessity, and the B3.6 pairing table.

## 5. Last proved formulas (state of the art, verbatim-level)

* `1/2<β<1`: `Λ=1` at every specified phase and component (O1).
* `m_phys≠0`: rate `1` at every specified phase, every component, every integer schedule `L→∞`, `L/T→0` (O12).
* `0<β<β_r`, `β_r=1/[1+(r+1)(r+2)/2]`: `(1−2β)/(1−β) ≤ Λ ≤ 1` (O3).
* `Λ<1` ⇒ `|R_h(x)| ≤ C exp(−a₁x^{−β/(1−β)})` for every entrance and every `β` (O2); the contrapositive is the only tool currently able to produce `Λ=1` below `β_r` without arithmetic hypotheses.
* `β=1/2`: O2's flatness condition reads `|R_h(x)|≤C exp(−a₁/x)`, i.e. Gaussian decay of every scalar entrance. Restated as a limsup it is exactly
  `limsup_{x↓0} x·log|R_h(x)| ≤ −a₁ < 0`,
  i.e. **strictly negative** limsup. Its negation — the only form useful as a target — is `limsup_{x↓0} x·log|R_h(x)| ≥ 0`, with equality to `0` forced as soon as `R_h` is bounded on `(0,x₀)`. Nothing in the reviewed record contradicts Gaussian decay.

**Elementary equivalence used above (two lines, no new mathematics).** For a measurable `R_h` on `(0,x₀)`:
`∃C,a>0: |R_h(x)|≤C e^{−a/x}` for all small `x` ⟺ `limsup_{x↓0} x log|R_h(x)| < 0`.
Forward: `x log|R_h| ≤ x log C − a → −a`. Backward: if the limsup is `≤ −2a` eventually then `log|R_h| ≤ −a/x`, so `|R_h| ≤ e^{−a/x}`. So "fails the flatness bound" is `limsup ≥ 0` and nothing stronger. v01's "`log|R_h|/x^{−1}` unbounded above" is the strictly stronger condition `limsup = +∞`; it implies the correct one but is not implied by it, so it could not serve as the equivalent target. Corrected throughout.

## 6. First missing proposition (the one S1 must attack)

Settings for P1: fixed real conservative compact finite-frequency AR(2), actual SPD `G`, `y≠0`, **zero Perron mean** (Step 0 of §4 — outside that class O12 already answers the parent), specified phase `v`, `β=1/2`, `L(t)=max(1,⌊c t^{1/2}⌋)`.

> **P1-some (half-power entrance, corrected quantifier).** There exists a nonzero physical component `h` (fixed real unit output direction) with
> $$\limsup_{x\downarrow0}\ x\,\log|R_h(x)|\ \ge\ 0 .$$
> Equivalently: no constants `C,a>0` satisfy `|R_h(x)| ≤ C exp(−a/x)` for all sufficiently small `x>0`. If `R_h` is bounded on `(0,x₀)` — the normal case for an entrance — the limsup equals `0`.

> **P1-every.** The same conclusion for **every** nonzero physical component simultaneously.

**What P1-some gives, exactly.** By O2's contrapose ("any one scalar projection violating this flatness condition suffices"), P1-some at `β=1/2` yields `Λ=1` at `β=1/2` at the specified phase, in the norm, hence (Q-every) at the level of `Λ` — *without* any arithmetic hypothesis, and it is the only such route known. Combined with the plateau lower bound (O3) it would close Gap C in the zero-mean class, provided the plateau argument can be run at the endpoint (that is §8 item 1, a separate obligation; O3's own lower margin `1−2β` vanishes there, so "P1 + O3 closes Gap C" is **not** automatic and must not be written as if it were).

**What P1-some does not give.** It does not say *which* component diverges, does not give a per-component divergence statement, and does not imply P1-every. P1-every is a genuinely separate branch: O13 exhibits a nonisometric scalar family where components oscillate differently (`limsup` one, `liminf` minus infinity) at a dense `G_δ` of Liouville pairs, which is direct evidence that one component can be tame while another is wild; nothing reviewed converts that into a *flatness* asymmetry, so P1-every is recorded as open, neither supported nor refuted.

**Why P1-some is a real constraint rather than a formality.** `F=R_h/R_g` is nontrivial and bounded holomorphic in each strict subsector `|arg x|<π/2<…` (O2's `run07/powers` input), and `e^{−a/x}` is itself bounded holomorphic there, so boundedness alone does not exclude Gaussian flatness. Two consequences worth recording before any attempt:

1. If the entrance has finite algebraic order at `0` — `R_h(x)=x^m φ(x)` with `φ` holomorphic and `φ(0)≠0` — then `x log|R_h| → 0` and **P1-some holds automatically**. So P1 fails only in the transcendentally flat case, which is precisely the case O2's obstruction contemplates.
2. O14 (infinitely many positive entrance zeros) is compatible with both outcomes and neither proves nor refutes P1; it only forbids a *finite-power lower* bound.

**Honest failure mode.** If P1-some is false for some system, the honest output for that system is the conditional statement of O2 plus the counterexample, not a rate; and the parent stays PARTIAL. The §8 work item is therefore to decide P1, not to assume it.

## 7. Excluded routes (must not be re-attempted as if open)

* A universal finite-power **entrance** lower bound: refuted by O14. Only a phase- or component-dependent statement (P1 as "some component") survives.
* Re-deriving `[1/4,1/3)` as a gap in rank one: already covered by O6's `τ=1`.
* Using `ρ(I−A_T)≈1`, condition numbers, or arbitrary-vector nilpotency: forbidden by the B3.4 contract, which S1 inherits as a constraint.
* Transferring signed-path estimates to the original layer without controlling cancellation: card explicitly forbids; every S1 statement must be about `‖r‖` in original units.
* Promoting P1-some to P1-every by norm equivalence: invalid, for the O13 reason in §6.

## 8. Planned method and next step

1. **P1 via the last-crossing identity at `β=1/2`.** In O2's proof the only place `β>1/2` is used is the comparison `1<p<β/(1−β)` against the good-point estimate `log|F(x_*)|≥−C_p r^{−p}log(1/r)` (from `run07/powers/sector_saddle_v01.md` §4, whose clean range needs `b_*=β/(1−β)>2`, i.e. `β>2/3`, relaxed by crossing to `β>1/2`). At `β=1/2` this asks for `p<1` while the good-point estimate requires `p>1`, so the argument has exactly one unit of slack missing. Two facts narrow the question and must be respected: the **crossing sum itself** (eqs (6)→(8) of O1) is uniform in `β<1` and uses no `β>1/2`; the `p>1` requirement enters only through the good-point lemma. So the step to write is whether the crossing sum can be closed at `β=1/2` with the weight `z_i=xi/L_i` held in a bounded window — i.e. whether the obstruction is genuine, or an artefact of needing a *sector* good point at all.
2. **Plateau grouping at the critical rank.** Per the card, `β_r=1/[1+(r+1)(r+2)/2]`, so `D_1=3` gives `β_1=1/4`, **`D_2=6` gives `β_2=1/7`**, `D_3=10` gives `β_3=1/11`. (v01's "rank-two `β=1/4`" mis-substituted `D_1` into the rank-two slot and is deleted.) At `δ=0` O3's first margin is `1−β−βD_r`, which at `β=β_r` equals `1−β_r−β_rD_r=0` exactly — the critical power is precisely where the first margin vanishes, and the other margins `(j−i)(1−β)−βD_r` are still positive there for `j>i` because `(j−i)(1−β_r) − β_rD_r ≥ (1−β_r) − β_rD_r = 1−β_r(1+D_r) = 0`, with equality only at `j−i=1`. So at `β=β_r` the `δ→0` limit collapses the first margin *and* the adjacent-difference margin simultaneously. Whether a second-order margin survives is the precise question to decide, and it is now recorded per rank instead of at one mis-stated power.
3. **Component-wise statement.** Keep P1-some and P1-every separate (§6), use O13 as the reason they differ, and never upgrade one to the other.
4. Only then a versioned proof with `manifest_vNN.json`, a finite identity certificate if a numeric identity is used, and the exact partial-coverage registration (S-POWER-FIXED stays PARTIAL unless Gap A/B/C close over their full ranges and in the zero-mean class).

Same-system necessity → `D1`; matched-row rate → coordinator's B3.6 table. Neither is claimed here.

## 9. Certificates and dependency hashes read for this analysis

`S1` depends on, and has read at these hashes: O1–O14 files listed in §3 (hashes in the table), plus
`run08/integration/remaining.json` `b0cdbba2…`, `run08/integration/accepted_results.json` `ef67f127…`,
`run07/integration/accepted_results.json` `e8a46ec1…`, `run07/powers/sector_saddle_v01.md` `2f15b492…`,
`Bsource_run06/physical_entrance_zeros_manifest_v01.json` `144b22bb…`.

Primary sources re-read in full for v02, with hashes computed here:
`run08/crossing/last_crossing_v01.md` `e2980e7de7d033626dce1ef8c25fd7593e6440e06c3b97c730baebab6e3e7dda` (lines 1–119, incl. eq (2) wording at lines 15–19);
`run08/source/clustered_plateaus_v01.md` `12db80bdef32bf2441c76ffd9100022de485e7f41e55fe1f9662ce029a8bd753` (Thm, §5, §6 margins (15));
`Bsource_run06/perron_mean_arithmetic_free_v01.md` `05ba9b2ab5cf9d1b6aaa08b9ce264fd431a03297669da1a43a474b89c77f2d9b` (§3–§7, Theorem 1, §6 boundary, Example 5.2);
`run07/powers/sector_saddle_v01.md` `2f15b492…` (lines 1–125, §4 good-point lemma, §6 (7)).

## 10. Revision log

* **v01** (`546e8a3`, `c3d6fc01…`): first bookkeeping of S1's remaining domain. Retained unmodified at its commit.
* **v02** (this file): §6 P1 restated in the equivalent limsup form with the two-line equivalence stated in §5; (Q-some)/(Q-every) defined in §2 and applied in §3–§8; §4's Step 0 (O12 exclusion) made explicit; §8 item 2's `1/4 → 1/7` corrected and the critical-margin collapse at `β=β_r` written out; §9 source hashes added.
