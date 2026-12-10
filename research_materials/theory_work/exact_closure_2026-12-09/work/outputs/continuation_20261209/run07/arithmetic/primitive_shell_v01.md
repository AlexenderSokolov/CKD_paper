# A-L2.3 — Sharp family rates with a single frozen radius

Author: /root/arith07. 2026-12-10. Version 01. Author proof for independent review. The original A-L2.3 remains open.

## Theorem and scope

Use the original task A §10.1 tuple
\(\mathcal P=(d,g_-,g_+,r_-,r_+,c_+,L,\kappa,\sigma)\)
with \(c_+\ge0,\ \kappa>0,\ \sigma>2\). Write \(H(h)=\|h\|_\infty\),
\(m\) for probability Haar measure on \(\mathbb T^2\), and
\[
 b(\alpha)=\inf_{0\ne h\in\mathbb Z^2} H(h)^\sigma\|h\cdot\alpha\|_{\mathbb T},
 \qquad A_\kappa=\{b\ge\kappa\}.
\]
Let \(U\) be the interior of the set of pairs of rotation frequencies realizable by a real conservative companion
\(C=\left(\begin{smallmatrix}A_1&A_2\\I&0\end{smallmatrix}\right)\)
in this output dimension, with an actual
\(g_-I\preceq G\preceq g_+I,\ C^\top GC=G,\ \|[A_1\ A_2]G^{-1/2}\|_{\rm HS}\le L\).
This requires two orthogonal invariant rotation planes of
\(O=G^{1/2}CG^{-1/2}\) with the indicated oriented angles. It imposes no arithmetic requirement in defining \(U\).

**A-L2.3.PRIMITIVE-SHELL.** Suppose either of the following equivalent conditions holds.

1. \(m(U\cap A_\kappa)>0\).
2. Some \(\alpha_0\in U\) satisfies \(b(\alpha_0)>\kappa\).

Then for **any** allowed radius interval, including \(r_-=r_+\), the original class is nonempty and, for every sufficiently large integer label count \(N\),
\[
 \mathcal R_{\mathcal P}(N)
 =\sup_{\mathfrak F_2(\mathcal P),\,V>0}D_N^2/V^2
 \asymp_{\mathcal P}\frac{M_N^{2\sigma}}N,\qquad
 M_N=\frac{\log N}{\log\log N}.                                      \tag{1}
\]
The same order holds for the supremum of \(D_N^2\). Here
\(D_N=\|W_N-W_g\Pi_S\|_{\rm HS}\), \(V=\|W_g\Pi_S\|_{\rm HS}\),
\(W_g=BG^{-1/2}\pi_1,\ B=[A_1\ A_2]\), with the original exponential Fock kernel, full infinite trajectory span, zero initialization, chronological one-pass true-label updates and unit source gain. The \(V=0\) convention is zero error, excluded from the ratio. Constants and threshold refer to a single tuple fixed in advance. Even both radii equal to \(r_-\) and zero constant component suffice for every lower witness. The system may depend on the prescribed \(N\).

Thus for fixed geometry and exponent the result holds throughout
\(0<\kappa<\sup_{\alpha\in U} b(\alpha)\), taking the empty supremum as zero here. The proof supplies a new all-integer lower bound. The common upper bound is the previously reviewed full-spectrum theorem in
**outputs/theory/A_L2_two_frequency_target_tail_remainders.md**, (2), (8)–(9), abbreviated FS. Also \(V\le L\), so this upper bound passes to absolute errors.

## 1. When one arithmetic witness suffices

For almost every \(\alpha\), the infimum defining \(b\) is attained. Indeed, the sum of measures of events \(H(h)^\sigma\|h\cdot\alpha\|<1\) is finite by summing \(8H\) terms at each height \(H\), each at most \(2H^{-\sigma}\). Almost every point belongs to finitely many such events, and a height-one form gives a value at most \(1/2\). A prescribed positive equality at any fixed form has measure zero. This proves 1 implies 2.

