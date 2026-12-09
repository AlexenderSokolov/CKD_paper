# A-L2.3. An all-integer lower bound from curved Bessel mass levels

Author `/root/review_aexp_band10`. New theorem, pending two nonauthor reviews. The original question SHA-256 is `545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5`.

**Theorem.** Fix a nonempty frozen two-frequency class \(\mathfrak F_2(\mathcal P)\) of task §10.1, with \(\|h\cdot\alpha\|_{\mathbb R/\mathbb Z}\ge\kappa\|h\|_\infty^{-\sigma}\) for all nonzero integer pairs. Keep each member's actual \(G\), AR(2), unit-gain one-pass source, physical \(W_g\), zero initialization and chronological labels. Put \(V=\|W_g\Pi_S\|_{\rm HS}>0\), \(D_N=\|W_N-W_g\Pi_S\|_{\rm HS}\), \(Y_N=ND_N^2/V^2\), \(X=M_N=\log N/\log\log N\) for large integers. There are \(c>0,N_0\) depending only on the fixed parameters such that every such member and every integer \(N\ge N_0\) satisfy
\[
 Y_N\ \ge\ c\,\frac{X^{1+d}}{(\log X)^3},\qquad
 d=\min\{1/2,2/(\sigma-1)\}.                                      \tag{1}
\]
Nonemptiness of the arithmetic contract forces \(\sigma\ge2\) by circular pigeonholing. If \(V=0\), the original visible error is identically zero. In particular the original fixed A1 radical member has \(\sigma=3\), so its lower logarithmic exponent is at least \(3/2\). The previously accepted attainable upper limit is 2. This result does not determine the critical upper endpoint, the exact lower exponent, or the family supremum for every parameter tuple.

## 1. Physical lower interface

Write \(s_i=r_i^2/2\), \(E=\{0,\pm e_1,\pm e_2\}\), \(\zeta_k=e^{2\pi i k\cdot\alpha}\), and use the actual coefficients \(v_a\) of the five-point physical numerator. The full spectral theorem and the archived near-pole comparison (3)–(4) in `A_L2_A1_fixed_orbit_lower_envelope_failover.md` apply uniformly in the frozen class. Choose \(a\in E\) maximizing \(\|v_a\|^2/p_a\), so \(\|v_a\|^2/p_a\ge V^2/5\). If distinct indices \(k\) have \(K=\|k\|_\infty\asymp X\), chord distance \(t_k=|\zeta_k-\zeta_a|\ll K^{-\gamma}\) for a fixed \(\gamma>0\), and \(Np_k t_k^2\le C\), that interface yields
\[
 Y_N\ge c_1\sum_k Np_k,\quad
 p_k=e^{-2(s_1+s_2)}I_{|k_1|}(2s_1)I_{|k_2|}(2s_2).                 \tag{2}
\]
Indeed \(\delta_k\sim p_k t_k^2/p_a^2\) and \(\delta_k\|B_{\rm phys}(z_k)\|^2/V^2\gtrsim p_k\), with a bounded radial damping loss. This is the relative comparison to the true Hardy tail, including possible vector cancellation. The sum in (2) is simultaneous at the specified integer \(N\).

Set \(r=B(\log X)^2X^{-d}\), with a sufficiently large fixed \(B\) selected below. We count \(k\) with \(p_k\asymp(Nr^2)^{-1}\) and \(\|(k-a)\cdot\alpha\|\le r\). All implicit constants below may depend on the frozen class and the two fixed smooth bumps, but not on the individual orbit, the physical choice of \(a\), or \(N\).

## 2. A smooth curved subset of the true mass band

Define \(F_i(t)=(t+1/2)\log t-t-t\log s_i\) for positive real \(t\). On \(k_1,k_2\asymp X\) with positive coordinates, Stirling's bounds and \(1\le I_j(2s)/(s^j/j!)\le e^{s^2/(j+1)}\) imply
\[
 p_k\asymp\exp[-F_1(k_1)-F_2(k_2)] .                                \tag{3}
\]
The radii have positive lower and finite upper bounds. Put \(T=\log(Nr^2)\). On \(x\in[X/4,X/3]\) let \(f(x)\) solve \(F_1(x)+F_2(f(x))=T\) with \(f(x)\in[X/2,X]\). Indeed \(T/(X\log X)\to1\), and \(F_i(Xv)/(X\log X)\to v\) uniformly on compact positive \(v\)-intervals. The signs at \(X/2,X\) are uniform, and \(F_2'>0\) there. Differentiation gives
\[
 f'=-F_1'/F_2',\qquad -f''=(F_1''+F_2''(f')^2)/F_2'
           \asymp 1/(X\log X),\qquad |f'|\le2.                     \tag{4}
