# Signed tails and maximal physical prefix energy: equation audit

Reviewer `/root`; author excluded `/root/research_buniversal_finish`.
Date 2026-12-09. **PASS within the two manuscripts' stated scopes.**
B3.3-universal and B3.3-paths remain PARTIAL. The companion receipt binds
exact versions and computational evidence. No pointwise terminal conclusion
is inferred from a mean-square or density-one result.

## 1. The exact physical layer resolvent

I checked the two new manuscripts against the normalized causal Gram,
strict-past physical update and derivative-feature ramp identity in the
existing prefix-to-terminal theorem. The row denominator remains the actual
Z_t throughout. The homogeneous term is (M^L b), while the true residual
also contains (r^*-M^Lr^*). The separate accepted physical source-residual
stability theorem controls this correction uniformly in L. Its use does not
require a source power rate or a relation oracle.

On the layer circle, (p=-1/2+iv) and (|(1+p)/p|=1). Complex adjoints are
taken in the stated convention, so the backward suffix uses the conjugate
of (p/(Z_t+p)). This matters in the right-half-plane averaging step.

## 2. Uniform right-hand bound and sectorial decay

For (Z\ge1), ({\rm Re}\,p\ge-1/2), (R=|p|\ge1),

\[
|Z+p|^2\ge Z^2-Z+R^2\ge c(Z+R)^2.
\]

The norm increment of (I-pP/(Z+p)) is
((-2Z\,{m Re}\,p-R^2)|\langle x,f\rangle|^2/|Z+p|^2).
It is nonpositive for ({\rm Re}\,p\ge0). In the remaining half-unit strip,
its positive part is bounded by the already audited layer-circle increment;
the contiguous product estimate remains (C(t/j)^{3/4}). This estimate
holds for arbitrary starting indices, including a bounded finite head.
Summing the bounded drives gives (\|H_T\|\le CT), and hence

\[
|u_T(p)|\le CT/(T+R).
\]

To establish sectorial decay, take any sequence (T,R\to\infty) with
({\rm Re}\,p\ge kR>0), and pass to limits of (q=p/R), (R/T), and the
terminal phase when needed. If (R/T\to\infty), the displayed bound suffices.
If (R/T\to h_0\in(0,\infty)), coefficients on each fixed backward suffix
converge to continuous complex relaxed projections with a uniform positive
loss. The previously accepted finite-window lemma applies to the adjoint
product and terminal feature. First choose the limiting suffix length, then
send T to infinity. The recent drives contribute (O(n/T)); the older ones
are bounded by the small backward-test norm. This ordering of limits is valid.

If (h=R/T\to0), set (n=\lfloor M/h\rfloor) for fixed M. Then (n/T\to0),
and each coefficient differs uniformly by (o(h)) from
(h\overline q,P_t/d(\theta_t)). Continuous unique ergodicity gives uniform
operator-valued block averages, without a convergence rate. Blocks of length
(b=\lfloor h^{-1/2}\rfloor) have replacement error
(O_M(hb+\epsilon_b)) after telescoping all (n/b) blocks. The suffix thus
converges in operator norm to (\exp(-M\overline q S)). Positivity of S and
full support of Haar measure put every terminal feature in
((\ker S)^\perp). The spectral theorem, a finite net of the compact feature
family and contractivity give decay uniformly on that family as M increases.
The proof chooses M after the desired accuracy, before T; it never multiplies
an uncontrolled equidistribution error by a growing M.

These three cases justify the uniform sequential sectorial limit. It is a
qualitative fixed-system result; no effective arithmetic-free rate is claimed.

## 3. Signed contour tail

For fixed finite T,L the function

\[
F(p)=(1+1/p)^L u_T(p)/p
\]

is rational with poles only at 0 and the negative real points (-Z_j\le-1).
The right half-annulus outside (|p+1/2|=aL>2) contains none. Its outer arc
vanishes as its radius goes to infinity at fixed T,L, because F is
(O_{T,L}(|p|^{-2})). The two oriented vertical tails together can therefore
be deformed to the right semicircle. This is a signed cancellation; bounding
each tail in absolute value first would lose the argument.

On that semicircle (|1+1/p|^L\le\exp(2/a)) and (|dp/p|\le2d\phi).
Each fixed interior angle is in a right sector, so the sectorial limit
applies. The uniform bound dominates the entire arc, including the two
endpoints. Dominated convergence proves that the signed part
(|{\rm Im}\,p|\ge aL) vanishes along every joint divergence of T,L, for each
fixed a>0. This leaves an intermediate band. It does not prove convergence
of the whole coefficient or of the absolute tail integral.

