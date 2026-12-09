# Physical spectral certificate at depth 96

For the frozen cubic two-frequency AR(2) system and its mixed metric, the **first physical next-slot output** has positive Haar spectral mass in $(0,0.01990580)$. Its two-stage root rate satisfies **$q_*>0.98009420$**. The same certificate verifies the archived bounds $J_{96}(0.025)\le-1.779\cdot10^{-13}$ and $q_*>0.9795$.

| Rational threshold $x$ | True Haar $J_{96}(x)$, rounded outward | Lower bound on $\nu_y((0,x))$ |
|---|---:|---:|
| 0.02500000 | $[-1.951080,-1.950981]\,10^{-13}$ | $7.8039\cdot10^{-12}$ |
| 0.02050000 | $[-2.276626,-2.275682]\,10^{-14}$ | $1.1100\cdot10^{-12}$ |
| 0.01990580 | $[-9.495,-0.10990]\,10^{-18}$ | $5.5213\cdot10^{-18}$ |

Also $3.8298068\cdot10^{-11}<\|g_{96}\|^2<3.8298152\cdot10^{-11}$. The least multiple of $10^{-8}$ passing this implementation's affine upper enclosure is $0.01990580$. At the preceding lattice point its upper endpoint is nonnegative. This lattice criterion concerns a finite witness. The support edge itself, the full-vector rate, and preassigned joint-depth paths remain separate questions. B3.4 and B3.6 retain their parent status.

## Fixed system and physical reading

Set $\rho=\sqrt[3]{2}$, $\alpha=2\pi(\rho-1,\rho^2-1)$, $\theta_t=(t-1)\alpha$. The trajectory $x_{t,j}=\cos\theta_{t,j}$ solves $x_{t+1,j}=2\cos(\alpha_j)x_{t,j}-x_{t-1,j}$. In phase-plane coordinates $v=(\cos\theta_1,\sin\theta_1,\cos\theta_2,\sin\theta_2)$ the metric $M$ has diagonal blocks $2I$ and cross blocks $\operatorname{diag}(3/4,1/4)$. The coordinate map to adjacent states is invertible since both $\sin\alpha_j$ are nonzero. Pullback gives the specified actual $G$. The label is $y(\theta)=\cos(\theta_1+\alpha_1)$. Rational independence of $1,\rho,\rho^2$ gives the full two-torus as orbit closure.

Write $w=M^{1/2}v$, $E=w\cdot w=4+\cos(\theta_1-\theta_2)+\tfrac12\cos(\theta_1+\theta_2)$, $b=e^{-E}$. For Haar probability $m$ let
$$
k(t,s)=e^{w(t)\cdot w(s)},\qquad d(t)=\int k(t,s)b(s)\,dm(s),\qquad
Af(t)=d(t)^{-1}\int k(t,s)b(s)f(s)\,dm(s).
$$
The inner product uses the **unnormalized balance measure** $d\mu=bd\,dm$. The filtered state and moment are $g_j=(I-A)^jy$ and $J_j(x)=\langle g_j,(A-xI)g_j\rangle_\mu$. In the discrete counterparts use the same $n=192$ grid in each angle, with Haar weights $1/n^2$ at all $36864$ nodes. The computational kernel $H=e^{-11/2}k$ and divisor $D_n=e^{-11/2}d_n$ yield exactly the same normalized operator $A_n$. The discrete physical balance restores $e^{11/2}$, giving $d\mu_n=e^{11/2}bD_n\,dm_n$.

