# A fixed physical counterexample to unit Loewner contraction of the optional covariance

Author: `/root/matched_joint`, continuation run 05, 2026-12-10. This independent appendix does not change the jointly authored `continuous_depth_interface_v02.md`. It rules out one stronger proof shortcut for the covariance appearing there. It is **not** a counterexample to B3.3-universal, to the actual physical residual, or to a terminal diagonal bound with an arbitrary fixed-system constant.

## 1. Precisely the statement being refuted

In the unit-feature coordinates of the continuous interface, put

    A=diag(Z)^{-1} lower Gram(f),
    C_T(i,j)=min(i,j)<f_i,f_j>/(Z_i Z_j).

Consider the stronger optional claim

    exp(-s A) C_T exp(-s A^*) <= C_T
                   in Loewner order for every s>=0.            (1)

Here * is ordinary transpose, and the constant is exactly one. The proposed shortcut would imply a terminal diagonal bound because C_T(T,T)=T/Z_T^2. A necessary condition for (1), obtained by taking the derivative at s=0 from the right, is

    A C_T + C_T A^* >= 0.                                     (2)

The following single conservative real periodic AR(2), its single fixed actual positive definite G, and its prefix T=12 violate (2). This proves that (1) cannot be used as a general theorem in the original physical domain.

## 2. A completely specified actual system

Let p=12 and let P be the cyclic permutation of the standard basis of R^12, P e_j=e_{j+1}, with indices read modulo 12. Set

    A_1=0,       A_2=P^2,
    x_0=e_12,    x_1=e_1.

Then the true recurrence gives x_t=e_t with cyclic one-based indices for every t>=0. Its true next label is y_t=x_{t+1}=e_{t+1}; no target is chosen separately. The companion matrix [[0,P^2],[I,0]] is orthogonal, so this is a conservative compact finite-frequency real AR(2) in the frozen domain.

Let z_j=(e_j,e_{j-1}) for j=1,...,12, and let Zcal be the 24 by 12 matrix with these columns. Its columns are orthogonal and Zcal^* Zcal=2 I_12. Fix

    u=(-3,1,3,0,2,1,4,-5,-4,-3,-4,-5)^*,
    v=Zcal u,
    G=log(17/16) [I_24+(1/2)vv^*].                            (3)

This G is strictly positive definite, since log(17/16)>0. It is the actual fixed metric used by the kernel. Directly,

    z_i^*G z_j=2 log(17/16) [delta_ij+u_i u_j].                 (4)

Thus all kernel entries on the specified orbit are positive rational numbers:

    K_ij=(17/16)^{2(delta_ij+u_i u_j)},
    kappa_i=K_ii,
    Z_i=sum_{j<=i}K_ij/kappa_j,
    (A_phys)_ij=1_{j<=i}K_ij/(kappa_j Z_i).                     (5)

The distinction between Zcal, the state-column matrix, and Z_i, the original causal row denominator, is essential. The prefix uses T=12, with 11 revealed past labels at its terminal. The construction is fixed before any depth is considered.

## 3. The exact negative quadratic form

Let S=diag(sqrt(kappa_i)) and write A_phys=S A S^{-1}. The covariance in physical coordinates is

    C_phys=S C_T S,
    (C_phys)_ij=min(i,j)K_ij/(Z_i Z_j).                         (6)

All entries in (5)–(6) are rational. Congruence gives

    A_phys C_phys+C_phys A_phys^*
                      =S(A C_T+C_T A^*)S.                    (7)

Use the following integer vector in those physical coordinates:

    q=(-1,0,0,0,-1,0,0,5,3,2,-2,-7)^*.

The accompanying standard-library rational replay constructs the exact matrices and verifies

    -964/1000
       < q^*(A_phys C_phys+C_phys A_phys^*)q
       < -963/1000 < 0.                                      (8)

The test uses only `fractions.Fraction`, including the negative integer powers of 17/16. It also verifies every row sum of A_phys is exactly one, the diagonal-inclusive denominators satisfy Z_i>=1, and the matrices in (4) and (6) are symmetric. Positive definiteness of the actual metric and the true AR(2) realization are given by (3) and Section 2, not inferred from a numerical eigensolver.

For q fixed, differentiate the analytic scalar function

    q^*[exp(-s A_phys)C_phys exp(-s A_phys^*)-C_phys]q.

Its value at zero is zero and its derivative there is the negative of (8), which is strictly positive. It is therefore positive for all sufficiently small positive real s. By (7), this contradicts exactly the unit Loewner contraction (1).

## 4. Scope and replay

Run, from this appendix's directory,

    python3 -B verify_covariance_obstruction_v01.py

The captured exact output is `covariance_obstruction_certificate_v01.json`. The test vector q tests a whole-matrix Loewner claim; it is not being claimed to equal the physical output y or any actual iteration error.

The failure is at the one fixed prefix T=12 and arbitrarily small continuous s. It does not show that T[exp(-s A)C_T exp(-s A^*)]_{TT} is unbounded, and does not contradict any fixed-system bound with a constant greater than one. It also does not provide diverging T,L or a bad path. In fact this trajectory is periodic, a domain where the original physical matched-row joint convergence has already been established. The valid conclusion is only that a direct constant-one Loewner monotonicity proof for this proposed C_T cannot cover all actual metrics.
