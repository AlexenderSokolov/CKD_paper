# Independent equation review: physical first-hit depth v02

Reviewer: `/root/review05_equations`. Role: `equation_review`. Date: 2026-12-10.

**Verdict: ACCEPT for the explicitly stated subtheorems.** This does not close B3.4 or B3.6. The author is `/root@ckd-20261210-checkpoint05`; I am a different agent, did not derive or edit this manuscript, and have not acted as an author or repair agent for it.

Reviewed proof: `outputs/continuation_20261209/Bdepth_firsthit/physical_first_hit_v02.md`, SHA-256 `af4d186f23244e5c3299ec9688e5054a03820d3c44c434ff9910cc24008e57f2`. The accompanying JSON receipt binds the manifest, all listed dependencies, the original checker/certificate, and the independent finite check.

## 1. Contract and accepted scope

I read the root AGENTS.md, the review rules in `plan/03_REVIEW_AND_CLOSURE.md`, the original B task card, and the frozen B3.4/B3.6 entries. The object is one fixed genuine compact finite-frequency AR(2), its actual SPD metric and initial state, true vector labels, original matched-row normalization, gain one, zero starting predictions, and T−1 revealed historical labels. No physical input is changed along T.

The accepted conclusions are: eventual boundedness of the retrospective first-hit depth for every fixed positive tolerance; the phase-profile limsup/liminf identities for each fixed budget; the weak/strict integer brackets, including possible multi-integer equality plateaux; exact eventual budgets away from the countable max-profile levels; empirical frequencies at continuity levels of the min-profile distribution; the finite-T shrinking-tolerance implication under its displayed error condition; and the genuine alternating AR(2) equality example. The retrospective diagnostic definition does not grant the predictor access to the unrevealed terminal label.

I compared v01 and v02 bytewise. The revision changes only the status/coverage prose, the integer-budget heading, and the explanation of equality plateaux. It adds no formula, arithmetic assumption, or proof step. The revised scope does not add an unrestricted shrinking-tolerance/adaptive-stopping classification to the original contract.

## 2. The decisive finite-depth vector interface

The input is stronger than a scalar bound on the total physical residual. In `outputs/theory/B_METRIC_ORBIT.md` §6 the actual difference is explicitly defined as rho^(ell)=r^(ell)−P_T f_ell, with rho^(0)=0. Its recursion retains both the genuine diagonal drive D_A y and the signed finite-prefix/Haar discrepancy. The weighted norm is max_t sqrt(t)||rho_t||. The bound on I−A_T is K_0=1+2q_+/q_-, and each forcing coordinate has the stated Y/(t q_-) plus the analytic Fourier discrepancy.

The inequalities max_{t≤T} sqrt(t/T)/t≤T^(−1/2) and sqrt(t/T) min(1,c/t)≤min(1,sqrt(c/T)) bound that vector difference before the ideal term is added. Consequently the manuscript's equation (1) follows with S_L(K_0) Delta_T; S_L≤S_K gives simultaneous control for 0≤L≤K. At L=0 the difference is exactly zero. This checks the actual forcing, the first slot, vector cancellation, and all finite T,K. It does not require any inverse-divisor growth assumption.

The nontrivial-character series for Delta_T has a summable exponential envelope. Removing exact relations and applying dominated convergence proves Delta_T→0. Every summand is nonincreasing in T. The analytic ideal-profile estimate I_K(P_K)→0 follows from §§4–5 of the same dependency: the physical target lies in the feature operator's range, the ideal layers have a common analytic bound, and the finite Fourier projection converts L2 decay to uniform decay. Constants are fixed-system constants. Effectivity still requires the declared exact-relation and certified-real input interface.

## 3. First-hit, integer, and distribution arguments

For Theorem 1 the two strict epsilon/3 choices give a true K-layer physical error below 2epsilon/3. Thus there is an eventual finite first hit even if deeper layers subsequently fail. The proof keeps epsilon fixed before T→infinity. The zero-output and epsilon≥Y cases correctly use depth zero.

Taking a finite minimum is 1-Lipschitz under the maximum coordinate discrepancy; reverse triangle inequality first applies to each vector norm. This proves equation (3), and the weak sufficient versus strict necessary inequalities in (4) have the correct signs. In particular the necessary inequality excludes every depth 0,...,K at the same slot, not an arbitrary vector mode.

The empirical Haar convergence and full-support argument are present in B2 §4. Every relatively open neighborhood of a maximizer or minimizer is visited infinitely often, including on a finite closure. Combined with the vanishing finite-K error this gives the two limits in (5). The manuscript's mention of B2 §3 for that fact is a harmless locator discrepancy: the needed proof is in §4 and was inspected directly.

For the eventual budget, K<K_le has U_K>epsilon, so infinitely many actual slots need more than K layers. At K_lt the strict uniform gap beats e_K(T) eventually. Eventual boundedness of the integer sequence D_T makes its limsup the smallest eventual integer upper bound. The analogous V_K proof uses a strict open sublevel set for its upper liminf bound and uniform separation for its lower bound. No equality case is resolved merely by convergence; v02 correctly notes that a plateau can leave several candidate integers.

For (9), the finite exceptional prefix can be discarded. Choosing eta through continuity values makes the two bounding sublevel sets legitimate Haar continuity sets. Vanishing mass at m_K=epsilon identifies the two limits. Countably many atoms for each K, followed by a countable union over K, proves the simultaneous generic-tolerance assertion. The analytic-level discussion is also sound: the finite union over layers contains the boundary set, and a nonconstant real analytic squared norm has null level sets on each positive-dimensional component. A zero-dimensional component is treated as a point, not assigned a nonexistent continuous density.

## 4. Physical equality example and finite verification

The system x_(t+1)=x_(t−1), x_0=−1, x_1=1 has alternating genuine adjacent states. With the stipulated actual G=(log 2)I_2/4, the source exponent is zero for equal parity and −log 2 for opposite parity. The Haar normalized alternating eigenvalue is (1−c)/(1+c)=1/3. Therefore the ideal residual has factor 2/3 at each layer.

I checked equation (12) from the strict-past one-layer prediction: for even T it gives 2/3+4/(3T), and for odd T it gives 2(T+1)/(3T+1). Both exceed 2/3 for every finite T, while the uniform finite-depth comparison at layer two has limit 4/9. At epsilon=3/4 the even threshold is T≥16 and the odd threshold is T≥5, so the last failing terminal is 14 and the first all-late start is exactly 15. This verifies the adjacent terminal and the depth-zero exclusion as well.

The author's Fraction checker was executed from an exact temporary copy because the original script writes its certificate beside itself. Its output matched the frozen certificate byte for byte: 388 checks, T≤128 and L≤5. No frozen author file was rewritten. My separately written check obtained Q from the actual integer-state dot products and checked the one-layer formula/thresholds for every T≤160, totaling 480 rational identities. These are finite indexing checks only; the all-late statement uses equation (1), not the scan.

## 5. Limits of acceptance

There is no assertion that all L≥K_epsilon succeed, no uniformity across systems, no universal shrinking-tolerance schedule, and no complete resolution of equality levels. The first-hit phase law is conditional on zero boundary measure. Source depth domains, the remaining prescribed schedules, arbitrary matched-row joint paths, and the required same-system necessary/sufficient comparisons retain their original status. This review does not increase the original 53/62 closure count or close any of the six remaining mathematical parents.
