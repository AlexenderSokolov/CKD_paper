# A clipped Fourier discrepancy for the physical matched-row middle integral

Author `/root/joint07`, 2026-12-10. Candidate subtheorem for B3.3-universal, B3.3-paths and the ordered propagation part of BP.2. No parent closure or optimality claim.

## 1. Result

Fix one real compact finite-frequency AR(2), its actual positive definite metric, initial adjacent state and physical labels $y_t=Bz_t$. Keep zero initial predictions, gain one, the original common denominator including the diagonal and $N=T-1$ revealed labels. Use actual merged characters on the phase closure $H$ of the orbit, with probability Haar measure $m$, step $\alpha$ and quotient length given by shortest ambient $\ell^1$ representative. Include all finite factors. Write
\[
 D(k)=\max\big(\{1\}\cup\{|1-\chi_u(\alpha)|^{-1}:0<|u|\le k\}\big),
 \qquad \gamma=\limsup_{k\to\infty}k^{-1}\log D(k).
\]
Each $D(k)$ is finite since the rotation is dense on its own closure. Let $b>0$ be an available exponent for the Fourier series of the reciprocal physical Haar denominator $1/d$, in the sense that the exponentially weighted absolute sum is finite at every width $0<\sigma<b$. In particular the common width in the earlier exponential-divisor theorem suffices. Take the fixed $0<c<1/2$ given in Buniform/outer_shell_v01 §3, reducing it if necessary. All constants below may depend on the fixed system and chosen strict margins.

Define
\[
 E_\sigma(T)=\sup_{k\ge1} e^{-\sigma k}\min(1,D(k)/T),\qquad
 V=\min(L,T^{1-c}).
\]
For any $0<\rho<1$ and $\varepsilon>0$, the true terminal residual tends to zero along every joint sequence $T,L\to\infty$ on which
\[
 E_\sigma(T)^\rho V^{1/2+\varepsilon}\min(V,\sqrt T)\longrightarrow0.
 \tag{1}
\]
Here $\sigma,\rho,\varepsilon$ are fixed along the sequence. More precisely the expression in (1) times a constant bounds the integrated discrepancy in the shifted middle band defined below. The omitted terms tend to zero jointly. The discrepancy is one contribution to the ordered physical Duhamel error, retaining its true target and prefix. No explicit finite tolerance threshold for the omitted terms is claimed.

For $\gamma<\infty$ let $a=\min(1,b/\gamma)$, taking $a=1$ when $\gamma=0$. The following are consequences.

* Every joint path succeeds if $a>1-c/2$. This includes $\gamma=b$ and extends the strict $\gamma<b$ comparison into $\gamma>b$ when $\gamma<b/(1-c/2)$.
* For $L=O(T^\beta)$ tending to infinity put $x=\min(\beta,1-c)$. It suffices that $x/2+\min(x,1/2)<a$. In particular every positive logarithmic slope succeeds for every finite $\gamma$. With $a\le3/4$ the power range includes $\beta<2a/3$, and with $a>3/4$ it includes $\beta<2a-1$. Only positive powers are meant here.
* Even when $\gamma=\infty$, all positive logarithmic slopes succeed if $\log\log(e+D(k))=o(k)$. Condition (1) also applies directly to subsequences.

The comparison is between sufficient conditions. A width need not be maximal. Equality in the strict tests, outside the reach of (1) or another accepted result, carries no failure assertion.

## 2. The actual forcing at one imaginary parameter

Write $w(\theta)=G^{1/2}z(\theta)$, $\Phi(\theta)=\bigoplus_{n\ge0}w(\theta)^{\otimes n}/\sqrt{n!}$, $\xi=\exp(-\|w\|^2/2)$ and $f=\xi\Phi$. Use real features on the real orbit, extended complex linearly for states. Write
\[
 k(\theta,\varphi)=\xi(\varphi)^2\exp(w(\theta)^\top w(\varphi)),\quad
 d(\theta)=\int k(\theta,\varphi)\,dm(\varphi),\quad
 Z_t=\sum_{j\le t}k(\theta_t,\theta_j).
\]
Both $d$ and $Z_t/t$ are bounded above and below by positive constants. In unit-feature coordinates
\[
 A_{tj}=\mathbf1_{j\le t} f_t^* f_j/Z_t,\qquad b_t^{\rm in}=\xi_t y_t,\qquad
 u(p)=(I+pA)^{-1}b^{\rm in}.
\]
The terminal physical homogeneous layer coefficient corresponds to $u_T(p)/\xi_T$. We handle one scalar output.

