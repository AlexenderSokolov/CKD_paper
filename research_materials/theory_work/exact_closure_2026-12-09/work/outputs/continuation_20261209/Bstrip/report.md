# Bstrip v1 · Equation review of the truncated second average

**Scoped verdict: PASS.** The original statement of @prism, line 7, and both proof sections, lines 9–30 of `outputs/theory/B3_mixed_metric_truncated_second_average.md`, hold on the stated fixed-system domain. The exponent in the physical convergence theorem is a strict *sufficient* arithmetic condition. This is a nonauthor review of the existing version. The earlier outer-arc argument permits a smaller positive endpoint exponent, as explicitly detailed in the previous adversarial review. Keeping its earlier numerical exponent $1/4$ would require a larger strip.

**Question and evidence.** B3.6, frozen question digest `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`. This supplies a positive subdomain of B3.3-universal and the associated sufficiency rows of B3.3-paths. Reviewer `/root/research_bstrip` took no part in writing the source manuscript. The companion `equation_review_v1.json` binds the original proof, every reviewed mathematical dependency, this note and the scope of acceptance. The previous two reviews bind the narrower theorem only.

## 1. Exact statement and physical residual

Fix a real finite-dimensional conservative AR(2) system, its initial state and its actual $G\succ0$ on the adjacent pair $z_t=(x_t,x_{t-1})$. The active orbit is compact and finite-frequency. Write $H$ for its actual phase closure, $m$ for Haar probability, $\alpha$ for the rotation step and $\theta_t=(t-1)\alpha$ after including the initial phase in the sampling map. Define $w=G^{1/2}z$, $\Phi=\bigoplus_{n\ge0}w^{\otimes n}/\sqrt{n!}$, $\xi=\|\Phi\|^{-1}$, $f=\xi\Phi$ and $P_\theta=f_\theta f_\theta^*$. The label is $y_t=[A_1\ A_2]z_t=x_{t+1}$. The source kernel is $k(\theta,\varphi)=\xi_\varphi^2 e^{w_\theta^\top w_\varphi}$, with $d(\theta)=\int k(\theta,\varphi)dm(\varphi)$. In particular $d>0$ and $Z_t=\sum_{j=1}^t k(\theta_t,\theta_j)\asymp t$. Matched row uses $Q_{tj}=\mathbf1_{j\le t}k(\theta_t,\theta_j)$, $A_{tj}=Q_{tj}/Z_t$, $U=I-A$, and $r^{(0)}=y$, $r^{(\ell+1)}=Ur^{(\ell)}+\operatorname{diag}(A)y$. There are $T-1$ revealed labels and $L$ computational layers. The physical residual is the original-unit vector at slot $T$.

With quotient-dual length equal to the shortest ambient $\ell^1$ representative, put $D(k)=\max(\{1\}\cup\{|1-\chi_u(\alpha)|^{-1}:0<|u|\le k\})$ and $\gamma=\limsup k^{-1}\log D(k)$. Let $b>0$ be a common available Fourier exponent in the exact sense of the exponential-divisor manuscript: at each smaller width, actual normalized kernel multipliers, $d^{-1}$, normalized features and $J=P_\theta/d,\ J_2=P_\theta/d^2$ have finite exponentially weighted absolute coefficient sums, uniformly in any real query variable as used below. Real operator tensors extend bilinearly to complex phases. **If $\gamma<b$, then for every sequence of integers $T_j,L_j\to\infty$, $\|r_{T_j}^{(L_j)}\|_2\to0$.** Constants are fixed with the system, the analytic norms and margins. Finite components and resonances are included after character merging. The trivial closure has $D=1$. Zero physical output gives zero residual by the recursion. Coordinate estimates suffice in the fixed physical output dimension.

## 2. Strip accounting and the short second solve (lines 11–20)

