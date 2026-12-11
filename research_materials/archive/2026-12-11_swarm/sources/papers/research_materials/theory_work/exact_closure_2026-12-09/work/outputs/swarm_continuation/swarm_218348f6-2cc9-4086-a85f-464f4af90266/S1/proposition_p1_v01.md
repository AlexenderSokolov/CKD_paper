# S1 first proposition to prove — P1-some (half-power entrance)

Author `@argon`. Baseline `6004e0199e28be877ad0c91f58640f66c2473783`.
Task card `docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/tasks/S1_SOURCE_POWER.md`.
Bookkeeping and context: `gap_analysis.md` v02 in this directory (§4 Step 0, §5 equivalence, §6 statement).
**Status: OPEN. No proof is attempted here and nothing below is a claim.** This file fixes the statement, its
dependencies and its acceptance criterion so that a later proof version can be reviewed against one text.

## 0. Where this sits

S1 attacks the source line at a prescribed phase. After subtracting the record (`gap_analysis.md` §3–§4), the
remaining domain is the zero-Perron-mean class at `β_r ≤ β ≤ 1/2`, with `β_r = 1/[1+(r+1)(r+2)/2]`. The only
reviewed tool that produces `Λ = 1` there without arithmetic input is O2's contrapose, which triggers on a **single**
scalar entrance violating a flatness bound. P1-some is that trigger at `β = 1/2`, the endpoint where every other
argument in the record degenerates. It is therefore the first proposition: it is the smallest statement whose truth
would add a genuinely new closed region, and its falsity is equally informative (§4).

## 1. Fixed data (frozen; nothing here is a free parameter)

* A real conservative compact finite-frequency AR(2) iteration with its true adjacent initial pair, companion
  dynamics, physical readout `y = Bz`, and **actual** fixed `G ≻ 0`. Orbit closure `X = T^r × Z/p` in unit-period
  coordinates with dense generating step `ω = (α, b)`; `v_t = v + (t−1)ω`.
* `w = G^{1/2}z`, `u = ‖w‖²`, `q(d,a) = exp(w(d)·w(a) − u(a))`, `k(d,a) = exp(−‖w(d)−w(a)‖²/2) ∈ [a₀,1]`.
* Zero initial prediction, unit gain, source normalization, exactly `t−1` revealed labels, `r_t^{(L)} = Σ_{k=0}^{L}(−1)^k(H^k y)_t`.
* Physical output `y ≢ 0`, and the **zero-Perron-mean** hypothesis
  `m_phys = ∫_X φ(v) e^{−u(v)/2} Bz(v) dm(v) = 0`,
  where `φ` is the positive unit Perron eigenfunction of the continuous Gaussian kernel (O12 §2). Outside this class
  O12 Theorem 1 already gives rate `1` at every phase and every integer schedule, so the proposition would be vacuous
  there, not false.
* Schedule at the endpoint: `L(t) = max(1, ⌊c t^{1/2}⌋)`, `c > 0` **fixed before** `T → ∞`.
* A **specified** initial phase `v` — not almost every, not outside an exceptional set, not "for some phase".
* The normalised Gaussian entrance of O2 (`run08/crossing/last_crossing_v01.md` §2):
  `R_h(x) = lim_{N→∞} B_N(d,x)/A_N(d,x)` at fixed small `x > 0`, uniform in the final query, with
  `h(q) = e^{−u(q)/2} y_dir(q)` for a fixed real unit output direction `dir`. The limit exists and is the physical
  object; it is analytic in each strict subsector `|arg x| < π/2`.

## 2. The proposition

> **P1-some.** For the data of §1 there exists a nonzero physical component — i.e. a fixed real unit output
> direction `dir` with `h ≢ 0` — such that
> $$\limsup_{x\downarrow 0}\ x\,\log\lvert R_h(x)\rvert \ \ge\ 0 .$$

**Equivalent forms** (elementary; the two implications are written out in `gap_analysis.md` §5):

1. No constants `C, r₀, a > 0` satisfy `|R_h(x)| ≤ C exp(−a/x)` for all `0 < x < r₀`.
2. The family of Gaussian bounds `{|R_h(x)| ≤ C e^{−a/x}}` over all `C,a>0` fails for this component.
3. If `R_h` is bounded on some `(0,r₀)` — the normal case, since `|h| ≤ e^{max u/2}‖y‖` and `A_N ≥ 1` — then the
   limsup equals `0` exactly.

