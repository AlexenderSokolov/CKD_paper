# A signed layer-frequency tail at every fixed fraction of the depth

Author: research_buniversal_finish. Original matched-row B3.3-universal contract SHA-256 3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1 and B3.3-paths contract a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4. This is a subtheorem for the original gain-one, zero-start physical matched row. It does not assert that the complementary integral vanishes.

## Statement

Fix any of the compact finite-frequency systems, its initial state, and any actual positive definite metric. Write P_t=f_t f_t^*, where f_t is the unit normalized exponential feature, Z_t for its actual original row sum, and U_t for the bounded derivative-feature drive of one true readout. The definitions and the exact finite-prefix identity are those of [the prefix-to-terminal theorem §1](../../theory/B3_metric_prefix_to_terminal.md). In particular, for p=w/(1-w), set

    B_t(p)=I−pP_t/(Z_t+p),   H_1=U_1,   H_{t+1}=B_t(p)H_t+U_{t+1},
    u_T(p)=<H_T,f_T>/(Z_T+p).

The state is in the linear argument when complexified. The normalized physical homogeneous output at depth L is the circle coefficient of (1+p)u_T(p). It enters the actual sum M^L y+r^*−M^L r^*. For any fixed a>0,

    ∫_{|v|≥aL} [(1+p)/p]^L u_T(p) dv/p → 0,   p=−1/2+iv,       (1)

as T and L jointly tend to infinity. No relation between T and L and no Diophantine bound is imposed. Equivalently, for each ε>0 there is an integer N such that all T,L≥N obey the bound ε for the norm of this integral, including all the finitely many readouts and their bounded physical scalings. This controls the signed tail. The proof does not give convergence of its integral of absolute values.

## An estimate on the right

Uniformly on Re p≥−1/2 and |p|≥1, |u_T(p)|≤C. For completeness put R=|p|. Then |Z+p|²≥Z²−Z+R²≥c(Z+R)² for Z≥1. Each factor has squared norm increment on v equal to β|<v,f_t>|², with β=(−2Z_t Re p−R²)/|Z_t+p|². Its positive part is bounded by 1/(Z_t−1) for Z_t>1 and vanishes when R²≥Z_t. If Re p≥0 all factors contract, giving ||H_T||≤CT. In the remaining strip −1/2≤Re p<0 the contiguous-product estimate (6) of [deep_loglog_v01](../Buniform/deep_loglog_v01.md) holds by the same window argument: up to R²/q_max all steps contract, until K(1+R²) the sum of positive increments C/t is bounded, and beyond there |p/(Z_t+p)|≤C/sqrt(t). The fixed-window upper frame bound, standing denominator approximation and β⁺≤1/(Z_t−1) give the norm multiplier ≤C(t/j)^{3/4} for every product from j to t, as in its §2. A finite head costs bounded factors because the denominator bound also holds at Z=1. Summing over bounded drives gives ||H_T||≤C'T. In particular |u_T(p)|≤C T/(T+R) throughout this region.

For every fixed 0<k<1 the stronger conclusion is

    sup_{Re p≥k|p|, T≥N, |p|≥N} |u_T(p)| → 0 as N→∞.           (2)

Prove this by sequential compactness. Let T,R→∞, Re p≥kR. Write h=R/T and q=p/R. We may pass to a subsequence with q→q_0 and h tending to zero, positive finite h_0, or infinity. Infinity follows from CT/(T+R). In the other two cases choose a suffix of n steps immediately before the terminal test f_T. The last n drives in <H_T,f_T> cost at most n sup||U_t||. All earlier drives cost at most T sup||U_t|| times the norm of the terminal test after this suffix, by contraction of all steps. It suffices to make n/T small and this backward norm arbitrarily small.

