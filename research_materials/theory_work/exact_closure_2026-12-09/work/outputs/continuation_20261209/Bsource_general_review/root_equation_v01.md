# General actual-metric source packet: independent equation audit

Reviewer: `/root`. Author excluded: `/root/research_bsource_general`.
Date: 2026-12-09. Verdict: **PASS for the six stated subtheorems**;
the three original parents B3.3-paths, B3.4 and B3.6 remain PARTIAL.
The companion JSON binds the exact manuscripts, dependencies and computations.
This is a mathematical audit of the original source update, true physical
labels and zero initialization; it does not infer necessity from a norm bound.

## 1. Uniform unsigned pressure and its physical scope

The Gaussian gauge telescopes on each selected chain. For the symmetric edge
kernel (a\le k\le1), joining two nonempty chains costs a factor between a and
1, so the almost multiplicative partition bounds hold coefficientwise. The
pressure error is at most (-\log(a)/b) per block of length b. Averaging over all
b offsets is essential: using only the b-step orbit would incorrectly assume
that the b-step rotation is ergodic on the original closure. The manuscript
uses the valid all-offset argument.

For fixed interior density, the finite-block exponential tilt stays in a
compact interval independent of block length. This follows from the one-site
insertion bounds (a^2\le W(E\cup\{j\})/W(E)\le1/a), rather than a guessed
uniform central limit theorem. At fixed b the positive probabilities of block
cardinalities 0 and 1 provide the required lattice characteristic-function
bound. The triangular local limit estimate and the joining error give

\[
S(c)=\inf_t(P(t)-ct).
\]

Deleting omitted sites from the fully occupied chain changes log weight by at
most (2(-\log a)(N-L)); hence the stated endpoint estimate and unique crossing
follow from concavity and the strictly negative full-chain mean for a
nonconstant orbit. The signed physical upper bound uses absolute values only
for sufficiency. The lower bound explicitly retains a nonnegative physical
projection and excludes early negative contributions. It is not applied to
general zero-DC labels. The nonconvolution example has a true constant
coordinate and the displayed metric and conservation witness; it is not a
synthetic forcing vector.

## 2. Periodic signed paths, including exceptional slopes

The period-block generating matrix has entries (q_{ij}) below the diagonal
and (zq_{ij}) on and above it, divided by (1-z). This indexing agrees with
strictly past labels and the nilpotent physical recurrence. Perron projection
gives the signed entrance (lV=H(lY)/((1+H)(1-z))). Under (z=v^p), diagonal
conjugation reduces the leading matrix to a weighted cycle. The first nonzero
physical label then has a unique lowest power of v in (lY), proving that the
entrance is not identically zero.

In the low-density saddle, the finite Taylor row filter removes competing
Perron projection errors. Its relative error is (O((1-s)^{K-h_0})), with
(K>h_0+1). This is the crucial protection for arbitrarily small positive
logarithmic slopes; a bare exponentially decaying subleading eigenvalue would
not justify that whole range. Constant-depth plateaus on the actual floor
paths contain the finite filter, so a diverging filtered value proves a
diverging physical slot, not necessarily divergence at every slot.

For a fixed interior linear slope, the positive saddle is nondegenerate. At
the unique zero of S the usual (N^{-1/2}) prefactor gives convergence even
when the physical amplitude vanishes. The first nonzero amplitude derivative
has finite order. The odd-order next term depends affinely, with nonzero
slope, on the floor offset; irrational slopes therefore retain a divergent
subsequence on the positive-pressure side. Exceptional rational subsequences
are encoded by the constant term of the stated rational matrix resolvent.
The selected algebraic branch, its true singularities and Puiseux exponents
give the coefficient-to-zero criterion. This is an effective decision only
with the specified exact ordered-field and algebraic-extension interface.
An interval oracle for arbitrary real input does not supply that interface.

## 3. Signed entrance and the actual local limit

The recursions for f and F insert a selected site with the correct first-site
physical mark (b_i=e^{-u_i/2}(y_i-r_i^*)). Their ratio has a common positive
Markov mass, so its oscillation contracts uniformly near each fixed positive
tilt. Anchoring the complex normalized array removes the constant direction;
the remaining derivative is contractive. Uniform division bounds then give
a complex neighborhood independent of prefix length. Summable forcing yields
an analytic, query-independent entrance E and exponentially small remainder.

The first nonzero physical entrance mark occurs at slot 2 or 3. Its insertion lower
bound beats the entire later-mark tail at a sufficiently large fixed tilt,
which proves that E is not identically zero. This step correctly uses the
physical initialization, rather than positivity of all marks.

