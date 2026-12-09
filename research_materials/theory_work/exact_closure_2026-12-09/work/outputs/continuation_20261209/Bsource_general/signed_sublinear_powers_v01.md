# A signed sublinear-power region for all actual metrics

Author `/root/research_bsource_general`. B3.3-paths/B3.4/B3.6, author theorem pending nonauthor review. Under the fixed nonzero physical AR(2), actual SPD metric and polynomial inverse-divisor bound D(1+|h|)^σ of `all_log_signed_v01.md`, every fixed c>0 and

    0<β<1/(σ+2),    L(t)=max(1,⌊c t^β⌋)

give physical source divergence on a subsequence in every sufficiently late dyadic window. The proof uses all original signed physical labels, including no-DC cases with genuinely nonconvolutional kernels. It also proves the same assertion for every fixed logarithmic slope. The constant σ is an admissible arithmetic exponent for the given representation; there is no claim of necessity or of uniformity in c or β at their endpoints.

## Full finite polynomial, with coarse but uniform analytic bounds

Write B_h(t)=binom(t−1,h), and let ρ>0 be a fixed strip radius on the phase torus of continuous rank r, with the finite cyclic component included. For every L≥1 the exact residual from zero initial predictor has an expansion for all t≥1,

    (−1)^L y^†(θ_t)·r_t^(L) = Σ_{h=0}^L B_h(t) a_{L,h}(θ_t),
    ∫ a_{L,L} dμ ≥ ||y||²_ρ λ_0^L >0,
    max_h ||a_{L,h}||_{strip ρ/2} ≤ C^L (L+1)^{D_0 L}.            (1)

Here y^†=y/exp(||w||²) and the L²(ρ)-norm in the middle line uses the source measure of the all-log paper; the separately specified strip width ρ in the norm bound is a positive real radius. All constants in (1) are independent of L, with e.g. any sufficiently large fixed D_0>σ+r+2 sufficient.

To verify uniformity, start with the exact discrete sum identity (2) of `all_log_signed_v01.md`. On the strip |Im θ|≤ρ all initial input norms are bounded independently of L. When transforming a term of degree n at step k into a term of degree n+1 at step k+1, use only the mean map K with norm at most a fixed Q≥1. A term of output degree n−l instead uses l+1 centered inverses of S−I; the degree-zero boundary term uses n+1 such inverses. Charge each inverse to the increase of the defect k−n (new defect minus old equals l+1, or n+1 on the boundary). Over a full path of at most L steps, total defect increase is ≤L. All intermediate analytic functions are formed by taking the query-factor q times an input, inverting only source frequencies, and then evaluating at two equal phases or at one fixed real initial phase. Each inverse costs width δ=ρ/(2L+2), with operator norm at most C(1+L)^{σ+r+1}, by summing the polynomial divisor times the exponential Fourier loss in the source variable. Mean removal and fixed finite-group factors can be included in C. Each multiplication by q, Haar mean and restriction to diagonal phases or to a real endpoint costs at most a fixed constant, apart from these inverse losses. In particular diagonal evaluation preserves the smaller analytic width for the supremum norm. Paths of a fixed length k≤L can be counted by listing their k nonnegative defect jumps with total ≤L (≤binom(L+k,k)≤4^L possibilities), and at most two choices when the lower degree is zero (boundary or ordinary term). This gives at most 8^L path choices. The physical r^(L)=Σ_{k=0}^L(−H)^k y has only L+1 such starting lengths. Pairing its leading coefficient K^L y with y^† gives the middle inequality of (1) by the already proved positive selfadjoint spectral moment. This proves all three claims, with polynomial-in-L factors absorbed by increasing C or D_0. The sum identity and (1) are exact for each finite L; no analytic expansion in a diverging number of layers has been assumed.

## A finite filter supported on a true constant-depth stretch

Fix L in one plateau inside [T,2T−1]. Set R=(M+1)L with an integer M≥1 to be chosen. Choose an integer step s≥2 and integer base t_0 in the plateau so that every slot between t_0 and t_0+(R+L)s is still in the plateau. Let U_1,...,U_R be independent uniforms on {0,...,s−1} (a finite averaging device only), X=Σ_i U_i, and apply the linear functional

    D(P)=Σ_{j=0}^L (−1)^{L−j} binom(L,j) E[P(t_0+js+X)].          (2)

