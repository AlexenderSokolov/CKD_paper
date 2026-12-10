# From a band of source depths to true power plateaus at a specified phase

Author submission by `/root/source08`. Parent questions B3.3-paths, B3.4 and B3.6. The proof is analytic. No computed or empirical premises are used.

## 1. Physical statement and extent

Fix a conservative real finite-frequency compact AR(2) with the true adjacent initial pair, companion dynamics, \(B=[A_1\ A_2]\), and actual fixed \(G\succ0\). As in the run07 source setting, write the actual orbit closure as \(X=\mathbb T^r\times\mathbb Z/p\) in unit-period coordinates, with dense generating step \(\omega=(\alpha,b)\). Indeed the companion on the orbit span is similar to an orthogonal operator. Taking the closure of its powers there in rotation coordinates gives a closed subgroup of a finite torus, with cyclic finite quotient since a single element generates a dense subgroup. Restriction of the coordinate characters gives the trigonometric state map \(z\), after merging equal characters. Write
\[
 v_t=v+(t-1)\omega,\quad y=Bz,\quad w=G^{1/2}z,\quad u=\|w\|^2,
 \qquad q(d,a)=\exp(w(d)\cdot w(a)-u(a)).
\]
Each starting \(v\) uses that actual adjacent pair. Use zero initial prediction, unit gain, source normalization, and exactly \(t-1\) revealed labels at the terminal slot \(t\). Then
\[
 (Hf)_t=\sum_{s<t}q(v_t,v_s)f_s,\qquad
 r_t^{(L)}=\sum_{k=0}^L(-1)^k(H^ky)_t,                         \tag{1}
\]
by \(Q=I+H\) and the physical update \(r\mapsto y-Hr\). If \(y\equiv0\), all residuals vanish. Below assume \(y\not\equiv0\).

**Theorem.** Take \(L(t)=\max(1,\lfloor c t^\beta\rfloor)\) with any fixed \(c>0\). For every specified initial phase on every component, with no arithmetic restriction, if
\[
 0<\beta<\frac{1}{1+(r+1)(r+2)/2},
\]
then
\[
 \frac{1-2\beta}{1-\beta}\ \le\
 \limsup_{t\to\infty}\frac{\log\|r_t^{(L(t))}\|}{L(t)\log(t/L(t))}
 \ \le\ 1.                                                     \tag{2}
\]
We use \(\log 0=-\infty\). In particular every fixed finite tolerance fails at unboundedly many true slots. This covers the specified phases left untreated by a generic-phase argument, including components where the run07 period-sum test vanishes identically.

More generally, (2) holds for \(0<\beta<1/2\) whenever the following gap holds for some \(\delta>0\) and unbounded integers \(T\). Put
\[
 Q_T=\lfloor T^{\beta+\delta}\rfloor,\qquad
 a=1-\beta+\delta,\qquad b_*=1-2\beta-\delta>0.
\]
For each continuous frequency \(|h|_1\le 2Q_T\) and torsion index \(0\le\ell<p\) require
\[
 \|h\cdot\alpha+\ell b/p\|_{\mathbb R/\mathbb Z}
 \notin [T^{-a},T^{-b_*}].                                     \tag{3}
\]
Arbitrarily small nonzero divisors **below** the gap are allowed. The guaranteed bound in (2) is positive, without a claim of equality at the lower endpoint. Constants below may depend on the fixed physical data, schedule, gap and auxiliary fixed choices, never on \(T\), depth within the stated band, or starting phase. Witnessing slots may depend on that phase.

The proof first forces a large residual somewhere in a band of depths using a real positive activity. The resulting depth need not agree with the schedule at the witnessing time. We then recover a lower bound on the correct plateau by separating clusters of temporal frequencies and extrapolating only the polynomials left after modulation.

## 2. Producing a large coefficient at a depth comparable to \(T^\beta\)

Let \(f(d)=e^{-u(d)/2}\bigoplus_{j\ge0}w(d)^{\otimes j}/\sqrt{j!}\). Then \(\|f(d)\|=1\) and \(\langle f(d),f(s)\rangle=\exp(-\|w(d)-w(s)\|^2/2)\). Take the real Hilbert space closed span of these features and \(P(d)=f(d)f(d)^*\). Choose a real unit physical output direction with \(h_0=e^{-u/2}y_{\rm dir}\not\equiv0\). It has representation \(h_0(d)=\langle f(d),b_0\rangle\) with \(b_0\ne0\), by projection of the linear readout on the first tensor degree onto this span.

