# The zero physical spectral edge of the fixed cubic mixed-metric system

Author: `/root/research_qedge_04`. Version 01. Author candidate for the Q-EDGE subquestion of B3.6, submitted for independent mathematical review.

## 1. Fixed physical operator and conclusions

Set $\rho=\sqrt[3]{2}$, $\alpha_j=2\pi(\rho^j-1)$, $\theta_t=(t-1)\alpha$, $x_{t,j}=\cos\theta_{t,j}$ for $j=1,2$. The AR(2) recurrence is $x_{t+1,j}=2\cos(\alpha_j)x_{t,j}-x_{t-1,j}$. Its actual adjacent state is $z_t=(x_t,x_{t-1})$. Let $v_j=(\cos\theta_j,\sin\theta_j)$ and $v=(v_1,v_2)$. Use the actual fixed metric $M$ in these coordinates, with diagonal blocks $2I_2$ and both off-diagonal blocks $\operatorname{diag}(3/4,1/4)$. Each sine $\sin\alpha_j$ is nonzero, so this is precisely the pullback-equivalent metric on the adjacent state. The fixed rotation is dense on the two-torus by rational independence of $1,\rho,\rho^2$.

Use Haar probability $m$ on that torus. The bilinear dot product in the following formulas continues the real kernel to complex angles:
$$
 w=M^{1/2}v,\quad E(s)=4+\cos(s_1-s_2)+\tfrac12\cos(s_1+s_2),\quad b(s)=e^{-E(s)},\quad K(t,s)=\exp(v(t)^\top Mv(s)).
$$
The actual matched-row Haar operator, its row divisor and its unnormalized reversible measure are
$$
 N_g(t)=\int K(t,s)b(s)g(s)\,dm(s),\qquad
 d=N_1,\qquad A g=N_g/d,\qquad d\pi=b d\,dm. \tag{1}
$$
Rescaling $\pi$ to be a probability leaves all spectral supports, ranges, and convergence exponents below unchanged. In $\mathcal H=L^2(\pi)$ the first next-slot output is $y(t)=\cos(t_1+\alpha_1)$. Write $\nu_y(B)=\|E_A(B)y\|^2_{\mathcal H}$.

**The spectral edge.** The first physical output satisfies
$$
 y\in\operatorname{ran}A^{1/2},\qquad y\notin\operatorname{ran}A^{3/2},\qquad
 \int_{(0,1]}\lambda^{-3}\,d\nu_y(\lambda)=\infty .
 \tag{2}
$$
Consequently
$$
 \boxed{\inf\operatorname{supp}\nu_y=0,\qquad q_*=1.} \tag{3}
$$
For every $\epsilon>0$ the physical mass $\nu_y((0,\epsilon))$ is positive. Compactness and injectivity give infinitely many positive supported eigenvalues accumulating at zero.

**Physical logarithmic paths.** For each fixed $c>0$, $L(t)=\max(1,\lfloor c\log t\rfloor)$. Each prefix uses zero start and the same diagonal-inclusive matched-row normalization in both branches, with $t-1$ revealed labels. Let $E_c(T)$ be the maximum first-coordinate absolute physical residual over $\lceil T/2\rceil\le t\le T$ at these prescribed depths. Equations (4) and (5) below also hold for its two-output Euclidean version. Then
$$
 E_c(T)\longrightarrow0,\qquad
 \lim_{T\to\infty}\frac{\log E_c(T)}{\log T}=0,\qquad
 T^\delta E_c(T)\longrightarrow\infty\quad(\delta>0). \tag{4}
$$
The divergent moment in (2) also gives, for every $\eta>0$,
$$
 \limsup_{T\to\infty}(\log T)^{3/2}(\log\log T)^{1/2+\eta} E_c(T)=\infty .
 \tag{5}
$$
Here $T$ ranges over integers. The critical equality $c\log(1/q_*)=1/2$ has no finite positive solution. The claims concern maxima on the stipulated windows for this fixed actual system.

## 2. The correlated tube and its exact certificate

Put $R=17/8$, $h=\log R$. The compact correlated set (modulo real periods) is
$$
 \mathcal C_h=\{(r_1+iu,r_2-iu):r\in\mathbb T^2,\ -h\le u\le h\}.
$$
We prove the following bound on the entire set:
$$
 \operatorname{Re}(e^4d)>1/2\quad\text{on }\mathcal C_h. \tag{6}
$$
The accompanying `certify_tube_v01.py` uses exact integer and rational arithmetic and is small enough to run with the Python standard library. The following derivation specifies both the infinite-tail bound and the finite arithmetic it verifies.

