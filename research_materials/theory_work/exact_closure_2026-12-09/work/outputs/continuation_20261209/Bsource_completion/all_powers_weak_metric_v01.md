# All sublinear powers at every late slot for a nonconvolution zero-DC rotation

Author `/root/research_source_04`. Candidate new physical subtheorem for B3.3-paths, B3.4 and B3.6. Fix a circle rotation by $\alpha$ satisfying $|1-e^{2\pi i n\alpha}|^{-1}\le D(1+|n|)^\sigma$ for $n\ne0$. For example one may take any quadratic irrational. Write $z(v)=(x(v),x(v-\alpha))$, $x(v)=(\cos 2\pi v,\sin 2\pi v)$, $v_j=\theta+(j-1)\alpha$, $y_j=x(v_j+\alpha)$, and $G=g\operatorname{diag}(2,1,1,1)$ in current/previous order. The real conservative AR(2) is $x_{j+1}=2\cos(2\pi\alpha)x_j-x_{j-1}$, on its genuine adjacent state. Its actual row is nonconvolution for every $g>0$ because the extra current cosine term in the one-step log row is nonconstant. Every physical linear coordinate has zero Haar mean.

**Theorem.** There exists $g_0(\alpha)>0$ such that for each fixed $0<g<g_0(\alpha)$, each fixed initial $\theta$, $c>0$ and $0<\beta<1$, the original signed vector residual at $L_T=\max(1,\lfloor cT^\beta\rfloor)$ satisfies $\|r^{(L_T)}_{T,\mathrm{src}}\|\to\infty$ at **all** sufficiently late slots in the sense of an infinite limit. More generally this holds for any integer path $L=L_T$ with $L/T\to0$ and $L/\log T\to\infty$. No plateau selection is used. The smallness in the theorem concerns a fixed genuine SPD metric; it is never taken to zero along the depth schedule. The proof finds a nonvanishing small-fugacity signed entrance for this particular physical family.

## 1. The generating function at an actual terminal slot

Identify the two real output coordinates with one complex number, so its modulus is precisely the physical Euclidean norm. Use $u(v)=z(v)^\top Gz(v)$, $w(v)=G^{1/2}z(v)$, $k(d,j)=\exp(-\|w(d)-w(v_j)\|^2/2)$ for real angles, and $h(v)=e^{-u(v)/2} e^{2\pi i(v+\alpha)}$. The squared norm in analytic extensions is continued by the bilinear polynomial. The lower-triangular strict $H$ has entries $e^{u(v_t)/2}k(v_t,j)e^{-u(v_j)/2}$ for $j<t$. With $N=T-1$, complex activity $x$ and transfer $(P_j f)(d)=f(d)+xk(d,j)f(v_j)$, set
$$
 A_N(x)=(P_N\cdots P_1\,1)(v_T),\qquad
 B_N(x)=(P_N\cdots P_1\,h)(v_T).                                 \tag{1}
$$
Expanding the product selects subsets of $[1,N]$ with a terminal edge to $v_T$ and Gaussian weights. $B_N$ marks each nonempty subset by $h$ at its first selected site, and the empty subset by $h(v_T)$. The actual recursion $r^{(L)}=\sum_{j=0}^L(-1)^j H^j y$ consequently gives the exact identity
$$
 (-1)^L r_{T,\mathrm{src}}^{(L)}
       = e^{u(v_T)/2}[x^L]\frac{B_N(x)}{1+x}.                    \tag{2}
$$
The function on the right is analytic on $|x|<1$. The factor $1/(1+x)$ restores all lower powers and their actual signs.

## 2. The backward row functional down to small activity

Choose once a positive angular strip width $\rho$. Parametrize all real query and observation positions by base real coordinates and simultaneously translate them by a complex $\xi$, $|\operatorname{Im}\xi|<\rho$. For this fixed trigonometric orbit and metric shape, every edge in these coordinates obeys $|k-1|\le C_\rho g$ uniformly in the real parts, all histories and queries, for $0<g\le1$. Also $h-e^{2\pi i(\cdot+\alpha)}=O_\rho(g)$ in supremum norm. The kernel is invariant under simultaneous half-turn and $h$ changes sign under it.

A backwards terminal evaluation is a probability measure $\mu$ on the unshifted real query circle at positive real activity, and a complex measure of total mass one in its continuation. Starting at $\delta_{v_T}$, each previous index $j$ changes the normalized functional on initial shapes by
$$
 {\cal M}_j\mu=\frac{\mu+x m_j(\mu)\delta_{v_j}}{1+x m_j(\mu)},\qquad
 m_j(\mu)=\int k(d,j)\,d\mu(d).                                   \tag{3}
$$
This follows by applying $\mu$ to $P_jf$ and dividing by its value on 1. Under joint complex translation both evaluation Dirac masses here stay at their real base coordinates; the data in $k,h$ are translated. In this convention complex operations act on ordinary measures on a fixed real circle.

