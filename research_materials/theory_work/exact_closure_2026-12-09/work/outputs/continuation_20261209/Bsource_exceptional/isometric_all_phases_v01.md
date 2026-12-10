# Every prescribed physical phase for an isometric actual metric

Author: `/root/source_exceptional`. Frozen author version v01; submitted for two independent nonauthor reviews. This is a new source subtheorem for the original B3.3-paths, B3.4 and B3.6 contracts, not a closure of any parent. The worktree input is `4fbdd1612c167fb5c61ad5c8ab0eb047e6192c07`. The manifest binds the precise original contracts and accepted dependencies.

## 1. Statement, actual objects, and new coverage

Fix one real compact conservative finite-frequency AR(2), its physical output dimension, amplitudes, actual SPD metric G, and a nonzero orbit closure. Write

\[
 C=\begin{pmatrix}A_1&A_2\\I&0\end{pmatrix},\qquad
 z_t=C^{t-1}z_1,\qquad y_t=[A_1\ A_2]z_t.
\]

Let E be the real linear span of the closure. The additional hypothesis in this paper is that **the given actual metric**, restricted to E, obeys

\[
 \langle Cu,Cv\rangle_G=\langle u,v\rangle_G\quad(u,v\in E). \tag{1}
\]

No replacement of the actual G by a different conserving witness is made. Equivalently for the proof, the actual norm u(v)=z(v)^T Gz(v) is constant and the actual Gaussian kernel on the phase closure is translation invariant. Condition (1) is a sufficient, intrinsic way to establish both properties.

Use the compact abelian group X obtained by closing the powers of C|E; it has the form of a torus times a finite cyclic group, with a dense generating step omega. The orbit map z(v) and its true y(v)=[A_1 A_2]z(v) are finite trigonometric polynomials. Every starting phase v always means its genuine adjacent initial state z(v), with the same fixed system and actual G. Assume y is not identically zero. A zero-output orbit has identically zero original residual and is excluded from the divergence statement.

**Theorem 1.** Under these assumptions, for every fixed starting phase v, including every specified phase in every finite component, and every integer schedule satisfying

\[
 L=L_T\longrightarrow\infty,\qquad L/T\longrightarrow0,
 \qquad L/\log T\longrightarrow\infty,
\]

the original signed physical last-slot source residual satisfies

\[
 \boxed{\displaystyle
 \frac{\log\|r_{T,\mathrm{src}}^{(L_T)}(v)\|}
 {L_T\log(T/L_T)}\longrightarrow1.}                         \tag{2}
\]

In particular it tends to infinity at every late slot on every prescribed path max(1,floor(c T^beta)), for every fixed c>0 and 0<beta<1. There is **no** inverse-divisor or separation hypothesis. The same theorem includes pure finite closures; it does not require positive continuous dimension. Quantifiers are pointwise in the fixed starting phase, not uniform across phases varying with T.

There is also a system-dependent finite C_0>0, common to all fixed starting phases, such that (2) holds on all integer paths C_0 log T <= L=o(T). Thus all sufficiently large fixed positive logarithmic slopes are covered without arithmetic. C_0 is only a sufficient constant. This paper does not classify every smaller positive logarithmic slope.

The new ingredient is a finite-order entrance theorem for arbitrary physical sums of modes. The old `../Bnecessary/aperiodic_source_paths_v01.md` requires nonzero individual rotations in separate real output planes and specified block metrics; its complex coordinate cannot cancel its own leading entrance. Here arbitrary physical mode mixtures, scalar outputs, finite components, and actual isometries on E are allowed. The accepted `../Bsource_completion/generic_phase_all_powers_v01.md` allows general actual metrics but assumes subexponential inverse divisors and leaves a real analytic set of specified phases open. On the isometric subdomain this paper removes **both** restrictions. Sections 6 and 7 give actual physical cases not covered by the separated-plane hypothesis, including a whole component whose first entrance coefficient vanishes.

## 2. The arithmetic-free positive transfer inputs

Set w(v)=G^(1/2)z(v), u=||w(v)||^2 (constant),

\[
 k(d,v)=\exp(-\|w(d)-w(v)\|^2/2),\qquad
 h(v)=e^{-u/2}y(v).
\]

There is a fixed a>0 with a<=k<=1. Condition (1), continuity, and the closure of the powers of C give k(d+b,v+b)=k(d,v) for every b in X. For instance define the group as that matrix closure: its action is orthogonal in G on E. It is faithful on z_1 because a commuting group element fixing z_1 fixes every C^n z_1 and hence E. Thus no change of the physical orbit or its component count is implicit here.

