# Quantitative prefix energy and a maximal bound for comparable layers

Author: research_buniversal_finish. Same original fixed-system, real physical matched-row hypotheses, normalization, contracts and artifact directory as signed_linear_tail_v01.md. All assertions are arithmetic-free. Constants in qualitative little-o estimates may depend on the fixed system. No pointwise last-slot implication is asserted.

## Statement

Fix 0<δ<1/2. Write α=1+δ, w_t=Z_t t^{-α}, and W_T=Σ_{t≤T}w_t ≍ T^{1−δ}. Work in ℓ²(1:T,w), with norm ||·||_w; powers A,M=I−A denote the normalized causal matched row matrices. In one coordinate b_t=y_t/sqrt(κ_t). For k=0,1,2,... fixed, all prefixes and layers satisfy

    ||A^k M^L b||_w/sqrt(W_T) ≤ C_k(1+L)^{−k/2−1/4}.            (1)

For every integer N→∞ with N=O(T), the normalized bound at L=N is little-o of this power, uniformly for N≤L≤C N for each fixed C≥1. Moreover,

    Σ_{t≤T}w_t max_{N≤L≤floor(CN)} |(M^L b)_t|² / W_T →0.         (2)

Real physical residuals with zero-start, gain one and T−1 prior labels satisfy (2) after restoring their bounded slot scaling. The statement permits an arbitrary slot-dependent layer selection in this range. In particular for every fixed c>0, 0<β≤1, and separately for c log t, the proportion of slots t∈[T/2,T] with ||r_t^{(L(t))}||≥ε tends to zero for every ε>0. This is density-one convergence for the same prescribed paths at their actual depths. It does not exclude a sparse sequence of failing terminal slots.

## 1. A dual energy estimate for every bounded ramp

Let G_t be any bounded drive sequence in the physical feature space, g=sup||G_t||. Write h_t=Σ_{j≤t}G_j and b[G]_t=<h_t,f_t>/Z_t. For an arbitrary scalar prefix x let X_0=0, X_t=Σ_{j≤t}f_j x_j. The Riesz convention only affects unit conjugations in the displayed absolute values. Since the real normalized Gram gives (Ax)_t=<X_t,f_t>/Z_t, summation by parts gives exactly

    2 Re <x,Ax>_w =
       T^{-α}||X_T||² + Σ_{t<T}(t^{-α}−(t+1)^{-α})||X_t||²
       + Σ_{t≤T} t^{-α}|x_t|².                                     (3)

The pairing with the drive similarly equals, up to conjugation,
    <X_T,T^{-α}h_T> + Σ_{t<T}<X_t, t^{-α} h_t−(t+1)^{-α}h_{t+1}>.
The second vector at t has norm at most (α+1)g t^{-α}. The positive difference in (3) is at least α2^{-α−1} t^{-α−1}. Cauchy–Schwarz with these coefficients costs at most C_δ g sqrt(Σ_{t<T}t^{1−α}) = O_δ(g T^{(1−δ)/2}); the first term costs at most g T^{1−α/2} times the square root of the first energy in (3). Consequently

    |<x,b[G]>_w| ≤ C g sqrt(W_T) (2 Re<x,Ax>_w)^{1/2}.             (4)

The exact physical bounded derivative-feature drive U_t in signed_linear_tail_v01.md supplies b=b[U]. This is an input estimate on the true causal matrix, with no Haar replacement.

For each finite prefix, the uniform power and smoothing bounds (3) of [B3_matchedrow_aperiodic §2](../../theory/B3_matchedrow_aperiodic.md) give ||M^L A^k||_w≤C_k(1+L)^{-k/2}. For k≥1 this follows by splitting off k commuting factors M^{floor(L/k)} A, retaining the bounded leftover power; k=0 is the power bound. Take any unit v and x=(M^L A^k)^*v, adjoints in w. Then ||x||_w≤C_k(1+L)^{-k/2} and ||A^*x||_w≤C_{k+1}(1+L)^{−(k+1)/2}. In particular 2 Re<x,Ax>_w≤2||A^*x||_w||x||_w. Duality in (4) proves (1) for each bounded ramp with constant linear in g.

