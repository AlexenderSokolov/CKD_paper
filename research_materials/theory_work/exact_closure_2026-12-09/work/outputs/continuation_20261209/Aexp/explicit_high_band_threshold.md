# A3.4. An explicit threshold for fixed-system failure near one

Author `research_aexp`. Separate author proof for independent review. A weighted Fourier estimate replaces the spectral projections of `eventual_failure_high_bands.md` §§1–2. Its §3 Gaussian Gram estimate remains in use. Constants below are deliberately rounded outwards.

**Theorem.** Every fixed \(0<h=\log\lambda\le10^{-48}\) in the frozen expanding source has unbounded relative residual and unbounded absolute residual. In particular this resolves all bands \(k\ge10^{48}\), including ties: \(kh<\log(1+e^h)\) and \(h\mapsto\log(1+e^h)/h\) strictly decreases on \((0,\infty)\), with value below \(10^{48}\) at \(h=10^{-48}\). Together with the verified upper bands, the remaining portion is a finite intermediate band range. No complete classification of that range is asserted.

## 1. Quantitative tail forced by bounded relative prediction

Suppose, for contradiction, that the fixed trajectory has bounded relative residual. As in the preceding manuscript choose \(B=16\), \(B/\sqrt h\le q_m\le1.1B/\sqrt h\), \(d=hq_m\), \(\eta=\lambda^j\in[1.5,1.65]\), \(A=a\eta/2\in[3/8,1]\), \(\beta=a(\eta-1)/2\ge1/8\). For the physical masses \(b_i=r_i e^{-a q_i^2/2}\), we have
\[
 |b_i|\le e^{-q_i^2/16}\quad\hbox{if }q_i\ge32/\sqrt h .           \tag{1}
\]
Here are explicit constants in the cited §3 proof. The triangular Fourier-window calculation gives \(K\succeq d^{-1}e^{-43/d^2}I\) because \(8/(2\sqrt{4\pi A})>1\). Each full half-exponent Gaussian row and column sum on the tail is at most \(1+10/d\), by comparing its two monotone sides with the Gaussian integral. The truncation therefore has norm at most \((1+10/d)e^{-12/h}\), less than \((2d)^{-1}e^{-43/(256h)}\). The inverse bound is \(2d e^{43/(256h)}\). The physical energy norm \(\|b\|_2\le\|BG^{-1/2}\|_F<10\) since \(\lambda<1.001\), \(G=(2\log2/5)I\). Also \(m\le h^{-2}\), \(d<1\), \(d^{-1}<h^{-1}\). The prefix term of the previous proof has norm at most \(10\sqrt m(2+10/d)^{1/2}e^{\beta q_m^2}\). Each forcing term \(\lambda^2\eta q_n e^{-Aq_n^2}\) has square at most \(10e^{-Aq_n^2}\) since \(\lambda<1.001\), \(A\ge3/8\). The squared forcing norm is at most \(10(2+10/d)\). Together these two contributions are below \(100h^{-2}e^{\beta q_m^2}\). Hence for \(q_i\ge 32/\sqrt h\),
\[
 |b_i|\le 200 h^{-2}
   \exp\!\left[43/(256h)-\tfrac18(1-1.1^2/4)q_i^2\right].
\]
Since \(q_i^2\ge1024/h\), \(h\le10^{-48}\), and
\((1-1.1^2/4)/8-1/16>.02\), the displayed bound implies (1). These estimates concern the true entire future under the boundedness hypothesis.

## 2. Weighted convolution with an explicit inverse bound