\]
Here \(F_i'=\log(t/s_i)+1/(2t)\) and \(F_i''=1/t-1/(2t^2)\). Each fixed higher derivative of \(f(Xv)/X\) is bounded on this interval. To see this, divide the implicit equation by \(X\log X\). The rescaled defining functions have all fixed derivatives bounded on \([1/4,1]\) and the derivative in the dependent variable stays above \(1/2\). Repeated implicit differentiation gives the claim, uniformly.

Choose fixed nonnegative, nonzero smooth bumps \(\psi\) supported strictly inside \((1/4,1/3)\) and \(\phi\) supported strictly inside \((-1,1)\), both bounded by 1. Set \(w=1/\log X\) and
\[
 W(x,y)=\psi(x/X)\phi((y-f(x))/w),
\]
extending by zero. The mass integral is \(Xw\int\psi\int\phi\). All integer points in its support have the desired true mass in (3), since \(F_2'=O(\log X)\) and the vertical displacement is at most \(w\). Thus our window is explicitly contained in a fixed-factor true mass band.

## 3. Fourier control of the curved strip

Use \(e(t)=e^{2\pi i t}\), Euclidean length \(|\xi|\), and the Fourier transform with \(e(-x\cdot\xi)\). Uniformly for \(\xi\ne0\),
\[
 |\widehat W(\xi)|\le C w\sqrt{X\log X}\,|\xi|^{-1/2}(1+w|\xi|)^{-4}.  \tag{5}
\]
In fact its exact transform is \(w\widehat\phi(w\xi_2)\int\psi(x/X)e(-\xi_1x-\xi_2f(x))\,dx\). If \(|\xi_2|\ge|\xi|/4\), (4) gives phase second derivative of fixed sign and magnitude at least \(c|\xi|/(X\log X)\). The elementary second-derivative integral bound gives \(C\sqrt{X\log X/|\xi|}\). Explicitly, when \(|\varphi''|\ge\lambda\), the region \(|\varphi'|\le\sqrt\lambda\) has length at most \(2/\sqrt\lambda\), while integration by parts on each complementary interval bounds the unweighted primitive by \(C/\sqrt\lambda\) since \(1/\varphi'\) is monotone. The bounded total variation of the amplitude preserves that bound. Four integrations by parts on \(\phi\) supply the other factor in (5). If \(|\xi_2|<|\xi|/4\), then \(|\xi_1+\xi_2 f'|\ge(\sqrt{15}/4-1/2)|\xi|\). Scaling by \(x=Xv\), the phase divided by \(X|\xi|\) has all needed bounded derivatives and first derivative bounded away from zero. Five integrations by parts, together with the trivial bound, give \(CX(1+X|\xi|)^{-5}\). For \(|\xi|\le1/X\), (5) exceeds the trivial scale. For larger \(|\xi|\), use \(w\le X\) to obtain (5) from this stronger decay. The implicit constants are uniform even though the mass level depends on \(N,r,s_i\).

For a shift \(u\in\mathbb R^2\), denote its distance to the integer lattice by \(d_u\). Counting lattice points in annuli of unit width gives
\[
 \sum_{m\in\mathbb Z^2}|m-u|^{-1/2}(1+w|m-u|)^{-4}
 \le C(d_u^{-1/2}+w^{-3/2})\quad(d_u>0).                          \tag{6}
\]
Only a bounded number are within distance 1. For annulus \([j,j+1)\), \(j\ge1\), their number is \(O(j+1)\), giving \(O(\sum j^{1/2}(1+wj)^{-4})=O(w^{-3/2})\). For an integer shift omit its central frequency and keep just \(Cw^{-3/2}\).

## 4. The small denominators needed for this count

Put \(\tau=(\sigma-1)/2\) and \(d_h=\operatorname{dist}(h\alpha,\mathbb Z^2)\) for \(h\ge1\). The dual Diophantine contract implies \(d_h\ge c h^{-\tau}\). For a nearest integer vector \(p\) in sup norm, among \((\lceil\sqrt h\rceil+1)^2>h\) pairs in the square there are two with equal dot product with \(p\) modulo \(h\). Their difference \(k\ne0\) has \(\|k\|_\infty\le2\sqrt h\), and \(\|k\cdot\alpha\|\le2\|k\|_\infty\|h\alpha-p\|_\infty/h\). Inserting the frozen lower bound proves the asserted exponent, also in Euclidean distance.

Two distinct positive hits \(d_h,d_{h'}\le z\) have \(d_{|h-h'|}\le2z\), hence their indices differ by at least \((c/(2z))^{1/\tau}\). Thus at most \(1+CH z^{1/\tau}\) indices \(1\le h\le H\) satisfy \(d_h\le z\), and all have \(d_h\ge cH^{-\tau}\). Summing by dyadic \(z\in[cH^{-\tau},1]\) gives
\[
 \sum_{h\le H} d_h^{-1/2}\le C
 \begin{cases}H&\tau<2,\\H\log(2H)&\tau=2,\\H^{\tau/2}&\tau>2.\end{cases}       \tag{7}
\]
The sums are bounded by \(O(H^{\tau/2})+O(H\sum_{j\le\tau\log_2 H+O(1)}2^{j(1/2-1/\tau)})\). This only counts temporal spacings of visits to a small ball and requires no claim that the fixed pair is critically badly approximable.

## 5. Counting angles inside the band and restoring the real error

Periodize a fixed nonnegative smooth bump \(\varphi(t/r)\) of height at most one supported in \((-r,r)\), writing the periodic function as \(G_r\). Its constant Fourier coefficient is \(c_0r>0\), and \(|\widehat G_r(h)|\le C_Jr(1+r|h|)^{-J}\) for any fixed \(J\). For large \(N\) the supports do not overlap under periodization. Poisson summation of the smooth compactly supported \(W\), for each lifted angular harmonic, gives
\[
 \sum_{k\in\mathbb Z^2} W(k)G_r((k-a)\cdot\alpha)
 =\sum_{h\in\mathbb Z}\widehat G_r(h)e(-ha\cdot\alpha)
                      \sum_{m\in\mathbb Z^2}\widehat W(m-h\alpha).   \tag{8}
\]
The term \(h=0,m=0\) is \(c_2rXw\) with \(c_2>0\). The remaining terms in absolute value sum by (5)–(7) to at most
\[
 Cw\sqrt{X\log X}\bigl(w^{-3/2}+A_\tau(r)\bigr),\qquad
 A_\tau(r)=\begin{cases}1&\tau<2,\\\log(2/r)&\tau=2,\\r^{1-\tau/2}&\tau>2.\end{cases}       \tag{9}
\]
Indeed \(\sum_h|\widehat G_r(h)|=O(1)\). To bound the additional small divisors use (7) up to \(\lceil 1/r\rceil\) and on the dyadic blocks above it, with \(J>\tau/2+3\). This also proves absolute summability in (8).

The first error in (9) is \(O(\sqrt X\log X)\). For \(\tau\le2\) the second is no larger, while the main term is \(c_2 B\sqrt X\log X\). Choose \(B\) sufficiently large. For \(\tau>2\), \(d=1/\tau<1/2\). The first error is little-oh of the main term. The second error divided by \(rXw\) is at most \(C\sqrt{\log X/X}\,r^{-\tau/2}=O((\log X)^{1/2-\tau})\), tending to zero. Consequently (8) is at least \(c_3 rX/\log X\) for every large integer \(N\). As both weights are at most one, this is a lower bound on the number of distinct contributing lattice indices. All have \(K\asymp X\), \(t_k\le2\pi r\ll K^{-d/2}\), and \(N p_k t_k^2=O(1)\). Applying (2) gives \(Y_N\gtrsim (rX/\log X)r^{-2}=X^{1+d}/(B(\log X)^3)\), as claimed. This takes the original label at each designated integer, without choosing a parameter or label count after seeing a favorable atom.

## Remaining comparison

The frozen algebraic endpoint equivalence and the established limsup exponent 4 are unchanged. For \(\mathcal P_*\), the independently established \(\mathcal R_{\mathcal P_*}(N)\asymp M_N^6/N\) concerns an upper envelope over members chosen for each integer. Equation (1) strengthens the lower side at *every* integer of *every* member. Even for the fixed radical pair there is a gap from \(3/2\) to 2. Closing this gap by the same mass-window count would require additional information on simultaneous angular hits below approximately \(X^{-1/2}\); the absolute Poisson estimates above do not supply it.
