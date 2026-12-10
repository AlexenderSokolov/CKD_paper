# Independent adversarial review: cone-sensitive valley lower bound

Reviewer: `/root/review06_adversarial`. Role: `adversarial_review`. Date: 2026-12-10.

**Verdict: ACCEPT, confined to Theorem A-L2.3.CONE-VALLEY and the stated comparison.** First invalid equation: none found. The original A-L2.3 contract remains PARTIAL. This review neither decides the radical critical constant nor identifies the sharp lower envelope.

The frozen body is `outputs/continuation_20261209/Aarithmetic_run06/cone_valley_lower_v01.md`, SHA-256 `aa1b92f7adf1525aed9dfb77a8e3b348a98dfd8ec5ebd8b3c751297cedf8829e`. The sole author is `/root/arithmetic06`. I did not participate in this derivation, suggest a repair, or edit an author/dependency file. I read the original task/register, A1 model, full-spectrum lower interface, near-pole comparison, and older curved-band proof independently of the new equation-review verdict. All paths and hashes are bound by the accompanying receipt, including the author manifest itself.

## 1. Original contract and permitted conclusion

The original contract asks for same-physical-target pointwise and fixed-class matching rates, endpoint decisions, and the remaining logarithmic gaps. The new result gives a stronger all-integer lower bound in every already frozen nonempty two-frequency class. Its constants are allowed to depend on the complete fixed parameter tuple. The tuple, frequency, actual metric, adjacent initial state, physical output, and source protocol do not vary with the selected integer N.

The normalization by V is legitimate only for V>0. The body separates V=0, where the visible error is identically zero. Nonemptiness forces sigma>=2 by the dual Dirichlet pigeonhole argument; there is no accidental theorem for an empty subcritical arithmetic class. The radical application uses its existing effective sigma=3 bound, not an unproved critical sigma=2 constant.

## 2. Main adversarial challenges

### Physical mass can contribute without replacing the output

I checked the actual interface in `A_L2_two_frequency_target_tail_remainders.md` (4), (6), (7), and `A_L2_A1_fixed_orbit_lower_envelope_failover.md` (3)-(4). The choice maximizing ||v_a||²/p_a gives a uniform nonzero physical coefficient after dividing by V. Near that same pole, the full external zero has delta_k asymptotic to p_k t_k²/p_a², while its actual vector numerator is dominated by v_a/t_k. The other four physical terms are uniformly smaller in this regime. The Gram lower bound sums the selected full-spectrum contributions together. Thus the passage from a count to (5) is a lower bound for the true physical Hardy tail; it is not a lower bound on a freely selected Hilbert-space direction.

The polynomial closeness needed by that interface is available from every radius in (25). Its exponent may become small when sigma is large, but sigma is fixed and finite before N. The required threshold can depend on it. The selected positive-coordinate indices have height comparable to X and are eventually outside the physical support. Their distinctness is literal lattice distinctness; the all-h dual bound excludes frequency collisions.

### The moving Bessel strip has uniform geometry

Equation (7) retains the actual Bessel masses, not an unrelated rectangular surrogate. Stirling gives bounded multiplicative constants on the chosen positive-coordinate patch. Since X=log N/log log N, one has log N/(X log X)->1. The radius contributes only O(log X) to log(Nr²), so the endpoint bracketing for f persists uniformly over the frozen radii. The implicit derivative denominator is comparable to log X.

In particular, -f''=(F1''+F2''(f')²)/F2' is positive and comparable to 1/(X log X); it does not change sign on the patch. The inductive higher-derivative bound has the stated extra 1/log X. The fixed bumps have interior support, so extending W by zero introduces no nonsmooth boundary. Width 1/log X changes the logarithmic mass by O(1), giving the fixed-factor mass band used later.

### The narrow cone estimate includes translated near-zero frequencies

The most vulnerable step is (17). Outside the cone, |xi1+xi2 f'|>=|xi1-xi2|/2. After x=Xv, every fixed derivative of the normalized phase is bounded: the ratio |xi2|/|xi1-xi2| is at most a constant times log X, exactly canceled by the higher-derivative gain of f. Repeated integration by parts therefore has constants uniform in the moving level.

For the cone sum, thickening a dyadic sector by a fixed distance gives area O(1+R+theta R²), uniformly in its translate. The O(R) term is indispensable because the cone is asymptotically rational; it is retained. Summing it produces w^(-1/2), while the area term produces theta w^(-3/2). At theta proportional to w these have the same order. Points at distance below one cannot be discarded as rapidly decaying nonstationary modes: the proof correctly charges their bounded number to d_u^(-1/2) using the global estimate (13). Only the noncone points of distance at least one enter the uniform O_A(X^(-A)) remainder. Integral translates have their zero mode removed and treated separately.

### All denominators and the critical arithmetic case

The square with side floor(sqrt h)+1 has more than h points, including when h is a square and when h=1. Equal residues produce a nonzero integer difference of sup height at most sqrt h. Combining the original dual inequality with the two coordinate errors gives d_h>=(kappa/2)h^(-(sigma-1)/2), with the correct direction of the Euclidean/sup-norm comparison.

Two visits to a radius-z ball must be separated in the time index by a constant times z^(-1/tau). The resulting dyadic sum has three genuinely different cases. At tau=2 the harmonic log H cannot be dropped. The body retains it, leading to the separate sigma=5 line rather than claiming the noncritical logarithmic power at the boundary.

### Count, balance, and every integer N

Poisson summation is valid for the smooth compactly supported W. Its subsequent h-sum is absolutely convergent by the polynomial divisor bound and arbitrarily rapid bump-Fourier decay. The zero term is positive. Absolute values of all other terms give exactly the two losses in (24). No unproved cancellation is invoked.

For tau<2, a fixed large B makes the main term dominate O(sqrt X). At tau=2 it dominates O(sqrt(X log X)). For tau>2 the ratio of the divisor error to the main term is O(B^(-tau/2)); the other ratio tends to zero because 1-1/tau>1/2. B is chosen first and then one class-uniform threshold. Because both weights are at most one, the positive weighted count gives at least that many actual indices. Each has Np_k comparable to r^(-2) and Np_k t_k² bounded, giving X/(r log X). This verifies all three exponents and their all-integer quantifier.

## 3. Independent exact evidence

The reviewer checker `adv_review_checks_v01.py cone_valley` verifies the implicit differentiation, all 22,140 residue problems for 1<=h<=40 and every residue vector modulo h, both logarithmic boundary substitutions, and several exact rational tau>2 balances. These checks specifically exercise the square-denominator edge and the critical logarithmic power. They are not evidence for an infinite Diophantine endpoint or for all-N lattice counts; those rest on the analytic arguments above.

The checker completed successfully, all manifest-declared artifacts and dependencies matched their frozen hashes, and the same hashes were rechecked afterward. This packet has no author calculation script to replay. The independent certificate is `adv_cone_valley_certificate_v01.json`; its bytes, the checker, and this review body are bound in the JSON receipt.

## 4. Acceptance boundary

This is a strict improvement of the accepted lower logarithmic losses, including the separate sigma=5 case. It does not show exponent two for the radical all-integer lower envelope; it does not decide the critical upper constant; and it does not complete every family parameter regime in A-L2.3. The proposed finer shrinking-target scale in the discussion remains an unproved sufficient route. No parent is closed and the original completion count is unchanged.
