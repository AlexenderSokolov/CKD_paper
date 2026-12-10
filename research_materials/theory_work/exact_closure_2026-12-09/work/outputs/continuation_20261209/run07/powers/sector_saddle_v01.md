# Specified-phase physical source failure for every power above two thirds

Author `/root`, 2026-12-10. Scoped result for B3.3-paths, B3.4, B3.6. All constants may depend on the one fixed physical system and schedule. A claim of mathematical acceptance requires two independent nonauthor reviews.

## 1. Statement

Take the original real conservative compact finite-frequency AR(2), true adjacent initial pair, true readout \(y=Bz\), fixed actual SPD metric \(G\), zero initial prediction, unit gain, source normalization and \(N=T-1\) released labels. No arithmetic hypothesis or actual isometry is imposed. With every **specified fixed** initial phase on every component and every fixed \(c>0,\ 2/3<\beta<1\), let \(L_T=\max(1,\lfloor cT^\beta\rfloor)\). If the physical label on its actual orbit is not identically zero, then
\[
 \boxed{\displaystyle \limsup_{T\to\infty}
 \frac{\log\|r^{(L_T)}_{T,\mathrm{src}}\|}{L_T\log(T/L_T)}=1.}       \tag{1}
\]
In particular every fixed finite tolerance fails at unboundedly many slots. The zero-label case has identically zero residual. We allow an infinity of exact zeros of the real entrance accumulating at zero. We need no uniform bound away from such zeros, and prove no claim at \(\beta=2/3\) by this method.

The mechanism is that the physical scalar entrance relative to a positive reference extends boundedly to every strictly smaller sector of the right half-plane at zero. A nontrivial bounded analytic function there has some good real points on every small multiplicative interval. The true discrete saddle mesh reaches these points at a precision much finer than the width of the coefficient integral.

## 2. Transfer and a nontrivial scalar

On the true compact phase closure \(X\), with Haar probability \(m\) and dense step \(\omega\), put \(v_j=v+(j-1)\omega\), \(w=G^{1/2}z,\ u=\|w\|^2,\ f=e^{-u/2}\Phi(w)\) where \(\Phi(w)=\bigoplus_{n\ge0} w^{\otimes n}/\sqrt{n!}\). Thus \(\|f\|=1\) and \(k(d,v)=\langle f(d),f(v)\rangle=\exp(-\|w(d)-w(v)\|^2/2)\in[a,1]\) for a fixed \(a>0\). Real scalar evaluations are extended complex linearly. Choose a real unit output direction with nonzero \(h=e^{-u/2}y_{\rm dir}\) on this orbit. Then \(h(d)=\langle f(d),b\rangle\) with a fixed real first-degree vector \(b\), since \(y_{\rm dir}\) is linear in \(w\).

For \(U_j(x)g(d)=g(d)+x k(d,v_j)g(v_j)\), let \(A_N,B_N,G_N\) denote \(U_N\cdots U_1\) at query \(v_{N+1}\) applied respectively to \(1,h,g\), where \(g\) will be a strictly positive continuous reference. Selecting subsets in chronological order gives
\[
 (-1)^L r^{(L)}_{T,\mathrm{src,dir}}
   = e^{u(v_T)/2}[x^L]\, B_N(x)/(1+x).                         \tag{2}
\]
Indeed the selected first site contributes the physical \(h\), every edge contributes \(k\), and division by \(1+x\) restores all earlier strict-past powers with their actual signs. The empty term is \(h(v_T)\).

We use the accepted small-sector and count estimates of Bsource_run06/perron_mean_arithmetic_free_v01 §2 (its (4), (6), (7) and the indicated underlying proofs). In a fixed sufficiently narrow complex sector at zero, for \(j=h,g\) the corresponding marked-to-unmarked ratio is
\[
 R_j(x)+O(e^{-\delta N|x|}),
\]
with \(R_j\) bounded analytic, uniformly in the query. These estimates apply to the analytic reference below, and on the real axis \(R_g\ge\min g>0\), hence also \(|R_g|\ge\min g/2\) in a smaller sector by Cauchy in log coordinates.

For clarity \(R_h\) cannot vanish identically near zero even at the specified phase. The normalized ratio extends real analytically along the positive axis. This follows from the positive-tilt anchored contraction in Bsource_general/signed_entrance_v01, section on real contraction. Here the numerator starts with the bounded mark \(h\) and evolves homogeneously. At each fixed positive tilt the normalized Markov updates share mass at least \(x a^2/(1+x a^2)\) at the updated site. Their complex continuations about that tilt contract oscillation by a fixed factor below one by the anchored-array argument there, so the ratio tends locally uniformly to an analytic limit. This argument applies to the present mark directly, without identifying it with a fixed-point-subtracted mark.

