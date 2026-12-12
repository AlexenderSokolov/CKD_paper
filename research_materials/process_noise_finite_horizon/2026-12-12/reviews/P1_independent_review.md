# P1 independent mathematical review

**Date:** 2026-12-12.  
**Role:** Independent reviewer; not the author of P1.  
**Decision:** **PASS — mathematical validity and compliance with the P1 mathematical specification.**  
**Blocking findings:** None.  
**Required mathematical corrections:** None identified.

## 1. Scope and reviewed versions

I read the complete statements and proofs of FH-S1–FH-S7 in `01_STATE_KERNEL.md`, the four analytic boundary checks, the downstream interface table, the P1 task brief and execution report, the model specification, and the supplied review diff. This review checks the actual files, not merely the execution report. An integrity comparison confirmed that the two new-file bodies in `P1_review_package.diff` exactly match the current P1 proof and report.

The verdict applies to the following exact SHA256 versions:

| Reviewed file, relative to the execution workspace | SHA256 |
| --- | --- |
| `research_materials/process_noise_finite_horizon/2026-12-12/01_STATE_KERNEL.md` | `4eebf51bc44999098d23ada20f27d8bce9d1311d502dda2389acf501392fd2a2` |
| `briefs/P1.md` | `df2d8eff00aa1ec4bc04f25963049f33bea816aa7919463c8a07fb376f879632` |
| `briefs/P1-report.md` | `76183fcb4bef825a80681f0ef44e60bb9d11d04fdf338e9816a72416d5ac2389` |
| `docs/superpowers/specs/2026-12-12-ckd-finite-horizon-process-noise.md` | `2108f4ba926ef39dfe9e4666b605bc5e69a83b8b541557f7e15a0ba8439ccee7` |
| `research_materials/process_noise_finite_horizon/2026-12-12/reviews/P1_review_package.diff` | `e628d2221ccb726624bf85abba0bc1568dd6df85443b8a29a68ed52438188d05` |

Review was by direct mathematical derivation. No numerical experiment, trajectory test, or external reference was used as proof. No proof, specification, test, or runner file was modified. This report does not certify implementation or experimental coverage; those are outside the requested independent mathematical review.

## 2. Theorem-by-theorem verdict

| Result | Verdict | Substantive checks |
| --- | --- | --- |
| FH-S1 | **PASS** | Positive definiteness, the inverse of G, both norm-equivalence constants, the block identity CᵀGC = G, JᵀGJ = I, invertibility, all integer powers, the full innovation expansion, and the exponent −s in the rotated sum are correct. Both t = 1 and t = H + 1 are treated explicitly. |
| FH-S2 | **PASS** | The one-step coefficient is exactly 1. The initial/innovation term uses Cˢ and the innovation/innovation term uses Cᵘ⁻ˢ with the correct order. Square integrability justifies the conditional expectations. The unconditional and initial-information conditional energy identities follow without independence assumptions. |
| FH-S3 | **PASS** | Query states use s < H; the endpoint uses s ≤ H. The raw kernel, self-kernel, and source-weight ranges are correct, including the sharper source upper exponent R²/4. The Euclidean state, individual lag, clean-output, and label bounds have the stated τ dependence. |
| FH-S4 | **PASS** | The filtration tower argument gives an adapted square-integrable rotated martingale. Increment orthogonality and the nonnegative-submartingale first-crossing proof justify the maximal inequality with constant 1. The simultaneous query bound and its zero-budget/H = 1 cases are correct. |
| FH-S5 | **PASS** | The conditional exponential bound, stopped supermartingale argument, finite-net cardinality, 7/8 directional coverage, 8/7 radius factor, exponent 49/(128 Bₙ), confidence substitution, and deterministic minimum-threshold argument are valid. The dimension factor and remaining exponential kernel growth are accurately limited. |
| FH-S6 | **PASS** | The separate infinite-process assumption is sufficient. The confidence allocation sums to α. The finite-total-variance and finite-total-amplitude-square conclusions follow from increasing finite-prefix crossing events. Fixed-H guarantees are not silently promoted to a common all-H event. |
| FH-S7 | **PASS** | The Gaussian threshold includes divergence at equality. The symmetric discrete construction has finite variance and can have arbitrarily small positive variance while every positive self-kernel moment diverges. These are legitimate finite-horizon V-MDS counterexamples and do not contradict B-MDS bounds. |

