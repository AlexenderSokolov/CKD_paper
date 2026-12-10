# Source at every specified phase and every logarithmic slope

Author submission by `/root/source07`, pending independent reviews. Parent questions B3.3-paths, B3.4 and B3.6. The theorem settles the original source logarithmic schedule for every fixed actual metric, arithmetic and allowed starting phase. Its conclusion is subsequential. The remaining source power schedules are separate.

## 1. Physical statement

Fix a real compact conservative finite-frequency AR(2) with companion \(C\), physical row \(B=[A_1\ A_2]\), true adjacent initial pair and fixed actual \(G\succ0\). Write its compact phase closure as
\(X=\mathbb T^r\times\mathbb Z/p\), with unit-period continuous coordinates, dense generating step \(\omega=(\alpha,b)\), and trigonometric state map \(z\). This representation follows by taking the closure of the orthogonalized companion powers on the orbit span, diagonalizing the rotations, and merging exact character relations. The finite quotient is cyclic because a single element generates it. Each \(v\in X\) means the actual adjacent state \(z(v)\). Put
\[
 v_t=v+(t-1)\omega,\quad w=G^{1/2}z,\quad u=\|w\|^2,\quad
 y=Bz,\quad q(d,a)=\exp(w(d)\cdot w(a)-u(a)).
\]
Assume \(y\not\equiv0\). If \(y\equiv0\), all residuals vanish and all tolerances are attained at depth zero. Use the original zero-initialized unit-gain source, with exactly \(t-1\) released labels. Its strict past operator and physical residual are
\[
 (Hf)_t=\sum_{s<t}q(v_t,v_s)f_s,\qquad
 r_t^{(L)}=\sum_{k=0}^L(-1)^k(H^ky)_t .                       \tag{1}
\]
Indeed \(Q=I+H\), so the true residual starts at \(y\) and updates by \(r\mapsto y-Hr\).

**Theorem.** For every specified phase, including every component, and every fixed nondecreasing integer schedule \(L(t)\to\infty\) with \(L(t)=O((\log t)^d)\) for some fixed positive integer \(d\),
\[
 \boxed{\displaystyle
 \limsup_{t\to\infty}
 \frac{\log\|r_t^{(L(t))}\|}{L(t)\log(t/L(t))}=1.}             \tag{2}
\]
Use \(\log0=-\infty\). In particular every \(L(t)=\max(1,\lfloor c\log t\rfloor)\), \(c>0\), fails each fixed finite tolerance at unboundedly many genuine terminal slots. No assertion of failure at every slot, of a first successful depth, or of an effective search over arbitrary real parameters is made.

The proof uses finite polynomial filtering as in the earlier signed sublinear and sparse divisor papers. A new finite-rank selection step permits extremely close resonances at every useful cutoff. They are imposed exactly on an auxiliary rotation for the finite calculation. Uniform positivity on its actual coset and a direct prefix comparison return the bound to the original system. In particular no assumption on nonvanishing, order or zeros of an entrance function enters the proof.

## 2. Scales with a gap, including arbitrarily strong near resonances

Set \(n=\log T,\ Q=\lceil n^{d+3}\rceil,\ \epsilon=\exp(-n^{d+2})\). There exist arbitrarily large integers \(T\) for which each temporal character of continuous length \(|h|_1\le Q\), torsion index \(0\le\ell<p\), has
\[
 \|h\cdot\alpha+\ell b/p\|_{\mathbb R/\mathbb Z}
        <\epsilon\quad\text{or}\quad
 \|h\cdot\alpha+\ell b/p\|_{\mathbb R/\mathbb Z}>T^{-1/4}.       \tag{3}
\]
Here and below all objects including the cutoff in (3) use that scale's own \(T\).

To prove this, for a large real \(R\) take \(r+2\) candidate scales
\[
 N_0=R,\quad N_{j+1}=N_j^{d+3},\quad T_j=\lceil e^{N_j}\rceil,
 \qquad 0\le j\le r+1
\]
(with the recurrence only for needed indices). If every scale failed, select one character in the closed missing interval at each, choose the nearest integer \(m_j\), and form
\[
 a_j=(p h_j,\ell_j b-pm_j)\in\mathbb Z^{r+1},\qquad
 \xi=(\alpha,1).
\]
All coordinates are bounded by a fixed polynomial in \(R\) because the rank and \(d\) are fixed. All \(|a_j\cdot\xi|>0\), and each next absolute value divided by the preceding one is at most
\(\exp(-\log T_{j+1}/4+(\log T_j)^{d+2})\), smaller than every inverse polynomial in \(R\). But any \(r+2\) such integer rows admit a nonzero integer dependence with coefficients bounded by a fixed polynomial in \(R\). Take a maximal independent subfamily and one more row, and clear the nonzero minor in Cramer's rule. Pairing that dependence with \(\xi\), its earliest nonzero term strictly dominates all later terms together for large \(R\), a contradiction. This proves (3).

