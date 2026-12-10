# Continuous terminal covariance: exact weighted contractions and a strict factorization obstruction

Author: `/root/joint06`, continuation run 06, 2026-12-10. Base repository commit: `e0de3a3e6f90db714c519230a4eaff630f1c5704`. This is an authored mathematical continuation, not an independent review or an acceptance record. The original B3.3-universal and matched-row B3.3-paths contracts are unchanged. All new artifacts from this author are confined to `Bjoint_run06/`.

## 1. Original scope and the precise status of this manuscript

The original question fixes one real compact finite-frequency AR(2), one actual SPD metric G, its actual adjacent initial state, the true physical label y_t=Bz_t, zero initial predictions, unit layer gain, and the original matched-row denominator including its diagonal. The terminal slot T has only N=T-1 revealed labels. B3.3-universal requires the physical terminal error to tend to zero along **every** T,L tending to infinity, or a legal fixed-system counterexample. The prescribed-path contract separately retains the logarithmic, power, linear, and sufficient all-tail paths.

The accepted continuous-depth interface reduces this to the same physical matrices at continuous depth. Its still-unproved sufficient covariance bound is

    sup_{T>=1,s>=0} T [exp(-s A_T) C_T exp(-s A_T^*)]_{TT}<infinity.       (1)

Here A_T is in unit-feature coordinates and * means the ordinary Euclidean adjoint. This manuscript proves an exact family of diagonal Lyapunov metrics, gives a sufficient full-matrix factorization for (1), and **disproves that factorization with a single actual irrational-circle system**. The latter obstruction does not disprove (1), does not disprove physical joint convergence, and does not reopen any accepted conformal-domain theorem.

The original universal contract digest is `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1`; the original path-contract digest is `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4`. Exact dependency bytes are listed in the accompanying SHA-256 manifest. No ledger or reviewed historical body is changed.

## 2. Coordinates, maps, and constants

For a fixed prefix, use the actual unit Fock features f_j, ||f_j||=1, and the original physical row sums Z_j. Set

    Q_{ij}=1_{j<=i}<f_j,f_i>,
    D=diag(Z_1,...,Z_T),   A=D^{-1}Q,
    B_T G |_i = <sum_{j<=i}G_j,f_i>/Z_i,
    C_T=B_T B_T^*.

Thus

    C_T(i,j)=min(i,j)<f_j,f_i>/(Z_i Z_j).                         (2)

The complexified formulas may be read with column vectors and the usual conjugate transpose; in the real physical system they reduce to real transpose. A scalar physical output is normalized by b_t=y_t/sqrt(kappa_t). The original physical matrix is A_phys=S A S^{-1}, S=diag(sqrt(kappa_t)); Z_j is not replaced by the row sum of Q.

Fix q_->0 and q_+<infinity such that every actual source-kernel value lies between q_- and q_+. Then

    q_- j <= Z_j <= q_+ j.                                     (3)

Only this comparison is used in the numerical constants below. The exact algebra in Section 3 needs merely Z_j>0 and unit f_j.

## 3. A full family of exact diagonal Lyapunov metrics

Let a_0=0 and let a_1,...,a_T be strictly positive and nondecreasing. Define

    H_a=diag(a_j/Z_j),
    C_a(i,j)=a_min(i,j) <f_j,f_i>/(Z_i Z_j),
    J_a=diag(a_j/Z_j^2).

Then the exact matrix identity is

    A H_a + H_a A^* = C_a + J_a.                               (4)

To check every entry: when i>j, the only nonzero off-diagonal contribution on the left is Q_ij a_j/(Z_i Z_j). When i<j it is the adjoint entry with a_i. On the diagonal the left is 2a_i/Z_i^2, whereas C_a contributes a_i/Z_i^2 because ||f_i||=1 and J_a supplies the second copy.

Moreover C_a is positive semidefinite. Indeed, with increments delta_l=a_l-a_{l-1}>=0,

    C_a(i,j)=sum_l delta_l 1_{l<=i}1_{l<=j}<f_j,f_i>/(Z_i Z_j).