For v_j=v+(j-1)omega and N=T-1, let

\[
 U_j(x)f(d)=f(d)+xk(d,v_j)f(v_j),\qquad
 A_N(x)=(U_N\cdots U_1 1)(v_T),\qquad
 B_N(v,x)=(U_N\cdots U_1 h)(v_T).
\]

The accepted subset expansion gives, for the original zero-initialized source algorithm and actual physical labels,

\[
 (-1)^L r_{T,\mathrm{src}}^{(L)}(v)
   =e^{u/2}[x^L]\frac{B_N(v,x)}{1+x}.                         \tag{3}
\]

The factor 1/(1+x) retains all actual lower powers and their signs. This is a statement about the residual itself, not a solver error or a changed label.

We use only the following arithmetic-free portions of the accepted transfer results: `generic_phase_all_powers_v01.md`, Section 1, and `all_powers_weak_metric_v01.md`, Sections 1 and 4. The arbitrary-kernel block argument in the former replaces the weak-metric contraction of the latter. Those portions depend on a<=k<=1 and common complex bounds for the analytic kernel, not on a cohomological inverse.

* In a fixed sector 0<|x|<x_0, |arg x|<eta, there is a normalized infinite-future functional lambda_v(x). For positive real x it is a probability, and on a smaller fixed sector its norm is uniformly bounded. Evaluations on bounded analytic tests are analytic in x. Uniformly on that sector,

\[
 \frac{B_N(v,x)}{A_N(x)}=R(v,x)+O(e^{-bN|x|}),\qquad
 R(v,x)=\lambda_v(x)h.                                      \tag{4}
\]

* The first backward step is exactly

\[
 (I-S)R=xD(v,x)(h-R),\quad
 (Sf)(v)=f(v+\omega),\quad
 D(v,x)=\lambda_{v+\omega}(x)k(\cdot,v).                     \tag{5}
\]

* For positive real x and the positive subset distribution of A_N(x), write K for the subset count. At the unique tilt x=x_{N,L} with E K=L, single-site toggle odds give x asymptotic-comparable to L/N when L/N->0. The log-activity variance V=Var K is comparable to Nx and hence L. On a fixed disk |z|<eta_1, log A_N(x e^z) has each fixed positive derivative bounded by a constant times 1+Nx. The full-circle bounds are

\[
 \frac{|A_N(xe^{it})|}{A_N(x)}\le e^{-cNx\sin^2(t/2)},\qquad
 \frac{\|B_N(v,xe^{it})\|}{A_N(x)}\le C e^{-cNx\sin^2(t/2)}. \tag{6}
\]

The accepted proof of (6) reveals separated guarding blocks and applies equally to every bounded signed first mark. It does not replace that mark by its absolute value in the coefficient identity (3). In this paper all real-phase estimates apply to finite components as well: the positive block argument uses only actual query and site values, while each component has the same finite analytic parametrization in its continuous coordinates. A purely finite closure needs no phase strip at all.

For clarity, the covariance needed below is also immediate from the finite products before taking their limit. Simultaneously translating every query and observation by b leaves every kernel edge unchanged. Therefore

\[
 \lambda_{v+b}(x)f=\lambda_v(x)\big(f(\cdot+b)\big),\qquad
 D(v+b,x)=D(v,x)=:D(x).                                    \tag{7}
\]

This is covariance on the full X, including translations between its components. In particular a<=D(x)<=1 for positive real x. On the fixed complex sector D is uniformly bounded. None of these assertions requires a rate of convergence of D(x) as x decreases to zero.

## 3. A finite rational entrance for every fixed initial phase

Expand the finite physical spectrum on X, merging identical characters:

\[
 h(v)=a_0+\sum_{\chi\in F}a_\chi\chi(v),\qquad
 \lambda_\chi=\chi(\omega)\ne1,\qquad M=|F|.                \tag{8}
\]

Here a_0 may be zero and F contains only nonzero vector coefficients. Characters in F have distinct temporal multipliers. Indeed a character equal to 1 at the dense generator is trivial on X, and the same observation applies to the quotient of two characters. Complex coefficients occur in conjugate pairs; the actual h is a real physical vector. If a_0=0 then M>=1 by the nonzero-output assumption.

Put s=xD(x). With D independent of v, equation (5) has the exact solution

