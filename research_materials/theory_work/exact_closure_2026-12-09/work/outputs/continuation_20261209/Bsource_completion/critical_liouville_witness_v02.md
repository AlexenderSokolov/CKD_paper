# A fixed Liouville system with unbounded errors at its own critical source slope

Author `/root/research_source_04`. Version 02 binds the open neighborhoods to the first physical coordinate. Candidate original-physical subtheorem for B3.3-paths, B3.4 and B3.6. This is an existence construction of one fixed irrational system, initial pair and actual SPD metric, followed by the limit over the one system's integer slots. It uses no choices of system after taking that limit.

**Theorem.** There exist a Liouville number $\alpha\in(1/10,1/5)$, a phase $\theta\in\mathbb R/\mathbb Z$, and $0<g<(\log2)/5$ such that the actual physical source of
$$
 x_i=(1,\cos(2\pi(\theta+(i-1)\alpha)),\sin(2\pi(\theta+(i-1)\alpha))),
 \quad G=g\,\operatorname{diag}(1,2,1,1,1,1)
$$
has at its unique pressure crossing $c=c_*(\alpha,g)$
$$
 \liminf_{T\to\infty}\|r_{T,\mathrm{src}}^{(\lfloor cT\rfloor)}\|=0,
 \qquad
 \limsup_{T\to\infty}\|r_{T,\mathrm{src}}^{(\lfloor cT\rfloor)}\|=\infty .
                                                                    \tag{1}
$$
The positive spikes already occur in absolute value in the constant physical coordinate. This is a nonconvolution example with a physical DC projection and two additional rotating signed coordinates. It does not assert a DC-free critical counterexample. The first coordinate satisfies $x_{i+1,1}=x_{i-1,1}$. The other two obey $z_{i+1}=2\cos(2\pi\alpha) z_i-z_{i-1}$. This is the conservative real AR(2) from the frozen pressure paper, with the actual current/previous metric just displayed.

## 1. Phase-averaged pressure through rational rotations

Let $w_i=G^{1/2}(x_i,x_{i-1})$, $k_{ij}=\exp(-\|w_i-w_j\|^2/2)$, $a\le k_{ij}\le1$ uniformly in the compact parameter ranges in use. Use $A_T(e^s)=f_{T-1}(w_T,e^s)$ and $K_T(s)=\log A_T(e^s)$ as in the signed entrance paper. For *all* rotations, including rationals, define the infinite-past increment $G_\alpha(v,s)$ at phase $v$ (the metric scale is fixed whenever suppressed). Its frozen construction uses only the geometric convergence of the last log increment of a finite history. In particular on each compact real tilt interval the convergence is uniform in $\alpha,v$ and in positive compact ranges of $g$: the Markov contraction uses only $e^s$ and the uniform $a$. Finite histories depend continuously on $\alpha,v,g$, including the dependence of the previous components of the adjacent state. The relative complex normalization in the frozen entrance proof gives uniform boundedness of each log increment on a fixed complex $s$-disk about each real tilt. Cauchy estimates and uniform real convergence give the continuity of its first two tilt derivatives in all real parameters (by normal families or uniform finite differences). Thus uniformly in initial phase and rotation, locally in the scale and tilt,
$$
 K_T(s)=\sum_{i=0}^{T-2}G_\alpha(\theta+i\alpha,s)+O(1),\qquad
 T^{-1}K_T'(s)=T^{-1}\sum_{i=0}^{T-2}\partial_sG_\alpha(\theta+i\alpha,s)+o(1).
                                                                    \tag{2}
$$
For the derivative statement it suffices to take Cesàro means of the uniformly vanishing first-derivative errors in finite-past increments. The real $O(1)$ uses the summable geometric errors.

Define $\bar P_\alpha(s)=\int_{\mathbb T}G_\alpha(v,s)\,dv$ using full-circle probability even at rational rotations. For an irrational it is precisely the true pressure. At a reduced rational $r=b/q$, the phase-dependent periodic pressure $P_{r,v}(s)$ is the average of the $q$ values $G_r(v+ir,s)$ by (2), so $\bar P_r$ is its full phase average. On compact tilt intervals $K_T''(s)/T$ is bounded above and bounded below by a strictly positive constant for large $T$, uniformly in rotation and phase. These two estimates in the signed entrance proof use respectively the uniform complex log bound $O(T)$ and the unmarked conditional Bernoulli successful-triples argument, neither of which requires ergodicity or a convergence rate. Averaging over phase in (2) and using normal families of $T^{-1}K_T$ proves the corresponding two-sided curvature bounds for $\bar P_\alpha$. The true averaged function and its first derivative are continuous in $\alpha,g,s$.