## 4. Weighted Abel estimate and the algebraic prefix rate

Let (w_t=Z_t t^{-\alpha}), (\alpha=1+\delta), (0<\delta<1/2).
The lower-triangular Gram identity gives exactly

\[
2{\rm Re}\langle x,Ax\rangle_w
=T^{-\alpha}\|X_T\|^2+
\sum_{t<T}(t^{-\alpha}-(t+1)^{-\alpha})\|X_t\|^2+
\sum_{t\le T}t^{-\alpha}|x_t|^2.
\]

The drive pairing has the corresponding summation-by-parts identity. A
bounded drive has cumulative norm at most gt, and its difference term is
bounded by ((\alpha+1)g t^{-\alpha}). Cauchy--Schwarz with the positive
energy weights costs the square root of (
\sum_{t<T}t^{1-\alpha}\asymp T^{1-\delta}\asymp W_T).
The terminal term has exactly the same exponent. This proves the dual
energy bound for every bounded physical-feature drive.

The previously audited causal power estimate is uniform over all prefixes:
(\|M^L A^k\|_w\le C_k(1+L)^{-k/2}). Its k-factor extension uses commuting
powers and a bounded leftover power. For
(x=(M^L A^k)^*v), (A^*x=(M^L A^{k+1})^*v), so the dual estimate yields

\[
\|M^L A^k b\|_w/\sqrt{W_T}
\le C_k(1+L)^{-k/2-1/4}.
\]

The normalized true residual has the additional
(O(W_T^{-1/2})) RMS term from (r^*) and (M^Lr^*), since the source
innovation is square summable and the weights are bounded. The stated
terminal row estimate follows by row Cauchy--Schwarz; it does not convert
the homogeneous prefix bound into a terminal bound on (M^L b).

## 5. Dense physical-drive approximation and the maximal estimate

Projecting the continuous derivative drive onto the closed feature span
does not change any ramp readout. From every point of the actual compact
cyclic closure, the forward orbit is dense in that same closure, including
its finite components. Pointwise finite approximations, a finite open cover
and a continuous partition of unity give the uniform finite future-feature
approximation at each fixed precision. Reindexing the finitely many shifts
leaves a bounded endpoint feature sum, so

\[
b=A d+e+b[R],\quad \|d\|_\infty\le C_\eta,
\quad |e_t|\le C_\eta/t,\quad \sup_t\|R_t\|\le\eta.
\]

The endpoint error is uniformly in the weighted space. Applying the
algebraic rate to the small ramp, and smoothing to the first two terms,
gives the stated estimate (7). For L=O(T), the only potentially growing
factor is (L^{1/4}/\sqrt{W_T}), which tends to zero precisely under the
chosen (delta<1/2). Sending the fixed approximation error to zero after
the T,L limit proves the uniform little-o for comparable layers.

For each slot, telescoping (|h_j|^2) across N through CN and then applying
Cauchy--Schwarz in the prefix weights gives N times the product of
(o(N^{-1/4})) and (o(N^{-3/4})), plus a smaller squared-increment sum.
Both vanish. Uniform-in-layer source-residual stability handles the actual
physical correction. The weights on ([T/2,T]) are at least a fixed
constant divided by T, and the prescribed logarithmic and power depths on
that window lie in one comparable-layer interval. Markov's inequality and
dyadic decomposition then give density-one convergence for the stated
paths, with any fixed (c>0) and (0<\beta\le1).

This argument permits a sparse sequence of bad terminal slots. No assertion
that the matched-row arbitrary-joint-path parent is solved is accepted.

## 6. Computational scope

The exact author Abel checks use rational weights at exponent 2 to test
algebraic identities valid for any exponent. Their finite verification does
not establish the infinite-prefix asymptotics, which were audited above at
(1<\alpha<3/2). The contour quadrature is a floating-point diagnostic of
the signed deformation on finite physical examples, not a rigorous error
certificate or a limiting-rate proof. The independent adversarial reviewer
uses another actual, anisotropic, zero-DC period-three orbit and complex
rational arithmetic to verify the Abel and resolvent identities. The
companion receipt records which outputs were actually reproduced.
