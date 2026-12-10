# De-Poissonization and an exact dual energy identity for the true matched row

Coauthors: `/root/matched_joint` and `/root@ckd-20261210-checkpoint05`, continuation run 05, 2026-12-10. Version 02 records the main agent’s contribution to the continuous semigroup dissipation route; no mathematical text changes. Candidate subtheorem for B3.3-universal, not an independent review or a parent closure. The original physical iteration is unchanged. The continuous equation below is only a comparison of its outputs, justified by an exact identity and a uniform approximation theorem. No new observed labels, step size, metric, or physical target are introduced.

## 1. Fixed objects and conclusions

Fix the original compact finite-frequency real AR(2), its actual G, its initial state, and its real physical output y. For a prefix T write

    S_T = diag(sqrt(kappa_1),...,sqrt(kappa_T)),
    A_phys = diag(Z)^{-1} Q_phys,       M_phys=I-A_phys,
    A = S_T^{-1} A_phys S_T = diag(Z)^{-1} Q,
    Q_{ts}=1_{s<=t}<f_s,f_t>,          M=I-A,       b=S_T^{-1}y.

Thus f_t is the actual unit Fock feature and Z_t is still the original physical row denominator, not the row sum of the normalized Gram matrix. In particular c T<=Z_T<=C T and Z_T>=1. The exact integer-layer residual is

    r^{(L)}=r^*+M_phys^L(y-r^*),

where r^* is the genuine source fixed-point residual on the same prefix. Define, for comparison at a real depth s>=0,

    r_ct(s)=r^*+exp(-s A_phys)(y-r^*).                            (1)

This solves r_ct'=-A_phys r_ct+diag(A_phys)y and starts from y. It is not substituted for the user's algorithm.

**Uniform comparison theorem.** With the unchanged actual matrices and physical labels,

    sup_{T>=1} ||r_T^{(floor(s))}-r_ct,T(s)|| --> 0
                     as the real number s-->infinity.           (2)

The corresponding homogeneous statement is also uniform over all T:

    sup_{T>=1}|(M^{floor(s)}b)_T-(exp(-s A)b)_T| --> 0.           (3)

Consequently the original arbitrary-joint-path matched-row assertion is equivalent to

    r_ct,T(s) --> 0             jointly as T,s-->infinity.        (4)

The equivalence uses the same fixed true system in both directions. Equation (4) is not proved here.

There is also the exact dual row identity in Section 4. It provides an arithmetic-free continuous-depth energy budget, and identifies a concrete optional pointwise estimate that would close the joint problem by the already proved dense-class implication.

## 2. A uniform logarithmic bound for the actual homogeneous coefficients

Let h_{T,L}=(M^L b)_T and use the genuine resolvent R_T(w)=(1+p)u_T(p), p=w/(1-w), from `layer_modulus_v02.md`. That manuscript and its accepted dependencies give

    sup_{T,v}|u_T(-1/2+iv)|<=C,
    eta_N:=sup_{T>=1,n>=N} sqrt(n)|h_{T,n+1}-h_{T,n}| --> 0.     (5)

First, uniformly in all T and integers n>=0,

    |h_{T,n}| <= C(1+log(2+n)).                                 (6)

For n=0 the physical input is bounded. For n>=1 subtract the zero coefficient in the exact boundary integral for R_T. With p=-1/2+iv this gives h_{T,n}-h_{T,0} as the integral of (w^{-n}-1)u_T(p)dv/p, up to a constant of modulus 1/(2 pi) and orientation. On |v|<=1 use |p|>=1/2. On |v|>=1 use

    |w^{-n}-1|<=C min(1,n/|v|),      |p|>=|v|.

The integral is bounded by C[1+integral_1^infinity min(1,n/v)dv/v], which is O(1+log(2+n)). This argument first takes each finite-prefix coefficient exactly; the subtracted integrand is absolutely integrable with the displayed bound. Equation (6) follows.

