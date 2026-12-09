# Independent adversarial review of terminal-slot averages across depth

Reviewer `/root/research_qedge_04`. Author `/root/research_joint_04`. **PASS for equations (1)–(2) and their stated consequences.** Manuscript SHA-256 `2cb02f49dd063a7ad27d0cd08b946a1e1ce84095c1e60f578139b63e7b74f61a`. This review concerns the new layer-average theorem. Its boundary-response premise was separately audited.

**Circle measure and low-frequency energy.** For $p=-1/2+iv$ and $w=p/(1+p)$, direct differentiation gives $dw/dv=i/(1+p)^2$. Since $|w|=1$, $|d\arg w|=|dw|=dv/|1+p|^2$ in the positively measured variable $v$. The real axis parametrizes the unit circle except $w=1$ once, with reversed angular orientation; absolute measure removes the orientation. Thus the factor $|1+p|^2$ from the true homogeneous response cancels exactly in Plancherel. The cutoff destroys analyticity but gives an $L^2$ function supported on the common arc. The sum over **all integer** Fourier modes is correct, with factor $1/(2\pi)$. Each chosen set of positive Fourier modes inherits its bound by nonnegativity. The finite-prefix generating function has the correct uncut positive coefficients since its poles lie outside the unit circle. At $w=1$ the cutoff value is immaterial.

For the low-energy budget fix a real $V>0$ and take $N\ge V$. The uniform scalar bound $K$ and the uniform-in-all-$T$ tail amplitude $a(V)$ give
$$
 b_N=\sup_T N^{-1}\int_{|v|\le N}|u_T|^2\,dv
 \le 2VK^2/N+2a(V)^2.
$$
First $N\to\infty$, then $V\to\infty$ give $b_N\to0$. A finite maximum across coordinates also tends to zero. Therefore the common low band has total squared Fourier mass $o(N)$ independently of every terminal slot; this statement requires no decay of a particular low-band coefficient.

**Uniform signed tail.** The integrand continued off the imaginary boundary is $(1+1/p)^L u_T(p)/p$. In the right half-plane exterior to the semicircle centered at $-1/2$ of radius $N\ge2$, its possible poles at $0$ and $-Z_j$ are excluded ($-Z_j\le-1$). For fixed finite $T,L$ the outer arc at infinity vanishes because the rational integrand is $O_{T,L}(|p|^{-2})$. Uniformity in $T,L$ is needed only after this exact deformation, so the dependence of this constant is harmless. On the half-circle $p=-1/2+Ne^{i\phi}$, $|dp/p|\le N/(N-1/2)\,d\phi$ and $|(1+1/p)^L|\le\exp[L/(N-1/2)]\le e^{2C}$ for every $N\le L\le CN$. Each fixed interior angle satisfies $\operatorname{Re}p\ge k_\phi|p|$ eventually for some $k_\phi>0$. The right-sector subtheorem gives $u_T(p)\to0$ jointly for $T,N\to\infty$; both endpoints have angular measure zero. Its uniform right-half-plane bound supplies an integrable constant on the full arc. Consequently
$$
 \sup_{N\le L\le CN}|d_{T,L,N}|\le C_C\int_{-\pi/2}^{\pi/2}
 |u_T(-1/2+Ne^{i\phi})|\,d\phi=o(1)
$$
along **any** jointly diverging sequence. No absolute integration over the original infinite rays has been assumed.

**Arbitrary layer subsets and all-terminal quantifiers.** With $b_N$ first maximized over physical components, let $d_N=\sup_{n\ge N} b_n$. This is finite, nonincreasing and tends to zero. The paper's $\delta_N=\sqrt{d_N}+N^{-1/2}$ decreases to zero, has no dependence on $T$, and satisfies $b_N/\delta_N\le\sqrt{d_N}$ including when $d_N=0$. For any nonempty subset of the band of size at least $N\delta_N$, the scalar root mean square of the low part is at most $\sqrt{b_N/(2\pi\delta_N)}$. The corresponding root mean square of the high part is at most its supremum over the band. These inequalities hold for every set at once, so choosing the worst depths after observing $T$ and the entire array of errors is legitimate. The terminal physical gauge is uniformly bounded. Each scalar component's true fixed-point correction is uniformly small over all $L$ at late $T$; finite summation restores the Euclidean squared-error conclusion. With $C>1$ fixed the full band has cardinality $(C-1+o(1))N$ and eventually qualifies even when $C-1$ is very small, proving (1).

These are joint tail statements: for each fixed system, $C$ and tolerance, one common threshold for $T,N$ controls all such subsets at that terminal. If there were arbitrarily late offending terminals, the jointly diverging bad sequence and its chosen maximizing subsets would contradict the same uniform bounds. Markov's inequality gives the vanishing fraction of bad depths. If a qualifying interval had every depth above any fixed tolerance, its squared mean would contradict (2). A single preassigned depth per terminal falls outside this guarantee. In contrast, the earlier prefix result concerns a fraction of terminal slots with a slot-dependent depth and its own comparable-layer growth assumptions. The new argument proves no fixed-depth-per-terminal joint limit and does not close the original parent.

The proof uses exact analytic identities with no numerical certificate. Both author hash lists and every frozen entry have been checked against their actual bytes.