For the actual residual, ||r^*||_w and ||M^L r^*||_w are O(1) uniformly since the source innovation is in ordinary ℓ², w is bounded, and M has the cited power bound. This gives the all-finite RMS upper bound C[(1+L)^{-1/4}+T^{−(1−δ)/2}] in normalized and physical units. The increment of the homogeneous terminal output is at most C(1+L)^{-1/4}, by applying the terminal row bound |(Ax)_T|≤C||x||_w/sqrt(W_T) to (1).

## 2. Dense approximation by actual nearby features

Let F be the closed span of the unit features on the actual compact phase closure H. Project U(θ) orthogonally onto F; this continuous map gives exactly the same scalar ramp at each t, since f_t∈F. Given η>0 there is an integer m and bounded continuous scalar coefficient functions c_0,...,c_m on H for which

    ||proj_F U(θ) − Σ_{j=0}^m c_j(θ) f(θ+jω)|| ≤ η      (θ∈H).     (5)

Indeed for each θ the forward translate orbit is dense in H, hence these features span a dense subspace of F. Choose a finite approximation with error <η at that point. The same coefficients work on an open neighborhood by continuity. Use a finite cover, extend the lists by zero, and combine with a continuous partition of unity. This argument includes finite components and finite closures. It uses fixed precision η before T or L tends to infinity; no growth bound on m is needed.

Use (5) on actual slots s. Reindexing the finitely many forward shifts gives, for the approximant drive, its cumulative feature sum up to t in the form Σ_{j=1}^t d_j f_j + E_t, with bounded scalar d_j=Σ_{0≤i≤m,1≤j−i}c_i(θ_{j−i}) and ||E_t||≤C_η. The only unmatched indices are beyond the right endpoint, with at most m of them per shifted sum. Thus exactly

    b = A d + e + b[R],   sup|d_t|≤C_η,  |e_t|≤C_η/t,  sup||R_t||≤η.  (6)

In particular ||e||_w≤C_η, uniformly in T. The w-normalized size of M^L A^k b follows from the power and smoothing bounds on A d and e, and (1) on b[R]:

    ||M^L A^k b||_w/sqrt(W_T) ≤ Cη(1+L)^{−k/2−1/4}
       +C_η[(1+L)^{−(k+1)/2} +(1+L)^{−k/2}/sqrt(W_T)].             (7)

Here Cη means an absolute system constant times η, whereas the subscript in C_η permits dependence on η. Multiply by (1+L)^{k/2+1/4}. When L=O(T), the last term tends to zero since δ<1/2. First send T,L→∞, then η→0. This proves the little-o statement. The proof also works for (1+L)^{1/4}=o(sqrt(W_T)) in place of L=O(T).

## 3. The layer maximum

For a slot t let h_j=(M^j b)_t and Δh_j=h_{j+1}−h_j=−(A M^j b)_t. For N≤L≤floor(CN),

    |h_L|² ≤ |h_N|² + Σ_{j=N}^{floor(CN)−1} (2|h_j||Δh_j|+|Δh_j|²).

Average with weights w_t/W_T and bound cross products by Cauchy–Schwarz. Uniformly on that depth interval, (7) for k=0 gives RMS o(N^{-1/4}), and k=1 gives o(N^{-3/4}). There are at most CN summands. Thus the normalized average of the pointwise maximum tends to zero, proving (2). [True residual stability §2](../../theory/B3_matchedrow_residual_stability.md) gives sup_L |r_t^*−(M^L r^*)_t|→0, so these terms contribute a vanishing weighted mean to the maximum. Physical scalings have a fixed bound. A finite number of coordinates can be summed.

For t∈[T/2,T] the weights w_t/W_T are bounded below by c'/T. For L(t)=max(1,floor(c t^β)), take N=max(1,floor(c(T/2)^β)) and any sufficiently large fixed C to include the whole interval; N→∞, N=O(T). The same argument with N=floor(c log(T/2)) covers the logarithmic path. Markov's inequality proves the claimed vanishing fraction. By a dyadic decomposition it likewise gives a fraction tending to zero among all slots 1≤t≤T.