For the physical Haar operator $\mathcal A$ with kernel $k/d$ set $F_p=(I+p\mathcal A)^{-1}y$ and $p=iv$, $R=|v|\ge1$. To see the regularity used below, let $P x=\Phi^*x/d$ into $\mathcal H=L^2(d\xi^2\,dm)$. Then $\mathcal A=PP^*$ and $S=P^*P$ is bounded positive. Indeed $P^*g=\int \xi^2\Phi g\,dm$. For the genuine output $y(\theta)=a_0^\top w(\theta)$ choose
\[
 a_*=\int \xi(\varphi)^2 \partial_{a_0}\Phi(w(\varphi))\,dm(\varphi).
\]
The derivative is in the whitened state variable. Its pairing with $\Phi(\theta)$ equals $y(\theta)\exp(w(\theta)^\top w(\varphi))$, so $Pa_*=y$. Its norm is finite by the bounded state and the factorial expansion. Therefore
\[
 F_p=P a(p),\qquad a(p)=(I+pS)^{-1}a_*,\qquad
 \|a(p)\|\le C,\qquad \|F_p\|_{\mathcal H}\le C R^{-1/2}.
 \tag{2}
\]
The last bound follows from $\sqrt\lambda/|1+iv\lambda|\le C R^{-1/2}$ on $\lambda\ge0$. The continuous representatives satisfy the resolvent equation pointwise by this representation.

Write $W_\sigma$ for the norm $\sum_u e^{\sigma |u|}|\widehat g(u)|$. Quotient length is subadditive, so products are bounded by products of norms. The orbit map $w$ is a finite character sum. The functions $k(\theta,\cdot)$ have bounded $W_\sigma$ norms uniformly in the real query, by the exponential power series. For each $\varepsilon>0$,
\[
 \|d F_p\|_{W_\sigma}+\|F_p\|_{W_\sigma}\le C_\varepsilon R^{-1/2+\varepsilon}.
 \tag{3}
\]
Indeed the Fock degree $n$ contribution to $dF_p$ has $W_\sigma$ norm at most $C C_\sigma^n/\sqrt{n!}$ by tensor multiplication and (2). It is supported on characters of length at most $n d_0$, where $d_0\ge1$ bounds the state frequencies. Outside the length ball $K$, the resulting tail is $O(\exp[-c_1 K\log(K+2)])$ for sufficiently large $K$ by the factorial bound. On the ball there are polynomially many characters by the quotient description. Cauchy–Schwarz, Parseval, (2) and bounded positive weights give a bound $C e^{\sigma K}(1+K)^m R^{-1/2}$ there for some fixed integer $m$. Taking $K$ of order $\log R/\log\log R$ with sufficiently large constant for large $R$ proves the first estimate. Multiplying by $1/d$ proves the second. These arguments also bound the pointwise norm.

For every real query the function
\[
 g_{p,\theta}(\varphi)=k(\theta,\varphi)
       [(\mathcal A F_p)(\theta)-F_p(\varphi)]
\]
has zero Haar mean and $W_\sigma$ norm at most $C_\varepsilon R^{-1/2+\varepsilon}$ by (3) and the averaging property. Define the true numerator
\[
 B_t(p)=\xi_t\sum_{j\le t}g_{p,\theta_t}(\theta_j).
\]
Geometric summation bounds every nonconstant character by $\min(t,2D(|u|))$. For $1\le t\le T$,
\[
 |B_t(p)|\le C_\varepsilon R^{-1/2+\varepsilon}t E_\sigma(t)
 \le C_\varepsilon R^{-1/2+\varepsilon} t^{1-\rho} T^\rho E_\sigma(T)^\rho .
 \tag{4}
\]
The last inequality uses $E_\sigma(t)\le\min(1,(T/t)E_\sigma(T))$. This clipping before summation removes the need for a bounded infinite rotation primitive.

## 3. Ordered causal propagation

Let $h_t=\xi_t F_p(\theta_t)$. Direct substitution using the actual $Z_t$ gives
\[
 u-h=p\,x,\qquad (I+pA)x=(B_t/Z_t)_{t\le T}.
\]
For $P_t=f_t f_t^*$ and $D_t=I-pP_t/(Z_t+p)$ put $X_t=p\sum_{j<t}f_j x_j$. Then
\[
 x_t=(B_t-f_t^*X_t)/(Z_t+p),\qquad
 X_{t+1}=D_tX_t+\frac p{Z_t+p} B_t f_t,\qquad X_1=0 .
\]
With $v_T=f_T$ and $v_t=D_t^*v_{t+1}$ the exact terminal identity is
\[
 f_T^* X_T=\sum_{t<T} B_t(v_{t+1}-v_t)^* f_t.
\]
At $p=iv$ the factors contract and the squared increments telescope exactly,
\[
 \|v_{t+1}-v_t\|^2=\|v_{t+1}\|^2-\|v_t\|^2,\qquad
 \|v_{t+1}-v_t\|\le C R/t .
\]
In particular their squared sum is at most one. Thus
\[
 \sum_{t<T}t^{1-\rho}\|v_{t+1}-v_t\|
 \le C_\rho T^{1-\rho}\min(R,\sqrt T).
\]
Here the two bounds use $\sum_{t<T}t^{-\rho}\le C_\rho T^{1-\rho}$ and ordinary Cauchy–Schwarz, respectively. The terminal division by $|Z_T+p|\ge c_2 T$ in (4) now gives
\[
 |x_T(iv)|\le C_{\varepsilon,\rho} E_\sigma(T)^\rho
          R^{-1/2+\varepsilon}\min(R,\sqrt T).
 \tag{5}
\]
All factors and the discrepancy come from the same fixed system. In particular no actual denominator has been replaced by its Haar asymptote in this ordered propagation.

