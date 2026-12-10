# Independent equation review: isometric all-phase source growth v01

Reviewer: `/root/review05_equations`. Role: `equation_review`. Date: 2026-12-10.

**Verdict: ACCEPT within the stated actual-isometry subdomain.** The author is `/root/source_exceptional`. I am a distinct nonauthor and did not derive, repair, or edit this manuscript.

Reviewed proof: `outputs/continuation_20261209/Bsource_exceptional/isometric_all_phases_v01.md`, SHA-256 `49854d765550e72e3aaaa18f5389c5a10e4a057aed32202bee858c0d7e94cfdc`. The JSON receipt binds all packet files and all ten direct dependencies, including the two prior acceptance records. Every listed hash matched the actual bytes.

## 1. Scope and dependency boundaries

I inspected the frozen B task card and B3.3-paths, B3.4, and B3.6 contracts. The statement fixes the real AR(2), its actual G, amplitudes and genuine initial phase; it requires the companion to be G-isometric on the orbit span. It does not replace a nonisometric actual metric by another metric. The result is pointwise at each specified fixed phase, with arbitrary arithmetic, every finite component, and every schedule log T≪L≪T. Its logarithmic growth ratio is 1. The sufficient large-logarithmic-slope constant is common to the fixed system, while onset times may depend on phase.

The proof draws only the arithmetic-free normalized-transfer portion of `generic_phase_all_powers_v01.md` §1 and the exact subset identity/guarding-block characteristic bounds of `all_powers_weak_metric_v01.md` §§1,4. I read these portions, including the arbitrary-positive-kernel block contraction in a fixed relative-activity disk, the incomplete-block estimate, the analytic normalizers, and the marked characteristic-circle argument. The new proof does not import the cohomological inverse or the weak-metric restriction from other portions of those papers. The prior acceptance records are used as status evidence; I independently checked the actual interfaces used here.

## 2. Original signed residual and group covariance

Actual isometry makes u constant and makes the Gaussian kernel invariant under every simultaneous translation in the compact matrix closure. The closure is a compact abelian Lie group with cyclic component group. Its action on the genuine initial state is faithful: an element fixing that state fixes all its iterates and therefore the orbit span. Thus no quotient silently loses a component or a physical phase.

Expanding the ordered finite product selects chronological subsets with the first selected physical mark and terminal Gaussian edge. The factor 1/(1+x) reinstates all lower powers with their original signs. Equation (3) is therefore about the original source residual, including the empty subset; it is not a homogeneous solver error.

For the limiting functional, translating every query/site by b conjugates the test by the same translation. Applying this to the kernel test proves (7) on the full group, including between different finite components. Hence D(v,x) is a scalar D(x). For positive x it lies in [a,1], and the accepted complex-sector total-variation bound makes it bounded on a fixed narrower sector. None of these steps invokes an Abel convergence rate.

## 3. Finite rational entrance and all specified phases

The first-step equation is (1+s)R(v)−R(v+omega)=s h(v), with s=xD(x). The finite character sum in (9) solves it. For real x>0 any bounded homogeneous solution would grow by (1+s)^n along its forward orbit, so it must vanish. Analytic continuation then gives the same identity in the sector. Only the finitely many physical denominators 1−lambda_chi need to be separated from zero. Distinct merged characters have distinct temporal multipliers because the step is dense; no lower bound for all kernel divisors is needed.

When a_0=0, multiplying by the common denominator gives sP_v(s). At s=−delta_chi, its corresponding vector coefficient is a_chi chi(v) times a product of distinct nonzero differences. This is nonzero for every v. Therefore the vector polynomial is not identically zero at any specified phase, on any component, and its degree gives 1≤m(v)≤M. With a_0 nonzero, the constant value is a_0 and m=0. The real physical conjugacy makes the leading coefficient a nonzero real vector.

The real-axis comparison ax≤s≤x gives the two-sided magnitude bound x^m. Bounded complex D alone gives the sector upper bound O_v(|x|^m). A fixed relative-activity disk lies inside the sector, so Cauchy's estimate gives the logarithmic derivative O_v(|x|^m). This argument does not infer a Taylor expansion of D at zero, does not differentiate an unquantified Abel limit, and does not assume analyticity at the endpoint of the punctured sector.

