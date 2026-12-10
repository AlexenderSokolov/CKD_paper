# A same-prefix two-layer test and the physical source depth to within bounded additive error

Author /root. Scoped result for B3.4 and B3.6. Fixed compact conservative finite-frequency real AR(2), fixed initial pair, arbitrary fixed actual SPD metric, nonconstant orbit, nonzero physical output. Use the source protocol with zero initialization, unit gain, $T-1$ labels revealed, true final physical residual $r_T^{(l)}$ at integer layer $l$. The norm is Euclidean. We seek
\[
 n_T(\varepsilon_T)=\min\{l\ge0:\sup_{j\ge l}\|r_T^{(j)}\|\le\varepsilon_T\}.
\]
Here $\varepsilon_T>0$, $|\log\varepsilon_T|=o(T)$ and $\|r_T^*\|=o(\varepsilon_T)$ for the true fixed-point residual. In particular **every fixed positive tolerance** is allowed. This quantity concerns every deeper layer of the same prefix. A first hit may be earlier.

## 1. Positive data and result

Use the notation and results of [positive pressure](../../Bsource_general/nonconvolution_pressure_v01.md), [signed entrance](../../Bsource_general/signed_entrance_v01.md), [entrance zeros](../../Bsource_general/signed_zero_slopes_v01.md) and [critical saddle](../../Bsource_completion/critical_saddle_v01.md). The unique zero $c_*\in(0,1)$ of $S(c)=\inf_s(P(s)-cs)$ has optimizer $t$ with $P'(t)=c_*$ and $t>0$ since $P(t)=c_*t$ and $P(t)\ge\log(1+ae^t)>0$ for Gaussian edge lower bound $a>0$.

Write $w_i=G^{1/2}z_i$, $u_i=\|w_i\|^2$, $N=T-1$. The positive sum $A_T(x)=f_N(w_T,x)$ includes every subset of the revealed slots with fugacity $x$ per site, weight the product of successive Gaussian edges including the last edge to the query, empty weight one. The signed polynomial $F_N(w_T,x)$ uses the same weights multiplied by $e^{-u_i/2}(y_i-r_i^*)$ at the first selected site $i$, with zero empty term. Exactly for $l\ge1$,
\[
 r_T^{(l)}=r_T^*+(-1)^lg_T(l),\qquad
 g_T(l)=e^{u_T/2}[x^l]F_N(w_T,x).
\]
The limit $e(s)=\lim_T F_N(w_T,e^s)/A_T(e^s)$ is analytic and not identically zero. Let $k$ be its finite order at $t$, with $k=0$ allowed. Set
\[
 K_T(s)=\log A_T(e^s),\quad U=K_T'(t),\quad V=K_T''(t),
 \quad z_l=(l-U)/\sqrt V,\quad K_T'(s_l)=l,
\]
\[
 D_l=\frac{\exp(K_T(s_l)-ls_l)}{\sqrt{2\pi K_T''(s_l)}},\qquad
 J_l=D_l T^{-k/2}(|H_k(z_l)|+T^{-1/2})
\]
with probabilists' Hermite polynomials. Fix a sufficiently small $\delta>0$ and take integers in $I_T=[(c_*-\delta)T,(c_*+\delta)T]\cap\mathbb Z$. For all large $T$, uniformly on this set,
\[
 \boxed{\quad \max(\|g_T(l)\|,\|g_T(l+1)\|)\asymp J_l,\qquad
 \sup_{j\ge l}\|g_T(j)\|\asymp J_l.\quad}                         \tag{1}
\]
Consequently
\[
 \boxed{\quad n_T(\varepsilon_T)=
    \min\{l\in I_T:J_l\le\varepsilon_T\}+O(1),\quad
    n_T(\varepsilon_T)/T\longrightarrow c_*.\quad}                \tag{2}
\]
The finite test uses only positive partition sums and their derivatives after the system data $c_*,t,k$ are fixed. It does not decide an exact analytic zero by a finite precision oracle.

## 2. Why two adjacent layers suffice