## 3. Detailed checks of the main risk points

### 3.1 Fixed geometry, trajectory dependence, and the target

The declared system is exactly the specified one: A₂ = Q, A₁ = τ(Q − I), the original fixed G, and zₜ₊₁ = Czₜ + Jξₜ. Expanding CᵀGC gives an upper-left correction

\[
\tau^2(2I-Q^\top-Q)+\tau^2(Q^\top+Q-2I)=0,
\]

and off-diagonal blocks τI. The innovation embedding has JᵀGJ = I, so its G-norm equals the Euclidean norm of the innovation. These facts justify the propagation bounds without a hidden Euclidean-condition-number loss.

Whitening gives an orthogonal O = G¹ᐟ²CG⁻¹ᐟ² and isometric D = G¹ᐟ²J. Factoring Oⁿ from the trajectory produces

\[
G^{1/2}z_{n+1}=O^n\left(G^{1/2}z_1+
\sum_{s=1}^nO^{-s}D\xi_s\right).
\]

This is a coordinate transformation of the same dependent trajectory. It neither replaces the innovations with independent copies nor removes their influence on later features. Q is fixed for each theorem, which is necessary for O and D to be deterministic in the martingale arguments. The text distinguishes uniform constants over fixed Q from one coupled event for all Q.

The proof retains μₜ = Bzₜ and the actual exponential kernel. Its identity BG⁻¹Bᵀ = I/(1 − τ²) is consistent with the specified W_g = BG⁻¹ᐟ²π₁ and a₀ = d/(1 − τ²); it introduces no alternative fitted target. O, D, and realized innovations are proof devices, not predictor inputs.

### 3.2 Energy expansion and information conditioning

For the initial/innovation cross term, removing the common isometric factor Cᵗ⁻¹⁻ˢ leaves ⟨Cˢz₁, Jξₛ⟩_G. For a pair s < u, removing Cᵗ⁻¹⁻ᵘ leaves ⟨Cᵘ⁻ˢJξₛ, Jξᵤ⟩_G. Thus both powers in FH-S2.2 are correct; no pathwise cross term is discarded.

The one-step coefficient aₜ = JᵀGCzₜ equals Q(τxₜ + xₜ₋₁). It is measurable before ξₜ and satisfies ∥aₜ∥ ≤ √hₜ. The finite conditional second-moment budgets and bounded initial state imply square integrability of each finite-prefix state. Consequently the product with ξₜ is integrable, and conditional zero mean eliminates only its conditional expectation. The exact energy injection is sₜ², not a quantity multiplied by an extra τ-dependent constant.

The manuscript correctly separates expected energy growth from pathwise growth. Its explicit energy-decrease example also works under a centered two-point innovation: energies 0 and 4a² occur with probabilities 1/2, giving expected energy 2a² from initial energy a² and innovation variance a².

### 3.3 Radii, source weights, and τ constants

For t ≤ H, the expansion contains exactly t − 1 already revealed innovations. Maximizing over these query states therefore uses Lᵇ_H₋₁. The terminal state z_H₊₁ contains ξ_H and uses Lᵇ_H. All probabilistic query budgets preserve the same H − 1 indexing.

Writing u = G¹ᐟ²zₜ and v = G¹ᐟ²zₛ, the identity

\[
u^\top v-\|v\|^2=\frac{\|u\|^2}{4}
-\left\|v-\frac{u}{2}\right\|^2
\]

proves the source-weight upper exponent R²/4. The lower exponent −2R² follows from Cauchy–Schwarz, and qₜₜ = 1 follows directly from the actual source definition. The proof makes no unsupported claim that both extremal bounds must be realized by one legal trajectory.

The full-state Euclidean conversion uses the smallest eigenvalue 1 − |τ|. The individual-block conversion uses completion of the square and the different constant 1 − τ². The clean-output constant follows from the explicitly verified BG⁻¹Bᵀ identity. The text also correctly explains how an initial Euclidean bound changes r₀ and why τ-uniform Euclidean constants require a margin from |τ| = 1.

### 3.4 Variance-only maximal inequality and use of events