The finitely many physical coordinates obey the same bound after multiplication by their bounded sqrt(kappa_T). Below either the normalized scalar form or this vector-valued physical form can be used.

## 3. Exact Poisson identity and its removal

For each finite prefix the ordinary matrix exponential gives the exact absolutely convergent identity

    exp(-s A)=exp(-s) sum_{n>=0} s^n M^n/n!,                    (7)

since A=I-M. If N_s has the Poisson distribution with mean s, then the homogeneous terminal value on the left is E h_{T,N_s}. No randomization of the physical algorithm is being assumed; this is an identity of finite matrices.

Put l=floor(s) and take s large enough that l>=2. On N_s>=l/2, telescoping (5) along the indices between l and N_s gives

    |h_{T,N_s}-h_{T,l}|
       <= eta_{floor(l/2)} |N_s-l| / sqrt(floor(l/2)).           (8)

This bound is valid even for arbitrarily large N_s. Moreover

    E|N_s-l| <= E|N_s-s|+1 <= sqrt(s)+1,

using the exact Poisson variance s. The expectation of (8) is therefore O(eta_{floor(l/2)}), uniformly in T.

On N_s<l/2, equation (6) bounds the difference by C log(2+l). The tail probability is exponentially small: since l<=s, Markov's inequality applied to 2^{-N_s} gives

    P(N_s<l/2) <= P(N_s<s/2)
       <= exp[-c s],         c=(1-log 2)/2>0.                  (9)

Indeed E 2^{-N_s}=exp(-s/2). Combining (8)–(9) yields the explicit qualitative envelope

    sup_T |h_{T,l}-(exp(-sA)b)_T|
       <= C eta_{floor(l/2)}+C log(2+l)exp(-c s) -->0.          (10)

This proves (3). All constants are fixed-system constants.

To restore the source correction, the accepted true residual stability theorem gives

    q_T := sup_{n>=0}||(M_phys^n r^*)_T|| -->0  as T-->infinity. (11)

By (7), ||(exp(-s A_phys)r^*)_T||<=q_T at every real s. Thus the difference of the two propagated source corrections is at most 2q_T. Given a positive tolerance, first choose a finite terminal cutoff so this is small beyond it. For each of the finitely many remaining T, all eigenvalues of A_phys are the positive numbers 1/Z_j and all eigenvalues of M_phys have modulus less than one. Hence both propagated terms tend to zero as s tends to infinity, uniformly over that finite terminal set. This proves uniform convergence over every T for the correction difference. Together with (10) and bounded physical scaling it proves (2).

The two joint assertions are now equivalent directly from (2), with floor(s) tending to infinity. The source correction in (1) also tends to zero uniformly in s at late T by (11) and r_T^*-->0. One may therefore equivalently study only (exp(-s A)b)_T in normalized coordinates.

## 4. Exact continuous dual row energy

The following identities hold for any fixed finite prefix with real unit features and positive Z_j; their application here uses the actual objects above. Let

    m(s)=e_T^* exp(-s A),
    K_j(s)=sum_{k=j}^T m_k(s) f_k/Z_k,       K_{T+1}(s)=0,
    D_j(s)=K_j(s)-K_{j+1}(s)=m_j(s)f_j/Z_j.

All quantities in this section are real. Causal multiplication gives exactly

    m_j'(s)=-<K_j(s),f_j>,
    D_j'(s)=-P_j K_j(s)/Z_j,                P_j=f_j f_j^*.       (12)

For any fixed nonnegative nondecreasing weights a_1,...,a_T, define

    E_a(s)=sum_{j=1}^T Z_j a_j ||D_j(s)||^2.

Since D_j lies in the range of P_j, differentiating and using (12) gives

    E_a'(s)=-2 sum_j a_j <D_j,K_j>.

