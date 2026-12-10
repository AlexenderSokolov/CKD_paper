# Averaging a finite physical drive without a reciprocal-denominator tail

Author /root/joint08, 2026-12-10. Candidate subtheorem for B3.3-universal, B3.3-paths and BP.2 (physical ordered propagation). No original-question closure or claim of necessity.

## 1. Scope

Fix one real compact finite-frequency AR(2), actual positive definite metric $G$, initial adjacent state, true $y_t=Bz_t$, zero predictors and gain one. Keep the original matched row with common denominator including the diagonal and $N=T-1$ revealed labels. On the actual phase closure $H$ use Haar probability, step $\alpha$ generating a dense orbit, and characters merged on $H$, including finite factors. Take ambient coordinates from the active distinct nonreal rotation planes and active sign, with the initial phase built into the state map. Use shortest ambient word length, so each active character and its inverse has length at most one. Set
\[
 D(k)=\max\big(\{1\}\cup\{|1-\chi(\alpha)|^{-1}:0<|\chi|\le k\}\big).
\]
These finite maxima require no arithmetic promise. All constants may depend on the fixed system. Finite factors, static labels and zero outputs are allowed.

We prove the following conclusions in each of two metric classes.

* **Separate ellipses.** The active rotation planes are mutually orthogonal for the actual metric and orthogonal to any active sign direction. Each ellipse is arbitrary, the static component may have cross terms, and there is no restriction on exact frequency relations.
* **Coupled circles.** Use the two-plane class of B3_general_metric_cross_block §§1–2, with full two-torus closure, no other moving component, and any static component orthogonal to both planes. In unit-circle coordinates the blocks are $aI_2,bI_2,cR_2$, with $a,b>0$, $0\le c<\sqrt{ab}$ and $R_2$ orthogonal. We drop that paper's small-divisor assumption. Only its fixed-charge Fourier matrix facts will be needed.

For these classes, if
\[
 \log\log(e+D(k))=o(k),                                             \tag{1}
\]
the physical residual $\|r_T^{(L)}\|_2$ tends to zero on **every** joint path $T,L\to\infty$. Equivalently, for every $\epsilon>0$ one integer threshold suffices for all $T,L$ above it. This includes all finite exponential inverse-divisor exponents, with no comparison against an analytic strip width, as well as faster growth satisfying (1). For any fixed $d>0$ and all diverging $L=O((\log T)^d)$, it already suffices that
\[
 \log\log\log(e^e+D(k))=o(k).                                     \tag{2}
\]
These are sufficient conditions only. Section 3 gives a more general finite-scale comparison for **any** actual metric. Its approximation term is not assigned a universal decay rate.

## 2. The physical mean and a finite replacement

Write $w=G^{1/2}z$, $\Phi(w)=\bigoplus_{n\ge0}w^{\otimes n}/\sqrt{n!}$, $\xi=e^{-\|w\|^2/2}$ and $f=\xi\Phi$. Use complex states with real features, writing $f^*X$ linear in $X$. Write $dm$ for Haar probability and set
\[
 k(\theta,\varphi)=\xi(\varphi)^2 e^{w(\theta)^\top w(\varphi)},\quad
 d(\theta)=\int k(\theta,\varphi)\,dm(\varphi),\quad
 Z_t=\sum_{s\le t}k(\theta_t,\theta_s).
\]
Both $d$ and $Z_t/t$ have fixed finite positive upper and lower bounds. For one output $y=a_0^\top w$ let $U$ be $\xi^2\partial_{a_0}\Phi$ projected orthogonally onto the closed span $\mathcal F$ of the actual $\Phi(\theta)$. The derivative is in the state variable. Its projection leaves all actual evaluations unchanged. In particular
\[
 \bar U=\int U\,dm,\qquad \Phi(\theta)^*\bar U=d(\theta)y(\theta).
 \tag{3}
\]
Indeed the unprojected derivative at $w(\varphi)$ pairs with $\Phi(\theta)$ to give $y(\theta)e^{w(\theta)^\top w(\varphi)}$.

For an integer $K\ge2$ fix $A_0>0$, put $s_K=K\log(K+2)$ and define
\[
 \eta_K=\min_h\left\|\bar U-\int\Phi h\,dm\right\|,\qquad
 \operatorname{supp}\widehat h\subset\{|\chi|\le K\},\quad
 \sum_\chi|\widehat h(\chi)|\le e^{A_0s_K}.                         \tag{4}
\]
Use the maximum of the coordinate minima for vector outputs. This is a finite-dimensional compact minimization. For every fixed metric $\eta_K\to0$ by density. In fact, a vector in $\mathcal F$ orthogonal to all these Fourier synthesis vectors has continuous evaluations with all coefficients zero, hence is zero. Every finite synthesis lies in some admissible set. No rate follows from density alone.

