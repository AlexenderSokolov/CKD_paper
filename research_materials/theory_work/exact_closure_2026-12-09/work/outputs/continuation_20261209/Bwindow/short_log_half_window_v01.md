# B3.6 — Short logarithmic depth: the strict half-exponent window

Author: /root, run chatgpt-ckd-research-20261209. Status: AUTHOR THEOREM; independent equation and adversarial reviews required. Parent B3.6 remains PARTIAL.

This manuscript makes the unreviewed route recorded in historical board posts 570–571 and 583–584 explicit. It retains the fixed physical system and proves an improvement of the strict condition in the earlier short-log manuscript. It does not decide the physical spectral edge or the critical equality.

## 1. Fixed object and statement

Fix $\rho=\sqrt[3]2$, $\alpha_j=2\pi(\rho^j-1)$ for $j=1,2$, $\theta_t=(t-1)\alpha$, and $x_{t,j}=\cos\theta_{t,j}$. The genuine AR(2) recurrence is $x_{t+1,j}=2\cos(\alpha_j)x_{t,j}-x_{t-1,j}$. Use the actual adjacent state $z_t=(x_t,x_{t-1})$ and the actual next-slot label $y_t=x_{t+1}$. In the two phase-plane coordinates $v_j=(\cos\theta_j,\sin\theta_j)$, the actual metric has diagonal blocks $2I_2$ and symmetric off-diagonal block $\operatorname{diag}(3/4,1/4)$. Pull it back to adjacent-state coordinates. No reference metric is substituted.

Let $K_{ts}=\exp(z_t^\top Gz_s)$, $\kappa_s=K_{ss}$,
$$
Q_{ts}=\mathbf1_{s\le t}K_{ts}/\kappa_s,\quad
Z_t=\sum_{s\le t}Q_{ts},\quad A_T=\operatorname{diag}(Z)^{-1}Q_T,\quad U_T=I-A_T.
$$
Both matched-row branches use this same diagonal-inclusive row denominator. For each prefix the zero-start physical residual obeys
$$
r^{(0)}=y,\qquad r^{(L+1)}=U_T r^{(L)}+\operatorname{diag}(A_T)y.
\tag{1}
$$
The last slot sees $T-1$ revealed labels. The recurrence contains a diagonal drive; it is never replaced by a homogeneous recursion for the physical residual.

Let $\mathcal A$ be the actual Haar row operator on the two-torus. Work in its normalized positive reversible probability measure $\pi$. Its positive self-adjoint contraction factorization is $\mathcal A=PP^*$, $S=P^*P$, with the actual physical half-order source $y_1=Pa$. Replace $a$ by its projection onto $(\ker P)^\perp$. Set
$$
\nu_y(E)=\|E_{\mathcal A}(E)y_1\|_{L^2(\pi)}^2,\quad
\lambda_*=\inf\operatorname{supp}\nu_y,\quad q_*=1-\lambda_*.
$$
The first output is nonzero and nonconstant. The existing physical spectral certificate also gives $q_*>0.909$, so in particular $0<q_*\le1$. The result below uses the actual $q_*$ and requires no new decimal spectral bound.

For every fixed $c>0$, put
$$
L(t)=\max(1,\lfloor c\log t\rfloor),\qquad
E_c^{(1)}(T)=\max_{\lceil T/2\rceil\le t\le T}|[r_t^{(L(t))}]_1|.
$$
If
$$
c\log(1/q_*)<\tfrac12,
\tag{2}
$$
then
$$
\lim_{T\to\infty}\frac{\log E_c^{(1)}(T)}{\log T}=c\log q_*.
\tag{3}
$$
The same limit holds for the maximum of the original two-dimensional Euclidean physical error on that window. Every constant and eventual threshold may depend on this fixed system and on the previously fixed $c$.

Additional statements proved below are an all-finite-depth approximation bound (8), a lower bound on the number of near-matching slots (11), and a conditional main-profile formula (12) when $\lambda_*>0$.

## 2. Auditable inputs

The dependency manifest accompanying this manuscript binds the exact versions of:

- B_METRIC_ORBIT.md §§3–5: actual reversible Haar factorization, half-order physical source, bounded real/complex evaluation, and uniform analytic bounds for ideal layers.
- B3_fixed_nonconformal_high_frequency_compact.md, fixed-system section: this exact actual metric and physical label; the cubic-field norm proof of a polynomial divisor bound.
- B_PROPAGATION_CRITICAL_TAIL.md §§1–3: under the single-primitive summability condition, all normalized prefix powers have one uniform $\ell^2$ bound.
- B3_physical_short_log_window_rate.md: the earlier strict quarter-exponent statement and its unchanged physical definitions.
- B3_physical_spectral_sign_bound.md and its existing thirtieth reviews: only the already reviewed positivity bound on $q_*$; its stronger numerical refinements are unnecessary here.