Use the standardized coordinate \(x_i=\alpha(q_i-1)\), \(\alpha=\sqrt a\in[.7,.8]\), and \(g(x)=e^{-x^2/2}\). The exact normalized equation is \(\sum_{j\le i}b_j g(x_i-x_j)=Y(x_i)\), where \(Y(x)=\lambda^2(1+x/\alpha)g(x+\alpha)\). Remove the first mass by writing \(P(x)=Y(x)-Y(0)g(x)\), so \(P(0)=0\). Define \(f=b_i/(x_i-x_{i-1})\) on \((x_{i-1},x_i]\), \(i\ge2\), and extend \(f,P'\) by zero to the negative half-line. Write \(\sigma=11/5\), \(\|v\|_\sigma=\|e^{\sigma x}v\|_{L^2(\mathbb R)}\), and
\[
 \mathcal A f=f+g'_+*f,\qquad g'_+(x)=\mathbf1_{x\ge0}g'(x).
\]
We have \(\|\mathcal A f\|_\sigma\ge\|f\|_\sigma/4\). Indeed its Fourier multiplier after the weight is \(sF(s)\), where \(s=-\sigma+i\tau\), \(F(s)=\int_0^\infty e^{-sx-x^2/2}dx\), by integration by parts. The script `fourier_line.py` gives \(|sF(s)|>1/4\) for \(0\le\tau\le7\). It independently bounds the center Taylor value by the coefficient recurrence in `continuum_pole.py`, with the Gaussian integral constant enclosed by Machin's identity. Its uncertainty contributes at most \(21\Delta F(0)\) since \(|e^{s^2/2}|\le e^{(11/5)^2/2}<21\). The 225 contiguous disks of radius \(1/64\) centered at \(-11/5+ij/32\) use \(F'=sF-1\) to bound the actual parameter variation. On \(\tau\ge7\) rotate the integration ray by \(-\pi/4\). The rotated integral converges since \(\Re(se^{-i\pi/4})=(\tau-\sigma)/\sqrt2>0\); the closing arc vanishes by Gaussian decay away from the rotated endpoint and exponential linear decay in its neighborhood. On the rotated ray, \(|e^{it^2/2}-1|\le t^2/2\) gives
\[
 |sF(s)-1|\le |s|(\sqrt2/(\tau-\sigma))^3<1/2 .
\]
The function on the right decreases for \(\tau\ge7\). Negative frequencies follow by conjugation, and Plancherel proves the inverse inequality.

We also need the zero \(z_0\) in \(|z_0-(-1.916+2.816i)|<.02\) from `continuum_pole.py`. Its source pairing satisfies
\[
 \left|\int_0^\infty P'(x)e^{-z_0 x}dx\right|
 =|z_0|\frac{\lambda^2 |e^{z_0\alpha}|}{\alpha}
       \left|1-\int_0^\alpha u e^{-u^2/2-z_0u}du\right|>1/100 .
 \tag{2}
\]
This follows from the same integration by parts as in the Gaussian-window manuscript; the first mass disappears since \(F(z_0)=0\). On \(0<u<\alpha\), \(0<(\Im z_0)u<\pi\) so the imaginary parts all have the same sign. On \([.3,.5]\) the sine exceeds \(1/2\), and \(e^{-u^2/2-(\Re z_0)u}>1\). This subinterval alone gives a bracket modulus greater than .03; \(|z_0|>3\), \(|e^{z_0\alpha}|>1/5\), and \(\lambda^2/\alpha>1\).

## 3. Uniform perturbation estimate on the actual mesh

Let \(X\) be the first node at least \(80/\sqrt h\) in standardized units. Every gap up to this node is at most \(D=200\sqrt h\), because a gap beginning at \(x\) equals \((e^h-1)(x+\alpha)\). In particular \(D<1/2\). The Gaussian tail (1) implies \(f\in L^2_\sigma\), and for all \(x\ge40/\sqrt h\)
\[
 |f(x)|\le 2h^{-1}e^{-x^2/16},
\]
since its right node has \(q_i=1+x_i/\alpha\ge x\), and each gap is at least \(.7h\). This gives \(\|\mathbf1_{x\ge X/2}f\|_\sigma<10^{-60}\). For example there \(-x^2/16+\sigma x\le-x^2/32\); squaring, extracting \(e^{-(40/\sqrt h)^2/32}\) and integrating the remaining Gaussian dominates \(4h^{-2}\).

