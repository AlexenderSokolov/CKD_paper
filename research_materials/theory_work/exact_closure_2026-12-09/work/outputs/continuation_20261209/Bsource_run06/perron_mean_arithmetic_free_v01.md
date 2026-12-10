# A uniform Perron entrance without arithmetic assumptions

Author: `/root/source06`. Author theorem v01, submitted for two distinct nonauthor reviews. No original parent or acceptance ledger is changed. This paper advances the original source portions of B3.3-paths, B3.4 and B3.6; its hypothesis on the actual physical Perron mean is explicit. It does not settle the zero-Perron-mean exceptional-phase problem.

## 1. Frozen physical scope and statement

Fix one real conservative, compact finite-frequency AR(2), its genuine adjacent initial state, and its actual SPD metric G. On its actual compact phase closure X, a torus times a finite cyclic group, write

    v_t=v+(t-1)omega,  z_t=z(v_t),  y_t=Bz(v_t),
    w(v)=G^(1/2)z(v),  u(v)=||w(v)||^2,
    k(d,v)=exp(-||w(d)-w(v)||^2/2),  h(v)=exp(-u(v)/2)y(v).

The step omega generates a dense subgroup of X. Haar probability on X is m. The same fixed system, amplitudes, actual G and original physical readout are used at every starting phase v. The state and label maps on the finite components are finite trigonometric polynomials. Set a>0 so that a<=k<=1. No invariance of G under the dynamics is required, and no arithmetic hypothesis on omega is imposed.

Let K be the compact symmetric integral operator

    (Kf)(d)=integral_X k(d,v) f(v) dm(v).

It has a simple largest eigenvalue d_0>0 with a strictly positive eigenfunction phi, uniquely normalized by integral phi dm=1. Define the actual vector

    m_phys = integral_X phi(v) exp(-u(v)/2) Bz(v) dm(v).       (1)

**Theorem 1.** If m_phys is not the zero vector, then for every integer schedule

    L=L_T -> infinity,       L_T/T -> 0,

the original zero-initialized unit-gain source residual, using exactly T-1 revealed labels, satisfies

    log ||r_src,T^(L_T)(v)|| / [L_T log(T/L_T)] -> 1.          (2)

The convergence in (2) is uniform in the starting phase v on all finite components of this fixed closure. In particular every prescribed positive logarithmic slope and every positive sublinear power fail every fixed physical tolerance at all sufficiently late terminal slots. There is no lower restriction L/log T -> infinity in this theorem.

The new step is a uniform small-activity Perron-limit theorem for the true normalized entrance functional. It does not invert the rotation coboundary operator, estimate any small divisor, or infer finite order from punctured-sector analyticity. The earlier general-metric first-order theorem imposed an arithmetic condition even in its nonzero-mean branch; the compactness argument below removes that condition and, because the limiting mark is bounded away from zero, also removes the extra logarithmic lower-depth restriction.

## 2. Accepted exact transfer input, with its scope retained

For N=T-1 set

    U_j(x)f(d)=f(d)+x k(d,v_j) f(v_j),
    A_N(v,x)=(U_N ... U_1 1)(v_T),
    B_N(v,x)=(U_N ... U_1 h)(v_T).

Expanding the finite products over chronologically ordered subsets gives the original signed physical identity

    (-1)^L r_src,T^(L)(v)
       = exp(u(v_T)/2) [x^L] B_N(v,x)/(1+x).                 (3)

In particular the first mark is the true h and the factor 1/(1+x) retains every lower source power with its actual sign.

We use the arithmetic-free arbitrary-positive-kernel block argument in Section 1 of `Bsource_completion/generic_phase_all_powers_v01.md`. In a fixed small sector about the positive x-axis there are uniformly bounded normalized infinite-future functionals lambda_v(x), probabilities for real x>0, with

    B_N(v,x)/A_N(v,x) = lambda_v(x)h + O(exp(-b N|x|)).       (4)

