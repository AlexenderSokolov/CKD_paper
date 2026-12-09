# A3.4. Fixed-system failure on all sufficiently high bands

Author `research_aexp`. New author theorem for two independent nonauthor reviews. The threshold in this version is existential. It does not determine the finite intermediate bands between its threshold and band 13. In the proof below h tends to zero only to select a range of parameters. The conclusion concerns the infinite trajectory of *each fixed system* in that range.

**Theorem.** There exists \(h_*>0\) such that for every fixed \(0<h=\log\lambda<h_*\) the actual source relative residual sequence is unbounded. Hence both relative and absolute prediction fail, including at all ties in this range. This statement does not specify the first nonzero trace or assert divergence at every slot.

Keep \(q_t=\lambda^{t-1}\), \(a=(2\log2/5)(1+\lambda^2)\), \(a_0=4\log2/5\), \(g_a(v)=e^{-av^2/2}\), \(b_t=r_t e^{-a q_t^2/2}\) and \(Y(q)=\lambda^2q e^{-a q^2/2}\). Equation (2) and the uniform energy bound of `high_band_gaussian_window.md` apply. In particular \(\sum|b_t|^2\le C\) with a numerical \(C\) for \(h\) small.

## 1. A discrete evolution on future defect functions

Immediately after the exact update at slot \(t\), form on \(v\ge0\)
\[
 P_t(v)=Y(q_t+v)-\sum_{s\le t} b_s g_a(q_t+v-q_s).
\]
Then \(P_t(0)=0\) and, for \(d=q_{t+1}-q_t\),
\[
 b_{t+1}=P_t(d),\qquad
 P_{t+1}(v)=P_t(v+d)-P_t(d)g_a(v).                              \tag{1}
\]
Thus (1) evolves the physical source homogeneously, without any forcing discarded between blocks. Initially \(P_1(v)=Y(1+v)-Y(1)g_a(v)\).