This is a sum of Gram matrices. Consequently

    exp(-sA) H_a exp(-sA^*) <= H_a,          s>=0.              (5)

Differentiate the left side. Since A commutes with its exponential, its derivative is the negative of exp(-sA)(C_a+J_a)exp(-sA^*), which is negative semidefinite. Integrate from zero to s. This proves (5) without any assertion that C_a itself is a Lyapunov covariance.

Equivalently, exp(-sA) is a contraction in the primal norm

    ||x||_{H_a^{-1}}^2=sum_j (Z_j/a_j)|x_j|^2.

For a_j=j^p, every p>=0 is allowed (the p=0 case means a_j=1 for j>=1 and a_0=0). In particular:

* p=0 gives H_0=diag(1/Z_j), hence the previously used primal Z-weighted contraction.
* p=1 gives H=diag(j/Z_j), whose condition number is at most q_+/q_- by (3). Therefore

      ||exp(-sA)||_{2->2} <= sqrt(q_+/q_-),                    (6)

  for all prefixes and all real s>=0, using only the actual fixed kernel bounds.
* General p gives contraction with weight Z_j/j^p. This is an exact family, without an arithmetic restriction or asymptotic replacement of Z_j.

For p=1, equation (4) is

    A H + H A^* = C_T + diag(j/Z_j^2).                         (7)

It is the matrix form of the accepted a_j=j dual energy identity. The useful addition here is its direct norm consequence and the factorization analysis below. Equation (5) concerns H, not C_T; it is compatible with the accepted legal 12-cycle counterexample to contraction of C_T.

There is also a simple one-sided comparison that goes in the opposite direction from the sufficient factorization in Section 4:

    A H A^* <= q_-^{-1} C_T.                                  (8)

Let B_0=D B_T, and let U map a scalar sequence x to the feature-valued sequence (x_j f_j)_j. Then Q=B_0 U and UU^* is the block diagonal projection diag(P_j), P_j=f_j f_j^*. Since H<=q_-^{-1}I,

    Q H Q^* <= q_-^{-1} B_0 U U^* B_0^*
              <=q_-^{-1}B_0 B_0^*.

Conjugating by D^{-1} proves (8). Thus the dissipated covariance controls a squared generator; the reverse domination cannot be inferred from this calculation.

## 4. A sufficient full-matrix factorization and its exact drift interpretation

Consider the following optional hypothesis for a fixed system:

    C_T <= K A_T H_T A_T^*       for every T,                  (F)

with one finite K independent of T. If (F) were true, (1) would follow. In fact, by commutation and (5),

    E C_T E^* <= K A E H E^* A^* <= K A H A^*,
    E=exp(-sA).

The terminal diagonal obeys

    [A H A^*]_{TT}
       = Z_T^{-2} sum_{j<=T}(j/Z_j)|<f_j,f_T>|^2
       <= q_-^{-1} T/Z_T^2 <= q_-^{-3}/T.                    (9)

Therefore (F) would give (1) with constant K q_-^{-3}. The accepted dense-drive/de-Poissonization implication would then give the original arbitrary joint convergence. This is a conditional implication, not an assumed property.

Since A is invertible on each finite prefix, (F) is equivalent to

    || H_T^{-1/2} A_T^{-1} B_T ||_{ell2(H)->ell2} <= sqrt(K),  (10)

uniformly in T. This follows by conjugating (F) by A^{-1}, A^{-*}, and H^{-1/2}; conversely the operator-norm bound gives the same quadratic-form inequality.

The exact operator in (10) has no inverse row-denominator hidden in its causal recursion. For a feature drive G let x=A^{-1}B_T G. Then

    Qx=B_0G,
    V_1=G_1,
    x_t=<V_t,f_t>,
    V_{t+1}=(I-P_t)V_t+G_{t+1}.                              (11)

Indeed V_t=sum_{j<=t}G_j-sum_{j<t}x_j f_j gives both the triangular equation and the recursion. Consequently (F) is exactly the uniform finite-prefix estimate

    sum_{t<=T}(Z_t/t)|x_t|^2 <= K sum_{t<=T}||G_t||^2          (12)

