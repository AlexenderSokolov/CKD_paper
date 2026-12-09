# Boundary-frequency decay of the physical matched-row drive

Author: research_joint_04. Candidate subtheorem for B3.3-universal, 2026-12-09. The frozen contract digest is 3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1. The path contract digest is a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4. Dependency file paths and byte hashes are in dependencies_v01.sha256. This manuscript leaves the original middle-band integral open.

## Theorem

Fix the true compact finite-frequency AR(2), initial state and any actual positive definite metric. Use one physical output and its bounded continuous derivative-feature drive from B3_metric_prefix_to_terminal, §1. Write `p=-1/2+iv`, `f_t` for the unit feature, `P_t=f_tf_t^*`, and `Z_t` for the true causal row denominator including its diagonal. Use the closed span `F` of actual orbit features. Orthogonally project the drive onto `F`, calling the resulting continuous field `U(θ)`. This leaves all output values unchanged because every factor reduces `F` and is the identity on its orthogonal complement. In equations below all states are in `F`. By forward substitution,
    
    B_t(p)=I−pP_t/(Z_t+p),     H_1=U_1,     H_{t+1}=B_t(p)H_t+U_{t+1},
    u_T(p)=<H_T,f_T>/(Z_T+p),    [(I−wM)^{-1} b]_T=(1+p)u_T(p),    w=p/(1+p).

Here `b_t=y_t/sqrt(κ_t)` and `M=I−A` in unit-feature coordinates. Then

1. For `T→∞`, `|v|→∞` and `|v|/T→0`, the physical projected state satisfies `||H_T||/T→0`. This also holds for its first derivative in `v`.
2. Along the whole boundary axis, `u_T(-1/2+iv)→0` whenever `T,|v|→∞`, with no restriction on the ratio. This is convergence of the actual response value, before coefficient integration.
3. For every fixed `C<∞`, the signed part of the physical layer coefficient on `|v|≤C sqrt(L)` tends to zero as `T,L→∞`. Moreover there are scalars `g_L→∞`, depending only on the fixed system, for which the same conclusion holds up to `sqrt(L) g_L`. For any `V→∞` the integral with absolute values over `V≤|v|≤CV` for each fixed `C≥1` tends to zero jointly in `T,V`, uniformly in the layer. These estimates require no bound on the growth of the orbit's small divisors.

## A driven block

Let `d(θ)>0` denote the actual Haar row denominator and write `J(θ)=P(θ)/d(θ)`, `S=∫J dm`, `Ū=∫U dm`. Averages over consecutive blocks of length `b→∞` of these two continuous fields converge to their respective means in operator or vector norm, uniformly in the starting slot. Indeed continuous Banach-valued functions on the compact finite torus closure are uniformly approximable by finite character sums, by scalar character approximation, a finite partition of unity and target norm approximation. Each nonconstant character has uniformly vanishing consecutive averages. Identically valued orbit characters have already been merged in the true orbit closure. Also `Z_t/t−d(θ_t)→0`. Both statements include finite components.

Take any sequence in part 1, passing to one sign of `v`. Put `R=|v|` and `q=i sign(v)`. Fix temporarily `0<η<1` and `M_0>1`. On a block starting at `a∈[ηT,T]` put `h=R/a` and `n=floor(M_0/h)`. These choices give `h→0`, `n→∞`, `n/a≤M_0/R→0` uniformly over these starts. For all full blocks, uniformly at `a≤s<a+n`,

    B_s(p)=I−h q J_s + o(h).

In fact `p/R=q+O(1/R)`, `Z_s/a=d(θ_s)+o(1)`, and `p/a=O(h)`. These bounds are uniform for fixed `η,M_0`. Partial actual products inside such a block are bounded by `exp(C M_0)`. Telescoping the `o(h)` remainders therefore gives `o(1)` for all subproducts, with these two parameters fixed.

For clarity take `b=floor(h^{-1/2})`. Each block of `b` consecutive factors `I−hqJ_s`, in causal order, is

    exp(−hb q S) + O((hb)^2 + hb ε_b),

where `ε_b→0` is the uniform block discrepancy for `J`. The linear term is the sum of the factors' increments, and the remaining product terms are bounded by `exp(Chb)−1−Chb=O((hb)^2)` with the increment bound `Ch`. Summing errors over at most `M_0/(hb)+1` blocks and allowing two residual end blocks costs `O_{M_0}(hb+ε_b)`. Thus every subproduct of the actual factors within this large block, of any length `k`, differs from `exp(−hkqS)` by `o(1)` in operator norm uniformly. This argument uses uniform boundedness on the full block and does not multiply errors across macroscopic blocks.

Consider just the drives with indices `a,...,a+n−1`, evaluated at slot `e=a+n−1` before this terminal slot's update. Their sum there is

    D_{a,n}=Σ_{j=a}^e B_{e−1} … B_j U_j
           =Σ_{j=a}^e exp(−h(e−j)qS) U_j + o(n).