Let \(s\) be the first site with \(h(v_s)\ne0\), which exists by density. For real \(x>0\), let \(W_j\) be the unmarked mass of paths whose first site is \(j\). Prepending \(s\) and any intervening subset to paths starting at \(j>s\) gives \(W_s\ge xa(1+xa)^{j-s-1}W_j\). Thus \(\sum_{j>s}W_j/W_s\le(1+xa)/(xa)^2\). Also \(W_s/A_N\) is bounded below for fixed \(x,s\) by \(\min\{xa^2/(1+xa^2),a/(a+x)\}^s\) for \(N\ge s\), by conditioning the first \(s\) bits using the insertion odds \([xa^2,x/a]\). The empty mass fraction is at most \((1+xa)^{-N}\). For one large fixed positive \(x\), the first mark therefore dominates all later marks in the limit. Analytic uniqueness proves the assertion.

## 3. A wide sector for the quotient

Use the Hilbert space closed span of the real \(f(d)\), complexified, projecting \(b\) onto it. Put \(P(d)=f(d)f(d)^*\), \(S=\int P\,dm\). This compact positive operator has a simple leading eigenvalue \(\lambda>0\) separated from the complement by \(\eta>0\), and a unit real eigenvector \(e\) for which \(g(d)=\langle f(d),e\rangle\) has strictly positive minimum. Indeed the evaluation map \(Jb(d)=\langle f(d),b\rangle\) satisfies \(J^*J=S\) and \(JJ^*\) has strictly positive kernel \(k\). A real top eigenfunction has constant sign by the absolute-value Rayleigh test, is strictly positive after orientation by the eigen-equation, and simplicity follows by orthogonality. The nonzero spectra with multiplicities agree by applying \(J,J^*\). The reference is analytic since \(f\) is analytic on a strip from the finite trigonometric representation and convergent Fock series.

We show that \(F=R_h/R_g\) extends to a bounded holomorphic function on each
\[
 0<|x|<x_0(\theta),\qquad |\arg x|<\theta<\pi/2.                \tag{3}
\]
The two marked products are evaluations of the **same** ordered factors \(I+xP(v_j)\) acting on \(b,e\). For small \(x\) take \(n=\lceil1/|x|\rceil\). Uniformly over all starts and all lengths \(0\le l\le n\), their product \(D_l\) satisfies
\[
 \|D_l-\exp(lxS)\|=o(1).
\]
Indeed block averages of \(P\) converge to \(S\) in operator norm uniformly in start, by uniform approximation by finite character sums on the true compact group and the geometric series for each nonconstant character. Divide into blocks of size \(m_x=\lfloor |x|^{-1/2}\rfloor\). The error on a full block is \(o(m_x|x|)+O(m_x^2|x|^2)\) by retaining the first-order sum. An incomplete block costs \(O(m_x|x|)\). All products over length at most \(n\) are bounded by \(e^{n|x|}\), so telescoping proves the claim.

For a full block divide by \(\exp(nx\lambda)\). In \(e\oplus e^\perp\) the resulting matrix has entries
\[
 \begin{pmatrix}1+O(\epsilon)&O(\epsilon)\\ O(\epsilon)&D\end{pmatrix},
 \qquad\|D\|\le e^{-\eta\cos\theta}+O(\epsilon),\qquad\epsilon=o(1),
\]
in operator norms. For a partial block the same bound holds with \(1\) in place of \(e^{-\eta\cos\theta}\). Normalize the evolving reference after each full block to \(e+z_j\), \(z_j\perp e\). Then \(z_0=0\) and \(\|z_j\|\le C_\theta\epsilon\) by induction, since the scalar divisor \(s_j\) is \(1+O(\epsilon)\) and the transverse recurrence has contraction strictly below one plus forcing \(O(\epsilon)\). Normalize the evolving \(b\) by the *same* accumulated divisors and exponential factors. Write it as \(a_j(e+z_j)+d_j\), \(d_j\perp e\). If the block top-right row is \(r\), then
\[
 a_{j+1}-a_j=r d_j/s_j,\qquad d_{j+1}=(D-z_{j+1}r)d_j/s_j .
\]
Consequently \(\|d_j\|\le q^j\|b\|\) for fixed \(q<1\), and \(a_j\) converges with a uniformly bounded geometric tail. The partial last block maps the reference, after removing its scalar exponential, to \(e+O_\theta(\epsilon)\), with evaluation bounded away from zero at every query. Its operator norm after that division is bounded. Hence \(B_N/G_N\) has no denominator zero here and approaches the limit of \(a_j\) with error \(O(q^{\lfloor N/n\rfloor})\). The products are holomorphic in \(x\), and this convergence is locally uniform. The block length depends on the point only for the estimate. The limit agrees on the positive axis with \(R_h/R_g\), proving (3) and nontriviality.