For Δₛ = O⁻ˢDξₛ, the tower property through Fₛ⁻ gives E[Δₛ | Fₛ₋₁] = 0. Earlier increments are measurable at later conditioning times, so their cross expectations vanish. Therefore E∥Mₙ∥² equals the sum of actual innovation energies and is at most Vₙ.

The first-crossing events in FH-S4 are measurable, disjoint, and start at k = 1 because M₀ = 0 and u > 0. The nonnegative submartingale argument yields

\[
\Pr\{\max_{k\le n}\|M_k\|\ge u\}\le V_n/u^2.
\]

This is a bound on the whole prefix, with no extra factor n and no independence assumption. The treatment of Vₙ = 0 and n = 0 avoids division by zero. The subsequent state bound is a direct pathwise triangle inequality, valid even if the bounded initial state is random and dependent on initial information.

The report correctly warns that query and endpoint guarantees with their respective tight radii are separate confidence statements. Their different prefix maxima are not the same scalar variable. A joint statement needs a valid combined event, such as splitting the error budget or using the endpoint radius for the whole prefix. The manuscript also explicitly forbids adding a future-dependent radius event to the conditioning information and then retaining the original MDS assertion without justification.

### 3.5 Finite-net constants and the minimum of thresholds

The scalar chord argument and cosh bound prove E[e^{λX} | G] ≤ e^{λ²b²/2} under bounded conditional zero mean. Thus each fixed direction has a nonnegative exponential supermartingale. The displayed finite stopped-sum identity is sufficient to prove E Z_T ≤ 1; no unsupported optional-stopping hypothesis is used.

A maximal 1/2-separated subset of the unit sphere in dimension m has at most 5ᵐ points by the radius-1/4 packing argument. Covering by distance 1/2 yields

\[
\langle v,w/\|w\|\rangle
=1-\tfrac12\|v-w/\|w\|\|^2\ge7/8.
\]

This is stronger than the looser 1/2 projection factor sometimes used in a net argument. It is valid because both vectors lie on the unit sphere. With m = 2d, the one-sided directional union bound gives precisely

\[
5^{2d}\exp\left(-\frac{49u^2}{128\mathsf B_n}\right).
\]

No additional factor 2 is required: the net covers the entire sphere, including whichever direction aligns positively with a realized nonzero Mₖ. Substituting Uₙ = (8/7)√(2 Bₙ Λ_d(α)) makes this expression exactly α.

The minimum in FH-S5.3 is also valid. For a fixed n and α, all three candidate thresholds are deterministic, and each bounds the same scalar Xₙ = maxₖ≤ₙ∥Mₖ∥. The smallest threshold can be selected before observing the process. Its own bound proves probability at least 1 − α; equivalently, the threshold events are nested. This does not use a union bound across three arbitrary events and does not need three failure budgets. The argument would require rechecking for thresholds selected from realized data, but the specification and theorem explicitly use deterministic budgets.

The squared-radius expansion in FH-S5.7 has the correct cross coefficient 16/7 and leading coefficient 128/49. Its improvement concerns the logarithm of the kernel envelope. The text accurately states that this remains exponential in the state-energy scale and alone proves neither physical-risk decay nor consistency.

### 3.6 All-horizon statements and exponential-moment counterexamples

FH-S6 assumes one infinite process satisfying the relevant contract at all times. The allocation α_H = α/[H(H + 1)] sums to α by telescoping, so both all-H assertions are valid countable-union bounds. For finite V_∞ or B_∞, the finite-prefix failure events with strict threshold crossing increase to the corresponding infinite-prefix failure event. Taking the probability limit gives the asserted common radius without assuming sample-path convergence of the martingale. Zero total budget is covered by vanishing innovations.

For the Gaussian example, the exponent in the defining integral is −(1/(2v) − p)x². Its integral is finite exactly when 2pv < 1, equals the stated closed form there, and diverges at and beyond the equality boundary. This is an example within the original fixed kernel scale; it is not a claim that every Gaussian variance is harmless.