For the converse let \(\kappa'=b(\alpha_0)>\kappa\). First,
\[
 \limsup_{R\to\infty}R^\sigma\min_{0<H(h)\le R}\|h\cdot\alpha_0\|=\infty.       \tag{2}
\]
Here \(R\) runs through integers. Otherwise the minimum is at most \(C R^{-\sigma}\) eventually. Let \(H_n\) be successive heights of strict decreases, \(h_n\) a minimizing vector there, and \(v_n=(h_n,p_n)\in\mathbb Z^3\) with \(p_n\) a nearest integer to \(h_n\cdot\alpha_0\). The decreases continue forever by the pigeonhole principle on the multiples of the irrational first coordinate. Writing \(e_n=|h_n\cdot\alpha_0-p_n|\), we have
\[
 \kappa' H_n^{-\sigma}\le e_n\le C(H_{n+1}-1)^{-\sigma},
\]
so consecutive heights have bounded ratios. Every adjacent pair of \(v_n\)'s is independent since heights increase and errors decrease. The determinant of three consecutive vectors is \(O(H_n^{2-\sigma})\) by subtracting the corresponding linear combination from the last column. Hence these integer determinants eventually vanish. All late pairs span the same plane. The cross products are nonzero integer multiples of a fixed primitive integer normal. Replacing each last coordinate by \(h_j\cdot\alpha_0\) changes the cross product by \(O(H_n^{1-\sigma})=o(1)\) and makes it parallel to \((-\alpha_0,1)\), or zero. Thus the fixed normal is parallel to \((-\alpha_0,1)\), impossible since \(\alpha_0\) has irrational coordinates. This proves (2).

Fix a large \(B_0>1\) and take \(R\) arbitrarily large in (2) so the minimum exceeds \(2B_0 R^{-\sigma}/(1-\kappa/\kappa')\). In the square \(Q\) of sup radius \(r=B_0R^{-\sigma-1}\) about \(\alpha_0\), all forms through \(R\) remain admissible. Indeed their losses are at most \(2Rr\), and their margins are at least \(1-\kappa/\kappa'\) times their original distances. Take \(R\) large enough that \(Q\subset U\).

For a dyadic block \(H<H(h)\le 2H,\ H=2^j R,\ j\ge0\), a violating form anywhere on \(Q\) must satisfy
\(\|h\cdot\alpha_0\|\le4rH+\kappa H^{-\sigma}\le 5rH\), since \(\kappa\le1/2\).
When \(rH\le1\), partition the coefficient box into squares of side \(T=(rH)^{-1/\sigma}\). Within one such square the fractional values are separated by at least \(\kappa'T^{-\sigma}=\kappa'rH\), by differencing. Thus \(O_{\kappa'}(1)\) values in each square can qualify. As \(H/T=(rH^{\sigma+1})^{1/\sigma}\ge1\), at most \(O((rH^{\sigma+1})^{2/\sigma})\) forms qualify. Each removes a fraction \(O(\kappa H^{-\sigma}/(rH))\) of \(Q\) by integrating along the coordinate of largest coefficient, crossing a bounded number of periods. The block therefore costs
\[
 O_{\kappa',\sigma}\big(\kappa(rH^{\sigma+1})^{2/\sigma-1}\big).
\]
The sum is \(O_{\kappa',\sigma}(\kappa B_0^{2/\sigma-1})\), less than \(1/4\) upon first fixing \(B_0\) sufficiently large. For blocks with \(rH>1\), the same integration crosses \(O(rH)\) periods, so the sum is \(O(\kappa\sum_{H>1/r}^{\rm dyadic} H^{2-\sigma})=o(1)\) as \(R\to\infty\). This leaves positive area and proves the equivalence.

## 2. Prescribing any sufficiently large primitive resonance

For each primitive integer pair \(h\) of large height \(K\) there exists \(\alpha\in U\cap A_\kappa\) with
\[
 \kappa K^{-\sigma}\le\|h\cdot\alpha\|\le 2\kappa K^{-\sigma}.           \tag{3}
\]
To see this, choose \(\delta\in[\kappa K^{-\sigma},2\kappa K^{-\sigma}]\) satisfying \(\|n\delta\|\ge\kappa(nK)^{-\sigma}\) for all \(n\ge1\). For \(n\le K^\sigma/(4\kappa)\) this holds throughout the interval by \(n\delta\le1/2\). For all larger \(n\) the total excluded measure even on the full unit circle is at most \(2\kappa K^{-\sigma}\sum_{n>K^\sigma/(4\kappa)} n^{-\sigma}=o(K^{-\sigma})\).

Give the circle \(h\cdot\alpha=\delta\pmod1\) translated Haar probability \(\nu_h\), parametrized by translating \(t(h_2,-h_1)\), \(t\) uniform modulo one. Every nonparallel integer form has exactly uniform values on this circle. All parallel integer forms are integer multiples of \(h\) by primitivity and are already safe. Moreover \(\nu_h\to m\) weakly as \(K\to\infty\), uniformly in the translates, because the integral of each fixed nonconstant torus character eventually vanishes. Approximate continuous functions uniformly by trigonometric polynomials.

Put \(\eta=m(U\cap A_\kappa)>0\) and choose a fixed cutoff \(J\) with \(16\kappa\sum_{l>J}l^{1-\sigma}<\eta/4\). The open set in \(U\) imposing strict inequalities through \(J\) has area at least \(\eta\), since finitely many equalities are null. Its \(\nu_h\)-mass eventually exceeds \(\eta/2\), by continuous approximation from below. The discarded nonparallel tail costs at most \(\eta/4\) by exact uniformity. This proves (3), with no finite-cutoff assumption on the surviving point.

## 3. Hitting the mass at every integer without tuning a radius

Set \(s=r_-^2/2\), \(a=-e_1\), \(n\) a total degree, \(j_0=\lceil n/2\rceil\), and
\[
 P(n,j)=e^{-4s}\frac{s^n}{j!(n-j)!}.
\]
For each prescribed large \(N\), take the largest \(n\) with \(NP(n,j_0)\ge n^{2\sigma}\). This exists and tends to infinity. Since the next central mass ratio is \(s/(\lfloor n/2\rfloor+1)\),
\[
 0\le\log [NP(n,j_0)/n^{2\sigma}]=O(\log n),\qquad n\sim M_N
\]
by the failure at \(n+1\) and Stirling's bounds. A step from \(j\) to \(j+1\) costs \(\log((j+1)/(n-j))\). For \(j=j_0+l,\ 0\le l\le n/8\), this is bounded above and below by positive constants times \((l+1)/n\). The first \(j_*\ge j_0\) with \(NP(n,j_*)\le n^{2\sigma}\) thus has \(j_*-j_0=O(\sqrt{n\log n})\), and the logarithmic overshoot is \(o(1)\).

Choose \(j\in[j_*,j_*+\lceil n^{1/4}\rceil]\) with \(\gcd(j+1,n+1)=1\). Indeed, inclusion-exclusion on any interval of \(Z\) consecutive integers gives at least \(Z2^{-\omega(n+1)}-2^{\omega(n+1)}\) such choices, where \(\omega\) counts distinct prime factors. Since \((\omega(n+1)+1)!\le n+1\), one has \(4^{\omega(n+1)}=n^{o(1)}\). The extra log cost is \(O(n^{1/4}\sqrt{\log n/n})=o(1)\). Consequently
\[
 k=(j,n-j),\quad h=k-a=(j+1,n-j),\quad K=H(h)\sim M_N/2
\]
give primitive \(h\) and \(NP(n,j)\sim n^{2\sigma}\). The true Bessel mass
\(p_k=e^{-4s}I_j(2s)I_{n-j}(2s)\)
has the same asymptotic after multiplication by \(N\), since
\(1\le I_l(2s)l!/s^l\le\exp(s^2/(l+1))\) by the positive series. This proves \(Np_k\asymp K^{2\sigma}\) at **every** large integer.

## 4. Genuine physical observation and the infinite-spectrum bound

Take \(\alpha\) from (3) for this \(h\), and a realization from \(U\). Choose whitened initial components of length \(r_-\) on both planes and zero elsewhere. Unwhitening gives a legal adjacent pair. Let \(F=G^{-1/2}\) with block rows \(P,Q\). Since \(CF=FO\), one has \(QO=P\) and \(D=BF=PO\). On either invariant plane \(E_i\),
\[
 \|D|_{E_i}\|_{\rm HS}^2=\|P|_{E_i}\|_{\rm HS}^2
 =\tfrac12\|F|_{E_i}\|_{\rm HS}^2\in[1/g_+,1/g_-].
\]
The A1 physical coefficient at either sign of \(e_i\) has squared norm
\(e^{-2r_-^2}r_-^2\|D|_{E_i}\|_{\rm HS}^2/4\).
Thus \(\|v_a\|\gtrsim_{\mathcal P}1,\ V^2=\sum_b\|v_b\|^2/p_b\) is bounded below and \(V\le L\). This applies to nonseparable realizations too.

Write \(\zeta_l=e^{2\pi i l\cdot\alpha}\), \(t=|\zeta_k-\zeta_a|\asymp K^{-\sigma}\) by (3). In FS (4) the finite background has
\[
 b_k=\frac{p_a}{1-\zeta_k\bar\zeta_a}+O_{\mathcal P}(1).
\]
Indeed for remaining \(\|l\|_\infty\le\log K\) use separation from \(a\) and the triangle inequality to bound inverse distance by \(C(1+\|l\|_\infty)^\sigma\), summable against factorial masses. Up to the FS cutoff \(6\|k\|_\infty\) the remaining inverse distances are \(O(K^\sigma)\), absorbed by the factorial tail beyond \(\log K\). Thus for the full exterior zero \(z_k\), FS (3)–(4) give \(|z_k-\zeta_k|=O(p_k)=o(t)\) and \(\delta_k=|z_k|^2-1\asymp p_k t^2\). The actual numerator \(B_{\rm phys}(z_k)=\sum_b v_b/(1-z_k\bar\zeta_b)\) has norm at least \(cV/t\), since all other physical poles are uniformly separated from \(a\). As \(N\delta_k=O(1)\), the full Hardy tail inequality FS (7) gives
\[
 D_N^2/V^2\gtrsim\delta_k(1+\delta_k)^{-N}t^{-2}
 \gtrsim p_k\asymp M_N^{2\sigma}/N.
\]
This proves (1) for both energy conventions.

## 5. Concrete domains and remaining gap

A single original system with strict metric, readout and arithmetic bounds (the last meaning \(b>\kappa\)) suffices. For openness keep \(P\) fixed, vary the two angles of \(O\) slightly to get \(O'\), and put \(F'=[P^\top,(P(O')^{-1})^\top]^\top\). It remains invertible by continuity. Then \(C'=F'O'(F')^{-1}\) has bottom row blocks \([I\ 0]\) and preserves \(G'=(F')^{-\top}(F')^{-1}\). Its whitened orthogonal matrix is conjugate to \(O'\) by the orthogonal \(G'^{1/2}F'\). All strict physical bounds persist. The original system need have no slack at all in the radius or constant bounds.

For an explicit domain take any \(d\ge2\), \(g_-\le1/8,\ g_+\ge2,\ L\ge\sqrt{d+6}\) and
\[
 0<\kappa<\frac{\sigma-2}{18(\sigma-1)}.
\]
For each active coordinate take \(\alpha_i\in(1/12,5/12)\cup(7/12,11/12)\), \(c_i=\cos(2\pi\alpha_i)\), companion row \((2c_i,-1)\) and metric block with diagonal 1 and off-diagonal \(-c_i\). Use \(c_i=0\) on inactive coordinates. These blocks preserve their metrics by multiplication, have eigenvalues \(1\pm c_i\) for the metric, and contribute \(1/(1-c_i^2)\) each to the squared readout norm. Rotation orientations are freely chosen. The resulting open frequency region of area \(4/9\) lies in \(U\). All exclusions together cost at most \(8\kappa\sum_{l\ge1}l^{1-\sigma}\le8\kappa(\sigma-1)/(\sigma-2)<4/9\), pairing opposite forms. For instance \(d=3,\ g_-=1/8,\ g_+=2,\ r_-=r_+=1,\ c_+=0,\ L=3,\ \sigma=3,\ \kappa=1/50\) is covered.

| Previous upper | New upper | Pointwise lower | Family lower | Unmatched gap | Optimality |
|---|---|---|---|---|---|
| FS \(M_N^{2\sigma}/N\) | unchanged | no new fixed-member assertion | same order at every large integer under 1 or 2 | outside the stated domain | sharp in (1) |

The previous elementary family domain in **Afamily/general_sigma_v02.md** required \(d=2,\ r_-\le1,\ r_+\ge\sqrt3,\ L\ge8\) and \(\kappa\le7(\sigma-2)/(960(\sigma-1))\) with the displayed metric bounds. The new explicit domain contains it for \(\sigma>2\). Nothing here decides the critical \(\sigma=2\) beyond previous results, the largest possible arithmetic constant on a geometry, families confined to its boundary, or the prescribed radical endpoint and valleys. The proof uses neither a finite-height extrapolation nor a change of tuple with \(N\).