Write $W_\sigma$ for the Wiener norm $\sum e^{\sigma|u|}\|\widehat F(u)\|$. Quotient length is subadditive. This gives submultiplicativity with the displayed operator order, while translation is isometric. The rotation generates $H$ densely. Thus nontrivial characters have nonzero denominators and distinct quotient characters have distinct rotation values. Choose fixed $\gamma<g<b'<b$. The limsup and a finite initial ball give $|1-\chi_u(\alpha)|^{-1}\le C_g e^{g|u|}$. Set $\Delta=b'-g>0$, and, for the common residual strip used in other estimates, $\rho=\Delta/8$. The first exact zero-mean primitive $A_+-A=J-S$, $S=\int J=P^*P$, belongs to $W_\Delta$. Here the evaluation operator is $Px=d^{-1}\langle\Phi,x\rangle$ into $L^2(d\xi^2dm)$, with inner product linear in the second argument. This also makes $S$ a compact positive contraction. $D_2=-JA_++J_2+AS$ belongs to $W_\Delta$. In particular, after the Haar mean $H_2=\int D_2$ is removed, its zero character vanishes.

For $0<b_1<\Delta$, choose $a>0$ with $ag<1/4$. On $0<h<\kappa_0<1$, put $m_h=\lfloor a\log(1/h)\rfloor$, $q=\bar p/T$ and $h=|q|$. Solve for the Fourier coefficients of $C_h$ by dividing those of $H_2-D_2$ by $\chi_u(\alpha)-1$ on $0<|u|\le m_h$ and setting all others to zero. The real-phase sup norm of $C_h$ is at most $C e^{g m_h}\|D_2-H_2\|_{W_0}$. The residual is the omitted tail and has sup norm at most $e^{-b_1m_h}\|D_2-H_2\|_{W_{b_1}}$. This costs a real-phase, cutoff-dependent norm only. The contour will take estimates pointwise at $p$ after deformation of the original analytic integrand. It therefore never needs holomorphic dependence of this cutoff on $p$.

The frozen step is $B=I-qP_\theta/(d+q)=I-qJ+q^2J_2+O(h^3)$, uniformly because $d$ is bounded away from zero. Put $X=I+qA+q^2 C_h$, $K=I-qS+q^2H_2$. The first-order coefficients of $BX_+$ and $XK$ are $A_+-J$ and $A-S$. The difference at second order is $C_{h,+}-C_h+D_2-H_2$. The higher terms are bounded by $C h^3(1+\|C_h\|_\infty)$, since the expansion of $B$ has uniformly bounded cubic remainder and $X_+$ is uniformly bounded. Indeed $h^2 e^{g m_h}\le h^{2-ag}=O(h)$, so $X^{\pm1}=I+O(h)$ after fixing a small $\kappa_0$. With $e^{-b_1m_h}\le e^{b_1}h^{ab_1}$, the conjugacy defect is
$$
 \|BX_+-XK\|\le C h^{2+\zeta},\qquad
 \zeta=\min(ab_1,1-ag)\in(0,1).
$$
This calculation uses no global bounded second primitive at width $b'-2g$.

## 3. Haar energy, terminal feature and the moving window (lines 24–30)

On the transition arc $D=\max(T,L)\le K_*T\log T$, $R=|p|\in[T^{9/10},\kappa T]$, with $\kappa\le\kappa_0$. The circle relation $2\Re p+1=(2/D+1/D^2)R^2$ gives $\Re q\ge0$ uniformly for large $T$. The identity
$$
 B^*B=I-\omega P_\theta,\qquad
 \omega=(h^2+2d\Re q)/|d+q|^2\ge c h^2
$$
is an operator identity on real phases of the physical orbit. For $M=\int X^*X\,dm=I+O(h)$, squaring the conjugacy multiplies its defect by uniformly bounded norms. In the negative term, first lower bound $\omega$ by $ch^2$, and only then replace $X_+^*P_\theta X_+$ by $P_\theta+O(h)$. This order retains an $O(h^3)$ cost when $\Re q$ is of order $h$. Haar translation identifies the positive term with $M$, and $\int P_\theta\,dm\succeq(\inf d)S$. Hence
$$
 K^*MK\preceq M-ch^2 S+C h^{2+\zeta} I .
$$
In particular $\|K^n\|_M\le\exp(Cnh^{2+\zeta})$.

