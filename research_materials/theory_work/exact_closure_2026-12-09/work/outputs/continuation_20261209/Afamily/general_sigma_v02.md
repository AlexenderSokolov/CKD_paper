# A continuum of frozen arithmetic families with a sharp all-integer envelope

Author: `/root`. Version 02, correcting the optional effective selection interface after independent review. Candidate theorem for A-L2.3, pending two nonauthor reviews of these bytes. This is an extension of the accepted fixed sigma=3 family proof, not a decision of the prescribed radical endpoint or its lower logarithmic exponent. All references below are relative to `work/` and are bound in the companion manifest.

## 1. Statement and exact scope

Fix real numbers sigma>2 and

    0 < kappa <= 7(sigma−2) / [960(sigma−1)].                    (1)

Let P=(2,g_−,g_+,r_−,r_+,c_+,L,kappa,sigma) be any fixed legal parameter tuple of task A §10.1 satisfying

    g_− <= 1/8,  g_+ >= 2,
    0 < r_− <= 1,  r_+ >= sqrt(3),  c_+ >= 0,  L >= 8.         (2)

The two-frequency arithmetic requirement is ||h·alpha|| >= kappa ||h||_infinity^(−sigma) for every nonzero integer pair h. Keep the original physical visible squared Hilbert–Schmidt error, chronological one-pass source, zero initialization, unit gain and true AR(2) labels. Write V=||W_g Pi_S||_HS, D_N=||W_N−W_g Pi_S||_HS, M_N=log N/log log N and

    R_P(N) = sup_{members of F_2(P), V>0} D_N²/V².

Then F_2(P) is nonempty and there are positive c_P,C_P and N_P such that for **every integer** N>=N_P,

    c_P M_N^(2 sigma)/N <= R_P(N) <= C_P M_N^(2 sigma)/N.       (3)

All parameters in P, including sigma and kappa, are fixed before N varies. The member witnessing the supremum may depend on N. No assertion of a common all-integer lower rate for each member follows. If V=0 its original visible error is zero. In particular (3) covers the old P_*=(2,1/8,2,1/2,2,1,10,1/343,3), and new nonempty classes at every sigma>2. It also covers the more restrictive fixed geometry (2,1/8,2,1,sqrt(3),0,8,kappa,sigma).

The upper bound is the accepted full-spectrum theorem `outputs/theory/A_L2_two_frequency_target_tail_remainders.md`, §§1–5, with exactly this frozen tuple. Only the all-integer lower bound and nonemptiness are new here. The case sigma=2, tuples outside (1)–(2), the radical critical constant and the fixed-member valleys remain unclassified by this theorem.

## 2. A resonance at any required factorial scale

For integer q>=1 set B_q=q^(2 sigma)(q−1)!q!, and let q_0 be the largest q with B_q<=N. The sequence is strictly increasing and tends to infinity. Its adjacent ratio is

    B_(q+1)/B_q = (1+1/q)^(2 sigma) q(q+1).

Thus, as N tends to infinity through integers,

    log N = 2 q_0 log q_0 + O_sigma(q_0),  q_0 ~ M_N/2.         (4)

Take a finite prefix of [0;3,3,3,...] whose last convergent denominator m is the first one >=q_0^(1/sigma); let m_− be the preceding denominator. Hence

    q_0^(1/sigma) <= m < 4 q_0^(1/sigma),  0 <= m_− < m.

Append the positive partial quotient a_*=floor((q_0−m_−)/m), giving the next denominator q=a_*m+m_−. For large q_0, a_*>=3 and

    q_0−m < q <= q_0,  q_0−q=O(q_0^(1/sigma)).                (5)

Append the partial quotient floor(q^(sigma−1)); append 3 forever thereafter. Denote the resulting quadratic irrational (for each chosen finite prefix) by xi_N. Every partial quotient is >=3 and the first is 3; therefore 3/10<xi_N<1/3. Its selected convergent denominator is q, and the next one q' obeys

    q^sigma−q < q' <= q^sigma+m,
    q'+q <= 2q^sigma,
    (1/2)q^(−sigma) < ||q xi_N|| < 2q^(−sigma).               (6)