For every analytic test f, R_f(v,x)=lambda_v(x)f has a uniformly bounded analytic continuation to a fixed strip in the phase variable, and to a fixed relative-activity disk about every sufficiently small positive x. The first-step identity is exact:

    R_f(v,x)-R_f(v+omega,x)
      = x D_x(v) [f(v)-R_f(v,x)],
    D_x(v)=lambda_(v+omega)(x) k(.,v).                        (5)

The same bounds hold for the kernel tests with an independent analytic query parameter. They apply to each finite component with common constants: the contraction uses only a<=k<=1, and complex translation occurs in the continuous phase coordinates. Taking the minimum of finitely many widths and the maximum of finitely many bounds gives one strip. The true step still moves through the components; it is not replaced by a possibly nongenerating multiple of the step.

We also use only the small-activity count estimates of Section 4 of `Bsource_completion/all_powers_weak_metric_v01.md`, whose guarding-block proof requires a<=k<=1 and a bounded first mark, not a small metric. At the unique positive tilt x=x_(N,L)(v) with mean subset count L,

    x is comparable to L/N,  V=Var(K_count) is comparable to L,
    |partial_z^j log A_N(v,x exp(z))| <= C_j(1+Nx)            (6)

on a common relative-activity disk, for every fixed positive derivative order j. The arbitrary-kernel block proof supplies the log bound used for (6). The all-circle estimates are

    |A_N(v,x exp(it))|/A_N(v,x)
       <= exp(-c Nx sin^2(t/2)),
    ||B_N(v,x exp(it))||/A_N(v,x)
       <= C exp(-c Nx sin^2(t/2)).                           (7)

All constants in (4), (6), (7) are uniform in the real starting phase. The proof below does not use the cohomological or weak-metric parts of either input.

## 3. The Perron limit from compactness and the exact balance

**Lemma 2.** For every continuous test f on X,

    sup_v |lambda_v(x)f - integral_X phi f dm| -> 0
                  as real x decreases to zero.              (8)

The statement holds coordinatewise for vector tests. It also holds uniformly over a compact family of continuous tests, including {k(.,v):v in X}.

**Proof.** First consider analytic scalar tests, including the characters of X. Take any sequence x_n decreasing to zero. The bounded phase strips from Section 2 give equicontinuity and precompactness of R_f(.,x_n) in the uniform norm on the real phase space. Choose a countable dense set of trigonometric polynomials with rational complex coefficients and pass to one diagonal subsequence on which all its tests converge uniformly. Write the corresponding limit function g_f(v).

Since |D_x|<=1 on the positive real axis and lambda_v(x) is a probability, (5) gives

    ||R_f(.,x)-R_f(.+omega,x)||_infinity <= 2x ||f||_infinity.

Thus g_f(v)=g_f(v+omega). It is continuous. Density of the generated subgroup in the whole X, including its finite components, makes g_f a constant. Positivity, linearity, norm one, and value one on the constant test pass to the limit. Uniform density of the trigonometric polynomials therefore defines one probability measure mu on X, independent of v, with g_f=mu f. Approximation by that same dense test class proves uniform convergence along the subsequence for every continuous f. A finite net and the probability bound promote this to uniformity over any compact set of tests.

In particular

    D_x(v) -> d_mu(v):=integral_X k(d,v) dmu(d)

uniformly in v along the chosen subsequence. Divide (5) by x and integrate with respect to Haar measure in v. Translation invariance makes the left side exactly zero at every positive x, so

    integral_X D_x(v) f(v) dm(v)
       = integral_X D_x(v) R_f(v,x) dm(v).                   (9)

The limits just proved may be taken in (9), yielding

    mu(Kf)=d mu f,             d=mu(K1)>=a>0.                (10)

The symmetry of k was used in identifying the left side. Equation (10), first for the dense analytic tests and then for continuous tests, says that mu has the strictly positive continuous density d_mu(v)/d with respect to m. That density is an eigenfunction of K with eigenvalue d.

