# A-L2.3: a sharper all-integer valley bound from the normal cone of the actual Bessel level

Author: `/root/arithmetic06`. Version 01, 2026-12-10. **Author-proved candidate; not self-accepted.** No original task, accepted proof, ledger, or receipt is changed. This is an incremental theorem for the original A-VALLEY obligation, not a closure of A-L2.3.

## 1. Statement and unchanged physical contract

Fix a nonempty original two-frequency class \(\mathfrak F_2(\mathcal P)\), as defined in the frozen A task card, section 10.1. Every member retains its real conservative AR(2), actual positive definite \(G\), legal adjacent states, original exponential Fock kernel, physical target \(W_g=BG^{-1/2}\pi_1\), zero initialization, chronological single-pass source updates, and unit gain. The common arithmetic assumption is

\[
 \|h\cdot\alpha\|_{\mathbb R/\mathbb Z}
 \ge \kappa\|h\|_\infty^{-\sigma}
 \quad (h\in\mathbb Z^2\setminus\{0\}).
 \tag{1}
\]

All entries of \(\mathcal P\), including \(\kappa>0\) and finite \(\sigma\), are fixed before the label count. Nonemptiness forces \(\sigma\ge2\). For each member put

\[
 V=\|W_g\Pi_S\|_{\rm HS},\qquad
 D_N=\|W_N-W_g\Pi_S\|_{\rm HS},\qquad
 Y_N=ND_N^2/V^2,\qquad
 X=M_N=\frac{\log N}{\log\log N}.
\]

Here \(N\) is the number of true labels already revealed and used, and \(S\) is the feature span of the entire infinite trajectory. If \(V=0\), \(D_N=0\); the ratio is considered only for \(V>0\).

**Theorem A-L2.3.CONE-VALLEY.** There are \(c>0\) and an integer \(N_0\), depending only on the frozen \(\mathcal P\), such that every member with \(V>0\) and every integer \(N\ge N_0\) satisfy

\[
 Y_N\ge c\begin{cases}
 X^{3/2}(\log X)^{-2},&2\le\sigma<5,\\[2pt]
 X^{3/2}(\log X)^{-5/2},&\sigma=5,\\[2pt]
 X^{1+2/(\sigma-1)}(\log X)^{-1-2/(\sigma-1)},&\sigma>5.
 \end{cases}
 \tag{2}
\]

In particular the fixed A1 radical orbit \(\alpha=(\sqrt2-1,2-\sqrt3)\), with its original \(G\) and physical readout, has the first bound, using the effective original \(\sigma=3\) condition. This improves the accepted \(X^{3/2}(\log X)^{-3}\) bound by one logarithm. It does not alter the established radical bounds

\[
 \frac32\le \liminf_{N\to\infty}\frac{\log Y_N}{\log M_N}\le2,
 \qquad
 \limsup_{N\to\infty}\frac{\log Y_N}{\log M_N}=4.
 \tag{3}
\]

The new ingredient is a narrow-cone estimate for the Fourier transform of the **actual** Bessel mass level. The old proof summed its stationary-phase bound over every lattice frequency in a disk. Only a cone of angle \(O(1/\log X)\) is stationary; the other frequencies have arbitrarily rapid decay. Exploiting this changes the main counting error from \(O(\sqrt X\log X)\) to \(O(\sqrt X)\).

## 2. Exact local dependencies

The companion `cone_manifest_v01.json` records SHA-256 hashes of every local dependency and of this exact version. The mathematical dependencies are:

1. `work/tasks/A_L1_L2_ALL_REMAINING.md`, section 10, and `work/plan/04_QUESTION_REGISTER.json`, the A-L2.3 entry: the unchanged task and class.
2. `work/inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md`: the real two-frequency realization, actual metric, Bessel masses and radical member.
3. `work/outputs/theory/A_L2_two_frequency_target_tail_remainders.md`, equations (3), (4), (7), and its same-version independent reviews: the true full-spectrum lower interface.
4. `work/outputs/theory/A_L2_A1_fixed_orbit_lower_envelope_failover.md`, equations (3)--(4): the uniform near-physical-pole comparison.
5. `Asharp/curved_mass_band.md`, sections 1--4, and its same-version independent reviews: the curved Bessel strip and the previously proved all-integer bound. Sections 3--6 below supply the improved argument, including the arithmetic estimate, rather than treating the old logarithmic bound as a new result.
6. `work/outputs/theory/A_L2_A1_algebraic_endpoint.md` and `work/outputs/theory/A_L2_fixed_orbit_log_time_valleys.md` are used only to report (3) and the exact unclosed scope.