for every feature drive, with x from (11). This is an all-input gain statement for a drift-driven Kaczmarz recurrence. It is stronger than a statement about the one physical derivative-feature drive and stronger than terminal-diagonal bound (1).

## 5. A single actual system disproves the optional factorization

### 5.1 Fixed real AR(2), metric, and true labels

Choose once and for all

    alpha=2 pi (sqrt(2)-1),       x>0,
    x_t=cos(t alpha),
    A_1=2 cos(alpha),            A_2=-1,
    z_t=(x_t,x_{t-1}),           y_t=x_{t+1},
    G= x/sin(alpha)^2 [[1,-cos(alpha)],[-cos(alpha),1]].       (13)

Take the actual adjacent initial state x_0=1, x_1=cos(alpha). The recursion is exact. The eigenvalues 1+cos(alpha) and 1-cos(alpha) of the matrix before its positive scalar multiple are positive, so G is SPD. Direct trigonometry gives

    z_t^T G z_s=x cos((t-s)alpha),       kappa_t=e^x.

This is one fixed compact finite-frequency real AR(2), with actual isometric metric. Its unit-feature Gram kernel and actual source kernel coincide:

    k(theta-phi)=exp(x(cos(theta-phi)-1)).

The kernel bounds can be q_-=e^{-2x}, q_+=1. The true physical labels remain those in (13); the quadratic-form tests below are auxiliary vectors used only to disprove (F), and are not relabeled as physical prediction errors.

Let

    c_n=(1/(2 pi)) integral_0^{2pi} k(theta)e^{-in theta}dtheta,
    d=c_0.

Expanding exp((x/2)(z+z^{-1})) gives, for n>=0,

    c_n=e^{-x} sum_{r>=0} (x/2)^{2r+n}/(r!(r+n)!)>0.         (14)

The negative coefficients equal c_n. The absolutely convergent Fourier series has sum 1, so c_n->0 as n->infinity. Also Z_t/t->d by the elementary uniform character averages of the fixed irrational rotation.

### 5.2 Suffix character averages

For each fixed integer n>=1, complexify the actual Fock feature map and put

    v_n=(1/(2 pi)) integral e^{in theta} f(theta)dtheta.

The Gram identity gives

    ||v_n||^2=c_n,
    <v_n,f(theta)> = c_n e^{in theta},                        (15)

with the equivalent conjugate convention if the inner product is chosen linear in its other argument.

The vector-valued function theta -> e^{in theta}f(theta) is norm continuous on the circle. Its consecutive means converge to v_n uniformly in the starting phase. One elementary proof uniformly approximates it by a finite vector-valued trigonometric polynomial and uses the finite geometric sum for each nonconstant retained character. Hence, uniformly over 1<=j<=T,

    (1/T) sum_{k=j}^T e^{in theta_k}f_k
       = ((T-j+1)/T)v_n + o(1),                              (16)

where theta_k=k alpha. To pass from long consecutive averages to this uniform statement, fix a sufficiently large averaging length m_0. Suffixes with length >=m_0 have the prescribed relative average error; suffixes shorter than m_0 contribute at most O(m_0/T). First send T to infinity and then the prescribed error to zero.

Testing (16) against f_j gives, with the same uniform error,

    (1/T) sum_{k=j}^T k(theta_k-theta_j)e^{in theta_k}
       = ((T-j+1)/T)c_n e^{in theta_j}+o(1).                  (17)

No Diophantine rate is invoked. n is fixed before the T limit in each instance.

### 5.3 The two quadratic forms

Define the auxiliary prefix vector

    q^{(T,n)}_t=(Z_t/T)e^{in theta_t}.                         (18)

From (2) and the exact Gram factorization of C_T,

    (q^{(T,n)})^* C_T q^{(T,n)}
       =sum_{j=1}^T ||(1/T)sum_{k=j}^T e^{in theta_k}f_k||^2.

Using (15)-(16) and the Riemann sum of (1-u)^2 gives

    lim_{T->infinity} (1/T) q^* C_T q = c_n/3.                (19)

