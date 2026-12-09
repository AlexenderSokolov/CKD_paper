# Source depth for rotating physical outputs with zero DC

Author `/root/review_bfixed_full`. New B3.4 and B3.3-paths subtheorems, pending independent review. They concern the original source layer algorithm. The separate matched-row formula and arbitrary-G exact termination result are in `physical_termination_v01.md`.

## 1. Fixed systems and conclusions

Identify each of p≥1 real output planes with ℂ, using the Euclidean norm on ℝ^{2p}. Set xₜ,ⱼ=bⱼ exp(i(t−1)ωⱼ), bⱼ>0, 0<ωⱼ<π and λⱼ=exp(iωⱼ). On each plane take A₁,ⱼ=2cos(ωⱼ)I₂ and A₂,ⱼ=−I₂. These real companions have the SPD conserving witness with 2×2 scalar lag coefficients (1,−cosωⱼ;−cosωⱼ,1), tensored with I₂. Fix the actual metric with positive blocks γⱼI₄ in adjacent-state order, or any SPD metric with the same restriction to the orbit span. Thus the actual kernel may differ from the conserved witness. The real physical yₜ,ⱼ=xₜ₊₁,ⱼ, genuine adjacent states, zero initialization, unit gain and T−1 past labels are fixed throughout. The orbit has zero DC, including when frequencies are commensurate. At least one nontorsion frequency yields a nonperiodic orbit. These assertions allow arbitrarily many modes.

Let Rⱼ=2γⱼbⱼ², qₖ=exp[−ΣⱼRⱼ(1−cos kωⱼ)], q_min=exp(−2ΣRⱼ), and H(z)=Σ_{k≥1}qₖ zᵏ. The source kernel on this orbit has Qₜₛ=qₜ₋ₛ for s≤t. For 0<c<1 there is a unique s_c∈(0,1) with sH′(s)/H(s)=1/c. Write Λ(c)=c log H(s_c)−log s_c.

* **Arbitrary arithmetic, linear depth.** Λ has one zero c_*∈(0,1). At L=max(1,⌊cT⌋), 0<c<1, the actual physical solver transient is comparable to T^{−1/2} exp(TΛ(c)). Physical terminal error diverges below c_* and tends to zero from c_* through the entire c≥1 range. At c=c_* its dyadic-window root mean square is comparable to T^{−1/2}. The pointwise transient has that same power; the physical RMS statement includes the actual r* and its possible cancellation.
* **Boundary correction.** Set s_*=s_{c_*}, D_*=−log H(s_*)>0. At L=⌊c_*T−a log T+b⌋, for any fixed real a,b, the transient is comparable to T^{aD_*−1/2}. For a<1/(2D_*) the physical error tends to zero. At equality it stays bounded above and bounded away from zero, and above equality it diverges. The integer floor affects a bounded positive factor. These are sufficient and necessary decisions for convergence on these particular paths in each fixed system.
* **Arbitrary arithmetic, prescribed positive sublinear powers.** For every c>0 and 0<β<1, the source error at max(1,⌊cT^β⌋) tends to infinity. More generally this holds when C₀log T≤L=o(T) for a sufficiently large fixed-system C₀. It also holds at all positive fixed layers under the arithmetic condition below. At L=0 the error is exactly (Σ bⱼ²)^{1/2}.
* **Fixed and logarithmic depths with a quantitative separation condition.** Let d(K) be the smallest chord distance between *different* temporal multipliers Πλⱼ^{hⱼ}, |h|∞≤K. Equal multipliers are merged first. Set d(K)=1 if there is only one point. Suppose log⁺(1/d(K))=o(K log K). For every fixed integer L≥1 and every fixed c>0 at L=max(1,⌊c log T⌋), the Euclidean physical residual tends to infinity. The logarithmic assertion includes the slope where two distinct leading contributions exchange dominance. Polynomial or fixed exponential inverse-gap growth suffices. The preceding power and linear classifications have no gap condition.