For \(x=T^{\beta-1}\) let \(Y_0=b_0\) and \(Y_j=(I+xP(v_j))Y_{j-1}\). The polynomial in activity, evaluated at this positive \(x\), satisfies
\[
 B_{t-1}(x)=\langle f(v_t),Y_{t-1}\rangle,\qquad
 [x^l]\frac{B_{t-1}(x)}{1+x}=(-1)^l e^{-u(v_t)/2}r_{t,\rm dir}^{(l)}.    \tag{4}
\]
In fact selecting a subset gives a chain of Gaussian inner products with initial mark \(h_0\). Undoing the endpoint gauge gives the product of the source edges in (1). Division by \(1+x\) supplies exactly the lower powers and signs.

Write \(S=\int P\,dm_X\) for Haar probability. It is compact positive self-adjoint by norm approximation of this continuous integral by finite sums. Its kernel on the feature span is zero by continuity, full support, and the definition of that span. Choose a positive spectral cut outside its spectrum so the projection \(E\) onto eigenvalues above the cut satisfies \(Eb_0\ne0\). Denote the least eigenvalue there by \(\lambda_+\) and the norm on the complement by \(\lambda_-<\lambda_+\), using zero for an empty complement.

For \(n=\lceil1/x\rceil\), the ordered product over **any** \(n\) consecutive sites is \(e^S+o(1)\) in operator norm as \(x\downarrow0\). To check this, uniform averages of \(P\) over \(m\) sites converge to \(S\) by uniform trigonometric approximation of the continuous operator-valued map (finite sums of scalar partitions of unity times fixed operators suffice, then approximate the scalars) and the finite geometric sum for each nonconstant character. For \(m=\lfloor x^{-1/2}\rfloor\), the product on each such block differs from \(e^{mxS}\) by \(o(mx)+O(m^2x^2)\) by retaining its first-order sum. The final shorter block costs \(O(mx)\), and telescoping costs only bounded norm factors over \(n\) sites since \(nx\to1\). This proves the assertion.

Fix \(K>1+\|(I-E)b_0\|/\|Eb_0\|\). On the cone \(\|(I-E)Y\|\le K\|EY\|\), a full block gives an \(E\)-component of norm at least \((e^{\lambda_+}-o(1)(1+K))\|EY\|\), with complement at most \((K e^{\lambda_-}+o(1)(1+K))\|EY\|\). Thus it preserves the cone and expands the \(E\)-component by a fixed factor \(>1\). Individual steps never decrease the full norm since
\[
 \|Y_j\|^2-\|Y_{j-1}\|^2=(2x+x^2)|B_{j-1}(x)|^2.
\]
At \(j=T\) there have been \(\lfloor T/n\rfloor\sim T^\beta\) full blocks. Summation gives a slot \(1\le t\le T\) with \(|B_{t-1}(x)|\ge e^{d T^\beta}\) for some fixed \(d>0\), uniformly in \(v\).

For all \(l\ge0\), (4) and the Gaussian chain bound give
\[
 \left|[x^l]\frac{B_{t-1}(x)}{1+x}\right|x^l
 \le C\sum_{j=0}^{\min(l,t-1)}\binom{t-1}j x^j x^{l-j}.          \tag{5}
\]
Put \(M=T^\beta\). The sum over \(l<\eta M\) is at most \(C(1-x)^{-1}\sum_{j\le\eta M}M^j/j!\), bounded by \(e^{dM/2}\) for sufficiently small fixed \(\eta>0\), since \(\eta\log(e/\eta)\to0\). For \(l>A M\), multiply the terms by \(2^{l-AM}\) before summing to get \(C2^{-AM} e^{2M}/(1-2x)\), negligible for fixed large \(A\). The series converges absolutely. The middle band therefore contributes at least \(e^{dM}/3\) in absolute sum for large \(T\) and has only \(O(M)\) terms. Thus some integer \(L\in[\eta M,A M]\) and the slot above satisfy
\[
                \|r_t^{(L)}\|\ \ge\ T^{(1-\beta)L}.             \tag{6}
\]
This only used the value of the ordered product. Individual coefficients were allowed to cancel. No lower estimate on the leading Perron entrance was assumed.

## 3. Fourier chains and contour grouping on the original rotation

Fix a scale (3), and a depth in the band of (6). Its exact plateau \(\{s:L(s)=L\}\) starts at \(t_0=\lceil(L/c)^{1/\beta}\rceil\asymp T\), with length between fixed positive multiples of \(T/M\) by the mean value theorem and rounding. All slots in that plateau and \(1\le t\le T\) are at most \(C_0 T\) for fixed \(C_0\).