All these inequalities hold for sufficiently large q; constants and thresholds may depend on the fixed sigma. To check the second inequality, use m<q and q^(sigma−1)>=2. The lower bound in (6) is the strict convergent error bound 1/(q'+q); the upper bound follows from q'>q^sigma/2.

The same construction has the **global**, N-independent lower bound

    ||u xi_N|| > (1/2)u^(−sigma) for every integer u>=3.       (7)

Indeed each convergent denominator s>=3 and its successor s' satisfy s'+s<=2s^sigma. At an ordinary partial quotient 3, s'+s<=5s<=2s^sigma. At the appended a_* step, q+m<=q_0+m<=m^sigma+m<=2m^sigma. At the next exceptional step use (6). For s<=u<s', the second-kind best-approximation property gives ||u xi_N||>=||s xi_N||>1/(s'+s)>=1/(2s^sigma)>=1/(2u^sigma). This also follows from the elementary integer-basis argument for consecutive convergents in the frozen sigma>2 proof. The cases u=1,2 obey ||xi_N||>3/10 and ||2xi_N||>1/3, respectively. In particular every u>=1 satisfies ||u xi_N||>2 kappa u^(−sigma), since (1) implies 2 kappa<7/480<3/10 and 2 kappa<1/2.

## 3. The same two-dimensional arithmetic class for every N

Put beta=1−xi_N, so 2/3<beta<7/10, and take

    alpha=(x,beta−x),  x in I=[3/10,5/12],  |I|=7/60.

The diagonal integer forms h=(u,u) already satisfy the stronger constant 2 kappa by (7). For h_1!=h_2, the map x↦(h_1−h_2)x+h_2 beta crosses exactly |h_1−h_2| whole periods on [0,1]. The set where its distance to an integer is <2 kappa H^(−sigma), H=||h||_infinity, consequently has measure exactly 4 kappa H^(−sigma). This threshold is <1/2. Opposite h give the same set and each height H has 8H signed pairs, at most 4H after this identification. The measure removed by all nondiagonal forms on [0,1], and hence on I, is at most

    16 kappa sum_(H>=1) H^(1−sigma)
      < 16 kappa (1+1/(sigma−2)) <= 7/60.                    (8)

The strict middle inequality follows by integrating the decreasing function x^(1−sigma) over [1,infinity). Thus a positive-measure subset of I survives. Select x in this closed complement. The resulting alpha obeys ||h·alpha||>=2 kappa ||h||^(−sigma) for every nonzero h. Both coordinates lie in [1/4,5/12]. This ensures rational independence of 1,alpha_1,alpha_2 and a genuine two-frequency orbit. The whole construction stays in the same arithmetic class as N changes.

For fixed rational sigma>2, define the rational computable constant kappa_max=7(sigma−2)/[960(sigma−1)] and perform this entire optional selection using kappa_max in place of kappa. The resulting survivor satisfies the required inequality for every real 0<kappa<=kappa_max, without any computation or equality test on that possibly noncomputable kappa. The forbidden tail after height R has measure at most 16 kappa_max R^(2−sigma)/(sigma−2); finite forbidden intervals have effectively computable endpoints since sigma and kappa_max are rational and xi_N has a finite prefix and a quadratic tail. A subinterval is retained once its length exceeds a certified upper bound for its removed finite part plus this tail. A positive-measure surviving parent has a child with positive surviving measure, guaranteeing eventual success under alternating searches. Strict comparisons avoid an equality oracle. Existence in (3) does not require this optional effective implementation for arbitrary real sigma.

## 4. The actual AR(2), metric and physical label

Let theta_i=2pi alpha_i and c_i=cos theta_i. Take

    x_(t+1)=A_1 x_t + A_2 x_(t−1),
    A_1=diag(2c_1,2c_2), A_2=−I_2,
    x_0=0, x_1=(r,r)^top.

Order the adjacent state by coordinate and let

    G=diag(G_1,G_2), G_i=[[1,−c_i],[−c_i,1]],
    C_i=[[2c_i,−1],[1,0]].

Direct multiplication gives C_i^top G_i C_i=G_i. Since theta_i∈[pi/2,5pi/6], each G_i has eigenvalues 1±c_i in [1−sqrt(3)/2,1+sqrt(3)/2], contained strictly in [1/8,2]. The actual physical next-slot map is B=[A_1 A_2] in the corresponding unpermuted ordering, not a freely selected feature vector. Its norm obeys

    ||B G^(−1/2)||_HS² <= 8 ||B||_HS²
       =8 sum_i(4c_i²+1) <=64.

Each whitened rotation has radius r, the DC component is zero, and the physical output is x_(t+1). Choose r=sqrt(2s) with s∈[1/2,3/2]. Then r∈[1,sqrt(3)] and every condition in (2) is respected, including c_+=0 if prescribed. The output is nonzero, so V>0. All dynamics and parameters become fixed once the member for the specified N is selected.

## 5. Match the radial scale without changing the tuple

For the physical Fourier character a=−e_1 choose k=(q−1,q). By (6), the angular chord t=|zeta_k−zeta_a| satisfies t~_sigma q^(−sigma), with constants independent of N and x. The normalized true mass is

    p_k(s)=exp(−4s) I_(q−1)(2s) I_q(2s)
          ~ s^(2q−1)/[(q−1)!q!]                             (9)

uniformly on s∈[1/2,3/2]. This follows from the positive Bessel series and 1<=I_j(2s)/(s^j/j!)<=exp(s²/(j+1)), using only the fixed radius interval. Equations (4)–(5) imply

    0 <= log(N/B_q)
       <= C_sigma(1+q_0−q) log(q_0+1)=o(q).                 (10)

Therefore N p_k(1/2)/q^(2sigma)→0 and N p_k(3/2)/q^(2sigma)→infinity. By continuity choose s=s_N inside the permitted interval with

    1/2 <= N p_k(s_N)/q^(2sigma) <=2.                       (11)

One may use a strict target interval and rational s to avoid solving an exact real equality. This is a choice of an allowed member of a fixed class, not a change of the class with N.

## 6. Preserve the physical numerator and complete the lower bound

Use the exact exterior-pole construction of the accepted full-spectrum theorem. Write b_k for its finite background sum, using the same actual masses and frequencies. Uniformly in our chosen members,

    b_k = p_a/(1−zeta_k conjugate(zeta_a)) + O_P(1),
    |b_k| ~_P t^(−1),  Re b_k >= c_P>0.                    (12)

For completeness, set J=floor(log q). For |ell|_infinity<=J, ell!=a, the distance from zeta_a to zeta_ell is at least a fixed multiple of (1+|ell|)^(−sigma). The perturbation t=O(q^(−sigma)) is eventually less than half this distance. Summing their contributions is bounded by the uniform sigma-th moment of the Bessel masses. In the remaining finite background, inverse separation is O_P(q^sigma) by the global arithmetic condition, while the mass outside J has a factorial tail, making this part o(1). The real part of every unperturbed circular summand is one half its mass, giving the last bound in (12).

Let z_k be the true exterior zero and delta_k=|z_k|²−1. The accepted pole theorem, (12), and factorial smallness give

    delta_k ~_P p_k t²,  |z_k−zeta_k| <= C_P p_k t.          (13)

In detail its center shift is p_k/b_k and its error O_P(p_k² q^(2sigma)); this error is negligible compared with p_k t and p_k t² in the corresponding zero/radial formulas. Equations (6), (11), (13) imply 0<c_P<=N delta_k<=C_P.

The actual trajectory's i-th next label is r sin((t+1)theta_i)/sin theta_i when the state convention is (x_t,x_(t−1)), and shifting the integer origin only rotates the Fourier coefficient. Its normalized coefficient at ±e_i has norm exp(−2s)r/(2sin theta_i). Thus the chosen coefficient v_a is nonzero and ||v_a||/V has a positive lower bound uniform over our family, because s and theta_i lie in fixed compact intervals and the finitely many target masses have positive uniform lower bounds. No artificial target is introduced.

The other physical characters in {0,±e_1,±e_2} remain separated from a by the common arithmetic condition on bounded integer differences. Consequently

    B_phys(z_k)=v_a/(1−z_k conjugate(zeta_a))+O_P(V),
    ||B_phys(z_k)||/V >= c_P/t.                              (14)

For large q, the first term dominates the other physical terms even if their phases oppose it. The full-spectrum formula is a nonnegative comparison to the **true** visible Hardy tail, with its complete remainder already controlled uniformly in P. Retaining just this zero yields

    D_N²/V² >= c_P delta_k (1+delta_k)^(−N) t^(−2)
             >= c'_P q^(2sigma)/N.

Here (1+delta_k)^(−N)>=exp(−N delta_k)>=exp(−C_P). Finally q~M_N/2 by (4)–(5), proving (3).

## 7. What this resolves and what it leaves open

This matches both sides of the family supremum at every sufficiently large integer for the explicit continuum (1)–(2). The old sigma=3 result is contained: 1/343<7/1920. Every statement uses the original physical target and the same frozen arithmetic constant on both sides. A new sub-ID is appropriate for the enlarged proved region; A-L2.3 itself remains PARTIAL.

No inference is made about whether inf Q²d(Q) is positive for (sqrt(2)−1,2−sqrt(3)), about its lower exponent in [3/2,2], or about arbitrary nonempty fixed tuples violating the displayed sufficient geometry/arithmetic conditions. The optional finite checks accompanying this proof illustrate the elementary continued-fraction and metric identities; they do not replace the all-parameter argument.
