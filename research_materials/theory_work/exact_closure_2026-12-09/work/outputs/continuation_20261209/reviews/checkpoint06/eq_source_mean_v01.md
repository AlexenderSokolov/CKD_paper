# Independent equation review: arithmetic-free Perron entrance, v01

Reviewer: `/root/review06_equations`. Date: 2026-12-10 UTC. **Verdict: ACCEPT for the nonzero physical Perron-mean class and its two stated applications.** First invalid equation: none found.

The exact proof is `outputs/continuation_20261209/Bsource_run06/perron_mean_arithmetic_free_v01.md`, SHA-256 `05ba9b2ab5cf9d1b6aaa08b9ce264fd431a03297669da1a43a474b89c77f2d9b`. Its sole declared author is `/root/source06`. The author manifest SHA-256 is `7d78294749aba3c96179c9817e0418e1b003751257ff0dfa5e8c6c576dd2da95`. I had no authored participation in this manuscript and did not modify the manuscript, author manifest, checker or certificate. My own Cartesian-moment checker and this review are independent verification work.

Original-question hashes are `B3.3-paths`: `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4`; `B3.4`: `e3d939ad00a496b2f8b7da0af90dd1dab65b2b2b2e2aa8966f617de9ab03456d`; `B3.6`: `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`. These were recomputed from the canonical frozen question objects. Acceptance remains an incremental result; none of these parents is closed.

## 1. Physical scope and exact subset identity

The proof fixes a true finite-dimensional conservative AR(2), a legal adjacent initial state, its compact finite-frequency closure and an arbitrary actual SPD G. The actual metric need not conserve the dynamics. Translating the initial phase on this fixed closure changes only the legal initial pair, while retaining the system, amplitudes, G and physical readout. N=T-1 remains the number of revealed labels, and each finite prefix starts from zero with unit source gain.

The Gaussian gauge is consistent with source normalization:

    Q_ts = exp(u(v_t)/2) k(v_t,v_s) exp(-u(v_s)/2), s<t.

Write H=Q-I, strictly lower triangular. The source recurrence gives r^(L)=sum_(j=0)^L (-H)^j y. A degree-j term of the ordered transfer product is exactly a strict chronological j-step path, with the first selected physical mark h and its final edge to v_T. Thus exp(u(v_T)/2)[x^j]B_N=(H^j y)_T. Expanding 1/(1+x) recovers all lower powers with the correct sign, proving (3), including L=0. This is a physical vector identity; the mark has not been replaced by a favorable arbitrary function.

The accepted domain allows finite components and frequency relations. A compact phase closure generated densely by one step has a finite cyclic component group. Continuous characters on the entire group, including its discrete characters, separate its components. The proof consistently keeps the actual generating step omega; replacing it by a multiple could have invalidated the invariance argument, but no such replacement is made.

## 2. Inherited transfer inputs have no hidden arithmetic requirement

I directly inspected section 1 of `generic_phase_all_powers_v01.md` and section 4 of `all_powers_weak_metric_v01.md`, together with their same-version equation and adversarial reviews. The former theorem as a whole has an arithmetic assumption, but its particular normalized-transfer block proof uses only positivity a<=k<=1 and bounded analytic kernel data. The latter paper has a weak-metric theorem, but the guarding-block characteristic estimate uses only the positive edge lower bound and a bounded first mark. The present proof is entitled to use these narrower, separately proved inputs.

For real activity r, comparison of only the terminal edge gives sup(U1)/inf(U1)<=1/a. The normalized forward shape update has a common source mass at least ra^2/(1+ra^2). This contracts its complex oscillation diameter. The quotient derivative of the backward normalized functional costs at most the additional 1/a endpoint ratio. A complete block of length ceil(K/r), with K fixed sufficiently large, therefore has derivative norm below 1/4 at real probabilities.