\[
 R(v,x)=\mathcal R_v(s),\qquad
 \mathcal R_v(s)=a_0+
     \sum_{\chi\in F}\frac{s}{1+s-\lambda_\chi}
                        a_\chi\chi(v).                    \tag{9}
\]

For real x>0, uniqueness follows directly: a bounded homogeneous solution would obey f(v+omega)=(1+s)f(v) with s>0, hence vanishes by iteration. The displayed finite sum solves (5), proving (9). Analytic continuation in x extends the identity to a smaller fixed sector. Shrink x_0 so that |xD(x)| is smaller than one fourth of min_chi |1-lambda_chi|; this is a finite physical-frequency minimum, not a small-divisor assumption on all kernel characters.

The same formula follows by iterating (5) for an arbitrary bounded test f at real x:

\[
 \lambda_v(x)f=s\sum_{n\ge0}(1+s)^{-n-1}f(v+n\omega).       \tag{10}
\]

It consequently gives D(x)=s sum_{n>=1} k(n omega,0)(1+s)^(-n), or x sum_{n>=1} k(n omega,0)(1+s)^(-n)=1. These optional Abel identities do not supply, and the proof does not assume, a quantitative Abel convergence rate.

For every fixed v the vector rational function mathcal R_v is nontrivial. If a_0!=0 this is already witnessed by mathcal R_v(0)=a_0. If a_0=0, let delta_chi=1-lambda_chi and multiply by the common denominator:

\[
 \mathcal R_v(s)=\frac{sP_v(s)}{\prod_{\chi\in F}(s+\delta_\chi)},
 \qquad
 P_v(s)=\sum_{\chi\in F}a_\chi\chi(v)
                         \prod_{\psi\ne\chi}(s+\delta_\psi). \tag{11}
\]

The vector polynomial P_v has degree at most M-1. At s=-delta_chi it equals

\[
 a_\chi\chi(v)\prod_{\psi\ne\chi}(\delta_\psi-\delta_\chi)\ne0.
\]

Thus P_v cannot be the zero vector polynomial at any v, on any component. This proves finite nonvanishing without moving the specified phase. It also establishes the explicit bound

\[
 m(v):=\operatorname{ord}_{s=0}\mathcal R_v(s)=0
   \ \text{if }a_0\ne0;\qquad
 1\le m(v)\le M\ \text{if }a_0=0.                           \tag{12}
\]

Here the vector order is the minimum of the orders of its real physical coordinates. There is a nonzero real vector c_v such that

\[
 \mathcal R_v(s)=s^{m(v)}(c_v+O_v(s)).                       \tag{13}
\]

Since ax<=s<=x on the real axis, (13) gives ||R(v,x)|| comparable to x^{m(v)} as x decreases to zero. In the fixed complex sector it gives R(v,x)=O_v(|x|^{m(v)}). A fixed relative-activity disk and Cauchy's estimate therefore yield

\[
 \|\partial_{\log x}R(v,x)\|=O_v(|x|^{m(v)}).               \tag{14}
\]

This uses only the boundedness of D on that disk. In particular no expansion D(x)=D(0)+O(x), no differentiability at x=0, and no arithmetic estimate have entered. Possible slow Abel convergence of D does not degrade the finite-order lower bound or the relative derivative estimate.

## 4. Relative coefficient extraction, including all discarded arcs

Fix v from now on; m=m(v) is fixed. Choose the actual positive mean-L tilt x=x_{N,L}. Then x is comparable to L/N, V is comparable to L, and both tend to their required endpoints x->0 and V->infinity. On a fixed small arc |t|<=eta_2 the finite functional error in (4), divided by x^m, is bounded by C_v exp(-b_1 L)x^(-m). It tends to zero under L/log T->infinity. On the same arc (13)-(14) imply R(v,x e^{it})=O_v(x^m), and for each bounded real q,

\[
 R(v,x e^{iq/\sqrt V})=R(v,x)+O_v(x^m|q|/\sqrt V).           \tag{15}
\]

The log-activity cumulant bounds in Section 2 give the usual centered expansion

\[
 \frac{A_N(xe^{iq/\sqrt V})}{A_N(x)}e^{-iLq/\sqrt V}
    \longrightarrow e^{-q^2/2}.
\]

The first inequality in (6) gives an integrable Gaussian bound on this rescaled arc. Apply (15) coordinate by coordinate in the Cauchy integral for (3). The small-arc finite error has relative size at most C_v exp(-b_1 L)x^(-m), after Gaussian integration. Multiplying by (1+xe^{it})^(-1) changes the main scalar factor to (1+x)^(-1) and is uniformly harmless because x->0.