For such \(T\), impose exactly all the close relations in (3) on \(\alpha'\). In detail, for their nearest integers \(m\) take the equations
\[
             h\cdot\alpha'=m-\ell b/p.
\]
Choose independent left sides spanning them, solve the corrections on a nonsingular square column minor, and put all other corrections zero. The minor has integer determinant of magnitude at least one. Thus
\[
          \|\alpha'-\alpha\|\le C(1+Q)^r\epsilon.                \tag{4}
\]
For any remaining row, its linear combination of the chosen rows has denominator dividing that same determinant. The discrepancy in its equation is therefore either zero or at least \(1/(p\,r!(1+Q)^r)\). By (4) and its original error the discrepancy is at most \(\epsilon+C(1+Q)^{r+1}\epsilon\), hence zero. The empty basis uses no correction, with the same rational argument for zero rows. This also covers \(r=0\).

Keep the torsion step fixed and put \(\omega'=(\alpha',b)\). For any other retained character the distance to integers is at least \(T^{-1/4}/2\) by (4). Consequently the inverse of every **nonzero** retained multiplier difference \(\chi(\omega')-1\) has modulus at most
\[
                            W=T^{1/4}.                            \tag{5}
\]
This uses \(|1-e^{2\pi i x}|\ge4\|x\|_{\mathbb R/\mathbb Z}\). There is no restriction on higher frequencies.

## 3. Uniform physical moment on the auxiliary coset

Use primes for (1) evaluated on \(v'_t=v+(t-1)\omega'\) with the same functions \(q,y\). These auxiliary samples need not obey the given dynamics and are never used as a physical witness. Let \(Y=v+\overline{\mathbb Z\omega'}\), with Haar probability translated to \(Y\), denoted by \(\mu'\). Define
\[
 K'f(d)=\int_Y q(d,a)f(a)\,d\mu'(a),\qquad
 y^\dagger=e^{-u}y,\qquad d\rho'=e^{-u}d\mu'.
\]
The number \(U=\int_X\|y\|^2\,dm_X\) is positive. All nonconstant characters in the fixed finite polynomial \(\|y\|^2\) have nonunit temporal multiplier at the original dense step. By (4) this holds also at the auxiliary step for large selected \(T\). Their integrals over \(Y\) are zero. Thus
\[
 v'=\int_Y\|y\|^2\,d\rho'\ge v_*=e^{-\max_X u}U>0 .
\]
On \(L^2(\rho')\) the kernel of \(K'\) is \(\exp(w(d)\cdot w(a))\), positive semidefinite by its absolutely convergent tensor expansion. Let \(D=BG^{-1/2}\), so \(y=Dw\). Keeping the degree-one term and applying Frobenius Cauchy–Schwarz gives
\[
 \langle y,K'y\rangle_{\rho'}\ge
 \left\|\int_Y yw^\top d\rho'\right\|_F^2
 \ge (v')^2/\|D\|_F^2.
\]
The scalar spectral probability of \(y\) for this bounded positive self-adjoint operator on vector functions and Jensen's inequality give, for \(L\ge1\),
\[
 \int_Y y^\dagger\cdot (K')^Ly\,d\mu'
    \ge v_* \lambda_*^L,\qquad \lambda_*=v_*/\|D\|_F^2>0.       \tag{6}
\]
All bounds are independent of the changing coset and its component count.

## 4. Finite expansion on the original ambient group

We give details to track uniformity over auxiliary rotations. Throughout, \(C\ge2\) in estimates denotes a finite constant allowed to increase, depending on the fixed phase data and chosen Fourier width, independent of \(T,\omega',v,L\). Use the weighted sum of absolute Fourier coefficients with weight \(e^{|h|_1}\), summing all torsion characters without weight. For two variables add both continuous lengths in the exponent. The functions \(q,y,y^\dagger\) have finite norms by the trigonometric polynomial hypothesis and the exponential series in this normed algebra. Products are bounded by products of norms. Real translations, diagonal substitution, fixing one argument at a real phase, and averaging the source variable on \(Y\) have norm at most one. No group change is made for Fourier estimation.

Write \(B_n(t)=\binom{t-1}n\). An input term \(B_n(s)f(v'_s)\) is multiplied by \(q(d,v'_s)\) before summing over \(s<t\). Split \(G(d,a)=q(d,a)f(a)\) by source characters as follows.

* Every multiplier-one character contributes its constant value along the coset. Together these give \(K'f(d)\).
* Nonunit characters with \(|h|_1\le Q\) form \(G_{\rm lo}\).
* All remaining nonunit characters form \(G_{\rm hi}\), of real supremum at most \(e^{-Q}\|G\|\) in terms of the weighted Fourier norm.

With \(S\) translating the source variable by \(\omega'\), put \(g_0=(S-I)^{-1}G_{\rm lo}\), \(g_j=-(S-I)^{-1}Sg_{j-1}\), inverting only on that retained support. Each inversion costs at most \(W\) by (5). Exactly,
\[
\begin{split}
 \sum_{s<t} B_n(s)G(d,v'_s)
 &= B_{n+1}(t)K'f(d)
    +\sum_{j=0}^n B_{n-j}(t)g_j(d,v'_t)-g_n(d,v)\\
 &\quad+\sum_{s<t} B_n(s)G_{\rm hi}(d,v'_s).                   \tag{7}
\end{split}
\]
Indeed the forward difference of \(B_m(t)g(v'_t)\) equals \(B_m(t)(S-I)g(v'_t)+B_{m-1}(t)Sg(v'_t)\), where \(B_{-1}=0\). Intermediate terms cancel and the boundary subtraction makes the sum zero at \(t=1\). Substitute \(d=v'_t\) only after using this identity.

Starting at \(P_0(t)=y(v'_t)\), propagate each term by (7) omitting only the last sum. The result \(P_k\) has degrees \(0,\dots,k\) and leading coefficient \((K')^ky\). The total Fourier norm of its coefficient functions is at most \(C^{k+1}W^k\). In fact every branch from degree \(n\) to \(n'\) costs one kernel multiplication and \(n+1-n'\) inversions, including the boundary branch. The total number of inversions is at most \(k\). The nonnegative increments \(n+1-n'\) summing to at most \(k\) have at most \(\binom{2k}k\) possible lists, with at most two choices per step for repeated degree zero. This proves the norm estimate.

On \(1\le t\le2T\), the omitted sum at step \(i+1\) is bounded in real norm by \(e^{-Q} C^{i+2}W^i(2T)^{i+1}\), using \(B_{n+1}(t)\le(2T)^{i+1}\). Each further real application of \(H'\) costs at most \(2T\sup q\). Summing the propagated errors and the layers of (1), and pairing with \(y^\dagger\), yields
\[
\begin{split}
 F'(t)&=(-1)^L y^\dagger(v'_t)\cdot r_t'{}^{(L)}
       =\sum_{m=0}^L B_m(t)a_m(v'_t)+E(t),\\
 \sum_m\|a_m\|&\le C^{L+1}W^L,\qquad
 |E(t)|\le e^{-Q}(CTW)^{L+1},\\
 a_L &= y^\dagger\cdot(K')^Ly.                               \tag{8}
\end{split}
\]
The frozen depth \(L\) is common within each application of (8). No estimate on a varying-depth recursion is needed.

## 5. Recovering the physical lower bound

In \([T,2T-1]\) there are at most \(1+L(2T)=O(n^d)\) plateaus by monotonicity. Take a longest plateau with left endpoint \(t_0\), length \(J\gtrsim T/n^d\), and actual depth \(L\le C_{\rm sch} n^d\) tending to infinity. Choose
\[
                 s=\left\lfloor\frac{J-1}{3L}\right\rfloor
                       \gtrsim T/n^{2d}.
\]
The constants here may depend on the chosen schedule. For large \(T\), \(s\ge2\). For \(2L\) independent uniform integers \(U_i\) from \(0\) to \(s-1\), use the finite linear combination
\[
 {\cal D}F=\sum_{j=0}^L (-1)^{L-j}\binom Lj\,
        \mathbb E F(t_0+js+\textstyle\sum_i U_i).              \tag{9}
\]
Its norm is at most \(2^L\) and its support stays within the plateau. On character multipliers one, the degree \(L\) difference kills every lower polynomial degree and gives \(s^L\) on \(B_L\). Their total contribution in (8) is at least \(P=s^L v_*\lambda_*^L\) by (6).

For a nonunit temporal multiplier \(\zeta\) and \(m\le L\),
\[
 |{\cal D}(B_m\chi)|\le
 2^L B_m(2T)\min(1,2/(s|1-\zeta|))^L .                        \tag{10}
\]
For each \(j\) expand the product \(\prod_{i=1}^m(t_0+js-i+\sum U_k)/m!\) into monomials in the box variables. Coefficients are nonnegative as \(t_0>L\). Each monomial leaves at least \(L\) boxes untouched, giving geometric-sum factors for those boxes. Bound remaining moments absolutely, sum the monomials and then use the variation \(2^L\). This proves (10).

For retained nonunit characters, (5), (8), (10) and \(B_m(2T)\le(2eT/L)^L\) bound the absolute contribution divided by \(P\) by
\[
 C^{L+1}\left[ W\,\frac{T}{Ls}\frac{2W}{s}\right]^L
       \le C_{\rm sch}'{}^{L+1}
                 \left[n^{4d}T^{-1/2}\right]^L=o(1).           \tag{11}
\]
For nonunit characters beyond the cutoff, use \(e^{-Q}\) from the norm in (8) and omit the geometric gain. Their contribution plus the error \(E\), divided by \(P\), is at most
\(\exp(-Q+O((L+1)\log T))=o(1)\). This leaves \({\cal D}F'\ge P/2\) for large selected scales.

It remains essential to transfer this inequality. Let \(F(t)=(-1)^L y^\dagger(v_t)\cdot r_t^{(L)}\) on the original orbit. All site displacements through \(2T\) are at most \(2T\|\alpha'-\alpha\|\) in torus distance, with matching torsion indices. The fixed functions \(q,y,y^\dagger\) have bounded real derivatives. In each of \(\binom{t-1}k\) ordered terms of the \(k\)-th power, telescope the \(k+2\) factors including both physical marks. Thus
\[
 \max_{t\le2T}|F'(t)-F(t)|
 \le C^{L+2}(L+2)^2 (2T)^{L+1}\|\alpha'-\alpha\|.             \tag{12}
\]
Multiplication by \(2^L/P\) leaves a bound
\(\exp(-n^{d+2}+O((L+1)\log T+\log(1+Q)))=o(1)\) by (4). Consequently \({\cal D}F\ge P/4\). Some genuine slot \(t\) on the actual plateau satisfies
\[
 \|r_t^{(L(t))}\|\ge \frac{v_*}{4\|y^\dagger\|_\infty}
                      (s\lambda_*/2)^L.                        \tag{13}
\]
The auxiliary rotation, finite box expectation and signs in (9) are calculation devices only. The recovered slot uses the same original \(C,G,B,z(v)\) and exactly \(t-1\) revealed labels. Because \(\log s\ge\log T-O(\log\log T)\), (13) has lower logarithmic scale one. The matching all-slot upper bound directly from (1) is
\[
 \|r_t^{(L)}\|\le (L+1)\|y\|_\infty
               \max(1,\sup q)^L (et/L)^L
\]
for \(1\le L\le (t-1)/2\). This proves (2). The proof works with common selected windows for all starting phases, though the witnessing slot can depend on the phase.

## 6. Scope and handoff

The new step beyond the earlier sparse-divisor result is (3)–(5) with a changing exact resonant coset, (6) uniformly on that coset, and (12) on the same original finite prefix. This permits arbitrary continuous rank, including situations where no sparse polynomial bound for all retained inverse divisors on the original rotation is supplied. It also gives the full leading limsup scale. No arithmetic is needed even at a specified zero-Perron-mean phase. The companion check is finite algebra only. The infinite scale selection and estimates above require independent mathematical review.

The source part of B3.3-paths for all positive logarithmic slopes follows, and B3.4/B3.6 receive the same-path physical failure and matching leading scale. This leaves B3.3-paths open overall. For a general power \(L\asymp T^\beta\), the accuracy required in (12) by this argument grows exponentially in a power of \(T\). Repeating the separated scales from §2 would lose the polynomial-in-\(R\) bound on the later row heights. No power extension follows from (3) as stated. The next unresolved step is controlling the true signed coefficient on a power plateau without such extremely accurate frequency replacement, or proving an appropriate statement for one fixed exceptional phase by another method. The proof does not decide matched row, first-hit or all-tail optimality.

