# Matched row: physical first-hit depth on growing prefixes

Author: /root, run ckd-20261210-checkpoint05.
Status: frozen author corollaries v02; two independent non-author reviews pending.
Revision: clarify the frozen-parent coverage and that an equality bracket may span several integers; all mathematical formulas and proofs are unchanged.
Parents: B3.4 and B3.6. These results do not close either parent.

## 1. Fixed object and the depth being measured

Fix one real conservative AR(2) system in the frozen B domain, its legal adjacent initial state, and its actual positive definite G. The orbit closure H may be finite, connected, or have finitely many connected components. All frequency relations, physical output coefficients, and G stay fixed as T grows. Use the same actual q_G, causal A_T, diagonal drive, zero initial predictions, and T-1 revealed labels as B_METRIC_ORBIT. The physical vector error is

    r^(0)=y,    r^(L+1)=(I-A_T)r^(L)+diag(A_T)y.

Let f_L=(I-A_Haar)^L y on H. Its value is the actual vector physical ideal profile, including all output components and their cancellations. For epsilon>0 define the retrospective first-hit depth

    D_T(epsilon)=min{L>=0: ||r_T^(L)||_2<=epsilon},

with value infinity if the set is empty. This is the first depth that meets the original physical tolerance, not the smallest depth from which every later layer meets it. It is a performance quantity; computing D_T after revealing y_T does not change the model's permitted prediction information. No early-stopping policy with access to y_T is proposed.

A prescribed path L(T), the first-hit depth D_T(epsilon), and the all-later depth answer different questions. In particular, bounded first-hit depth does not imply that arbitrary much larger depths are safe.

## 2. Inputs and an explicit finite-depth comparison

We use the same-version accepted B_METRIC_ORBIT §§3-6. Write q_-=q_min, q_+=q_max, K_0=1+2q_+/q_->1, and

    Delta_T = Y/(q_- sqrt(T))
            + (2 Q_rho F_rho/q_-) epsilon_tilde_T,
    e_K(T) = S_K(K_0) Delta_T,
    S_K(K_0)=sum_{j=0}^{K-1}K_0^j,    S_0=0.

Here Y bounds the actual vector label norm, and Q_rho,F_rho,epsilon_tilde_T are exactly the constants and the nontrivial-character sum in that input. In particular

    epsilon_tilde_T =
       sum_{h notin Lambda} exp(-b|h|_1)
                  min(1,sqrt(c_h/T)),
    c_h=1/|sin(pi h.alpha)|.

The same source-variable Fourier tails and outward finite evaluations apply. For each fixed system Delta_T tends to zero and is nonincreasing. No polynomial or exponential small-divisor hypothesis is added. Exact character relations and effective input are needed if this expression is used as an effective stopping certificate; qualitative statements apply to all fixed parameters.

The derivation in B_METRIC_ORBIT §6 bounds the difference before taking the norm of the ideal term. Consequently, simultaneously for 0<=L<=K,

    ||r_T^(L)-f_L(theta_T)||_2 <= e_K(T).                    (1)

The equality at L=0 is exact; e_0=0. Formula (1) holds for every finite T,K. Replacing e_K(T) by a smaller already established bound for the same vector difference is legitimate, but a bound for total physical error alone is insufficient for this replacement.

The input also gives an explicit I_K(P) with

    ||f_K||_{infinity,H} <= I_K(P),

and I_K(P_K) tends to zero for
P_K=ceil(log(2K+1)/(2b)). These are real physical profiles; no worst-case arbitrary operator direction is introduced.

## 3. First-hit depths stay bounded for each fixed positive tolerance

**Theorem 1.** For every epsilon>0 there exist finite integers K_epsilon and T_epsilon, depending on this fixed physical system and epsilon, such that

    D_T(epsilon)<=K_epsilon       for every T>=T_epsilon.    (2)

Choose K_epsilon with I_K(P_K)<epsilon/3, and then T_epsilon with e_K(T)<epsilon/3 for all T>=T_epsilon. Such a K exists by the displayed ideal-layer bound and such a T exists by Delta_T decreasing to zero. Formula (1) gives

    ||r_T^(K_epsilon)|| < 2epsilon/3 < epsilon.

This proves (2). With the same certified input and relation-lattice interface as the input theorem, search for the two strict inequalities terminates and supplies a certificate. For arbitrary noncomputable real input this is an existence statement.

When y is identically zero, D_T(epsilon)=0 for every T and every epsilon>=0. If epsilon>Y, K=0 suffices. Equality epsilon=Y is decided from the actual zero-layer label and also has D_T=0 because ||y_T||<=Y. Thus no fictitious positive depth is required for a large tolerance.

The theorem permits T_epsilon to be very large and places epsilon before the limit T->infinity. A simultaneous shrinking tolerance requires the quantitative condition in §6. The stronger assertion that all L>=K_epsilon succeed is not part of (2).

