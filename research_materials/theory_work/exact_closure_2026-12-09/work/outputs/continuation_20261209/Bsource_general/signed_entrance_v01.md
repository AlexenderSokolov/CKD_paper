# Actual signed entrance and a local limit theorem for nonperiodic kernels

Author `/root/research_bsource_general`. New author theorem for B3.3-paths/B3.4/B3.6, awaiting nonauthor review. The starting pair, conservative real AR(2), and arbitrary SPD metric are fixed. There is no Diophantine assumption except in the last section. This theorem supplies signed lower bounds for general infinite orbit closures, including rotating targets with no DC.

Keep the pressure P(t) and S(c) of `nonconvolution_pressure_v01.md`. Write N=T−1, w_i=G^{1/2}z_i, u_i=||w_i||², k(d,e)=exp(−||d−e||²/2)∈[a,1], a=exp(−2M²)>0. Use a compact query set consisting of the actual orbit closure in whitened coordinates. Write b_i=e^(−u_i/2)(y_i−r_i*) in the actual output space. All b_i are bounded by the source projection estimate. If the orbit is nonzero the first nonzero b_s occurs at s=2 or 3, by the physical termination theorem.

For x>0 define functions on the query set by

    f_0=1,   F_0=0,
    f_i(d)=f_{i−1}(d)+x k(d,w_i) f_{i−1}(w_i),
    F_i(d)=F_{i−1}(d)+x k(d,w_i)[F_{i−1}(w_i)+b_i].               (1)

At endpoint d=w_T, f_N is the generating polynomial of every subset of [1,N] with one extra k-edge from its last selected site to d and with empty weight one. F_N uses the same weights times b at the first selected index, with empty contribution zero. Thus e^{u_T/2}[x^L]F_N(w_T) is exactly g_T(L)=(H^L(y−r*))_T for L≥1. No free amplitude or row norm has been substituted for this identity.

## The theorem

The quotient F_N(d,x)/f_N(d,x) tends exponentially, uniformly in the query d and locally uniformly in complex x near every positive real point, to a vector E(x) independent of query. E is real analytic on (0,∞) and not identically zero on any nonzero physical orbit. Its zero set on this interval is discrete. It is effective away from ambiguous equality with zero, given effective system data, the kernel bounds above and a bound on the b_i.

The pressure P is real analytic, with P''(t)>0 and P'(R)=(0,1). For fixed 0<c<1 let t_c be the unique P'(t_c)=c. For any integer L=L(T), L/T→c, take t_N to be the unique real number making the mean under f_N(w_T,e^{t_N}) equal to L (N sufficiently large), and set V_N=∂_t² log f_N(w_T,e^{t_N}). Then t_N→t_c, V_N/N→P''(t_c)>0 and

    g_T(L) = e^{u_T/2} [ E(e^{t_c})+o(1) ] D_N,
    D_N = f_N(w_T,e^{t_N}) exp(−Lt_N)/sqrt(2π V_N).               (2)

The bracketed vector has norm tending to ||E(e^{t_c})||; the o(1) need not be relative if E=0. The scalar D_N is computed entirely from a *positive* transfer and its first two derivatives, without using any physical labels, signed coefficient, or depth-L residual. Its exponential rate is S(c). Whenever E(e^{t_c})≠0, S(c)>0 implies divergence of actual error at every late slot, S(c)<0 implies convergence, and at S(c)=0 physical convergence on the specified path is equivalent to D_N→0. The same equivalence holds for every L/T→c with this nonzero amplitude. The all-system positive-side conclusions consequently cover all but a discrete set of slopes in every compact interior interval. If S(c)<0 there is unconditional convergence by the pressure upper theorem. For the prescribed floor L=⌊cT⌋ and polynomial divisors on the actual closure, the critical equality S(c)=0 gives convergence for all amplitudes.

## Real contraction, analytic continuation, and nonzero physical input

