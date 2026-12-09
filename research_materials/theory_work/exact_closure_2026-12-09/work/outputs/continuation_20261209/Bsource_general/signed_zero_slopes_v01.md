# Removing signed entrance zeros on connected closures and at irrational slopes

Author `/root/research_bsource_general`. Addendum to `signed_entrance_v01.md`, SHA-256 `3ad519b090237db269bc2f40bbc15caec6abac4f0689c632b8a83eae47fba95c`. Author proof pending nonauthor review.

Fix a nonzero real compact finite-frequency AR(2), initial state, and arbitrary actual SPD metric. Its phase closure has p connected components permuted cyclically by the generating step (p=1 for a connected closure); use the actual closure, or any supplied representing one on which the step is dense. Take a *prescribed* linear depth L_T=⌊cT⌋, 0<c<1. All entries refer to the actual signed residual at the last slot. If S(c)>0 and p c is not an integer, then

    limsup_{T→∞} T⁻¹ log ||r_src,T^(L_T)|| = S(c),                    (1)

where log zero is −∞. In particular the actual physical residual diverges on a subsequence. This includes **every** subcritical interior slope on every connected closure, and every irrational subcritical slope on any closure. At positive entropy the only slopes not covered by this result and the nonzero-entrance theorem together are the finitely many m/p, 0<m<p, that also have an actual entrance zero. Purely periodic systems at these exceptional rational values have the separate exact algebraic test. No Diophantine assumption appears in (1). The positive side of the entropy crossing here names exponential growth; it corresponds to c<c_* for a nonconstant system.

## Integer increments forced by cancellation