Its total variation is at most 2^L. On a constant phase mode in (1), it annihilates every degree h<L and sends B_L to s^L, by the order-L forward difference of a polynomial with leading coefficient 1/L!. Thus the constant modes contribute at least s^L ||y||²_ρ λ_0^L to (2) applied to the actual left side of (1).

For any nontrivial temporal character χ with λ=χ(ω), a single box satisfies |E λ^{U_i}|≤min(1,2/(s |1−λ|)). For h≤L expand

    B_h(t_0+js+ΣU_i)=(1/h!)∏_{l=1}^h (t_0+js−l+ΣU_i)

as a polynomial in the nonnegative U_i. Once t_0>L every coefficient is nonnegative and each monomial involves at most L distinct U_i. In its tilted expectation at least R−L untouched boxes give that many Fourier suppressions. Bound each other box by its absolute real moment; all monomial upper bounds then sum to at most B_h(2T) times the Fourier suppression since all slots lie below 2T. Taking absolute values of the outer finite-difference sum yields

    |D(B_h χ)|≤2^L B_h(2T) min(1,2/(s |1−λ|))^{ML}.                (3)

Here χ is evaluated at the true slot phase, and its fixed starting multiplier has modulus one. By (1) and analytic Fourier decay, for L=o(T) the total nonconstant contribution in (2) is at most

    C_1^L (L+1)^{D_0 L} (C_2 T/L)^L
           × Σ_{h nontrivial} exp(−ρ'|h|) [2D(1+|h|)^σ/s]^{ML}
    ≤ C_M^L L^{D_0 L} (T/L)^L (L^σ/s)^{ML}.                      (4)

In the first inequality include the finite group multiplicity, L+1 degree coefficients and 2^L in the base. Use monotonicity B_h(2T)≤B_L(2T) for the indexed polynomial degrees and binom(2T,L)≤(2eT/L)^L. For the second inequality reserve half the Fourier exponential for absolute summability and maximize (1+x)^{σ ML} exp(−ρ' x/2) over x≥0; it is ≤(C'_M L)^{σ ML}, with value at σ=0 treated directly. The frequency variable h in this sum is separate from the polynomial degree. The constants C_M are fixed after M is fixed. No unobservable Fourier coefficient has been assigned a helpful sign.

## Plateau length and physical lower bound

On [T,2T−1] the power path has O_c(T^β) jumps, so there is an integer plateau of length at least k_c T^{1−β}. Its depth L is comparable to T^β. Since β<1/(σ+2)≤1/2, there is an integer s≥k'_{c,M} T/L² with t_0+(R+L)s still inside that plateau, for all sufficiently large T: divide the length minus one by (M+2)L and take the floor. In particular s→∞. Relative to the positive constant-mode contribution, the bound (4) is at most a fixed prefactor times

    [ C_{M,c} L^{D_0+1+M(σ+2)} / T^M ]^L.                        (5)

Indeed (T/L)/s≤C L, and L^σ/s≤C L^{σ+2}/T. The fixed inverse factor 1/λ_0 enters only the base. Given β(σ+2)<1, choose a fixed integer M with M[1−β(σ+2)]>β(D_0+1). Then (5) tends to zero. The signed physical finite difference (2) is consequently at least half its constant-mode contribution. Since y^† is bounded and the variation of (2) is ≤2^L, at least one of the *original physical slots* in the plateau has

    ||r_{t,src}^(L(t))|| ≥ (||y||²_ρ/(2||y^†||∞)) (s λ_0/2)^L →∞.         (6)

There is no change of access protocol or source recursion. The boxes and finite difference only identify a bad query among the actual positions in the plateau. For a logarithmic path the same argument applies because at most O_c(1) jumps occur in the dyadic interval, L comparable to log T, so a step at least a constant times T/L² can again be used and (5) tends to zero with any M≥1. For a power satisfying β≥1/(σ+2), (5) supplies no contradiction; this is an unresolved region for this proof, not a physical success threshold.