Fix any positive fugacity x_0, abbreviate the corresponding real f_i by f_i^0, and set p_i(d)=x_0 k(d,w_i) f_{i−1}^0(w_i)/f_i^0(d). The subset formula gives sup f_i^0/inf f_i^0≤1/a (only the last edge changes). Thus

    0<δ:=x_0 a²/(1+x_0 a²) ≤ p_i(d) <1,    inf f_i^0≥(1+x_0 a)^i.

The Markov map T_i h(d)=(1−p_i(d))h(d)+p_i(d)h(w_i) contracts the oscillation norm osc h=sup_{d,e}||h(d)−h(e)|| by 1−δ: subtract the common mass δ at w_i from all its probability kernels and compare the remaining convex combinations. This holds for complex-valued functions as well, by integrating the difference against the product of two probability measures. Work on functions anchored to one fixed d_0, where oscillation is a norm and sup ≤osc. All the constants below can be uniform over x_0 in any fixed compact positive interval.

To see why the complex bounds are uniform in time, set x=x_0 exp z, use the relative normalized array

    d_i(d)=(f_i(d,x)/f_i^0(d))/(f_i(d_0,x)/f_i^0(d_0)).

Starting from d_0(·)=1 (the index-zero array), its update consists of forming D_i(d)=(1−p_i(d))d_{i−1}(d)+exp(z)p_i(d)d_{i−1}(w_i), then dividing by D_i(d_0). At z=0,d_{i−1}=1 its derivative in the input array contracts anchored oscillation by 1−δ. Uniform continuity of that derivative near (0,1) is quantitative: additions, multiplication by coefficients bounded by exp(|z|)+1 and division by a scalar bounded away from zero have uniform first and second derivative bounds in the oscillation plus anchored-value norm. For clarity, |D_i(d_0)−1|≤exp(|z|) ||d_{i−1}−1||∞ + |exp z−1|; the linear operator before division has supremum norm ≤1+|exp z−1|. The derivative of division is h/D−D_i h(d_0)/D². These formulas bound its difference from the derivative at (0,1) in anchored oscillation by C(|z|+osc(d_{i−1}−1)), with an absolute C on |z|,osc(d_{i−1}−1)≤1/10. Take a sufficiently small ball so this is ≤δ/2, then |z| small enough that the displacement of 1 fits inside (δ/2) times its radius. Induction keeps all normalized arrays near 1 with osc(d_i−1)=O(|z|/δ), all denominators nonzero. The factors D_i(d_0) stay near one. Consequently log f_N(d,x_0 exp z) has an analytic branch with absolute value O(N+1) on a fixed z-disk (sum of N logs of these factors, the real base log, and a bounded endpoint log). In particular every fixed-order derivative is O(N+1).

For the signed quotient h_i=F_i/f_i, (1) gives the complex update

    h_i(d)=(1−p̃_i(d))h_{i−1}(d)+p̃_i(d)h_{i−1}(w_i)
                  + p̃_i(d)b_i/f_{i−1}(w_i,x),

where p̃_i differs from p_i by O(|z|/δ) uniformly, by the normalized arrays. The complex Markov part still fixes constants and contracts oscillation by ≤1−δ/2 after shrinking z: subtract h(w_i) before estimating the perturbation. By shrinking again, inf_d |f_i(d,x)|≥C λ^i for some λ>1. Indeed the real lower bound has base 1+x_0a, whereas each complex normalization factor relative to it is at least 1−C'|z|/δ. The added term therefore has sup ≤C''λ^{−i}||b_i||. The oscillation tends to zero exponentially by the inhomogeneous geometric recursion, and |h_i(d_0)−h_{i−1}(d_0)| is bounded by a fixed multiple of the previous oscillation plus that added bound. Summation yields the asserted exponential convergence and analyticity of E. For real x the proof directly supplies tail bounds by geometric series using δ,1+x a, and sup ||b_i||; no complex extension is required to compute E on positive reals with prescribed absolute accuracy.