For clarity, the polynomial divisor hypothesis used here follows directly from the fixed cubic system. For a nonzero integer pair $h$, the closest-integer form $h_1\rho+h_2\rho^2-m$ is a nonzero algebraic integer. Its two other conjugates are $O(1+|h|_1)$, so its real magnitude is at least $C(1+|h|_1)^{-2}$. Consequently each nontrivial Fourier geometric sum is bounded by a fixed multiple of $(1+|h|_1)^2$. This is sufficient for every exponential Fourier sum below. No claim for arbitrary Liouville frequencies is used.

## 3. Ideal layers and uniform true forcing

Define $f_j=(I-\mathcal A)^j y_1=P(I-S)^j a$. Under the polar decomposition, $\nu_y$ is $\lambda$ times the $S$-spectral measure of $a$. Removing $\ker P$ removes a possible zero atom. Multiplication by $\lambda$ does not change the positive spectral support or its infimum. Thus
$$
\|(I-S)^j a\|\le q_*^j\|a\|,\qquad \|f_j\|_\infty\le Cq_*^j.
\tag{4}
$$
Also the $f_j$ are uniformly bounded on one fixed nonzero complex strip for all $j\ge0$, because $\|(I-S)^j a\|\le\|a\|$ and the Fock evaluation map has a common strip bound. This latter bound, not a possibly shrinking spectral strip, is used for geometric sums.

Let $\mathcal J_T$ sample the same physical orbit at its first $T$ slots. Set
$$
H^{(j)}=(\mathcal J_T\mathcal A-A_T\mathcal J_T)f_j
       +\operatorname{diag}(A_T)\mathcal J_T y_1.
$$
Multiplying its first term at slot $t$ by $Z_t$ gives a sum over the same $t$ source phases of
$$
q_G(\theta_t,\varphi)\big[(\mathcal A f_j)(\theta_t)-f_j(\varphi)\big].
$$
Its Haar mean in $\varphi$ is exactly zero. The common strip bound and the polynomial divisor estimate give a geometric-sum bound independent of $t,j$ and the real query phase. Since $Z_t\ge q_-t>0$ and $y_1$ is bounded, both terms give
$$
|H_t^{(j)}|\le F/t\qquad(t\ge1,\ j\ge0)
\tag{5}
$$
with one fixed finite $F$. Induction in (1), with $r^{(0)}=\mathcal J_T f_0$, gives the exact same-orbit identity
$$
r^{(L)}-\mathcal J_T f_L
 =\sum_{j=0}^{L-1}U_T^{L-1-j}H^{(j)}.
\tag{6}
$$
There is no replacement of actual layer forcing by freely chosen inputs.

## 4. A stronger short-depth propagation estimate

Write $\xi_t=\kappa_t^{-1/2}$, $\widetilde A=\operatorname{diag}(\xi)A_T\operatorname{diag}(\xi)^{-1}$ and $\widetilde U=I-\widetilde A$. Compactness gives positive uniform upper and lower bounds on $\xi_t$. The normalized Gram has unit diagonal and all entries of modulus at most one. Therefore
$$
\|e_t^\top\widetilde A\|_2\le\frac{\sqrt t}{Z_t}
 \le \frac1{q_-\sqrt t}.
$$
The critical-tail theorem applies to this cubic rotation and its actual analytic metric, and yields a finite $C_M$ such that $\|\widetilde U_T^k\|_{2\to2}\le C_M$ for every prefix and every $k\ge0$. For any actual normalized forcing vector $h$ satisfying $|h_s|\le F_0/s$, its finite-prefix norm is at most $F_0\pi/\sqrt6$. The exact telescoping polynomial identity
$$
\widetilde U^k h=h-\sum_{i=0}^{k-1}\widetilde A\widetilde U^i h
$$
then gives, including $k=0$,
$$
|(\widetilde U^k h)_t|
 \le \frac{F_0}{t}
 +\frac{C_MF_0\pi}{q_-\sqrt6}\frac{k}{\sqrt t}.
\tag{7}
$$
All quantities may be restricted to the first $t$ slots by causality. Applying (7) to each actual forcing in (6), summing $k=0,\ldots,L-1$, and converting back to physical units proves
$$
|[r_t^{(L)}]_1-f_L(\theta_t)|
 \le C_1\frac L t+C_2\frac{L(L-1)}{2\sqrt t}
 \le C\left(\frac L t+\frac{L^2}{\sqrt t}\right).
\tag{8}
$$
This is valid for all integers $t\ge1,L\ge0$. The equality case $L=0$ has zero difference. At $t=1$ the first physical residual is retained by (1); (8) is a bound, not a claim of first-slot learning. For very large $L$ the bound may be uninformative. The former $CLt^{-1/4}$ estimate remains independently available and can be combined by taking the smaller bound.

## 5. The window lower bound and the strict half threshold

For any fixed $0<a_0<q_*$, the mass $m(a_0)=\nu_y((0,1-a_0))$ is strictly positive. Bounded equivalence of $\pi$ and Haar probability $m_H$ gives
$$
\int|f_j|^2\,dm_H\ge C^{-1}m(a_0)a_0^{2j}.
\tag{9}
$$
The same fixed-strip analyticity gives a Fourier bound on $|f_j|^2$ uniform in $j$. On real phases $f_j$ is real; its square has the analytic extension $f_j(z)^2$. For any consecutive interval of $n$ actual slots, the cubic divisor bound yields
$$
\left|\frac1n\sum_{t=s}^{s+n-1}|f_j(\theta_t)|^2
             -\int|f_j|^2\,dm_H\right|\le C/n,
