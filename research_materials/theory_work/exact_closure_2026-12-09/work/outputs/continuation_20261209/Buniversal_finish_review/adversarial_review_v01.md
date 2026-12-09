# Independent adversarial review: signed tail and maximal physical prefix energy

Reviewer: `/root/review_buniversal_finish_fresh`. Author excluded:
`/root/research_buniversal_finish`. The reviewer did not participate in either
author proof. This receipt concerns the exact two frozen manuscripts and their
listed immutable dependencies. Verdict: **PASS within the two stated scopes**.
The original B3.3-universal and B3.3-paths contracts remain **PARTIAL**. BP.2 is
also not closed by these results.

## 1. Objects and original quantifiers

The reviewed algorithm is the actual gain-one, zero-start matched row on one
fixed compact finite-frequency real AR(2) system, one fixed initial state, and
one actual positive definite metric. The label head reveals exactly the prior
labels. The scalar-coordinate normalization is

\[
f_t=\Phi_t/\sqrt{\kappa_t},\quad
A_{ts}=\mathbf1_{s\le t}\langle f_s,f_t\rangle/Z_t,\quad M=I-A.
\]

Here \(Z_t\) remains the original physical row denominator. In particular it
is not replaced by the normalized Gram row sum or its Haar mean. The physical
residual is the bounded diagonal rescaling of
\(M^L b+b^*-M^L b^*\). The derivative-feature drive is the exact drive
\(Z_t b_t=\langle\sum_{s\le t}U_s,f_t\rangle\), with bounded \(U_s\).
The reviewed proofs use the physical drive, and do not prescribe a different
worst-case input at each prefix.

I read the original registry entries for B3.3-universal, B3.3-paths and BP.2.
They ask for actual terminal-slot conclusions. A signed portion of a contour
and a vanishing proportion of bad slots answer only part of those contracts.
Neither establishes a universal terminal limit, a full classification of the
prescribed paths, a sharp necessary depth, or a computable full-domain
Duhamel estimate.

## 2. Signed-tail manuscript

### 2.1 Uniform half-plane estimate

For \(R=|p|\ge1\), \(\Re p\ge-1/2\), and \(Z\ge1\), the denominator obeys
\[
|Z+p|^2\ge Z^2-Z+R^2\ge c(Z+R)^2.
\]
The exact rank-one norm increment is
\[
\beta=\frac{-2Z\Re p-R^2}{|Z+p|^2}.
\]
When \(\Re p\ge0\), every factor contracts. In the residual strip, its positive
part is bounded by \(1/(Z-1)\) for \(Z>1\), and vanishes when \(R^2\ge Z\).
The finite head, including \(Z=1\), has no pole in the asserted region. The
three-region argument from the reviewed deep-depth dependency consequently
applies: an initial contractive segment, a segment of bounded logarithmic
length, and the fixed-window region with step perturbations \(O(t^{-1/2})\).
The squared window multiplier is at most \(1+3n_0/(2t)\), giving the contiguous
product norm \(C(t/j)^{3/4}\). Summing the same bounded drive through this
product gives \(\|H_T\|\le CT\), and therefore
\(|u_T(p)|\le CT/(T+R)\). No rate of equidistribution is used here.

### 2.2 Sector limit: all three regimes

I checked the sequence argument for \(T,R\to\infty\) and
\(\Re p\ge kR\), with fixed \(k>0\). Contraction is essential: after removing
the last \(n\) drive terms, every earlier term is bounded using the same
backward terminal test. The drive contribution is at most \(Cn\), and the
earlier contribution at most \(CT\) times that test's norm. The denominators
are of order \(T+R\).

* If \(R/T\to\infty\), the half-plane estimate itself tends to zero.
* If \(R/T\to h_0\in(0,\infty)\), take subsequential limits of the phase and
  of \(p/R\). For each fixed suffix the coefficients tend to the smooth
  relaxed coefficient \(h_0q_0/(d(\theta)+h_0q_0)\). Its energy loss has a
  uniform positive lower bound. The relaxed finite-window theorem applies
  to the conjugate coefficients in the backward adjoint product. The finite
  suffix length is chosen after the accuracy and the limiting parameters,
  before passing to infinite \(T\). Thus its cost \(n/T\) vanishes. The
  positive Haar denominator extends smoothly to the ambient query torus;
  finite components and proper orbit closures cause no omission.
