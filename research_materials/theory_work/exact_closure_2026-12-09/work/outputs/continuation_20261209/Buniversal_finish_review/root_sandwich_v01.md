# Conditional sandwich implication: independent equation audit

Reviewer `/root`; author excluded `/root/research_buniversal_finish`.
Date 2026-12-09. **PASS_CONDITIONAL_IMPLICATION_ONLY.** The added uniform
stability assumption J remains unproved. No original parent is closed.

The finite weighted energy identity makes
(D=((A+A^*)/2)^{1/2}) positive definite. Weighted duality gives
(\|D^{-1}b[G]\|\le C\sqrt{W_T}\sup\|G_t\|), and its terminal boundary
term gives (|(Ax)_T|\le C W_T^{-1/2}\|Dx\|). Inserting A and its finite
inverse proves the claimed bounded-drive terminal estimate **if**
(\sup_{T,L}\|DA^{-1}M^LD\|\) is finite. The two D factors cannot be moved
through M by the available A--M commutation identity.

The dense-class argument is independent of that assumption. The compact
closure of the dynamics on the cyclic span acts faithfully on the initial
state: a commuting element fixing that vector fixes its entire cyclic span.
Thus its orbit is homeomorphic to the compact physical-state closure. The
partition-of-unity coefficients in the preceding approximation can indeed
be chosen as continuous functions of physical state. Coordinate polynomials
separate those states; multiplication by the positive normalization factor
preserves uniform density. Consequently the normalized physical Haar
operator has trivial kernel on this quotient. It is a positive
self-adjoint contraction in its stated weighted Haar space.

For each fixed integer j, actual finite-layer averaging converges to the
continuous ideal profile at late slots. Weighted Cesàro averaging transfers
its squared norm to Haar measure. The uniform finite-prefix power bound
then bounds the joint normalized RMS of (M^L d), for L at least j, by a
fixed constant times that ideal jth norm. First taking the joint limit and
then j to infinity proves the normalized RMS tends to zero. A finite
modification of d costs (O(W_T^{-1/2})). The terminal row Cauchy--Schwarz
estimate and A--M commutation prove the true terminal decay of (M^LAd)
for every jointly diverging T,L; no L=O(T) restriction is used here.

Reindexing finitely many forward shifts leaves, outside a finite head, a
boundary numerator (F(\theta_t)) divided by the **actual** Z_t. Set
(k_t=Z_te_t) and (q=Q^{-1}k). If k is one fixed normalized feature
evaluation, the source projection identity makes q square summable. For
general continuous k, uniformly approximate it by such evaluations. The
identity (Q+Q^*=I+\operatorname{Gram}(f)) gives the ordinary prefix inverse
norm at most 2. Causality transfers that bound to the decreasing weights
(t^{-\delta}) by positive sums of prefix indicators; comparability with
w then supplies one constant independent of T. Sending T to infinity before
the approximation error to zero proves
(\|q\|_w/\sqrt{W_T}\to0). Since e=Aq, its terminal propagated contribution
vanishes uniformly over all L, including bounded L.

The original drive is a collocated approximation plus a uniformly small
drive. The first two estimates dispose of the approximation and its boundary.
The still-assumed J bound controls its small remainder uniformly, permitting
the approximation error to tend to zero. Restoring the accepted uniformly
vanishing physical source corrections gives the conditional parent
conclusion. This checks the order of limits and the physical target.

At L=0, (D^{-1}AD^{-1}=I+iH) with H self-adjoint, and its inverse is a
contraction. This proves only that special case of J. Neither the weighted
power estimate nor accretivity provides the general-L bound. The reduction
also does not claim J is necessary for physical convergence. The exact
independent finite certificate checks reindexing, actual row denominators,
and the source energy identity; it makes no claim about J.