Expand every product of the \(k\) edges and the physical label in (1) by Fourier series, \(0\le k\le L\). With weight \(\exp(\sum|h_i|_1)\) on all continuous Fourier indices before merging sites, the total absolute coefficient weight for that \(k\) is at most \(C^{k+1}\). This follows by the weighted convolution inequality and the exponential series of the trigonometric polynomial in the definition of \(q\). Torsion indices carry weight one. Discard chains with total continuous length \(>Q_T\). On all slots \(1\le s\le C_0 T\) their total contribution in norm is bounded by
\[
                  e^{-Q_T}\,(CT)^{L+1}.                         \tag{7}
\]
Indeed each length-\(k\) chain has at most \(\binom{s-1}k\) choices of ordered sites. The bound in (7) is smaller than \(T^{-D L}\) for every fixed \(D>0\) eventually.

For each retained list, absorb the starting phase and sign into its coefficient. The remaining factor is
\[
 \sum_{1\le s_1<\cdots<s_k<s_{k+1}=s}
       \prod_{i=1}^{k+1}\nu_i^{s_i-1},                           \tag{8}
\]
where \(\nu_i\) are the temporal multipliers at the sites. Put \(\zeta_j=\prod_{i=j}^{k+1}\nu_i\). These are all characters of continuous length at most \(Q_T\) evaluated at \(\omega\). The factor (8) equals \(\prod_i\nu_i^{i-1}\) times
\[
       \frac1{2\pi i}\oint\frac{z^{s-1}}{\prod_{j=1}^{k+1}(z-\zeta_j)}\,dz.
                                                                    \tag{9}
\]
For a large circle this follows by expanding the denominators at infinity. The powers left to distribute sum to \(s-1-k\), exactly the sum of the nonnegative gaps \(s_1-1,s_2-s_1-1,\ldots,s-s_k-1\). For negative sum the integral is zero. This also proves (9) for repeated poles and \(k=0\).

Cluster all possible temporal multipliers of length at most \(Q_T\), using circular distance in turns \(<T^{-a}\) as the equivalence rule. By (3) on differences, two links imply the third since \(2T^{-a}<T^{-b_*}\) eventually. Distinct clusters have separation at least \(T^{-b_*}\) in turns. Their number is polynomial in \(T\). Take a representative \(\xi\) on the unit circle from each cluster and surround it by a circle of radius \(\rho=20T^{-a}\). The circles are disjoint, each pole lies within \(2\pi T^{-a}\) of its representative, and every denominator distance on every circle is at least \(c_1\rho\) with fixed \(c_1>0\). Deform (9) into their sum, retaining all multiplicities exactly.

## 4. Polynomial approximation with different errors on the two intervals

On the circle for \(\xi\), write
\[
 z^{s-1}=z^{t_0-1}\xi^{s-t_0}\exp((s-t_0)\log(z/\xi)),
 \qquad |\log(z/\xi)|\le 2\rho
\]
with the branch near one. The anchor has modulus at most \(\exp(C T\rho)=\exp(o(L))\). The product of the denominator bounds, including the circle length, costs at most \(C^{k+1}T^{ak}\). Fix any small \(\epsilon>0\), and put \(m=\lceil(1+\epsilon)L\rceil\). Taylor truncate the last exponential through degree \(m\). Summing yields vector polynomials \(P_\xi\) of degree \(\le m\) such that
\[
 r_s^{(L)}=\sum_\xi \xi^{s-t_0}P_\xi(s-t_0)+E_s.               \tag{10}
\]
The following bounds hold with a fixed \(C\), including summation over the polynomially many circles (absorbed by \(C^L\)):
\[
\begin{split}
 &\sum_{\xi,j}\|[h^j]P_\xi(h)\|(C_2 T)^j \le C^L T^{aL},\\
 &\sup_{1\le s\le C_0 T}\|E_s\|
       \le C^L T^{aL}\, T^{-\delta m},\\
 &\sup_{s\ {\rm in\ plateau}}\|E_s\|
       \le C^L T^{aL}\, T^{-(\delta+\beta)m}.                 \tag{11}
\end{split}
\]
Here \(C_2\) can be any sufficiently large fixed constant. For the first bound sum the exponential series absolutely to get \(\exp(O(T\rho))\). For the other two, with \(U\) bounding \(|s-t_0|\), the exponential remainder is at most \(e^{2\rho U}(2e\rho U/(m+1))^{m+1}\). Use respectively \(U=O(T)\) and \(U=O(T/M)\), and \(m\asymp M\). The neglected tail (7) fits both estimates. Thus the local error has an extra \(T^{-\beta m}\), essential for extrapolation.