To prove E is nontrivial, choose the first s with b_s≠0. At real x let W_j denote the partition mass of subsets with first selected index j, with final query d fixed. For j>s, inserting mandatory s and any subset of the j−s−1 intervening sites before j, into any path starting at j, shows W_s≥x a(1+x a)^{j−s−1} W_j. Consequently Σ_{j>s} W_j/W_s≤(1+x a)/(x a)^2. For any fixed x, W_s/f_N has a strictly positive uniform lower bound when N≥s: conditional on every other site, the odds of selecting a site are in [x a²,x/a], by the deletion/insertion edge ratios also with the extra terminal edge. Thus any prescribed first s-bit pattern has probability at least min(x a²/(1+x a²),a/(a+x))^s, by iterated conditioning. Take x large enough that sup||b_i||(1+x a)/(x a)^2<||b_s||/2. The projection in the direction b_s of F_N/f_N is then bounded below by that positive pattern probability times ||b_s||/2. Passing to the limit proves E(x)≠0 there and hence discreteness of its common zeros. This argument uses the actual first nonzero physical vector, even on a signed zero-DC orbit.

## Aperiodic local central limit at a fixed density

By the positive-chain interpretation a Z_N≤f_N(d,x)≤Z_N (including the harmless empty term). Consequently N⁻¹log f_N(d,e^t)→P(t) locally uniformly on the real line by the pressure paper, for the true query d=w_T as well. The complex log bound proved above promotes this to convergence with all derivatives on smaller real neighborhoods: bounded analytic functions on a disk have compact subsequences by Cauchy's estimates and equicontinuity, and unique analytic continuation from the real interval identifies every limit. This also proves that P is real analytic.

For real x in a positive compact interval consider the measure on subsets proportional to their f_N weights. Its count K has mean ∂_t log f_N and variance V=∂_t²log f_N. Its characteristic function obeys a uniform bound even after the bounded actual mark at the first index is included:

    |E_phys[ mark exp(iφK) ]| ≤ C exp(−c_1 N sin²(φ/2)),          (3)

with mark=1 or b_first (zero if empty for the latter). To prove (3), partition into disjoint triples and regard the middle sites as possible independent Bernoulli variables. Reveal every site other than these middles. Whenever both flanking sites are occupied, the conditional middle-site weight only changes its two local edges and its own fugacity. It is independent of all other such middles and of the remaining middles, conditional on the revealed sites. Its Bernoulli parameter lies between fixed bounds in (0,1) by the insertion odds. It cannot alter the first selected index, since its left flank is occupied. Conditional integration gives the bound C(1−c_2 sin²(φ/2))^J for J successful triples, with constants uniform also in the endpoint query. The unrevealed marginal probability that any designated pair of flanks are both occupied, conditional on earlier such successes or failures, is ≥(x a²/(1+x a²))² by sequential use of the single-site conditional bound. Repeated conditional expectations thus bound the mean by C(1−c_3 sin²(φ/2))^{floor(N/3)}, proving (3), with a fixed prefactor absorbing small N. For mark=1 this proof uses prefactor one before the power; expansion at zero gives V≥c_4 floor(N/3). Combined with derivative convergence, P''>0 on R. Single-site odds bound P'(t) between x a²/(1+x a²) and x/(a+x), proving its full range and the convergence of the bounded finite optimizers t_N.

For the coefficient integral at x=e^{t_N} use frequency φ∈[−π,π], centered by exp(−iLφ). The third derivative bound gives

    log f_N(d,e^{t_N+iφ})−log f_N(d,e^{t_N}) =
                 iLφ − V_N φ²/2 + O(N |φ|³).

The signed normalized function additionally includes h_N(d,e^{t_N+iφ}), tending to E(e^{t_c}) on the φ=O(N⁻¹/²) central scale. After rescaling by sqrt(V_N), (3) gives an integrable Gaussian majorant even outside the complex normalization disk. The circle integral gives (2). The positive coefficient has the same equivalent with E replaced by 1. P(t_c)−ct_c is its exponential rate by the finite optimizer convergence. The physical residual r* is added only at the end, using its known all-slot convergence to zero. For an effective real system, f_N and its first two derivatives are finite positive polynomial operations, the finite optimizer is isolated by strictly increasing mean and single-site bounds, and E is enclosed by its explicit geometric real tail. Equality of a general black-box real analytic amplitude with zero is not asserted decidable.