A concrete two-frequency example for **all** conclusions is λ₁=(3+4i)/5 and λ₂=(5+12i)/13, b₁=b₂=1 and γ₁=γ₂=1, or any fixed positive amplitudes and these metric blocks. The pair is multiplicatively independent. Indeed λ₁=(2+i)/(2−i), λ₂=(3+2i)/(3−2i); these four distinct nonassociate Gaussian primes have prime norms 5 and 13. Valuations at 2+i and 3+2i force both powers in a relation to be zero. For distinct products of exponents of size K, reducing the difference to 1−Πλⱼ^{hⱼ} yields a nonzero Gaussian integer after multiplication by at most 5^{2K}13^{2K}. Thus d(K)≥65^{−2K}. The same finite-denominator argument needs no irrationality oracle. The actual trajectories and parameter choices stay fixed as T and L grow.

## 2. Actual generating functions and kernel masses

Coefficient n=T−1 represents slot T. The true label function in output plane j is Yⱼ(z)=y₁,ⱼ/(1−λⱼz). The fixed-point prediction solves Vⱼ=H(Yⱼ−Vⱼ). Consequently

    Vⱼ(z)= H(z)Yⱼ(z)/(1+H(z)),
    r_{T,j}^{(L)}−r_{T,j}*=(−1)^L [z^n] H(z)^L Vⱼ(z).             (1)

Here H represents the strictly lower part of physical Q. This identity uses the actual finite-layer initial condition, and Vⱼ(0)=0. The source projection energy gives Σₜ‖rₜ*‖²<∞ since the actual self-kernel is bounded. Thus this fixed-point contribution tends to zero at every slot.

Put R=ΣRⱼ. Expand e^{−R}exp(Σ Rⱼ cos tωⱼ) in powers of (Σ Rⱼ cos tωⱼ), then in characters. This gives nonnegative weights with total one, because the characters at t=0 all equal one. The weight with |h|∞>K in the ambient indexing is at most e^{−R}Σ_{l>K}Rˡ/l!≤R^{K+1}/(K+1)! by the exponential Taylor bound. Merge equal multipliers ξ to get positive masses w_ξ, and let w₀ denote the mass at ξ=1. Each λⱼ has positive mass wⱼ because of the linear term at the jth cosine. Directly

    F(z)=1+H(z)=Σ_ξ w_ξ/(1−ξz),       |z|<1.                     (2)

Re F≥1/2 and |H/F|≤1 since each summand's real part before weighting is ≥1/2 and |F−1|≤|F|. The DC mass w₀ is the time mean of qₖ by absolute convergence and the finite geometric sums. Each nontrivial w_ξ is the time mean of qₖ ξ^{−k}; subtracting the constant q_min shows 0<w_ξ≤w₀−q_min<w₀. Use wⱼ for the weight at λⱼ; it is unrelated to the whitened state notation of the general model.

## 3. Linear layers and the actual critical window

For s∈(0,1), take independent positive integer increments with law qₖsᵏ/H(s). Their mean μ=sH′/H is strictly increasing since sμ′ is their positive variance v(s). At s↓0 the mean tends to 1 and μ−1 is comparable to s by q₂>0. At s↑1 the mean tends to infinity by q_min>0. Thus s_c is unique. Let φ_s(t)=H(se^{it})/H(s). On the circle of radius s write the coefficient in (1) as

    H(s)^L s^(−n)/(2π) ∫_{−π}^π φ_s(t)^L exp(−int)Vⱼ(se^{it}) dt.       (3)

For fixed s=s_c, away from t=0 the modulus of φ is uniformly <1 since both 1 and 2 have positive mass. At t=0 its centered expansion is 1−v(s)t²/2+O(|t|³), with an integrable Gaussian bound for the rescaling √L t. Whenever n−Lμ=o(√L), the modulation exp(−it(n−Lμ)) tends to one on that scale and dominated convergence gives

    [z^n]H^L Vⱼ = (Vⱼ(s)+o(1)) H(s)^L s^(−n)/√(2πLv(s)).          (4)

Vⱼ(s)=H(s)y₁,ⱼ/[(1+H(s))(1−λⱼs)] is nonzero, even without DC and when the true rotating label has both signs as a real vector. The stated sloped path and every O(log T) displacement from it satisfy the centering condition. Λ(c)=inf_s[c log H(s)−log s], with derivative log H(s_c), strictly decreasing. The comparison q_min s/(1−s)≤H(s)≤s/(1−s) sandwiches Λ between the binary entropy plus c log q_min and the binary entropy. This proves Λ(0⁺)=0 and that it is positive at small c. Because H(s)=q₁s+O(s²) and 1−c is comparable to s_c at the right endpoint, Λ(1⁻)=log q₁<0. Its unique interior root is on the strictly decreasing branch, so D_*>0. Inserting each floor into (4) gives the exponential and logarithmically shifted claims. At L≥T−1 the transient vanishes by causality.