Fix $0<s\le\min(1/16,\zeta/4)$, $\delta=h^s$. Even when the ambient Fock space is infinite, a spectral gap point $t_0\in[\delta,2\delta]$ with separation $c\delta^2$ from $\sigma(S)$ exists. Fock degree $n=\lceil C\log(1/\delta)\rceil$ has rank $O((1+n)^{d_w})$ through degree $n$, where $d_w$ is the fixed whitened dimension, and the evaluation-map error beyond degree $n$ is $O(\exp[-\tfrac12n\log n+O(n)])$. The min–max bound excludes all but $O((1+n)^{d_w})$ eigenvalues above $\delta/2$. Avoiding the finitely many points and the endpoints leaves a gap of size at least $c\delta/(1+n)^{d_w}\ge c'\delta^2$. The same estimate handles finite rank. For $E=\mathbf1_{(t_0,1]}(S)$, any unit $x\in\mathrm{ran}(I-E)$ has $\|Px\|_2\lesssim\sqrt\delta$. Truncate the Fourier series of $dPx$ at $C\log(1/\delta)$: the Fock factorial tail is $O(\delta)$ and the finite box contains $O((1+\log(1/\delta))^m)$ quotient characters. Parseval, Cauchy–Schwarz, and bounded $\xi,d$ give $\|(I-E)f_\theta\|\lesssim\delta^{1/4}$ uniformly.