## 4. Relative saddle and the discarded arcs

The positive mean-L tilt satisfies x comparable to L/N by the conditional toggle odds. The marked/unmarked guarding-block estimates use only a≤k≤1. For the unmarked expression the prefactor is one, so its quadratic comparison at zero supplies a variance lower bound; the common logarithmic-activity analytic bounds give the matching upper bound and fixed-order cumulant bounds. Thus V is comparable to L, and the centered third-order remainder is O(L/V^(3/2)) at fixed rescaled phase.

On the small arc, the finite-functional error divided by the surviving entrance scale is O_v(exp(−b_1 L)x^(−m)). The derivative bound gives (15), and the entire small arc has O_v(x^m) entrance size. Together with the unmarked Gaussian majorant this justifies coordinatewise dominated convergence. The factor 1/(1+xe^(it)) is uniformly nonsingular and tends to its real saddle value on the rescaled central arc.

On the complementary fixed arc, the marked bound applies directly to B_N; no ratio through a possible zero of A_N is used. Dividing by the actual saddle scale costs sqrt(L)x^(−m), exactly as in (16). Both small-arc and nonprincipal-arc errors are o(1) relative to x^m because L/log T→infinity. A coordinate attaining the minimum order in the vector then prevents physical cancellation of the main term in (17).

For the large-slope addendum, m≤M gives a common power loss. Choosing C_0>(m_*+3)/min(b_1,b_2) absorbs that power and the square-root factor. Fixed-phase leading constants affect the eventual start but not the sufficient slope. The statement does not claim phase-uniform relative error for phases varying with T.

The positive coefficient bounds give log A_N(x)=O(L). The tilt comparison and finite-order entrance give (18), with an error O_v(L+log L+log(N/L)). Dividing by L log(T/L) tends to 1 throughout the stated range. The independent elementary upper bound (19) has the same logarithmic scale. No monotonicity in L or earliest-depth conclusion is inferred.

## 5. Two physical cancellation examples

In the scalar example, the stated G is SPD for 0<alpha<pi and is conserved by the actual companion. The adjacent-state energy is gamma sin^2 alpha. Formula (20) uses the actual next label cos(theta+alpha); at theta=−alpha/2 its numerator is s^2 cos(alpha/2), nonzero to exactly order two. It works at any irrational angle in that interval, including arbitrarily strong small divisors.

For A_1=0, A_2=R_alpha, G=I_4, the companion is orthogonal and the displayed two circles are genuine, disjoint adjacent-state components. Their transition is (theta,0)→(theta,1)→(theta+alpha,0), and the true marks have the stated opposite signs. Substitution into the two first-step equations gives F_0=s^2/((1+s)^2−rho) and F_1=s(rho−1−s)/((1+s)^2−rho). Component zero has order two at every phase; component one has order one. Both temporal multipliers occupy the same physical output plane. This validates the example's distinction from the older separated-output-plane theorem.

## 6. Checks and limitations

The original checker replayed byte-for-byte against the certificate: 540 original signed residual coordinate equalities, 210 Gaussian-gauge checks, 210 convolution checks, 210 positive coefficients, and five symbolic identities. My independent check directly enumerated all chronological subsets for each prefix T≤8 and compared 120 original residual coordinates, using the true integer AR(2) states and exact rational kernel weights. It did not call or import the author's transfer checker.

These finite identities do not certify an irrational orbit, arbitrary phase, infinite product, or asymptotic rate. Those conclusions rest on the arguments reviewed above. The general nonisometric metric can retain phase-dependent D(v,x), for which the finite rational reduction is unavailable. The manuscript leaves that specified-phase problem, unrestricted smaller positive logarithmic slopes, linear-depth criticality, matched row, and first-hit tolerance depth outside its scope. None of the three mathematical parents is closed by this review; the original closure count remains unchanged.
