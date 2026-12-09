# A positive saddle test at every critical entrance order

Author `/root/research_source_04`. Candidate subtheorem for B3.3-paths, B3.4 and B3.6. Fix the same nonzero actual compact finite-frequency AR(2), SPD metric, starting pair, source protocol and signed physical labels as in `linear_renewal_v01.md`. Use only original last slots, with $T-1$ revealed labels. The slope $0<c<1$ is fixed before $T$ varies and $L_T=\lfloor cT\rfloor$. The finite quantities below use the actual unmarked positive partition polynomial $A_T(e^s)=f_{T-1}(w_T,e^s)$. They do not require evaluating any signed depth-$L_T$ coefficient.

Let $t$ be the unique solution of $P'(t)=c$, $K_T(s)=\log A_T(e^s)$, $U_T=K_T'(t)$, $V_T=K_T''(t)$, $s_T$ the optimizer with $K_T'(s_T)=L_T$, and
$$
 z_T=(L_T-U_T)/\sqrt{V_T},\quad
 D_T=\frac{\exp(K_T(s_T)-L_Ts_T)}{\sqrt{2\pi K_T''(s_T)}} .
$$
All definitions involving the finite optimizer are restricted to sufficiently large $T$. The signed entrance $e(s)=E(e^s)$ is a real analytic vector, not identically zero. Let $k\ge0$ be the smallest order with $e^{(k)}(t)\ne0$, and $H_k$ the probabilists' Hermite polynomial ($H_0=1$). Define the positive scalar
$$
 J_T=D_T T^{-k/2}\big(|H_k(z_T)|+T^{-1/2}\big).                 \tag{1}
$$
The order $k$ is a single fixed property of the physical entrance at this slope. No algorithm deciding an exact real analytic zero from black-box real inputs is asserted.

**Theorem.** With the original transient $g_T=(H^{L_T}(y-r^*))_T$, there exist fixed $B<\infty$ and $C<\infty$ such that for all sufficiently large $T$,
$$
 \|g_T\|\le C J_T,\qquad J_T\le C\max_{T\le j<T+B}\|g_j\|.       \tag{2}
$$
In particular at $S(c)=0$ the *all-integer* prescribed physical source path converges to zero **if and only if** $J_T\to0$. This includes entrance zeros on arbitrary mixed closures and arbitrary small divisors. For nonzero entrance it reduces to the previously accepted $D_T\to0$ test. The criterion identifies the additional finite-tilt factors needed at a zero; it need not give an arithmetic class an unconditional verdict.

## 1. A fixed-length comparison for the positive saddle