The identity 2<D_j,K_j>=||K_j||^2-||K_{j+1}||^2+||D_j||^2 and finite summation by parts yield

    -E_a'(s)
      = a_1||K_1||^2
        +sum_{j=2}^T(a_j-a_{j-1})||K_j||^2
        +sum_{j=1}^T a_j||D_j||^2.                             (13)

Initially only D_T is nonzero, with D_T(0)=f_T/Z_T. Hence E_a(0)=a_T/Z_T. Since A is lower triangular with strictly positive diagonal, exp(-sA) tends to zero for each fixed prefix, so E_a(s) tends to zero. Integrating (13) proves the exact finite-prefix equality

    integral_0^infinity [a_1||K_1||^2
      +sum_{j=2}^T(a_j-a_{j-1})||K_j||^2
      +sum_{j=1}^T a_j||D_j||^2] ds = a_T/Z_T.                 (14)

Two useful instances are

    integral_0^infinity [||K_1||^2+sum_j||D_j||^2] ds=1/Z_T,

    integral_0^infinity [sum_j||K_j||^2+sum_j j||D_j||^2] ds
                                                     = T/Z_T. (15)

In the physical compact model, T/Z_T is uniformly bounded. Equations (12)–(15) require no arithmetic, phase averaging, or replacement of the actual metric.

For comparison, the normalized physical generator is accretive in the exact norm ||x||_Z^2=sum_j Z_j|x_j|^2, because

    Q+Q^*=I+Gram(f_1,...,f_T),
    2 Re<x,A x>_Z=||sum_j x_j f_j||^2+sum_j|x_j|^2.            (16)

Thus exp(-sA) is contractive in that norm. The gauge S_T must be retained when converting (16) to physical coordinates. The stronger weighted identity (13) makes explicit what a norm-contraction statement alone does not show.

## 5. The pointwise estimate not supplied by this energy identity

For a bounded feature drive G=(G_j), define exactly as in the accepted prefix theorem

    b[G]_t=<sum_{j<=t}G_j,f_t>/Z_t.

Rearranging finite sums gives the exact input-output identity

    (exp(-sA)b[G])_T=sum_{j=1}^T <G_j,K_j(s)>.                 (17)

Introduce the positive semidefinite real matrix

    C_T(j,k)=min(j,k)<f_j,f_k>/(Z_j Z_k).

It is a Gram matrix of the vectors 1_{ell<=j}f_j/Z_j indexed by ell=1,...,T. Therefore

    sum_j||K_j(s)||^2
      =[exp(-sA) C_T exp(-sA^*)]_{TT}.                         (18)

Here the adjoint in (18) is the ordinary Euclidean transpose, since m is an ordinary row and C_T has been defined in those same coordinates. This differs from the adjoint in a weighted operator sandwich.

An optional sufficient continuation estimate is

    sup_{T>=1,s>=0} T [exp(-sA) C_T exp(-sA^*)]_{TT}<infinity. (19)

If (19) holds for the actual fixed system, Cauchy-Schwarz in (17) gives a uniform terminal bound C sup_j||G_j||. The accepted dense approximation b=A d+e+b[R] has sup||R_j|| arbitrarily small; its A d and e parts already converge at the terminal for all diverging integer depths, are uniformly bounded, and hence also converge after the exact Poisson average (7). Applying the bound from (19) to b[R], then sending its norm to zero, proves (4), and (2) gives the original discrete joint convergence. Thus (19) is a concrete sufficient route.

The proved statement (15) is only

    integral_0^infinity [exp(-sA) C_T exp(-sA^*)]_{TT} ds
                                                      <=T/Z_T.

It does not prove (19), the analogous Loewner inequality, or the original universal assertion. In particular one must not replace an integrated energy budget by a bound at each specified depth. No failure of (19) for a manufactured Gram matrix would be a fixed physical AR(2) counterexample. All claims of this manuscript stop at (2)–(18) and the explicitly conditional implication from (19).