At L(t)=⌊c_*t⌋, (4) gives constants 0<a<A such that a≤Σ_{t=T}^{2T−1}‖(r^{(L(t))}−r*)ₜ‖²≤A for all large T, by summing 1/t on that window. The ℓ² norm of the r* tail tends to zero. The usual and reverse triangle inequalities on the product of these T physical output spaces therefore give the same two-sided order for Σ‖rₜ^{(L(t))}‖². Dividing by T and taking the square root proves the RMS assertion. It is a window claim; the source energy alone does not bound each rₜ* by o(t^{−1/2}).

## 4. Positive powers for every choice of frequencies

For C₀log n≤L=o(n), choose s=s(n,L) with μ=n/L, and d=1−s. As s↑1, dμ→1 and d²v→1. To check these constants, for j=0,1,2 the expression d^{j+1}Σ_{k≥1}kʲqₖsᵏ tends to j!w₀ by (2): nontrivial fixed characters have limit zero, the trivial character has the geometric sum or its derivatives, and the summable masses dominate after scaling. The third centered absolute moment is O(d^{−3}) from q_min≤qₖ≤1. In particular d∼L/n. The increment law dominates q_min times the geometric(d) law on positive integers. Its characteristic function satisfies

    |φ_s(t)|≤1−q_min[1−d/|1−s exp(it)|].

On |t|≤d this is at most exp(−κt²/d²); on d≤|t|≤π it is at most some fixed r₀<1 when d is sufficiently small. The DC summand of (2) gives Re F(se^{it})≥w₀ Re(1−se^{it})⁻¹≥c₁/d on |t|≤d. Here every remaining summand has positive real part. Hence Vⱼ(se^{it})→y₁,ⱼ/(1−λⱼ) uniformly on the small arc. Everywhere |Vⱼ|≤bⱼ/d. Scale t=d u/√L in (3); the centered cubic error is O(|u|³/√L), d²v→1, and the small-arc bound is an integrable Gaussian. The integral divided by d/√L tends to √(2π) y₁,ⱼ/(1−λⱼ), since the complementary integral is at most 2πbⱼr₀ᴸ/d and r₀ᴸ√L/d²→0 for C₀>4/|log r₀|. Thus its coefficient magnitude is bounded below by a fixed positive multiple of

    (√L/n)(c₂ n/L)^L.

This tends to infinity along the declared region. In particular every fixed c>0 and 0<β<1 works. The bounded physical r* cannot cancel the divergent norm.

## 5. Positive fixed layers and every specified logarithmic slope

Fix output j and write λ=λⱼ, b=bⱼ. At the origin frequency and the physical frequency retain respectively the two elementary coefficients

    M₀= (y₁,ⱼ/(1−λ)) w₀^L binom(n+L−1,L−1),
    Mⱼ= y₁,ⱼ λ^n wⱼ^L binom(n+L,L).                               (5)

For fixed L≥1 or L=⌊c log T⌋ with fixed c>0 we prove

    [z^n] H^L Vⱼ = M₀+Mⱼ+o(|M₀|+|Mⱼ|).                             (6)

The constants can depend on the fixed system and on c. This argument handles the dense unit-circle spectral points of an aperiodic orbit directly on an interior circle.

Take radius r=1−L/n, width εₙ=n^{−1/4} in angle, and K=⌈12 log n/log log n⌉ for n large. Truncating before merging at |h|∞≤K drops total mass τ≤n^{−6} eventually, by the factorial bound in §2 (e.g. (K+1)!≥((K+1)/e)^{K+1}). The retained distinct multipliers number n^{o(1)} and have minimum chord distance ≥n^{−o(1)} by the hypothesis. Thus angular arcs of radius εₙ about their reciprocal unit points are disjoint. On any such arc about ξ⁻¹, put u=1−ξz. Uniformly there,

    H(z) = w_ξ/u + O(n^{o(1)}).