For the characteristic function, expose disjoint triples except their middle
sites. Occupied flanks leave an independent Bernoulli middle and cannot change
the first selected mark. Uniform conditional odds and the tower property give
the global Gaussian characteristic bound, including for bounded signed marks.
It supplies both positive variance of order N and control away from the
central saddle. Analytic log partition derivatives are O(N). These facts
justify the displayed local limit and the positive saddle quotient reduction
when E is nonzero. Under polynomial divisors the analytic local pressure
increment has bounded Birkhoff discrepancy. The critical upper bound is then
O(N^{-1/2}) without assuming a nonzero entrance. No critical conclusion for
unrestricted small divisors is imported from this argument.

## 4. Vanishing entrance at a positive linear pressure

At a finite-order entrance zero, the Edgeworth expansion has the displayed
Hermite factors and cumulant signs. The global characteristic bound controls
the omitted tails, and analytic cumulants control the uniform central
remainder. If the centered offset divided by the standard deviation were
unbounded, the exact tilted entrance would still have only a polynomial
loss, contradicting exponential suppression. In the bounded-offset case,
simplicity of the Hermite zeros and bounded one-step changes force a single
eventual root branch. The refined offset relation implies

\[
\Delta L-\Delta\mu_N\longrightarrow0.
\]

The continuous limiting increment must consequently be 0 or 1 on each
connected component. Its mean is c. With p components this forces (pc\in
\mathbb Z). Thus the theorem for (pc\notin\mathbb Z) is justified, including
all interior slopes on a connected closure. The exceptional mixed-component
slopes are explicitly left unresolved when the entrance vanishes.

## 5. Every fixed positive logarithmic slope under polynomial divisors

The exact binomial summation identity follows by applying the forward
difference to (\binom{t-1}{n}g(\theta_t)); the shifted correction terms cancel
and the lower endpoint is retained. Each nonmean cohomological inversion
raises the defect. For a fixed retained defect m, at most m such inversions
occur, so their constants depend on m while the exponential base in the
depth can be chosen independent of m. This distinction is needed to choose m
after the logarithmic slope c is specified.

The physical dual test is (y^\dagger=y/\kappa). Positivity of the Fock Haar
operator gives a strictly positive leading moment bounded below by a fixed
positive base to the Lth power. A smooth signed test cancels the finitely many
lower inverse-power moments. Summation by parts and the polynomial divisor
bound give an arbitrarily high fixed polynomial remainder in the plateau
position. Choosing (m>c\log(A/\lambda_0)+1) makes that remainder smaller than
the true leading moment. Every late dyadic window has a constant-depth
plateau of proportional length. The result is therefore a diverging physical
slot in every such window, for each fixed c>0. It is not an all-slot claim.

## 6. A positive range of sublinear powers

The exact finite expansion has polynomial degree at most L in the slot
variable. Charging each cohomological inversion to a defect bounds the total
analytic norm by (C^L(L+1)^{D_0L}). The finite-difference functional kills all
lower polynomial degrees and leaves (s^L) times the positive physical Haar
moment. In a monomial of degree at most L, at most L independent box variables
are used. At least ML unused boxes thus provide the required character
suppression. Positivity of the expanded polynomial coefficients gives the
stated absolute bound without a missing factorial.

The actual power-path plateau has length of order T/L; fitting the boxes and
the Lth difference gives (s\asymp T/L^2). The ratio of error to signal is at
most

\[
\left[C L^{D_0+1+M(\sigma+2)}/T^M\right]^L.
\]

For (0<\beta<1/(\sigma+2)), choose a fixed M large enough to make this tend
to zero. The admissible exponent is taken nonnegative: any available divisor
bound may be enlarged to (\max(\sigma,0)). Then s tends to infinity and the
physical lower bound diverges. Neither the endpoint nor the larger general
nonperiodic power range follows. Finite periods have the separate all-power
classification in §2.

## 7. Independent computation and unchanged parent limits

I read both author certificate programs and both independently implemented
reviewer programs, then reran all four. Each reproduced its frozen JSON byte
for byte. The independent four-by-four Perron enclosure uses integer power
iteration and determinant derivatives, not the author's two-by-two square
root and logarithm expansion. It certifies (0.604<c_*<0.605) for the actual
anisotropic four-cycle and checks 420 physical terminal values. The other
independent calculation uses a different, nonconvolution, zero-DC period-three
orbit and verifies the signed filter through depth 6 and slot 113. These
finite computations check the algebra and certified example; the infinite
claims rely on the analytical arguments above.

Unrestricted nonperiodic small-divisor low-density necessity, the uncovered
power interval, exceptional mixed-component signed zeros, general critical
evaluation, and matched-row necessary-rate comparisons remain outside this
acceptance. There are no unresolved defects within the six accepted scopes.