For a minimizer $h$ there exists $X=X_K\in\mathcal F$ with
\[
 \|X\|\le e^{Cs_K},\qquad
 \sup_{\theta}\left\|\frac{P(\theta)X}{d(\theta)}-\Phi(\theta)h(\theta)\right\|
 \le C e^{-s_K},\qquad P=ff^*.                                    \tag{5}
\]
To prove this, first approximate $d\,\xi^{-2}h$ by a Fourier polynomial $g$ supported on length at most $C_1K$, with absolute Fourier sum at most $Ce^{A_0s_K}$ and uniform error $O(e^{-s_K})$. The factor $d\,\xi^{-2}$ is an average of exponentials of trigonometric polynomials of degree at most two in the query with uniformly bounded absolute coefficient sums, times bounded scalars. Its absolute Fourier tail beyond $n$ is at most $C\exp[-b n\log(n+2)]$ for some $b>0$, by summing $C_2^j/j!$ for $2j>n$. Truncation beyond a sufficiently large fixed multiple of $K$ before multiplication gives the assertion.

Each character of length $n$ is the evaluation of a Fock vector of norm at most $C_3^n\sqrt{n!}$ (the constant character uses degree zero). Indeed the active complex eigencomponents of the companion orbit, including both signs of each rotation frequency, are linearly independent for distinct eigenvalues. A repeated eigenvalue contributes just its actual orbit component, and zero components are dropped. Independence follows from the eigenspaces of the compact orbit restriction, and is preserved under the invertible whitening map. Dual linear functionals thus extract the active characters from $w$; for a shortest word take their product, represented by a symmetrized tensor with the factorial normalization. Merging relations does not affect that evaluation. Applying this construction to $g$ and projecting the resulting vector onto $\mathcal F$ yields $\Phi^*X=g$ and the norm in (5). Since $PX=\xi^2\Phi g$, this proves (5). In particular the approximated multiplier uses $d$ itself. We never need a growing Fourier cutoff for $1/d$.

## 3. Ordered finite-prefix estimate

Let $p=iv$, $R=|v|\ge1$. Write
\[
 B_t=I-\frac{pP_t}{Z_t+p},\qquad H_1=U_1,\qquad
 H_{t+1}=B_tH_t+U_{t+1},\qquad u_T(p)=\frac{f_T^*H_T}{Z_T+p}.
\]
These are the actual normalized homogeneous resolvent equations of B3_metric_prefix_to_terminal §1. Indeed $\sum_{s\le t} f_t^*U_s=Z_t\xi_t y_t$. No free forcing or denominator replacement is made. There exist $C>0$ and a fixed positive integer $J$, depending also on $A_0$, such that
\[
 |u_T(iv)|\le C\left[\eta_K+e^{-s_K}+
 e^{Cs_K}\left(\frac1R+\frac{R\log(2T)}{T}D(JK)\right)\right].
 \tag{6}
\]

Here are the details. Constants in bounds may increase from line to line. Put $W(\theta)=\Phi(\theta)h(\theta)$. Split $U(\theta+\alpha)-W(\theta)$ into its mean of norm $\le\eta_K$, its nonconstant polynomial part of length $\le JK$ and the rest. The last part has uniform norm $\le Ce^{-s_K}$, the polynomial has absolute coefficient sum $\le Ce^{A_0s_K}$. Indeed the Fock degree $n$ of $\Phi$ has absolute Fourier sum in vector norm at most $C^n/\sqrt{n!}$ and support of length $\le n$. For its derivative include at most an additional factor $C(n+1)$ after enlarging $C$, using degree $n-1$ in $w$. The scalar $\xi^2$ has the same type of factorial-exponential Fourier tail as above. Products retain a bound $C\exp[-b n\log(n+2)]$ on tails by splitting the cutoff in half. Projection and translation preserve these bounds. Increase $J$ to absorb the factor $e^{A_0s_K}$ in $W$. Similarly, uniformly in the query, the tail of $k(\theta,\cdot)$ may be made $\le Ce^{-(A_0+2)s_K}$ at $JK$. Geometric summation then gives
\[
 |Z_t/t-d(\theta_t)|\le C[D(JK)/t+e^{-(A_0+2)s_K}].                \tag{7}
\]
For the polynomial part of $U(\theta+\alpha)-W(\theta)$ every interval sum has norm at most $Ce^{A_0s_K}D(JK)$ by the same geometric sum.

