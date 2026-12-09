# Every positive-pressure floor slope has bounded gaps between large physical source errors

Author `/root/research_source_04`. New subtheorem for B3.3-paths, B3.4 and B3.6. Author submission for independent review. The proof below uses the six frozen source papers listed in the accompanying manifest, with the exact analytic inputs identified below.

Fix a nonzero compact conservative finite-frequency real AR(2) orbit, its initial pair, and its actual positive-definite metric. Fix any real $0<c<1$ and put $L_T=\lfloor cT\rfloor$. The last slot has $T-1$ released labels. Write $S(c)$ for the pressure of the actual chain and $r_T^*\to0$ for the physical source fixed-point error. If $S(c)>0$, then for some finite block length $B$ depending on this system and $c$,
$$
 \lim_{n\to\infty}\max_{n\le T<n+B} T^{-1}\log\|r_{T,\mathrm{src}}^{(L_T)}\|=S(c).
 \tag{1}
$$
Logarithms of zero are minus infinity. No arithmetic, component-count, entrance nonvanishing, or DC hypothesis occurs. In particular this decides all mixed-closure rational resonant slopes strictly below the pressure crossing. When the signed entrance is nonzero, earlier work gives the stronger all-slot exponential asymptotic. With possible zeros, (1) concerns the maximum of a fixed number of actual successive last-slot queries.

## 1. The exact renewal obstruction

Use the Gaussian edge $k_{Tj}=\exp(-\|w_T-w_j\|^2/2)\in[a,1]$, $a>0$, and $x=\exp(t_c)>0$, where $P'(t_c)=c$. Let $f_i(d,x)$ be the unmarked positive shape from equation (1) of `../Bsource_general/signed_entrance_v01.md`. Define the scalar endpoint value $A_T(x)=f_{T-1}(w_T,x)$, $A_1=1$, and at the fixed tilt write $U_T=\partial_{\log x}\log A_T(x)$. Summing the defining shape recursion at the fixed query $w_T$ gives
$$
 A_T=1+x\sum_{j<T}k_{Tj}A_j,\qquad
 U_T=\sum_{j<T}p_{Tj}(1+U_j),\qquad
 p_{Tj}=xk_{Tj}A_j/A_T.                                      \tag{2}
$$
The probabilities sum to $1-1/A_T$. The missing mass corresponds to an empty chain. Since the unmarked coefficients are positive, $U_T\ge0$. Equation (2) implies
$$
 \sum_{j<T}p_{Tj}(1+U_j-U_T)=U_T/A_T\ge0.                   \tag{3}
$$
At every time the shape has maximum/minimum at most $1/a$, since only the last edge changes with the query, including the empty-chain weight 1. Its minimum grows by at least $1+xa$ per step and its maximum grows by at most $1+x$. Comparing the shapes at times $j-1,T-1$ therefore gives
$$
 xa^2(1+x)^{-d}\le p_{T,T-d}\le (x/a)(1+xa)^{-d},
 \qquad 1\le d<T.                                              \tag{4}
$$
These bounds keep a fixed backward lag visible even on a disconnected closure.

The entrance-zero paper `../Bsource_general/signed_zero_slopes_v01.md`, equation (2) and its proof, gives a constant $C$ with $|U_{T+1}-U_T|\le C$ for all $T$, enlarging it on the finite initial segment. Let $d_*=\lceil2/c\rceil$, so $L_T-L_{T-d_*}\ge2$. Put $h=xa^2(1+x)^{-d_*}>0$, $m=\lceil1/c\rceil$. Choose a fixed integer $D\ge d_*$ such that
$$
 (x/a)\sum_{d>D} (1+C d)(1+xa)^{-d}<h/4.                    \tag{5}
$$
Let $B=D+m+1$. Every interval $[n,n+B-1]$ has a slot $T\in[n+D,n+D+m]$ with $L_T-L_{T-1}=1$, by the floor inequality $L_{s+m}-L_s\ge1$. At this jump $L_T-L_{T-d}\ge1$ for every $d\ge1$ with $T-d\ge1$. If a sequence of such blocks with $n\to\infty$ satisfies
$$
 \max_{n\le j<n+B-1}|(U_{j+1}-U_j)-(L_{j+1}-L_j)|\to0,       \tag{6}
$$
then $1+U_{T-d}-U_T\le o(1)$ for $1\le d\le D$, and the bound at $d=d_*$ improves to $-1+o(1)$, uniformly on these finitely many lags. By (4) and the fact that probabilities sum to at most one, the lags through $D$ contribute at most $-h+o(1)$ to (3). The rest contribute less than $h/4$ by (4),(5) and the global increment bound. This contradicts (3). Thus (6) is impossible for this fixed block length.

## 2. When the signed entrance has a zero

Let the physical transient vector be $g_T=(H^{L_T}(y-r^*))_T$. Its signed mark representation in the entrance paper is exact, including the endpoint gauge $e^{\|w_T\|^2/2}$. Denote by $s_T$ the optimizer with $(\log A_T(e^s))'|_{s=s_T}=L_T$, and set
$$
 V_T(s)=(\log A_T(e^s))'',\qquad
 D_T= A_T(e^{s_T})e^{-s_T L_T}/\sqrt{2\pi V_T(s_T)}.           \tag{7}
