# Last crossing of a depth schedule and the source half-power threshold

Author `/root`. Run 08. Scoped manuscript for B3.3-paths, B3.4, B3.6. No claim of parent closure. All infinite arguments below are analytic. The finite identity checker is supplementary.

## 1. Result on the frozen physical system

Fix the actual real conservative compact finite-frequency AR(2), true adjacent initial pair, physical labels \(y_t=Bz_t\), actual fixed \(G\succ0\), zero initial prediction, unit-gain source recurrence and \(T-1\) revealed labels. Denote \(L_t=\max(1,\lfloor c t^\beta\rfloor)\) for fixed \(c>0,\ 0<\beta<1\). If \(y\) is not identically zero on the trajectory, at **every specified initial phase in every component**, for arbitrary frequency arithmetic,
\[
 \boxed{\quad \tfrac12<\beta<1\quad\Longrightarrow\quad
 \limsup_{T\to\infty}\frac{\log\|r_T^{(L_T)}\|}
     {L_T\log(T/L_T)}=1 .\quad}                                      \tag{1}
\]
The zero-label case gives zero residuals. As usual \(\log 0=-\infty\). This extends the earlier open interval \(2/3<\beta<1\) through \(2/3\) and below. No claim of an algorithmic transition at \(1/2\) is made.

For **all** \(0<\beta<1\) we obtain a separate obstruction. If the limsup is strictly less than one, then every scalar entrance \(R_h\) of §2 obeys, for all sufficiently small positive real \(x\),
\[
 |R_h(x)|\le C \exp(-a_1 x^{-\beta/(1-\beta)})                       \tag{2}
\]
with \(a_1>0\). Even at \(\beta\le1/2\), any one scalar projection violating this flatness condition suffices for (1)'s limsup conclusion. One does not need control of the logarithmic derivative near real zeros.

## 2. Known physical inputs

Use \(v_j=v+(j-1)\omega,\ w=G^{1/2}z,\ u=\|w\|^2\) on the actual compact orbit and
\[
 k(d,q)=\exp(-\|w(d)-w(q)\|^2/2)\in[a,1],\quad
 h(q)=e^{-u(q)/2}y_{\mathrm{dir}}(q),\qquad a>0 .
\]
Here “dir” is any fixed real unit output direction. Write \(U_i(z)g(d)=g(d)+z k(d,v_i)g(v_i)\), with \(z\) a scalar series variable in this expression. Put \(A_N(d,z)=(U_N\cdots U_1 1)(d)\), \(B_N(d,z)=(U_N\cdots U_1 h)(d)\), and
\[
 C_{N,l}(d)=[z^l]B_N(d,z)/(1+z),\qquad
 C_{i-1,L_i}(v_i)=(-1)^{L_i}e^{-u(v_i)/2} r^{(L_i)}_{i,\mathrm{dir}}.     \tag{3}
\]
The coefficient notation applies to the entire quotient. This is the exact physical identity from run07/powers §2. For any \(0<x<1\), the series in (3) converges absolutely.

We use the following already reviewed facts with their original scopes.

* At fixed small \(x>0\), \(B_N(d,x)/A_N(d,x)\to R_h(x)\) as \(N\to\infty\), uniformly in the final query, from Bsource_run06/perron_mean_arithmetic_free_v01 §2.
* For nonzero scalar \(h\), a strictly positive continuous reference \(g\) satisfies \(R_g(x)\ge\min g>0\) on the positive axis and \(F=R_h/R_g\) is nontrivial and bounded holomorphic near zero in each strict subsector \(|\arg x|<\theta<\pi/2\), from run07/powers §§2–3. In particular, for each \(p>1\) and every sufficiently small \(r\), there is a positive \(x_*\asymp r\) with
\[
 \log |F(x_*)|\ge -C_p r^{-p}\log(1/r).                           \tag{4}
\]
This is just the real good-point estimate of run07/powers §4. In applying that section one may choose an auxiliary exponent there arbitrarily close to one from below so that its upper restriction on \(p\) holds. Neither (4) nor its proof depends on the schedule under test.

## 3. Exact signed last-crossing identity

At a fixed prefix \(N\), put \(d=v_{N+1}\). For \(S=\{j_1<\cdots<j_k\}\subseteq[1,N]\) define
\[
 W_N(S)= k(d,v_{j_k})\prod_{b=1}^{k-1} k(v_{j_{b+1}},v_{j_b}),
 \qquad W_N(\varnothing)=1 .
\]
Write \(h_S=h(v_{j_1})\) for nonempty \(S\), and \(h_\varnothing=h(d)\). Give every pair \((m,S)\), \(m\in\mathbb Z_{\ge0}\), weight
\[
 (-x)^m x^{|S|}W_N(S)h_S .
\]
Its count after slot \(i\) is \(b_i=m+|S\cap[1,i]|\), including \(b_0=m\). A selected slot \(i\) is a crossing if \(b_{i-1}=L_i\), so \(b_i=L_i+1\). For an integer \(n\le N\), partition all pairs into three classes.

1. The count at slot \(n\) exceeds \(L_n\).
2. The final count does not exceed \(L_{N+1}\), with the count at \(n\) at most \(L_n\).
3. The count at \(n\) is at most \(L_n\) and the final count exceeds \(L_{N+1}\).

In class 3 there is a crossing after \(n\): the schedule is nondecreasing, and counts increase by at most one. For its last crossing \(i>n\), at every \(j=i+1,\ldots,N+1\) one has \(b_{j-1}>L_j\), since a later shortfall or equality before a slot would require a later crossing to finish above the schedule.