For fixed $L$, uniform row equidistribution for each continuous layer on this orbit, the $O(1/T)$ diagonal label injection, and the vanishing late-row weight of any fixed initial segment give the physical terminal-coordinate approximation $[r_T^{(L)}]_1-g_L(\theta_T)\to0$ by induction. Dense late visits give $M_L=\limsup_{T\to\infty}|[r_T^{(L)}]_1|=\|g_L\|_\infty$. See the frozen fixed-depth interface in `../../theory/B3_matchedrow_aperiodic.md`. In the Fock factorization below $y=Pa$, $A=PP^*$ and $S=P^*P$. The positive spectral measure of $a$ for $S$ gains a factor $s$ to give that of $y$ for $A$; this follows by the polar decomposition of $P$. Remove the component of $a$ in $\ker P$. The two positive lower supports then agree, and $\nu_y(\{0\})=0$. Since $d$ is bounded below and the features are bounded, $P$ maps the Fock space boundedly into continuous functions. Applying this to $g_L=P(I-S)^La$ gives the upper root-rate bound, whereas $\|g_L\|_2\le\sqrt{\mu(1)}\,\|g_L\|_\infty$ gives the lower bound. By the spectral theorem,
$$
\lim_{L\to\infty}M_L^{1/L}=1-\inf\operatorname{supp}\nu_y=q_*.
$$
Finally $J_{96}(x)=\int(1-s)^{192}(s-x)\,d\nu_y(s)$, since $0\le A\le I$. Its negative part has magnitude at most $x\nu_y((0,x))$. Each negative upper endpoint in the table gives the stated mass bound and a strict bound on $q_*$.

## Reproduction

From this directory run

```sh
python3 -B certify.py > recomputed.json
cmp certificate.json recomputed.json
```

The implementation uses Python's standard library, a little-endian host and a C++17 compiler supporting signed 128-bit integers. The grid and all loop lengths are fixed. Temporary binary states are discarded after verification. `certificate.json` records the 97 state suprema, the integer-grid output digest, the source digests and outward decimal results. All sign and threshold decisions use exact fractions. Archived binary64 readings enter only the separate historical comparison after the new enclosure is complete.

## Independent full-grid operator and rounding

**Inputs.** `proof_inputs.py` uses a $2^{-200}$ integer interval mesh with directed rounding. Machin's formula with consecutive alternating arctangent bounds encloses $\pi$. Integer bisection and cubing enclose $\rho$. For sine, cosine and exponential, a through-degree-90 Taylor polynomial encloses each intermediate operation. On the asserted real domains $|z|\le7$ and $|z|\le6$, respectively, $7^{91}/91!$ and $3^6 6^{91}/91!$ are below $2^{-200}$. Each stored table entry is within $2u$ of its exact value, $u=2^{-61}$, as checked against both interval endpoints. The label uses cosine addition and $b$ uses the explicit formula for $E$ above.

**Compressed kernel.** All states, row divisors, balance weights and dot products retain the $192^2$ high grid. We interpolate the kernel in its four scalar angular variables using an odd grid $c=53$ and cardinal matrix $B_{ij}=c^{-1}D_{26}(2\pi(i/n-j/c))$, where $D_{26}$ is the Dirichlet kernel. We compute it by its sine ratio and set the coincident-node value exactly to one. The lifted interpolation matrix is $(B\otimes B)H_c(B\otimes B)^t$.

Holding all but one angular variable real, the two coefficient vectors of the exponent's two rotating plane vectors each have norm at most $2+3/4$. On a strip of width 3 the real part of the exponent of $H$ is at most $(11/4)(\cosh3-1)<27.5$. Each one-dimensional Fourier coefficient is therefore at most $3^{28}e^{-3|l|}$. The cardinal interpolant aliases frequencies above 26; its sup error is at most twice their absolute sum, hence $T_1=4\cdot3^{28}20^{-27}/(1-1/20)$ as $e^3>20$. The norm of one exact interpolation on the fine grid is at most $\Lambda=3.491+2cu$, using the measured row sums below. On coarse nodes it is 1. Telescoping four interpolations bounds the analytic error by $T_1\sum_{j=0}^3\Lambda^j<4.251\cdot10^{-20}$. Each one-variable contour shift has all other angles real.

At coarse nodes $H_c$ is a product of six factors $\exp(a(\cos\phi-1))$. These use both own-plane differences with $a=2$, both crossed differences with $a=1/2$ and both crossed sums with $a=1/4$. All factors have modulus at most one. Their six table errors and five product truncations cost at most $17u$ per entry. Propagation through the four cardinal factors costs at most $17u\Lambda^4$. Replacing each cardinal matrix by its fixed-point table costs in total at most $4(2cu)\Lambda^3$, by another telescoping expansion. These last two terms sum to less than $8.919\cdot10^{-15}$. Write $\epsilon_K$ for their sum plus the analytic error. This is a uniform entrywise error against the exact scaled kernel between high-grid nodes.

