# Quantitative physical logarithmic envelope and a stronger inverse-moment obstruction

Author /root. Further partial result for Q-FINE-RATE in B3.6. This manuscript uses the fixed cubic example of [the spectral edge paper](../../Bspectral_edge/physical_spectral_edge_v01.md) §§1–4, [the half-window comparison](../../Bwindow/short_log_half_window_v01.md) (8),(10), and [the full-torus frame estimate](../frame/complex_orbit_v01.md) (1) with the synthesis convention in [finite drive](../joint/finite_drive_v01.md) (3),(4). The two bounds are proved separately. The lower obstruction does not require the new frame theorem.

## 1. Statement

Take $\rho=\sqrt[3]2$, $\alpha_j=2\pi(\rho^j-1)$, $\theta_t=(t-1)\alpha$, $x_{t,j}=\cos\theta_{t,j}$ for $j=1,2$. The adjacent-state metric in the two cosine-sine planes has diagonal blocks $2I_2$ and both off-diagonal blocks $\mathrm{diag}(3/4,1/4)$. Use the real physical next pair of outputs, zero start, unit gain, actual common matched row denominator including the diagonal and $t-1$ revealed labels. For a fixed $c>0$, let $E_c(T)$ be the maximum absolute first-coordinate residual over $\lceil T/2\rceil\le t\le T$ at $L(t)=\max(1,\lfloor c\log t\rfloor)$. Both conclusions also hold for the maximum Euclidean residual over that window. Write
\[
 M(x)=\frac{\log x}{\log\log x},\quad H_T=M(\log T),\quad
 u_\infty=\tfrac12\log(9/2)
\]
for sufficiently large arguments. There is $b_0>0$ such that, for all sufficiently large integers $T$,
\[
 E_c(T)\le C_c(\log T)^{-1/2}e^{-b_0\sqrt{H_T}}.                  \tag{1}
\]
In the other direction, for **every** $a>u_\infty$,
\[
 \limsup_{T\to\infty}(\log T)e^{aH_T} E_c(T)=\infty.               \tag{2}
\]
In particular the lower limit of $-\log E_c(T)/\log\log T$ is in $[1/2,1]$ with the usual extended convention at zero. Any claimed all-window upper bound with a pure logarithmic exponent greater than one fails. For the first-coordinate reversible operator of the spectral edge paper,
\[
 y\notin\mathrm{ran}\,A^{1+\epsilon},\qquad
 \int\lambda^{-2-2\epsilon}\,d\nu_y(\lambda)=\infty
 \quad(\epsilon>0).                                                \tag{3}
\]
This strengthens the earlier obstruction at $3/2$. The endpoint $y\in\mathrm{ran}\,A$ is not decided.

## 2. Upper bound

Use $w$ for the whitened state, $b=e^{-\|w\|^2}$, $\Phi$ for the exponential features, $d(\theta)=\int\langle\Phi(\theta),\Phi(s)\rangle b(s)\,dm(s)$, $\pi=bd\,m$, and $m$ Haar probability. Both $b,d$ on real phases are bounded above and below by positive constants. Here and below $\Phi(\theta)$ abbreviates $\Phi(w(\theta))$. The real evaluation map $P$ into $\mathcal H=L^2(\pi)$ is $PX=\langle\Phi,X\rangle/d$. Hence $P^*g=\int\Phi b g\,dm$ and $A=PP^*$ is a positive injective contraction. The physical derivative mean $\bar U$ in the actual feature span satisfies $P\bar U=y$ for either output. The full product hypothesis holds by independence of $1,\rho,\rho^2$ and the plane coordinates are invertible linear images of the adjacent states.

The frame estimate, with real parts taken if necessary, supplies $g_K=h_K/b$ satisfying
\[
 \|\bar U-P^*g_K\|\le C e^{-b_1\sqrt K},\qquad
 \|g_K\|_{\mathcal H}\le C e^{C K\log(K+2)}.
\]
Apply $(I-A)^j$ to $y=P(\bar U-P^*g_K)+Ag_K$. By spectral calculus $\|(I-A)^jP\|\le Cj^{-1/2}$ (square the operator norm) and $\|(I-A)^j A\|\le Cj^{-1}$. With $K=\lfloor\gamma M(j)\rfloor$ for a sufficiently small fixed $\gamma>0$ the second term costs at most $Cj^{-3/4}$. For some $b_2>0$ this gives
\[
 \|F_j\|_{\mathcal H}\le Cj^{-1/2} e^{-b_2\sqrt{M(j)}},\qquad F_j=(I-A)^jy.
\]
By the half-window paper §3 the $F_j$ have uniform analytic bounds on a fixed strip (also immediate from $F_j=P(I-P^*P)^j\bar U$ and real positivity of $d$). Their Fourier tail above $C_0\log j$ in length has absolute sum $O(j^{-2})$ for large $C_0$. The remaining absolute sum is at most $C(\log j)\|F_j\|_{\mathcal H}$ by Cauchy–Schwarz and equivalence with Haar. Since $\log\log j=o(\sqrt{M(j)})$, this proves the same uniform upper bound in sup norm with a smaller $b_2$. For the physical slots the finite-prefix error from (8) of the half-window paper is $O_c(j/t+j^2/\sqrt t)$ with $j=L(t)$. Over the required window $j=c\log T+O_c(1)$ and $M(j)=H_T+o(1)$. This proves (1).