For the heavy-tail example, the probabilities proportional to k⁻⁴ sum to one; the first moment is absolutely integrable, symmetry gives mean zero, and the second moment is finite. Scaling by √(ε/m₂) gives any prescribed ε > 0. The exponential-moment summands fail even to tend to zero. The construction is realizable with trivial initial information and the natural revealed-innovation filtration, so its conditional variance equals ε and all subsequent zero innovations satisfy V-MDS. The counterexample does not require an independence assumption on natural-trajectory states.

## 4. Specification compliance

| Requirement | Assessment |
| --- | --- |
| One continuous perturbed trajectory; no IID replacement | Satisfied by the exact recurrence, expansion, filtration, and martingale construction. |
| Original G, A₁, A₂, kernel, source weights, and fixed target | Satisfied; no rescaling, clipping, replacement kernel, or alternative target enters the results. |
| B-MDS as the main contract; V-MDS as a distinct extension | Satisfied; the stronger confidence bound uses the stated bounded MDS assumptions and the variance-only result stands independently. |
| H query states depend on only H − 1 earlier innovations | Satisfied in all query radii, probability budgets, the H = 1 check, and the last-slot pulse check. |
| Random bounded initial state permitted | Satisfied; no proof assumes independence of the initial state from past information. |
| Explicit τ dependence and Q-uniform constants | Satisfied, with the necessary distinction between family-uniform constants and simultaneous events over Q. |
| Full pathwise energy terms and justified conditional expectation | Satisfied by FH-S2 and its integrability argument. |
| Variance-only simultaneous confidence bound | Satisfied with an explicit first-crossing proof and zero-budget case. |
| Fixed-H versus all-H quantifiers | Satisfied; all-H statements have a separate process assumption and explicit probability construction. |
| Exponential kernel moments not inferred from second moments | Satisfied; FH-S7 gives exact Gaussian and heavy-tail boundaries. |
| Zero noise, H = 1, single impulse, deterministic forcing, and path energy decrease | All analytic substitutions are correct. |
| Limits of the state/kernel deliverable | Correctly excludes unproved final-slot convergence, full-operator recovery, and physical-risk consistency. |

## 5. Findings and disposition

No important mathematical error, invalid confidence calculation, off-by-one innovation count, or material model/specification deviation was identified in the reviewed versions. In particular, neither the 8/7 factor nor the minimum of the deterministic confidence thresholds is a defect.

The P1 proof package is acceptable for downstream use under its stated assumptions. This approval is confined to the hashes above. It does not assert optimality of the finite-net dimension dependence, applicability of a fixed-horizon event to all horizons without FH-S6, or validity of downstream risk/precision conclusions that have not been separately proved.

## 6. Final integration hash acceptance

**Date:** 2026-12-12. **Decision: PASS retained after notation/status integration.**

I reviewed the P1 portion of `reviews/integration_notation_fix.diff` and compared the entire current proof against the original proof reconstructed from `P1_review_package.diff`. The current proof is exactly the original reviewed text with the following two changes:

1. All 10 occurrences of the state-energy cross-term vector `a_t` are consistently renamed `g_t`, including its definition, norm bound, pathwise energy identity, measurability statement, and conditional-expectation calculation. No standalone `a_t` or `a_s` remains in P1. This reserves the global `a_t` notation for operator energy without changing a mathematical object or assertion.
2. The document header records the completed independent review and points to this review file for version-specific acceptance.

There are no changes to hypotheses, formulas apart from that variable rename, indices, constants, probability statements, proofs, or downstream interfaces. The earlier review's references to the vector aₜ should now be read as gₜ. All FH-S1–FH-S7 verdicts and the specification-compliance verdict therefore remain **PASS**, with no new blockers or required corrections.

| Item | SHA256 |
| --- | --- |
| Original independently reviewed P1 proof | `4eebf51bc44999098d23ada20f27d8bce9d1311d502dda2389acf501392fd2a2` |
| Final accepted `01_STATE_KERNEL.md` | `1c55dce8c8966be195da2820873c968424a3635a100a1bce364662e37676510a` |
| Integration diff inspected for its P1 changes | `31b14ebd74f90e2f0eb10de3fc722a2f2ea7b38f944564fe984216c01e4ae40d` |

This addendum accepts the final P1 proof hash above. It does not review or approve changes to other deliverables present in the combined integration diff. Only this review report was appended; the proof was not edited and no experiments were run.