The signed entrance bounds give $K_T/T\to P$ with derivatives locally uniformly on real compact intervals, $K_T''\asymp T$, $K_T'''=O(T)$ near $t$, and exponential accuracy of the analytic signed quotient on a fixed complex neighborhood. Choose $\delta$ so the optimizers, also for $l+1$, stay in that neighborhood, exceed $t/2$, and $\|e(s)\|\asymp|s-t|^k$ on the corresponding real interval (interpret the power as one for $k=0$). All bounds hold also with a slightly larger band. The positive factors $D_{l+1}/D_l$ are bounded above and below by fixed positive constants, by comparing the two minima at either optimizer and using the variance bounds.

If $|z_l|\to\infty$, then $|s_l-t|\asymp |z_l|/\sqrt T$. The Gaussian integral at $s_l$ gives
\[
 g_T(l)/(e^{u_T/2}D_l)=e(s_l)+o(|s_l-t|^k).
\]
Indeed, for angle $\theta$ on the fixed small arc the change of the limiting mark is bounded by $C\sum_{i=1}^k|\theta|^i|s_l-t|^{k-i}$ for $k>0$, by $C|\theta|$ for $k=0$. After rescaling by $\sqrt{K_T''(s_l)}$ the normalized positive characteristic function has a uniform Gaussian bound and its centered integral tends to the standard Gaussian integral. The error relative to $|s_l-t|^k$ vanishes. The complementary marked arc and the quotient replacement have exponential errors by the signed entrance estimates. This argument allows $s_l$ bounded away from $t$. Hence the single norm is comparable to $J_l$ there and the same estimates apply at $l+1$.

For bounded $|z_l|$ put $R_j=\exp(K_T(t)-jt)/\sqrt{2\pi V}$ and $B_j=V^{k/2}g_T(j)/(e^{u_T/2}R_j)$, for $j=l,l+1$. Taylor expansion about either optimizer gives $R_j\asymp D_l$. With $a_k=e^{(k)}(t)/k!\ne0$ and $h(z)=e^{-z^2/2}H_k(z)$ we have
\[
 B_l=a_k h(z_l)+O(T^{-1/2}),\qquad
 B_{l+1}-B_l=V^{-1/2}a_k h'(z_l)+O(T^{-1}).                     \tag{3}
\]
For precision, both normalized integrals use the **same contour** at $t$. With $v=\sqrt V\theta$, the common integrand, before the character $e^{-ivz_l}$ and the measure $dv/\sqrt{2\pi}$, is
\[
 e^{-v^2/2}(iv)^k a_k+O(T^{-1/2}(1+|v|^{k+4})e^{-c v^2})
\]
on $|v|\le T^{1/12}$ by Taylor expansion of the logarithm and the mark, including the exponentially small quotient error. Outside this range the Gaussian and fixed-arc bounds make the integrated errors smaller than every power of $1/T$, even with fixed polynomial weights. Subtraction multiplies the common integrand by $e^{-iv/\sqrt V}-1=-iv/\sqrt V+O(v^2/V)$, which gives the improved error in (3). Gaussian differentiation gives the signs displayed there.

On a fixed bounded interval, when $|H_k(z_l)|$ exceeds a sufficiently large constant times $T^{-1/2}$, the first estimate gives the lower bound. Otherwise $z_l$ approaches the finite set of simple real roots, and $|h'(z_l)|$ stays bounded below. Simplicity also follows from the Hermite differential equation and uniqueness of the initial value problem. The second estimate forces at least one of the two norms to have the required size. For $k=0$ only the first case occurs. The upper bounds follow from both estimates. A sequence violating uniform comparability has either a bounded-offset subsequence or a subsequence tending to infinity in absolute offset. This proves the first assertion of (1).

## 3. Deeper layers and inversion

For $l,l+j$ in the band, $j\ge0$, comparison at $s_l$ gives
\[
 J_{l+j}\le C(1+j)^k e^{-tj/2}J_l.                               \tag{4}
\]
Indeed $D_{l+j}/D_l\le C e^{-s_lj}$. For the polynomial factor, when $|z_l|$ is bounded expand the difference in positive powers of $j/\sqrt V$ and use the $T^{-1/2}$ floor. For large $|z_l|$ use $|H_k(z_l)|\asymp |z_l|^k$.

Let $b=\max I_T$. For $j>b$ the crude positive-majorant bound at $s_b$ is $C\sqrt T D_b e^{-s_b(j-b)}$. To avoid a polynomial loss right next to $b$, first use (4) and the two-layer estimate throughout the slightly larger band of §2. Beyond that band $j-b\ge cT$ for some $c>0$, so the crude bound is $o(J_b)$ even using only $J_b\ge D_b T^{-(k+1)/2}$. Nilpotence gives zero for $j>N$. This proves the remaining assertion in (1). In passing to physical tail norms one adds at most $\|r_T^*\|$ in either direction by the triangle inequality.

Along $l/T\to c$ inside the band, $T^{-1}\log J_l\to S(c)$ by the pressure limit, since the remaining factors are polynomially bounded above and below. Compactness and the strict signs on the two sides show that the minimum $l_0$ in (2) exists for large $T$ and $l_0/T\to c_*$. Take a fixed large $B$. By (4), $J_{l_0+B}\le C(1+B)^k e^{-tB/2}\varepsilon_T$ and $J_{l_0-1-B}\ge C^{-1}(1+B)^{-k}e^{tB/2}J_{l_0-1}$, where $J_{l_0-1}>\varepsilon_T$. By (1) and the fixed-point assumption the first physical tail passes and the second fails for sufficiently large fixed $B$, proving (2). No monotonicity of individual signed errors is needed.

## 4. Explicit correction for fixed tolerance

Suppose $K_T(t)-TP(t)=O(1)$ and $U-c_*T=O(1)$. For each fixed $\varepsilon>0$,
\[
 n_T(\varepsilon)=
 \begin{cases}
 c_*T-\dfrac{k+1}{2t}\log T+O(1),& k\text{ even},\\[4pt]
 c_*T-\dfrac{k+2}{2t}\log T+\dfrac1t\log\log T+O(1),& k\text{ odd}.
 \end{cases}                                                       \tag{5}
\]
Indeed at the indicated rounded depth $l$ we have $D_l\asymp T^{-1/2}\exp(t(c_*T-l))$ by the $O((\log T)^2/T)$ change in optimized exponent. The Hermite factor is comparable to one for even order and to $(\log T)/\sqrt T$ for odd order, by parity and simplicity. Hence $J_l\asymp1$. Use (4) forward and backward by a sufficiently large fixed displacement and apply (1) as above.

Both bounded discrepancies hold whenever the maximum inverse divisor $\Psi(Q)$ over nontrivial characters through length $Q$ on the actual closure (finite labels included) obeys $\log\Psi(Q)=o(Q)$. For the derivative detail, the finite past log increments in the signed entrance paper, equation (4), are uniformly bounded and holomorphic on a common smaller phase strip and complex tilt disk. In its normalized array proof multiply each edge by the product of the small complex phase perturbation and $e^{s-t}$. Their product is uniformly close to one, so the contraction and the bounded increment logarithm persist. For real $s$ near $t$ and real phases the increment with $n$ preceding sites differs from that with $n+1$ by $O(\rho^n)$ uniformly for a fixed $\rho<1$. The second tilt derivatives are uniformly bounded by Cauchy. A real difference quotient of step $\rho^{n/2}$ gives $O(\rho^{n/2})$ for the difference of first derivatives, uniformly on a smaller real interval. Thus the limiting increment and its first derivative give summable errors along the finite prefix. Both limits are analytic in phase on a smaller strip by local boundedness, normal families and uniqueness from the real torus. Their means are $P(t)$ and $P'(t)$ by the pressure limit and differentiation of the real uniform increment limit. Exponential Fourier decay times subexponential inverse gaps is summable, so the two orbit sums differ from their $N$-term means by bounded quantities, as required. A finite closure gives bounded discrepancies directly by periodicity of the limiting increment.

Formula (2) needs neither discrepancy hypothesis. Formula (5) makes no claim that positive entrance orders occur in every physical class. Constants are fixed-system constants. Neither formula determines the first successful layer, the matched-row depth, or tolerances below the physical fixed-point floor.