The other retained poles have total mass ≤1 and distance ≥half the minimum gap for large n. The omitted masses have contribution ≤τ/(1−r)≤n^{−5}; replacing the retained mass at ξ by its full merged mass costs at most this much again. The constant −1 in H=F−1 is harmless. Outside all arcs, |H|≤O(εₙ⁻¹), by the same argument.

On the arc at 1, (2) shows H^L=w₀ᴸu^{−L}(1+O(L n^{−1/4+o(1)})), because |u|≤2εₙ and w₀>0 is fixed. There Vⱼ=(y₁,ⱼ/(1−λ))(1+O(n^{−1/4+o(1)})), by F=w₀/u+O(n^{o(1)}) and the absence of a Yⱼ singularity. On the physical arc the corresponding approximation is H^L Vⱼ=y₁,ⱼ wⱼᴸu^{−L−1}(1+O(L n^{−1/4+o(1)})). Both errors are uniform, and their absolute Cauchy integrals are o(|M₀|+|Mⱼ|). Here are details of that comparison. With d=L/n and exponent h=L or L+1≥2,

    ∫_{−π}^π |1−r exp(it)|^(−h) dt ≤ C d^(1−h)/√h.

The denominator squared is ≥d²+c t² and the integral of (1+u²)^{−h/2} is O(h^{−1/2}) (split |u|≤1 with a Gaussian and |u|≥1, for example by u=tan v and integrating cos^{h−2}v). Stirling's two-sided bounds, L=O(log n) and r^{−n}=O(e^L) show that after multiplying by r^{−n}, this upper bound is O(binom(n+h−1,h−1)) for h=L,L+1. At L=h=1 the integral is O(log n), which the n^{−1/4+o(1)} error absorbs. Extending each of the two local model pole integrals over the whole circle gives exactly (5) and the omitted parts outside their own arcs have integrand ≤O(C^{L+1} n^{(L+1)/4}).

On each remaining retained arc |Vⱼ|≤O(n^{o(1)}) since |H/F|≤1 and the physical pole is separated. There |H(z)|≤(w₀−q_min+O(n^{−1/4+o(1)}))/|u|≤(w₀−q_min/2)/|u|. For log L these arcs together contribute at most n^{o(1)}(1−q_min/(2w₀))ᴸ O(|M₀|)=o(|M₀|), since L∼c log n. For positive fixed L the corresponding total is O(n^{L−1+o(1)}(1+log n))=o(|Mⱼ|). On the complement of all arcs |Vⱼ|≤O(εₙ⁻¹); its contribution and the tails of the two model integrals are bounded by r^{−n} C^{L+1} n^{(L+1)/4}. For L≥1 fixed or growing logarithmically this is o(|Mⱼ|), using |Mⱼ|≥b(wⱼ n/L)^L. These bounds verify (6). No contour is taken through a pole, and no analytic extension across the full unit circle is assumed.

For fixed positive L, |M₀|/|Mⱼ|=O(1/n). For L=max(1,⌊c log T⌋), the ratio equals

    (w₀/wⱼ)^L L / (|1−λ|(n+L)).

Thus Mⱼ strictly dominates if c log(w₀/wⱼ)<1 and M₀ strictly dominates if c log(w₀/wⱼ)≥1, including equality because the remaining factor is of order log n. The dominant magnitude tends to infinity in each case. Its noncancellation within (6) proves the claim for every fixed logarithmic slope and every fixed positive depth. No assertion is needed for the tuned crossover L=(log n−log log n+O(1))/log(w₀/wⱼ).

## Scope and computable inputs

For effective system parameters, H(s) and its real derivatives have geometric tails bounded with qₖ≤1. Positive variance and strict inequalities permit rational root bracketing for s_c. One may bracket c_* through trials on either side of the unique interior zero, using certified signs and dovetailing precision. An exactly specified equality at c_* or at the shifted boundary is handled by the analytic theorem. None of these integers is claimed to minimize a finite-prefix tolerance. At finite T use the true recurrence (1), or direct physical Q, for the original residual; at all-late fixed-point depth the BP.3 certificate uses a strict physical budget. Conditions on d(K) are sufficient for the logarithmic proof, not a converse about Liouville frequencies. Actual metrics which change the kernel on the orbit to a nonconvolution kernel are covered by the separate termination paper, but not by the convolution saddle and circle-arc classification here. Parent B3.4 and B3.3-paths still have unresolved regions.
