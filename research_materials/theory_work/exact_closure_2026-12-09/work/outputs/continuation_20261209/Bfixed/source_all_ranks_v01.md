# BP.3. An effective physical fixed-point tail at every finite frequency rank

Author: research_bfixed. Original BP.3 contract SHA-256 `3839df321075dc40f09eb0eb2aafd155de5cdb002ec41429ec122f012269fafe`, registry `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`. New author theorem, pending two independent nonauthor audits. The proof does not use a gap estimate for the input rotation.

## 1. Finite-window theorem

Use period-one coordinates. Let the base be X_r = (R/Z)^r × Z/p, and the step (α,1). The functions w_a(x) are real on real x, take values in R^m, and are trigonometric polynomials supported on |h|_∞ ≤ J. Assume the sum of Euclidean norms of their Fourier coefficients is at most C on each component. Enlarge C,J to at least one. α is arbitrary, including exact resonances. Define

    ν_a(x) = exp(-w_a(x)ᵀw_a(x)/2) Φ(w_a(x)),   P = I - νν*.
    F_n(θ) = || P(θ-nω) ... P(θ-ω) ν(θ) ||,    ω=(α,1).       (1)

For fixed m,r,C there is an effective polynomial upper bound N_r(X), where X=max(2,p,J,1/e) and 0<e≤1, such that

    sup_{θ∈X_r} F_n(θ) ≤ e   for every integer n ≥ N_r(X).       (2)

The supremum includes every endpoint on every coset. Constants may depend on the indicated m,r,C. The polynomial is a sufficient bound, with large exponents. We prove this for general trigonometric polynomial state maps. A perturbed map/rotation enters only in bounding a *finite product*; the final AR trajectory and its actual metric remain those of the problem.

### Physical specialization

Take w(x)=G^{1/2}z(x) and the actual real adjacent-state AR(2) parametrization from [B2 §§2–4](../../theory/B2.md). One may take the full ambient torus in those coordinates, even for commensurate frequencies, including the negative-one cosine as a separate coordinate if present. No relation oracle is needed by (2). A finite C comes from the sum of the norms of the displayed coefficients, and M=C bounds the real whitened states. Choose B_*≥exp(M²/2)||[A_1 A_2]G^{-1/2}||_F. The actual zero-initialized source, with physical y_t=Bz_t and T−1 revealed labels, gives

    ||r_T^*|| = ||W_g P_1 ... P_{T-1} Φ(w_T)|| ≤ B_* F_n(θ_T)
                  (0≤n≤T−1).                                    (3)

Here older projections on the left are contractions, and F_n is nonincreasing at each fixed endpoint. Thus choose a rational 0<e≤1 with B_*e<ε−δ (0<δ<ε). Then T_0=1+N_r(max(2,p,J,1/e)) works for *every* later prefix. If the trivial bound B_*≤ε−δ is already certified one can take T_0=1, including zero targets. No observable projector or rank assumption about the physical target occurs in (3).

## 2. Two finite Hilbert-space bounds

Let a forward window of n+1 unit directions have sampling matrix E (rows ν_i^*), H=EE^*, Q=tril(H) including the diagonal. Q+Q^*=I+H, hence ||Q^{-1}||≤2. The i-th row of Q^{-1}E is ν_i^*P_{i-1}...P_1, by the source recursion. Orthogonal projection energy telescopes to ||Q^{-1}Ev||²≤||v||². Split the Fock input into degrees ≤k, of dimension d_k=binom(m+k,k), and the complement. Each individual row of E has squared high tail ≤τ_k²=min(1,exp(C²) C^{2(k+1)}/(k+1)!). This follows from the exponential Taylor series. The low-degree contribution to ||Q^{-1}E||_HS² is at most d_k, and the high-degree contribution at most 4(n+1)τ_k². Averaging the starting phase over Haar probability, translation invariance and F_{i-1}≥F_n at each same endpoint give

    ∫ F_n² ≤ I_n(k) := d_k/(n+1)+4τ_k².                         (4)

This proof requires no ergodicity.

For sensitivity fix any forward product of n factors and a unit vector. Denote its input just before step i by v_i, its measurement by b_i=<ν_i,v_i>; the sum of |b_i|² is at most 1. For any integer lag l,
    
    (sum_{i≤n}|<ν_{i+l},v_i>|²)^{1/2} ≤ 2(1+|l|).               (5)