Use the comparison state $Y_t=tX/p$. The exact error recursion is
\[
 H_{t+1}-Y_{t+1}=B_t(H_t-Y_t)+U_{t+1}-W_t+
 \left(W_t-\frac{tP_tX}{Z_t+p}\right)-\frac{X}{p}.                \tag{8}
\]
By (5), $\|P_tX/d(\theta_t)\|\le Ce^{A_0s_K}$ even if the bound for $\|X\|$ has a larger exponent. Multiply this projection by $td(\theta_t)/(Z_t+p)$ and use (7), $|Z_t+p|\ge c t$. The parentheses in (8) have norm at most
\[
 C e^{-s_K}+Ce^{A_0s_K}(D(JK)+R)/t.
\]
The actual factors contract, since $|Z_t/(Z_t+iv)|\le1$. In the sum of the other drive differences $U_{t+1}-W_t$, $1\le t<T$, the multiplier is $Q_t=B_{T-1}\cdots B_{t+1}$, empty product included. Its total variation is at most $C R\log(2T)$ by $Q_{t-1}=Q_t B_t$ and $\|B_t-I\|\le CR/t$. Abel summation of the polynomial part therefore costs at most $Ce^{A_0s_K}D(JK) R\log(2T)$, including the end term. The mean and discarded tail together cost $CT(\eta_K+e^{-s_K})$ by contraction alone. Finally $H_1-Y_1$, the summed $-X/p$ and the restored $Y_T$ together cost at most $C+CT e^{Cs_K}/R$. Divide by $|Z_T+p|\ge cT$ to obtain (6). In this estimate the discarded tail was bounded at each step, without the variation cost of the polynomial.

Use the integer layer contour split of run07/joint/truncated_discrepancy_v01 §4. To specify the inputs, $L>T\log T$ is already handled by Buniform/deep_loglog_v01 (1)–(2). Otherwise put $V=\min(L,T^{1-c_0})$ for the fixed $0<c_0<1/2$ of Buniform/outer_shell_v01. Eventually $V\ge\sqrt L$. On $\Re p=-1/2$ the coefficient integrates $(1+1/p)^L u_T(p)\,dp/p$ up to orientation and the constant $1/(2\pi i)$. The signed part $|\Im p|\le\sqrt L$ tends to zero by Bjoint_stability/imaginary_axis_drive_v01 part 3. The outer part $|\Im p|\ge V$ tends to zero by Buniversal_finish/signed_linear_tail_v01 (1) at $V=L$ or Buniform/outer_shell_v01 §1 at the other cutoff. Shift the two intervening pieces to $\Re p=0$. The only possible poles are $0,-Z_j$ and the rectangles avoid them. On these rectangles $|1+1/p|^{2L}\le(1+1/L)^L\le e$, and $u_T$ is bounded by the right-strip estimate of signed_linear_tail_v01. The connectors cost $O(1/\sqrt L)$.

Thus the absolute integral on the shifted middle pieces is bounded by
\[
 C\left[(\eta_K+e^{-s_K})\log(2L)
  +e^{Cs_K}\left(L^{-1/2}+D(JK)\frac{V\log(2T)}{T}\right)\right].
 \tag{9}
\]
This integrates (6) against $dR/R$. The omitted pieces tend to zero jointly. Restore the bounded physical factor $\xi_T^{-1}$ and the actual correction $r_T^*-(M_{\rm phys}^L r^*)_T$ uniformly vanishing at late slots by B3_matchedrow_residual_stability §2. Hence decay of (9) for any choice of integers $K=K(T,L)$ on the indicated range suffices for joint convergence there. Formula (9) quantifies this middle contribution only.

## 4. A rate for the finite synthesis

For either class in §1, one fixed $A_0$ sufficiently large gives
\[
                       \eta_K\le C e^{-b_0 K}                       \tag{10}
\]
with some $b_0>0$. We give the transfer from the earlier Fourier results explicitly, since the norm in (4) is a feature-space norm.

Write $w=w_0+v$ for the static and moving parts and $\mu=\exp(\|w_0\|^2/2+w_0^\top v)$. Let $\Psi=\Phi/\mu$ and define $E h=\int\Psi h\,dm$ from scalar $L^2(dm)$ into $\mathcal F$. Then $E^*E$ has kernel $\exp(v(\theta)^\top v(\varphi))$, and by (3),
\[
                        E^*\bar U=d\,y/\mu=:g_0.
\]
We identify scalar functions with Fourier coefficients by the unitary Fourier transform. The following inputs refer to the kernel on **unweighted** Haar space.

