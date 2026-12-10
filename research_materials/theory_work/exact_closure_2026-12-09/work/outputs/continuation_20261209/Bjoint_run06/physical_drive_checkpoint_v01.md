# Physical creation-drive checkpoint after the Lyapunov packet

Author: `/root/joint06`, 2026-12-10. This working continuation preserves the original fixed-system, actual-G, physical-last-slot matched-row question. It is not a parent closure and is not a review. The separate frozen packet `lyapunov_factorization_v01.md` is unchanged.

## An exact refinement using the actual first Fock block

Take one actual scalar output y_t=a dot w_t, w_t=G^{1/2}z_t. Put rho_t=exp(-||w_t||^2/2), f_t=rho_t Phi(w_t). Let c_a^* be creation in direction a and c_a its adjoint. On these coherent vectors,

    c_a f_t=y_t f_t,
    ||(c_a^*-y_t)f_t||=||a||,
    <(c_a^*-y_t)f_t,f_t>=0.                                   (P1)

The norm identity follows from the commutator c_a c_a^*-c_a^* c_a=||a||^2 I and the coherent eigenvector identity. These statements can alternatively be verified degree by degree from the Fock series. All vectors used below are finite combinations of coherent vectors and their first creation derivatives, so the unbounded creation operator is applied on its stated domain.

Retain exactly the physical resolvent factors

    B_t(p)=I-pP_t/(Z_t+p),       P_t=f_t f_t^*.

The following identities hold away from p=-1 and the finite-prefix poles p=-Z_j. The constant physical label 1 has drive U0_t=rho_t f_t, normalized input b0_t=rho_t, and driven state

    H0_1=rho_1 f_1,
    H0_{t+1}=B_t(p)H0_t+rho_{t+1}f_{t+1}.

There is the explicit formula

    H0_t=rho_t f_t+(1/(1+p))sum_{j<t}rho_j f_j.                (P2)

Indeed the unchanged physical row normalization gives

    sum_{j<=t}rho_j<f_j,f_t>=Z_t rho_t.

Thus <H0_t,f_t>=rho_t(Z_t+p)/(1+p), and one update subtracts exactly p rho_t f_t/(1+p), establishing (P2) by induction. This uses the actual Z_t; it would fail after replacing Z_t by an unrelated denominator.

The true linear-label derivative drive is Ua_t=rho_t c_a^* f_t, as in the accepted prefix-to-terminal theorem. Let Ha follow the same driven recurrence, and put

    E_t=Ha_t-c_a^* H0_t.

Since P_t c_a^*=y_t P_t, the commutator is

    [B_t,c_a^*]=[p/(Z_t+p)](c_a^*-y_t)P_t.

Consequently

    E_1=0,
    E_{t+1}=B_t E_t+[p rho_t/(1+p)](c_a^*-y_t)f_t.            (P3)

The new forcing in (P3) is perpendicular to f_t and has norm |p/(1+p)|rho_t||a||. It is a genuine derivative of the coherent feature and cannot be independently selected at each slot.

Write u_a,t(p)=<Ha_t,f_t>/(Z_t+p), b_t=rho_t y_t, and R_t(w)=(1+p)u_a,t(p), p=w/(1-w). Since <c_a^*H0_t,f_t>=y_t<H0_t,f_t>, equations (P2)-(P3) give

    R_t(w)=b_t+[p/(Z_t+p)]sum_{j<t}rho_j
       < B_{t-1}(p)...B_{j+1}(p)(c_a^*-y_j)f_j, f_t >.        (P4)

The product is empty for j=t-1. In particular this formula uses the tangent derivative at the emitting slot j and the true terminal test f_t. It does not replace either by a worst operator input.

The exact evaluation identity

    <(c_a^*-y_j)f_j,f_k>=(y_k-y_j)<f_j,f_k>                  (P5)

makes (P4) checkable using only the actual finite Gram matrix and physical labels. The ordinary creation drive has been decomposed into the known constant-label response plus a tangent contribution; no claim that tangent orthogonality alone makes that contribution pointwise small is made.

## What this does and does not settle

(P1)-(P5) retain information lost by an arbitrary bounded-feature-drive estimate. They do not yet provide a time-domain terminal bound for (P4). Frequency-domain contraction of the high-pass factors from the frozen packet gives integrated estimates; it cannot by itself be converted into an L-infinity amplitude estimate.

Several exploratory finite computations tested the unrestricted assertion ||K_j(s)||<=1/Z_T, including random real unit-feature matrices and rates spanning many orders of magnitude. None of those small random checks found a violation, but they do not constitute a proof. A scalar Schur/Blaschke calculation suggests that importing a general allpass or H-infinity assertion would be unsafe; no such unrestricted assertion is used in a theorem here, and no auxiliary Schur function is asserted to be a physical AR(2) system. The relevant original bound still allows a fixed-system constant.

The accepted full Loewner monotonicity obstruction and the new irrational-circle factorization obstruction eliminate different optional matrix estimates. Neither eliminates the actual terminal-diagonal bound

    sup_{T,s} T sum_j||K_j(s)||^2<infinity,

nor a weaker estimate using only (P4). The original universal question is unchanged. There is no genuine fixed-system bad joint path from this run.

## Precise next mathematical gap

The last exact physical formula is (P4). A sufficient next result is a terminal bound for this tangent coherent-state transfer that is uniform over all depths and prefixes of the same actual finite-frequency orbit, with enough decay or dense-approximation stability to take T,L jointly to infinity. A merely bounded response on the imaginary frequency axis, a fixed-order depth modulus, an integrated dual-energy estimate, or a full-matrix factorization now known false does not supply that result.

This is a recoverable research checkpoint. No reviewed old bytes, original contracts, or ledger entries were modified.