* If \(h=R/T\to0\), choose \(n=\lfloor M/h\rfloor\) for fixed \(M\).
  Then \(n/T\le M/R\to0\). Uniformly on that suffix the adjoint factors are
  \(I-h\overline q_0J_t+o(h)\), with \(J_t=P_t/d(\theta_t)\). Their accumulated
  replacement error is \(o(1)\) for fixed \(M\). With
  \(b=\lfloor h^{-1/2}\rfloor\), the full-block error is bounded by
  \(C_M(hb)^2+Chb\varepsilon_b\). Telescoping all blocks costs
  \(O_M(hb+\varepsilon_b)\), and the partial block costs \(O_M(hb+h)\).
  Uniform norm-valued rotation averages give \(\varepsilon_b\to0\); a
  continuous finite operator-valued Fourier approximation justifies this
  even in the infinite-dimensional Fock space. Both possible product orders
  have the same block error. The resulting limit is
  \(\exp(-M\overline q_0S)\), \(S=\int J\,dm\).

For the last regime, \(S\) is positive. Its nullspace is orthogonal to every
actual phase feature, because Haar measure has full support and the
nonnegative integrand is continuous. The spectral theorem therefore makes
the semigroup tend strongly to zero on those features as \(M\to\infty\).
The compact feature family upgrades this to uniform convergence by a finite
net and contraction. This is not an assumed spectral gap. The order of the
two limits, first the sequence at fixed \(M\), then \(M\to\infty\), is correct.
Together the regimes prove the qualitative uniform sector limit, including
arbitrarily slow arithmetic recurrence.

### 2.3 Deformation and scope

For each fixed integer \(T,L\),
\(F(p)=(1+1/p)^L u_T(p)/p\) is rational. All poles other than zero are on
\(p=-Z_j\le-1\). Zero lies inside the excluded disk when \(aL>2\).
The right half-annulus exterior to
\(|p+1/2|=aL\) is pole-free. At infinity \(F=O_{T,L}(|p|^{-2})\), so its outer
semicircle disappears before any joint limiting argument. Keeping the
orientation of both vertical rays replaces their signed sum by the inner
right semicircle, with the appropriate overall sign.

On the inner semicircle the multiplier is at most \(e^{2/a}\), and
\(|dp/p|\le2\,d\phi\). Each fixed interior angle eventually belongs to a
positive sector. The uniform bound controls the endpoints, which have
measure zero. Dominated convergence is legitimate on the fixed angular
interval. It establishes exactly the stated signed-tail limit for every
fixed \(a>0\), jointly in \(T,L\). The argument does not estimate the integral
of the absolute value along the original vertical rays. The constants may
depend on the fixed system and on \(a\); there is no uniform \(a\downarrow0\)
claim and no implication that the complementary intermediate band vanishes.

## 3. Prefix maximal manuscript

### 3.1 Exact Abel identity and dual estimate

For \(X_t=\sum_{j\le t}f_jx_j\), the identity
\(2\Re\langle X_t,f_tx_t\rangle=\|X_t\|^2-\|X_{t-1}\|^2+|x_t|^2\)
telescopes against \(t^{-\alpha}\). It gives the stated energy identity
including the positive terminal term. The identity holds for complex
inputs; no real-input positivity assumption is hidden in it.

For a bounded drive of norm at most \(g\), write \(h_t=\sum_{j\le t}G_j\).
The drive pairing telescopes against \(t^{-\alpha}h_t\). Its difference has
norm at most \((\alpha+1)g t^{-\alpha}\), while the energy difference is at
least \(\alpha2^{-\alpha-1}t^{-\alpha-1}\). Weighted Cauchy--Schwarz therefore
costs \(g(\sum t^{1-\alpha})^{1/2}=O(gT^{(2-\alpha)/2})\).
The terminal term has exactly the same exponent. Since
\(W_T\asymp T^{2-\alpha}\), this proves the stated dual energy estimate.

The dependency supplies uniform-in-prefix bounds for \(M^L\) and
\(M^LA\). Higher fixed powers follow by splitting \(L\) among commuting
factors, with bounded leftover powers. For
\(x=(M^LA^k)^*v\), the two bounds needed by the dual estimate are
\(\|x\|=O(L^{-k/2})\) and
\(\|A^*x\|=O(L^{-(k+1)/2})\). Indeed
\(A^*(M^LA^k)^*=(M^LA^{k+1})^*\). Also
\(2\Re\langle x,Ax\rangle\le2\|A^*x\|\|x\|\).
Thus the extra quarter power is justified, with no assumption that the
causal matrix is normal or has a uniform finite-prefix spectral gap.

### 3.2 Physical drive approximation and the strict little-o

Projection onto the closed feature span preserves the scalar drive and
is a continuous map. At any phase, its forward translates are dense in the
same compact orbit closure. The corresponding features span a dense
subspace. A finite cover and a continuous partition of unity give the
uniform finite forward-shift approximation at each fixed accuracy. This
argument covers finite and disconnected closures as well as connected ones.