If h→h_0 in (0,∞), extract also a limit θ_* for θ_T in the compact actual orbit closure H. Along any fixed suffix the coefficients approach h_0 q_0/(d(θ_*-jω)+h_0 q_0) at lag j: this uses Z_t/t−d(θ_t)→0. Their complex conjugates in the backward factors obey 1−|1−d_j|²≥γ>0 uniformly in the starting phase. The coefficient as a continuous function of phase is Lipschitz, since d is the positive smooth Haar row denominator. If necessary extend d to the ambient parametrizing torus by evaluating its Haar integral at arbitrary query phase; its positive lower bound still holds there. The relaxed finite-window lemma of [outer_shell_v01 §2](../Buniform/outer_shell_v01.md) applies to these frozen factors, the endpoint f(θ_*), and their adjoints. Given η>0 choose one finite n for which the limit suffix test has norm ≤η. Convergence of that finite product and n/T→0 give limsup |u_T|≤Cη. The finite component is included in the phase. The choice of n is after the subsequence limit, before passing to infinite T in the product.

If h→0, fix M>0 and take n=floor(M/h). Then n/T≤M/R→0. Uniformly for T−n≤t<T,

    conjugate(p/(Z_t+p)) P_t = h conjugate(q_0) J_t + o(h),
    J_t=P_t/d(θ_t).

Indeed Z_t/T→d(θ_t) uniformly on this suffix in the sense that the difference tends to zero. The term p/T has size h. The error o(h) is uniform for each fixed M. The mean S=∫_H J dm exists as a norm-valued integral, is positive, and the norm averages over blocks of length b tend uniformly to S as b→∞ by continuous unique ergodicity of the rotation on H. This last property also follows by uniformly approximating J by a finite operator-valued Fourier polynomial and summing the individual characters. It uses no rate.

The ordered backward product of length n tends in operator norm to exp(−M conjugate(q_0) S). Here is a direct block estimate. Replacing the steps by I−h conjugate(q_0)J_t costs o(1) by telescoping, since each replacement product has norm at most exp(Cnh) and nh≤M. Take b=floor(h^{-1/2}), with b≥1. A full block product differs from I−hb conjugate(q_0)S by at most C_M (hb)²+C hb ε_b, where ε_b is the uniform block-mean difference. The first error follows by summing the terms of degree at least two in the finite product expansion, valid in either product order. Replacing this linear block by exp(−hb conjugate(q_0)S) costs another C_M(hb)². Telescoping at most n/b blocks costs O_M(hb+ε_b); the partial block and the deficit in nh cost O_M(hb+h). All errors go to zero. On the compact set of terminal features, exp(−M conjugate(q_0) S) tends uniformly to zero as M→∞: if x∈ker S then <x,f(θ)>=0 everywhere by positivity and full-support Haar measure. Every f(θ) is therefore in (ker S)^perp, where the spectral theorem gives strong convergence dominated by exp(−Mk S). Uniformity on this compact family follows by a finite net and contraction. Thus for each η take M large, then pass to the subsequence limit for that M. The estimate from the suffix implies limsup |u_T|≤Cη. This proves (2) in all cases.

## Deforming the two tails together

Put V=aL and take L large enough that V>2. At fixed T,L the rational function

    F(p)=(1+1/p)^L u_T(p)/p

has poles only at p=0 and negative real points p=−Z_j≤−1. In the part of Re p≥−1/2 exterior to the circle |p+1/2|=V it is holomorphic. It is O_{T,L}(|p|^{-2}) at infinity, also directly from the right-hand estimate above. Cauchy's theorem on the right half-annulus therefore replaces the two oriented vertical rays in (1) by the right semicircle p=−1/2+V exp(iφ), −π/2≤φ≤π/2, up to one orientation sign and a constant of modulus one. No pole is enclosed in the annulus. On this circle |1+1/p|^L≤exp(L/(V−1/2))≤exp(2/a) and |dp/p|≤2dφ. For each fixed interior φ, Re p≥k_φ |p| eventually with k_φ>0, so (2) gives u_T(p)→0. The uniform right-hand bound gives an integrable constant on the closed angular interval, including its endpoints. Dominated convergence proves (1). The argument integrates an analytic function around the contour before estimating absolute values.

Together with [central_arc_v01](../Buniform/central_arc_v01.md), (1) restricts possible failure to the part with sqrt(L) divided by an unbounded factor < |v| < aL for arbitrary fixed a>0. The earlier outer shell or deep regime may shorten this further when applicable. On a linear-depth path the earlier T^{1−c} outer cutoff is smaller than aL; (1) by itself does not settle the linear-depth case.
