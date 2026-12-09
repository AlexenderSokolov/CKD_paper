# Matched-row convergence at depths of order T log log T

Author: research_bfixed. B3.3-paths original contract `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4`, universal contract `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1`. This author theorem improves the joint sufficient long-depth range for every fixed compact finite-frequency real AR(2) under every actual G. It does not cover the general fixed linear slopes or disprove any missing path. No nonauthor acceptance is claimed.

## 1. Physical theorem

Use the exact physical matched-row residual r^{(L)}=r^*+M^L(y−r^*) at the last slot T, with the common source fixed point r^*, zero starting predictors and gain one. Let q_min,q_max>0 bound the original source kernel, hence q_min t≤Z_t≤q_max t and Z_t≥1. Choose any integer K≥max(4,8q_max). There is a finite fixed-system constant C such that for all T≥2,L≥0,

    ||r_T^{(L)}−r_T^*|| ≤ C (1+log(2+T)) (1+1/(KT))^{-L}.      (1)

In particular, the actual physical residue tends to zero for every path with

    L log(1+1/(KT)) − log(1+log(2+T)) → +∞.                     (2)

At every fixed η>0 this includes the whole tail L≥(K+η)T log log(T+3) for sufficiently large T. This is strictly below any positive fixed multiple of T log T asymptotically. For any specified T and δ>0 a sufficiently large L making the right side of (1) ≤δ is sufficient for every later layer. The all-ranks BP.3 theorem supplies T_0 ensuring ||r_T^*||≤ε−δ for every later physical slot. All counts refer to T−1 true past labels. The earlier fully finite prefix bound remains available at small T,L. Constants in this improvement can also use the exact relation/prefix-average certification interface described in §4; no polynomial or exponential small-divisor growth requirement enters its validity.

## 2. A circle outside the layer unit disk

Work in the normalized coordinates f_t=κ_t^{-1/2}Φ(w_t), b_t=κ_t^{-1/2}y_t, A=diag(1/Z_t) tril Gram(f), M=I−A. For |w|=ρ=1+1/(KT), let p=w/(1−w), R=|p|, τ=1−ρ^{-2}. Then

    2 Re p = −1−τR²,    τZ_t≤2q_max/K≤1/4,    R≥ρ/(1+ρ)≥1/2.
    |Z+p|²=Z²−Z+(1−τZ)R² ≥ c (Z+R)²,        1≤Z≤q_max T.      (3)

For 1≤Z≤2 use R≥1/2 and 1−τZ≥3/4, and for Z≥2 use Z²−Z≥Z²/2. The poles of the finite layer resolvent are w=1/(1−1/Z_t) for Z_t>1, all outside this circle: 1/(Z_t−1)>1/(KT). Z_t=1 gives no pole. Coefficient extraction on |w|=ρ is therefore exact.

Set B_t=I−d_t f_t f_t^*, d_t=p/(Z_t+p). Its squared norm increment on an arbitrary incoming vector v equals β_t |<v,f_t>|², where

    β_t = [Z_t−(1−τZ_t)R²]/|Z_t+p|².                           (4)

Thus β_t≤0 when R²≥2q_max t. At all t with Z_t>1, β_t^+≤1/(Z_t−1), by (3) before the last inequality. Uniformly in w,T, each fixed finite head has bounded products by (3), and β_t^+≤C_0/t for all sufficiently large t. For t≥K_1(1+R²) one has |d_t|≤C_1/sqrt(t). These assertions include all starting indices of a product.

We give details for the sharper product bound needed to avoid a positive power of T in (1). Let d(θ) be the physical Haar row denominator and P_t=f_t f_t^*. On each fixed actual system Z_t/t−d(θ_t)→0 and averages over sufficiently long consecutive windows satisfy

    (1/n_0) Σ_{a≤t<a+n_0} P_t/d(θ_t) ≼ (1+ε_0)I               (5)

uniformly in the start a. These are the fixed-window facts of [the true residual stability proof §2](../../theory/B3_matchedrow_residual_stability.md) and [the joint proof §2](../../theory/B3_matchedrow_joint.md). They follow from continuous operator-valued unique ergodicity of the actual phase rotation on its closure, and the Haar frame operator bound S≼I for the actual metric. They also hold for finite or mixed closures. Choose ε_0>0 small, for example 1/50. Increase the fixed head so β_t^+≤(1+ε_0)/(t d(θ_t)) thereafter. This uses only the upper estimate after (4), so the additive contour displacement does not enlarge this coefficient.

