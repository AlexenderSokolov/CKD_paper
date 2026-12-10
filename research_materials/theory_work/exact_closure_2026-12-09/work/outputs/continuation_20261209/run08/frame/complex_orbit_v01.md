# Arbitrary metric mixing on a full torus via a Gaussian frame on the complex orbit

Author `/root`. Run 08. Scoped result for B3.3-universal, B3.3-paths and BP.2. The external analytic input is the weighted \(\bar\partial\) estimate stated and sourced in §3. All links to the project in this manuscript are local.

## 1. Precise result

Use the original matched row with its common denominator including the current slot, physical \(Bz_t=x_{t+1}\), adjacent initial pair, \(N=T-1\) revealed labels, zero initial predictions and unit gain. Assume a real compact conservative finite-frequency AR(2) on its cyclic span. After merging repeated rotation eigenvalues, assume the active nonreal rotation coordinates have full product closure, with an optional independent sign. A static component is allowed. The actual SPD metric \(G\) is **arbitrary**. In particular it need not make different planes orthogonal, preserve the dynamics, or be conformal on a plane. We use the ambient word length on the resulting character group \(H^\wedge=\mathbb Z^r\times(\mathbb Z/2)^s,\ s=0,1\), with the sign costing one. Let \(D(k)\) be the maximum of one and \(|1-\chi(\alpha)|^{-1}\) over nontrivial characters of word length at most \(k\), for the true step \(\alpha\).

In the finite synthesis estimate (4) of [finite_drive_v01](../joint/finite_drive_v01.md), for a sufficiently large fixed \(A_0\),
\[
                    \eta_K\le C\exp(-b\sqrt K),\qquad b>0.             \tag{1}
\]
Consequently the physical last-slot residual tends to zero on **every** joint path \(T,L\to\infty\) if
\[
                    \log\log(e+D(k))=o(\sqrt k).                       \tag{2}
\]
For all diverging \(L=O((\log T)^d)\) for any fixed \(d>0\) it suffices instead that \(\log\log\log(e^e+D(k))=o(\sqrt k)\). Constants are fixed-system constants. In particular every finite exponential inverse-divisor exponent is allowed in (2). The earlier separate-ellipse and special coupled-circle estimates give a better exponent on their own domains. This result widens the allowed metric geometry. The unrestricted arithmetic question and the general lower-dimensional resonant subtorus with mixed metric remain separate.

## 2. Holomorphic restriction and uniform local geometry

Write \(w=G^{1/2}z\in\mathbb R^D\). A real rotation block on the cyclic span supplies two independent cosine and sine columns. Distinct active blocks, and an optional sign column, form a linearly independent list because the corresponding complex eigenvalues are distinct on that span. Multiplication by \(G^{1/2}\) preserves independence. After changing to positive and negative frequencies, completing to a complex basis and translating the static term, the complexified orbit in \(\mathbb C^D\) is the image under a fixed invertible complex affine map of
\[
 {\cal V}_0=\{(a_i,b_i,t,\ell):\ a_i b_i=1\ (1\le i\le r),\
          t^2=1\text{ if present},\ \ell=0\}.                        \tag{3}
\]
The coordinate \(t\) is omitted when \(s=0\); \(\ell\in\mathbb C^{D-2r-s}\). Denote the image by \({\cal V}\), its induced real \(2r\)-dimensional measure by \(dS\), and its complex codimension by \(m=D-r\). The parametrization \(w(\zeta,t)\) substitutes \(a_i=\zeta_i,\ b_i=\zeta_i^{-1}\) with \(\zeta_i\in\mathbb C^*\). Since the real orbit uses conjugate columns, \({\cal V}\) is invariant under conjugation. Only its real compact phase set is used by the actual dynamics. When \(r=0\) the finite Fourier synthesis is exact for all sufficiently large \(K\), as the finitely many real features span the target space. Hence suppose \(r\ge1\).