Work on the complex Banach space \(X\) of \(C^1\) functions with \(P(0)=0\) and \(e^{4v}P(v), e^{4v}P'(v)\) vanishing at infinity, with norm the sum of the two weighted uniform norms. Real states embed canonically. Let \(g=g_{a_0}\). For \(P\in X\) solve on every bounded interval
\[
 c(x)=P'(x)-\int_0^x g'(x-u)c(u)\,du .
\]
Successive substitutions converge by the factorial Volterra bound. For \(0\le x\le L\), \(\|c\|_\infty\le e^{L\|g'\|_\infty}\|P\|_X\). Integration in \(x\) and \(P(0)=0\) give \(P(x)=\int_0^x g(x-u)c(u)du\). Define
\[
 (S_xP)(v)=P(x+v)-\int_0^x c(u)g(x+v-u)du .                     \tag{2}
\]
These are bounded operators on \(X\), uniformly for \(x\) in each compact interval. They form a strongly continuous semigroup. Splitting the integral at \(x\) shows that the continuous density for the evolved state at elapsed time \(u\) is \(c(x+u)\), by Volterra uniqueness. Strong continuity follows from weighted translation continuity on functions and derivatives vanishing at infinity, plus the integral estimate.

**Block estimate.** Fix \(L>0\); choose arbitrary nodes \(0=x_0<x_1<\dots<x_k=\tau\le L\) of maximal gap \(d\). Let \(D_{\pi,a}\) be the product (1) using these increments. For \(a\) in a fixed compact neighborhood of \(a_0\), there is \(C_L<\infty\) with
\[
 \|D_{\pi,a}-S_\tau\|_{X\to X}\le C_L(d+|a-a_0|).               \tag{3}
\]
To prove this, first fix \(a\) and let \(c_a,S_x^a\) denote the continuous formula with \(g_a\). Start (1) with \(P\). Denote the masses produced at \(x_i\), \(i\ge1\), by \(b_i'\), and let \(B_d(x)=\sum_{0<x_i\le x}b'_i\), \(B(x)=\int_0^x c_a(u)du\). At every node the discrete convolution equals \(P(x_i)\) by construction. Stieltjes integration by parts gives
\[
 B_d(x_i)=P(x_i)-\int_0^{x_i}g_a'(x_i-u)B_d(u)du.
\]
The same identity holds at all real \(x\) for \(B\). The discrete equation implies \(\sup_{x_i\le x}|B_d(x_i)|\le\|P\|_X+\|g'_a\|_\infty\int_0^x\sup_{v\le u}|B_d(v)|du\), hence it is uniformly bounded by \(C_L\|P\|_X\). Extending from the preceding node to \(x\) changes \(P\) by at most \(d\|P\|_X\). The integral changes by at most \(d(\|g'_a\|_\infty+L\|g_a''\|_\infty)\|B_d\|_\infty\), while \(B_d\) stays fixed. Subtracting the continuous equation and applying Gronwall gives \(\|B_d-B\|_\infty\le C_Ld\|P\|_X\). In the future-state expression the difference is minus \(\int_{(0,\tau]}g_a(v+\tau-u)d(B_d-B)(u)\). Integrating by parts bounds its weighted \(C^1\) norm by \(C_L\|B_d-B\|_\infty\), since \(g_a,g'_a,g''_a\) have uniformly bounded exponentially weighted norms. Finally the continuous Volterra density and (2) depend Lipschitz-continuously on \(a\) in bounded operator norm for \(x\le L\), by subtracting their equations, the weighted bounds for \(\partial_a g_a\) and its first two derivatives, and Gronwall. This proves (3) for the *actual elapsed duration* \(\tau\), without assuming norm-continuity of translation.

## 2. A nonzero spectral component and its persistence

For \(T=S_1\), the essential spectral radius is at most \(e^{-4}\). Indeed for each integer \(n\), \(S_n\) differs by a compact operator on \(X\) from \(P\mapsto P(n+v)-P(n)g(v)\), whose norm is at most \((1+\|g\|_{C^1_4})e^{-4n}\). In this expression \(\|g\|_{C^1_4}\) is the weighted norm without imposing the zero boundary value. Compactness follows by uniformly approximating the continuous family \(u\mapsto g(n+\cdot-u)\) in weighted \(C^1\) on \([0,n]\) by finitely many functions and using the uniform density bound for each fixed \(n\); the remaining term \(P(n)g\) has rank one. The compact difference actually maps into \(X\), so the assertion holds there as well. Equivalently apply the bounded projection \(f\mapsto f-f(0)g\) to each finite-rank approximation. Taking nth roots in the Calkin algebra proves the radius bound.

Choose the certified zero \(s_0=\sqrt{a_0}\,z_0\) from `high_band_gaussian_window.md`, so \(-2<\Re s_0<0\). The bounded functional \(\ell(P)=\int_0^\infty e^{-s_0v}P(v)dv\) satisfies
\[
 \ell(S_xP)=e^{s_0x}\ell(P).
\]
Indeed apply the transform in (2), use \(\int_0^\infty e^{-s_0v}g(v)dv=0\), and observe that the two missing finite integrals cancel by \(P(w)=\int_0^w g(w-u)c(u)du\). The limiting initial post-update state \(P^0(v)=(1+v)g(1+v)-g(1)g(v)\) satisfies \(\ell(P^0)\ne0\) by the signed identity (3) in the Gaussian-window manuscript. Also \(P_1\to P^0\) in \(X\).

Choose \(e^{-4}<\rho<e^{\Re s_0}\) whose circle misses the spectrum of \(T\). Such a circle exists by the spectral decomposition for a compact perturbation outside its essential spectral disk. The Riesz splitting \(X=E\oplus H\) has finite-dimensional \(E\), \(T_E\) invertible, \(r(T_H)<\rho<1/r(T_E^{-1})\). These statements use standard spectral theory for bounded operators on a complex Banach space. See J. Feinstein and H. Kamowitz, *Quasicompact and Riesz endomorphisms of Banach algebras*, introduction on essential spectrum and the Calkin formula, https://www.maths.nottingham.ac.uk/plp/pmzjff/Papers/pdf/FK5.pdf. Each \(S_x\) commutes with the Riesz projections. On \(H\), \(\ell=0\) since \(\ell(T^nP)=e^{s_0 n}\ell(P)\) and \(\|T_H^n\|=o(e^{n\Re s_0})\). Hence \(e_0=\Pi_E P^0\ne0\).

There are \(R_0<\infty\), \(c_E>0\) such that \(\sup_{0\le v\le R_0}|e(v)|\ge c_E\|e\|_X\) on \(E\). The unit sphere is compact and each nonzero function has a nonzero value at some finite coordinate; a finite subcover proves the claim. Fix the cone \(\|w\|_X\le\kappa\|e\|_X\), for decompositions \(e+w\in E\oplus H\), with \(0<\kappa<\min(1,c_E/4)\).

We record constants to control the growing number of blocks. On \(E\), \(S_\delta\), \(0\le\delta\le1\), is invertible with uniformly bounded inverse since \(S_{1-\delta}S_\delta=T_E\). On \(H\) the operators on this interval are uniformly bounded. Therefore one can choose a fixed positive integer \(L\) so that, *uniformly for* \(\tau\in[L,L+1]\),
\[
 M=\inf_\tau\|(S_\tau|_E)^{-1}\|^{-1}>0,\qquad
 N=\sup_\tau\|S_\tau|_H\|\le M/4 .
\]
Indeed \(N/M\le C\|T_H^L\|\,\|T_E^{-L}\|\to0\) by the spectral radius gap. Fix \(\epsilon>0\) so small that \(\epsilon(1+\kappa)\max(\|\Pi_E\|,\|\Pi_H\|)<\kappa M/8\). Then *every* operator within \(\epsilon\) of any such \(S_\tau\) sends the cone into itself and sends its \(E\)-coordinate to one of norm at least \(M\|e\|/2\): the new \(H\) norm is at most \((\kappa M/4+\kappa M/8)\|e\|\), whereas the new \(E\) norm is at least \((M-\kappa M/8)\|e\|\).

There is a fixed initial integer duration \(L_0\) so that \(S_{L_0}P^0\) belongs to the strict cone \(\|w\|<\kappa\|e\|/2\), since \(\|T_H^{L_0}\|\|T_E^{-L_0}\|\to0\) and \(e_0\ne0\). Stop the actual mesh first at physical displacement at least \(L_0\) from \(q_1\). Its overshoot tends to zero as \(h\to0\). Strong continuity at this single state, (3), and \(P_1\to P^0\) show that the true post-update state enters the cone with \(\|e\|\ge c_2>0\).

Thereafter take each block to the first node at physical displacement at least \(L\) from its initial node. Up to any fixed \(K/\sqrt h+O(1)\) in \(q\), the maximal actual gap is \(O_K(\sqrt h)\). Thus every block has duration in \([L,L+1]\) and (3) makes its error below the fixed \(\epsilon\), for all sufficiently small \(h\). Induction gives cone membership and \(\|e\|\ge c_2\min(1,M/2)^n\) after \(n\) blocks. Since \(n\le q/L\), this is at least \(c_3e^{-C_K/\sqrt h}\). No sum of perturbations is assumed small over the growing trajectory.

At each such block boundary the actual state has a value of magnitude at least \((c_E-\kappa)\|e\|\) somewhere on \([0,R_0]\). Its derivative is bounded by \((1+\kappa)\|e\|\), so for sufficiently small mesh a forward node within \([0,R_0+1]\) has magnitude at least \(c_E\|e\|/2\). The initial value at zero is zero. At a forward node, the state's value is exactly a sum of the ensuing actual masses \(b_j\) times \(g_a\) by (1). There are at most \(1+(R_0+1)/h\) such nodes because their gaps exceed \(h\). Thus some actual \(|b_j|\ge c h e^{-C_K/\sqrt h}\) within \(O(1)\) physical distance of that boundary. In particular for every fixed \(B>0\), stopping at the first block boundary with \(q\ge 2B/\sqrt h\) gives an actual node
\[
 2B/\sqrt h\le q_i\le 2B/\sqrt h+O(1),\qquad
 |b_i|\ge e^{-C_B/\sqrt h}.                                      \tag{4}
\]
The fixed factor \(h\) has been absorbed in \(C_B\).

## 3. A Gaussian Gram estimate valid to infinite time for each fixed parameter

Put \(B=16\) and let \(m\) be the first index with \(q_m\ge B/\sqrt h\); thus \(q_m\le 1.1B/\sqrt h\) for \(h\) small. Write \(d=h q_m\). All spacings of the tail grid \((q_s)_{s\ge m}\) are at least \(d\). Choose \(j=\lceil\log(3/2)/h\rceil\), \(\eta=\lambda^j\in[1.5,1.65]\), \(A=a\eta/2\in[3/8,1]\), and \(\beta=a(\eta-1)/2\ge1/8\). Define \(z_s=e^{\beta q_s^2}b_s=r_s e^{-a(1-\eta/2)q_s^2}\). The exact original row at \(n+j\) is
\[
 \sum_{s\le n+j} e^{-A(q_s-q_n)^2}z_s=y_{n+j}e^{-Aq_n^2}.
 \tag{5}
\]
If the relative errors are bounded on this one fixed trajectory, then \(z\in\ell^2\), since \(1-\eta/2>0\) and \(y_s=\lambda^2 q_s\) grows geometrically in \(s\).

On \(\ell^2(s\ge m)\) let \(K_{ns}=e^{-A(q_s-q_n)^2}\), and let \(J\) be its deleted upper entries, those with \(s>n+j\). By separation, both row and column sums of \(K\) are bounded by \(1+C/d\) for numerical \(C\), using the sum of a Gaussian over integer spacings. The full positive Hermitian Gram operator satisfies
\[
 K\succeq (c/d)e^{-43/d^2} I.                                   \tag{6}
\]
To see this for a finitely supported vector \(v\), use the Fourier identity for the Gaussian to average \(|\sum_s v_se^{i\omega q_s}|^2\) against \((4\pi A)^{-1/2} e^{-\omega^2/(4A)}d\omega\). Restrict to \([-R,R]\), \(R=8/d\), insert the triangular window \((1-|\omega|/R)_+\le1\), and bound the Gaussian there by \(e^{-R^2/(4A)}\). The new Gram entries are \(R\operatorname{sinc}^2(R(q_s-q_n)/2)\). Their diagonals are \(R\), and the absolute off-diagonal sum divided by \(R\) is at most \(8\sum_{k\ge1}k^{-2}/(R^2d^2)<1/2\). The lower bound follows since \(R^2/(4A)\le43/d^2\). Density extends it to all of \(\ell^2\).

If \(s>n+j\), then \(q_s-q_n\ge(\eta-1)q_n\ge q_m/2\). Split the Gaussian exponent in half and sum the remaining Gaussian over the separated grid in both indices. Schur's inequality gives
\[
 \|J\|\le(1+C/d)e^{-Aq_m^2/8}
       \le(1+C/d)e^{-3 B^2/(64h)}.
\]
The strictly positive selfadjoint operator in (6) has a bounded inverse on \(\ell^2\). Since \(d\ge B\sqrt h\) and \(3B^2/64>43/B^2\), for all sufficiently small \(h\) the discarded operator has norm less than half the lower bound (6). Therefore
\[
 \|(K-J)^{-1}\|\le(2d/c)e^{43/(B^2 h)}.                         \tag{7}
\]
This treats the actual causal truncation explicitly; positivity was used only for the unrestricted Hermitian Gaussian Gram matrix.

The right side of (5), after moving the known prefix to the right, has \(\ell^2(n\ge m)\) norm bounded by \(C h^{-C}e^{\beta q_m^2}\). For the forcing \(y_{n+j}=\lambda^2\eta q_n\), use \(\sup_x x^2e^{-A x^2}<C\) and a Gaussian sum on the separated tail. For the prefix, each column has \(\ell^2\) norm at most \(C(1+1/d)^{1/2}\), including columns centered at \(q_s\) with \(s<m\). This follows by separation and partition into intervals of length \(d\) on either side of the center. Summing its \(m-1\) columns with Cauchy–Schwarz costs at most \(\sqrt{m-1}\); use \(m=O(h^{-1}\log(1/h))\) and \(\|z_{s<m}\|_2\le e^{\beta q_m^2}\|b\|_2\le C e^{\beta q_m^2}\). These estimates depend only polynomially on \(h^{-1}\) besides the indicated exponential.

Under bounded relative error, the actual \(\ell^2\) solution must obey (7). For all \(q_i\ge2B/\sqrt h\) this gives
\[
 |b_i|\le C h^{-C}
  \exp\left[\frac{43}{B^2h}-\beta(q_i^2-q_m^2)\right]
 \le C h^{-C}\exp\left[-\frac{(4-1.1^2)B^2/8-43/B^2}{h}\right].
 \tag{8}
\]
The exponent constant is positive. Equation (4) supplies an actual index in this very interval with \(|b_i|\ge e^{-C_B/\sqrt h}\), inconsistent with (8) for all sufficiently small \(h\). This proves unbounded relative error for each such fixed parameter. Since the original labels are positive and tend to infinity, absolute error is unbounded as well. No success remains at a tie in this parameter range, and no alternating-constant test is needed at those ties.

## Coverage and remaining obligations

The proof gives an unconditional two-metric failure theorem for all sufficiently high bands. The high-band theorem is independent of any proposed asymptotic interpolation of discrete primary roots and works even if the first two traces happen to vanish somewhere. It proves that all matching conditions cannot vanish at any such fixed parameter. The original problem asks about the two physical success sets; identification of which of several remaining traces causes failure is a separate refinement. In particular the proof does not claim the stronger, currently unchecked assertion that \(|X_m|>R_m\) on every high-band primary zero.

This version does not supply a numerical \(h_*\). Its threshold depends in particular on the Riesz projections, spectral gap and cone-entry and block-stability constants in §§1–2. The finite exclusions down to \(\lambda=1.0527\) and this asymptotic theorem leave a finite, potentially extensive intermediate set of bands requiring an effective overlap or another uniform certificate. An optional target for effective verification is a contour separating the finitely many poles of the half-Gaussian transform outside a fixed essential disk, explicit resolvent bounds on that contour, and a quantitative recomputation of (3), cone entry, and (7). No numerical value for this missing threshold has been assumed.
