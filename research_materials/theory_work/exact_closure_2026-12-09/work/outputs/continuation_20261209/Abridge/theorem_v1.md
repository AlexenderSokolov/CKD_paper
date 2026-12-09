# A3.4. A preconditioned integral equation for the actual geometric mesh

Author **/root/review_aexp_high**. This is new author work, distinct from my nonauthor review of the earlier \(10^{-48}\) threshold. The physical source and metric are those of A3.4. For every fixed \(0<h=\log\lambda\le 0.012\), both \(|r_i|/\lambda^{i+1}\) and \(|r_i|\) are unbounded, including at all lag ties. This gives no all-slot divergent asymptotic. The proof below needs no lower bound on either of the first two trace functions.

## A conditional Gaussian bound

Write \(q_i=\lambda^{i-1}\), \(a=(2\log2/5)(1+\lambda^2)\), \(\alpha=\sqrt a\), \(b_i=e^{-aq_i^2/2}r_i\), \(x_i=\alpha(q_i-1)\). We have \(.743<\alpha<.751\) and the actual projection energy gives \(\|b\|_2\le\|BG^{-1/2}\|_F<10\). Assume bounded relative errors on this one fixed trajectory. Choose \(j=\lfloor\log(1.99)/h\rfloor\), \(\eta=\lambda^j\), \(A=a\eta/2\), \(\beta=a(\eta-1)/2\) and \(z_i=b_i e^{\beta q_i^2}\). Then \(1.966<\eta\le1.99,\;.54<A<.56,\;0<\beta<.278\). Because \(\eta<2\), \(|r_i|\le C(h)\lambda^2q_i\) implies \(z\in\ell^2\). The shifted original physical row is exactly
\[
  \sum_{s\le n+j}\exp[-A(q_s-q_n)^2]z_s
     =\lambda^2\eta q_n e^{-Aq_n^2}.
\]
Let \(m\) be the first index with \(q_m\ge 2.3/\sqrt h\), and \(d=h q_m\). The remaining nodes have separation at least \(d\). The full infinite Gaussian Gram operator on this tail is bounded below by \((4d)^{-1}e^{-7.4/d^2}\). Indeed use the Gaussian Fourier quadratic form and the triangular frequency window \((1-|\omega|/R)_+\) with \(R=4/d\). Its diagonal is \(R\), and its relative absolute off-diagonal sum is at most \(8\zeta(2)/(R^2d^2)=\pi^2/12\). The scalar prefactor \(4(1-\pi^2/12)/\sqrt{4\pi A}\) exceeds \(1/4\); \(R^2/(4A)<7.4/d^2\) since actually \(A>.544\). First prove the estimate on finite sequences and then extend by density. Boundedness follows from Gaussian row and column sums.

Every deleted column index \(s>n+j\) has \(q_s-q_n\ge(\eta-1)q_m\). Retain one tenth of its exponent to bound the row and column sums by \(1+9/d\) (the Gaussian integral is at most \(\sqrt{\pi/(.1A)}<8\)). Hence the deleted operator has norm at most \((1+9/d)e^{-2.39/h}\), using \(.9 A(\eta-1)^2(2.3)^2>2.39\). Since \(d<1,\ d^2\ge5.29h\), this is less than half the Gram lower bound. The inverse of the causally truncated tail thus has norm at most \(8d e^{1.4/h}\).

The forcing has tail norm at most \([10(2+10/d)]^{1/2}\) by Gaussian summation on separated points. The prefix contributes at most \(10\sqrt m\,(2+10/d)^{1/2}e^{\beta q_m^2}\) to that norm by the column estimates and Cauchy–Schwarz. Here \(m<h^{-2}\), \(1/d<1/h\), and \(q_m^2\le5.29e^{.024}/h\), hence \(\beta q_m^2<1.51/h\). Together with the prefix norm this gives
\[
  \|z\|_2\le810 h^{-2} e^{2.91/h}\le e^{3.10/h}.
  \tag{1}
\]
For the last comparison \(h\log(810/h^2)\) increases up to \(h=.012\) and there is below .19. The unknown constant in relative boundedness does not enter (1).

## An exact mesh integral identity