The accepted entrance theorem gives $s_T\to t$, $K_T''(s)\asymp T$ in a common neighborhood of $t$, and $K_T'''(s)=O(T)$ there. For $s$ in a fixed compact interval about $t$, the real shapes have supremum/infimum at most $1/a$, where $a>0$ is the Gaussian edge lower bound. One update cannot increase the maximum by more than $1+e^s$ and cannot decrease the minimum. Consequently $A_{T+1}(e^s)/A_T(e^s)$ stays between two fixed strictly positive bounds, uniformly on this interval. Also $|L_{T+1}-L_T|\le1$. The minima of $A_T(e^s)e^{-sL_T}$ and of its next-slot counterpart eventually occur inside this interval. Comparing at either minimizer gives a uniform two-sided bound on their ratio. Since the optimizer variances are each comparable to their slot index, for any fixed $B$
$$
 C_B^{-1} D_T\le D_j\le C_B D_T,\quad T\le j<T+B.               \tag{3}
$$

## 2. The small and large standardized-offset regimes

If $k=0$, the original entrance equivalent yields $\|g_T\|\asymp D_T$ for all sufficiently large $T$ after restoring the bounded positive endpoint gauge. This proves (2) with $B=1$. Suppose $k\ge1$. Choose a real coordinate $a$ of exact order $k$; each other non-identically-zero coordinate has order $k_i\ge k$. The following observations concern subsequences of original slots. All constants may depend on a bound for $|z_T|$ in the bounded case.

* If $|z_T|\to\infty$, the mean value theorem yields $|s_T-t|\asymp |z_T|/\sqrt T$, with $s_T-t\to0$. The unbounded-offset calculation in the frozen entrance-zero paper gives for each coordinate of order $k_i$ the centered-tilt equivalent $g_{T,i}/D_T=e^{\|w_T\|^2/2} e_i(s_T)(1+o(1))$. Indeed the width is $O(T^{-1/2})$, negligible compared with $|s_T-t|$, making the normalized analytic mark constant to relative $o(1)$ in the central Gaussian integral. An identically zero entrance coordinate has an exponentially small normalized central mark by uniform exponential convergence on a fixed disk. The off-central fixed arc is exponentially small by the marked characteristic bound. Its whole ratio is consequently $O(e^{-\delta T})$ for some $\delta>0$ after adjusting $\delta$ for polynomial factors. Thus $\|g_T\|\asymp D_T(|z_T|/\sqrt T)^k\asymp J_T$ along this subsequence. The coordinate $a$ supplies the lower bound.
* On any bounded-$z_T$ subsequence, $s_T-t=O(T^{-1/2})$ and the positive factor $R_T=\exp(K_T(t)-tL_T)/\sqrt{2\pi V_T}$ is comparable to $D_T$, by Taylor expansion at the optimizer and the two-sided variance bounds. For coordinate $a$, equation (3) of the frozen entrance-zero paper gives
$$
 \frac{g_{T,a}}{ e^{\|w_T\|^2/2}R_T}
  =V_T^{-k/2} e^{-z_T^2/2}\left(e_{a,k} H_k(z_T)+O(T^{-1/2})\right),
 \qquad e_{a,k}=e_a^{(k)}(t)/k!\ne0.                           \tag{4}
$$
The same estimate holds for other coordinates with $k_i=k$ using their own Taylor coefficients. For $k_i>k$ it gives the upper bound $O(D_T T^{-(k+1)/2})$, since the Hermite polynomials are bounded on any given compact set. An identically zero coordinate again has exponential normalized decay. These bounds prove $\|g_T\|=O(J_T)$ on the entire bounded-$z_T$ subsequence. Whenever additionally $\sqrt T\,|H_k(z_T)|\to\infty$, (4) supplies $\|g_T\|\ge c J_T$ there, by the single nonzero coordinate.
* On a bounded-$z_T$ subsequence with $\sqrt T\,|H_k(z_T)|$ bounded, $J_T\asymp D_T T^{-(k+1)/2}$. Equation (8) of `linear_renewal_v01.md` gives a fixed $B$ and at least one slot $j$ in $[T,T+B)$ with $|g_{j,a}|\ge c D_j j^{-(k+1)/2}$ for every sufficiently large $T$. Its proof only uses positive fugacity, even at $S(c)=0$. By (3), this is at least a constant times $J_T$. No signed lower bound is asserted at the original slot if it lies at a Hermite cancellation.

If the first bound in (2) failed, there would be a sequence with $\|g_T\|/J_T\to\infty$; one may pass to either a bounded-$z_T$ subsequence or one on which $|z_T|\to\infty$. Both have been excluded. For the second bound take a hypothetical sequence with $\max_{T\le j<T+B}\|g_j\|/J_T\to0$; the same alternatives and, in the bounded case, a further bounded-or-diverging subsequence for $\sqrt T\,|H_k(z_T)|$ exclude it. This proves (2). Since the actual residual is $r_T^*+(-1)^{L_T}g_T$ with $r_T^*\to0$, it tends to zero exactly when $g_T\to0$, which by this fixed-length sandwich is exactly $J_T\to0$.

## 3. Two consequences at the pressure crossing

The frozen signed entrance theorem proves a uniformly exponentially accurate past-shape log increment $G(\theta)$ at the fixed tilt. In particular $G$ is analytic in the continuous phase variables on some positive strip and
$$
 K_T(t)=\sum_{i=1}^{T-1}G(\theta_i)+O(1),\qquad \int G\,dm=P(t).
                                                                    \tag{5}
$$
At the crossing $P(t)=ct$. If $\log\Psi(Q)=o(Q)$, where $\Psi$ is the maximum inverse divisor up to continuous frequency length $Q$ including all finite cyclic labels, the all-slot conclusion is unconditional. Indeed $\sum_{h,\ell}'|\widehat G(h,\ell)|/|1-\chi_{h,\ell}(\omega)|<\infty$ by the exponential Fourier tail and subexponential divisors. Each nonconstant geometric sum is bounded by twice its inverse gap. Thus $K_T(t)-(T-1)P(t)$ is bounded at every slot. The Fourier characteristic bound in the frozen signed entrance paper on the fixed positive tilt controls the marked coefficient by $O(\exp(K_T(t)-tL_T)/\sqrt T)=O(T^{-1/2})$. The additional physical fixed-point term tends to zero. This sufficient condition also applies to non-polynomial subexponential inverse-divisor growth.

On every closure of continuous rank one with arbitrary irrational rotation and any cyclic factor of size $p$, the true critical residual converges to zero at least along the explicit slots $T=pq_n+1$, where $q_n$ are the convergent denominators of the rotation $\gamma=p\alpha$ on any fixed component. Write the first $pq_n$ terms in (5) as $p$ sums over residue classes modulo $p$. On each, $G$ is a Lipschitz circle function, evaluated at $u+j\gamma$ for $0\le j<q_n$. If $a_n/q_n$ is the convergent, each genuine orbit point is within $q_n|\gamma-a_n/q_n|\le1/q_n$ of its rational-grid position. Unique residue coverage by $ja_n\bmod q_n$ and a Lipschitz Riemann-sum bound then give
$$
 \left|\sum_{j=0}^{q_n-1}G(u+j\gamma)-q_n\int_{\rm component}G\right|
 \le 2\,\operatorname{Lip}(G)
$$
in unit-length circle coordinates. The component integral here uses its own probability normalization. Summing over the fixed $p$ components yields $K_T(t)=(T-1)P(t)+O(1)$ along these slots. The same characteristic estimate proves $g_T=O(T^{-1/2})$ there, hence the asserted physical convergence. This explicit subsequence leaves open whether other slots on a strongly Liouville system have large positive saddle fluctuations. Equations (1)–(2) give the exact convergence criterion in that remaining situation.