## 3. How much spectral decay would give analytic inversion?

Let $E_A$ denote the spectral resolution. We show it is impossible for a constant $a>u_\infty$ to have, for all large $n$,
\[
 \|E_A((2^{-n-1},2^{-n}])y\|_{\mathcal H}
      \le C2^{-n}\exp[-aM(2^n)].                                  \tag{4}
\]
Suppose this holds and set $f_n=A^{-1} E_A((2^{-n-1},2^{-n}])y$ on each band, $n\ge0$. Then $\|f_n\|_{\mathcal H}\le C'e^{-aM(2^n)}$ for large $n$, so $f=\sum f_n$ converges absolutely in $\mathcal H$ with $Af=y$. We prove that $f$ extends holomorphically and boundedly to a neighborhood of the compact correlated tube $\mathcal C_s$ of the spectral edge paper (angles modulo real periods, imaginary parts $(u,-u)$ with $|u|\le s$), for some $u_\infty<s<\log(17/8)$.

In fact $d f_n=N_{A^{-1} f_n}$ on real phases, with $N$ as in that paper (1). For a general input $g$, the query Fourier series of $N_g$ has absolute tail above length $m$ in any fixed closed strip of width $s$ bounded by
\[
 C_s\|g\|_{\mathcal H}\sum_{q>m} C_s^q/q!
 \le C_s'\|g\|_{\mathcal H}\exp(-m\log m+C_s' m).
\]
Indeed the exponent $w(\theta)^\top w(\varphi)$ has only length-one query modes with uniformly bounded absolute sum for real source $\varphi$. The $q$th exponential term has length at most $q$ and gains at most $e^{s q}$ from the strip. Integrate using bounded $b$ and Haar norm equivalence. On the other hand, by Parseval and the real $L^2$ bound, the retained modes of $d f_n$ have absolute sum there at most $C(m+1)e^{s m}\|f_n\|_{\mathcal H}$.

Choose $s$ as above with $s<a$ and $\delta>0$ with $(1+\delta)s<a$. Take $m=\lceil(1+\delta) M(2^n)\rceil$. The low bound is summable in $n$. The high bound is summable too since $\|A^{-1} f_n\|\le2^{n+1}\|f_n\|$ and $m\log m=(1+\delta+o(1))n\log 2$. Thus $df$ admits a holomorphic extension inside the full strip, bounded on smaller strips. The certified nonvanishing of $d$ on $\mathcal C_{\log(17/8)}$ permits division on a neighborhood of $\mathcal C_{s'}$ for any $u_\infty<s'<s$. This obtains the asserted tube with a slight shrinkage.

But the contour contradiction of the spectral edge paper §3 requires exactly this much. For clarity, at query $(i\tau,-i\tau)$ the real source integral for $N_f$ can be shifted by $(iu_\tau,-iu_\tau)$ with $u_\tau=\operatorname{artanh}((7/11)\tanh\tau)\le u_\infty$. The kernel becomes positive $\exp(D_\tau(\cos r_1+\cos r_2))$ with $D_\tau\to\infty$. Dividing by its Haar integral, the numerator is bounded by $\sup_{\mathcal C_{s'}}|bf|$ and the denominator tends to $b(iu_\infty,-iu_\infty)>0$. The entire query identity $yd=N_f$ would bound $|\cos(\alpha_1+i\tau)|$ as $\tau\to\infty$, impossible. This disproves (4). Membership in any range in (3) implies (4) by the factor $2^{-n(1+\epsilon)}$ on each band, proving (3) by the spectral range criterion.

## 4. Return to true physical windows

At $j=2^n\ge2$, $(1-\lambda)^j\ge1/4$ throughout the corresponding band. Failure of (4) implies
\[
 \limsup_{n\to\infty}2^n e^{aM(2^n)}\|F_{2^n}\|_{\mathcal H}=\infty .
\]
Choose a subsequence along which the expression tends to infinity. Set $T_j=\lfloor e^{(j+1/2)/c}\rfloor$ and $b_c=\min(\log2,1/(4c))$. Every integer slot from $\lceil e^{-b_c}T_j\rceil$ to $T_j$ eventually has depth $j$ and belongs to the required window. By (10) of the half-window paper the sampled mean of $|F_j|^2$ there is at least $C\|F_j\|_{\mathcal H}^2-O_c(T_j^{-1})$. The error is negligible on this subsequence since $e^{-aM(j)}=j^{-o(1)}$ and $T_j$ grows exponentially in $j$. The same holds for the physical comparison error $O_c(j/T_j+j^2/\sqrt{T_j})$ relative to $\|F_j\|_{\mathcal H}$. Some true slot therefore has magnitude at least $C'\|F_j\|_{\mathcal H}$. Finally $\log T_j=(j+1/2)/c+o(1)$ and $H_{T_j}=M(j)+o(1)$, proving (2).

This does not establish matching exponents or a lower bound at each individual late slot. The fixed cubic system, the selected physical coordinate and the maximum over true windows are essential to the lower bound.
