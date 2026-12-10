# Independent adversarial review: coherent tangent-drive identities

Reviewer: `/root/review06_adversarial`. Role: `adversarial_review`. Date: 2026-12-10.

**Verdict: ACCEPT for exact identities P1-P5 only.** First invalid equation: none found. There is no claimed uniform terminal bound, no newly classified original joint path, and no original closure.

Frozen proof: `outputs/continuation_20261209/Bjoint_run06/physical_drive_checkpoint_v01.md`, SHA-256 `f5cbfc95fba546e6b03ccc1da9241c41dfd6ce14d33fd5d30be1e278d8504e51`. Author: `/root/joint06`. I did not participate in the proof or alter author files. The receipt binds the author manifest, its entire `files` and `dependencies` inventories, the independent checker and certificate, and this review body.

## 1. Scope and physical coordinates

I checked the exact drive against `B3_metric_prefix_to_terminal.md` §1, the accepted continuous-depth interface, the actual B task, and its frozen register. The scalar output is a fixed physical coordinate y_t=a dot G^(1/2)z_t, so a is determined by the actual linear readout. The normalized input is b_t=rho_t y_t. In P4 the generating response is in these normalized coordinates; division by rho_t restores the corresponding physical homogeneous response. The separate fixed-point correction remains part of a complete physical residual. No step in this identity packet removes that correction or asserts a convergence conclusion.

For complex p I use the inner product linear in its first argument, consistently with the scalar resolvent formulas. The physical feature vectors, direction a and labels are real before complexification. The denominators exclude p=-Z_j, including p=-1 at the first slot. The p=0 boundary is regular and gives the zero-layer normalized input.

## 2. P1 and P5: domain of the unbounded operators

The normalized coherent vector at w has degree-m block exp(-||w||²/2) w^(tensor m)/sqrt(m!). Its squared block masses are the Poisson weights with parameter ||w||². Their finite moments of every order put coherent vectors and their first creation derivatives in the operator domains needed here. A finite product of the rank-one factors maps a coherent vector or its first derivative to a finite combination of such vectors. Thus the stated commutator is only evaluated on its legitimate common domain; no bounded-operator claim about creation on the entire Fock space is being used.

An independent verification avoids the commutator: differentiating the normalized coherent feature with respect to w in direction a yields (c_a^*-a dot w)f(w). The normalized reproducing kernel is exp(-||w-v||²/2). Its directional derivative in the first variable is (a dot v-a dot w) times the kernel, proving P5 and orthogonality on the diagonal. The mixed directional derivative at coincident arguments is ||a||², proving the norm in P1. The annihilation eigenvector relation follows from the degree recurrence. These identities hold also for a=0 and for a zero state.

## 3. P2: retaining the actual row denominator

For all j<=t, rho_j<f_j,f_t>=rho_t K_G(z_t,z_j)/kappa_j. Summation therefore gives Z_t rho_t, **not** rho_t times a row sum of the unit Gram kernel in general. Substituting P2 into its scalar evaluation gives rho_t(Z_t+p)/(1+p). One application of B_t removes exactly p rho_t f_t/(1+p). The induction starts with the empty historical sum at t=1 and gives P2 at every subsequent finite slot.

The constant-label drive in this calculation is an algebraic auxiliary response. It is not imposed as a different physical output on the original orbit. The actual drive Ua_t=rho_t c_a^* f_t equals the accepted kappa_t^(-1) times the exponential-feature derivative. Both factors of rho_t are required because f_t itself is normalized.

## 4. P3-P4: commutator sign, order, and poles

For a vector in the creation domain, P_t c_a^*=y_t P_t by the annihilation eigenvector relation with real y_t. Hence B_t c_a^*-c_a^*B_t=(p/(Z_t+p))(c_a^*-y_t)P_t. The emission drives in Ha and c_a^*H0 cancel exactly upon subtraction. Inserting the scalar P2 evaluation leaves p rho_t/(1+p) times the tangent at t, proving P3 including its positive sign and zero initial state.

The contribution emitted at j first enters E_(j+1). Its subsequent factors are B_(t-1)...B_(j+1) in that order; there is no B_j acting again on its own emission. The product is empty for j=t-1. Evaluating c_a^*H0_t against f_t yields y_t times the P2 evaluation. Multiplication by (1+p)/(Z_t+p) then gives b_t plus precisely P4's tangent sum. P5 allows the ordered product to be evaluated using the actual finite Gram and labels. This derivation does not commute different projections or choose independent tangent inputs.

## 5. Independent symbolic check and acceptance boundary

I tested a different legal nonisometric system specifically to expose accidental replacement of Z_t by a normalized Gram row sum. Let P cyclically permute three coordinate vectors, A1=0, A2=P², x0=e3, x1=e1, and let E stack I and P^T vertically. With B0 the symmetric matrix having rows (4,1,0), (1,6,2), (0,2,8), take G=log(2)[E B0 E^T/4+I-E E^T/2]. This is SPD, realizes orbit Gram log(2)B0, and is not invariant under the companion. The true second-coordinate labels repeat 1,0,0, while the normalized gauges repeat 1/4,1/8,1/16. The checker verifies the companion, SPD minors and metric realization directly.

For five slots, it solves the triangular normalized resolvent directly and compares it with the full ordered tangent product as rational functions of the indeterminate p. The equality therefore holds for this test off the declared poles, not just at a few sampled parameters. It separately differentiates the exact Gaussian kernel to check P1 and P5. The author checker also ran only in a temporary copy and reproduced the frozen four-parameter, seven-slot certificate byte for byte. All declared hashes matched before and after replay. The independent certificate is `adv_physical_drive_certificate_v01.json`.

The numerical remarks in the author checkpoint are exploratory and are not accepted as a theorem about unrestricted feature matrices. Tangent orthogonality, frequency-axis contraction, or integrated energy alone does not prove a time-domain bound. The full B3.3-universal and B3.3-paths contracts remain PARTIAL. This receipt accepts only the stated identities for the actual coherent drive.