\tag{10}
$$
uniformly in $s$ and $j$. This is an exact deterministic geometric-sum estimate.

Across $[\lceil T/2\rceil,T]$, the integer function $L(t)$ has at most $2+\lceil c\log2\rceil$ constant contiguous pieces for all sufficiently large $T$. One piece has length at least a positive $c$-dependent multiple of $T$. Denote its depth by $j_T=c\log T+O_c(1)$.

Under (2), choose $a_0<q_*$ sufficiently close to $q_*$ that $c\log(1/a_0)<1/2$. Then $a_0^{2j_T}\asymp_{a_0,c}T^{2c\log a_0}$ dominates $T^{-1}$. Equations (9)–(10) give an actual slot in this piece with $|f_{j_T}(\theta_t)|\ge C_{a_0,c}T^{c\log a_0}$. At that same slot, (8) is $O_c((\log T)^2T^{-1/2})=o(T^{c\log a_0})$. Hence $E_c^{(1)}(T)\ge C'_{a_0,c}T^{c\log a_0}$.

Conversely (4) and (8) give $E_c^{(1)}(T)\le CT^{c\log q_*}+O_c((\log T)^2T^{-1/2})$. First take upper/lower logarithmic limits in $T$, then let $a_0\uparrow q_*$. This proves (3), including $q_*=1$. In that case (3) says the logarithmic exponent is zero; it does not say the error has a positive limit.

There is also a quantitative count. On the chosen platform, (9)–(10) give average squared mass at least $c_a a_0^{2j_T}$, while (4) bounds each squared value by $Cq_*^{2j_T}$. The number above $(c_a/2)a_0^{2j_T}$ is consequently at least
$$
c_{a_0,c}T(a_0/q_*)^{2j_T}
 \asymp_{a_0,c}T^{1-2c\log(q_*/a_0)}.
\tag{11}
$$
On all those slots (8) is smaller than half the ideal magnitude for large $T$, after reducing the constant. Their actual first physical errors are bounded below by $c'_{a_0,c}a_0^{L(t)}$. Thus every fixed $\delta>0$ permits a choice of $a_0$ giving at least $C_\delta T^{1-\delta}$ such slots in every sufficiently late doubled window. This does not assert a positive limiting proportion or a lower bound at every slot.

## 6. Two physical outputs and the conditional profile

The fixed phase-plane metric, actual kernel, row denominator and reversible measure are invariant under simultaneous exchange of the two phase planes and under $(\theta_1,\theta_2)\mapsto(-\theta_1,-\theta_2)$. Their induced unitary operators commute with $\mathcal A$ and its spectral projections. Exchange identifies the spectral measures of $\cos\theta_1,\cos\theta_2$, and separately of $\sin\theta_1,\sin\theta_2$. Simultaneous reflection makes each cosine even and each sine odd, so all their even/odd mixed spectral terms vanish.

The actual labels are $y_j=\cos\alpha_j\cos\theta_j-\sin\alpha_j\sin\theta_j$. All four coefficients are nonzero: a zero would require the corresponding irrational $\rho^j-1$ to be an integer multiple of one quarter. Therefore each label's positive spectral support is the union of the same cosine and sine supports. Both have the same $q_*$. Repeating (4) and (8) for the second label gives the Euclidean upper bound; the first coordinate gives the Euclidean lower bound. This proves the vector form of (3) without changing the physical output.

If additionally $\lambda_*>0$, compactness of $\mathcal A$ makes that edge an isolated positive eigenvalue in the actual source support. Put $a_*=E_S(\{\lambda_*\})a$ and $F_*=Pa_*\ne0$. The next supported eigenvalue, if present, is separated from $\lambda_*$. The spectral theorem and bounded phase evaluation give $q_*^{-j}f_j\to F_*$ uniformly in phase. From (8) and (2),
$$
q_*^{-L(t)}[r_t^{(L(t))}]_1-F_*(\theta_t)\longrightarrow0.
\tag{12}
$$
Thus slots whose phase stays in a fixed set $|F_*|\ge\eta>0$ have a pointwise matching geometric magnitude. No such lower assertion is made at the profile's zeros. Formula (12) is conditional and does not decide whether this fixed physical label actually has a positive edge.

## 7. What remains open

The equality $c\log(1/q_*)=1/2$, larger-$c$ matching, the value or sign of $\lambda_*$, and unqualified all-slot lower bounds are not proved. The estimate is for this fixed mixed-metric physical system; it does not settle arbitrary strong-divisor systems. B3.3-paths, B3.4 and B3.6 retain their full original obligations. The strictly larger accepted parameter interval may be recorded only after two distinct nonauthor reviews of this exact version.