There is a unique positive solution $t_\alpha$ of $\bar P_\alpha(t)-t\bar P_\alpha'(t)=0$ on our parameter domain; put $\bar c_\alpha=\bar P_\alpha'(t_\alpha)\in(0,1)$. Here are direct verifications including rational phases. At $t=0$ the pressure is positive by the uniform lower bound for the positive subset partition, and $d(\bar P-t\bar P')/dt=-t\bar P''<0$ for $t>0$. At full occupancy the log weight per slot averaged over phase tends to $-d_\alpha=-\frac12\int\|w(v+\alpha)-w(v)\|^2\,dv<0$. Comparing each occupied subset with the full subset by deleting its missing slots, with edge ratio bounded by a constant per deletion, gives $\bar P_\alpha(t)-t=-d_\alpha+O(e^{-t})$ as $t\to+\infty$. Empty-start and final-query edges change log weights by $O(1)$ over the whole prefix. The single-site toggle bound gives $1-\bar P_\alpha'(t)=O(e^{-t})$. Therefore the root exists. By strict monotonicity it and $\bar c_\alpha$ are continuous in the parameters. At irrational $\alpha$, $\bar c_\alpha=c_*(\alpha,g)$ by strict convexity and the usual Legendre pressure relation.

## 2. Periodic pressure genuinely varies with phase at the requisite tilt

Fix a reduced $r=b/q$ in the stated interval with $q\ge3$. We prove that, except for a discrete set of positive metric scales on the open interval, $P_{r,v}(t_r)$ is nonconstant in $v$. No assertion about variation at an unrelated tilt suffices here.

On the $q$ query slots of the periodic orbit let $k_i$ be the column of Gaussian edges to slot $i$, and $e_i$ its coordinate basis vector. The one-step positive update on the query shape is $I+e^s k_i e_i^\top$. A full product of these $q$ matrices has strictly positive entries, as already the single chosen rank-one term for each column has strictly positive entries and all remaining contributions are nonnegative. Thus its simple positive eigenvalue gives the periodic growth rate. Writing $u=e^{-s}$, factor out $e^s$ from each step to obtain
$$
 P_{r,v}(s)=s+\frac1q\log\Lambda(u,g,v),\quad
 \Lambda=\text{leading eigenvalue of }(uI+k_qe_q^\top)\cdots(uI+k_1e_1^\top).
                                                                    \tag{3}
$$
This eigenvalue and the log branch for real $u>0$ depend real analytically on $g,s,v$, with local uniform neighborhoods for $v$ on the circle. At $u=0$ the product is rank one and has the simple positive eigenvalue $\Lambda_0=\prod_{i=1}^q k_{i+1,i}$, with cyclic indices. This gives an analytic branch about $(u,g)=(0,0)$, uniformly in real phase. Averaging the analytic positive-tilt formula and the nonzero derivative $-t_r\bar P_r''(t_r)$ show that $t_r$ depends real analytically on $g>0$.

The first derivative in $u$ at zero is
$$
 \partial_u\big(q^{-1}\log\Lambda\big)(0,g,v)
   =\frac1q\sum_{i=1}^q \frac{k_{i+1,i-1}}{k_{i,i-1}k_{i+1,i}}
   =\frac1q\sum_{i=1}^q\exp[-(w_{i+1}-w_i)\cdot(w_i-w_{i-1})]. \tag{4}
$$
For example differentiate the trace of the square of the full product. Each differentiated factor removes one of the $2q$ cyclic rank-one factors, replacing two adjacent edges by their shortcut. The derivative of the trace of the square at zero equals $2\Lambda_0\,\partial_u\Lambda$: the rank-one product at zero is $\Lambda_0$ times its eigenprojection, and differentiating the simple eigenvalue gives the trace against that projection. This proves (4) including both wrap positions.

Put $\delta=2\pi r$, $v_i=2\pi(v+(i-1)r)$. In this metric the squared distance is the sum of the isotropic current and previous rotating contributions and one extra current cosine contribution. The constant coordinates cancel in differences. The isotropic terms in the dot product of (4) are independent of $v$. The extra term equals
$$
 g(\cos(v_i+\delta)-\cos v_i)(\cos v_i-\cos(v_i-\delta))
       =2g\sin^2(\delta/2)[\cos\delta-\cos(2v_i)].
$$
Thus (4) is a cycle average of $\exp(gA+gB\cos(2v_i))$ with $B=2\sin^2(\delta/2)>0$ and a real phase-independent $A$. Write $d=q/\gcd(q,2)$. Its Fourier coefficient at frequency $2d$ in $v$ is $\exp(gA) I_d(gB)=g^d (B/2)^d/d!+O(g^{d+1})$, since the cycle phases all agree at this harmonic.

At $u=0$, $q^{-1}\log\Lambda_0$ has zero $2d$-th Fourier coefficient: the full-edge squared distances are affine in $\cos(2v_i+\phi)$ and averaging over $q\ge3$ kills their frequency 2. Furthermore for small $u$, the coefficient of $g^j$ in $q^{-1}\log\Lambda(u,g,v)$ has Fourier degree at most $2j$. In fact every edge is $\exp[-g(a_{ij}+\operatorname{Re}(b_{ij}e^{4\pi i v}))]$ with fixed $a_{ij},b_{ij}$. At $g=0$ the unperturbed matrix is independent of phase; Taylor expansion of the analytic simple-eigenvalue functional and its logarithm consists at order $j$ of products of matrix coefficients of total $g$-degree $j$. The degree bound follows, uniformly in small $u$. Together with (4) these facts prove that the exact $2d$-th coefficient is
$$
 g^d u \left[(B/2)^d/d!+O_r(|g|+|u|)\right].                    \tag{5}
$$
As $g\downarrow0$, the averaged pressure and its derivative converge locally to $\log(1+e^s)$ and its derivative by the same real contractions, or directly by the finite rational matrix formula at $g=0$. Their entropy difference is positive at every fixed finite $s\ge0$, so $t_r(g)\to+\infty$. Equation (5) evaluated at $u=e^{-t_r(g)}$ is nonzero for all sufficiently small positive $g$, for this fixed rational rotation. The resulting Fourier coefficient is real analytic in $g$ on $(0,(\log2)/5)$ by (3) at positive tilt. It is not identically zero and its zero set is discrete. There are only countably many such rationals. Fix henceforth one $g$ in this interval outside the union of their exceptional sets. It works simultaneously for all rationals in the interval and will be the final metric scale.

## 3. A slow drift gives a positive finite saddle

Take any open rectangle of candidate rotations and initial phases in $(1/10,1/5)\times\mathbb T$. Choose a rational $r=b/q$ in its rotation interval with $q$ sufficiently large that its phase interval contains a full period $1/q$ of the continuous function
$$
 f(v)=P_{r,v}(t_r)-\bar P_r(t_r).
$$
This period follows from invariance under a one-slot phase advance by $r$. By §2, $f$ is nonconstant with zero mean, hence is positive somewhere inside the phase interval. Choose $\theta_0$ there and $0<u_0<1$ so $A=\int_0^{u_0}f(\theta_0+v)\,dv>0$. Define the finite number
$$
 B'=\int_0^{u_0}
       [\partial_s P_{r,\theta_0+v}(t_r)-\bar P_r'(t_r)]\,dv.
$$
For a positive integer $m$ to be specified, take $N\to\infty$ through multiples of $q$ and trial rotations $\alpha_N=r+(m+u_0)/N$, phase $\theta_0$, last slot $T=N+1$. Both the trial rotations and their limiting rational may be used to build open sets. True irrationality is imposed in the final selection.

For $i=0,\ldots,N-1$, the trial phase is $\theta_0+ir+(i/N)(m+u_0)$. Grouping by $i\bmod q$ yields a Riemann integral on each arithmetic progression in $i/N$. In (2) one may replace $G_{\alpha_N}$ by $G_r$ uniformly, including its first tilt derivative, and use the fixed tilt $t_r$. Since the drift contains $m$ complete phase turns and a final arc of length $u_0$, the averaged periodic pressure yields
$$
 \frac{K_T(t_r)-L t_r}{N}\ \longrightarrow\ \frac{A}{m+u_0},
 \qquad
 \frac{K_T'(t_r)-L}{N}\ \longrightarrow\ \frac{B'}{m+u_0},    \tag{6}
$$
for any integer $L$ differing by at most 2 from $\bar c_{\alpha_N}T$. Here $\bar c_{\alpha_N}\to\bar c_r$ and $\bar P_r(t_r)=t_r\bar c_r$. All candidate $L$ in this bounded range are covered uniformly. Including completed turns makes the possible derivative mismatch small even at a rational with a tiny nonzero phase contrast.

On $|s-t_r|\le1$, take a uniform $v_0>0$ with $K_T''(s)\ge v_0 N$ for large $N$ as above. Choose $m$ so large that $|B'|/(m+u_0)<v_0/3$ and $(B')^2/[2v_0(m+u_0)^2]<A/[2(m+u_0)]$. The finite minimizer of $K_T(s)-Ls$ is in this tilt interval for large $N$, since (6) and the curvature show opposite derivative signs at its ends. Strong convexity then gives
$$
 \min_s(K_T(s)-Ls)\ge K_T(t_r)-L t_r
                     -\frac{(K_T'(t_r)-L)^2}{2v_0N}\ge \eta N             \tag{7}
$$
for some $\eta>0$ independent of $N$ and of those boundedly many candidate depths.

Let $a_{T,j}=[x^j]A_T(x)$ be the actual positive terminating-chain coefficients. At its optimizer, the tilted count has variance $O(N)$ uniformly on this compact tilt interval and mean $L$. Chebyshev gives probability at least $1/2$ on $|j-L|\le N^{2/3}$ for sufficiently large $N$, so one $j$ there has probability at least $1/(6N^{2/3})$. Single-site insert/delete ratios, with the included endpoint edge, give $a^2(N-j)/(j+1)\le a_{T,j+1}/a_{T,j}\le a^{-1}(N-j)/(j+1)$. The same ratios for the tilt are multiplied by $e^s$. As $L/N\to\bar c_r\in(0,1)$, these ratios and their inverses are bounded by a common constant for the entire $N^{2/3}$ window. Transferring to $L$ therefore costs at most $\exp(O(N^{2/3}))$ times a polynomial, and (7) gives $a_{T,L}\ge\exp(\eta N/2)$ eventually. This derivation controls the moving saddle without a sign assumption on the fluctuation in (6).

## 4. Return to the actual physical target and fix one final member

The chosen metric has $\|w_i\|^2=g(4+\cos^2(2\pi(\theta+(i-1)\alpha)))\le5g<\log2$. On the constant physical coordinate the accepted vacuum estimate in the pressure paper gives $|r_{i,1}^*|\le\sqrt{e^{5g}-1}<1$ for $i\ge2$, with $y_{1,1}-r_{1,1}^*=0$. Thus the mark $e^{-\|w_i\|^2/2}(y_{i,1}-r_{i,1}^*)$ is bounded strictly positively for $i\ge2$. The limiting real entrance at $x>0$ is nonzero in this coordinate: the event with first index 2 has uniformly positive tilted probability by the single-site odds bound, and the remaining marks are nonnegative. The physical signed calculation can also be compared directly, uniformly over the trials. Restrict the positive chain to first selected index 2, discard slots 1 and 2 from its remaining index list, and keep the other $L-1$ among $N-2$ sites. Compared to the free coefficient $W_{N-2}(L-1)$ on these sites, the two new edges cost at most a factor $a^{-2}$ in the lower bound; endpoints and marks have fixed uniform gauges. On the other side $a_{T,L}\le \sum_{j=0}^2\binom2j W_{N-2}(L-j)$ by deleting the first two available slots and the last edge (they have weights at most one). At fixed interior density these three coefficients are comparable by the same toggle bounds. Hence the true first-coordinate transient is at least a constant times $a_{T,L}$; the bounded fixed-point residual cannot offset its divergence in absolute value for either parity of $L$. All formulas still refer to the genuine AR(2) labels at $T-1$ revealed positions. The metric is nonconvolution: its additional current-cosine term gives the nonconstant second harmonic $g(\cos(v+\delta)\cos v-\cos^2 v)$ in the one-lag log row, for irrational $\alpha$.

For every integer $h\ge1$ let $U_h$ be the union of all open parameter neighborhoods on which at some single slot $T\ge h$ the absolute first-coordinate physical residual $|[r_{T,\mathrm{src}}^{(\lfloor\bar c_\alpha T\rfloor)}]_1|$ exceeds $h$. These sets are dense: the preceding construction in an arbitrary open rectangle gives a sufficiently large trial slot with this strict inequality at all integer depths within 2 of $\bar c_{\alpha_N}T$. At fixed finite $T$ each actual finite-depth residual is continuous in rotation and phase for a fixed depth; all row denominators are positive. The averaged critical speed is continuous. Thus an open neighborhood of the trial inherits the strict inequality even if the floor jumps there. Each $U_h$ is open by definition. Intersect these open dense sets, the open dense requirements $\bigcup_{q\ge h,\ b\in\mathbb Z}\{|\alpha-b/q|<q^{-h}\}$ for every $h$, and the complements of each rational rotation. Baire's theorem on the open cylinder gives a common pair $(\alpha,\theta)$. This pair and the already fixed $g$ specify one limit system. Its $\alpha$ is Liouville, and now $\bar c_\alpha$ is precisely its true pressure crossing. Membership in every $U_h$ proves the infinite limsup of the absolute first coordinate for this same fixed pair, hence of the Euclidean norm in (1). The convergent-denominator critical subsequence in §3 of `critical_saddle_v01.md` gives the zero liminf for this same pair. This establishes (1).

The existence statement makes no effective numerical identification of the final real pair. The pressure and the finite trial limit were continuously extended through rationals to construct open sets; the actual conclusion is at one fixed irrational orbit with its own fixed critical slope.