## 4. Returning to the specified integer layer

Use the coefficient integral from B3_metric_prefix_to_terminal §1 and Buniversal_finish/signed_linear_tail_v01. Up to orientation and the constant $1/(2\pi i)$ it is
\[
 \int_{\Re p=-1/2} (1+1/p)^L u_T(p)\frac{dp}{p}.
\]
For $L>T\log T$ and $T\to\infty$ the full physical conclusion follows from Buniform/deep_loglog_v01 (1)–(2). Restrict the rest to $L\le T\log T$. Then $V\ge\sqrt L$ eventually. On the original vertical line the part $|\Im p|\le\sqrt L$ tends to zero by Bjoint_stability/imaginary_axis_drive_v01 part 3. The part $|\Im p|\ge V$ tends to zero by Buniversal_finish/signed_linear_tail_v01 (1) at $V=L$ or by Buniform/outer_shell_v01 §1 at $V=T^{1-c}$. The split can alternate on the same path.

Shift each of the two remaining segments to $\Re p=0$ with the same imaginary endpoints. No pole occurs in either rectangle, since the finite-prefix poles of $u$ lie at $-Z_j\le-1$ and the coefficient pole at zero lies outside. For $-1/2\le\Re p\le0$, $|\Im p|\ge\sqrt L$, one has
\[
 |1+1/p|^{2L}=(1+(1+2\Re p)/|p|^2)^L\le e .
\]
The uniform bound on $u_T$ in the right half-plane of Buniversal_finish/signed_linear_tail_v01 shows that the four connecting segments cost $O(1/\sqrt L)$ together. On the shifted segments use $u_T=h_T+p x_T$. The $h_T$ contribution is $O(L^{-1/4+\varepsilon/2})$ by (3) for $0<\varepsilon<1/2$. Bounding the absolute integral of $x_T$ by (5) gives at most
\[
 C E_\sigma(T)^\rho \min(V,\sqrt T)\int_1^V R^{-1/2+\varepsilon}\,dR
 \le C' E_\sigma(T)^\rho V^{1/2+\varepsilon}\min(V,\sqrt T).
\]
A larger $\varepsilon$ in (1) implies the condition with any smaller positive value. This proves the homogeneous assertion. Restore the bounded $\xi_T^{-1}$ and the exact terms $r_T^*-(M_{\rm phys}^L r^*)_T$ tending to zero uniformly over depths at late slots by B3_matchedrow_residual_stability §2. Taking the finitely many output coordinates proves (1) in physical units. This argument gives no uniform pointwise covariance estimate for arbitrary feature drives.

## 5. Arithmetic consequences and remaining scope

For each $0<q<a$ choose $g>\gamma$ and $\sigma<b$ with $qg<\sigma$. Then $D(k)\le C_g e^{gk}$ and $\min(1,D(k)/T)\le(D(k)/T)^q$, so $E_\sigma(T)\le C_g^q T^{-q}$. With $V=O(T^x)$ condition (1) follows if $x/2+\min(x,1/2)<a$ by taking $q$ close to $a$, $\rho$ close to one and $\varepsilon$ small. For unrestricted $V\le T^{1-c}$ the left side is $1-c/2$. The same argument covers $L=O(\log T)$ by taking any sufficiently small positive power as an upper bound.

If $\log\log(e+D(k))=o(k)$, split the supremum at $k_0=\lceil C_0\log\log T\rceil$. The low portion is at most $D(k_0)/T=T^{-1+o(1)}$, since $\log(e+D(k_0))=(\log T)^{o(1)}$. The rest is at most $(\log T)^{-\sigma C_0}$. Taking $C_0$ large gives (1) on every fixed logarithmic path.

The proof retains an arithmetic requirement through the decay speed of $E_\sigma$. Arbitrarily slow decay is not handled. The bounds are sufficient, with no conclusion about necessity at equality, the unrestricted joint assertion, source layer iterations, or matching lower rates. No ledger promotion follows from this manuscript alone.
