# A3.4. Fixed-mesh transport from a two-slot test to the infinite tail

Author `research_aexp`. This separate subtheorem covers every sufficiently high band, including ties. It transports a verified two-slot discrepancy to the actual eventual tail of one fixed system. Its identified missing input is a lower bound on that discrepancy on the original trajectory.

## An exact Gaussian row centered at lag two

Use the actual scalar recurrence and units fixed in `theorem_band10.md`. Set \(h=\log\lambda\), \(A=a\lambda^2/2\) and \(z_s=r_s e^{-(a-A)q_s^2}\), retaining the original signs. For every \(n\ge1\),
\[
 \sum_{1\le s\le n+2} e^{-A(q_s-q_n)^2}z_s
 =g_n:=y_{n+2}e^{-Aq_n^2}.                                      \tag{1}
\]
Indeed \(q_{n+2}=\lambda^2 q_n\); completing the square in the exact original row produces (1), including the current-slot identity coefficient before the change of scale. This is a different normalization from the exact tie of the third-scale row. Its maximum is uniquely centered at \(s=n\).

For one fixed \(1<\lambda<1.1\), the following dichotomy holds. If \(U\ne0\), or \(U=0,V_\infty\ne0\), then \(|z_s|\to\infty\). If \(U=V_\infty=0\), then \(z_s\to0\). To verify the latter use the bounded third-scale continuation from `../../theory/A3_expanding_two_scale_separation.md` §4, or the common-zero contraction in `../../theory/A3_near_one_common_zero_analytic.md` §2. The quadratic coefficients in the physical asymptotic formula for each of the first two nonzero traces are respectively \(C\) and \(C(1+\lambda-\lambda^2)\). A double zero gives the upper bound \(|r_s|\le C_\lambda e^{C(1+\lambda-\lambda^3)q_s^2}\). On subtracting \(a-A\), the second and third coefficients become respectively \(+C\lambda^2(\lambda-1)/2\) and its negative. The first coefficient is strictly larger than the second. Thus boundedness of the actual \(z\) is equivalent to the two exact trace zeros. Relative success also implies bounded \(z\) directly since \(a-A>0\).

## Uniform cutoff and a fixed-parameter transfer estimate

Take \(0<h<\log(1.1)\), \(D\ge16\), and let \(m\) be the first slot with \(hq_m\ge D\). The off-diagonal row sum of (1) for every \(n\ge m\) is at most
\[
 E(D)=2\sum_{j\ge1} e^{-D^2j^2/16}
      +\sup_{x\ge10D}(1+x^2)e^{-x^2/16}.
 \tag{2}
\]
In fact \(A>1/4\). For a past offset \(j=n-s\ge1\) with \(hj\le1\), \(q_n-q_s=q_n(1-e^{-hj})\ge h q_nj/2\). For the future slots, \(q_{n+j}-q_n\ge h q_nj\). When \(hj>1\) the difference is at least \(q_n/2\). Here \(q_n\ge D/h>10D\), and their number is at most \(n=1+h^{-1}\log q_n\le1+q_n^2\) using \(h^{-1}\le q_n/D\). This proves (2) and \(E(D)\to0\). In particular \(E(16)<1/100\), by the geometric bound \(\sum_{j\ge1}e^{-16j^2}\le e^{-16}/(1-e^{-16})\) and the monotonicity of the last expression for \(x\ge160\).

For the actual finite prefix, put
\[
 c_n=g_n-\sum_{s<m}e^{-A(q_s-q_n)^2}z_s,
 \qquad P=\max_{s<m}|z_s|,\qquad G_m=\sup_{n\ge m}|g_n|.
\]
This source satisfies \(G_m=g_m=\lambda^4 q_m e^{-Aq_m^2}\), since \(x e^{-Ax^2}\) decreases on this interval. On bounded sequences on \(n\ge m\), define \((Tz)_n=-\sum_{m\le s\le n+2,\,s\ne n} e^{-A(q_s-q_n)^2}z_s\). Then \(\|T\|_\infty\le E(D)\) and \(\|c\|_\infty\le G_m+E(D)P\). The unique bounded tail of (1) with this prefix is
\[
 z^*=(I-T)^{-1}c,qquad
 \|z^*-c\|_\infty\le\frac{E(D)}{1-E(D)}[G_m+E(D)P].             \tag{3}
\]
The original forward recursion uniquely recovers slot \(n+2\) from (1) since that slot has strictly positive coefficient. Hence the actual infinite trajectory has \(U=V_\infty=0\) **if and only if** its slots \(z_m,z_{m+1}\) equal \(z^*_m,z^*_{m+1}\). In particular, if either actual signed difference \(|z_j-c_j|\) for \(j=m,m+1\) strictly exceeds the right side of (3), both true physical errors tend to infinity at this fixed parameter. In the case \(U=0\) it specifically proves \(V_\infty\ne0\). Arbitrarily many further powers of \(T\) are allowed, with tail norm at most \(E^{p+1}(G_m+EP)/(1-E)\) after degree \(p\). Every expression through a finite power uses only a finite number of original rows and the known prefix.

The new cutoff \(q_m\asymp D/h\) uses a fixed, arbitrarily large physical gap \(D\) and has no factor growing like \(h^{-1/2}\sqrt{\log(1/h)}\). Both the remote-past bound and the operator error are uniform in all high bands at this cutoff. They avoid accumulation of \(O(h^{-1})\) equal-sized tail errors. Equation (3) nevertheless requires an estimate on the signed actual slots, especially when the earliest prefix dominates \(P\).

## A quantitative defect of the continuum moment at this interface

For the continuum moment in `high_band_gaussian_window.md`, write \(s_h=\sqrt a\,z_0\), \(a\to a_0\), and \(s_h\to s_0\). If one tries to extend the same constant-frequency test by rightward grid quadrature, its response to a single column with starting coordinate \(q\) after removal of its initial phase is exactly
\[
 J_h(q)=(e^h-1)q\sum_{j\ge0} e^{hj}
   \exp[-a q^2(e^{hj}-1)^2/2-s_h q(e^{hj}-1)] .                 \tag{4}
\]
For a sequence with \(hq\to D>0\), the limit is
\[
 J_h(q)\longrightarrow D\sum_{j\ge0}e^{-a_0 D^2j^2/2-s_0Dj}.
 \tag{5}
\]
For each fixed \(j\) the claim follows by elementary expansion; for domination use \(q(e^{hj}-1)\ge Dj/2\) eventually, \(a>1/2\), \(e^{hj}\le e^{j/10}\), and \(-\Re s_h<2\). For sufficiently large \(j\) the outcome is bounded by a constant times \(e^{-c_D j^2}\). At \(D\ge32\), the modulus of the sum of all terms with \(j\ge1\) in (5), divided by \(D\), is bounded by \(\sum_{j\ge1}e^{-D^2j^2/4+2Dj}<1/2\). Consequently \(\liminf |J_h(q)|\ge D/2\), whereas the continuum half-Gaussian moment is exactly zero. At these fixed mesh sizes the constant-frequency discretization has a leading nonzero column defect. Refining the small-mesh scalar error without changing the test cannot turn (4) into an asymptotically vanishing moment here.

A remaining input for the parent is to propagate the nonzero signed source mode from small mesh through order-one mesh, and prove that the actual pair at \(hq_m\simeq D\) lies outside (3) or outside its convergent refinements on the candidates. Pair separation at that interface would reach infinite time by (1)–(3). Neither positive Gaussian coefficients nor large unweighted prestopping residuals imply this two-coordinate comparison: \(z_j\) retains the extra time-dependent Gaussian weight and possible signed cancellation.