The complex perturbation of each step is O(r) times the relative-activity or phase displacement. Holding the integer block length fixed around its real center makes the telescoping block perturbation O_K(displacement), uniformly as r decreases. Real denominators are at least one; a fixed sufficiently small complex neighborhood preserves a nonzero denominator and a contraction below 1/2. Incomplete terminal blocks begin at a genuine evaluation measure. Every longer suffix is itself a legitimate normalized history, so comparison across a common initial block sequence does not repeatedly propagate an arbitrary uncontrolled short-block perturbation. This proves the stated exp(-bN|x|) terminal error and common small complex sector.

For phase analyticity, supporting Dirac masses remain in real reference coordinates. Only the translated analytic kernel and test are continued. This avoids an invalid claim of analytic motion in total-variation norm. Taking maxima and minima over finitely many components gives a common continuous-coordinate strip; positivity of k connects all components, so the block contraction is not weakened to a componentwise uncoupled assertion.

The sum of logarithms of block normalizers is O(1+Nr) on a common relative-activity disk. Cauchy's estimates therefore give all fixed cumulant bounds used in (6). Toggle odds for one site are between a^2x and x/a; summing their conditional probabilities locates the unique exact mean-L tilt at x comparable to L/N. The mean is strictly increasing because every subset count from zero through N has positive weight.

For the all-circle bound, reveal disjoint flanking blocks and leave each successful middle block unrevealed. Occupied flanks fix both of its boundary edges, so successful middle blocks have conditionally factorized weights. Their choices cannot change the first physical mark because each has an occupied left flank. The count has uniformly positive probabilities at zero and one. Flank success events need not be independent: their conditional success probabilities remain bounded below under previously observed disjoint events, sufficient for successive conditioning of the product bound. For Nx sufficiently large, rounding of the number of blocks is absorbed. The unmarked estimate retains prefactor one, allowing its Taylor expansion to prove Var(K_count)>=cNx. The upper cumulant bound gives Var(K_count)<=C(1+Nx). All applications here have Nx comparable to L tending to infinity, so V is comparable to L. No small divisor, weak-metric approximation, or connectedness assumption enters these inputs.

## 3. Compactness and exact Haar balance: equations (8)-(11)

For each analytic test f, the common bounded phase strip gives equicontinuity of R_f(.,x) on every real component. Compactness of the finite union gives precompactness in the uniform norm. A countable dense character-polynomial class allows one diagonal subsequence for all these tests. Probability normalization supplies uniform norm one and positivity on the real axis.

The exact first-step identity gives

    ||R_f(.,x)-R_f(.+omega,x)||_infinity <= 2x||f||_infinity.

Every subsequential uniform limit is a continuous omega-invariant function. Since omega generates a dense subgroup of the entire closure, that function is constant across all components. Linearity, positivity and value one on the constant test then define a single probability measure mu, independent of the initial phase. Uniform approximation by the same dense class extends the subsequential convergence to every continuous test. A finite uniform net extends it to compact test families. The family k(.,v), v in X, is compact in C(X), so D_x(v) converges uniformly to d_mu(v).

Approximate invariance alone would not identify mu, and the proof does not use it to claim Haar weighting. Instead, dividing the exact first-step equation by x and integrating in v gives (9) with exactly zero left integral by Haar translation invariance. Uniform convergence in both factors justifies taking its limit. Explicitly,

    integral d_mu(v) f(v) dm(v) = mu(Kf),
    integral d_mu(v) dm(v) = mu(K1) = d >= a.

Thus mu(Kf)=d mu(f). Consequently mu has the positive continuous density d_mu/d with respect to Haar measure. Symmetry of the kernel makes this density an eigenfunction of K. This step rules out phase-dependent or singular limiting measures.

The compact self-adjoint operator has positive top eigenvalue because the constant test has positive Rayleigh quotient. A maximizing eigenfunction may be taken real, and replacing it by its modulus cannot lower the quotient. Strictly positive k makes a nonnegative eigenfunction strictly positive after one application. A sign-changing maximizing eigenfunction would give a strictly larger modulus quotient; the maximum-ratio argument for two positive eigenfunctions proves simplicity. Continuity follows by kernel smoothing, as does analyticity where needed.