Retain (1),(2),(3),(4) of the signed entrance paper. Put t=t_c (P'(t)=c), d=w_T, N=T−1. Define
L=L_T, K_N(v)=log f_N(w_T,e^v), μ_N=K_N'(t), V_N=K_N''(t), κ_N=K_N'''(t). Denote Δa_N=a_{N+1}−a_N. Constants in this proof may depend on the fixed system and c. We need the following increment facts:

    V_N comparable to N,    |Δμ_N|+|ΔV_N|+|Δκ_N| ≤ C,
    Δμ_N − j(θ_{N+1}) → 0                                           (2)

for a continuous real phase function j whose orbit mean equals c. To verify these, the increments K_{N+1}−K_N are exactly the last one-step log increments J_{N+1} in the entrance paper. Its relative normalization shows that these increments have uniformly bounded analytic continuations in a fixed neighborhood of t: one local normalization and the ratio of two bounded nonzero normalized shapes appear, with bounded actual real ratio as well. Cauchy gives the first three derivative bounds. On any small real interval about t the increments converge, uniformly with respect to the current phase, to the continuous infinite-past function J(θ,v), by the geometric real contraction uniformly in v. The same compact-family argument, or symmetric difference quotients with bounded second derivatives, yields uniform convergence of the first derivatives to the continuous j(θ)=∂_v J(θ,t). Telescoping (2) and μ_N/N→P'(t) give its Haar mean c. This uses continuous unique ergodicity, with no rate.

The upper bound in (1) is the positive chain estimate and r*_T→0. Suppose, toward contradiction, that its left side is strictly less than S(c). Then for all sufficiently large N the physical transient g_T(L) is exponentially smaller than exp(NS(c)) by a fixed exponential factor, since r*_T→0 and S(c)>0. This applies to every output coordinate. The case of a nonzero entrance was already settled by the signed limit. At an entrance zero choose a physical coordinate with finite exact vanishing order k≥1 for e(v):=E(e^v) at t. Its Taylor coefficient e_k=e^{(k)}(t)/k! is nonzero. Let

    z_N=(L−μ_N)/sqrt(V_N).

First, z_N must be bounded. If |z_N|→∞ along a subsequence, tilt at the exact optimizer t_N of K_N(v)−Lv. Then t_N→t and, by the mean value theorem and the uniform two-sided linear variance bounds nearby, |t_N−t|sqrt(N)→∞. In the central part of the coefficient integral at t_N, divide the analytic mark by e(t_N), which is comparable in absolute value to |t_N−t|^k. At φ=u/sqrt(K_N''(t_N)) with u fixed this ratio tends to one, by the factorization e(v)=(v−t)^k h(v), h(t)≠0, and the exponential accuracy of the normalized transfer. On a sufficiently small fixed arc the ratio is bounded by C(1+|u|)^k plus a vanishing exponentially small error: here |t_N−t|≥1/sqrt(N) eventually. The unsigned characteristic estimate supplies Gaussian domination. On the remaining arc the marked estimate gives exponential decay even after division by e(t_N). The centered integral therefore has the nonzero equivalent e(t_N)/sqrt(2π K_N''(t_N)). The positive saddle factor has exponential rate S(c) and |e(t_N)|≥C N^{−k/2} along this subsequence. This contradicts exponential suppression. Any unbounded z_N has such a subsequence.

For bounded z_N, expand about the fixed t without changing the tilt. Normalize the marked coefficient by the positive factor f_N(w_T,e^t)e^{−Lt}/sqrt(2π V_N), omitting the bounded positive physical endpoint gauge. That factor has exponential rate S(c). On the Fourier scale u=φ sqrt(V_N), expand e(t+iφ) through degree k+1 and K_N through degree three. Define the probabilists' Hermite polynomial H_h by

    (2π)^(-1/2)∫ (iu)^h exp(−u²/2−izu)du = H_h(z) exp(−z²/2).

The left side is (−1)^h times the h-th derivative of the Gaussian Fourier transform. The expansion of the normalized coefficient, multiplied by V_N^{k/2} exp(z_N²/2), is

    e_k H_k(z_N)
      + V_N^(−1/2) [ e_{k+1} H_{k+1}(z_N)
                      + e_k (κ_N/(6 V_N)) H_{k+3}(z_N) ]
      + O(N⁻¹).                                                     (3)

Indeed κ_N(iφ)^3/6 multiplies the k-th order mark, while the (k+1)-st mark supplies the other term. Analytic derivative bounds through order four are O(N) for K_N. On |u|≤N^{1/20}, the exponential Taylor remainder after the displayed terms is bounded by N⁻¹ times a fixed polynomial in |u| times a Gaussian, using |κ_N|≤C N and V_N comparable to N. Taylor's theorem for the scalar mark gives the same bound after the V_N^{k/2} normalization. The finite-time mark differs from e by exponentially little on a fixed disk. Outside this expanding central arc, the characteristic estimate for the mark and for the unmarked positive polynomial makes the scaled integral superalgebraically small. These bounds are uniform on bounded z_N. Exponential suppression makes the left side of (3) exponentially small times a polynomial.

The Hermite polynomials have real simple roots; for example integration by parts gives orthogonality of H_k to every polynomial of degree <k with Gaussian weight, and multiplying by the product of its sign-changing real root factors proves it must have k distinct sign changes. Thus z_N lies within O(N⁻¹/²) of a root of H_k. Successive differences z_{N+1}−z_N are O(N⁻¹/²) by (2) and boundedness of z_N. The finite separated root set implies one single root q is selected for all sufficiently large N. Taylor expansion of (3) at q gives

    L−μ_N = q sqrt(V_N) + B(κ_N/V_N) + O(N⁻¹/²),                  (4)

where B(v)=−[e_{k+1}H_{k+1}(q)+e_k v H_{k+3}(q)/6]/[e_k H_k'(q)] is a fixed affine function. Since ΔV_N and Δκ_N are bounded, the successive differences of the right side of (4) tend to zero. We obtain

    ΔL_T − Δμ_N → 0,     ΔL_T = ⌊c(T+1)⌋−⌊cT⌋ ∈ {0,1}.           (5)

By (2),(5), dist(j(θ_{N+1}),{0,1})→0. Every tail of the genuine orbit is dense, and j is continuous. Hence j takes values in {0,1} everywhere, so it is constant on each connected component. Haar measure gives each of the p components mass 1/p. Its mean c must consequently be m/p for some integer 0≤m≤p. This contradicts the hypothesis of (1) and proves the claimed exponential limsup.

At m/p with a genuine entrance zero the proof also gives a further necessary condition for loss of the positive exponential limsup: the entire function j is componentwise 0 or 1, and the actual componentwise values agree eventually with the floor increments via (5). If one phase point has certified j strictly separated from {0,1}, (1) follows there as well. This last statement is an additional sufficient test for physical divergence, not an assumption that the exceptional integer pattern is impossible.
