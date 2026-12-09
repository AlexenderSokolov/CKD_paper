# BP.3. An effective source tail on a circle with any actual metric

Author: research_bfixed. Original BP.3 question SHA-256: `3839df321075dc40f09eb0eb2aafd155de5cdb002ec41429ec122f012269fafe`. The result concerns an entire nonperiodic subdomain of [§6.3](../../../tasks/B_DEPTH_ALL_REMAINING.md). Two independent nonauthor reviews are pending. The author does not assert parent closure.

## 1. Statement in original units

Take the real AR(2), adjacent states, genuine labels, unit update and zero initialization of [B2 §§2–5](../../theory/B2.md). Write the compact phase group as a torus times a finite group, with additive step α, normalized Haar probability and phase function θ ↦ w(θ)=G^{1/2}z(θ). The actual G can be any positive definite matrix. Use constants M ≥ sup ||w|| and B ≥ exp(M²/2)||BG^{-1/2}||_F, where the B in BG^{-1/2} denotes the physical AR readout. To avoid the name collision write B_* for the latter scalar upper bound below. Let p be the order of the finite component. Suppose the connected torus has dimension one. Use angular period 1. Set D ≥ sup ||∂w/∂θ||, taking the supremum over all finite components. M and D can be bounded by sums of norms of the finitely many Fourier coefficients of w and of its derivative, with the integer frequencies in the chosen circle coordinate. These data can be supplied by the same exact relation basis as in B2. They include one-dimensional resonant multifrequency images.

For n ≥ 1, set L_n = (1+2√n)D. For any nonnegative integer k and 0<h≤1/2 define

    d_k = binomial(m+k,k),        m = ambient real dimension of w,
    τ_k² = min(1, e^{M²} M^{2(k+1)}/(k+1)!),
    I_n(k) = d_k/(n+1) + 4τ_k²,
    A_n(k,h) = L_n h + sqrt(p I_n(k)/(2h)).                    (1)

Then for every T ≥ n+1 the physical source fixed point obeys

    ||r_T^*|| ≤ B_* min(1,A_n(k,h)).                          (2)

The same n bounds the entire infinite suffix, with no arithmetic condition on the rotation. In particular, take n=2^{6j}, h=2^{-4j}, k=6j, j≥1. Then A_n → 0. Both contributions in (1) are O(2^{-j}(1+j)^{m/2}) at fixed inputs. To obtain T_0(ε,δ), for 0<δ<ε, search the stated integers with outward arithmetic for B_* A_n<ε-δ and return n+1. Strict slack ensures termination; implement the tests by dovetailing precision and j so an equality cannot stall the search. If a zero readout is already certified, all slots are exact. A known B_* ≤ ε-δ also suffices at T=1. All returned integers are sufficient. Finite groups alone have the independent periodic bound in [long-depth §4](../../theory/B_PROPAGATION_LONG_DEPTH.md).

## 2. Monotone backwards test

Write ν(θ)=exp(-||w(θ)||²/2)Φ(w(θ)), P(θ)=I-ν(θ)ν(θ)^*. For n preceding slots put

    F_n(θ)=||P(θ-nα) P(θ-(n-1)α) ... P(θ-α)ν(θ)||,     F_0=1. (3)

The previous slot acts first on the vector. F_n decreases with n, pointwise at the same endpoint. The actual source error operator before slot T is W_g P_1 ... P_{T-1}. Contraction of all older left factors and multiplication by the actual feature norm imply

    ||r_T^*|| ≤ B_* F_n(θ_T)      (T≥n+1).                    (4)

No projection of W_g to an unknown observable space is used.

## 3. Effective Haar trace bound in every dimension

Start a forward window of N=n+1 slots at any phase. Let E be the sampling matrix with unit Fock feature rows ν_i^*, let H=EE^*, and let Q be the lower triangle of H including its diagonal. These are normalized coordinates, not the row-normalized layer matrix. Q+Q^*=I+H gives ||Q^{-1}||≤2 from Cauchy–Schwarz. The normalized source innovations operator for arbitrary initial coefficient v is J=Q^{-1}E. In fact the source projection recursion gives its i-th row as (ν_i)^* P_{i-1} ... P_1. Consequently the squared norm of that row is F_{i-1}(θ_i)^2. The energy telescoping identity for these orthogonal projections says ||Jv||²≤||v||².