For completeness, the positive top eigenfunction used in (1) can be obtained from compact self-adjoint spectral theory and the Rayleigh quotient. The operator has positive nonzero top eigenvalue because its kernel is strictly positive and K1 is positive. Replacing a real maximizing eigenfunction by its modulus does not decrease its Rayleigh quotient; applying K then makes a nonnegative eigenfunction strictly positive. If two positive top eigenfunctions were not proportional, their maximum ratio and the strictly positive kernel contradict the eigenfunction equation at a maximizing point. A sign-changing eigenfunction cannot attain equality under modulus replacement, which also proves simplicity. Its continuity follows from K and its analyticity from the analytic query kernel.

Testing (10) against this strictly positive phi gives

    d_0 mu phi = mu(K phi) = d mu phi,

so d=d_0. Simplicity and mass one then give mu=phi m. Every subsequential limit is the same. The original full sequence therefore has (8), and the finite-net argument gives its asserted compact-test uniformity. This proof required no rate of equidistribution. QED.

The use of (9) is essential. Approximate invariance alone would identify a constant limit for each test but would not identify the limiting probability with Haar measure. In general it is the Gaussian Perron-weighted measure phi m.

Taking the true mark in (8) gives

    sup_v ||R_h(v,x)-m_phys|| -> 0.                          (11)

If m_phys is nonzero, fix one real unit physical output direction e with e dot m_phys>0. At every sufficiently small positive x and every v,

    e dot R_h(v,x) >= (e dot m_phys)/2 >0.                   (12)

This is a statement about the original vector mark. No label or initial phase has been chosen anew as T varies.

## 4. Relative coefficient extraction for every L tending to infinity

Take any schedule in Theorem 1 and its positive mean-L tilt from (6). Then x->0, Nx is comparable to L, and V is comparable to L, uniformly in v. The uniform boundedness of R_h on a common relative-activity disk and Cauchy's estimate give

    ||partial_(log x) R_h(v,x)|| <= C.                       (13)

Consequently, for each bounded real q,

    R_h(v,x exp(iq/sqrt(V))) = m_phys + o(1),                 (14)