Split into blocks of `b` again. The semigroup factor has a uniform Lipschitz bound in its time argument on `[0,M_0]`, because `S` is bounded and `q` is imaginary. Replacing `U_j` by `Ū` therefore costs `O(n(hb+ε'_b+b/n))=o(n)`, with `ε'_b` the uniform block discrepancy of `U`. Riemann summation now gives

    n^{-1} D_{a,n} → V(M_0,q) = M_0^{-1} ∫_0^{M_0} exp(−x q S) Ū dx

uniformly across the full large blocks. The integral is a vector integral in the actual feature span. The positive operator `S` has zero kernel on `F`: a vector in the kernel pairs to zero with every `f(θ)` by nonnegativity, continuity and full support of Haar measure. By the spectral theorem, `||V(M_0,q)||→0` for either sign as `M_0→∞`. The scalar multiplier at `λ>0` is `(1−e^{-M_0 qλ})/(M_0 qλ)`, has modulus at most 1, and tends to zero for every positive `λ`. Projecting the original drive was essential for this state-norm assertion.

## Reassembling the actual history

From deep_loglog_v01 (6) on the unit circle, any contiguous actual product through slot `t` starting at slot `j` has norm at most `C (t/j)^{3/4}` with a fixed-system constant uniform in `p`. Consequently all slots before `ceil(ηT)` contribute at most `C T η^{1/4}` to `||H_T||`, up to `o(T)` for fixed `η`. Starting at `ceil(ηT)`, take consecutive disjoint full blocks with the above length computed anew from each starting slot. The final incomplete block contains at most `M_0 T/R+1` drives. Every post-block propagation has norm at most `Cη^{-3/4}`, including the factor at slot `e` if `e<T`. Therefore

    limsup ||H_T||/T ≤ C η^{1/4} + C η^{-3/4} ||V(M_0,q)||.

Take `M_0→∞` at fixed `η`, then `η↓0`. This avoids any demand for a quantitative arithmetic discrepancy. The derivative follows from the differentiated recursion. Each inserted `B'_s H_s` has norm at most `Cs ||H_s||/(s+R)^2`. The previous uniform bound `||H_s||≤Cs` controls the head `s<ηT` by `CTη^{1/4}` after propagation. On the rest, `||H_s||/s=o(1)` uniformly, by the just-proved first assertion and the sequential criterion for uniformity (`R/s≤R/(ηT)→0`). This part costs `o(T)` for fixed `η`. Send `η↓0`.

For part 2, use `|Z_T+p|≥c(T+R)`. For `R/T→0`, part 1 applies. For any sequence whose ratio stays bounded away from zero use outer_shell_v01 (4), which estimates the actual physical scalar uniformly for `R≥T^{1−c_0}` with some `c_0>0`. These cases cover every sequence by extraction. Also the response is uniformly bounded at all `T,v`, by the contiguous-product bound and the denominator estimate.

## Coefficients and the surviving gap

The layer coefficient on a real interval is a constant of modulus `1/(2π)` times `∫ w^{-L}u_T(p)dv/p`, with orientation according to the parametrization. Part 2 directly gives `o(1)` for the integral of absolute values on any multiplicatively bounded annulus tending to infinity. For each fixed `0<ε<C`, split the central region at `ε sqrt(L)`. The inner signed integral is bounded by `K(1/L+ε²)` from central_arc_v01 (2), whereas the annulus out to `C sqrt(L)` contributes `o(1)`. Then send `ε↓0`. All bounds hold in the joint sense in `T,L`.

Here are details of the one-parameter enlargement in part 3. By outer_shell_v01 (4), and the uniform bound `|u_T|≤CT/(T+|v|)`, convergence to zero holds as `|v|→∞` uniformly even over all positive integer `T`: contradicting sequences have either bounded `T` or an unbounded subsequence with `T→∞` to which part 2 applies. Define `a(x)=sup_{T,|v|≥x}|u_T(p)|→0` (take the maximum over the finite outputs). One may take `g_L=exp(min((a(sqrt(L))+1/L)^{-1/2}, (log(2+L))/4))` for `L≥1`. The additional annulus costs `O(a(sqrt(L)) log g_L)=o(1)`; `g_L→∞`.

The already established signed tail for `|v|≥aL` for each fixed positive `a` has different content. In the remaining interval the response now tends to zero uniformly, but the measure `dv/|p|` can have unbounded mass. The first missing estimate is summable or signed control over an unbounded number of these multiplicative annuli between the enlarged central cutoff and the signed tail. The bounds here prove neither that estimate nor boundedness of the operator sandwich. The known fixed-point correction theorem restores the other terms of the true physical residual uniformly at late slots; it does not remove this remaining homogeneous interval.