## 5. Recovering each polynomial from the true plateau

Write \(H_L=\max_{s:\,L(s)=L}\|r_s^{(L)}\|\). Choose a fixed integer \(J\ge2\), to be made large below, and \(R=Jm\). If the plateau has length \(D\), let \(u_*=\lfloor(D-1)/(R+m)\rfloor\asymp T/M^2\). Thus \(u_*\to\infty\). For \(R\) independent uniform integers in \([0,u_*-1]\) let \(Z\) be their sum. For each cluster \(\xi\) and \(i=0,\ldots,m\), demodulate (10) by \(\xi^{-h}\) at \(s=t_0+h\), \(h=i u_*+Z\), and average. Only actual plateau slots occur. The desired term is the value at \(i u_*\) of
\[
                   Q_\xi(h)=\mathbb E P_\xi(h+Z).
\]

Any other term has multiplier \(\zeta/\xi\) at chord distance at least \(4T^{-b_*}\) from one. For a polynomial monomial of degree \(j\le m\), expand \((iu_*+Z)^j\) into monomials of the uniform variables. Every term leaves at least \(R-m\) variables untouched, giving at most
\[
        \left(\frac{2}{u_*|1-\zeta/\xi|}\right)^{R-m}
                        \le (C T^{-\delta})^{R-m}
\]
from normalized geometric sums. The other factors can be taken in absolute value. Since the monomial expansion has nonnegative coefficients, their sum is bounded by \((C_2 T)^j\). The constant phase at \(iu_*\) has modulus one. The first and third estimates in (11) now give
\[
 \max_i\|Q_\xi(iu_*)\|\le H_L+C^L T^{aL}
        \left(T^{-(\delta+\beta)m}+T^{-\delta(R-m)}\right).      \tag{12}
\]
Here and below \(C\) may depend on \(J,\epsilon\). Choose \(J\) so \(\delta(J-1)\ge\delta+\beta\).

For complex \(|h|\le C_3 T\), Lagrange interpolation at the equally spaced nodes bounds \(\|Q_\xi(h)\|\) by the right side of (12) times
\[
 \sum_{i=0}^m\frac{(C_4 T)^m}{u_*^m i!(m-i)!}
 \le \left(\frac{C_5 T}{m u_*}\right)^m
 \le C^L T^{\beta m}.                                         \tag{13}
\]
Take \(C_3\) large enough for every real displacement \(s-t_0\) in (11) to have a complex disk of radius \(T\) about it in this domain.

To undo the averaging, let
\[
 A(z)=u_*^{-1}\sum_{k=0}^{u_*-1}e^{kz},
\]
equivalently \(A(z)=\mathbb E e^{Uz}\) for one uniform integer \(U\). On \(|z|\le1/(4u_*)\) one has \(|A(z)-1|\le e^{1/4}-1<1/2\). Thus \(a_j=[z^j]A(z)^{-R}\) satisfies \(|a_j|\le 2^R(4u_*)^j\). On polynomials through degree \(m\) the finite Taylor formula gives \(Q_\xi=A(\partial_h)^R P_\xi\) and exactly
\[
                  P_\xi(h)=\sum_{j=0}^m a_j Q_\xi^{(j)}(h).
\]
Cauchy's derivative estimate at radius \(T\) costs \(j!T^{-j}\) times the complex supremum in (13). The inverse therefore costs at most \(2^R\sum_{j=0}^m(4u_*m/T)^j\le C^L\) since \(u_*m/T=O(1/M)\).

Combining (10)–(13), absorbing the number of clusters again, gives
\[
 \max_{1\le t\le T}\|r_t^{(L)}\|
   \le C^L\big[T^{\beta m} H_L+ T^{aL-\delta m}\big].           \tag{14}
\]
Because \(aL-\delta m\le(1-\beta-\epsilon\delta)L\), the second term is \(o(T^{(1-\beta)L})\). For the depth supplied by (6),
\[
                   H_L\ge (2C^L)^{-1}T^{(1-\beta)L-\beta m}.
\]
The maximizing slot \(s\asymp T\) has \(L(s)=L\) and \(\log(s/L)=(1-\beta)\log T+O(1)\). Taking unbounded scales, then \(\epsilon\downarrow0\), proves the lower bound of (2). The upper bound follows from (1) since \(L=o(s)\) and the absolute sum is at most \((L+1)C^{L+1}(es/L)^L\) eventually. The interval extrapolation has been used only to prove a bound on the prescribed schedule, without reusing an algorithmic state between prefixes.