Let R_k be orthogonal projection onto Fock degrees 0 through k. Its rank is d_k. For normalized features the omitted squared mass is bounded by τ_k², since the exponential Taylor tail above order k is at most e^{M²}M^{2(k+1)}/(k+1)!. Apply the energy inequality to d_k orthonormal basis vectors in R_k, and the bounded triangular inverse to E(I-R_k), to obtain the finite exact comparison

    sum_i F_{i-1}(θ_i)^2 = ||J||_HS²
       ≤ d_k+4||E(I-R_k)||_HS² ≤ d_k+4Nτ_k².                (5)

Average the initial phase with Haar probability. Each θ_i has that same probability law. Since F_{i-1}(θ)≥F_n(θ) at the *same* phase, (5) yields

    integral F_n² ≤ I_n(k).                                    (6)

This argument also works with arbitrary finite-dimensional phase dimension, and does not estimate a last bad index from a count of residual spikes.

## 4. Sensitivity in phase and the circle estimate

For a differentiable curve of normalized real features let ν_i' be its derivative. Along a coordinate with ||w'||≤D one has ||ν_i'||≤D. Indeed the overlap of normalized coherent states is exp(-||w-v||²/2), so the derivative has norm ||w'||. For any product of n such orthogonal projections and any unit initial v and terminal test u, differentiate its scalar matrix element. Write v_i for its forward input just before the i-th factor, u_i for the backwards propagated test just after that factor. Then ||v_i||,||u_i||≤1 and

    sum_i |<ν_i,v_i>|² ≤ 1,       sum_i |<ν_i,u_i>|² ≤ 1.

These are the two energy identities with opposite factor orders. Inserting P_i'=-(ν_i'ν_i^*+ν_i(ν_i')^*) and applying Cauchy–Schwarz to each sum bounds the differentiated matrix element by 2D√n, uniformly in both tests. The moving initial vector ν(θ) in (3) costs at most another D. Thus F_n is Lipschitz with constant L_n on each circle, including at zeros by the norm triangle inequality.

A circle arc of radius h in the endpoint component has total Haar probability 2h/p. For each point on that arc, F_n(endpoint) ≤ L_n h + F_n(point). Average on the arc and apply (6) and Cauchy–Schwarz. This proves (1)–(2). On the dyadic choice the Lipschitz term is O(2^{-j}); the dimension term under the square root is O(2^{-2j}(1+j)^m). The factorial outruns each fixed exponential in j, so its contribution is smaller eventually. All estimates are independent of small divisors; the constants refer to the actual system and angular parametrization.

## 5. Matched-row bridge and current limit of this argument

On the same prefix let A=D_Z^{-1}Q_phys, U=I-A and r^*=Q_phys^{-1}y using the original physical triangular kernel. [Long-depth §§2–3](../../theory/B_PROPAGATION_LONG_DEPTH.md) gives ||[U^L(y-r^*)]_T||≤P_T η_T^{L/2} with P_T²=sum_s w_s||y_s-r_s^*||²/w_T, η_T=1-min_s(1/Z_s)/2, w_s=ω_s Z_s/κ_s, ω_1=1, ω_2=1/2, ω_{s+1}=(1-1/Z_s)ω_s for s≥2. For the stated T_0 and each T≥T_0 search the least *certified sufficient* L with outward upper bound P_Tη_T^{L/2}<δ (or take any strictly sufficient integer). Every larger L then gives physical residual at most ε, without a physical monotonicity assumption. The existing system-dependent O(T log T + T log(1+1/δ)) sufficient scale controls nonnormal growth.

At individual (T,L) use the minimum of (i) the existing same-system short bound for the total physical residual, or its ideal point value plus its certified physical forcing remainder, (ii) the source bound (2) plus P_Tη_T^{L/2}. A short bound for a remainder alone cannot enter this minimum as a total error estimate. This proves every deep tail and the union with the certified short region in the circle domain. It does not classify every intermediate schedule.

For a torus of dimension r and Lipschitz bound D in each coordinate, the direct analog is rL_n h + sqrt(p I_n(k)/(2h)^r). The available estimates would require h sqrt(n)→0 and nh^r/d_k→∞ for this route to prove decay. They are incompatible for r≥2 even with d_k=1. The obstruction concerns this conversion of a Haar mean to an endpoint supremum. It supplies no higher-dimensional physical counterexample. General nonperiodic closures of dimension at least two remain open in the parent contract.