**Matrix action.** `grid_kernel.cpp` represents each scalar by an integer in units of $u$. It sums signed products in 128-bit integers. Before each variable-length dot its maximum absolute input times the matrix absolute-sum bound is checked below $2^{126}$ using division to avoid overflow in the check. Conversion to signed 64-bit is range checked. Each division truncates toward zero with output error below one tick. The remaining two-operand products fit signed 128-bit or have an explicit small integer multiplier.

The numerator algorithm multiplies by $\hat b$, applies $(c/n)\hat B^t$ in each source coordinate, applies $\hat H_c/c^2$, then applies $\hat B$ in each query coordinate. Its overall integration scaling is $1/n^2$. The source transform adds at most $2u$ arithmetic error per output (one dot truncation and one rescaling); each other transform adds at most $u$. Exact absolute row sums, rounded up to $10^{-3}$, are bounded by $P_0=2.611$, $K_0=0.066$ and $L_0=3.491$ for source, coarse-kernel and query matrices respectively. Python independently recomputes the two cardinal norm bounds.

For input sup norm $m_0$, start an absolute-error bound at $e=u(2m_0+1)$ for the weight and pointwise product. Update twice by $e\gets P_0e+2u$, once by $e\gets K_0e+u$, and twice by $e\gets L_0 e+u$. Then
$$
e_N(m_0)=e+\epsilon_K(\operatorname{mean}\hat b+2u)m_0
$$
bounds the full numerator error. Computing the denominator on ones gives $e_d=e_N(1)<2.369\cdot10^{-16}$ and $\min\hat D_n>0.00030122$. Since $|A_nv|\le m_0$ for any such input, subtracting the two numerator/divisor identities and dividing by the computed divisor, including its last quotient rounding, bounds the row-action error by
$$
h(m_0)=(e_N(m_0)+m_0e_d)/\min\hat D_n+u.
$$
Subtraction of this fixed-point action from the current state is exact.

**Propagation.** Let $\mu_0$ use the lower interval endpoint of $e^{11/2}$ and the tabulated $\hat b,\hat D_n$. Multiplication of the three relative bounds from their endpoints, using $2u/\min\hat b$ and $e_d/\min\hat D_n$, gives $|d\mu_n/d\mu_0-1|\le\sigma<7.865\cdot10^{-13}$. The upper product minus one also bounds the lower-end discrepancy. Thus $\mu_n(1)\le m_b=(1+\sigma)\mu_0(1)<0.002314$. Detailed balance and Jensen give the Markov contraction, and exponential-kernel factorization gives positivity. Therefore $I-A_n$ contracts in the exact discrete balance Hilbert norm. Summing one-step sup errors in that norm gives the full discrete state error
$$
D=\sqrt{m_b}\left(2u+\sum_{j=0}^{95}h(\|\hat g_j\|_\infty)\right)<3.142\cdot10^{-13}.
$$

The nominal moments $N_0=\|\hat g\|_{\mu_0}^2$, $C_0=\langle\hat g,\widehat{Ag}\rangle_{\mu_0}$, $R_0=\|\widehat{Ag}\|_{\mu_0}^2$ use exact rational dot products. Write $v_0=\sqrt{(1+\sigma)N_0}$ and $q=v_0+D$. All square roots used as upper bounds are rounded outward by integer square root. Since $\|A_n-xI\|\le1$ for $0\le x\le1$, expanding the state error, replacing the computed action on $\hat g$, and bounding the relative balance change gives
$$
|J_{96,n}(x)-(C_0-xN_0)|\le
2Dv_0+D^2+v_0\sqrt{m_b}\,h(\|\hat g\|_\infty)+\sigma(\sqrt{N_0R_0}+xN_0).
$$
The corresponding squared-norm error is at most $2Dv_0+D^2+\sigma N_0$.

## Infinite-grid error