Inside the window write the measurement as b_{i+l} plus inner products with the |l| successive increments ±b_jν_j, between the two pre-update states. Taking absolute values and the triangle inequality in ℓ² gives at most 1+|l| on the inner indices. At most |l| outside indices contribute at most 1 each in squared norm; the displayed bound follows (also for |l|>n). The reversed product against any unit terminal test satisfies the same statement with the lag sign reversed. These statements apply to the backward ordered factors in (1).

Suppose the derivative of ν in a single phase coordinate can be approximated uniformly by a temporal filter,

    sup_θ ||∂ν(θ) − Σ_{l=0}^{q-1} c_l ν(θ+lω)|| ≤ Δ.            (6)

For the sequence of the forward or reverse propagated tests from (5), the ℓ² norm of measurements against ∂ν_i is at most 2q||c||_1+√n Δ; complex coefficients are allowed by complexification of the real data. In a differentiated product use P_i'=−ν_i'ν_i^*−ν_i(ν_i')^*. The first part pairs the usual forward energy sum with derivative measurements in reverse, the second part does the converse. Cauchy–Schwarz bounds the derivative of every scalar matrix element by 2(2q||c||_1+√n Δ). Differentiating the initial ν(θ) costs at most 2πJC, since ||ν'(θ)||=||w'(θ)|| using <ν(w),ν(v)>=exp(−||w−v||²/2). This bounds the coordinate Lipschitz constant of F_n by

    D_n = 2πJC + 4q||c||_1 + 2√n Δ.                              (7)

If this holds in each coordinate, averaging over an endpoint cube of radius h≤1/2 gives

    sup F_n ≤ r D_n h + sqrt( p I_n(k)/(2h)^r ).                 (8)

## 3. Separated low temporal frequencies

Let s≥2 be an integer. List all D=p(2s+1)^r modes (h,k) with |h|_∞≤s and k∈Z/p; their temporal multipliers are λ=exp(2πi(h·α+k/p)). Suppose distinct listed modes have multipliers separated by at least g>0 in chord distance. Choose q=ceil(4D/g)+1 and V_{i,l}=λ_i^l, 0≤l<q. VV^*/q has unit diagonal and off-diagonal absolute value ≤2/(qg). Its least eigenvalue is ≥1/2 by the row-sum bound. In coordinate j, interpolate d_i=2πi h_j by c=V^*(VV^*)^{-1}d. Then Vc=d and

    ||c||_1 ≤ √q ||c||_2 ≤ √2 ||d||_2 ≤ 9s√D.                    (9)

All low spatial/torsion modes of the error in (6) vanish exactly. This comparison is for proof; the final sufficient integer does not require deciding separation at equality.

For |Im x_j|≤1/(2πrJ), the entire extension of w has Euclidean Hermitian norm ≤exp(1)C, and the bilinear continuation of normalized ν has Hermitian Fock norm at most H_C=exp(exp(2)C²). Indeed |exp(−wᵀw/2)|≤exp(||w||²/2) and ||Φ(w)||=exp(||w||²/2). Fourier shift on the polydisc strip gives ||ν̂(h,k)||≤ H_C exp(−|h|_1/(rJ)); the finite component DFT is a probability average. Thus in all coordinates

    Δ ≤ p H_C Σ_{|h|∞>s} (2π|h|_1+||c||_1) exp(−|h|_1/(rJ)).
                                                                    (10)

On s≥J², this is ≤ const(r,C) p(1+||c||_1)(1+J)^{r+1} exp(−√s/(2r)). Split the exponential into halves and sum a geometric series and its first moment in each coordinate, using (1−exp(−1/(2rJ)))^{-1}≤1+2rJ. For example an admissible constant for the nonexponential factor in (10) is H_C (2+4r)^{r+1}(1+4πr). This also bounds the case of small J.

## 4. Near resonance lowers the number of continuous coordinates

If two distinct modes in the list have chord distance <g, their difference is (h,k), |h|∞≤2s. When h=0 and k is nonzero the chord is at least 4/p (if p≥2). We shall take g<1/p, so h≠0. Choose a coordinate with |h_j|≥1. Alter α_j only, obtaining β with h·β+k/p an integer and ||α−β||∞≤g/4, since |1−exp(2πit)|≥4dist(t,Z). This includes exact resonance. Compare products at the same endpoint in the same original map. The real unit feature is 1-Lipschitz as a function of its whitened state. For the slot i steps back the change of the feature norm distance is ≤2πJC i||α−β||∞ by the single changed coordinate. Norm distance between projections is at most twice that of their defining vectors. Telescoping contractions gives

    |F_n(θ;α)−F_n(θ;β)| ≤ 4π JC n² g  (n≥1).                    (11)

Write d=gcd of the coordinates of h, so 1≤d≤2s. Choose an integral unimodular V with hV=(0,...,0,d) and max entry of V at most (8r(s+1))^r. To see this, eliminate coordinates in pairs by Bézout 2×2 matrices of determinant ±1, each entry bounded by 2s+1 (use the extended Euclidean algorithm including zeros); the intermediate active coordinate is a gcd ≤2s. Multiply at most r such embedded matrices, including a final coordinate swap as needed. Then the last coordinate of V^{-1}β is rational with denominator dividing pd, because d(V^{-1}β)_r=h·β. Along the β orbit contained in a prescribed endpoint coset, this coordinate and the original finite component are periodic with period p'=pd. Use coordinates consisting of r−1 angles and one residue mod p'. On each residue take the appropriate slice of w after θ=Vx plus a fixed offset. This describes the full backward window on that coset. The new functions still have coefficient sum ≤C per component (unit multipliers and summation of merged Fourier coefficients), and degrees bounded by J'=rJ(8r(s+1))^r. All estimates are independent of the fixed offset. A smaller actual period or further exact relations cause no problem.

## 5. Effective polynomial induction

Here are explicit powers and an effective choice of every threshold. Enlarge integer powers and upper constants freely. Let X=max(2,p,J,1/e), using an integer ceiling wherever necessary. The induction builds two positive integers c_r,a_r with N_r(X)≤c_r ceil(X)^{a_r}; they can depend on fixed r,m,C. At each stage introduce an integer s≥s_0 ceil(X)^2. Then p,J,1/e≤√s. The constant s_0 is independent of all three of these inputs and of α.

For r=0, the domain has p equally weighted points. From (4) get sup F_n²≤pI_n(s). Taking n=s^{m+5} bounds this by e² for all sufficiently large s as d_s≤s^{m+1} and τ_s² decays faster than every inverse polynomial. This gives the required effective polynomial.

For r≥1 suppose c_{r-1},a_{r-1} have been obtained already. In the near-resonant case the input X' for tolerance e/2 and the reduced system is at most s^{r+3} for all sufficiently large s: use the explicit p',J' in §4 and 1/e≤√s. Set

    f=(r+4)a_{r-1}+3,     A=2f+5,       g=s^{-A},
    u=A+2r+12,             b=r(u+3)+m+7.                         (12)

For all sufficiently large s we may take n_red=ceil(c_{r-1}ceil(X')^{a_{r-1}})≤s^f. By induction F_{n_red}(θ;β)≤e/2, and (11) is ≤4π C √s s^{2f-A}<e/2. Consequently F_n(θ;α)≤e for every n≥s^f by pointwise monotonicity for the **actual** rotation, with a bound independent of the endpoint. Each endpoint can have its own auxiliary slice.

In the separated case take n=s^b, k=s in (4), h=s^{-(u+3)}. For all sufficiently large s, D≤s^{r+2}, q≤s^{A+r+4}, ||c||_1≤s^{r+3}. Equations (7),(10) then give D_n≤s^u, since exp(−√s/(2r)) beats every displayed fixed power. The first term of (8) is ≤r s^{-3}. The rank contribution to the squared second term is at most s^{1+m+1-b+r(u+3)}=s^{-5} using p≤s, and the factorial-tail contribution is ≤s^{-5} for all sufficiently large s. Thus (8) is ≤r s^{-3}+sqrt(2)s^{-5/2}<e, as e≥s^{-1/2}. Monotonicity extends to every larger n. The case of equality at g belongs to the separated branch unless another pair violates it. The same integer n=s^{max(b,f)} works in both branches, so the implementation never tests real frequencies against g.

For explicit effectivity in the phrase “sufficiently large” above: all subsidiary conditions are finite inequalities comparing a monomial with positive known constant times a smaller power, or such comparisons times exp(−√s/(2r)) or τ_s². They follow by integer arithmetic bounds as follows. Use d_s≤(s+m)^m≤2^m s^m for s≥m. For any desired integer v≥1 use exp(−√s/(2r))≤(2v)!(2r)^{2v}s^{-v}. For s≥2ceil(C²)+2 select an integer t≥2C²+1; successive terms C^{2(s+1)}/(s+1)! decrease by a factor ≤1/2 beyond t. Thus τ_s²≤H'2^{-s}, with H'=exp(C²)2^t C^{2(t+1)}/(t+1)! for s≥t, and 2^{-s}≤v!(log 2)^{-v}s^{-v}. In each estimate take v larger than the sum of the exponents to be absorbed plus 10. Round numerical constants upwards and solve the remaining strict elementary power inequalities with, for example, unit slack. This constructs an integer s_0 such that the displayed induction estimates hold for every integer s≥s_0. Coefficient bounds C can always be enlarged to an integer. With s=s_0 ceil(X)^2 and B=max(b,f) (B=m+5 at rank zero), take c_r=s_0^B and a_r=2B. This closes the induction and proves (2).

The induction's hierarchy matters. How close to resonance suffices is fixed *after* the lower-rank polynomial has been obtained. The longer separated-branch window is chosen *after* that small gap. No polynomial small-divisor condition or simultaneous approximation sequence is assumed.

## 6. All later depths and the overlap with short depths

Using the same original physical prefix set Q_phys(t,s)=1_{s≤t}exp(w_tᵀw_s−||w_s||²), Z_t=Σ_sQ_phys(t,s), a_t=1/Z_t, A=D_a Q_phys, U=I−A. The common exact source innovation vector solves Q_phys r^*=y; it is obtained by finite causal back substitution. The matched-row residual is r^*+U^L(y−r^*). [Long-depth §§2–3](../../theory/B_PROPAGATION_LONG_DEPTH.md) proves the finite estimate

    ||[U^L(y−r^*)]_T|| ≤ P_T η_T^{L/2},
    η_T=1−min_{s≤T}a_s/2,        P_T²=Σ_{s≤T}w_s'||y_s−r_s^*||²/w_T',
    w_s'=ω_s' Z_s/κ_s,  ω_1'=1, ω_2'=1/2, ω_{s+1}'=(1−a_s)ω_s' (s≥2).

Here κ_s=exp(||w_s||²). Outward evaluation with strict slack finds a sufficient integer L_0(T,δ) with P_Tη_T^{L_0/2}<δ, or one can use the sufficient logarithmic ceiling when exact inequalities are decidable. Dovetail precision and integer so equality never blocks the search. T=1 has zero solver error and physical residual y_1 in all layers. For every T≥T_0 from §1 and every L≥L_0 the original Euclidean physical error is ≤ε. The earlier explicit bound 2B_*√C_w T^{C_0+1/2}exp(−L/(4T q_max)) gives the joint sufficient solver scale O(T log T + T log(1+1/δ)) with actual-system constants as defined in that source. For convergent paths a sufficient explicit condition is L/(4T q_max)−(C_0+1/2)log T→+∞. The original source finite-layer solver has reached its own fixed point at L≥T−1.

At each identical T,L and physical target take the smaller of the BP.2 short total bound (the norm of the ideal point plus the same-system forced remainder if these are reported separately) and a valid source estimate plus the long solver estimate. One may use exact finite r_T^*, or B_*e at T≥T_0(e), for the latter. This gives precisely the union of certified regions and their overlap. In particular the full-domain short condition in [B2.3 §6](../../theory/B_METRIC_ORBIT.md) is L(T)→∞ with S_L(K_*)[T^{-1/2}+ε̃_T]→0 (weights and constants as in that proof); near resonances this need not include every c log T. The [ordered forcing bound](../../theory/B_PROPAGATION_FORCING.md) gives its own larger short region when its stated F/t condition holds. The finite-period, orbit-isometric, and audited 2γ<b exponential-divisor domains already have all joint depths as recorded in the B handoff. The minimum also accepts individual middle-depth pairs whenever either certificate passes. For general nonconserving super-small-divisor systems, these two envelopes need not establish convergence at every specified logarithmic or positive-power intermediate schedule or give a matching necessary rate. The separate registered B3.3 joint-path and necessity problems retain those distinctions. No divergence follows from failure of either upper bound.