On the remaining arc eta_2<=|t|<=pi, use the **marked** bound in (6) directly. After division by the saddle scale A_N(x)x^(-L)x^m/sqrt V, its absolute contribution is at most

\[
 C_v\sqrt L\,x^{-m}e^{-b_2L}.                              \tag{16}
\]

Both b_1 and b_2 are fixed positive constants depending on the actual kernel and the chosen fixed arc. Under L/log T->infinity, (16) tends to zero since log(1/x)=O(log T). This verifies the nonprincipal-arc error relative to the first surviving physical coordinate even when m>1. No claim that an absolute exponentially small error is automatically relatively small has been used.

We have proved the vector additive asymptotic

\[
 (-1)^L r_{T,\mathrm{src}}^{(L)}(v)=
 e^{u/2}\frac{A_N(x)x^{-L}}{\sqrt{2\pi V}}
 \left(\frac{R(v,x)}{1+x}+o_v(x^m)\right).                  \tag{17}
\]

A coordinate with the minimum order in (12) makes (17) a relative nonzero asymptotic in that coordinate. The vector norm has the same relative asymptotic. This handles physical signs and cancellations before taking a norm.

The large-logarithmic-slope addendum follows from precisely the same estimates. Put gamma=min(b_1,b_2)>0 and m_* = M when a_0=0, m_*=0 otherwise. A choice C_0>(m_*+3)/gamma, increased if necessary for the fixed transfer domain, makes both discarded relative errors tend to zero whenever C_0 log T<=L=o(T). The factor x^(-m) is at most a fixed constant times (T/L)^{m_*}; sqrt L adds at most T^(1/2), which is absorbed by the displayed slack. The constants c_v in (13) affect the eventual starting time but not this common sufficient C_0. Floors on a fixed slope c>C_0 eventually satisfy the displayed lower bound. This establishes only the stated large-slope region.

## 5. Growth rate and its physical depth meaning

Every coefficient of A_N is a positive subset weight in [a^j,1] at degree j, so 1<=A_N(x)<=(1+x)^N. Since x is comparable to L/N, log A_N(x)=O(L). Equations (12)-(13), V comparable to L, and (17) give

\[
 \log\|r_{T,\mathrm{src}}^{(L)}(v)\|
  =L\log(N/L)+O_v(L+\log L+\log(N/L)).                      \tag{18}
\]

For completeness the all-phase elementary upper bound follows independently from (3): if L<=N/2 then

\[
 \|r_{T,\mathrm{src}}^{(L)}(v)\|
 \le e^{u/2}\|h\|_\infty\sum_{j=0}^L\binom Nj
 \le e^{u/2}\|h\|_\infty(L+1)\binom NL.                    \tag{19}
\]

Dividing (18) by L log(T/L) proves (2), and (19) confirms its matching upper logarithmic scale. In particular for each fixed physical tolerance epsilon>0 every schedule in Theorem 1 eventually fails that tolerance at its actual terminal slots. This is a necessary exclusion for those schedules. It is not a claim that all smaller depths fail, that finite-prefix residuals are monotone in L, or that the earliest successful tolerance depth has been determined. The already accepted source fixed-point tail and exact termination results retain their separate statements.

## 6. A connected specified scalar phase with second-order entrance

Let 0<alpha<pi, take x_t=cos(theta+(t-1)alpha), and choose

\[
 A_1=2\cos\alpha,\quad A_2=-1,\quad
 G=\gamma\begin{pmatrix}1&-\cos\alpha\\-\cos\alpha&1\end{pmatrix},
 \qquad\gamma>0.
\]

This is the actual G; it is positive definite and C^T G C=G. The genuine adjacent state has u=gamma sin^2 alpha. The original physical y_1=cos(theta+alpha). Formula (9) reads, for real s,

\[
 R(\theta,x)=e^{-u/2}
 \frac{s[(1+s)\cos(\theta+\alpha)-\cos\theta]}
 {(1+s)^2-2(1+s)\cos\alpha+1}.                             \tag{20}
\]

At the specified phase theta=-alpha/2,

\[
 R(-\alpha/2,x)=e^{-u/2}
 \frac{s^2\cos(\alpha/2)}{(1+s)^2-2(1+s)\cos\alpha+1}.       \tag{21}
\]