Identify symmetric Fock space with entire functions \(F(z)=\sum_\nu c_\nu z^\nu/\sqrt{\nu!}\), with norm \(\sum|c_\nu|^2=\pi^{-D}\int |F|^2 e^{-|z|^2}dV(z)\) by monomial orthogonality. Inner products are linear in the second entry. Let
\[
 (\mathcal R F)(u)=e^{-|u|^2/2}F(u),\qquad u\in{\cal V}.
\]
The orthogonal complement of its kernel is the closed span \({\cal F}\) of the actual features \(\Phi(w(\theta))\). Indeed vanishing on the real phases implies vanishing on each full \((\mathbb C^*)^r\) component by the one-variable identity theorem repeatedly, fixing one sign at a time. The converse is immediate.

Some elementary uniform geometry facts will be used. About each point in (3) choose the larger of \(|a_i|,|b_i|\) as the independent coordinate, whose modulus is at least one. On polydisks of sufficiently small fixed radius the inverse coordinate is its reciprocal, with uniformly bounded derivatives; the sign is constant. After the fixed affine map these charts contain the intersection with a uniform small ambient ball. The graph coordinates together with the normal coordinate differences give ambient coordinates with Jacobians bounded above and below, and distance to \({\cal V}\) comparable to the size of these differences on smaller balls, by the Lipschitz bounds. In particular \({\cal V}\) has uniformly bounded measure on each unit ball by a finite ambient subcover, and \(S({\cal V}\cap B(u,R))\le C(1+R)^{2D}\) for any center and radius by covering with unit cubes. All radii and constants can depend on the affine map.

The map \(\mathcal R\) is bounded into \(L^2(dS)\). Apply the ambient submean inequality on a fixed small ball around \(u\) to \(F(z)e^{-z\cdot\bar u+|u|^2/2}\). Its squared modulus equals \(|F(z)|^2e^{-|z|^2} e^{|z-u|^2}\). Integrate the estimate over \(u\) and use the uniform local volume bound.

## 3. A bounded extension on this product variety

We show that every holomorphic \(H\) on \({\cal V}\) of finite norm \(\int_{\cal V}|H|^2e^{-|u|^2}dS\) has an entire extension of Fock norm at most \(C\) times that norm's square root. This particular proof allows all invertible ambient changes in (3).

**Weight.** In the coordinates of (3), for fixed large \(R_0\ge1\), put
\[
 W=\sum_{i=1}^r\frac{|a_i b_i-1|^2}{R_0^2+|a_i|^2+|b_i|^2}
       +\frac{|t^2-1|^2}{R_0^2+|t|^2}+\|\ell\|^2,
\]
omitting an absent term. Near \({\cal V}\) this is comparable to squared distance, uniformly for fixed \(R_0\). In each pair use \(|a_i b_i-1|=|a_i||b_i-1/a_i|\) when \(|a_i|\) is the larger coordinate near the variety. The sign term has simple roots before squaring. Off any fixed tube \(W\) is bounded below by a positive constant: otherwise every term tends to zero, and for unbounded pairs the same division by the larger coordinate forces the distance to go to zero, with bounded pairs handled by compactness. The affine change only changes distance comparisons by constants.

For \(Y=W+\epsilon,\ 0<\epsilon\le1\), the complex Hessian of \(\log Y\) is at least \(-C R_0^{-2}I\), with \(C\) independent of \(R_0,\epsilon\). Each logarithm of a summand is the log squared modulus of a holomorphic polynomial minus a log denominator of Hessian at most \(C R_0^{-2}I\); split the \(\ell\) term into scalars. Include \(\epsilon\) as a constant term. The Hessian of log-sum-exp is the weighted mean of these Hessians plus a nonnegative covariance. This gives the bound off the individual zero loci, extending by continuity since \(Y>0\). Also \(\|\partial W\|^2\le C W\) uniformly in \(R_0\). For a summand \(|q|^2/D_0\), the derivative divided by its square root is bounded by \(\|\partial q\|/\sqrt{D_0}+|q|\|\partial D_0\|/D_0^{3/2}\), uniformly bounded for these quadratics. Sum by Cauchy–Schwarz.