## 6. A sufficient gap for every arithmetic in fixed rank

Write \(D_r=(r+1)(r+2)/2\) and suppose \(\beta D_r<1-\beta\). Choose \(\delta>0\) so small that \(b_*>0\),
\[
 b_* >(\beta+\delta)(D_r-1),\qquad
 j b_* - i a >(\beta+\delta)(D_r-j)
                         \quad(1\le i<j\le r+1).                \tag{15}
\]
At \(\delta=0\) the first margin is \(1-\beta-\beta D_r>0\) and the other margins are \((j-i)(1-\beta)-\beta D_r>0\), which proves existence.

For a large integer \(R_0\), consider all \(T_i=R_0^i\), \(1\le i\le r+1\). If they all violate (3), take one offending character at each and write
\[
 d_i=h_i\cdot\alpha+\ell_i b/p-m_i,\quad m_i\in\mathbb Z,\quad
 R_0^{-ia}\le |d_i|\le R_0^{-i b_*},\quad |h_i|_1\le 2R_0^{i(\beta+\delta)}.
\]
There is a nonzero integer dependence \(\sum c_i h_i=0\) with
\[
                    |c_i|\le C_r R_0^{(\beta+\delta)(D_r-i)}.
\]
Indeed take a minimal dependent subset, of size \(s+1\) and rank \(s\le r\). Restrict to \(s\) independent columns and use signed minors omitting each row, extending by zeros. The columns span all columns so the relation holds on the full rows. Each minor omits its own row in the size bound. A zero row alone uses coefficient one, covering rank zero as well.

Now \(\sum c_i d_i\in p^{-1}\mathbb Z\), yet its absolute value tends to zero by the first inequality of (15). It must vanish for large \(R_0\). Let \(i\) be the first nonzero coefficient. Its term has magnitude at least \(R_0^{-ia}\), and every later term has size \(o(R_0^{-ia})\) by the other inequalities in (15). This is impossible. Thus at least one scale has (3) for every large \(R_0\), proving the unconditional range.

## 7. Scope and comparison

The gain is a nonempty interval of sublinear powers at **every** specified phase for **arbitrary** arithmetic in every finite continuous rank. The earlier sparse-divisor condition can be stronger in rank one or for many well approximated cutoffs. In those cases its existing larger intervals remain in force. The distinction in higher rank is genuine. For example, take two frequencies \(\alpha_1,\alpha_2\) whose base-two expansions have ones at alternating positions \(n_1,n_3,\ldots\) and \(n_2,n_4,\ldots\) respectively, with \(n_1=4,\ n_{i+1}=n_i^2\). Together with one they are rationally independent. Indeed for a nontrivial integer combination involving a nonzero frequency coefficient, truncate just before a sufficiently late nonzero term. The finite part is a multiple of \(2^{-n_{i-1}}\), while the tail has a nonzero first term of size comparable to \(2^{-n_i}\) dominating all later terms, which precludes exact cancellation. For each \(2^{n_i}\le Q<2^{n_{i+1}}\), the single coordinate with a one at \(n_i\) gives distance \(\|2^{n_i}\alpha_j\|\le 2^{1+n_i-n_{i+2}}\). This defeats every fixed polynomial upper bound on inverse divisors even on a subsequence of cutoffs. It is physically realized by two independent scalar cosine recurrences with \(A_1=\operatorname{diag}(2\cos(2\pi\alpha_j))\), \(A_2=-I\), \(x_{j,t}=\cos(\theta_j+2\pi(t-1)\alpha_j)\), and actual \(G=I_4\). Each recurrence preserves the positive quadratic form with diagonal entries one and lag cross entry \(-\cos(2\pi\alpha_j)\). The actual norm is nonconstant, and the physical Perron mean is zero by simultaneous half-turn (the Gaussian kernel is invariant and the unique positive Perron density is invariant, while the marked label is odd). For this last observation, the symmetric continuous strictly positive Gaussian kernel is compact self-adjoint. A real top eigenfunction can have only one sign by the absolute-value Rayleigh test and is strictly positive after orientation by its integral equation. Orthogonality rules out multiplicity, so a symmetry preserving the kernel and Haar measure preserves its positive unit eigenfunction. This comparison distinguishes the arithmetic and metric hypotheses. It does not assert that a particular named phase belongs to any previously defined exceptional set.

The lower estimate settles failure for these paths even if the normalized entrance is exceptionally small. It neither gives maximal limsup in general nor proves all-slot failure, first-hit optimality or any matched-row claim. No original parent is closed. The gap constants at the strict boundaries of (15) and powers without (3) remain outside this proof.
