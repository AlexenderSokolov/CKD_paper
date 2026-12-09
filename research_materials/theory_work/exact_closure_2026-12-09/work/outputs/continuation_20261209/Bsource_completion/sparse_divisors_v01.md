# Signed physical paths from finite small-divisor cutoffs

Author `/root/research_source_04`. Independent author submission for the source subquestions of B3.3-paths, B3.4 and B3.6. Fixed nonzero compact finite-frequency real AR(2), fixed initial adjacent pair, actual SPD metric, original source recursion and physical vector labels. The time variable counts genuine orbit slots. Frequencies include the actual finite cyclic component with torsion index $\ell$ and continuous components with $h\in\mathbb Z^r$; all exact relations are merged, so the generating step $\omega$ is dense on this representation. Write
$$
 \Psi(Q)=\max\{1,\ |1-\chi_{h,\ell}(\omega)|^{-1}:
     |h|_1\le Q,\ (h,\ell)\ne(0,0)\}.
$$

**Theorem.** Suppose that for unbounded positive integers $Q$ one has $\Psi(Q)\le D Q^\tau$, for fixed $D\ge1,\tau\ge0$. For every fixed $c>0$, both $L(t)=\max(1,\lfloor c\log t\rfloor)$ and $L(t)=\max(1,\lfloor ct^\beta\rfloor)$ with fixed $0<\beta<1/(\tau+2)$ have $\|r^{(L(t))}_{t,\mathrm{src}}\|\to\infty$ along a sequence of slots. Every fixed system with one continuous phase and any finite components satisfies this conclusion with $\tau=1$, for *all* irrational rotation angles. This includes nonconvolution metrics, signed outputs with zero DC and irrational angles admitting no polynomial global small-divisor estimate.

Infinite subsequences of good cutoffs give subsequences of bad physical slots. The previously accepted global-polynomial theorem gives the stronger every-late-dyadic-window conclusion under its stronger hypothesis. No claim here requires any control on the divisors outside the selected cutoffs.

## 1. A finite inverse with an exponentially small real-orbit defect

Use $B_n(t)=\binom{t-1}n$, strict-past $H$, actual source kernel $q(\theta,\phi)=\exp(w(\theta)\cdot w(\phi)-\|w(\phi)\|^2)$, and $Kf=\int q(\cdot,\phi)f(\phi)\,dm(\phi)$. At a fixed $\rho>0$ take the Fourier norm $\|f\|_\rho=\sum_{h,\ell}e^{\rho|h|_1}\|\widehat f_{h,\ell}\|$. For a function of two phases use the sum of both frequency lengths in its weight. The finite trigonometric coordinate maps, $q$, the physical label $y$, and $y^\dagger=y/\exp(\|w\|^2)$ have finite norm there (scalar analytic exponentials in this Banach algebra). Products have multiplicative norm bound, Haar averaging, real fixing, and diagonal substitution have norm at most one, by the triangle inequality for frequency lengths. The same bounds apply to Euclidean vectors times scalars and bilinear pairings of two vectors. One fixed $\rho$ suffices for all layers and cutoffs.

Given a coefficient $f(\phi)$ set $G(\theta,\phi)=q(\theta,\phi)f(\phi)$. Split off its source Haar mean and let $G_{\rm lo}$ be the part with nontrivial source character at continuous length at most $Q$, $G_{\rm hi}$ the remaining part. Thus $\|G_{\rm hi}\|_\infty\le e^{-\rho Q}\|G\|_\rho$ for real query and source. With $Sg(\phi)=g(\phi+\omega)$ the inverse $D=(S-I)^{-1}$ on the finite set of retained source frequencies satisfies $\|D G_{\rm lo}\|_\rho\le\Psi(Q)\|G_{\rm lo}\|_\rho$ without changing the analytic norm. Define $g_0=D G_{\rm lo}$ and $g_l=-D S g_{l-1}$. For fixed real query $\theta$ the strict sum of $B_n(s)G(\theta,\theta_s)$ over $s<t$ equals
$$
 B_{n+1}(t)(Kf)(\theta)
 +\sum_{l=0}^n B_{n-l}(t)g_l(\theta,\theta_t)-g_n(\theta,\theta_1)
 +\sum_{s<t}B_n(s)G_{\rm hi}(\theta,\theta_s).             \tag{1}
$$
Indeed the forward difference of $B_j(t)b(\theta_t)$ is $B_j(t)(S-I)b(\theta_t)+B_{j-1}(t)S b(\theta_t)$, $B_{-1}=0$. Telescoping cancels intermediate terms and the boundary value at $t=1$. The last sum has real magnitude at most $e^{-\rho Q}\|q\|_\rho\|f\|_\rho B_{n+1}(t)$. This procedure inverts only low frequencies, even when an actual small divisor far beyond $Q$ would preclude the existence of a global analytic primitive.