Set \(\psi_\epsilon=m\log(Y/(M+Y))\le0\). Its Hessian is
\[
 m\left[\frac{M}{M+Y}\partial\bar\partial\log Y
 -\frac{M}{Y(M+Y)^2}\partial Y\otimes\bar\partial Y\right]
 \ \succeq\ -Cm(R_0^{-2}+M^{-1})I.
\]
Choosing \(R_0,M\) large makes \(|z|^2+\psi_\epsilon\) have complex Hessian at least \(I/2\) in the original Euclidean coordinates. For \(\psi=\lim_{\epsilon\downarrow0}\psi_\epsilon\), the additional integrability weight \(e^{-\psi}\) is comparable to \(\operatorname{dist}(z,{\cal V})^{-2m}\) near \({\cal V}\), bounded away from that tube.

**Local lifting.** Cover \({\cal V}\) by balls about points \(u_j\) of a sufficiently small fixed radius \(\delta\) from a maximal \(\delta\)-separated net. The balls enlarged by any fixed factor have bounded overlap by ambient Euclidean packing. Choose \(\delta\) small enough that all needed fixed enlargements fit the graph charts. In coordinates on the chart, a holomorphic retraction \(\pi_j\) holds the independent coordinates fixed and inserts the reciprocal, sign and fixed values in the other coordinates. Its displacement on the smaller balls is bounded by a fixed multiple of distance to \({\cal V}\). Use
\[
 H_j(z)=H(\pi_j z)\exp((z-\pi_j z)\cdot\bar u_j).
\]
It agrees with \(H\) on the variety. On \(B(u_j,4\delta)\), \(|H_j|e^{-|z|^2/2}\le C M_j\), where \(M_j^2\) is the integral of \(|H|^2 e^{-|u|^2}\) over a fixed enlarged chart ball. Indeed use the holomorphic gauge \(e^{-z\cdot\bar u_j+|u_j|^2/2}\); in this gauge the lift is just the pullback of the gauged \(H\). The graph submean bound follows by integration over fixed-radius parameter polydisks with comparable volume Jacobian. The same argument and Cauchy's estimate control the derivatives of the gauged lift on a smaller ball. In a common gauge centered on any point within \(2\delta\) of the centers the estimates persist, since the ratio of the gauges and its derivative are bounded there. Thus at overlapping points within a small tube,
\[
 |H_i(z)-H_j(z)|e^{-|z|^2/2}
 \le C(M_i+M_j)\operatorname{dist}(z,{\cal V})
\]
by integration from a nearest point where the lifts coincide.

Take smooth cutoffs supported in the \(2\delta\) balls and equal to one on the \(3\delta/2\) balls. Divide them by a smooth positive function of their sum that equals the sum for sums at least one and is bounded below elsewhere. The resulting weights have bounded derivatives, bounded overlap, and sum to one near \({\cal V}\). Their weighted sum \(H_0\) of the lifts is smooth, equals \(H\) there on \({\cal V}\), and satisfies
\[
 \int |H_0|^2e^{-|z|^2}dV+
 \int |\bar\partial H_0|^2e^{-|z|^2-\psi}dV\le C\sum M_j^2
 \le C'\int_{\cal V}|H|^2e^{-|u|^2}dS .
\]
Indeed near \({\cal V}\) the derivatives of the weights sum to zero, allowing subtraction of one lift, and the transverse radial integral is bounded by \(C\int_0^\delta t^{2-2m}t^{2m-1}dt\). Outside the small tube the extra weight is bounded.

