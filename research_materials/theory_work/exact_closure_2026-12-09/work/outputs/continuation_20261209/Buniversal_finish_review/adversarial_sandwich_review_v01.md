# Independent review of the conditional sandwich reduction

Reviewer: `/root/review_buniversal_finish_fresh`. Author excluded:
`/root/research_buniversal_finish`. This is a new review of
`sandwich_reduction_v01.md`; the earlier signed-tail/prefix receipt is unchanged.

**Verdict: the conditional implication and its stated unconditional dense-class
lemmas pass. The additional uniform stability hypothesis \(J<\infty\) is
UNPROVED. No original parent question is closed.**

## 1. Input and output factorization

All adjoints and norms are in the same finite weighted prefix space, with
\(D^2=(A+A^*)/2\). The exact Abel identity supplies a strictly positive
diagonal contribution, so \(D\) is invertible for each finite prefix. This
does not give a lower bound uniform in the prefix size.

The reviewed prefix dual inequality implies
\(\|D^{-1}b[G]\|\le C\sqrt{W_T}\sup_t\|G_t\|\). The terminal energy term gives
\[
|(Ax)_T|\le \frac{\sqrt2 T^{(1+\delta)/2}}{Z_T}\|Dx\|
          \le C W_T^{-1/2}\|Dx\|.
\]
Both use the actual \(Z_T\asymp T\), not its Haar replacement. Applying this
to \(x=A^{-1}M^L D(D^{-1}b[G])\) proves the claimed uniform terminal bound
\(C J\sup\|G_t\|\), **provided** the displayed sandwich norm is bounded.
No commutation with \(D\) is required in this factorization.

## 2. Collocated coefficients on the actual orbit

The finite-frequency dynamics restricted to the cyclic span of the fixed
initial adjacent state has a compact group as the closure of its powers.
An element of this group fixing the initial state commutes with the dynamics
and fixes every iterate, hence fixes the whole cyclic span. Thus the group
action on the initial state is injective. Compactness gives a homeomorphism
with its physical-state orbit closure. This justifies choosing the finite
partition-of-unity approximation coefficients as continuous functions of
physical state. A redundant ambient torus must not be used to infer density
for arbitrary functions that distinguish identical physical states.

After the finite head, the reindexed coefficient sequence is the sampled
continuous function
\(d(\theta)=\sum_{i=0}^{m}c_i(\theta-i\omega)\). The unmatched terms are the
finitely many forward-shift terms crossing the terminal endpoint. Their
pairing with the terminal feature is a continuous sampled numerator
\(F(\theta_t)\). Consequently the boundary sequence is exactly
\(F(\theta_t)/Z_t\) outside a finite head. This is stronger than merely
knowing an arbitrary \(O(1/t)\) bound and is needed by the proof.

## 3. Vanishing of the main collocated term

The normalized Haar operator has kernel
\(\langle f_\varphi,f_\theta\rangle/d_H(\theta)\) on
\(L^2(d_H\,dm)\). Positivity and self-adjointness follow from the feature
factorization; contraction follows from the positive invariant function
and the Schur bound in the joint theorem. Its kernel is trivial on the
physical-state quotient. Indeed, finite Fock evaluations include
\(\xi(w)p(w)\) for coordinate polynomials \(p\), and \(\xi\) is continuous
and bounded away from zero. Coordinate polynomials separate distinct
whitened states. Uniform polynomial density, followed by multiplication
by \(\xi\), proves density of these evaluations in continuous state
functions and hence in the required weighted \(L^2\) space.

The spectral theorem now gives strong convergence of the ideal powers to
zero on every such continuous coefficient function. For each fixed depth
\(j\), true-prefix averaging gives the sampled ideal profile plus a sequence
vanishing at late slots. This follows inductively because the normalized
causal operator takes a sequence tending to zero to another such sequence:
the fixed head has weight \(O(1/t)\), and the remaining values are uniformly
small. All fixed-depth profiles are bounded and continuous.