## 4. Selecting real activity despite zeros

Write \(b_*=\beta/(1-\beta)>2\) and choose \(1<p<p'<b_*/2\). We prove the following quantitative selection. For every sufficiently small \(r>0\) there is an \(s_*\) in a fixed compact real interval about zero, with \(x_*=r e^{s_*}\), such that
\[
 \log|F(x_*)|\ge-C r^{-p}\log(1/r),\qquad
 |F(r e^z)/F(x_*)|\le\exp(C r^{-p}\log(1/r)|z-s_*|)           \tag{4}
\]
for complex \(z\) in a fixed small disk about \(s_*\). Moreover on \(|z-s_*|\le r^{p'}\) the ratio tends uniformly to one.

Here are details. Choose a sector wider than \(\pi/(2p)\) in half-angle. Divide \(F\) by a fixed positive constant so that its modulus is at most one there. In the right half-plane set \(H(\zeta)=F(\zeta^{1/p})\) with the principal power and this scaling understood. Choose \(a_0>0\) so small that the disk \(|\zeta-a_0|<a_0\) lies in the domain and \(H(a_0)\ne0\). By the circle mean inequality for \(\log|H|\), the integral of \(-\log|H|\) in angle on the circle of radius \(a_0-r^p\) about \(a_0\) is at most \(-2\pi\log|H(a_0)|\). The arc about its leftmost point with angular half-width \(c_1 r^p/a_0\) has a point where this negative log is \(O(r^{-p})\). Choosing \(c_1\) small puts its image in coordinates \(z=p^{-1}\log(\zeta/r^p)\) at \(|z_0|\le d\) for a fixed small \(d>0\). We choose \(d\) first so \(|z|\le10d\) lies in the log-sector chart, uniformly for small \(r\).

Let \(J(z)=F(r e^z)\) with the same scaling. In the disk centered at \(z_0\) of radius \(8d\), Jensen's formula gives at most \(C r^{-p}\) zeros within \(6d\), with multiplicity (each costs at least \(\log(8/6)\)). Equivalently this follows by dividing out the disk Blaschke factors and comparing the center value. Choose \(R\in[5d,6d]\) avoiding boundary zeros. Factor \(J\) in that disk as the product of its \(m\le C r^{-p}\) disk Blaschke factors and a zero-free analytic function \(J_0\) of modulus at most one, by the maximum principle. Then \(-\log|J_0(z_0)|\le C r^{-p}\). On \(|z-z_0|\le3d\) both \(-\log|J_0|\) and the modulus of the logarithmic derivative are \(O_d(r^{-p})\), by the Poisson formula for the nonnegative harmonic negative log and differentiation of its kernel at positive distance from the boundary.

For the zeros \(a_i\) in this factorization, remove intervals of radius \(c_2/(m+1)\) about their real parts from \([-d/2,d/2]\), with \(c_2\) sufficiently small. At least half the interval remains. The integral of \(\sum_i |s-a_i|^{-1}\) on the remainder is \(O_d(m\log(m+2))\), by integrating the reciprocal distance to each real part. Choose \(s_*\) there with this same bound up to a fixed factor. Each disk factor is at least \(c_d/(m+1)\) in modulus at \(s_*\), giving the first inequality of (4) after restoring the constant. For \(|z-s_*|\le d\), each numerator ratio is bounded by \(1+|z-s_*|/|s_*-a_i|\). Each denominator has uniformly bounded logarithmic derivative there, as follows from the factor
\[
 \frac{R(z-a_i)}{R^2-\overline{(a_i-z_0)}(z-z_0)} .
\]
Multiplication proves (4). When \(|z-s_*|\le r^{p'}\) the individual numerator increments divided by their base values have sum \(o(1)\), so the ratios converge uniformly to one, including their arguments. This works also for \(m=0\).

## 5. The actual integer schedule reaches the selected points

Let \(x_T\) be the positive tilt for the unmarked \(A_N\) with mean count \(L_T\). For all large \(T\) it exists uniquely since the polynomial has positive coefficients at every degree and \(0<L_T<N\). The toggle bounds give \(x_T\asymp L_T/N\). At each small positive \(x\), for a fixed terminal query \(d\) write \(\mu_i(d)=\partial_{\log x}\log (U_i\cdots U_1 1)(d)\). Direct differentiation gives
\[
 \mu_i(d)=(1-p_i(d))\mu_{i-1}(d)+p_i(d)(1+\mu_{i-1}(v_i)),
 \quad c_3 x\le p_i(d)\le C_3 x .
\]
Indeed the ratio of maximum to minimum of the previous unmarked array is at most \(1/a\) by its final edge, and \(p_i\) is its added summand divided by the new value. Subtracting the common mass \(c_3x\) at \(v_i\) shows
\(\operatorname{osc}\mu_i\le(1-c_3 x)\operatorname{osc}\mu_{i-1}+C_3 x\), hence the oscillation is bounded independently of \(i,x\). The displayed recursion then bounds any consecutive mean difference, even with a change of query, by a constant. The floor schedule changes by at most one eventually. At \(x_T\) the next mean therefore misses its prescribed value by \(O(1)\). Along the log interval between \(x_T\) and \(x_{T+1}\) all means of the next array are \(L_T+O(1)\) by monotonicity. The small-tilt variance bound \(V\asymp Nx\asymp L_T\) on this interval follows from the guarding-block estimate in Bsource_completion/all_powers_weak_metric_v01 §4 (or the bound at \(x_{T+1}\) and the uniform third derivative \(O(Nx)\) in a fixed neighborhood, integrating first over a short fixed log interval). Consequently
\[
 |\log x_{T+1}-\log x_T|\le C/L_T .                            \tag{5}
\]
For the parenthetical argument, the variance at the exact next tilt is at least \(cL_T\), so throughout a sufficiently small fixed log interval about it the derivative bound keeps variance at least \(cL_T/2\). A mean within \(O(1)\) must be inside that interval for large \(T\).

Since \(x_T\to0\), choose an eventual downward crossing of \(x_*\) for every small \(r\). No monotonicity of the tilt sequence is needed. By (5) at the later slot of the crossing,
\[
 x_T\asymp r,\qquad L=L_T\asymp r^{-b_*},\qquad
 |\log(x_T/x_*)|=O(1/L).                                      \tag{6}
\]
These are genuine, unbounded slots of the original schedule. In particular (4) applies at the exact saddle with a relative error \(o(1)\).

## 6. Signed coefficient at those slots

Use \(x=x_T\), \(V=\partial_{\log x}^2\log A_N(x)\asymp L\). We prove the relative scalar asymptotic
\[
 [z^L]\frac{B_N(z)}{1+z}
 =
 \frac{x^{-L} A_N(x)}{\sqrt{2\pi V}}
 \frac{R_g(x) F(x)}{1+x}\,(1+o(1)).                            \tag{7}
\]
In the coefficient integral on \(z=x e^{it}\) the centered unmarked factor
\(e^{-iLt} A_N(xe^{it})/A_N(x)\) tends to \(e^{-s^2/2}\) at \(t=s/\sqrt V\) for each fixed real \(s\), by the uniform \(O(Nx)\) third derivative of its logarithm. Its modulus on the circle is bounded by \(\exp(-c_4 L\sin^2(t/2))\). The same modulus bound up to a constant holds for \(B_N(xe^{it})/A_N(x)\). These are exactly the unmarked and bounded-first-mark estimates cited in §2.

In a sufficiently small fixed arc the marked-to-unmarked ratio equals \(R_g(xe^{it})F(xe^{it})+O(e^{-\delta Nx})\). The latter error divided by \(|F(x)|\) tends exponentially to zero by (4),(6) since \(p<b_*\). The \(R_g\) ratio is bounded and tends to one at the stated local scale by Cauchy estimates and the positive lower bound. The same holds for \((1+x)/(1+xe^{it})\). The remaining \(F\) ratio tends to one for each fixed \(s\) since \(p'<b_*/2\). On that entire small arc it has modulus at most
\[
 C\exp\!\big(C r^{-p}\log(1/r)(|t|+L^{-1})\big)
 \le C'\exp(o(1)|s|).
\]
The Gaussian bound now supplies an integrable majorant after scaling. On the rest of the circle the normalized contribution is bounded by \(C\sqrt L\,e^{-c_5 L}/|F(x)|=o(1)\) using the marked estimate directly. This proves (7) by dominated convergence and preserves both the true sign and the true lower powers.

Finally \(1\le A_N(x)\le(1+x)^N\), and \(-\log x=\log(T/L)+O(1)\). Equations (2),(4),(6),(7) give the lower bound \(L\log(T/L)-O(L)\) for the log norm at these slots. At every late slot the absolute path sum is bounded by \(C^{L+1}(L+1)(eT/L)^L\) because \(L=o(T)\). This proves (1).

The proof does not change any frequency, metric or phase between witnessing slots. The exponent \(2/3\) is the threshold of the derivative estimate used here. No lower bound on the range of other proof methods, all-slot assertion, or full parent closure follows.