**Solving for the correction.** We use the basic Hörmander estimate, as stated in J.-P. Demailly, [Lars Hörmander and the theory of L² estimates for the ∂̄ operator, p. 1](https://www-fourier.ujf-grenoble.fr/~demailly/manuscripts/hormander_l2_estimates.pdf#page=1). On \(\mathbb C^D\) with Euclidean metric and a smooth weight of Hessian at least \(I/2\), a closed weighted square-integrable \((0,1)\)-form has a scalar solution with squared weighted norm bounded by a universal constant times the squared input norm. This is the \(q=1\) statement after wedging with the constant holomorphic volume form, on a space exhausted by \(|z|^2\). Apply it to \(\bar\partial H_0\) and the smooth weights above. The solutions are uniformly bounded in ordinary Gaussian \(L^2\); a weakly convergent subsequence as \(\epsilon\downarrow0\) gives a distributional solution \(Z\). For each fixed positive regularizer the corresponding norm is equivalent to the ordinary Gaussian norm and eventually no larger than the varying norm. Weak lower semicontinuity then monotone convergence give the singular weighted bound for \(Z\). The difference \(H_0-Z\) is entire after selecting its holomorphic representative (locally this follows by mollification and the submean bound). Hence \(Z\) has a continuous representative. A nonzero value on \({\cal V}\) contradicts the logarithmic divergence of the transverse weight in a neighborhood. This proves the claimed extension.

In particular \(\|\mathcal R F\|\ge c\|F\|\) on \({\cal F}\): an extension with those values differs from \(F\) by a vector in \(\ker\mathcal R\), and \(F\) is the minimum-norm representative.

## 4. Localization of a synthesis density

For each scalar physical label \(y=a_0^\top w\), take the **unprojected** mean
\[
 U_0=\int_H e^{-\|w(\theta)\|^2}\partial_{a_0}\Phi(w(\theta))\,dm_H(\theta).
\]
Its orthogonal projection on \({\cal F}\) is the exact \(\bar U\) in [finite_drive_v01](../joint/finite_drive_v01.md) §2. Its normalized evaluations satisfy
\[
 |(\mathcal R U_0)(u)|\le C(1+|u|)e^{-|u|^2/2+C|u|},
\]
by the exponential kernel derivative and compactness of the actual orbit.

Let \(K_0=\mathcal R\mathcal R^*\) on \(L^2(dS)\). By the lower bound in §3 the range of \(\mathcal R\) is closed and the spectrum of \(K_0\) lies in \(\{0\}\cup[c^2,C^2]\), by the polar decomposition or the common positive spectrum of the two Gram operators. Write \(K_0^\dagger\) for its bounded inverse on its range, zero on the orthogonal complement. Then
\[
 b_0=K_0^\dagger\mathcal R U_0,\qquad
 \mathcal R^* b_0=\bar U .                                          \tag{5}
\]
Indeed this synthesis lies in \({\cal F}\) and has the same restriction as \(U_0\).

For some \(\tau>0\) one has \(\|e^{\tau |u|}b_0\|_2<\infty\). To prove this, conjugate by multiplication by \(W_B(u)=e^{\tau\min(|u|,B)}\), \(B>0\). The kernel of \(K_0\) has modulus \(e^{-|u-v|^2/2}\) by the normalized exponential kernel, first computed on compactly supported inputs. Thus the difference \(W_B K_0 W_B^{-1}-K_0\) has kernel bounded by \(\tau|u-v|e^{|u-v|-|u-v|^2/2}\) for \(0<\tau\le1\). Its operator norm is at most \(C'\tau\) independently of \(B\) by integrating shells using §2 in either variable and the Schur bound. Take a fixed rectangular contour enclosing \([c^2,C^2]\) and separated from this interval and zero, excluding zero. The resolvent of \(K_0\) is bounded there and hence so is that of the conjugate, uniformly in \(B\) for small fixed \(\tau\) by the Neumann series. Integrate the resolvent times \(z^{-1}/(2\pi i)\) around the contour. The spectral theorem gives \(K_0^\dagger\) before conjugation, so the conjugated inverse has a uniform bound too. Now (5), the decay of \(\mathcal R U_0\), and monotone convergence prove the assertion.

## 5. Returning to true finite Fourier synthesis

The vector \(\mathcal R^* b_0\) is the integral of \(b_0(u)e^{-|u|^2/2}\Phi(\bar u)\) over \({\cal V}\). It converges absolutely in Fock norm by the exponential weight and polynomial volume growth. Discarding \(|u|>\delta_0\sqrt K\) costs at most \(C e^{-\tau\delta_0\sqrt K/2}\) for any fixed \(\delta_0>0\).

For \(u\) in the remaining ball write \(\bar u=w(\zeta,t)\) in (3). The moduli of the coordinates \(\zeta_i,\zeta_i^{-1}\) and the sign are at most \(C(1+\delta_0\sqrt K)\) by the fixed inverse affine map. For each character \(\chi\) let \(F_\chi=\int_H\Phi(w(\theta))\overline{\chi(\theta)}\,dm_H(\theta)\). The Laurent continuation satisfies
\[
 \Phi(w(\zeta,t))=\sum_{\chi} F_\chi\chi(\zeta,t).
\]
Indeed each tensor degree \(n\) has support of length at most \(n\); before summing equal terms its total absolute vector norm with these monomial factors is at most \([C'(1+\delta_0\sqrt K)]^n/\sqrt{n!}\). This summable majorant gives the identity and bounds the error of dropping lengths \(>K\) by the sum over \(n>K\). Choose \(\delta_0>0\) so small that \(C'\sqrt e(\delta_0+1/\sqrt K)\le1/2\) eventually. By \(n!\ge(n/e)^n\) the discarded sum is at most \(2^{-K}\).

The integrated finite sum has coefficients
\[
 b_\chi=\int_{|u|\le\delta_0\sqrt K} b_0(u)e^{-|u|^2/2}
                     \chi(\zeta(\bar u),t(\bar u))\,dS(u),\qquad |\chi|\le K.
\]
Their absolute sum is bounded by \(C(1+K)^r [C(1+\delta_0\sqrt K)]^K\|b_0\|_1\). Taking \(h_K=\sum b_\chi\bar\chi\) on the **actual** Haar group therefore satisfies the admissible bound in (4) of finite_drive_v01 for sufficiently large fixed \(A_0\). Its synthesis is exactly \(\sum b_\chi F_\chi\). For real labels one may take the real part without increasing the approximation error or Fourier norm. Combining the two tails proves (1), enlarging constants for finitely many \(K\). No nonphysical evaluation enters the causal algorithm.

## 6. Joint application

Use only the general-metric estimate (9) of finite_drive_v01 §§2–3, with \(s_K=K\log(K+2)\), fixed \(J\), and \(V=\min(L,T^{1-c_0})\) for its fixed \(c_0>0\). The deep range \(L>T\log T\) is already settled there from the earlier deep bound. Otherwise put
\[
 K=\left\lceil A(\log\log L)^2\right\rceil
\]
at sufficiently large depths, with \(b\sqrt A>3\). Then \((\eta_K+e^{-s_K})\log(2L)\to0\) and \(e^{Cs_K}=L^{o(1)}\). Under (2), \(\log(e+D(JK))=\exp(o(\log\log T))=o(\log T)\), so \(D(JK)=T^{o(1)}\). In the polylogarithmic depth regime \(\sqrt K=O(\log\log\log T)\), and the alternative triple-log hypothesis gives \(\log\log(e^e+D(JK))=\exp(o(\log\log\log T))=o(\log\log T)\), again sufficient. Thus
\[
 e^{Cs_K}\left(L^{-1/2}+D(JK)V\log(2T)/T\right)\to0.
\]
The normalized homogeneous contribution, physical conversion and true fixed-point correction are exactly those of that estimate. All output coordinates are finite in number. This proves the asserted joint path conclusions in physical units. A single threshold for each tolerance over the full double tail under (2) follows by contradiction with a violating sequence.

For instance, two independent scalar cosine recurrences with distinct rationally independent rotation frequencies together with one, whitened using an SPD matrix with an arbitrary small cross term between their moving planes and anisotropic diagonal blocks, are allowed. No such matrix is presumed to be conserved. For a genuine relation among active torus coordinates, complexifying the real orbit may give a proper subvariety of (3). The equality of kernels in §2 would then require a different argument, and this manuscript makes no such inference.
