# Matched-row main line: precise continuation checkpoint after run 05

Author: `/root/matched_joint`, 2026-12-10. This note records the author's mathematical handoff, not a nonauthor review or an update of the original ledger. All new files from this task are under `Bjoint_completion/`; no historical reviewed bytes, original contracts, or primary ledger were changed. The root agent manages acceptance records and independent review receipts.

## 1. Original question still to decide

B3.3-universal asks for the physical last-slot residual of one fixed real compact finite-frequency AR(2), its fixed actual G, fixed initial state, true y=Bz, and the original zero-start gain-one matched-row recurrence, along **every** T,L tending to infinity. A full proof or one legal fixed-system bad joint path is required. None of the new work here closes this parent. The known source counterexample is separate.

Do not reopen the accepted actual-conformal, periodic, or analytic-strip-budget matched-row domains. The strip result includes the strict condition gamma<b in its own fixed-system notation. The new lemmas here do not require that arithmetic condition; the remaining original issue is still the untouched general actual-G, arbitrary-arithmetic domain.

## 2. Frozen author packets

| File | Frozen body SHA-256 | Authorship and scope |
|---|---|---|
| `layer_modulus_v02.md` | `0463893b38cfa9f333cf5ef45d41a167cabbaba5e505fe4ee26321816264575d` | `/root/matched_joint`; all fixed-order homogeneous depth differences are uniformly o(L^{-k/2}); actual residuals have a same-terminal modulus across sqrt(L) g_L neighboring layers. |
| `continuous_depth_interface_v02.md` | `d943bb9418d292b146b0cd277fb41906107c85fae240350f58b8b708af673c18` | Coauthors `/root/matched_joint` and `/root@ckd-20261210-checkpoint05`; uniform de-Poissonization, exact continuous dual energies, and an explicitly conditional covariance route. |
| `covariance_obstruction_v01.md` | `05802242b57bc62de8d8cb46daa09c651911b128c5d6afe24d821ac92fe15106` | `/root/matched_joint`; a legal fixed periodic actual-G system disproves constant-one full-matrix Loewner monotonicity of the proposed covariance. It is not a bad original prediction path. |

Each packet has a versioned dependency SHA file and an author manifest. Superseded v01 versions remain present. In the layer v02, the forward difference is exactly the coefficient at L+k, without an extra sign, and normalized/physical matrix coordinates are explicit. The continuous v02 differs from v01 only in its authorship/version record. The covariance certificate is replayed by `python3 -B verify_covariance_obstruction_v01.py` and uses exact rational arithmetic only.

The root agent has requested two different nonauthor reviews of the final versions. This note does not substitute for their decisions and does not self-sign mathematical acceptance.

## 3. The last unconditional formulas now available

Let S_T=diag(sqrt(kappa_t)), let A_phys be the original row matrix, and set A=S_T^{-1}A_phys S_T, M=I-A, b=S_T^{-1}y. Then

    A=diag(Z)^{-1} lower Gram(f),
    h_{T,L}=(M^L b)_T,
    sup_T L^{k/2}|Delta_+^k h_{T,L}|-->0   for every fixed k>=1.

The proof upgrades the accepted boundary response estimate to all fixed real-v derivatives by differentiating the genuine drive recursion and then using an elementary real Taylor estimate. It does not assert v u_T'(v)-->0. Boundary coefficient integration by parts gives the depth differences.

For a Poisson variable N_s of mean s, the finite-matrix identity is

    exp(-sA)=E M^{N_s}.

The square-root-scale increment estimate, E|N_s-s|<=sqrt(s), and the uniform actual coefficient bound O(log(2+L)) prove

    sup_T |h_{T,floor(s)}-(exp(-sA)b)_T|-->0.

The true fixed-point residual correction is uniformly stable at late T and decays at each finite T. Therefore the same uniform approximation holds for the true physical residuals. The original arbitrary joint limit is now equivalent to the continuous-depth **pointwise terminal** limit for these same actual matrices. Merely averaging depths has not been substituted for that limit.

For the exact continuous dual row, write

    m(s)=e_T^*exp(-sA),
    K_j(s)=sum_{k=j}^T m_k(s)f_k/Z_k,
    D_j=K_j-K_{j+1}=m_j f_j/Z_j,    K_{T+1}=0.

Then D_j'=-P_j K_j/Z_j. For every nonnegative nondecreasing a_j,

    E_a=sum_j Z_j a_j||D_j||^2,
    -E_a'=a_1||K_1||^2
          +sum_{j>=2}(a_j-a_{j-1})||K_j||^2
          +sum_j a_j||D_j||^2,
    E_a(0)=a_T/Z_T,          E_a(infinity)=0.

In particular,

    integral_0^infinity [sum_j||K_j(s)||^2
                         +sum_j j||D_j(s)||^2] ds=T/Z_T=O(1).  (A)

This is the exact final proven energy estimate. It is a depth integral, not a statement at an arbitrarily selected s.

## 4. Concrete optional next estimate