Reindexing the shifted cumulative sums leaves a bounded sequence \(d_j\),
only finitely many boundary terms at the right endpoint, and the small
bounded drive remainder. There are no missing negative-index terms: the
formula for \(d_j\) explicitly restricts \(1\le j-i\). Division by the actual
\(Z_t\asymp t\) makes the boundary sequence \(e_t=O_\eta(1/t)\), whose weighted
norm is uniformly finite. Consequently the exact decomposition
\(b=Ad+e+b[R]\) proves the displayed estimate (7).

Multiplication by \((1+L)^{k/2+1/4}\) makes the two fixed-accuracy errors
\(O_\eta(L^{-1/4})\) and
\(O_\eta(L^{1/4}/\sqrt{W_T})\). The latter tends to zero uniformly for
\(N\le L\le CN\), \(N\to\infty\), \(N=O(T)\), exactly because
\(\delta<1/2\). Accuracy is then sent to zero. This order of choices avoids
requiring a quantitative density or Diophantine estimate for the shift
approximation.

### 3.3 Maximum over layers and actual paths

The scalar identity for successive squared moduli yields the pointwise
maximum bound after summing \(2|h_j||\Delta h_j|+|\Delta h_j|^2\).
Weighted Cauchy--Schwarz gives cross products
\(o(N^{-1/4})o(N^{-3/4})=o(N^{-1})\); the number of layers is \(O(N)\).
The squared-increment sum is even smaller. It is crucial that (7) gives
little-o rather than only the big-O in (1); the latter alone would leave
an order-one bound for the maximum.

The actual source correction tends to zero at each late slot uniformly in
all depths by the reviewed true-residual-stability theorem. Its weighted
mean therefore tends to zero: the finite head contributes a vanishing
fraction of \(W_T\), and the tail is uniformly small. Restoring physical
scalings and summing finitely many coordinates is valid.

On \([T/2,T]\), each weight divided by \(W_T\) is at least a fixed constant
times \(1/T\). Every fixed logarithmic path and every fixed power path
\(0<\beta\le1\) lies between comparable layers \(N\) and \(CN\), with
\(N\to\infty\), \(N=O(T)\). Markov's inequality gives the asserted vanishing
bad-slot proportion. A dyadic decomposition extends this to all prefixes.
It allows a sparse exceptional sequence, even at the actual prescribed
depths. No argument in this manuscript excludes that sequence.

## 4. Independent computational evidence

The independent checker `adversarial_exact_v01.py` uses a different physical
system: \(x_{t+1}=-x_t-x_{t-1}\), \((x_1,x_0)=(2,-1)\), and actual metric
\(\operatorname{diag}(2\log2,4\log2)\). Its three self-kernels are respectively
4096, 262144 and 64. The actual labels are \((-1,-1,2)\); the system has zero
DC, and its normalized kernel is not convolution on the cycle.

All arithmetic uses explicit Gaussian rationals. The checker independently
verifies 25 complex-input weighted energy identities, 25 true-drive Abel
pairings, 135 physical resolvent rows, and 135 complex rank-one energy
identities, for 320 counted exact checks. The phase-evaluation implementation
is checked against the full causal matrix equation. It does not import the
author's routines. These finite identities are algebraic checks, not
numerical evidence for an infinite limiting assertion.

Both author programs were also rerun. Their recorded JSON outputs reproduced
byte for byte, including the four floating-point contour diagnostics, whose
largest discrepancy was approximately \(1.25\times10^{-16}\). Those diagnostics
do not supply an interval certificate or a limiting rate; the contour
claim is certified by the analytic argument in section 2 above.

All 18 manifest bindings, including duplicated shared dependencies, match
the reviewed current bytes. The machine receipt binds all output artifacts
and keeps the original registry/task bindings in a separate contract field.
No original file, original checker, original question, or global ledger was
modified by this reviewer.

## 5. Accepted scope and remaining findings

There are no unresolved findings **inside the stated two subtheorems**.
Accepted are the arithmetic-free signed tail at each fixed positive
fraction of the depth, the quantitative prefix energy rate, its strict
little-o refinement in the stated range, the comparable-layer maximum, and
density-one convergence on the stated physical paths.

The unresolved original questions include the intermediate signed-frequency
band, sparse terminal-slot exceptions on general nonconserving systems,
the full pointwise prescribed-path classification, and the all-joint-depth
matched-row assertion. There is no counterexample to those assertions in
these files, and there is no proof of them. This review cannot be used to
close any of those parent contracts.