There are fixed $\varepsilon,x_0,b>0$ such that for all sufficiently small $g$, all $0<|x|<x_0$ with $|\arg x|<\varepsilon$, and all allowed translations, (3) preserves $\|\mu\|_{\rm TV}\le4$, $\mu(1)=1$, and contracts differences of two such measures by $1-b|x|$. Here total variation is the usual complex-measure norm. Indeed $m_j(\mu)=1+O(C_\rho g)$ uniformly on that ball. Taking the angle sector and $g$ sufficiently small gives $|1+x m_j(\mu)|\ge1+0.8|x|$ and $|m_j(\mu)|\le1.1$. The updated norm is at most $(4+1.1|x|)/(1+0.8|x|)\le4$. In a difference of updates the contribution of the input difference with fixed denominator has norm at most $\|\mu-\nu\|/(1+0.8|x|)$. The other contribution is
$$
 \frac{x(m_j(\mu)-m_j(\nu))(\delta_{v_j}-\nu)}
      {(1+x m_j(\mu))(1+x m_j(\nu))}.
$$
Since $\mu-\nu$ has total mass zero, $|m_j(\mu)-m_j(\nu)|\le C_\rho g\|\mu-\nu\|$. These inequalities give the stated contraction after shrinking $g,x_0$ if needed, with constants independent of $x,N$.

For a starting phase $v$ write $\lambda_v$ for the infinite-future limit of the normalized measure after composing all future maps backwards. In absolute real coordinates consecutive initial phases correspond to discarding one site. Existence, query-independence and terminal error $O(e^{-bN|x|})$ follow from contraction, since any two continuations after the common $N$ steps enter with total variation distance at most 8. In the complex-translation convention these conclusions hold with the same bounds. The evaluations on $k,h$ are analytic in $\xi$ and $x$ locally on these domains: every finite update is rational in nonzero denominators with analytic kernel and test, and the infinite limit is locally uniform. Only the scalar evaluations need analyticity in the initial phase; a moving Dirac measure is not asserted to be analytic in total variation. Set
$$
 R(v,x)=\lambda_v h,\qquad D(v,x)=\lambda_{v+\alpha} k(\cdot,v).
$$
Using absolute coordinates, or translating a common base orbit for analytic evaluations, gives $D=1+O_\rho(g)$ and $R=O_\rho(1)$ on the fixed strip for all the small complex activities. The half-turn covariance makes $D(v+1/2,x)=D(v,x)$ and $R(v+1/2,x)=-R(v,x)$. Applying (3) at the very first site gives the scalar identity
$$
       (I-S)R=xD(h-R),\qquad (Sf)(v)=f(v+\alpha).                 \tag{4}
$$
The finite initial-shape ratio differs from this scalar by $B_N(x)/A_N(x)-R(\theta,x)=O(e^{-bN|x|})$. All finite denominators in the sector are nonzero, since $A_N(x)$ is exactly the product of the successive factors $1+x m_j(\mu)$ of (3).

## 3. A uniform signed entrance of order one

On zero-mean analytic functions of $v$, $(I-S)^{-1}$ is bounded from the supremum norm on a strip to the supremum norm on any strictly smaller strip: divide Fourier mode $n\ne0$ by $1-e^{2\pi i n\alpha}$ and sum the exponentially weighted polynomial losses. The mean vanishes in every application below because $D$ is even under a half-turn and $h,R$ are odd. First apply this bound in (4) on the wide strip to deduce $\|R\|_{\rho/2}\le C|x|$. Apply it again on that smaller strip and use $D h=e^{2\pi i(v+\alpha)}+O_\rho(g)$, obtaining on the real line, uniformly in small complex activities in the sector,
$$
 R(v,x)=x\left[\frac{e^{2\pi i(v+\alpha)}}{1-e^{2\pi i\alpha}}
                              +O_\alpha(g+|x|)\right].             \tag{5}
$$
Thus $|R(v,x)|\asymp_\alpha |x|$ for real small $x>0$ after choosing $g_0(\alpha)$ sufficiently small. The bound $R(v,x)=O_\alpha(|x|)$ throughout a uniform complex sector also gives $\partial_{\log x}R(v,x)=O_\alpha(|x|)$ on a smaller sector by Cauchy's formula on a fixed disk of relative log activity. The leading nonzero term used both genuine output coordinates together. These estimates prove the small-activity continuation needed below rather than relying on an entrance theorem on compact positive tilt sets.

## 4. Gaussian scale and the entire characteristic circle

For real $0<x<x_0$ give each subset its positive weight in (1), tilted by $x^{|S|}$. Write $K=|S|$ and $V=\operatorname{Var}K$. The degree-$N$ polynomial $A_N$ has all positive coefficients from degree 0 through $N$, and the mean increases strictly from 0 to $N$ as the activity runs from zero to infinity. For each $N,L$ in the theorem choose the unique $x$ with mean $L$. The toggle odds for one site are in $[a^2x,x/a]$ uniformly over all other sites, with $a=\inf k>0$. Consequently $x\asymp L/N\to0$ and $Nx\asymp L\to\infty$. The log of $A_N(xe^z)$ on a fixed disk $|z|<\varepsilon'$ is bounded by $C N x$ using the sum of the logs of the factors in (3), each $O(x)$ there. All fixed-order derivatives in log activity are therefore $O(Nx)$ on a smaller disk, including the variance and third derivative.