The high-spectrum Riesz projection $E'$ of $S-qH_2=(I-K)/q$ differs from $E$ by $O(h\delta^{-4})$. Use the rectangle with left edge $\Re z=t_0$, right edge $2$, and horizontal edges $\Im z=\pm1$. Its length is bounded and the two resolvents have norm $O(\delta^{-2})$ by the spectral theorem and a Neumann series because $h\ll\delta^2$. Consequently $E'$ commutes with $K$. For $x\in\mathrm{ran}(E')$, $\langle x,Sx\rangle\ge t_0(1-\|E'-E\|^2)\|x\|^2\gtrsim\delta\|x\|^2$. In the energy inequality $h^\zeta=o(\delta)$, so the high sector decays as $\exp(-cnh^2\delta)$. The low terminal vector $(I-E')X_{\theta_T}^{-1}f_T$ has norm $O(\delta^{1/4}+h\delta^{-4}+h)=O(h^{s/4})$, since $1-4s\ge s/4$. Uniform comparison of $M$ with $I$ costs only a bounded constant.

Take $N=\lceil C_0 h^{-2-s}\log(1/h)\rceil$. This $N$ counts auxiliary comparison steps, distinct from the $T-1$ revealed labels. With $C_0$ sufficiently large the high contribution at $N$ is $O(h^{s/4})$. All $K^j$ for $j\le N$ are uniformly bounded, and $Nh^{2+\zeta}\lesssim h^{\zeta-s}\log(1/h)+h^{2+\zeta}=O(h^{s/4})$, since $\zeta-s>s/4$.

The actual adjoint step is $B_t(p)^*=I-\bar p P_{\theta_t}/(Z_t+\bar p)$. The fixed-kernel geometric sum gives $Z_t=td(\theta_t)+O(1)$ with a single inverse divisor. For $T-N\le t<T$ both real denominators' complex shifts have modulus at least $cT$, and
$$
 \left|\frac{\bar p}{Z_t+\bar p}-\frac{\bar p}{T d(\theta_t)+\bar p}\right|
 \le C h(N+1)/T.
$$
Here $N\le CT^{(2+s)/10}\log T<T/2$ for large $T$. Conjugate each true step by $X_{\theta_t}^{-1},X_{\theta_{t+1}}$. Consecutive products telescope in these factors, so any such subproduct has bounded norm because the actual $B_t(p)^*$ are contractions. Comparison with $K^N$ by telescoping costs $O(Nh^{2+\zeta}+hN(N+1)/T)$ without an iterated multiplicative constant. Uniformly over $T^{-1/10}\le h\le\kappa_0$,
$$
 \frac{hN(N+1)}{Th^{s/4}}\lesssim
 T^{-1+(3+9s/4)/10}(1+\log T)^2,qquad
 \frac{N}{Th^{s/4}}\lesssim
 T^{-1+(2+5s/4)/10}(1+\log T).
$$
Both powers of $T$ have negative exponents, including the allowed equality for $s$. Thus $\|v_{T-N}\|\lesssim h^{s/4}$ for $v_T=f_T,\ v_t=B_t(p)^*v_{t+1}$. Contraction bounds every earlier vector by this number, while the last $N$ vectors have norm at most one. For the fixed physical source vector $a_*$,
$$
 T^{-1}\left|\sum_{t<T}\langle v_t,a_*\rangle\right|\le C h^{s/4}.
$$

## 4. Remaining arithmetic interfaces (line 30)

In the balanced scalar space let $a_*\perp\ker S$ be the minimum-norm representative $Pa_*=y$. Integrating the Fock creation vector $C_\ell\Phi_\varphi$ against $\xi_\varphi^2dm$ gives a representative of $y=\ell\cdot w$, since pairing that vector with $\Phi_\theta$ gives $y(\theta)e^{w_\theta^\top w_\varphi}$. Bounded $w$ gives an integrable Fock norm. Take $a(p)=(I+pS)^{-1}a_*$, $F_p=Pa(p)$, $V_p=Sa(p)$. For $\Re p\ge-1/2$, $|1+p\lambda|\gtrsim1+R\lambda$ on $[0,1]$. Spectral dominated convergence gives $\sqrt R\|F_p\|_2\to0$, $pV_p\to a_*$ uniformly over complex directions, and $\|a(p)\|\le2\|a_*\|$.

* **Row sums, fixed readouts and low-arc window.** For a centered fixed function in $W_{b'}$, each finite geometric sum costs at most $2C_ge^{g|u|}$ per coefficient. There is width $\Delta$ left. Apply this to $k(\theta,\cdot)$, $\xi^2\Phi$, $\xi^2\Phi$ times a fixed trigonometric polynomial, and $J-S$. This controls all actual row discrepancies, fixed polynomial readouts and the low-arc sliding averages of $J$. The critical-weight proof uses precisely the bounded row discrepancy and bounded primitive of $J-S$. Its integrations by parts need no further arithmetic.
* **Moving physical forcing.** $d F_p=\langle\Phi,a(p)\rangle$. If the fixed state has maximal Fourier length $d_0\ge1$, Fock degree $j$ is supported in $|u|\le jd_0$ and has $W_{b'}$ norm at most $C_{b'}^j\|a(p)\|/\sqrt{j!}$. Consequently the tail outside $|u|\le k$ has $W_{b'}$ norm $O(e^{-c k\log(k+2)})$. This tail belongs to the numerator $dF_p$. The actual multiplier $k(\theta,\cdot)/d(\cdot)$ is kept separately. In the shifted box $v+\{|u|\le k\}$, distinct rotation values and all nontrivial rotation values versus 1 are separated by $c e^{-g(2k+|v|)}$. Ordering circular distances to 1 gives an inverse-square sum $O(e^{2g(2k+|v|)})$, as the $j$-th distance is at least $c j e^{-g(2k+|v|)}$. Cauchy–Schwarz, then summing multiplier coefficients with $e^{g|v|}$, gives $B(p):=\sup|b_p|\le C e^{2g k}\|F_p\|_2+C e^{-c k\log(k+2)}$ for the true centered forcing numerator. The separate row-average contribution costs $C\|F_p\|_2$. The factor 2 in $2gk$ concerns a growing *finite* cutoff, paid by $k=C_1\log R/\log\log R$ and $e^{2gk}=R^{o(1)}$. No width $2g$ of the multiplier is required. With $C_1$ large, $B(p)=O((1+R)^{-19/40})$.
* **Prefix endpoints and direct term.** Write $F^{\rm end}_p=\xi^2\Phi F_p=J a(p)$. Each coefficient satisfies both $\|\widehat F^{\rm end}_p(u)\|\le C(1+R)^{-1/2}$ by Cauchy–Schwarz on real phases, and $\|\widehat F^{\rm end}_p(u)\|\le C e^{-b'|u|}$ by $J\in W_{b'}$. In the outer arc a positive endpoint power is needed to sum up to a possibly growing number of shells. Choose $\vartheta=\Delta/(4b')$. Geometric interpolation, followed by one inverse divisor, gives a residual $W_\rho$ norm at most
$$
 C(1+R)^{-\vartheta/2}
 \sum_{u\ne0} e^{-[(1-\vartheta)b'-g-\rho]|u|}.
$$
The exponential margin is $5\Delta/8>0$ and the quotient balls grow polynomially. Thus $q_t^p=\sum_{j\le t}(J(\theta_j)a(p)-V_p)=O((1+R)^{-\vartheta/2})$ uniformly in $t$. The direct endpoint term adds $O(R^{-1})$, since $\mathcal A F_p=P V_p$ has sup norm $O(R^{-1})$ and the fixed row sum is bounded. This is the unequal interpolation already present in the earlier adversarial audit. The equal-weight $R^{-1/4}$ in the previous equation audit is just one admissible choice in its narrower domain.
* **Actual sampling.** Take $k=\lceil C_2\log T/\log\log T\rceil$ at large $T$, with $C_2$ fixed large enough for the $dF_p$ sup tail to be $O(T^{-2})$. In an $n$-slot actual consecutive history the finite Fourier Gram has diagonal $n$, off-diagonal at most $2D(2k)$, and error in operator norm $E_T\le C(1+k)^mD(2k)=T^{o(1)}$ by Schur. Therefore the sampled squared mass of $F_p$ is bounded by $C(n+E_T)\|F_p\|_2^2+CnT^{-4}$, and its endpoint value by $C(1+k)^{m/2}\|F_p\|_2+CT^{-2}$. Only histories of length comparable to $T$ must absorb $E_T$. The short terminal comparison window above uses the exact products. No smooth localization of a Fourier cutoff enters this argument.


## 5. From the actual contour to the full depth range (line 30)

For each scalar output, the normalized resolvent is the finite causal solve $U_T(p)=[(I+p\widetilde A)^{-1}\Xi g_p]_T$, where $\Xi=\operatorname{diag}(\xi_t)$, $\widetilde A=\Xi A\Xi^{-1}$ and $g_p$ is the difference between sampling $\mathcal A F_p$ and applying $A$ to the sampled $F_p$. The coefficient of the finite-versus-Haar discrepancy equals $(2\pi i)^{-1}\int w(p)^{-L} U_T(p)\,dp$, $w=p/(1+p)$. Its finite poles at $-Z_t$ are outside $\Re p\ge-1/2$, and the ideal resolvent is holomorphic there. For fixed $T,L$ the large closure arc integral vanishes, since $U_T(p)=O_T(R^{-1}B(p))$. At the original boundary, $F_p$ also has the requisite positive pointwise decay by the same factorial Fourier cutoff, so the integrable boundary coefficient is recovered by radial limits. The contour keeps the low straight segment, the two horizontal connectors and the long arc with $|w|=D/(D+1)$, $D=\max(T,L)$. All coefficient weights there are bounded by $e$.

| Contour region | Verified bound and its source |
| --- | --- |
| Low straight segment, $\vert \Im p\vert \le V=K_0\sqrt T$ | The existing sliding-window product bound and causal forcing estimate give an absolute integral $O(T^{-19/80})$ with $B(p)\lesssim(1+R)^{-19/40}$; it uses the bounded primitive of $J-S$. |
| Horizontal connectors | Length $O((1+V^2)/D)$, $D\ge T$, $\vert U_T\vert \lesssim T^{-1/2}B(p)$ and $R\asymp V$ give $o(1)$. |
| Long arc, $V\le R\le R_0=T^{9/10}$ | $\vert U_T\vert \lesssim T^{-1/2}B(p)$ by the physical energy inequality. Arc length in each radius-doubling shell is $O(R)$, uniformly in $D$. The sum is $O(T^{-1/2}R_0^{21/40})=O(T^{-11/400})$. |
| Transition, $R_0\le R\le\kappa T$ | The ordered cancellation below and Section 3 give $C(R/T)^{s/4}$ per shell for the only main term. Geometric summation gives $C\kappa^{s/4}$, with the constant independent of $\kappa\le\kappa_0$. All other contributions vanish in the large-$T$ limit. |
| Outer arc, $\kappa T\le R\le D$, fixed $\kappa>0$ | The actual denominator satisfies $\vert Z_T+p\vert \gtrsim T+R$. Each outer-shell contribution tends to zero with a geometrically summable weight, as detailed below. |

For the transition, write $\Delta v_t=v_{t+1}-v_t$ and $e_t=Z_t/d(\theta_t)-t=O(1)$. The second-variable-linear convention gives $\langle v_t,P_t a\rangle=(Z_t/p)\langle\Delta v_t,a\rangle$. With $a=a(p)$, one summation by parts in the same physical slots combines the same-slot and Haar terms of the readout:
$$
 \sum_{t<T}\xi_t F_p(\theta_t)\langle v_t,f_t\rangle-\sum_{t<T}\langle v_t,V_p\rangle
 =\frac{(T-1)\langle f_T,a\rangle-\sum_{t<T}\langle v_t,a_*\rangle
 +\sum_{t<T}e_t\langle\Delta v_t,a\rangle}{p}.
$$
Indeed $a+pV_p=a_*$ and $v_T=f_T$. Squared actual projection dissipation gives $\sum\|\Delta v_t\|\lesssim\sqrt T$, since $R^2\ge 2\max Z_t$. With terminal denominator $\gtrsim T$ and shell length $O(R)$, the second numerator term is controlled by Section 3. The terminal point costs $C(1+k)^{m/2}/\sqrt R+CT^{-2}$ per shell. Both the $e_t$ error and the row-average term cost $O(T^{-1/2})$ per shell. The prefix and direct endpoints cost $C(R/T)(R^{-\vartheta/2}+R^{-1})$. All these errors sum to $o(1)$ over $O(1+\log T)$ shells with $R\ge T^{9/10}$.

For the outer arc, let $\eta(v)=\sup_{\Re p\ge-1/2,\,R\ge v}\sqrt R\,\|F_p\|_2\to0$. Projection dissipation with the updated $v_t$ gives a bound $CT/R$ times the square root of the sampled mass of $F_p$ for the same-slot term. Hence that numerator contributes $C(T/R)^{3/2}\eta(\kappa T)+C(T/R)T^{-3/2}$. For any fixed trigonometric polynomial $h_0$, the Haar term in the numerator has bound
$$
 \frac T R\big(\|pV_p-a_*\|+\|a_*-P^*h_0\|\big)
   + C_{h_0,\kappa}\frac{\sqrt T}{R}.
$$
This follows by discrete summation by parts of the bounded primitive for $\xi^2\Phi h_0-P^*h_0$, the $O(\sqrt T)$ variation of $v_t$, and the same-slot bound applied to the bounded function $h_0$. Trigonometric polynomials are dense in the balanced space and $a_*\in\overline{\operatorname{ran}P^*}$. The remaining row-average and endpoint bounds are $C\sqrt T/R$ and $C(R^{-\vartheta/2}+R^{-1})$. Division by the actual denominator and multiplication by shell length cost $O(R/(R+T))\le C$. Each displayed power decays with the shell radius. Fixing $h_0,\kappa$, sending $T$ to infinity and then approximating $a_*$ proves vanishing of the whole outer contribution. Sending $\kappa\downarrow0$ handles the transition. These bounds hold uniformly in all $0\le L\le K_*T\log T$.

To recover the physical error, $Qr^*=y$ and
$$
 r^{(L)}=r^*+U^L y-U^Lr^* .
$$
The physical source projection identity gives $\sum_t\xi_t^2\|r_t^*\|^2\le\|W_g\|_{\mathrm{HS}}^2$, hence $r_T^*\to0$ on the compact orbit. The critical-weight bound holds with the single-divisor primitives from Section 4 and yields $\sup_L\|[U^Lr^*]_T\|\to0$. Indeed $(I-U)r^*=\operatorname{diag}(A)y$, so the displayed decomposition retains the original diagonal drive. The ideal contribution $P(I-S)^L a_*$ tends to zero uniformly in phase, since $(I-S)^L a_*\to0$ in Fock norm by $a_*\perp\ker S$ and $P$ is bounded into the phase sup norm. Normalized-to-physical conversion multiplies by $\xi_T^{-1}\le\exp(\sup_\theta\|w_\theta\|^2/2)$. For $L\ge K_*T\log T$, the actual finite-prefix estimate (5) in the long-depth manuscript bounds the full solve error by $C T^{C_0+1/2}\exp[-L/(4Tq_{\max})]$. Choose one fixed $K_*>4q_{\max}(C_0+1/2)$ and use the same value on both sides of the join. This covers paths that cross the join infinitely many times.

## 6. Acceptance and remaining scope

The relaxed sufficient condition replaces $2\gamma<b$ by $\gamma<b$ in the fixed-system matched-row sufficiency theorem. It includes the former cutoff $2\gamma=b$ when $b>0$. Each prescribed logarithmic or positive-power growing depth in this domain is covered, including exponent one. The proof gives no matched physical lower rate, effective full-domain integer threshold or comparison for the source depth algorithm.

At $\gamma=b$ the inequalities $\gamma<g<b'<b$ have no solution. The first bounded primitive and the positive endpoint interpolation margin used here can then both fail to be **certified by these estimates**. This supplies no counterexample in the boundary or super-budget domain. The appropriate next independent action on the frozen candidate is its adversarial review. No parent question is closed by this receipt.