Let $\Phi(w)=\bigoplus_{k\ge0}w^{\otimes k}/\sqrt{k!}$ and $Pa=d^{-1}\langle a,\Phi\rangle$. Then $A=PP^*$, $S=P^*P=\int b\Phi\otimes\Phi/d\,dm$. Use grid integration throughout to obtain $P_n,S_n,A_n$. By factorization and Markov contraction all covariances are positive contractions. We have $y=\ell\cdot w$ with $\|\ell\|\le(5/4)^{-1/2}$, since the metric eigenvalues lie in $[5/4,11/4]$. Let $a=\int b C_\ell\Phi\,dm$, where $C_\ell$ denotes bosonic creation, and likewise $a_n$. Degreewise pairing gives $\langle C_\ell\Phi(s),\Phi(t)\rangle=y(t)k(t,s)$, so $Pa=y$ and $P_na_n=y$ at the respective nodes. The creation estimate $\|C_\ell\Phi(w)\|\le\|\ell\|\sqrt{1+\|w\|^2}\,e^{\|w\|^2/2}$ bounds the real integrand by one because $(1+E)e^{-E}\le1$. Thus $\|a\|,\|a_n\|\le1$.

For imaginary angles bounded by $h$, write $w=a_0+ib_0$. The metric eigenvalue interval gives $\|b_0\|^2\le(11/2)\sinh^2h$, $\|a_0\|^2\ge5/2$, $\|w\|^2\le(11/2)\cosh(2h)$. For query width $h=1/4$, pair each real source with its opposite and take the real part of the resulting hyperbolic cosine. It is bounded below by $\cos((11/2)\sinh h)>0$. Jensen and mean source energy 4 yield
$$
\operatorname{Re}d(z)\ge e^{-4}\cos((11/2)\sinh h)>1/400.
$$
Real continuous and even-grid denominators are at least $e^{-4}>1/81$ by the same pairing, and mean energy is 4 for each. Continue the real tensor bilinearly to complex angles. Its covariance-integrand norm is at most $e^{2\|b_0\|^2}/|d(z)|<1200$. The creation integrand has norm below 3: the square-root factor is below 3 and its exponent $-\|a_0\|^2/2+3\|b_0\|^2/2$ is negative. For real queries and source strip width $1/2$, the real part of the exponent in $kb$ is at most $(11/2)\cosh(1/2)-5/2+(11/2)\sinh^2(1/2)<6$, so $|kb|<729$. The checker verifies the numerical strip inequalities using directed integer intervals.

Shifting the two Fourier contours according to the signs of their frequencies gives $\|\hat f(l)\|\le M e^{-h|l|_1}$ for each of these bounded Banach-valued integrands. The uniform grid quadrature error sums over nonzero $n\mathbb Z^2$ aliases. With $t=e^{-hn}\le1/3$ their total geometric factor is $4t/(1-t)^2\le12t$. Write $r=(25/32)^{192}>e^{-192/4}$. Covariance quadrature at the true divisor costs at most $12\cdot1200r$. Subsequently replacing $1/d$ at real nodes by $1/d_n$ adds at most $81^2\cdot12\cdot729r^2$ because $\|b\Phi\otimes\Phi\|=1$ there. Creation-vector quadrature costs at most $36r$. Therefore
$$
\|S-S_n\|\le\eta=14400r+12\cdot729\cdot81^2r^2<3.751\cdot10^{-17},\qquad
\|a-a_n\|\le\eta_a=36r<9.376\cdot10^{-20}.
$$
These are full Fock-space operator and vector error estimates.

Set $u_{96}=(I-S)^{96}a$ and define its grid counterpart consistently. Telescoping the contraction powers gives distance at most $e_u=\eta_a+96\eta<3.601\cdot10^{-15}$, with each vector's norm at most one. Since $g_{96}=Pu_{96}$,
$$
J_{96}(x)=\|Su_{96}\|^2-x\langle u_{96},Su_{96}\rangle.
$$
We have $\|S_nu_{96,n}\|\le\|S_n^{1/2}u_{96,n}\|=\|g_{96,n}\|\le q$. Holding $u_{96,n}$ fixed and replacing $S_n$ by $S$ costs at most $(2q+x)\eta+\eta^2$. Then $\|(S^2-xS)u_{96,n}\|\le\|Su_{96,n}\|\le q+\eta$, so switching the state costs at most $2e_u(q+\eta)+e_u^2$. Their sum gives the Haar transfer radius. For the norm squared the transfer costs $\eta+2e_u(q+\eta)+e_u^2$. At $x=0.0205$ the grid radius is below $3.902\cdot10^{-18}$ and the Haar radius below $8.139\cdot10^{-19}$.