For unmarked or first-index-marked subsets the characteristic bound is, with constants independent of $N,x$ on this path,
$$
 \frac{|A_N(xe^{i\varphi})|}{A_N(x)}\le e^{-cNx\sin^2(\varphi/2)},\qquad
 \frac{|B_N(xe^{i\varphi})|}{A_N(x)}\le C e^{-cNx\sin^2(\varphi/2)}.       \tag{6}
$$
To prove it use blocks of length $m=\lceil1/x\rceil$ and disjoint triples of blocks, keeping the middle block of each triple unrevealed. Ignore a remainder of fewer than $3m$ sites (reveal it). Conditional on the other sites, if both flanking blocks are occupied, the central count is independent of all other unrevealed blocks: the nearest flanking occupied slots fix its two boundary edges. Its status cannot change the first mark, since the left flank contains an occupied site. For any external configuration the mass of the all-empty central block is at least $(1+x/a)^{-m}\ge c_0>0$ by sequential conditioning from the site bounds. Relative to that empty mass the unspecified size-one central patterns have total weight at least $ma^2x$, so the probability of exactly one is at least $c_1>0$. These statements hold after conditioning on successful flanks, and at a successful block even after leaving other central blocks unconditioned. If an integer variable has probabilities at least $c_0,c_1$ at 0 and 1, the squared characteristic modulus is bounded by $1-2c_0c_1(1-\cos\varphi)$. Thus each successful block supplies a factor at most $1-c_2\sin^2(\varphi/2)$. Integrate them out after revealing flanks and any unsuccessful middle blocks. The integer count left over has unit-modulus phase, and the physical test at the first index is uniformly bounded. For mark-free weights there is no prefactor. The conditional probability a specified flank is occupied is at least $1-(1+a^2x)^{-m}\ge c_3>0$ even conditioning on previous successes or failures elsewhere, by the one-site lower odds and iterated conditioning. Both flanks succeed with conditional probability at least $c_3^2$. Repeated conditioning bounds the expected factor by $(1-c_2 c_3^2\sin^2(\varphi/2))^{\lfloor N/(3m)\rfloor}$ for either case, with the fixed mark bound when present. This proves (6) since $Nx\to\infty$. The mark-free estimate has prefactor one; comparing its quadratic Taylor terms at zero gives $V\ge c' Nx$. Hence $V\asymp L$.

## 5. Coefficient extraction for the signed physical residual

Use the circle of radius the foregoing real optimizer $x$. After factoring out $A_N(x)x^{-L}$, the Cauchy integrand is
$$
 e^{-iL\varphi}\frac{A_N(xe^{i\varphi})}{A_N(x)}
       \frac{B_N(xe^{i\varphi})/A_N(xe^{i\varphi})}{1+xe^{i\varphi}}
$$
on the small sector arc where the ratio is defined. On $\varphi=u/\sqrt V$ at fixed real $u$, the first two factors together tend to $e^{-u^2/2}$ by the centered log expansion with cubic error $O(Nx|\varphi|^3)$. Divide the remaining product by $R(\theta,x)/(1+x)$. It tends to 1 at each fixed $u$ by the finite-terminal error, (5) and its log derivative bound. Indeed $e^{-bNx}=o(x)$ because $L/\log T\to\infty$; the same relative bound holds at complex activities in the small arc. On that whole arc the divided mark is bounded by a fixed constant, since $R=O(x)$, $|R(\theta,x)|\ge c x$ and the true terminal error is $o(x)$. The unmarked (6) then supplies a Gaussian majorant in $u$, using $V\asymp Nx$ and $\sin^2(\varphi/2)\ge C\varphi^2$ for $|\varphi|\le\pi$. On the remaining arc $|\varphi|\ge\varepsilon''>0$, use (6) directly for $B_N$ and $|1+xe^{i\varphi}|^{-1}\le(1-x)^{-1}$; after the same division and the $\sqrt V$ rescaling the bound is $C\sqrt L\, e^{-c' L}/x=o(1)$ by $L/\log T\to\infty$. Dominated convergence and (2) now give the relative complex equivalent
$$
 (-1)^L r_{T,\mathrm{src}}^{(L)}
  =e^{u(v_T)/2}\frac{A_N(x)x^{-L}}{\sqrt{2\pi V}}\,
                  \frac{R(\theta,x)}{1+x}(1+o(1)).                \tag{7}
$$
Since $A_N(x)\ge1$ and (5) gives $|R|\ge c x$, its magnitude is bounded below by a fixed positive multiple of $x^{1-L}/\sqrt L$, which tends to infinity. This proves the all-slot statement for every stated schedule, in particular across the former power threshold through every fixed $\beta<1$ on this genuine signed nonconvolution family.

The proof uses the even/odd symmetry, the two-coordinate complex representation, fixed Diophantine rotation and sufficiently small actual scale. General metrics, arbitrary physical targets, Liouville angles and the endpoint $L/T\to c>0$ are not consequences of this small-fugacity result.
