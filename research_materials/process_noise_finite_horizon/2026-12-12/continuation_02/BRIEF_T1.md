# T1 — finite-prefix terminal prediction certificate

You are the theorem author for this scoped task. Read `00_PLAN.md`, the original `../02_SOURCE_ENERGY.md`, and the definitions in `../01_STATE_KERNEL.md`. Write only `01_TERMINAL_CERTIFICATE.md` in this directory. Do not edit others, commit, or publish externally. The root will integrate and commission independent review. Mark your result author draft pending review.

Scope: same finite-horizon second-order process, fixed G and physical target W_g, actual exponential Fock kernel, source update with gain 1, W_0=0, H-1 observed labels, bounded martingale-difference innovations. No learning-system changes, new sampling or training. Give all definitions, assumptions, dimensions, exact product orders and H=1 empty-history cases. Complete proofs are required; numerical checks alone are not proof.

Candidate interfaces to prove or correct:

- P_t=I-nu_t nu_t^*, nu_t=phi_t/sqrt(kappa_t), mathcal P_{a:b}=P_a ... P_b, empty product I.
- W_t=W_{t-1}P_t+y_t phi_t^*/kappa_t.
- Historical label weights vartheta_{s,H}=nu_s^* mathcal P_{s+1:H-1} phi_H/sqrt(kappa_s), hence v_H^*=sum_{s<H} vartheta_{s,H} y_s. Use vartheta, not alpha (already overloaded by gain).
- R_H^phi=mathcal P_{1:H-1} phi_H=phi_H-sum vartheta phi_s.
- Reverse application of the projectors yields sum kappa_s vartheta_{s,H}^2=kappa_H-||R_H^phi||^2, without any commutativity assumption.
- Define physical reconstruction defect zeta_H=z_H-sum vartheta z_s. First Fock block satisfies pi_1 R_H^phi=G^{1/2} zeta_H.
- With e_H=B z_H-v_H^*, derive exact e_H=B zeta_H-sum vartheta xi_s. Check exact operator norm ||B G^{-1/2}||_op=1/sqrt(1-tau^2) in this shared family (derive, not assume).
- Obtain observable pre-label certificate ||e_H|| <= C_H = ||zeta_H||_G/sqrt(1-tau^2)+sum |vartheta| b_s under contract ||xi_s||<=b_s. Q, B and realized innovation values must not be inputs to this certificate; known tau, G, past/current states and b_s suffice. Distinguish this from oracle scoring.
- Weighted Cauchy variant: noise term <= sqrt(S_{H-1}) sqrt(kappa_H-||R_H^phi||^2), S=sum ||xi_s||^2/kappa_s. Observable variant replaces S by sum b_s^2/kappa_s. Direct l1 bound is at least as sharp with these pointwise envelopes.
- Finite implementation: L lower unit triangular, L_{ts}=K_{ts}/kappa_s for s<t. r=L^{-1}y, query q_s=K_{Hs}/kappa_s, vartheta=L^{-T}q. Explain causal/visibility order, stable normalized equivalent if useful, and future-of-s dependence of these terminal weights. Do not cancel noise cross terms by MDS: vartheta_{s,H} generally uses later states.

Candidate potential practical outcome: an a posteriori measurable certificate before y_H, inherited by finite-depth/arithmetic outputs after adding a separately certified computational error; no unconditional terminal convergence assertion. Relate the physical first-block certificate to the generic feature/HS bound, including when it can be strictly sharper. Provide status/assumption table and exact theorem statements that root can reference. Keep the entire reasoning self-contained.