$$
Here and below primes are derivatives in $s$. The entrance paper proves $s_T\to t_c$, $V_T(s)\asymp T$ uniformly near $t_c$, and $T^{-1}\log D_T\to S(c)$. With nonzero entrance the equivalent in its equation (2) immediately proves (1) using $B=1$. Now suppose the entrance vanishes. Choose a real output coordinate with finite vanishing order $k\ge1$ for its analytic scalar mark $e(s)=E(e^s)_{\rm coord}$ at $s=t_c$. Such a coordinate exists by nontriviality of the physical analytic vector on a nonzero orbit. We prove the stronger statement
$$
 \liminf_{n\to\infty}\max_{n\le T<n+B}
     T^{(k+1)/2}|g_{T,\rm coord}|/D_T>0.                         \tag{8}
$$
For this purpose (8) holds at any fixed interior $c$, even if $S(c)\le0$.

Suppose otherwise. There would be blocks with $n\to\infty$ on which every displayed normalized magnitude tends to zero. Put $V_T=V_T(t_c)$, $z_T=(L_T-U_T)/\sqrt{V_T}$ and $\kappa_T=(\log A_T(e^s))'''|_{s=t_c}$. The finite-block version of the analytic argument is as follows.

* The $z_T$ on these blocks are bounded. Otherwise choose a single slot from a subsequence of blocks with $|z_T|\to\infty$. The mean value theorem and the variance bounds imply $|s_T-t_c|\asymp |z_T|/\sqrt T$. The exact centered-tilt estimate derived in the unbounded-$z_N$ paragraph preceding (3) of `signed_zero_slopes_v01.md` gives $g_{T,\rm coord}/D_T=e^{\|w_T\|^2/2}e(s_T)(1+o(1))$ on that subsequence. This estimate uses the analytic factorization of $e$ at $t_c$ and the fixed-tilt-family Gaussian domination at the finite optimizer. It only uses the stated subsequence hypothesis. Its magnitude is bounded below by a constant times $(|z_T|/\sqrt T)^k$, contradicting the assumed smallness.
* On the bounded-$z_T$ slots, $D_T$ is comparable to $A_T(e^{t_c})e^{-t_c L_T}/\sqrt{2\pi V_T}$. Indeed $s_T-t_c=O(T^{-1/2})$, the log tilted partition at its optimizer differs from its value at $t_c$ by $O(1)$ by Taylor's theorem, and the variances have comparable size. The endpoint gauge and its inverse are uniformly bounded. Thus the left side of the normalized Hermite expansion (3) of `signed_zero_slopes_v01.md`, after its $V_T^{k/2}e^{z_T^2/2}$ multiplication, is $o(T^{-1/2})$ on these blocks. That expansion is uniform on bounded $z_T$ and has error $O(T^{-1})$.
* For specificity its right side is $e_k H_k(z_T)+V_T^{-1/2} [e_{k+1} H_{k+1}(z_T)+e_k\kappa_T H_{k+3}(z_T)/(6V_T)]+O(T^{-1})$, with Taylor coefficients $e_i$, $e_k\ne0$, and the probabilists' Hermite polynomials. Simplicity of their roots gives a root $q$ of $H_k$ with $z_T=q+O(T^{-1/2})$. All slots within one of the blocks use a common root for sufficiently late blocks. Indeed consecutive $z_T$ differ by $O(T^{-1/2})$ since the floor and $U_T,V_T$ have bounded increments and $z_T$ is bounded. The finite root set has positive separation when it has more than one element.
* Expanding about this common root gives, uniformly on the blocks,
$$
 L_T-U_T=q\sqrt{V_T}+b_q(\kappa_T/V_T)+o(1),\quad
 b_q(v)=-\frac{e_{k+1}H_{k+1}(q)+e_k v H_{k+3}(q)/6}
                   {e_k H_k'(q)} .                              \tag{9}
$$
The small remainder here follows from the normalized $o(T^{-1/2})$ assumption and the $O(T^{-1})$ Taylor remainder. The finite possible $q$'s keep the bounds uniform even if different blocks use different roots. Both $V_T$ and $\kappa_T$ have bounded one-step increments by equation (2) of the same paper, $V_T\asymp T$, and $\kappa_T=O(T)$. Consequently the successive differences of the right side of (9) are $o(1)$ inside the block.

The last assertion is (6), already contradicted by the renewal identity. This proves (8). Multiplying (8) by (7) and using its exponential rate gives the lower bound of (1) for the transient on each fixed block. The original residual is $r_T^*+(-1)^{L_T}g_T$, with $r_T^*\to0$; if $S(c)>0$ this preserves the exponential lower bound for the block maximum. The corresponding upper bound holds at every slot by the absolute-chain pressure estimate. This completes the proof.

The argument decides strict positive pressure for all fixed original floor slopes. At zero pressure (8) bounds the physical transient relative to its positive saddle; it does not classify the full-sequence behavior of the saddle for arbitrary arithmetic. Fugacity is fixed and positive throughout. The general low-density logarithmic and power gaps remain separate.