No external theorem is newly needed for (2). The estimates below use explicit differentiation, integration by parts, elementary lattice-point counting, finite Fourier expansions followed by absolute convergence, and the frozen physical interface.

## 3. The true mass band and its asymptotically rational normal

Write

\[
 s_i=r_i^2/2,\quad E=\{0,\pm e_1,\pm e_2\},\quad
 \zeta_k=e^{2\pi i k\cdot\alpha},\quad
 p_k=e^{-2(s_1+s_2)}I_{|k_1|}(2s_1)I_{|k_2|}(2s_2).
\]

Choose an actual physical coefficient \(v_a\), \(a\in E\), maximizing \(\|v_a\|^2/p_a\). Thus \(\|v_a\|^2/p_a\ge V^2/5\), and \(\|v_a\|/V\) has a uniform positive lower bound because the five \(p_a\) do. The accepted near-pole interface says: for any distinct indices with

\[
 \|k\|_\infty\asymp X,\qquad
 t_k=|\zeta_k-\zeta_a|\ll X^{-\gamma},\qquad
 Np_kt_k^2\le C_0
 \tag{4}
\]

for fixed \(\gamma>0,C_0<\infty\), the true physical error obeys

\[
 Y_N\ge c_0\sum_k Np_k.
 \tag{5}
\]

Specifically, the full external zeros have
\(\delta_k\sim p_kt_k^2/p_a^2\) and
\(\delta_k\|B_{\rm phys}(z_k)\|^2/V^2\gtrsim p_k\); bounded \(N\delta_k\) controls the radial damping. The full-spectrum Gram lower bound sums these contributions simultaneously. No worst Hilbert-space direction is substituted for the physical vector numerator.

Let \(r\) be one of the choices made in section 7. It will have the form a fixed positive constant times a power of \(\log X\) times \(X^{-d}\), with fixed \(0<d\le1/2\). We count true indices having

\[
 p_k\asymp (Nr^2)^{-1},\qquad
 \|(k-a)\cdot\alpha\|\le r.
 \tag{6}
\]

Define for real \(t>0\)

\[
 F_i(t)=(t+\tfrac12)\log t-t-t\log s_i,\qquad T=\log(Nr^2).
\]

Stirling bounds and the Bessel series imply, uniformly when \(k_1,k_2\asymp X\) are positive,

\[
 p_k\asymp \exp[-F_1(k_1)-F_2(k_2)].
 \tag{7}
\]

For \(x\in[X/4,X/3]\), there is a unique smooth \(f(x)\in[X/2,X]\) solving

\[
 F_1(x)+F_2(f(x))=T.
 \tag{8}
\]