Its order is exactly two. For irrational alpha/(2pi) this has a connected positive-dimensional closure; any such irrational, with arbitrarily strong small divisors, is allowed. Under the arithmetic hypothesis of the earlier generic theorem this phase belongs to its first-order exceptional set, because the first coefficient is zero and the Gaussian Perron mean is zero. Formula (21) resolves that specified phase throughout Theorem 1's domain. It is a scalar physical output, outside the separate complex-output-plane assumption of the earlier convolution theorem.

## 7. A whole disconnected component with vanishing first coefficient

Identify a real two-dimensional physical output with the complex plane. Let rho=exp(i alpha), with alpha/(2pi) irrational, and let R_alpha be its real rotation matrix. Fix

\[
 A_1=0,\quad A_2=R_\alpha,\quad G=I_4,\quad
 x_0=v,\quad x_1=-v,\quad |v|=1.                            \tag{22}
\]

Then C^T C=I_4, and

\[
 x_{2n}=\rho^n v,\quad x_{2n+1}=-\rho^n v.
\]

The actual closure is two disjoint circles of adjacent states

\[
 z(\theta,0)=(-e^{i\theta},e^{i\theta}),\qquad
 z(\theta,1)=(\rho e^{i\theta},-e^{i\theta}).
\]

The step sends (theta,0) to (theta,1) and (theta,1) to (theta+alpha,0). These are skew coordinates for a torus times a two-element group, conjugate to the standard translation by (alpha/2,1). Both circles use the same actual system and G. They are disjoint because rho!=1. The norm is u=2, and the true marks are

\[
 h(\theta,0)=e^{-1}\rho e^{i\theta},\qquad
 h(\theta,1)=-e^{-1}\rho e^{i\theta}.
\]

Writing R(theta,j,x)=e^(-1)rho e^(i theta)F_j(s), the exact first-step equations give

\[
 (1+s)F_0-F_1=s,\qquad (1+s)F_1-\rho F_0=-s.
\]

Thus

\[
 F_0(s)=\frac{s^2}{(1+s)^2-\rho},\qquad
 F_1(s)=\frac{s(\rho-1-s)}{(1+s)^2-\rho}.                    \tag{23}
\]

Every phase of component 0 has entrance order exactly two; every phase of component 1 has order one. In particular nonvanishing of the first coefficient on one component cannot simply be propagated to the other. Formula (23), together with the finite-order proof, covers both. The two temporal frequencies rho^(1/2) and -rho^(1/2) coexist in the **same** physical plane, so this is not the previously accepted separated-output-plane family. No nearby good phase, changed actual metric, or changed physical readout has been used.

## 8. Dependency boundaries and the first remaining unproved statement

| Original scope | This v01 proves | Still outside this v01 |
|---|---|---|
| B3.3-paths, prescribed sublinear powers | Every c>0, 0<beta<1, every specified phase, arbitrary arithmetic, all finite components, under actual isometry (1); all-slot logarithmic growth rate 1 | General nonisometric actual G at specified exceptional phases; unrestricted small positive logarithmic slopes beyond accepted domains |
| B3.4, physical necessary depth | Every path covered by (2) eventually exceeds any fixed physical tolerance | Same-prefix earliest tolerance depth; classification of uncovered intermediate depths |
| B3.6, matched bounds | Exact logarithmic scale 1 with upper (19) and physical lower (17)-(18) on the same system and path | Exact lower-order envelopes or optimal tolerance depths; matched row conclusions |

For an arbitrary nonisometric actual G, the accepted first-step identity is still (5), but D(v,x) depends on phase and the finite rational solution (9) is unavailable. **The first unproved expression for extending this proof is**

\[
 \text{for every specified v, some finite m(v) and c(v)>0 satisfy}
 \quad \|R(v,x)\|\ge c(v)x^{m(v)}\quad\text{for all small }x>0. \tag{24}
\]

Even nontriviality for positive activity and sectorial analyticity do not by themselves prove (24): analyticity is only on a punctured sector, and an infinitely flat function at its endpoint is possible in that class. Likewise a nonzero coefficient somewhere on a disconnected closure does not prove nonvanishing on each component, as (23) explicitly demonstrates at first order. This packet does not use either invalid implication.

The exact check script verifies the physical recurrence, Gaussian gauge, subset identity (3), and the polynomial identities underlying (21),(23). It certifies finite algebra only. The infinite assertions are proved above and require independent mathematical review. No parent ledger or old evidence byte was changed.
