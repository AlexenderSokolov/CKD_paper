# Maximal logarithmic growth on a subsequence for almost every initial phase, without small divisors

Author `/root/research_source_04`. Candidate subtheorem for B3.3-paths, B3.4 and B3.6. Fix any nonzero compact conservative finite-frequency real AR(2), fixed actual SPD metric, and a connected orbit closure $X=\mathbb T^r$ parametrized by trigonometric polynomials $z(v)$, $y(v)=Bz(v)$ with $y$ not identically zero. Take $r\ge1$. Starting at any $v\in X$ always uses the same fixed dynamics and the actual adjacent pair $z(v)$. Write $r_{T,L}(v)$ for the original signed physical last-slot source residual starting at $v$, with $T-1$ labels released. There is **no inverse-divisor condition**. In particular the result covers multiple-frequency rotations with arbitrary close, even superexponential, near resonances.

**Theorem.** Fix in advance either $L_T=\max(1,\lfloor c\log T\rfloor)$ with $c>0$ or $L_T=\max(1,\lfloor cT^\beta\rfloor)$ with $c>0$, $0<\beta<1$. For Haar-almost-every fixed initial phase $v$,
$$
 \limsup_{T\to\infty}
 \frac{\log\|r_{T,L_T}(v)\|}{L_T\log(T/L_T)}=1 .                 \tag{1}
$$
In particular that same physical system and initial pair have a divergent subsequence. The null set in this arithmetic-free theorem can depend on the prescribed depth schedule. This is a subsequential, almost-every-initial-phase result, distinct from an all-slot result or a result at every specified initial pair.

The stronger local-in-measure conclusion applies to any sequence of genuine pairs with $L_T=L_{T-1}=L\to\infty$ and $L/T\to0$. Along such pairs,
$$
 \frac{\log\max(\|r_{T,L}(v)\|,\|r_{T-1,L}(v)\|)}
           {L\log(T/L)}\longrightarrow 1\quad\text{in Haar measure on }v. \tag{2}
$$
Both entries in this maximum start at the same $v$.

## 1. Delete exactly one initial source site

Write $N=T-1$, $v_i=v+(i-1)\omega$, $u_i=\|G^{1/2}z(v_i)\|^2$, and $k_{ij}=\exp(-\|G^{1/2}(z(v_i)-z(v_j))\|^2/2)\in[a,1]$, where $a>0$ is fixed. The actual marks are $h(v)=e^{-u(v)/2}y(v)$. From the direct signed sum $r_{T,L}=\sum_{j=0}^L(-1)^j(H^j y)_T$ one obtains the same transfer identity as in equation (2) of `all_powers_weak_metric_v01.md`: the actual residual is $(-1)^L e^{u_T/2}[x^L]B_N(v,x)/(1+x)$. Here $B_N$ weights every subset of $[1,N]$ by $x^{|S|}$ times its Gaussian edge product including the terminal edge and the first selected physical $h$; the empty term is $h(v_T)$. This algebra does not use a weak metric or an arithmetic assumption.

For nonempty $S$ containing site 1, its first mark is exactly $h(v)$. Subsets avoiding 1, including the empty subset, give precisely $B_{N-1}(v+\omega,x)$ at the same physical terminal phase. Consequently there is the exact vector identity at every common integer depth $L\ge1$:
$$
 (-1)^L e^{-u_T/2}\,[r_{T,L}(v)-r_{T-1,L}(v+\omega)]
       =h(v)[x^{L-1}]\, C_{v,T}(x)/(1+x).                       \tag{3}
$$
The positive polynomial $C_{v,T}$ selects any subset of $\{2,\ldots,N\}$ and forms the Gaussian chain from mandatory site 1 through the selected sites to mandatory terminal $T$ (constant term $k_{T1}$). This compares two different original initial phases only in an identity used to obtain a supremum. The physical assertions (1),(2) will concern unshifted common starts.

Let $c_j=[x^j]C_{v,T}(x)$, $n=N-1$. Then $c_j\ge a^{j+1}\binom nj$. Inserting an unselected site into its bracketed chain changes one edge into two and multiplies the weight by a factor in $[a^2,1/a]$. Counting insertions and removals yields $c_{j-1}/c_j\le a^{-2} j/(n-j+1)$. For all $j\le L-1$ this bound tends uniformly to zero as $L/N\to0$. Thus the full absolute sum of lower degrees is $o(c_{L-1})$ by a geometric bound, even after multiplication by the alternating coefficients of $1/(1+x)$. In particular
$$
 [x^{L-1}]C_{v,T}(x)/(1+x)\ge \tfrac12\,a^L\binom{N-1}{L-1}        \tag{4}
$$
for sufficiently large pairs, uniformly in $v$. This lower bound was taken only after the true signed difference (3).

Fix once a reference phase $v_0$ and real output coordinate $b$ with $h_b(v_0)\ne0$. For every such pair, (3),(4) show that either $|r_{T,L,b}(v_0)|$ or $|r_{T-1,L,b}(v_0+\omega)|$ is at least $c_0 a^L (L/N)\binom NL$ for a fixed $c_0>0$. Pick the corresponding time $s_T\in\{T-1,T\}$, breaking ties arbitrarily. This is one deterministic choice for the whole torus, based on the fixed reference point; it will never depend on the initial phase being tested for (1) or (2). The analytic function $F_T(v)=r_{s_T,L,b}(v)$ therefore has a real point with this lower bound, either $v_0$ or $v_0+\omega$.