Similarly,

    [A^* q]_j=(1/T)sum_{k=j}^T k(theta_k-theta_j)e^{in theta_k}.

Equation (17), H_jj=j/Z_j->1/d, and boundedness of H give

    lim_{T->infinity} (1/T)q^* A H A^* q = c_n^2/(3d).        (20)

For explicit justification of the weight limit, remove a fixed finite head, where the contribution divided by T tends to zero because (17) is uniformly bounded. On the remaining tail, j/Z_j differs uniformly from 1/d by an arbitrarily small amount once the head is chosen large. Then use the same Riemann sum. The uniform o(1) errors in (16)-(17) remain o(1) after dividing the summed squares by T.

If (F) held with one finite K, (19)-(20) would imply

    K >= d/c_n         for every fixed n>=1.                 (21)

But c_n->0 and d>0. Thus no finite K exists for this one fixed actual system.

All matrices in (F) are real. If a complex q violates the form inequality, writing q=u+iv shows that at least one real vector u or v violates it, because q^*Dq=u^T D u+v^T D v for a real symmetric difference D. The argument therefore disproves the real full-matrix assertion as well.

The system in (13) belongs to a previously accepted convergence domain. Accordingly, (21) is also a direct reason not to treat (F), (10), or (12) as a necessary condition for B3.3-universal. The actual terminal-diagonal condition (1) has not been disproved here.

## 6. A terminal-kernel representation that remains available

For the same actual A and a terminal row m(s)=e_T^*exp(-sA), retain the accepted definitions

    K_j(s)=sum_{k=j}^T m_k(s)f_k/Z_k,
    D_j=K_j-K_{j+1},        K_{T+1}=0,
    a_j=1/Z_j.

The accepted differential equations give

    K_j'(s)=K_{j+1}'(s)-a_j P_j K_j(s),
    K_j(0)=a_T f_T       for every j<=T.                       (22)

Taking the Laplace transform in s at Re lambda>0 and using equality of the two initial values gives the exact ordered filter recursion

    Khat_j(lambda)=[I-a_j P_j/(lambda+a_j)] Khat_{j+1}(lambda),
    Khat_T(lambda)=a_T f_T/(lambda+a_T).                      (23)

The factor in (23) equals (I+(a_j/lambda)P_j)^{-1}. Its operator norm is <=1 on the imaginary lambda axis away from zero and in the right half-plane. This is a statement about the frequency-domain factor. It does **not** imply a uniform time-domain amplitude bound for its product acting on the last exponential. In particular no step from H-infinity or integrated energy to pointwise amplitude is asserted.

Equation (23) is more restrictive than an arbitrary stable transfer function: the same actual features and actual denominators determine every factor, and the terminal vector is f_T. It is therefore still a possible route to (1) or to a weaker physical-drive estimate. The all-input factorization failure in Section 5 does not exclude this terminal representation.

## 7. Last established formula, first gap, and scope of evidence

The last unconditional formulas of this continuation are (4)-(8), the exact equivalence (10)-(12), the actual-system obstruction (19)-(21), and the terminal filter identity (23). The accepted original integrated energy remains

    integral_0^infinity [sum_j||K_j(s)||^2+sum_j j||D_j(s)||^2]ds
        =T/Z_T.

The first remaining pointwise gap is still a bound such as

    sup_{T,s} T sum_{j<=T}||K_j(s)||^2 < infinity,              (24)

or a weaker estimate controlling only the genuine derivative-feature drive. A proof of (24) would imply the original joint limit through the accepted dependency; the full-matrix factorization (F) is now excluded as a universal way of proving it.

The exact rational checker accompanying this manuscript verifies finite matrix identities and the stated Gram factorization on its declared finite sample. It does not certify the infinite-dimensional suffix limit, an original convergence theorem, or a fixed-system bad joint path. Those claims, and their limits, are proved above.

No original parent is self-accepted. B3.3-universal and the remaining matched-row part of B3.3-paths retain their original open status pending a full proof or legal counterexample and two distinct nonauthor reviews of that same final version.
