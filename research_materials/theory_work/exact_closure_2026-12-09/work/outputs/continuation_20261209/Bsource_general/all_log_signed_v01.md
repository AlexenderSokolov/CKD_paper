# All fixed logarithmic slopes for signed nonconvolution source under polynomial divisors

Author `/root/research_bsource_general`. Original B3.3-paths/B3.4/B3.6. Author proof pending nonauthor review. Fix the nonzero real compact finite-frequency conservative AR(2), initial pair, and any SPD actual G. Let X be its phase closure, ω its generating step, and y(θ)=Bz(θ), w(θ)=G^{1/2}z(θ). Assume the inverse gaps of its nontrivial temporal characters satisfy D(1+|h|)^σ. One may use intrinsic continuous torus coordinates and a cyclic finite group for X, with fixed phase; w and y are finite trigonometric polynomials there. Exact relations are merged before division. Constants depend on the fixed quantitative data. There is no upper restriction on a fixed logarithmic slope c.

**Theorem.** On L(t)=max(1,⌊c log t⌋), every fixed c>0 and every sufficiently late dyadic window contain a slot with physical source residual tending to infinity as the window moves out. This includes all signed zero-DC, genuinely nonconvolutional kernels on this arithmetic class. No positive physical coordinate or entrance-amplitude assumption occurs. The proof works at the original terminal slots with t−1 revealed labels.

## A uniform expansion with finitely many descending degrees

Use q(θ,φ)=exp(w(θ)·w(φ)−||w(φ)||²), causal strict H, and the Haar integral Kf(θ)=∫q(θ,φ)f(φ)dμ(φ). Define B_n(t)=binom(t−1,n), zero if n>t−1. For any fixed truncation integer m≥1 there are an A≥1 *independent of m*, a C_m<∞, an integer h_m, and a common positive analytic strip width (one may take half the initial strip), such that for all k≥m,

    (H^k y)_t = Σ_{j=0}^{m−1} B_{k−j}(t) f_{k,j}(θ_t) + e_k(t),
    f_{k,0}=K^k y,
    ||f_{k,j}||strip ≤ C_m (1+k)^{h_m} A^k,
    ||e_k(t)||≤C_m (1+k)^{h_m} A^k B_{k−m}(t).                  (1)

Here is the summation identity and the uniformity justification. With Sg(φ)=g(φ+ω), any centered analytic h(θ,φ) has a centered inverse g_0=(S−I)⁻¹h in the source variable, by dividing its nontrivial Fourier coefficients. A loss of width δ costs at most a constant D times the sum of (1+|h|)^σ exp(−2πδ|h|), with the fixed finite-group factor. The query variable can remain on its original strip. Define g_l=−(S−I)⁻¹Sg_{l−1}. Writing h=q(θ,·) f(·)−Kf(θ), the exact sum over s<t of B_n(s)q(θ,θ_s)f(θ_s) is

    B_{n+1}(t) Kf(θ) + Σ_{l=0}^n B_{n−l}(t)g_l(θ,θ_t) − g_n(θ,θ_1).       (2)

Indeed the forward difference of B_j(t)g(θ_t) is B_j(t)(S−I)g(θ_t)+B_{j−1}(t)Sg(θ_t), with B_{−1}=0; the displayed iterates cancel the extra terms. The constant enforces the value at t=1. If the sum is truncated after l=J<n, there is no initial boundary term, and the omitted sum is −Σ_{s<t}B_{n−J−1}(s)Sg_J(θ,θ_s), of norm ≤||g_J|| B_{n−J}(t). Evaluate θ=θ_t only after this operation.

To start (1) at k=m, iterate (2) finitely, treating the boundary value as a degree-zero coefficient in the query. This gives an exact finite quasi-polynomial of degrees ≤m, with finite analytic norms on a chosen initial positive strip (the input is entire and only finitely many polynomial divisors are taken). The leading coefficient is K^m y; its degree-zero term can be the first error. For the induction n=k−j. The mean term in (2) goes to defect j at the next depth. Each g_l term goes to defect j+1+l. Keep j+1+l<m. To bound what is discarded, use J=m−1−j and the preceding remainder formula; n−J=k−m+1≥1, so the term at J and the omitted sum both cost at most C_m ||f_{k,j}|| B_{k+1−m}(t). The old error propagates with norm bound q_max times its coefficient bound times B_{k+1−m}(t), by the exact binomial summation.

For the strip bookkeeping, fix width ρ>0 and let target width at defect j be ρ(1−j/(2m+2)); each positive defect increment spends at most its share of ρ/(2m+2) per inverse. Evaluation at (θ,θ) preserves the smaller strip. The mean map K has norm at most Q≥1 independent of m, by bounding q over the fixed strip in its query and real source. Also include q_max in Q. At most m non-mean operations can occur along any path of coefficients through this triangular recurrence (count entry into the error as the final one). Each such operation costs at most a finite C'_m, and mean/error propagation costs at most Q. The number of choices of at most m step positions and defect jumps is bounded by a constant depending on m times (1+k)^m. The finite k=m initialization can enlarge C_m without changing the base. This proves (1) with A=Q (or any enlargement independent of m). Binding an m-dependent cost to *every* layer would invalidate the choice of m below.

The original physical source satisfies r^(0)=y, r^(k+1)=y−Hr^(k), hence r^(L)=Σ_{k=0}^L(−1)^k H^k y. For L≥2m use (1) on its top m terms, collecting only degrees at least L−m+1. On t≥2L+1 all lower binomials B_h(t), 0≤h≤L−m, are at most B_{L−m}(t). The directly bounded lower layers satisfy ||H^k y||≤||y||∞q_max^k B_k(t). Thus

    (−1)^L r_t^(L) / B_L(t)
       = f_{L,0}(θ_t)+ Σ_{j=1}^{m−1} R_{L,j}(t) h_{L,j}(θ_t) + remainder,
    R_{L,j}(t)= (L)_j / [(t−L)(t−L+1)⋯(t−L+j−1)].               (3)