Meanwhile all $r_{s,L,b}$ at $s=T,T-1$ have a bound on a fixed complex phase strip
$$
 \sup |r_{s,L,b}|\le C^{L+1}\binom NL=:M_{N,L}.                  \tag{5}
$$
Indeed all jointly shifted physical labels and true ungauged source edges are bounded on the strip. In $H^j y$ there are at most $\binom{N}{j}$ paths, and $\binom Nj\le\binom NL$ for $j\le L\ll N$. Absorb the factor $L+1$ and all fixed norms into $C^{L+1}$. The same estimate holds in vector norm after increasing $C$. Hence for the holomorphic scalar $f_T=F_T/M_{N,L}$, bounded by 1 on the fixed strip, some real $v_*$ satisfies
$$
  -\log|f_T(v_*)|\le C_1 (L+1)+\log(N/L).                        \tag{6}
$$

## 2. Integrated small values on a fixed analytic torus strip

If a periodic holomorphic scalar $f$ on $|\operatorname{Im}v_i|<\rho$ is bounded by 1 there, then for any real $w$ with $f(w)\ne0$,
$$
 \int_{\mathbb T^r} -\log|f(v)|\,dm(v)\le C_{\rho,r}[-\log|f(w)|]. \tag{7}
$$
Here is a proof to keep uniformity in the function explicit. In one unit-period variable fix $h>0$ with $2h<\rho$. The maximum principle on the periodic closed strip with heights $\pm h$ gives a point $z_1$ on one of those boundaries with $|f(z_1)|\ge|f(w)|$. Take the upper side for notation; reflection gives the lower one. On the strip $0<\operatorname{Im}z<2h$ the harmonic measure on the bottom at $z_1=x_1+ih$ has density
$$
 \sum_{j\in\mathbb Z}\frac{1}{4h\cosh(\pi(x-x_1+j)/(2h))}
$$
against unit-circle length. This follows by mapping the infinite strip by $\zeta=\exp(\pi z/(2h))$ to the upper half-plane and using its Poisson kernel, then periodizing; on the bottom a differential $d\zeta$ contributes its ordinary Jacobian. Its lower bound is $p_h=[4h\cosh(\pi/(4h))]^{-1}>0$ since a nearest integer gives distance at most $1/2$. For $\eta>0$, $u_\eta(z)=\frac12\log[(|f(z)|^2+\eta^2)/(1+\eta^2)]$ is nonpositive subharmonic, continuous on the closed strip, and $u_\eta(z_1)\ge\log|f(w)|$. Compare it with the harmonic extension of its two boundary values using the periodic maximum principle. The upper boundary contribution is nonpositive, and the bottom contribution is at most $p_h\int_0^1u_\eta(x)\,dx$. Letting $\eta\downarrow0$ by monotone convergence for $-u_\eta$ proves (7) in one variable. For $r>1$, successively integrate each coordinate beginning at the real anchor $w$; the one-dimensional inequality multiplies the bound by $p_h^{-1}$ per coordinate. At each step prior finiteness means the anchor for almost every remaining slice has nonzero value. Nonnegative Tonelli integration handles zero sets. This proves (7) on the full real torus.

Applied to (6), inequality (7) controls the integral of the logarithmic deficit by $C_2[L+1+\log(N/L)]$. The point used to prove this bound has no role in the Haar measurable event on which the true physical lower bound is tested.

## 3. Same-start conclusion and the prescribed schedules

Put $D=L\log(T/L)$. The elementary bounds $(N/L)^L\le\binom NL\le(eN/L)^L$ imply $\log M_{N,L}/D\to1$, and $\log M_{N,L}\ge D-o(D)$. If $\max_{s=T-1,T}\|r_{s,L}(v)\|<\exp[(1-\varepsilon)D]$ then in particular $|F_T(v)|$ obeys this bound at the **same initial phase** $v$. For fixed $\varepsilon>0$ and large pairs this requires $-\log |f_T(v)|\ge\varepsilon D/2$. Markov's inequality and (7) therefore give the explicit exceptional measure upper bound
$$
 \frac{2 C_2[L+1+\log(N/L)]}{\varepsilon L\log(T/L)}\ \longrightarrow\ 0. \tag{8}
$$
The all-phase upper bound (5) for the vector maximum proves (2).

For each frozen logarithmic or power schedule there are arbitrarily late equal-depth consecutive pairs: the number of jumps in $[n,2n]$ is $O(1)$ or $O(n^\beta)$, whereas the interval contains order $n$ slots. Along such pairs the displayed right side of (8) vanishes for every fixed $\varepsilon$. Select a deterministic increasing subsequence of pairs $T_j$ so that at $\varepsilon_j=1/j$ the right side is less than $2^{-j}$. By the elementary first Borel–Cantelli bound, for Haar-almost every fixed $v$ the two-slot maximum exceeds $\exp[(1-1/j)L_{T_j}\log(T_j/L_{T_j})]$ eventually. Inside each pair select its larger physical residual for this fixed $v$. Both slots use the same true depth on the original path and both start at $v$. Their denominators $L\log(s/L)$ have ratio tending to 1 across this pair. This proves the lower limsup of (1); its upper bound holds at all slots and phases by (5). Zero residuals use $\log0=-\infty$ where needed.

The almost-everywhere quantifier follows from a common sequence of small-measure events, not from changing the real physical initial pair as $T$ grows. Connectedness matters: the one-dimensional strip estimate propagates a single real supremum on its own torus component. This proof does not transfer it to every phase of a different disconnected component or prove convergence/failure at a prescribed exceptional point.