Put \(g(x)=e^{-x^2/2}\), \(Y=\lambda^2(1+x/\alpha)g(x+\alpha)\), \(P=Y-Y(0)g\) on the nonnegative half-line, and let \(\mu=\sum_{i\ge2}b_i\delta_{x_i}\). Extend \(P', g'_+,g''_+\) causally, with \(g'_+,g''_+\) denoting the ordinary Gaussian derivatives cut to \(x\ge0\). Write \(\varphi=P'-g'_+*\mu\). On the cell \(I_i=(x_{i-1},x_i)\) define \(Jv(x)=\int_{x_{i-1}}^x v(u)du\), extending by zero to \(x<0\). The normalized source row gives \(b_1=Y(0)\) and
\[
 b_i=\int_{I_i}\varphi,\qquad
 J\varphi=Y-\sum_{x_i\le x} b_i g(x-x_i)\quad\text{a.e. on }x>0.
\]
This follows by differencing the exactly satisfied consecutive rows. Distributional differentiation gives \((J\varphi)'=\varphi-\mu\). Since \(g'(0)=0\),
\[
 {\cal A}\varphi=P'+g''_+*J\varphi,\qquad
 {\cal A}=I+g'_+*.
 \tag{2}
\]
Thus no cell interpolation or approximation of the discrete source is needed.

Use \(\sigma=12/5\) and the norm \(\|v\|_\sigma=\|e^{\sigma x}v\|_2\) on the full real line. Under (1), \(\varphi,J\varphi\) lie in this space: complete the square in the convolution of \(e^{-\beta q_i^2}\) and \(g(x+\alpha-\alpha q_i)\) and use Gaussian summation; a polynomial factor from differentiation leaves Gaussian decay. For an explicit bound on the undifferentiated expression, the square completion extracts \(e^{-\gamma(x+\alpha)^2}\) with \(\gamma=\beta/(a+2\beta)=(\eta-1)/(2\eta)>.245\). The norm of the remaining Gaussian row is at most \((2+3/h)^{1/2}\) by separation \(q_{i+1}-q_i\ge h\). At \(h\le.012\), \((2+3/h)^{1/2}\le e^{.04/h}\). Consequently
\[
 |J\varphi(x)|\le |Y(x)|+\exp[3.14/h-.245(x+\alpha)^2].
 \tag{3}
\]
Let \(X\) be the first node at least \(4.2/\sqrt h\). On \(x\ge X\), after applying the weight the exponential in (3) is bounded by \(e^{-.15/h} e^{-.005x^2}\). Indeed \(-.24x^2+2.036x\) is decreasing there and \(3.14-.24(4.2)^2+2.036(4.2)\sqrt{.012}<-.15\). The Gaussian source tail is below \(10^{-10}\) in weighted norm by \(|Y|\le2(1+x)e^{-x^2/2}\) and \(X>38\). Thus \(\|\mathbf1_{[X,\infty)}J\varphi\|_\sigma<10^{-4}\).

## Full-line preconditioning and the source

Set \(F(s)=\int_0^\infty e^{-sx}g(x)dx\). On the weighted Fourier line \(s=-\sigma+i\tau\), \({\cal A}\) has multiplier \(sF(s)\), and \(g''_+*\) has multiplier \(s^2F(s)-s\). The following bounds hold throughout that line:
\[
 |sF(s)|>.77,\qquad |K(s)+\sigma|<2.8,\qquad
 \|{\cal A}^{-1}P'\|_\sigma <1.037,\quad K(s)=s-1/F(s).
 \tag{4}
\]
For reproducibility, `resolvent.py` gives the rational disk certificate, with `resolvent.json` as its output. On \(0\le\tau\le7\) it uses 1793 radius-\(1/512\) frequency cells. At each center it uses the Taylor coefficients from \(F'=sF-1\), a Machin enclosure for \(F(0)\), and the parity tails from \(|s|^2<55,\ 55/222<1/4\). On a disk of radius \(r\le.01\) the true value’s variation from the center is at most \(r e^{8r}(|sF(s)-1|+r|F(s)|)\), by the ODE. The source multiplier is exactly
\[
  \widehat{{\cal A}^{-1}P'}=
   Y(0)\left[\frac{1-sF(s+\alpha)}{\alpha F(s)}-1\right].
\]
Here \(P(0)=0\), and \(\int_0^\infty (x+\alpha)e^{-(s+\alpha)x}g(x)dx=1-sF(s+\alpha)\). The extra disk radius .004 at real offset .747 covers the entire range of \(\alpha\); \(Y(0)<.79\). The script squares an upper modulus in every full cell, weights its frequency width, and rounds upwards in summation. Negative frequencies follow by conjugation.

For \(\tau\ge7\), rotate to \(x=e^{-i\pi/4}t\) and set \(k=(\tau-\sigma)/\sqrt2\). The arc vanishes as in the earlier half-Gaussian proof. Taylor's inequality through the quadratic term of \(e^{it^2/2}\) gives
\[
 |sF(s)-1+1/s^2-3/s^4|\le 15|s|/k^7 .
\]
At \(\tau=7\), \(k>3.25,\ |s|<7.41\). Consequently \(\epsilon=|s|^{-2}+3|s|^{-4}+15|s|/k^7<.052\) and \(|K|=|s(sF-1)/(sF)|<.4\); for the latter use \(1/|s|+3/|s|^3+15|s|^2/k^7\) as the numerator. The positive terms decrease for \(\tau\ge7\). For the source, on the rotated ray the factor multiplying \(Y(0)g(x)\) in \(P'\) is \((1/\alpha-\alpha-2x-x^2/\alpha)e^{-\alpha x}+x\). Therefore
\[
 |\widehat{P'}|\le .79(.61/k+3/k^2+2.7/k^3).
\]
Since \(k\ge .464\,\tau\) and \(|sF|>.948\), the quotient by \(|sF|\) is \(<3.4/\tau\). Plancherel in both half-lines contributes at most \([1.569215+3.4^2/7]/\pi<1.037^2\), using even the lower bound 3 for \(\pi\). This proves (4).

Put \(u=\varphi+\sigma J\varphi\). Within each complete cell \(J\varphi(x)=\int_{x_{i-1}}^x e^{-\sigma(x-y)}u(y)dy\) by the scalar integrating factor. After the weight it is plain integration on the interval. Its \(L^2\) norm on a cell of width \(d_i\) is at most \(2d_i/\pi\), by the first Dirichlet–Neumann Poincaré inequality (equivalently even reflection across the cell's right endpoint). Up to the complete endpoint \(X\), the maximum width is
\[
 D\le(e^h-1)(4.2/\sqrt h+\alpha)<.473.
\]
After applying \({\cal A}^{-1}\) to (2), \(u={\cal A}^{-1}P'+(K+\sigma)J\varphi\), with \(K\) acting as a Fourier multiplier. Hence by (3)–(4)
\[
 \|u\|_\sigma\le1.037+2.8[2D\|u\|_\sigma/\pi+10^{-4}]
\]
and absorption gives \(\|u\|_\sigma<6.7\).

## Nonzero source moment

Use the simple zero \(z_0\) of \(F\) in the certified disk of radius .02 about \(-1.916+2.816i\) from the frozen pole certificate. All causal Laplace integrals below converge absolutely by the stated Gaussian bounds. At \(z_0\), (2) gives \(\widehat{P'}(z_0)=z_0\widehat{J\varphi}(z_0)\). In the cell integrating factor, integrate first over \(x\) from \(v\) to its right endpoint. As \(\sigma>-\Re z_0\), the contributing integral of the decaying factor has modulus at most the remaining cell width, at most \((e^h-1)(v+\alpha)\). Thus
\[
 |\widehat{P'}(z_0)|\le |z_0|(e^h-1)
  \|(v+\alpha)e^{-(\sigma+\Re z_0)v}\|_{L^2(0,\infty)}\,\|u\|_\sigma
 < 7.7(e^{.012}-1)6.7 < .63 .
\]
The elementary norm follows by integrating the quadratic polynomial with \(2(\sigma+\Re z_0)>.928\) and \(\alpha<.751,\ |z_0|<3.43\).

On the other hand, the exact Gaussian source moment equals
\[
 |\widehat{P'}(z_0)|=
 |z_0|\lambda^2 e^{(\Re z_0)\alpha}\alpha^{-1}
 \left|1-\int_0^\alpha v e^{-v^2/2-z_0v}\,dv\right|.
\]
This follows by translating \(Y\), using \(P(0)=0,\ F(z_0)=0\), and \(\int_0^\infty v g(v)e^{-z_0v}dv=1\). The real part of the truncated integral is \(<.281\). On \([0,.4]\) it is at most \(2.18(.4)^2/2\); on \([.4,.565]\) it is at most \(3(.44)(.565^2-.4^2)/2\) because \(\cos(.4\cdot2.796)<.44\); on the remainder its cosine is negative. The prefactor is \(>3.38e^{-1.936(.751)}/.751>1.04\). Therefore the source modulus exceeds .74. This contradicts the bound .63 and proves fixed-parameter unboundedness. Positive labels exceed one, so absolute unboundedness follows on the same subsequence.

The theorem covers \(1<\lambda\le e^{.012}\) including ties, preserving the separately established physical common-success point in the first band. Together with the previously reviewed finite bands it leaves the bounded intermediate interval \(e^{.012}<\lambda<1.0527\) for further analysis.