## Bounded pressure fluctuations at polynomial divisors

We give details of the critical-slope improvement. Write θ_i for the phase of slot i on the compact orbit and, in absolute phase coordinates, let the query variable d range over w(ψ) for real ψ. At each step, the normalized positive shape is obtained by a positive linear map f↦f+xk(·,w_i) f(w_i). Two solutions over the same block which started from shapes in [a,1/a] and were normalized to have value 1 at one fixed query have ratios uniformly in [a²,a⁻²]. Their ratio evolves by the real Markov maps above, hence after n common steps its oscillation is ≤2a⁻²(1−δ)^n (take a smaller fixed δ if the baseline started from an arbitrary shape in [a,1/a], since its max/min remains ≤a⁻²). It follows that the log increments

    J_i = log f_i(w_{i+1},x)−log f_{i−1}(w_i,x)

differ by at most C(1−δ)^n when two past histories have n common immediately preceding steps (the bounded positive ratio at both evaluations enters, and one further convex update preserves its range). Taking longer backward histories from the constant shape produces a uniform limit J(θ_i) depending only on the endpoint phase. Along a true forward prefix,

    log f_N(w_{N+1},x) = Σ_{i=1}^N J(θ_i) + O(1),                (4)

uniformly in N and initial phase. The bounded error follows by summing the exponential increment discrepancies; the initial constant function equals one.

Here J is analytic in the continuous phase coordinates. To verify uniform complex bounds, translate the *entire* finite history and the query coordinate by the same phase variable ξ. Parameterize queries by real ψ, with state w(ψ+ξ); evaluation at the i-th slot is then at fixed real ψ_i. Relative to any real ξ_0, the perturbation multiplies the edge k(w(ψ+ξ_0),w(ψ_i+ξ_0)) by exp(O(|ξ−ξ_0|)) uniformly in history and ψ, since w is a trigonometric polynomial on a fixed compact strip. Repeat the normalized-array calculation above with exp z replaced by these query-dependent multipliers close uniformly to 1. It gives normalized complex shapes uniformly near their real values, bounded away from zero. The ratio defining each increment consists of one such local normalization and a ratio of normalized shapes at two queries, so J_i has a uniformly bounded analytic continuation on a uniform phase strip, independent of history length. Uniform convergence for real phases, uniqueness and compactness of bounded analytic families give an analytic limit J on a smaller strip. This argument works component by component for a finite group factor. Alternatively use the full ambient torus rotation with every starting phase; the normalized-shape proof is uniform on it, even where a slice has a smaller orbit closure.

Assume an effective representation of the orbit phase group (or of the ambient group with merged characters) such that every nontrivial temporal character satisfies |1−χ(ω)|⁻¹≤D(1+|h|)^σ. The Fourier coefficients of J decay exponentially. Summing its nontrivial modes along the orbit now gives a bounded discrepancy uniformly in N by absolute convergence of Σ 2|Ĵ(h)|D(1+|h|)^σ. The mean is P(log x) by (4) and the pressure theorem. Therefore log f_N(w_T,x)=N P(log x)+O(1) at any fixed positive x. Taking x=e^{t_c} at S(c)=0 and L=⌊cT⌋ yields f_N(w_T,x)x^{−L}=O(1). The unsigned characteristic-function bound (3) controls its coefficient by C/sqrt(N) times this quantity even without centering. Thus g_T(L)=O(T⁻¹/²) for every physical signed target at this critical equality. The total physical residual tends to zero; a pointwise T⁻¹/² bound for its separate fixed-point term is not needed.

## Remaining distinctions

For arbitrary small divisors (2) gives a label-independent positive finite-partition criterion at the critical density when E is nonzero, with no unjustified assertion of bounded phase discrepancy. The analytic zero slopes, if any, have no proved positive-side lower bound here on general infinite orbits. Fixed periodic systems have their separate exact decision. Small-density fugacities tending to zero leave the compact intervals used by the contraction and the signed local limit theorem; this proof does not settle the missing infinite-orbit logarithmic or sublinear-power lower bounds.