To avoid any restriction on the signed prefix, **regroup** all pairs with final count above \(L_{N+1}\) and a crossing after \(n\) by their last such crossing. This includes all of class 3 and may include pairs from class 1. The ungrouped pairs are contained in the union of the first two classes. Define the positive suffix sum
\[
 P_i(x)=\sum_{S'\subseteq[i+1,N]} x^{|S'|} W_N(\{i\}\cup S')\,
 {\bf1}\{L_i+1+|S'\cap[i+1,j-1]|>L_j\ \text{for all }i<j\le N+1\}.
\]
For these suffixes **every** prefix with \(m+|S\cap[1,i-1]|=L_i\) is eligible, and conversely. The prefix edges end at the mandatory site \(i\), so its query is \(v_i\). For the empty prefix the first mark is \(h(v_i)\), as (3) requires. This proves exactly
\[
 \frac{B_N(d,x)}{1+x}
    = \sum_{i=n+1}^N x^{L_i+1} C_{i-1,L_i}(v_i)P_i(x)
       + E_{n,N}(x),                                              \tag{5}
\]
where \(E\) is the signed sum of all ungrouped pairs.

In particular \(0\le P_i(x)\le A_N(d,x)/x\): the unmarked sum includes the same paths with \(i\) mandatory and no earlier sites. Thus the transfer from *observed* signed residuals to the normalized sum is bounded without a product of inverse kernel minima.

## 4. Estimates for the ungrouped paths

Let \(S\) have the probability law \(x^{|S|}W_N(S)/A_N(d,x)\), independent of \(m\) with probabilities \((1-x)x^m\). The insertion odds of any single site conditioned on all others lie in \([a^2 x,x/a]\). An insertion replaces a kernel edge by two, or prepends a single edge. The same probability bounds hold given any partial history, by conditional expectation. In particular for \(K_j=|S\cap[1,j]|\),
\[
 \mathbb E e^{K_n}\le\exp((e-1)nx/a),\qquad
 \mathbb E e^{-K_N}\le\exp(-(1-e^{-1})a^2 Nx/(1+a^2 x)).
\]
These follow by successive conditioning. The estimates imply
\[
 \frac{|E_{n,N}(x)|}{A_N(d,x)}
 \le\frac{\|h\|_\infty}{1-x}\left[
 x^{\lfloor L_n/2\rfloor}+
 \exp(-L_n/2+(e-1)nx/a)+
 \exp(L_{N+1}-(1-e^{-1})a^2 Nx/(1+a^2 x))\right].               \tag{6}
\]
Indeed the first two bounds cover \(m+K_n>L_n\), and the last covers \(m+K_N\le L_{N+1}\). Absolute values are used only on the ungrouped remainder here.

Take \(x\) small and positive, and \(n=\lfloor d_0 x^{-1/(1-\beta)}\rfloor\) for a sufficiently small fixed \(d_0>0\). Then \(L_n\asymp x^{-\beta/(1-\beta)}\), and \((e-1)nx/a\le L_n/4\). First send \(N\to\infty\) at this fixed \(x,n\). The last exponential vanishes since the schedule is sublinear. Combining (3), (5), and (6), for some fixed \(c_1>0\) we get
\[
 \frac{|R_h(x)|}{1+x}
 \le C e^{-c_1 L_n}+\sum_{i>n} x^{L_i}\|r_i^{(L_i)}\| .            \tag{7}
\]
No switching of the initial pair is involved.

## 5. Consequences

The all-slot upper limsup bound one follows from the absolute finite path sum \(C^{L+1}(L+1)(eT/L)^L\) for \(L=o(T)\). If the limsup were less than one, there would be a fixed \(0<\epsilon<1\) with \(\|r_i^{(L_i)}\|\le(i/L_i)^{(1-\epsilon)L_i}\) for all sufficiently large \(i\). In (7), the crude \(P_i\le A_N/x\) alone would then lose control far beyond \(n\). We keep the earlier-prefix mass as follows.

For any admissible suffix in \(P_i\), one can now include **all** subsets of \([1,i-1]\) before site \(i\) in the unmarked partition. Thus \(A_N(d,x)\ge xP_i(x) A_{i-1}(v_i,x)\), with \(A_{i-1}(v_i,x)\ge (1+ax)^{i-1}\). Accordingly the right side of (7) improves to
\[
 C e^{-c_1 L_n}+
 \sum_{i>n} (1+ax)^{-(i-1)}\,[x(i/L_i)^{1-\epsilon}]^{L_i}.       \tag{8}
\]
Put \(z_i=xi/L_i>0\). Since \(\log(1+ax)\ge ax/2\) for small \(x\), each summand is at most
\[
 C\exp\{ L_i[\epsilon\log x+(1-\epsilon)\log z_i-a z_i/2]\}.
\]
The last two terms in brackets have finite supremum independent of \(i,x\). For small \(x\) this is bounded by \(C e^{-L_i}\), whose sum over \(i>n\) is at most \(C'e^{-L_n/2}\) since \(\sum_{i\ge1}e^{-L_i/2}<\infty\). This proves (2). All estimates involve the same one true physical target.

Choose a real output projection with nonzero \(h\). If \(\beta>1/2\) we can take \(1<p<\beta/(1-\beta)\). The estimate (4) and \(R_g\ge\min g\) contradict (2) at the real points \(x_*\) as \(r\downarrow0\). This proves (1) with the strict boundary shown. The activity \(x_*\) no longer needs to lie closer than one saddle width to a prescribed integer tilt. The crossing sum tests the given schedule directly.

The remaining obstacle for this method is whether a specified physical entrance can obey (2) at the smaller exponents and, if so, how to recover large coefficients by other modes. The one-way implication (2) does not assert that flatness would yield successful prediction.