For an arbitrary bounded Fock drive G_j, define b[G]_t=<sum_{j<=t}G_j,f_t>/Z_t. Exact finite rearrangement gives

    (exp(-sA)b[G])_T=sum_j<G_j,K_j(s)>.

Let

    C_T(i,j)=min(i,j)<f_i,f_j>/(Z_iZ_j).

This is positive semidefinite, and

    sum_j||K_j(s)||^2=[exp(-sA)C_T exp(-sA^*)]_{TT}.            (B)

The adjoint in (B) is ordinary Euclidean transpose. The first unproved sufficient pointwise estimate in this route is

    sup_{T>=1,s>=0} T[exp(-sA)C_T exp(-sA^*)]_{TT}<infinity.   (C)

The constant may depend on the one fixed actual physical system. If (C) is established, Cauchy-Schwarz bounds the terminal output of every bounded feature drive by a fixed constant times its sup norm. The already accepted dense decomposition b=A d+e+b[R], with sup||R_j|| arbitrarily small, then proves continuous joint convergence; the A d and e components already converge and remain bounded under the exact Poisson average. The de-Poissonization theorem restores the original integer-layer limit.

Neither necessity of (C) nor its validity is established. Proving the original physical limit by a weaker estimate using only its actual drive is equally acceptable. Do not make (C), or the older weighted operator sandwich J, into an additional original-contract obligation.

## 5. What the legal covariance obstruction excludes

The tempting stronger inequality

    exp(-sA)C_T exp(-sA^*)<=C_T

would immediately imply (C), but it is false even on a legal periodic actual-G system. The appendix gives p=T=12, A_1=0, A_2=P^2, x_0=e_12, x_1=e_1, and

    G=log(17/16)[I+(Zcal u)(Zcal u)^*/2],
    u=(-3,1,3,0,2,1,4,-5,-4,-3,-4,-5)^*.

Zcal has the 12 real adjacent-state vectors as its columns, not the row sums. The full companion is orthogonal; G is strictly positive definite. All actual kernel and row entries are rational powers of 17/16. For the physical-coordinate covariance C_phys=S_T C_T S_T and

    q=(-1,0,0,0,-1,0,0,5,3,2,-2,-7)^*,

the exact replay proves

    -964/1000<q^*(A_phys C_phys+C_phys A_phys^*)q<-963/1000.

This is a negative form at the derivative of the proposed matrix monotonicity. It excludes only constant-one full-matrix Loewner contraction. It does not disprove (C), an estimate with a larger system constant, or physical convergence. Its prefix is finite and its depth witness is small; no diverging-path conclusion is possible. The underlying system is periodic, where physical joint convergence is already known.

Earlier exploratory arbitrary-PSD-Gram and random matrix checks were not used as physical counterexamples or proof. The only retained numerical certificate is the exact legal example above; its certificate is finite and labeled as a method obstruction.

## 6. Other inferences already ruled out

1. The accepted terminal-layer mean and the new layer modulus do not yet contradict one another. The new bad block must be longer than sqrt(L), but can still be o(L), whereas the mean theorem permits a sparse set of that size.
2. The uniform C0 decay of a_T(w)=u_T(w/(1-w)), compactness at fixed frequency, and even the fixed-order derivative decay in v do not provide a uniform Dini/Besov estimate after the singular change of variables. Fourier partial sums of a_T/(1-w) still need a real estimate.
3. Multiplicatively bounded annuli tending to infinity have vanishing contributions; an unbounded count of such annuli cannot be summed without a new signed or summable bound.
4. Formula (A), ordinary weighted contraction of exp(-sA), prefix means, and density-one conclusions do not control the selected terminal and selected depth. The available bound is ||b||_Z=O(T), and its direct one-coordinate estimate is only O(sqrt(T)).
5. Failure of a stronger Loewner estimate, an abstract matrix sandwich, or a candidate analytic argument is not a violation of the original physical recursion.

## 7. Best continuation targets

The exact continuous-depth reduction makes a system-dependent bound like (C) a more focused target than repeating the same contour endpoint estimates. The constant-one Loewner obstruction suggests looking for a different Lyapunov covariance comparable to C_T, or for a bound only on its terminal diagonal and the actual physical drive. The latter can be weaker than any full-operator inequality. Any proposed covariance must be checked on the exact 12-cycle certificate before using a universal monotonicity argument.

An alternative remains the genuine logarithmic-depth modulus

    lim_{epsilon down to 0} limsup_{T,L to infinity}
      sup_{|m|<=epsilon L}||r_T^{(L+m)}-r_T^{(L)}||=0.

With the accepted layer mean this would exclude all bad paths. The new estimates only prove a larger-than-square-root width; they do not supply this proportional width.

All direct calculations started by this author have ended and their outputs have been collected. No process or background activity is claimed to persist. After this checkpoint the author yields the active slot for nonauthor coverage/review work. The remaining main-line question is preserved at (C), or at any equivalent actual physical pointwise alternative, with research status still incomplete.