Indeed \(T/(X\log X)\to1\), uniformly in the frozen radii and the specified choices of \(r\), while \(F_i(Xv)/(X\log X)\to v\) on compact positive \(v\)-intervals. The two endpoint values bracket \(T\), and \(F_2'>0\).

Direct differentiation gives, uniformly on this interval,

\[
 f'=-\frac{F_1'}{F_2'},\qquad
 |f'+1|\le \frac C{\log X},\qquad
 \frac c{X\log X}\le -f''\le\frac C{X\log X},
 \tag{9}
\]

and, for every fixed integer \(j\ge2\),

\[
 |f^{(j)}(x)|\le C_j X^{1-j}/\log X.
 \tag{10}
\]

For completeness, \(F_i'=\log(t/s_i)+1/(2t)=\log X+O(1)\),
\(F_i''=1/t-1/(2t^2)\asymp X^{-1}\), and
\(F_i^{(j)}=O_j(X^{1-j})\) for \(j\ge2\). Equation (9) follows by differentiating (8) twice. On differentiating \(j\) times, the term containing \(f^{(j)}\) has coefficient \(F_2'\asymp\log X\); every remaining term is \(O_j(X^{1-j})\), by induction and bounded \(f'\). This proves (10). In particular no unspecified regularity of the moving level is being assumed.

Fix nonnegative nonzero smooth functions \(\psi\in C_c^\infty((1/4,1/3))\) and \(\phi\in C_c^\infty((-1,1))\), both at most one. Set

\[
 w=(\log X)^{-1},\qquad
 W(x,y)=\psi(x/X)\phi((y-f(x))/w),
 \tag{11}
\]

extended by zero outside the indicated strip. Its integral is \(c_WXw\), with fixed \(c_W>0\). Each integer point in its support has (6)'s first mass condition by (7), since its vertical displacement from (8) is at most \(w\) and \(F_2'=O(\log X)\).

## 4. Cone-sensitive Poisson estimate

Use \(e(t)=e^{2\pi it}\), Euclidean length \(|\xi|\), and the Fourier transform with the sign \(e(-x\cdot\xi)\). The exact transform is

\[
 \widehat W(\xi)=w\widehat\phi(w\xi_2)
  \int\psi(x/X)e(-\xi_1x-\xi_2f(x))\,dx.
 \tag{12}
\]

The usual second-derivative estimate, proved in section 3 of the accepted curved-band manuscript, gives for every \(\xi\ne0\)

\[
 |\widehat W(\xi)|
 \le Cw\sqrt{X\log X}\,|\xi|^{-1/2}(1+w|\xi|)^{-4}.
 \tag{13}
\]

Here is the stronger estimate away from stationary normals. Take a fixed \(C_*\) larger than twice the constant in \(|f'+1|\le C/\log X\), and put

\[
 \theta_X=C_*/\log X,\qquad
 \mathcal C_X=\{\xi\ne0:|\xi_1-\xi_2|\le\theta_X|\xi|\}.
 \tag{14}
\]

For \(\xi\notin\mathcal C_X\), write \(\eta=\xi_1-\xi_2\). Then

\[
 |\xi_1+\xi_2 f'(x)|
 \ge |\eta|-|\xi_2|\,|f'(x)+1|
 \ge |\eta|/2.
\]

After scaling \(x=Xv\), the phase divided by \(X\eta\) has first derivative bounded away from zero and all fixed higher derivatives bounded, by (10) and \(|\eta|>C_*|\xi|/\log X\). Repeated integration by parts in \(v\) therefore proves, for every fixed integer \(J\ge1\),

\[
 |\widehat W(\xi)|
 \le C_J wX(1+X|\eta|)^{-J}
 \le C_J wX\bigl(1+cX|\xi|/\log X\bigr)^{-J}
 \quad (\xi\notin\mathcal C_X).
 \tag{15}
\]

The constants do not depend on the moving level, \(N\), or the member of the frozen class. Smooth compact support removes every integration-by-parts boundary term.

**Lemma 1, translated cone sum.** For \(0<w\le1\), \(0<\theta\le1\), and any \(u\in\mathbb R^2\), let \(d_u=\operatorname{dist}(u,\mathbb Z^2)>0\). For the cone \(\mathcal C(\theta)=\{\xi\ne0:|\xi_1-\xi_2|\le\theta|\xi|\}\),

\[
 \sum_{\substack{m\in\mathbb Z^2\\m-u\in\mathcal C(\theta)}}
 |m-u|^{-1/2}(1+w|m-u|)^{-4}
 \le C\{d_u^{-1/2}+w^{-1/2}+\theta w^{-3/2}\}.
 \tag{16}
\]

If \(u\in\mathbb Z^2\), omit \(m=u\) and the \(d_u\) term.

*Proof.* At most a fixed number of translated lattice points have \(|m-u|<1\); each nonzero distance is at least \(d_u\). In a dyadic annulus \(R\le|m-u|<2R\), \(R\ge1\), the cone intersection has area \(O(\theta R^2)\) and perimeter \(O(R)\). Disjoint unit squares centered at its lattice points lie in its distance-\(\sqrt2\) enlargement, whose area is \(O(1+R+\theta R^2)\). Thus there are at most that many points, uniformly in the translate. Multiplication by \(R^{-1/2}(1+wR)^{-4}\) and summation over dyadic \(R\) give \(O(w^{-1/2}+\theta w^{-3/2})\). This proves (16). \(\square\)

Combining (13), (15), and (16), with \(\theta_X=C_*w\), yields the decisive bound

\[
 \sum_{m\in\mathbb Z^2}|\widehat W(m-u)|
 \le Cw\sqrt{X\log X}\{d_u^{-1/2}+w^{-1/2}\}+O_A(X^{-A})
 \quad(d_u>0).
 \tag{17}
\]

The constant in \(O_A\) is uniform in \(u\). To verify that no frequencies have been omitted: use (16) on the cone; use (13) on the bounded number of noncone points of distance less than one; for every remaining noncone point use (15) and
\(\sum_{|m-u|\ge1}|m-u|^{-J}=O_J(1)\). Taking \(J\) large gives the displayed remainder. When \(u\) is integral, (17) holds with \(m=u\) omitted and with no \(d_u\) term. The omitted zero mode is kept separately below.

## 5. All-denominator arithmetic control

Set \(\tau=(\sigma-1)/2\), so \(\tau\ge1/2\), and

\[
 d_h=\operatorname{dist}(h\alpha,\mathbb Z^2)\quad(h\ge1).
\]

The following explicit consequence of (1) is useful:

\[
 d_h\ge\frac\kappa2 h^{-\tau}.
 \tag{18}
\]

To prove it, let \(p\in\mathbb Z^2\) be a nearest vector in the sup norm, put \(s=\lfloor\sqrt h\rfloor\), and reduce \(k\cdot p\) modulo \(h\) for the \((s+1)^2>h\) integer pairs \(k\in\{0,\ldots,s\}^2\). Two have the same residue. Their nonzero difference has \(\|k\|_\infty\le s\le\sqrt h\) and \(k\cdot p/h\in\mathbb Z\). Therefore

\[
 \kappa s^{-\sigma}
 \le \|k\cdot\alpha\|
 \le 2s\|h\alpha-p\|_\infty/h,
\]

which implies (18), including \(h=1\). Euclidean distance is at least sup distance.

If two distinct indices \(h,h'\le H\) have \(d_h,d_{h'}\le z\), then (18) at \(|h-h'|\), together with the triangle inequality on the torus, gives

\[
 |h-h'|\ge(\kappa/(4z))^{1/\tau}.
\]

Thus at most \(1+H(4z/\kappa)^{1/\tau}\) indices have \(d_h\le z\), and none has \(d_h<(\kappa/2)H^{-\tau}\). Summation in dyadic distance intervals proves

\[
 \sum_{1\le h\le H}d_h^{-1/2}\le C
 \begin{cases}
 H,&\tau<2,\\
 H\log(2H),&\tau=2,\\
 H^{\tau/2},&\tau>2.
 \end{cases}
 \tag{19}
\]

The boundary \(\tau=2\) is explicitly retained. All constants in (18)--(19) are uniform in the original frozen class. No critical bad-approximability assertion for the radical pair is used.

## 6. The exact angular count

Take a fixed smooth nonnegative nonzero function \(\varphi\in C_c^\infty((-1,1))\), with \(\varphi\le1\), and periodize \(\varphi(t/r)\) to obtain \(G_r(t)\). For large \(N\), \(r<1/4\), so \(0\le G_r\le1\), its support modulo one lies in \(\|t\|<r\), and

\[
 \widehat G_r(0)=c_Gr>0,\qquad
 |\widehat G_r(h)|\le C_Jr(1+r|h|)^{-J}.
 \tag{20}
\]

Poisson summation of (11), followed by the Fourier series of \(G_r\), gives

\[
 \mathcal N=
 \sum_{k\in\mathbb Z^2}W(k)G_r((k-a)\cdot\alpha)
 =\sum_{h\in\mathbb Z}\widehat G_r(h)e(-ha\cdot\alpha)
    \sum_{m\in\mathbb Z^2}\widehat W(m-h\alpha).
 \tag{21}
\]

The \(h=0,m=0\) term is \(c_Wc_GrX/\log X\). Every other term is controlled in absolute value by (17)--(20). The contribution of \(w^{-1/2}\) in (17), including the nonzero \(h=0\) frequencies, is

\[
 O\bigl(w\sqrt{X\log X}\,w^{-1/2}\bigr)=O(\sqrt X),
 \tag{22}
\]

because \(\sum_h|\widehat G_r(h)|=O(1)\). For the small-divisor term, sum (19) up to \(\lceil1/r\rceil\) and on successive dyadic blocks, using a fixed \(J>\tau/2+4\) in (20). It is bounded by

\[
 C\sqrt{X/\log X}\,A_\tau(r),\qquad
 A_\tau(r)=\begin{cases}
 1,&\tau<2,\\
 \log(2/r),&\tau=2,\\
 r^{1-\tau/2},&\tau>2.
 \end{cases}
 \tag{23}
\]

These bounds also justify absolute convergence in (21); alternatively first use finite Fourier sums and then take the limit with (17)--(20). In particular,

\[
 \left|\mathcal N-c_Wc_G\frac{rX}{\log X}\right|
 \le C\left(\sqrt X+\sqrt{X/\log X}\,A_\tau(r)\right)+O_A(X^{-A}).
 \tag{24}
\]

## 7. Balance, all integers, and the true physical conclusion

Choose a sufficiently large constant \(B>0\), depending only on the fixed class and the three fixed bumps, and set

\[
 r=\begin{cases}
 B(\log X)X^{-1/2},&\tau<2,\\
 B(\log X)^{3/2}X^{-1/2},&\tau=2,\\
 B(\log X/X)^{1/\tau},&\tau>2.
 \end{cases}
 \tag{25}
\]

For \(\tau<2\), the main term in (24) is a positive constant times \(B\sqrt X\), whereas the error is \(O(\sqrt X)\). For \(\tau=2\), the main term is a positive constant times \(B\sqrt{X\log X}\), and \(\log(2/r)=O(\log X)\) makes the error \(O(\sqrt{X\log X})\). For \(\tau>2\), the ratio of the second error in (24) to the main term is at most \(CB^{-\tau/2}\); the ratio of \(\sqrt X\) to the main term tends to zero because \(1-1/\tau>1/2\). Choose \(B\) accordingly and then a common threshold. Consequently

\[
 \mathcal N\ge c\frac{rX}{\log X}
 \tag{26}
\]

for **every** sufficiently large integer \(N\), uniformly over the frozen class. No choice of a favorable label count or change of a frequency is made.

Since both weights in (21) are at most one, (26) supplies at least that many distinct integer indices satisfying (6). Each has \(\|k\|_\infty\asymp X\), \(t_k\le2\pi r\), and \(Np_kt_k^2=O(1)\). Because every choice (25) decays polynomially up to logarithms, the \(X^{-\gamma}\) condition in (4) holds with some fixed \(\gamma>0\). Equation (5) now gives

\[
 Y_N\ge c\frac{rX}{\log X}\,r^{-2}
 =c\frac{X}{r\log X}.
 \tag{27}
\]

Substituting (25) proves (2).

## 8. Precise gain and remaining gap

| Original domain | Accepted lower bound | New bound (2) | Not established |
|---|---|---|---|
| Every frozen class, \(2\le\sigma<5\) | \(X^{3/2}/(\log X)^3\) | \(X^{3/2}/(\log X)^2\) | The sharp all-integer lower envelope |
| Every frozen class, \(\sigma=5\) | \(X^{3/2}/(\log X)^3\) | \(X^{3/2}/(\log X)^{5/2}\) | Removal of the critical arithmetic harmonic loss |
| Every frozen class, \(\sigma>5\) | \(X^{1+2/(\sigma-1)}/(\log X)^3\) | \(X^{1+2/(\sigma-1)}/(\log X)^{1+2/(\sigma-1)}\) | Optimality in the same class |
| Original fixed radical orbit | \(X^{3/2}/(\log X)^3\) | \(X^{3/2}/(\log X)^2\) | Whether the lower logarithmic exponent is \(3/2\), \(2\), or strictly between; a matching envelope; the critical upper constant |

The radical critical upper bound remains equivalent to a positive uniform dual constant for \((\sqrt2,\sqrt3)\); no part of this proof decides its sign. The improved count still takes absolute values of the stationary Poisson contributions in (21). To reach a bound \(Y_N\ge X^{2-o(1)}\) by this route, one needs a shrinking-angle count at \(r=X^{-1+o(1)}\) for these actual moving mass levels, beyond (24). This is an exact missing estimate of this route, not a claimed necessary condition for the original valley problem.

The proof of (2) is infinite and analytic. A finite-height scan or a numerical count is neither used nor offered as evidence for its all-integer quantifier. Mathematical acceptance and any ledger action require the prescribed two independent nonauthor reviews of these exact bytes and dependencies.
