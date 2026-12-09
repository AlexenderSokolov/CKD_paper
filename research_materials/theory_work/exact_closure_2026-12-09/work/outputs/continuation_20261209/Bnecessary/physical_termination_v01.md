# Physical exact termination and tolerance at fixed prefix

Author `/root/review_bfixed_full`. B3.4, frozen question `e3d939ad00a496b2f8b7da0af90dd1dab65b2b2b2e2aa8966f617de9ab03456d`, and the source termination clause of B3.3-paths, `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4`. New subtheorems awaiting two independent reviews.

Use the real conservative AR(2), fixed positive definite G, adjacent state zₜ=(xₜ,xₜ₋₁), true yₜ=Bxₜ^{pair}=Bzₜ, and zero-initialized source/matched row of B2 §§2–5. Write Q for the physical unit-diagonal triangular matrix, H=Q−I, r*=Q⁻¹y and v*=y−r*. The source physical residual at depth L is r*+(−1)ᴸHᴸv*. Row-normalization gives A=DₐQ and U=I−A, with matched-row residual r*+Uᴸv*. The physically released label count at endpoint T is T−1. All norms below are Euclidean in the original output coordinates.

## 1. Sharp exact source tail for every actual G

On a nonzero orbit let s be the first slot with yₛ≠0. Then s=1 or 2. Indeed y₁=x₂, y₂=x₃ and a conserved SPD form makes the companion invertible. If x₂=x₃=0 the entire trajectory vanishes. Back-substitution gives rᵢ*=0=vᵢ* for i<s, rₛ*=yₛ and vₛ*=0. At the next slot vₛ₊₁*=Qₛ₊₁,ₛyₛ≠0 since the exponential kernel is strictly positive. For T>s put d=T−s−1. Strict descent in H leaves exactly one nonzero chain at depth d, giving

    (r_src^(d)−r*)_T = (−1)^d (∏_{i=s+1}^T Q_{i,i−1}) y_s.        (1)

For L>d every path ends before s+1 or is empty of contributing indices, so the transient vanishes. Thus the **smallest layer from which every later layer equals the fixed point at this slot** is T−s for T>s and zero for T≤s. It is zero for every T on the zero orbit. Formula (1) is in the actual label direction for any actual metric, frequency rank, DC component, and phase. For T=s+1 it is already the zero-layer transient. This gives the previous integer explicitly. At a single earlier L the transient can vanish by cancellation.

The last nonzero transient in (1) admits a sharp exponential rate. Put uᵢ=‖wᵢ‖² and dᵢ=‖wᵢ−wᵢ₋₁‖². Then

    ∏_{i=s+1}^T Q_{i,i−1}=exp((u_T−u_s−Σ_{i=s+1}^T d_i)/2).

In the B2 torus representation dᵢ is a finite trigonometric polynomial, also on each finite component. Along one fixed step every nonconstant temporal character has bounded partial sums (for this **finite** set each nonunit denominator is nonzero). After merging equal temporal characters, write D for the time-constant coefficient, equivalently the orbit-Haar mean. Thus Σdᵢ=(T−s)D+O(1) on all integer T, including exact resonances. D>0 on every nonconstant orbit, since the displacement norm is continuous and positive at a visited point and the Haar support is its orbit closure. D=0 precisely on a constant trajectory. Hence the nonzero transient is comparable in norm to ‖yₛ‖ exp(−(T−s)D/2) with positive fixed-system constants. This is the adjacent layer's *solver transient*. The physical prediction residual at that layer also includes rₜ*, which tends to zero on the compact orbit and admits the effective BP.3 bound. It need not have that exponential rate.

For an individual finite T the least layer that happens to equal the fixed point is the smallest L≤max(0,T−s) whose exact finite vector Hᴸv* vanishes at T. For physical tolerance ε one instead tests ‖rₜ*+(−1)ᴸ(Hᴸv*)ₜ‖≤ε. Testing this finite range includes the endpoint at T−s, and there are no new outcomes later. If an *all-later* physical threshold is sought, it fails to exist if ‖rₜ*‖>ε; otherwise it is one plus the last failing layer, with zero when none fails. These formulas separate three distinct questions about depth. For certified comparisons one may use exact input with decidable equality or outward intervals with strict slack. Exact equality for arbitrary black-box reals is not claimed decidable.

### First single exact layer on a nonperiodic, no-DC generic family

Fix any p≥1, positive bⱼ, and **any** actual SPD G on the adjacent state. As in the next paper, take real two-dimensional coordinates xₜ,ⱼ=bⱼ exp(i(t−1)ωⱼ), A₁,ⱼ=2cos(ωⱼ)I₂ and A₂,ⱼ=−I₂ for ωⱼ∈(0,π). This is conservative with a positive witness on each block. For each T≥2 and each 0≤L≤T−2, the real part of the first complex output coordinate of (Hᴸv*)ₜ is real analytic in the angles. All matrices are finite, Q has diagonal one, and no eigenvalue tests enter. At the boundary ω→0 all z and y coincide, Q becomes the all-ones lower triangle, and the value is b₁ binom(T−2,L)>0. Analyticity across this boundary for a finite prefix follows directly from the displayed AR formulas. The function is consequently not identically zero. A nonzero real analytic function on a connected open box has a null zero set with empty interior. For completeness, on a small product box expand in the last variable at its midpoint. Some coefficient is a nonzero analytic function of the other variables by the identity principle. Outside its null zero set (induction on dimension), the one-variable function has isolated zeros. Fubini and a countable box cover give the null statement.