Beyond s(R)=ceil(K_1(1+R²)), made large enough to absorb that head, the vector during a window differs from its starting value v by at most C_{n_0}a^{-1/2}||v||. Indeed each factor differs from identity by O(a^{-1/2}) and the finite product can be expanded or telescoped. Sum the exact squared norm increments, replace the vectors inside |<·,f_t>|² by v with an error O(C_{n_0}a^{-3/2}||v||²) after weighting, and use (5). Increasing K_1 once more bounds the squared window multiplier by 1+3n_0/(2a). Multiplying consecutive full windows from any a≥s(R), and using Σ_{j<k}n_0/(a+jn_0)≤n_0/a+log((a+kn_0)/a), bounds the norm multiplier by C(t/a)^{3/4}. A final partial window has bounded cost. Before s(R), (4) is contractive up to t≤R²/(2q_max), and thereafter only a bounded logarithmic time ratio remains; summing C_0/t there costs a fixed constant, also for bounded R after using the finite-head bound. Splitting any contiguous product across these regions proves

    ||B_t ... B_a|| ≤ C [max(t,s(R))/max(a,s(R))]^{3/4}.        (6)

This includes the empty product as identity (by taking its bound to be one). The calculation is on the outside circle (3), including near the two real intersections. It does not infer power boundedness merely from positivity of the triangular Gram.

## 3. Generating functions of the two true terms

For a single actual output let U_s=κ_s^{-1} ∂_{G^{-1/2}B_AR^* e_j} Φ(w_s), of bounded norm. Because <Σ_{s≤t}U_s,f_t>=Z_t b_t, the physical homogeneous resolvent is

    [(I−wM)^{-1}b]_T=(1+p)<H_T,f_T>/(Z_T+p),
    H_T= Σ_{j≤T} B_{T-1}...B_j U_j.                              (7)

This is direct finite causal substitution, as in [the prefix-to-terminal proof §1](../../theory/B3_metric_prefix_to_terminal.md). From (6), ||H_T||≤C Σ_{j≤T}(T/j)^{3/4}≤C' T. Therefore (3) gives |[(I−wM)^{-1}b]_T|≤C|1+p| on the whole outside circle.

For the propagated normalized true source residual b^*, let E_0^*=W and E_t^*=(I−P_t)E_{t-1}^*, with W the Riesz representative of that scalar source target. Set E_0(p)=W, E_t(p)=B_t E_{t-1}(p). The finite identity from [true residual stability §2](../../theory/B3_matchedrow_residual_stability.md) is rational in w, so holds on the same pole-free outside circle:

    [(I−wM)^{-1}b^*]_T
       = b_T^*/[1−w(1−1/Z_T)]
         +(1+p) d_T <E_{T-1}^*−E_{T-1}(p),f_T>.                  (8)

The first term is bounded by C|1+p|, since its ratio to 1+p is b_T^* Z_T/(Z_T+p), |b_T^*|≤||W|| and (3) holds. For the second, (6) yields

    ||E_{T-1}(p)|| ≤ C||W|| max(1, [T/(1+R²)]^{3/4}).

Also |d_T|≤C R/(T+R). Their product is uniformly bounded. When R²≤T the additional factor is no larger than C T^{-1/4} R/(1+R²)^{3/4}, which is bounded; when R²>T use the first term. The direct E^* term is bounded by contraction. Consequently (8) too is bounded by C|1+p|, without assuming any computable total source energy loss.

Take Cauchy coefficients of the difference (7)−(8). On the integration circle |1+p|=1/|1−ρ exp(iθ)|. For |θ|≤π, |1−ρ exp(iθ)|²=(ρ−1)²+4ρ sin²(θ/2) ≥ (ρ−1)²+4θ²/π². Its inverse square root integrates to O(1+log(KT)) on the circle. The coefficient multiplier has modulus ρ^{-L}. Compact physical scaling by sqrt(κ_T) and summation over the finitely many true output coordinates give (1). Equation (2) and physical source convergence now give the asserted all-tail range, with no claim of sharpness at the stated sufficient constant.

## 4. Constants and scope

K is explicit from the physical radius. The constants in (6) use q_min,q_max, a sufficient n_0 for (5), a sufficient prefix length for |Z_t/t−d(θ_t)|, and finitely many norm and harmonic-sum upper bounds in §2. To certify (5) or the denominator average with a quantitative input, use the given exact relation basis for the actual phase group, a uniform analytic Fourier truncation for the fixed numerator/kernel and 1/d (the latter has a positive strip because d≥q_min on the real group), and the finite character bound |Σ_{s=1}^n λ^s|≤2/|1−λ| at each nontrivial retained mode. The truncation and reciprocal can likewise be bounded by uniform finite polynomial or interval enclosures. The tests need just this *one fixed* precision ε_0 and a small relative denominator error; no all-frequency Diophantine budget appears. Combine finite upper bounds by positive arithmetic and choose K_1 with strict slack in the displayed window estimate. Without that additional relation-certification interface, (1) and (2) are still qualitative for every actual fixed system; the all-ranks BP.3 certificate independently gives effective all-late integers using only a conservation witness. Neither theorem asserts the least true layer count. For general super-small-divisor systems, (1) alone leaves L~cT, every 0<β<1 and the arbitrary joint assertion unresolved.