On the upper boundary of the tube the query is $(r_1+ih,r_2-ih)$. The three factors for query coordinate 1 in $K$ have exponents $2\cos(t_1-s_1)$, $\tfrac12\cos(t_1-s_2)$, $\tfrac14\cos(t_1+s_2)$. Query coordinate 2 has the same three factors with the indices exchanged. For $a>0$, expand $e^{a\cos x}=\sum_{k\in\mathbb Z} I_{|k|}(a)e^{ikx}$, where multiplication of the two exponential power series in $e^{ix}$ and $e^{-ix}$ gives
$$
 I_n(a)=\sum_{j\ge0}\frac{(a/2)^{2j+n}}{j!(j+n)!}\quad(n\ge0). \tag{7}
$$
Let $j_* = 18$ and replace each $I_n$ by the sum through $j_*$. The first omitted term divided by $1-(a/2)^2/[(j_*+2)(j_*+2+n)]$ bounds the whole omitted tail. Absolute convergence permits all products and constant-term extractions used here.

In the first group of three factors an index triple $(k,\ell,m')$ has query frequency $n=k+\ell+m'$, source frequencies $(p,q)=(-k,m'-\ell)$, and positive coefficient
$$
 R^{-n} I_{|k|}(2)I_{|\ell|}(1/2)I_{|m'|}(1/4).
$$
Use cutoffs $(|k|,|\ell|,|m'|)\le(16,10,9)$ componentwise. Multiply the three lower approximants with the exact shift $R^{-n}$ and round the result down to an integer multiple of $1/S$, $S=2^{36}$. Write each nonzero entry as $(n,p,q,W/S)$. Reversing all three mode signs and exchanging the source planes gives the second group on the *opposite* imaginary shift, with terms $(-n,-q,-p,W/S)$. The exact total of positive coefficients of either full group is
$$
 H=\exp\left[\tfrac{11}{4}(R+R^{-1})/2\right].
$$
Indeed the generating series from (7) has total $\exp[a(R+R^{-1})/2]$ on each shifted variable. Write $H_0=\sum W/S$ for either retained mass. All coefficients, including the discarded ones and the residuals of rounded coefficients, are nonnegative. The full product of the two groups minus the retained product therefore has coefficient $\ell^1$ norm $H^2-H_0^2$ (also after matching shared Fourier variables). The source multiplier $B=e^4b$ has coefficient $\ell^1$ norm at most $e^{3/2}$, by (7) and absolute values. Multiplication by $B$ and extraction of its combined source Haar mode give total query coefficient error at most $e^{3/2}(H^2-H_0^2)$.

For the retained product, the Fourier coefficient of $B$ at $(p,q)$ vanishes for opposite parities. Otherwise it is
$$
 B_{p,q}=(-1)^p I_{|p-q|/2}(1)I_{|p+q|/2}(1/2)=B_{-p,-q}. \tag{8}
$$
Use the two lower sums of (7), round the product magnitude down in units $1/S$, and restore the sign. The script checks with rational upper tail bounds for **every needed pair** that the absolute error is less than $2/S$. Source indices lie in $[-27,27]^2$ when the retained groups are combined. After summing over the retained positive coefficients, this rounding contributes at most $2H_0^2/S$ to the query coefficient $\ell^1$ error.

Concretely, for a term $(n,p,q,W/S)$ of the first group and $(m,c,d',V/S)$ of the second, the script accumulates $WV\,[S\widehat B_{p+c,q+d'}]$ into query bin $(n,m)$ in units of $S^{-3}$. Here $\widehat B$ denotes the rounded version of (8). This extracts source mode zero by (8). All additions and multiplications in this step are integer operations. For the positive exponential upper bounds, the script sums through degree 64 and bounds the tail by its first term divided by $1-x/66$ at each actual argument $x<65$.

The resulting center $C$, sum $O$ of absolute noncenter query bins, and error budgets obey the following outward rational bounds, as recorded in `tube_certificate_v01.json`:
$$
 C\ge 5.80933664,\quad O\le5.23535776,\quad
 e^{3/2}(H^2-H_0^2)\le0.00000895,\quad 2H_0^2/S\le0.00000004 .
$$
The exact test on their combined margin gives a lower bound $0.57396991$. A uniform coefficient $\ell^1$ error controls uniform function error, so $\operatorname{Re}(e^4d)>1/2$ for all real $(r_1,r_2)$ at this upper boundary. Conjugation gives the lower boundary. For any real fixed pair, $z\mapsto e^4 d(r_1+z,r_2-z)$ is entire and $2\pi$-periodic. The minimum principle for its real part on the compact periodic strip $|\operatorname{Im}z|\le h$ gives (6). Equivalently the real part descends to a harmonic function on a closed annulus. The estimate establishes a zero-free open neighborhood of the compact correlated set by continuity.

## 3. Positive shifted kernels and exclusion from the range

The factorization on the unnormalized space in (1) is $A=PP^*$ with
$$
 Pa(t)=\frac{\langle a,\Phi(w(t))\rangle}{d(t)},\qquad
 \Phi(w)=\bigoplus_{n\ge0}\frac{w^{\otimes n}}{\sqrt{n!}} .
$$
Complexify the real numerator by its Taylor coefficients (bilinear tensor evaluation). Since $\|\Phi(w)\|=\exp(\|w\|^2/2)$, the numerator is entire in the two angles by locally uniform convergence. Polar decomposition gives $\operatorname{ran} A^{1/2}=\operatorname{ran} P$, including the actual ranges before closure. Thus **every** $f\in\operatorname{ran}A^{1/2}$ has a continuous representative on the real torus that extends holomorphically to a neighborhood of $\mathcal C_h$ and is bounded there on $\mathcal C_h$. This uses (6) for the actual divisor. As established by the physical creation-vector representation for this system, $y\in\operatorname{ran}P$. For example, if $y=\ell\cdot w$, take $a=\int b(s)C_\ell\Phi(w(s))\,dm(s)$; its numerator at $t$ is $d(t)y(t)$, by degreewise contraction of the creation operator.

Suppose $y=A^{3/2}g$ for some $g\in\mathcal H$. Then $y=Af$ with $f=A^{1/2}g$ having the bounded analytic continuation just obtained. The equality $y d=N_f$ holds everywhere on the real torus by continuity and full support of $\pi$. With the original real source integration in (1), $N_f$ is entire in the query angles by compactness and locally uniform bounds, as are $yd$ and $d$. Applying the one-variable identity theorem successively in the two variables yields $y(t)d(t)=N_f(t)$ for all complex query angles.

Consider $t=(i\tau,-i\tau)$, $\tau\ge0$. Direct multiplication by the actual two blocks of $M$ gives
$$
 \log K(t,s)=H_\tau(\cos s_1+\cos s_2)+iJ_\tau(\sin s_1-\sin s_2)
  = D_\tau\big[\cos(s_1-iu_\tau)+\cos(s_2+iu_\tau)\big],
 \tag{9}
$$
where $H_\tau=\tfrac{11}{4}\cosh\tau$, $J_\tau=\tfrac74\sinh\tau$, $D_\tau=(H_\tau^2-J_\tau^2)^{1/2}$ and $u_\tau=\operatorname{artanh}(J_\tau/H_\tau)$. Thus $D_\tau\to\infty$ and $u_\tau\to u_\infty=\tfrac12\log(9/2)<\log(17/8)$, the last inequality following by squaring $17/8$.

For each fixed query in (9), shift both source angles together by $(iu_\tau,-iu_\tau)$. Every intermediate torus is in $\mathcal C_h$. For a periodic holomorphic integrand $F$ on a neighborhood of this homotopy, the derivative of $\int F(r_1+iu,r_2-iu)\,dm(r)$ in $u$ is the integral of $i(\partial_{r_1}-\partial_{r_2})F$ and vanishes by periodicity. This proves the simultaneous deformation for $F=Kb$ and $F=Kbf$, without requiring a full rectangle of independently shifted contours.

Divide both deformed integrals by $I_D=\int e^{D(\cos r_1+\cos r_2)}\,dm(r)>0$, $D=D_\tau$. On the deformed contour (9) gives exactly this real positive kernel. Its normalized measure concentrates at $(0,0)$: off any neighborhood the continuous exponent function has maximum strictly less than 2, while a smaller neighborhood of positive measure has exponent uniformly closer to 2. The function $b(r_1+iu_\tau,r_2-iu_\tau)$ converges uniformly in $r$ to the corresponding function at $u_\infty$. It follows that
$$
 \frac{d(i\tau,-i\tau)}{I_{D_\tau}}\longrightarrow
 b(iu_\infty,-iu_\infty)=\exp[-4-\cosh(2u_\infty)-1/2]>0.
$$
For the numerator $|N_f(i\tau,-i\tau)|/I_{D_\tau}\le\sup_{\mathcal C_h}|bf|<\infty$. Hence $y(i\tau,-i\tau)=N_f(i\tau,-i\tau)/d(i\tau,-i\tau)$ must be bounded for large $\tau$. This contradicts $|\cos(\alpha_1+i\tau)|^2=\cos^2\alpha_1+\sinh^2\tau$.

The edge also follows directly, independently of the half-order range statement. If the physical support were bounded away from zero, inverse powers on that support would give $y=A^2g_0$ for some $g_0\in\mathcal H$. Its preimage $f=Ag_0=N_{g_0}/d$ has the required bounded analytic continuation on $\mathcal C_h$ directly from (1) and (6), since $g_0$ is Haar integrable by bounded equivalence of the measures. The same contour argument contradicts $y=Af$.

The operator $A$ is an injective positive compact contraction. In particular $\nu_y(\{0\})=0$. For a positive injective operator the range criterion for $A^{3/2}$ is precisely finiteness of $\int\lambda^{-3}\,d\nu_y$, by inversion in the spectral representation. The contradiction proves (2). Positive distance of the support from zero would make this integral finite, proving (3). This argument uses the two distinct cross coefficients of the frozen metric in (9) and the zero-free tube for its actual $d$.

## 4. Consequences for the true finite-prefix errors

Let $F_j=(I-A)^j y$. The reviewed strict half-window theorem, equations (3), (8), (10) and its coordinate symmetry result, applies to these same physical labels and zero-start prefixes. By (3) its spectral hypothesis is $0<1/2$ at every fixed $c>0$. This gives the exponent in (4) for both window maxima. The source factorization also gives uniform $F_j\to0$: write $y=Pa$ with $a\perp\ker P$, $S_0=P^*P$, so $F_j=P(I-S_0)^j a$ and the latter source vectors tend to zero by dominated spectral convergence. Real evaluations of $P$ are uniformly bounded. The same half-order representation holds for the second physical component. The actual same-slot remainder is $O(L(t)/t+L(t)^2/\sqrt t)$ by the reviewed theorem, uniformly across the window, so both maxima tend to zero. Finally their zero logarithmic exponent implies $T^\delta E_c(T)\to\infty$ for every fixed $\delta>0$. These limits alone do not give a lower bound at each individual slot.

For (5), Tonelli's theorem and $s=(1-\lambda)^2$ give
$$
 \sum_{j\ge0}(j+1)(j+2)\|F_j\|_{\mathcal H}^2
 =\int\frac{2}{[1-(1-\lambda)^2]^3}\,d\nu_y(\lambda)=\infty, \tag{10}
$$
because $1-(1-\lambda)^2=\lambda(2-\lambda)\le2\lambda$. If $j^{3/2}(\log j)^{1/2+\eta}\|F_j\|_{\mathcal H}$ were eventually bounded, the tail on the left would be bounded by a multiple of $\sum_{j\ge2}1/[j(\log j)^{1+2\eta}]<\infty$. Choose $j\to\infty$ with that scaled norm tending to infinity.

Set $T_j=\lfloor e^{(j+1/2)/c}\rfloor$ and $b_c=\min(\log 2,1/(4c))$. For all sufficiently large $j$, every slot in $[\lceil e^{-b_c}T_j\rceil,T_j]$ lies in the desired half window and has depth $j$ (the floor in $T_j$ introduces $o(1)$ in $c\log T_j$). Its length is at least a positive $c$-dependent multiple of $T_j$. The reviewed consecutive-interval bound for $|F_j|^2$ gives a sample average of at least $C\|F_j\|_{\mathcal H}^2-O_c(T_j^{-1})$, since $d\pi/dm$ is bounded. Along the chosen subsequence the error is $o(\|F_j\|_{\mathcal H}^2)$. Some slot there has ideal magnitude at least $C'\|F_j\|_{\mathcal H}$. At this slot the same physical Duhamel error is $O_c(j/T_j+j^2/\sqrt{T_j})=o(\|F_j\|_{\mathcal H})$. Thus $E_c(T_j)\ge C''\|F_j\|_{\mathcal H}$. The comparison $\log T_j\sim j/c$ proves (5), with the first coordinate giving the Euclidean lower bound.

The exact value of any sharp power of $\log T$ beyond these bounds, source dynamics, other actual metrics, unrestricted depth schedules and the other B3.6 obligations remain separate questions. The numerical sign bounds previously certified for the same first output are consistent with (3); the present proof needs none of those finite-moment estimates.