For fixed T all the noncancellation conditions therefore hold on an open dense, full-measure parameter set. For all T together the intersection is dense Gδ and conull; intersecting also with rational independence of 1,ω₁/(2π),…,ωₚ/(2π) retains these properties. Every **one fixed** parameter from this set has first exact single-layer equality at precisely T−1 at every T≥2, for its actual physical readout with zero DC. This is generic within the displayed real systems with each given G. It claims neither single-layer necessity at exceptional parameters nor a lower bound for fixed positive tolerance.

## 2. Matched-row physical tolerance at a fixed T

Here no spectral nondegeneracy, sign or noncancellation assumption is imposed. Put d(L)=[Uᴸv*]ₜ and R=‖rₜ*‖. On the nonzero eigenvalues λ of U one has 0<λ<1 since Aₜₜ=1/Zₜ. U is real triangular. Compute the generalized projections Pλ by Hermite interpolation (the real polynomial equals one modulo (x−λ)^{mλ} and zero modulo the other primary factors, using their algebraic multiplicities mλ). For every L≥T the zero primary component is zero and finite binomial expansion gives the **actual vector** coefficients

    d(L)= Σ_{λ>0} λᴸ pλ(L),
    pλ(L)= Σ_{j=0}^{mλ−1} binom(L,j) λ^(−j) [ (U−λI)^j Pλ v* ]_T.     (2)

Thus the excess squared physical error g(L)=‖rₜ*+d(L)‖²−R² is an exact finite sum Σ_θ θᴸ aθ(L). The terms for θ=λ are 2〈rₜ*,pλ(L)〉. Those for θ=λμ are 〈pλ(L),pμ(L)〉, summed over **ordered** positive eigenvalues. Add all terms with the same base, including products that equal an eigenvalue. Drop exactly zero polynomials. If every polynomial cancels then g(L)=0 for all L≥T. Otherwise let θ be the largest surviving base, k the degree of its polynomial and D its nonzero leading coefficient. Then

    g(L)=(D+o(1)) L^k θᴸ.                                          (3)

Indeed all smaller bases decay geometrically relative to θ, even after multiplication by their polynomials. Furthermore g(L+1)/g(L)→θ. These comparisons give unconditional convergence to R for this T, the true side from which the prediction error approaches R, and the true leading squared-error scale even at tied diagonal values or orthogonal physical slow modes. There is no need to treat a solver mode as if it were the physical error.

Let L_all(T,ν) be the smallest nonnegative L such that the actual squared residual is at most R²+ν at every later depth (ν>0). If (3) holds with D>0, the tail is eventually positive and decreasing. With a=−log θ and ν↓0 the exact physically sufficient-and-necessary scale is

    L_all(T,ν) = [log(1/ν)+k log log(1/ν)]/a + O_T(1).              (4)

Insert the displayed expression plus a bounded real offset into L^k exp(−aL) and bracket D above and below by fixed positive constants. The resulting integer bracket absorbs the floor and eventual monotone onset. If D<0 or all polynomials vanish, L_all(T,ν) stays bounded as ν↓0 and equals the first all-later layer for g≤0 at all sufficiently small ν. This follows by inspecting the finite early layers after placing the eventually negative or identically zero tail. At the floor ν=0, D>0 precludes any finite all-later threshold. Below the floor R no fixed tolerance can hold at all late depths. For R=0, convert the physical tolerance ε to ν=ε²; for R>0 and ε>R use ν=ε²−R². Equations (2)–(4) apply to arbitrary actual G, all frequencies, resonances and rank, one fixed physical T at a time. The O_T(1) term cannot be suppressed in a joint-limit statement.

On an exact arithmetic interface with decidable equality/sign for the computed eigenvalues, products and real coefficients, the finite classification and a certificate for an onset can be computed. For example, bound lower-degree terms of the leading polynomial by (|D|/4)L^k and smaller-base terms by another (|D|/4)L^kθᴸ. For L large the normalized bounds decrease, as follows by bounding (1+1/L)^h θ'/θ<1 for each lesser term of degree h. Do this for g(L) and g(L)−g(L+1) to certify the direction and eventual monotonicity. Then bracket a crossing and verify the adjacent permitted integers using the actual expression. With interval data alone strict comparisons certify sufficient values; testing infinitely precise zero coefficients is not justified in that interface.

### A nonperiodic physical verification of all three alignment cases

Let xₜ=b exp(i(t−1)ω), b>0, cos ω=3/5, sin ω=4/5, G=γI₄. These are two real outputs, no DC, A₁=2cosω I₂ and A₂=−I₂. Irrational rotation follows since 2cosω=6/5 is not a rational algebraic integer. At T=2 let q=exp[−2γb²(1−cosω)], λ=q/(1+q). Then v₂*=q y₁, r₂*=y₂−q y₁ and d(L)=λᴸq y₁ including L=0; the first-row transient vanishes. Therefore

    g(L)=2 q b²(cosω−q) λᴸ + q² b² λ^(2L).

Take b=1 and q=1/2,3/5,3/4 in turn by setting γ=−log q/[2(1−3/5)]>0. For q=1/2 the positive leading physical rate is λᴸ. For q=3/5 the cross term vanishes and it is λ^{2L}. For q=3/4 the slow physical correction is negative, so the floor is met at every sufficiently large depth. This realizes each case on a fixed noiseless system; the frequency does not vary with T or L. The three illustrative choices of G are explicitly different systems.

This manuscript settles the all-later exact source termination question and the fixed-T matched-row physical tail calculation. The finite row spectral formula and its constants do not decide growing-prefix necessity. The signed no-DC source growth result for prescribed paths is a separate manuscript in this folder.