## Archived rounding and the narrow margin

The original source is `../../closeout/run_sources/36c7bd9a9235683a84b417c7c878e598552e8b10/experiments/ckd_exact_closure_20261207/b3_physical_spectral_sign.py`. Its four depth/threshold queries are in `../../closeout/logs/8ddca77a-0afe-4351-ab90-476cea293225.log`, interpreted in `../../checks/B3_physical_spectral_sign_low_threshold.md`. Its depth-96 squared-norm reading is $3.829811013302078\cdot10^{-11}$ and its grid center at $0.025$ is $-1.951030347220385\cdot10^{-13}$. The archived **Haar** upper bound already includes filtering and quadrature. The identity
$$
J_{96}(0.0205)=J_{96}(0.025)+0.0045\|g_{96}\|^2
$$
gives exactly $-2.4\cdot10^{-15}$ as an upper bound when the two published outward bounds $-1.779\cdot10^{-13}$ and $3.90\cdot10^{-11}$ are used. A second addition of the quadrature radius would charge the same error twice.

The archival forward model assumes ordinary binary64 nearest rounding and full-precision dot products. Its longest sum is 36864, hence $\gamma_n=nu_f/(1-nu_f)<5\cdot10^{-12}$ with $u_f=2^{-53}$. The degree-62/63 trigonometric Taylor remainder on $|z|<8$, nearest rounding and phase enclosure give component error below $2\cdot10^{-16}$. The four-coordinate metric products and energy subtraction cost below $10^{-13}$ in the exponent. In the original exponential evaluation $|z/64|<3/16$, and degree-14 Taylor costs at most $e^{3/16}(3/16)^{15}/15!$; Horner rounding costs at most $\gamma_{42}e^{3/16}$ in absolute error. Six squarings amplify the initial relative-error factor to its 64th power and introduce at most 63 additional unit-roundoff factors. With the input perturbation this gives relative kernel error below $10^{-11}$. Positive row sums, normalization, and density multiplication each have relative error below $3\cdot10^{-11}$. For signed inputs the action error is bounded pointwise by a constant times $A_n|v|$ and the subtraction error by a constant times $|v|+A_n|v|$. Jensen gives the archived $10^{-9}\|v\|_{\mu_n}$ single-step budget. The nonnegative norm dot has relative error below $10^{-9}$; the signed mixed moment, including finite precision in the final subtraction, has absolute budget $2\cdot10^{-9}\|v\|_{\mu_n}^2$ by absolute domination and Cauchy–Schwarz. Subnormal absolute-error terms fit the same budgets, since the norms through depth 96 are bounded below by the certified final exact grid norm by contraction, and the previous iterates' perturbations stay below $5.428\cdot10^{-11}$ by induction. Kernel entries before normalization are at least $e^{-11}$.

The archival block of `certify.py` bounds the original per-layer error recurrence from the **new** full-grid states. At each step the old computed state norm is at most the new state's upper norm plus the accrued new and old grid errors. Deriving an upper norm from the old rounded squared norm costs at most factor $1+2\cdot10^{-9}$. The old positive scalar recurrence including its roundoff and cushion is bounded with factor $1+2\cdot10^{-12}$ per step. This gives a total upper bound $5.427056\cdot10^{-11}<5.428\cdot10^{-11}$ under that model. Substitution into the archived radius formula using exact rational arithmetic and outward perturbations $10^{-26},10^{-27}$ for its two printed centers gives $J_{96}(0.025)<-1.77915\cdot10^{-13}$ and $\|g_{96}\|^2<3.893\cdot10^{-11}$. The earlier certificate is thus consistent even under its less precise error budget. The new first-output witness uses integer arithmetic without BLAS.

**Evidence scope.** The frozen B3.6 question digest is `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`. This manuscript and its independent implementation are a local result by `research_bspectral`. Formal project acceptance requires its nonauthor review receipts.