## 4. Exact first-hit profiles, necessary bounds, and integer budgets

For integer K>=0 define

    m_K(theta)=min_{0<=L<=K} ||f_L(theta)||_2,
    U_K=max_{theta in H} m_K(theta),
    V_K=min_{theta in H} m_K(theta),
    M_{T,K}=min_{0<=L<=K} ||r_T^(L)||_2.

These are continuous scalar profiles on the actual compact closure. U_K and V_K are nonincreasing, and U_K tends to zero since U_K<=||f_K||_infinity. The finite-minimum map is 1-Lipschitz in the maximum coordinate error. Hence (1) gives

    |M_{T,K}-m_K(theta_T)|<=e_K(T).                           (3)

In particular, at the same terminal slot and the same physical tolerance,

    m_K(theta_T)<=epsilon-e_K(T)  => D_T(epsilon)<=K,
    m_K(theta_T)> epsilon+e_K(T)  => D_T(epsilon)>K.          (4)

The second statement is an actual necessary lower bound: every original depth 0,...,K fails. It retains all vector and layer cancellations. It is not inferred from a slow matrix eigenvalue.

The phase sequence visits every nonempty relatively open set of H infinitely often. This follows from the Haar empirical convergence in B2 §3 and full Haar support. Combining this recurrence with (3), for each fixed integer K,

    limsup_{T->infinity} M_{T,K}=U_K,
    liminf_{T->infinity} M_{T,K}=V_K.                        (5)

For example, choose a maximizer of m_K. Each neighborhood on which m_K>U_K-eta has positive Haar measure and infinitely many visits; e_K(T)->0 gives the lower inequality for the limsup. The upper inequality is uniform. The argument at a minimum is identical. Finite H is included, since each of its points is visited repeatedly.

Let

    B(epsilon)=min{K: there is T_0 such that
                          D_T(epsilon)<=K for all T>=T_0},
    K_le(epsilon)=min{K: U_K<=epsilon},
    K_lt(epsilon)=min{K: U_K< epsilon}.

All three numbers are finite by Theorem 1. The exact integer bracket is

    K_le(epsilon)<=B(epsilon)<=K_lt(epsilon).                (6)

For the lower bound, any K<K_le has U_K>epsilon. By (5), the true minimum over all depths <=K exceeds epsilon infinitely often. For the upper bound use the positive gap epsilon-U_{K_lt} and take e_{K_lt}(T) below it. Since the nonnegative integer sequence D_T is eventually bounded, B(epsilon) also equals limsup D_T(epsilon).

If epsilon is different from every U_K, the two integers in (6) coincide, so

    limsup_T D_T(epsilon)=min{K: U_K<epsilon}.               (7)

This is a necessary-and-sufficient eventual layer budget, including integer rounding, for every tolerance outside a countable explicitly defined set. The adjacent budget K-1 fails at infinitely many actual slots of the same fixed orbit. At an equality epsilon=U_K, (6) is the valid statement; (5) alone cannot select the exact integer inside this bracket; a plateau in U_K may leave several candidate integers. Section 7 gives a real AR(2) equality witness.

There is an analogous liminf bracket using V_K:

    min{K: V_K<=epsilon} <= liminf_T D_T(epsilon)
                         <= min{K: V_K<epsilon}.            (8)

The right integer exists because V_K<=U_K->0. If V_K<epsilon, an open set of phases has m_K<epsilon with a positive gap, and visits to that set yield D_T<=K infinitely often. If V_K>epsilon, every sufficiently late slot has D_T>K. This proves (8). Equality values are again retained.

## 5. The exact frequency of terminal slots needing a given budget

For any fixed K and epsilon>0 satisfying

    m_H{theta: m_K(theta)=epsilon}=0,

the original single-orbit first-hit depths obey

    lim_{n->infinity} (1/n) # {1<=T<=n: D_T(epsilon)<=K}
       =m_H{theta: m_K(theta)<epsilon}.                     (9)

Proof: fix eta>0 and discard the finite prefix where e_K(T)>=eta. The indicator in (9) is sandwiched between those of m_K<=epsilon-eta and m_K<=epsilon+eta. Choose eta decreasing to zero through continuity points of the distribution of the continuous function m_K. Haar empirical convergence applies to these sublevel sets by continuous approximation from above and below on compact H. The assumed zero boundary measure makes the two limits equal.

Each scalar distribution has at most countably many atoms: for each integer n there can be only finitely many atoms with mass >=1/n. The union over all K is still countable. Thus (9) holds simultaneously for every integer K at every epsilon outside one countable fixed-system set. The probability of first hit exactly at depth j is the difference between the expressions for budgets j and j-1, with the budget -1 frequency defined as zero. All frequencies refer to the same actual fixed orbit; no resampling or variation of system members occurs.