Testing mu K=d mu on the positive top eigenfunction phi gives (d0-d)mu(phi)=0. Since mu(phi)>0, d=d0. Simplicity and normalization integral phi=1 then imply mu=phi m. Every subsequential limit is therefore the same. A contradictory sequence of small activities would have a convergent subsequence of the foregoing type, proving full uniform convergence, not merely convergence along a selected sequence. The reasoning requires no equidistribution rate and no inverse of a rotation coboundary.

The argument also covers a finite closure or a one-point constant system. In the vector case it applies coordinatewise, and the finite dimension preserves uniform convergence in Euclidean norm. If m_phys is nonzero, its normalized direction provides a single real physical output direction with a uniform positive limiting projection. The direction is fixed before taking any depth or phase limit.

## 4. Slow depth schedules and relative coefficient extraction

For every prescribed schedule L->infinity, L/T->0, the exact positive tilt satisfies x->0 and Nx comparable to L, uniformly over initial phase. A common relative-activity disk and the bounded entrance give partial_(log x)R_h=O(1). On the central characteristic scale t=q/sqrt(V), variation from the real entrance is O(|q|/sqrt(L)). The real entrance converges uniformly to m_phys with no rate requirement. Hence (14) holds even for extremely slow diverging depth schedules.

The finite-terminal entrance error is O(exp(-b'L)), which tends to zero relative to a fixed nonzero limiting mark. There is no division by x. The centered logarithmic expansion at the exact mean has quadratic term -q^2/2 and cubic remainder O(|q|^3/sqrt(L)); the cumulant bounds prove this uniformly on bounded q intervals.

On the small fixed sector, the normalized mark is uniformly bounded and the unmarked all-circle estimate supplies exp(-c q^2) after rescaling, because V is comparable to Nx. The denominator 1+x exp(it) is uniformly separated from zero. This is an integrable majorant on the growing rescaled arc. Outside that fixed sector, the marked all-circle estimate gives C sqrt(L)exp(-c'L) after the coefficient normalization. That tends to zero for every L->infinity, without a log T lower bound. These estimates justify dominated convergence and the vector equivalent (17).

The limiting vector is nonzero, so its norm is bounded above and below away from zero after the o(1) correction, uniformly in phase. Taking its fixed physical projection also excludes cancellation directly. The endpoint gauge is bounded on the fixed compact system. Positive subset coefficients lie between binom(N,j)a^j and binom(N,j), yielding 1<=A_N(x)<=(1+x)^N and log A_N=O(L). Together with x comparable to L/N and V comparable to L, this proves (18). The replacement of N=T-1 by T changes the main logarithm by L log(1-1/T)=o(1). Finally log(T/L) tends to infinity, so the O(L+log L) term is negligible relative to L log(T/L), proving ratio one.

The independent upper bound (19) follows by summing absolute signed coefficients. For L<=N/2, all binomial coefficients up to L are bounded by binom(N,L). This yields the displayed (L+1) factor. The upper and lower statements concern the same physical vector, metric, phase, schedule and terminal slot. Exact source termination near L=T-1 is outside L=o(T), so there is no conflict with the finite-prefix nilpotent result.

## 5. The explicit zero-DC physical example

Each coordinate of (20) obeys its scalar second-order cosine recurrence. The conserving witness G0 has lag cross block -diag(cos alpha,cos 2alpha); its eigenvalues are 1+/-cos alpha and 1+/-cos 2alpha, all positive in the stipulated range. This witness establishes compact conservative dynamics but does not replace the actual metric gI4. The actual squared state norm is gU, with 0<=U<=4 and mean two. Its second harmonic is nonzero; actual-metric orbit energy is therefore nonconstant. Each true output coordinate has zero Haar DC, and the frequency relation creates exactly one circle closure.

Let q(d,v)=||z(d)-z(v)||^2/2. The bound ||z||^2<=4 gives 0<=q<=8, and the scalar inequality 0<=exp(-gq)-1+gq<=g^2q^2/2 proves the operator remainder bound 32. Positivity and integral phi_g=1 yield e^(-8g)<=d_g<=1 and e^(-8g)<=phi_g<=e^(8g). For g<=1/64, this implies ||phi_g-1||<=16g.

Because mean z=0, K1 1=-(U+2)/2. Subtracting the Haar mean of the eigenfunction equation gives the centered first-order term g(1-U/2). The two error terms are bounded by 2g*8*16g and 2g^2*32: the latter uses positivity and mass one of phi_g, not an unjustified sup-norm one bound. Their sum is 320g^2. Multiplication by d_g^(-1)<=2 and the correction |d_g^(-1)-1|<=16g gives 656g^2 in (24).

For the physical gauge, exp(-gU/2)=1-gU/2+E with |E|<=2g^2. To avoid an extra uncontrolled product, multiply the 656g^2 eigenfunction remainder by the exact gauge, whose real value is at most one. The remaining terms are bounded by 2(1+g)g^2+2g^2. Thus the total coefficient is at most 656+2(1+1/64)+2<661, exactly the stated bound.

The mean of y2 is zero. The first-order mark is therefore -g integral U cos(2theta+2alpha). Product-to-sum identities give the integral [cos(2alpha)+cos(4alpha)]/4. Since 0<alpha<pi/12, both cosine terms exceed 1/2, so its lower bound 1/4 is valid. Finally 1/4-661/8192=1387/8192>1/8, proving (26). This checks the physical coefficient, normalization and remainder constants without ignoring the Perron eigenfunction correction.

The given decimal factorial series is a fixed Liouville number: rational truncations have denominator 10^(n!+6), and the next factorial tail eventually beats every fixed inverse power of that denominator. Adding 1/100 preserves this property. Its value is positive and below 1/24, giving the stated angle interval. No small-divisor property is needed by the proof, so this example is consistent with the arithmetic-free theorem.

## 6. Independent exact evidence and scope decision

The independent checker `eq_source_mean_checker_v01.py` has SHA-256 `f62d1dda36e756fab4bb4daac244f594fa411fd261a0348f30202e5bcd32649c`; its certificate `eq_source_mean_certificate_v01.json` has SHA-256 `8ac54a0978ef5aaa5afd78f206b3d03e7f602b92a1d45149537ef09c4a4759c9`. It passes 23 exact assertions using rational Cartesian polynomials and circle monomial integrals, rather than the author's Laurent-symbolic implementation.

Its explicit legal frequency has cos(alpha)=99/101 and sin(alpha)=20/101. The angle lies in (0,pi/12) because 20/99<1/4<tan(pi/12). It is irrational relative to 2pi: otherwise 2cos(alpha)=198/101 would be a rational algebraic integer and hence an integer. The checker verifies the real companion conservation, the distinct actual gI metric, both zero physical means, the exact cubic moment, the normalized first-order mark and the strict second-order negative margin at g=1/8192. This is finite algebra for one legal witness, not numerical evidence for an infinite-frequency theorem.

The author body and checker were copied to a temporary directory before replay. The resulting author certificate reproduced byte for byte, SHA-256 `d2b65f67346d7e6dbe98c10359da8324da483b7befcf359cdba78c3b0cadff7f`. All original body/checker/certificate hashes remained unchanged. The JSON receipt binds the proof, author manifest, declared dependencies, consulted inherited reviews, original contracts, own note, own checker and own certificate.

The accepted theorem is conditional on m_phys!=0. The uniform entrance limit itself remains true when that mean is zero, but then it supplies no lower rate or finite-order nonvanishing. Centrally symmetric odd physical targets illustrate this remaining class. No endpoint-flatness exclusion, exceptional-phase classification, finer optimal envelope or original parent closure follows. The manuscript retains these limits explicitly.