Partial summation of ordinary rotation averages gives the correct weighted
Haar limit for \(t^{-\delta}\), and
\(w_t=t^{-\delta}(d_H(\theta_t)+o(1))\). The uniform prefix power bound applied
after a fixed \(j\) therefore bounds the joint normalized norm limsup of
\(M^L d\) by a fixed constant times the ideal \(j\)-th norm. Sending
\(j\to\infty\) proves that joint limsup is zero, without imposing a relation
between \(T\) and \(L\). The finite head has uniformly bounded weighted norm
and disappears after division by \(\sqrt{W_T}\). The ordinary terminal row
bound and \(AM=MA\) then prove \((M^LAd)_T\to0\).

## 4. Vanishing of the boundary term

Set \(k_t=Z_te_t\) and \(q=Q^{-1}k\), where \(Q\) is the normalized causal
unit-feature Gram. Thus \(e=Aq\) exactly. For
\(k_t=\langle v,f_t\rangle\) the source projection energy identity gives
\(\sum_t|q_t|^2\le\|v\|^2\), independently of the prefix. Since the weight
is bounded, the normalized weighted prefix norm then tends to zero.

Every continuous boundary numerator on the physical closure can be
uniformly approximated by one such fixed finite Fock evaluation. The bound
\(\|Q_T^{-1}\|_2\le2\) follows from
\(Q_T+Q_T^*=I+\operatorname{Gram}(f_1,\ldots,f_T)\). Causality permits the
bound on every prefix to be summed against the positive differences of
the decreasing weight \(t^{-\delta}\). This yields the same bound on that
weight, and a fixed comparison constant on \(w_t\). The approximation
error therefore costs only \(C\eta\sqrt{W_T}\). A finite head costs \(O(1)\).
Sending \(T\to\infty\) and then \(\eta\to0\) gives
\(\|q\|_w/\sqrt{W_T}\to0\). The uniform power bound and the terminal row
bound prove \(\sup_L|(M^Le)_T|\to0\). The proof does not assert this for all
unstructured sequences of size \(1/t\).

## 5. Conditional completion and constants

The remaining drive has norm at most the fixed approximation accuracy
\(\eta\). Under \(J<\infty\) its terminal contribution is bounded by
\(C J\eta\), uniformly in the relevant prefixes and depths. The preceding
two terms vanish jointly for each fixed approximation. Sending \(\eta\)
to zero gives the conditional homogeneous physical limit. The already
reviewed uniform true-source correction and bounded physical scalings give
the stated physical residual limit. The same reasoning works along a
specified sequence if the sandwich norms are bounded along that sequence.

Constants for the dense approximation, the finite head and its Fock
interpolant may depend on \(\eta\); they are held fixed before the joint
limit. The sandwich constant and the input/output constants must be
independent of \(\eta,T,L\). They may depend on the fixed physical system,
actual metric and chosen weight exponent. No uniformity over physical
systems or effective error-rate assertion follows.

At \(L=0\),
\(D^{-1}AD^{-1}=I+iH\) with \(H=H^*\), so
\(\|DA^{-1}D\|\le1\). At general \(L\), the known power bound for \(M^L\)
does not allow it to be moved across either \(D\) factor. The identity
\(A^{-1}M^L=A^{-1}-\sum_{j<L}M^j\) leaves a signed sum that is not controlled
uniformly by the given assumptions. I therefore accept the implication
only, and expressly do not accept \(J<\infty\) as an established theorem or
as a necessary condition for physical convergence.

## 6. Exact independent finite checks

The separate checker `adversarial_sandwich_exact_v01.py` uses six nonconstant
forward-shift coefficient functions on the independently chosen
nonconvolving, zero-DC period-three physical system. Exact rational
calculations verify 34 complete drive reindexings, 27 eventual phase-periodic
boundary identities, 34 identities retaining the actual denominator in
\(e=AQ^{-1}(Ze)\), and 34 projection energy identities for a fixed feature
interpolant. There are 129 counted checks. They verify the delicate finite
boundary algebra; they do not estimate the infinite supremum \(J\).

All manuscript and dependency hashes match the frozen manifest. There are
no unresolved defects in this conditional proof. The unproved stability
hypothesis is a remaining research requirement, not a finding that can be
removed by marking the parent theorem complete.