An explicit upper description of exceptional tolerances follows from analyticity. On each positive-dimensional connected component, unless ||f_L||_2^2 is constant, a level set has Haar measure zero. The usual proof is local induction on dimension: expand a nonzero analytic function in one coordinate; outside the null zero set of one nonzero analytic coefficient its one-dimensional zeros are isolated; Fubini and a countable chart cover finish. On a finite component each point is treated directly. Since m_K=epsilon implies ||f_L||=epsilon for at least one L<=K, positive boundary mass can occur only among the constant-norm levels of some ideal layer on a connected component. This description is not used to suppress any equality case.

## 6. Quantitative shrinking-tolerance and certificate form

For arbitrary integer budgets K_T>=0 and positive tolerances epsilon_T, equation (4) remains valid without taking limits. In particular, if for some fixed 0<eta<1,

    e_{K_T}(T)<=eta epsilon_T,                               (10)

then the same actual slot satisfies

    m_{K_T}(theta_T)<=(1-eta)epsilon_T  => D_T(epsilon_T)<=K_T,
    m_{K_T}(theta_T)> (1+eta)epsilon_T  => D_T(epsilon_T)> K_T. (11)

For an eventual uniform budget choose a strict physical gap epsilon-U_K, not a solver-error gap. Finite outward computation can bound m_K and U_K through interval values of the ideal profiles and certified derivative/Fourier tails. Continuous finite-dimensional maximization with a known modulus can approximate U_K to any positive accuracy. Effective evaluation of the Haar profiles uses the same explicit closure and effective parameter interface as §2, not an oracle for the unknown true residual.

Neither (10) nor the old exponential S_K estimate covers every growing path. Therefore this section is a quantitative first-hit interface, not a resolution of BP.2 or the arbitrary-joint-path problem.

## 7. A legal equality witness: the ideal integer can be one layer too small

Take a scalar real system

    x_(t+1)=x_(t-1),   x_0=-1,  x_1=1,
    G=(log 2)/4 I_2.

Its companion matrix is orthogonal; z_t=(x_t,x_(t-1)) is a valid alternating adjacent trajectory. The real physical label is y_t=x_(t+1)=(-1)^t. The actual source kernel equals 1 for matching parity and c=1/2 for opposite parity, including Q_tt=1. The two-point Haar row matrix has alternating-label eigenvalue (1-c)/(1+c)=1/3. Consequently

    f_L=(2/3)^L y,     U_K=V_K=(2/3)^K.

The zero-layer physical norm is always 1. Directly from the original one-layer recursion,

    ||r_T^(1)|| =
       2/3 + 4/(3T),                 T even,
       2(T+1)/(3T+1),                T odd.                 (12)

For even T there are T/2 same and T/2 opposite labels. For odd T there are (T+1)/2 same and (T-1)/2 opposite labels. In either case compute r=y-Ay+diag(A)y with those exact counts, which gives (12). It includes T=1.

At epsilon=2/3, every finite T has ||r_T^(1)||>epsilon, so D_T(epsilon)>1. At depth two the norm converges to 4/9<2/3 by (1), hence D_T(2/3)=2 for every sufficiently large T. Thus

    K_le(2/3)=1,    B(2/3)=K_lt(2/3)=2.                    (13)

The naive inclusion of the ideal equality in a sufficient one-layer rule would return the wrong integer on this true physical system. For every epsilon strictly between 2/3 and 1, the first-hit depth is eventually 1. At epsilon=3/4, (12) shows one-layer success for all T>=15 and failure at T=14, giving the exact all-late one-layer start. This last start is a check of (12), not a theorem that all depths later than one also succeed.

The accompanying Fraction-only checker evaluates the original strict-past prediction update on finite prefixes, then compares its physical residuals with (12) and the claimed adjacent-layer behavior. Its finite tests support implementation and indexing only; the infinite assertions above follow from the proofs.

## 8. Parent coverage and remaining obligation

New: for the entire frozen compact finite-frequency domain and arbitrary actual G, fixed positive physical tolerance has bounded first-hit depths as T grows; the same-system profiles give necessary-and-sufficient eventual integer budgets away from equality, an equality bracket, exact layer-budget frequencies, and certified shrinking-tolerance comparisons. The alternating equality witness shows why ideal threshold equality needs independent treatment.

Remaining original obligations include the uncovered source depth domains and specified log/power/linear schedules, the general matched-row joint-path question, same-orbit quantitative Duhamel comparisons, and the same-system physical necessary/sufficient pairings required by the frozen B task card. The first-hit equality values in (6) retain their explicit bracket. Section 6 supplies an optional shrinking-tolerance certificate; it does not add an unrestricted shrinking-tolerance or arbitrary adaptive-stopping classification to the original contract. The previously proved fixed-point all-later tails remain accepted. No parent completion count is changed by this manuscript.