Here (L)_j is the falling factorial. Each h_{L,j} has strip norm bounded by C'_m(1+L)^{h'_m} A^L, and the remainder in norm is bounded by this same expression times B_{L−m}/B_L. This establishes the expansion for the true signed physical residual, without a rate assumption on the separate fixed point.

## A physical Fourier test on one constant-depth interval

Write y^†(θ)=y(θ)/exp(||w(θ)||²) in real coordinates; the notation is a scalar multiplier for the Euclidean output test, not a new readout or conjugated dynamics. Pairing pointwise with the leading coefficient of (3) and integrating gives

    ∫ y^†·K^L y dμ = ⟨y,K^L y⟩_ρ ≥ ||y||²_ρ λ_0^L >0,
    dρ=dμ/exp(||w||²),     λ_0=⟨y,Ky⟩_ρ/||y||²_ρ.                (4)

Here K is a positive selfadjoint compact integral operator in L²(ρ), as its unweighted symmetric kernel there is exp(w(θ)·w(φ)). The strict Rayleigh numerator for actual nonzero y follows from its Fock expansion or density of polynomials on the compact state image, as in `../Bnecessary/nonconserving_short_source_v01.md`. The spectral probability measure on the actual vector y and Jensen's inequality for t^L give (4). The analytic test y^† has bounded strip norm on a fixed strip using the bilinear continuation of the squared real norm.

For any fixed small d>0 and integer m there is a real C-infinity weight η supported compactly in (1,1+d) such that

    ∫η(v) dv=1,     ∫η(v) v^(−j) dv=0  (1≤j<m).

For example take η a fixed positive smooth bump on a subinterval times a linear combination of 1,v⁻¹,...,v^{−m+1}. Their positive-definite Gram matrix on the bump gives the required coefficients. For any of these smooth weights η(v)v^{-j}, an analytic function h on the fixed strip satisfies the following averaged estimate on the actual orbit, uniformly in the starting integer A_0 (use A_0≥1 below as the scaling length):

    (1/A_0) Σ_t η(t/A_0)(t/A_0)^(−j) h(θ_t)
      = ∫η(v)v^(−j)dv ∫h dμ + O_m(||h||strip A_0^(−m)).           (5)

For each nontrivial Fourier character sum by parts m times on the compactly supported smooth sequence. The sum of absolute m-th finite differences divided by A_0 is bounded by C_m A_0^(−m), using bounded derivatives and O(A_0) occupied indices. Division by |1−χ(ω)|^m costs at most D^m(1+|h|)^{σm}, summable against the fixed exponential Fourier tail. For the constant character the Riemann-sum error is the same order by periodizing the scaled bump, taking its Fourier series and integrating by parts m+2 times to sum all its nonzero alias modes. All quantities can be bounded by finite derivatives and convergent geometric tails. This smoothing is applied after the causal source computation and only proves existence of an original physical bad slot.

For u=t/A_0 in the support and L=O(log A_0), each R_{L,j} with 1≤j<m has the uniform finite expansion

    R_{L,j}(t)=Σ_{h=j}^{m−1} a_{L,j,h} A_0^(−h) u^(−h)
                     + O_m((1+L)^{h''_m} A_0^(−m)).

Expand each reciprocal factor as a geometric series in (L−i)/(A_0 u) and multiply finitely; all retained coefficients grow at most as a fixed polynomial in L. Also R_{L,m}(t)≤C_m(L/A_0)^m. Multiply (3) by η(t/A_0)y^†(θ_t), sum and divide by A_0. For every retained h≥1 the Haar contribution vanishes by the moment conditions. Equations (4),(5) and the remainder bounds yield

    (1/A_0)Σ_t η(t/A_0) y^†(θ_t)·(−1)^L r_t^(L)/B_L(t)
       ≥ ||y||²_ρ λ_0^L − C_m (1+L)^{d_m} A^L A_0^(−m).          (6)

All constants may depend on the fixed system, m and d; the exponential base A is independent of m.

## Choice of m and recovery of a true slot

For fixed c>0, take any integer m>max(1,c log(A/λ_0))+1. Every sufficiently late dyadic interval [T,2T−1] has a plateau of ⌊c log t⌋ of length at least T/(2+ceil(c log 2))−1. If A_0 is its integer left endpoint, choose a fixed d>0 small enough that (A_0,(1+d)A_0) is inside that plateau throughout; A_0≤2T. There L=c log A_0+O_c(1). Then the last term of (6) is o(λ_0^L), whatever the fixed polynomial power d_m. As A_0⁻¹Σ_t|η(t/A_0)| ||y^†(θ_t)|| is bounded by a constant independent of the window, some actual slot in it must satisfy

    ||r_{t,src}^(L(t))|| ≥ c' λ_0^L binom(A_0−1,L)

for a system- and slope-dependent c'>0 and every sufficiently late window. This diverges because L∼c log A_0 and binom(A_0−1,L)≥((A_0−1)/L)^L. The argument yields the lower bound at a real selected slot, preserving all original physical cross terms. It does not extrapolate the same estimate to every phase or to unrestricted Liouville arithmetic. The finite-order constants in (1),(5),(6) are not uniform as m→∞, so those estimates as stated do not give a sublinear-power theorem.