Let $P_0=y$. Obtain $P_{k+1}$ from the analytic-binomial expansion of $P_k$ by mapping each term with degree $n$ through all terms of (1) except its last real-orbit error, then setting $\theta=\theta_t$. Thus $P_k=\sum_{n=0}^k B_n f_{k,n}(\theta_t)$ and its leading coefficient is exactly $K^k y$. Write $W=\Psi(Q)$. Uniformly in $Q,k$, for a fixed system constant $C\ge2$ one has
$$
 \sum_{n=0}^k\|f_{k,n}\|_\rho\le C^{k+1} W^k.                    \tag{2}
$$
To see this count paths from the initial coefficient through the expansion. A mean consumes no inverse and preserves defect $k-n$. An output $g_l$ consumes $l+1$ inverses and raises defect by $l+1$; the boundary term consumes $n+1$ inverses and raises defect by $n+1$. Each path has at most $k$ inverses and at most $k$ multiplications by $q$, with all other maps norm at most one. When the ordinary and boundary choices both give degree zero, count them separately. The $k$ successive nonnegative defect increments sum to at most $k$, so there are at most $\binom{2k}{k}2^k\le8^k$ paths. This proves (2), including all polynomial degrees.

On $t\le 2T$ the operator $H$ has sup norm at most $2T\|q\|_\infty$. Therefore for $k\le L$ and $T\ge L\ge1$,
$$
 \sup_{t\le 2T}\|(H^ky)_t-P_k(t)\|
      \le e^{-\rho Q}\,[C'(T+1)W]^{k+1}.                         \tag{3}
$$
For detail, omitting the last term of (1) at step $i$ costs at most $e^{-\rho Q}\|q\|_\rho C^{i+1}W^i (2T+1)^{i+1}$ by (2) and $B_{n+1}(t)\le(2T+1)^{i+1}$. Propagate each such error through the remaining $k-i-1$ real applications of $H$ and sum $0\le i<k$; the fixed increase of the exponential base absorbs the $k$ summands. This argument never applies an analytic norm to an accumulated real-orbit error.

Since $r^{(L)}=\sum_{k=0}^L(-1)^k H^k y$, pairing with $(-1)^L y^\dagger$ yields
$$
 (-1)^L y^\dagger(\theta_t)\cdot r_t^{(L)}
   =\sum_{n=0}^L B_n(t) a_{L,n}(\theta_t)+e_L(t),\qquad
 \sum_n\|a_{L,n}\|_\rho\le C_0^{L+1}W^L,\quad
 \max_{t\le2T}|e_L(t)|\le e^{-\rho Q}[C_0(T+1)W]^{L+1}.          \tag{4}
$$
Increasing $C_0$ absorbs the layer sum. The leading coefficient is exactly $y^\dagger\cdot K^L y$. Its Haar mean is at least $v\lambda_0^L$, where $v=\int\|y\|^2 e^{-\|w\|^2}dm>0$ and $\lambda_0>0$ is the Rayleigh quotient of the true self-adjoint positive $K$ on this measure. This is equation (4) of the frozen all-log signed paper. It uses physical labels even when their Haar mean vanishes.

## 2. Filtering on one true plateau within a selected window

On $[T,2T-1]$ choose a longest plateau of the actual depth. For the power schedule its depth $L\asymp_c T^\beta$ and length is at least a constant times $T/L$, by counting its jumps. For a logarithm $L\asymp_c\log T$ with a bounded number of jumps, and the same weaker length bound holds. Given a fixed integer $M\ge1$ and $T/L^2\to\infty$, choose the left endpoint $t_0$ and integer $s\ge c_{M,c,\beta} T/L^2$ such that the plateau contains $[t_0,t_0+(M+2)Ls]$. For the logarithm the constant may depend on $M,c$. For large $T$ one may just divide length minus one by $(M+2)L$ and take its integer part.

Use the frozen sublinear paper's real finite difference $\mathcal D$ with $L$ signed shifts of spacing $s$ (order $L$) and $(M+1)L$ uniform-box summands with support $\{0,\ldots,s-1\}$. Its total variation is at most $2^L$. On the constant Fourier mode, the difference kills all degrees below $L$ and sends $B_L$ to $s^L$. The mean contribution is therefore at least $P=s^L v\lambda_0^L$. On any nontrivial character with unit phase step $\lambda$, its earlier proved monomial-box bound is
$$
 |\mathcal D(B_n\chi)|\le 2^L B_n(2T)\min(1,2/[s|1-\lambda|])^{ML}.
$$
This inequality depends only on that individual character, so it applies to each cutoff without any polynomial hypothesis. Indeed each monomial of degree at most $L$ touches at most $L$ of the boxes; all the untouched boxes contribute their geometric sums.

The retained nontrivial modes in (4) have total contribution, relative to $P$, bounded by
$$
 C_1^{L+1}\left[W\,\frac{T}{Ls}\left(\frac{2W}{s}\right)^M\right]^L
 \le C_2^{L+1}\left[WL\left(\frac{C_2 W L^2}{T}\right)^M\right]^L. \tag{5}
$$
Here $B_n(2T)\le(2eT/L)^L$ for $n\le L\ll T$ and the constants may depend on $M,c,\beta$. For the Fourier modes beyond $Q$ the norm bound in (4) supplies the factor $e^{-\rho Q}$, with no inverse costs. Their unnormalized contribution is at most $e^{-\rho Q}2^L(2eT/L)^L C_0^{L+1}W^L$. The real error in (4) gives at most $2^Le^{-\rho Q}[C_0(T+1)W]^{L+1}$. In particular both divided by $P$ tend to zero whenever $\log W=O(\log T)$ and $L\log T=o(Q)$; the factor $v^{-1}\lambda_0^{-L}$ costs only a fixed exponential and $s\ge1$.

Follow the good integers $Q\to\infty$. On the power path choose a fixed $A$ with
$$
 \tau/(1-2\beta)<A<1/\beta,\qquad T=\lfloor Q^A\rfloor .         \tag{6}
$$
Such an $A>0$ exists precisely in the asserted strict range. Then $L\log T=o(Q)$, $W=O(T^{\tau/A})$, and $\delta=1-2\beta-\tau/A>0$. Thus the bracket on the right of (5) is $O_{M,c,\beta}(T^{\tau/A+\beta-M\delta})$. Choose $M$ fixed so this exponent is negative. On the logarithmic path take any fixed $A>\tau$, use $T=\lfloor Q^A\rfloor$, and choose $M$ with $M(1-\tau/A)>\tau/A$; the extra powers of $\log T$ are absorbed by this strict inequality. In both cases $T/L^2\to\infty$. The true filtered physical value is eventually at least $P/2$. The finite variation bound then gives an actual slot in that genuine plateau satisfying
$$
 \|r_{t,\mathrm{src}}^{(L(t))}\|
       \ge \frac{v}{2\|y^\dagger\|_\infty}(s\lambda_0/2)^L\longrightarrow\infty .
$$

## 3. Every one-dimensional continuous rotation

For a torus with one continuous coordinate and $p$ cyclic components write the generator as $(\alpha,b/p)$ in character phase convention; $\alpha$ is irrational. Take $q_j$ the convergent denominators of $p\alpha$. If $Q=q_j-1$ and $1\le |h|\le Q$, best approximation and the convergent error bound give $\|hp\alpha\|\ge\|q_{j-1}p\alpha\|>1/(q_j+q_{j-1})>1/(2q_j)$ for all sufficiently large $j$. For every torsion index $\ell$, $|1-e^{2\pi i(h\alpha+\ell b/p)}|\ge p^{-1}|1-e^{2\pi i hp\alpha}|\ge4p^{-1}\|hp\alpha\|$. The first bound follows by telescoping the $p$th power and the second by concavity of sine on $[0,\pi/2]$. Purely torsion nontrivial characters have a fixed positive gap. Hence $\Psi(q_j-1)\le C_p q_j$, which proves the corollary without any restriction on continued-fraction growth. The proof allows arbitrarily sparse subsequences and gives no conclusion at $\beta=1/3$ for unrestricted irrationals.

For a concrete system outside every global polynomial-divisor class, take $\alpha=\sum_{n=1}^\infty 10^{-n!}$, $x_t=\cos(2\pi(t-1)\alpha)$, $x_{t+1}=2\cos(2\pi\alpha)x_t-x_{t-1}$ and actual $G=I_2$. The partial sums have denominator $10^{n!}$ and remainder less than $2\cdot10^{-(n+1)!}$ for large $n$, giving unbounded irrationality exponents (the nonterminating decimal has unbounded gaps between nonzero digits, so it is irrational). The physical label has zero Haar mean. With $\gamma=2\pi\alpha$ the actual self energy on phase $\theta$ is $1+\cos\gamma\cos(2\theta-\gamma)$, which is nonconstant. Indeed the query average of $\log q(\theta,\phi)$ equals minus this source energy since the state has mean zero, whereas that average would be constant for a convolution kernel. Thus even this specific nonconvolution signed physical system has divergent subsequences for every fixed log slope and every fixed $cT^\beta$ with $0<\beta<1/3$.