**Not part of P1-some**, and never to be inferred from it:

* P1-every (the same for every nonzero physical component). Separate branch; see `gap_analysis.md` §6. O13 shows
  components of one family can oscillate differently, so no norm argument transports one component's failure to
  another's.
* Which component fails, or any per-component divergence statement.
* Any statement at `β < 1/2`, any statement about `L = ⌊c log T⌋`, any matched-row statement.

## 3. What a proof must supply

A proof acceptable under the frozen contract must, on **one** version of the text, give all of:

1. The exact system and phase class for which the limsup is shown `≥ 0`, with the zero-mean hypothesis either
   verified for that system or carried explicitly as an assumption (and, if carried, the resulting statement
   reported as conditional).
2. A uniform-in-`v` lower bound on `|R_h(x)|` at a sequence `x_j ↓ 0`: either `x_j log|R_h(x_j)| → 0⁻`, or a
   non-Gaussian upper envelope such as `|R_h(x_j)| ≥ exp(−C x_j^{−θ})` with `θ < 1`, or a positive lower bound on a
   sequence. Any one of these contradicts form 1 of §2. **A bound of the form `exp(−C x^{−θ})` with `θ > 1` does
   not suffice** and would be a false proof of the proposition.
3. No use of the forbidden routes in `gap_analysis.md` §7 (universal entrance lower bound per O14; nilpotency index
   or `ρ(I−A_T)≈1` per B3.4; signed-path-to-original transfer without cancellation control).
4. Any computed identity accompanied by a certificate: manifest with SHA-256, a reproducible script, and a stated
   tolerance/rounding argument. Numerics alone do not prove a limsup statement.

## 4. Falsification criterion (what would settle P1-some negatively)

For P1-some to fail, **every** nonzero component of one system must obey a Gaussian bound at the specified phase.
Concretely a refutation is: one fixed system in the zero-mean class, one specified phase, and constants `C, a`
with a proof that `|R_h(x)| ≤ C e^{−a/x}` for all nonzero physical components and all small `x`. Then the honest
output for that system is O2's conditional statement plus the counterexample; S-POWER-FIXED stays PARTIAL and the
`β=1/2` endpoint remains open. A refutation on one system does **not** refute P1-some as a statement about a
prescribed system class, so the proposition would then have to be restated as an existence or classification claim —
that restatement is a coordinator decision, not something this file may assume.

## 5. Dependencies, with the hashes the proof must bind

| dependency | role | identity |
| --- | --- | --- |
| O2, `continuation_20261209/run08/crossing/last_crossing_v01.md` | defines `R_h`, supplies the flatness implication and the "one projection suffices" statement | `e2980e7de7d033626dce1ef8c25fd7593e6440e06c3b97c730baebab6e3e7dda` |
| `run07/powers/sector_saddle_v01.md` | bounded holomorphic `F = R_h/R_g`, the good-point estimate, and the `p > 1` restriction that blocks `β = 1/2` | `2f15b492…` |
| O12, `Bsource_run06/perron_mean_arithmetic_free_v01.md` | zero-Perron-mean class, `λ_v(x)h → 0` uniformly with no rate, Example 5.2 (zero DC ≠ zero Perron mean) | `05ba9b2ab5cf9d1b6aaa08b9ce264fd431a03297669da1a43a474b89c77f2d9b` |
| O3, `run08/source/clustered_plateaus_v01.md` | plateau lower bound; needed to convert `Λ = 1` into a two-sided statement, and the source of the endpoint degeneracy | `12db80bdef32bf2441c76ffd9100022de485e7f41e55fe1f9662ce029a8bd753` |
| O14, `Bsource_run06/physical_entrance_zeros_manifest_v01.json` | forbids the universal finite-power entrance bound; does not decide P1 | `144b22bb…` |

## 6. Acceptance

Per the swarm contract, P1-some is settled only by a versioned proof (`proof_vNN.md` + `manifest_vNN.json` +
checks) that (a) satisfies §3 on one version, (b) passes two independent non-author reviews of that same version —
one equation-level, one adversarial — and (c) is explicitly integrated by the coordinator. Until then this file
records only an open statement. It closes no parent question, and even when proved it does not close Gap C by
itself: the plateau argument at `β = 1/2` (§8 item 1 of `gap_analysis.md`) is an independent obligation.
