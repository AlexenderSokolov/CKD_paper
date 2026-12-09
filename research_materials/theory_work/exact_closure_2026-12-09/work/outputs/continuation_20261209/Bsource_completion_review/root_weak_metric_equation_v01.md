# Independent equation review: the fixed weak-metric all-powers theorem

Reviewer `/root`; author `/root/research_source_04`. **PASS, precisely for the submitted physical family and schedules.** The original parents remain partial. This review does not assert any all-metric or all-Liouville theorem.

## Exact physical identity

The ordered update (P_j f=f+x k(\cdot,j)f(v_j)) marks the first selected historical index, including the empty term evaluated at the query. Gauge conjugation of the strict actual source matrix is (H_{tj}=e^{u_t/2}k_{tj}e^{-u_j/2}). Expanding (1/(1+x)) gives exactly the alternating partial sum through depth (L), including all lower powers and the empty term. Consequently this argument addresses the original physical residual directly, not the unsigned partition or just the transient.

## Uniform small-activity entrance

The complex total-variation ball is legitimate because the moving complex shift is applied to kernel and test values, while the supporting Dirac masses remain on a fixed real base circle. A finite update has mass one. For two inputs of mass one, subtracting the constant part of (k) gives (|m(\mu)-m(\nu)|\le C_\rho g\|\mu-\nu\|\). The displayed difference formula is exact. Choosing the angle sector and (g) first, then a sufficiently small fixed activity ceiling, gives a uniform invariant ball and a factor (1-b|x|). Composing backward over the shared history gives terminal error (O(e^{-bN|x|})). Locally uniform convergence justifies analyticity of scalar evaluations; no analytic motion of Dirac masses in variation norm is needed.

The half-turn symmetry makes (D) even and (h,R) odd. Thus both cohomology inversions have zero mean. The fixed Diophantine polynomial loss is summable across each positive strip-width loss. First (R=O_\alpha(x)) on the intermediate strip; a second inversion gives the real-line leading term (x e^{2\pi i(v+\alpha)}/(1-e^{2\pi i\alpha})+O_\alpha(xg+x^2)). Its complex modulus is uniformly nonzero at every real initial phase when the fixed (g) is chosen sufficiently small. Cauchy's estimate on a relative activity disk gives the necessary logarithmic derivative bound. Only two strip losses occur; they do not accumulate with (N) or (L).

## Conditional characteristic estimate

Single-site insertion odds lie in the stated fixed multiples of (x), even after partially conditioning on other sites, by conditional expectation of the all-other-sites odds. For a middle block of length (lceil1/x\rceil), the empty and singleton probabilities have uniform positive lower bounds when both outside flanks contain a site. Successful middle blocks are independent after revealing their outside sites: the nearest occupied flanks fix the two boundary edges and isolate the chain factors. Their first-index mark cannot change, since an occupied left flank precedes each of them. Reveal unsuccessful middle blocks as well before integrating successful ones.

Flank success events need not be independent. The uniform conditional lower bound for two occupied flanks, given any preceding disjoint success/failure events, supplies the required induction for the generating function of their count. This establishes the exponential characteristic estimate with a bounded mark prefactor. For the unmarked polynomial the prefactor is exactly one; its second-order expansion gives (V\gtrsim Nx). The rounding loss in the number of triples is absorbed because (Nx\to\infty). The analytic logarithm on a fixed relative activity disk gives all needed upper cumulant bounds (O(Nx)), hence (V\asymp L).

## Signed coefficient and its range

Toggle odds locate the positive optimizer at (x\asymp L/N\to0). On the central arc, divide the physical mark by the nonzero value (R(\theta,x)/(1+x)). Its logarithmic derivative is bounded relatively; finite-terminal error is negligible because (e^{-bL}/x\to0) follows from (L/\log T\to\infty). The characteristic estimate supplies an integrable Gaussian majorant after scaling by (sqrt V). On the complementary fixed arc, the marked estimate supplies (O(\sqrt L e^{-cL}/x)=o(1)). These bounds justify the relative complex coefficient equivalent, so no later signed cancellation has been omitted. Its magnitude is at least a fixed multiple of (x^{1-L}/\sqrt L\to\infty).

The conclusion is all-slot divergence for each fixed Diophantine rotation, each fixed permitted metric scale, every initial phase, and every integer schedule (log T\ll L\ll T). The constants may depend on the fixed rotation and metric. The proof neither lets the metric vary with (T) nor applies to an arbitrary physical target.

## Independent finite implementation

`root_weak_metric_independent_v01.py` uses a sixth-turn physical AR(2) with exact Laurent Gaussian weights, a forward polynomial transfer, and separate direct powers of the actual source matrix. The rational coordinate basis is ((1,\sqrt3)). It checks 190 signed coordinate identities, 285 actual Gaussian gauge identities, 75 polynomial coefficients, and 64 two-middle-block conditional factorizations with their signed marks. This differs from the author's subset enumeration and normalized backward implementation. The periodic finite example checks algebra and factorization only; the infinite Diophantine theorem follows from the analytic proof above.