uniformly in v and in q on bounded intervals. Here the error in (14) is the sum of the real convergence in (11) and O(|q|/sqrt(L)); no derivative at x=0 is asserted or needed. The normalized finite-terminal error in (4) is O(exp(-b' L)) and hence also tends to zero for every L->infinity.

In the Cauchy integral for (3), restrict first to a sufficiently small fixed angular arc where (4) is valid. With t=q/sqrt(V), the centering at the exact mean and the derivative estimates (6) give

    A_N(v,x exp(iq/sqrt(V)))/A_N(v,x) exp(-iLq/sqrt(V))
            -> exp(-q^2/2).                                (15)

The cubic log remainder is O(|q|^3/sqrt(L)). The unmarked bound (7), the uniform boundedness of the normalized mark in (4), and V comparable to Nx supply an integrable Gaussian majorant on this rescaled arc. The denominator 1+x exp(it) is uniformly separated from zero and tends to one. The contribution of the remaining fixed arc, after division by A_N(v,x)x^(-L)/sqrt(V), is at most

    C sqrt(L) exp(-c' L),                                   (16)

by the marked bound in (7). Unlike a vanishing-entrance proof, (16) has no x^(-m) factor to absorb. Dominated convergence gives the uniform vector equivalent

    (-1)^L r_src,T^(L)(v)
      = exp(u(v_T)/2) A_N(v,x)x^(-L)/sqrt(2 pi V)
                         [m_phys+o(1)].                    (17)

The same real direction e from (12) makes (17) a relative scalar equivalent and rules out physical vector cancellation.

Every degree-j coefficient of A_N is a sum of positive subset weights in [a^j,1]. Therefore

    1<=A_N(v,x)<=(1+x)^N,   log A_N(v,x)=O(L),
    -L log x = L log(N/L)+O(L),   log V=log L+O(1).

The endpoint physical gauge is bounded above and below for the fixed compact system. Taking logarithms of (17) proves

    log ||r_src,T^(L)(v)||
        = L log(N/L)+O(L+log L)+o(1),                       (18)

uniformly in v. Replacing N by T changes (18) by o(1) since L=o(T). Since log(T/L)->infinity, (2) follows.

An independent all-phase upper bound, directly from the original signed identity, is

    ||r_src,T^(L)(v)||
       <= exp(max u/2) ||h||_infinity (L+1) binom(N,L)        (19)

when L<=N/2. It has the same logarithmic scale. Thus (2) pairs the physical lower and upper estimates on the same system, phase, schedule and terminal slot.

## 5. Two actual nonisometric applications

### 5.1 A constant physical direction, with arbitrary actual G

Suppose a fixed real unit output direction e satisfies e dot y(v)=b!=0 on the entire actual closure. Then

    e dot m_phys = b integral_X phi(v) exp(-u(v)/2) dm(v) !=0.

Theorem 1 applies for every actual SPD G, irrespective of its size, condition number, cross terms, or preservation of the dynamics. Other physical output coordinates may change sign or have zero DC. This replaces no physical label: the original vector contains the specified constant direction. It removes the small-metric condition imposed by the older fixed-point half-space comparison for this class.

### 5.2 A zero-DC resonant physical system, with an explicit actual metric

Let 0<alpha<pi/12 with alpha/(2pi) irrational, with no further arithmetic condition. In two real output coordinates choose

    x_t=(cos(theta+(t-1)alpha), cos(2theta+2(t-1)alpha)),
    A_1=diag(2 cos alpha, 2 cos 2alpha),  A_2=-I_2,
    actual G=g I_4,                  0<g<=2^(-13).           (20)

These are genuine adjacent states and true labels y_t=x_(t+1). The companion has the positive conserving witness with diagonal lag cross block -diag(cos alpha,cos 2alpha). The actual G in (20) is fixed and is not substituted by that witness. The actual closure is one circle; both physical coordinates have zero Haar DC. Its actual squared norm is g U(theta), where

    U(theta)=cos^2 theta+cos^2 2theta
                 +cos^2(theta-alpha)+cos^2(2theta-2alpha),
    0<=U<=4,                integral U dm=2.                (21)

The nonzero second harmonic in U proves that the actual metric is nonisometric on the orbit. The first-order variation of the actual Perron mark in output coordinate two is

    (m_phys)_2 = -g integral U(theta) cos(2theta+2alpha) dm
                              + E_g,
    |E_g|<=661 g^2.                                         (22)

Here is an explicit perturbation proof, including its uniform remainder. Put Jf=integral f dm, and q(d,v)=||z(d)-z(v)||^2/2, so 0<=q<=8. For real g>=0,

    K_g=J+g K_1+g^2 R_g,  K_1(d,v)=-q(d,v),
    ||K_1||_(infinity to infinity)<=8,
    ||R_g||_(infinity to infinity)<=32.                     (23)

The last bound is the Taylor remainder |exp(-gq)-1+gq|<=g^2 q^2/2. With integral phi_g=1, positivity gives e^(-8g)<=d_g<=1 and

    ||phi_g-1||_infinity <= exp(8g)-1 <=16g

for 0<g<=1/64. The last inequality follows, for 8g<=1/8, from exp(8g)-1<=8g/(1-8g). Since integral z dm=0, K_1 1=-(U+2)/2. Subtracting the mean of the eigenfunction equation gives

    d_g(phi_g-1) = g(1-U/2) + E'_g,
    ||E'_g||_infinity <=
           2g*8*16g + 2g^2*32 =320g^2.

Use d_g^(-1)<=2, |d_g^(-1)-1|<=16g and |1-U/2|<=1 to obtain

    phi_g=1+g(1-U/2)+E''_g,
    ||E''_g||_infinity<=656g^2.                              (24)

Also exp(-gU/2)=1-gU/2+E'''_g with |E'''_g|<=2g^2. Multiplication of (24) by this actual gauge gives

    phi_g exp(-gU/2)=1+g(1-U)+E''''_g,
    ||E''''_g||_infinity<=661g^2,

which proves (22), because the true second coordinate is cos(2theta+2alpha) and its mean is zero. Direct Fourier integration yields

    integral U(theta) cos(2theta+2alpha) dm
          = [cos(2alpha)+cos(4alpha)]/4 >=1/4.              (25)

For 0<g<=2^(-13), equations (22),(25) imply

    (m_phys)_2 <= -g/4+661g^2 <= -g/8 <0.                   (26)

Thus every specified theta, including any phase that was outside the scope of an arithmetic-based theorem, has the all-slot rate (2) for every positive logarithmic slope and every 0<beta<1 power path. This includes Liouville alpha. For example alpha/(2pi)=1/100+sum_(n>=1) 10^(-(n!+6)) lies in the stated interval and is a fixed Liouville number; the proof does not require evaluating its small divisors. The example is an original physical two-coordinate AR(2), has zero DC in every output coordinate, and uses an actual nonisometric metric throughout.

## 6. Exact remaining boundary

The theorem has a system-level hypothesis m_phys!=0, with no exceptional initial phases once that hypothesis holds. It does not conclude that every nonzero physical system has m_phys!=0. For instance a centrally symmetric state orbit with its true odd physical target has phi even and m_phys=0. The difficult specified phases in that zero-mean class remain outside this paper.

The compactness proof still establishes lambda_v(x)h->0 uniformly in that class, but provides no lower rate. In particular it neither gives a finite-power entrance bound nor rules out endpoint flatness. Higher positive covariance modes are a possible direct physical route, but their noncommutative coefficient and observation estimates are not proved here. They are not used in (2).

| Original obligation | New conclusion in this manuscript | Remaining |
|---|---|---|
| B3.3-paths, source logarithmic and sublinear powers | Every specified phase, every finite component, arbitrary arithmetic, arbitrary actual G with m_phys!=0; all late slots | Zero-Perron-mean infinite nonisometric systems at specified exceptional phases |
| B3.4, same physical tolerance | Every fixed positive tolerance eventually fails on all schedules in Theorem 1; combine only with the separately accepted source termination/tail results | First-hit and other source system domains remain separate |
| B3.6, matching | Exact physical logarithmic scale 1, upper (19), lower (17), identical system and quantifiers | No claim about a finer optimal envelope or parent closure |

## 7. Frozen dependency hashes and evidence limits

Paths below are relative to `research_materials/theory_work/exact_closure_2026-12-09/`.

| Dependency | SHA-256 | Use |
|---|---|---|
| `work/plan/04_QUESTION_REGISTER.json` | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` | Original question contracts |
| `work/tasks/B_DEPTH_ALL_REMAINING.md` | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` | Original physical protocol and domain |
| `work/outputs/continuation_20261209/integration/REMAINING_CONTRACT_AUDIT_v03.md` | `7bd39e6013c822804621c3ebe93a383bc58c3fce6758f98aadef2c96d3f4d010` | Accepted scope and remaining obligations |
| `work/outputs/continuation_20261209/Bsource_completion/generic_phase_all_powers_v01.md` | `21e198a52e09bf7607e2e1e8caefbdbd9f18e0175d14241ac287f728c8285fd1` | Section 1 only: arbitrary-kernel normalized transfer, phase strips, exact first step |
| `work/outputs/continuation_20261209/Bsource_completion/all_powers_weak_metric_v01.md` | `b889233f5a9b6eb3fb9a0065878a9ce582573dcf4731c31d8066746222c075df` | Exact subset identity; Section 4 guarding-block count bounds, which do not use the weak-metric or divisor assumptions |

The companion exact-check script certifies the finite trigonometric identities and rational constants in Section 5.2 only. The infinite compactness argument and coefficient extraction require mathematical review. This author manuscript neither self-accepts those proofs nor alters any old evidence, review, contract or ledger.