We claim
\[
 \|\mathcal A f-P'\|_\sigma
 \le 10^9D+10^6D\|f\|_\sigma+10^{-40}(1+\|f\|_\sigma).           \tag{3}
\]
For \(x\in I_i=(x_{i-1},x_i]\subset[0,X]\), subtract the two adjacent exact rows and divide by \(|I_i|\). The result is \(f(x)\) plus, for each previous interval \(I_j\), \(\int_{I_j}f\) times \(|I_i|^{-1}\int_{I_i}g'(v-x_j)dv\), equal to the mean of \(P'\) on \(I_i\). Consequently the forcing interpolation error is at most \(D \sup_{|u-x|\le1,u\ge0}|P''(u)|\). For \(u\in I_j\), \(j<i\), and \(v\in I_i\), \(|(v-x_j)-(x-u)|\le2D\); all kernel arguments are nonnegative. The past kernel error is bounded by the convolution \(2D H*|f|\), \(H(t)=\mathbf1_{t\ge0}\sup_{|v-t|\le1,v\ge0}|g''(v)|\). The current partial interval not represented in the discrete past adds at most \(D(\mathbf1_{[0,1]}*|f|)(x)\), since \(|g'(t)|\le t\) there. Weighted Young's inequality gives the first two terms in (3).

Here are conservative elementary constants for that comparison. For \(v\ge0\), direct differentiation gives \(|P'(v)|,|P''(v)|\le20(1+v)^3e^{-v^2/2}\). Thus both \(\|P'\|_\sigma\) and the weighted \(L^2\) norm of the neighborhood supremum of \(|P''|\) are below \(10^9\). To check, the latter weighted integrand is at most \(160(1+x)^3e^{-(x-1)_+^2/2+2.2x}\). On \([0,12]\), the exponential is less than 110. On \([12,\infty)\) use \(e^{-(x-1)^2/2+2.2x}\le e^{-x^2/5}\) and \((1+x)^3e^{-x^2/10}<1\) there. Similarly \(H(t)\le[1+(t+1)^2]e^{-(t-1)_+^2/2}\); \(2\|e^{\sigma t}H\|_1+\int_0^1e^{\sigma t}dt<10^6\) by the same split. Also \(\|e^{\sigma t}g'_+\|_1<10^5\).

For \(x\ge X\), \(P'\) and \(f\) have weighted \(L^2\) tails below \(10^{-60}\) by the Gaussian bounds. In \(g'_+*f\), the input \(u\ge X/2\) has norm below \(10^{-60}\), so its contribution is below \(10^{-55}\). For input \(u<X/2\), the kernel argument is at least \(X/2\). Its weighted \(L^1\) tail is below \(10^{-60}\) by Gaussian decay. This proves (3) globally; in particular boundary truncation does not discard a contribution that depends uncontrollably on the earlier physical residuals.

Combining the inverse inequality with (3) gives \(\|f\|_\sigma<5\cdot10^9\), since \(D\le2\cdot10^{-22}\). Reinsertion into (3) gives \(\|\mathcal A f-P'\|_\sigma<2\cdot10^{-6}\). On the other hand the Laplace transform of \(\mathcal A f\) at \(z_0\) is zero, by absolute convergence, convolution and the multiplier identity. The functional \(v\mapsto\int_0^\infty e^{-z_0 x}v(x)dx\) has weighted \(L^2\) norm \([2(\sigma+\Re z_0)]^{-1/2}<2\). The error bound contradicts (2). This proves the claimed fixed-system unboundedness under an explicit parameter condition.

## Remaining interval and reproducibility

Run `python3 -B fourier_line.py` and `python3 -B continuum_pole.py` in this directory. This theorem, the three additional compact band certificates, and the tenth-band certificate leave only the explicit finite interval \(e^{10^{-48}}<\lambda<1.0527\) unclassified on the expanding branch. Its largeness matters for reproduction. A finite exhaustive scan has not been performed over this gap. Further reduction requires substantially sharper constants or a single proof for moderate mesh sizes. The threshold bounds the physical failure question without requiring that the conditional second trace is always the first surviving trace.