* For separate ellipses, B3_general_metric_resolvent_high_frequency §§1–4, especially (4)–(5) there, gives $E^*E=\Delta^{1/2}S\Delta^{1/2}$, where $\Delta$ is the positive diagonal of merged Bessel masses and $S$ is bounded positive invertible. The vector $u=S^{-1}\Delta^{-1/2}g_0$ belongs to an exponentially weighted $\ell^2$ in quotient length. Also $\max_{|\chi|\le n}\Delta_\chi^{-1/2}\le e^{C n\log(n+2)}$ for $n\ge2$.
* For coupled circles, after the fixed phase and orientation changes of B3_general_metric_cross_block §1, use only the total charges $q=0,\pm1$. This subspace reduces the kernel because common rotation leaves it invariant. The function $g_0$ lies there since $\mu$ is constant, $d$ is invariant and the physical $y$ has only those charges. On this subspace the same statements hold by that paper's §§2–3 with $\Delta_{(j,q-j)}=I_j(a)I_{q-j}(b)$, using a finite direct sum. The exponential weight in $|j|$ implies a possibly smaller exponential weight in word length. Both earlier inputs use only Fourier kernel algebra, coefficient estimates and the weighted inverse **before** their arithmetic propagation arguments. No orbit sum from those arguments is used here.

On the indicated domain, $E\Delta^{-1/2}$ initially on finite Fourier support extends to a bounded operator $F$ by the identity $F^*F=S$ on this domain. Then $E=F\Delta^{1/2}$ there. In both cases $E^*Fu=g_0$ on the full scalar space. In the coupled case the omitted subspace pairs to zero with $Fu$ since $E^*E$ reduces the three charges and $Fu$ is a limit of syntheses in those charges. As $E^*$ is injective on $\mathcal F$ by continuity, positive $\mu$ and the definition of the closed span, we obtain $Fu=\bar U$. For the word cutoff $\Pi_n$ this gives
\[
 \left\|\bar U-E h_n'\right\|\le C e^{-b_1 n},
 \qquad h_n'=\Delta^{-1/2}\Pi_n u,\qquad
 \sum_\chi|\widehat{h_n'}(\chi)|\le e^{C n\log(n+2)} .
\]
The last inequality uses polynomial word-ball size and the diagonal bound. To express $E h_n'$ using $\Phi$, multiply $h_n'$ by $1/\mu$. This scalar is an exponential of a degree-one polynomial and has absolute Fourier tail at most $C\exp[-b_2 j\log(j+2)]$ beyond $j$. Truncate it at $j=B n$ before multiplication with $B$ a sufficiently large fixed integer. The resulting change to the synthesis has norm $\le C e^{-n}$ because $\Phi$ is bounded. Support now lies within $(B+1)n$ and the absolute sum is at most $C e^{C n\log(n+2)}$. Choosing $n=\lfloor K/(B+1)\rfloor$, increasing $A_0$ and allowing a constant for small $K$ proves (10). This argument would also work on any further metric class with precisely the stated Fourier factorization and weighted inverse applied to its actual $g_0$.

## 5. Joint ranges

In (9) take $K=\lceil A_1\log\log L\rceil$ for large $L$, with a fixed $A_1>3/b_0$. The first term tends to zero by (10), and $e^{Cs_K}=L^{o(1)}$. It suffices that $\log D(JK)=o(\log T)$ since $V/T\le T^{-c_0}$ and $L\le T\log T$. Under (1), $K=O(\log\log T)$ gives $\log(e+D(JK))\le(\log T)^{o(1)}$, as required. Under (2) on the indicated polylogarithmic paths we have $K=O(\log\log\log T)$, so $\log\log(e^e+D(JK))\le(\log\log T)^{o(1)}=o(\log\log T)$ and the same sufficient condition follows. This proves §1, including the registered positive logarithmic slopes and, under (1), every positive power through the linear endpoint. The uniform joint tail follows from the sequential criterion, by choosing violating pairs above increasing thresholds if a tail failed.

In contrast with the old strip comparison, these sufficient tests charge only finitely many inverse divisors at a length proportional to $\log\log L$ for the two classes. The constant of proportionality can depend on the actual metric. For general metrics the unresolved part of this approach is quantitative control of (4) on an admissible scale. Even (10) alone would leave arbitrary slow arithmetic outside the tests. There is no conclusion here about failure there, about a sharp physical lower rate, about source iterations, or about closure of any parent.
