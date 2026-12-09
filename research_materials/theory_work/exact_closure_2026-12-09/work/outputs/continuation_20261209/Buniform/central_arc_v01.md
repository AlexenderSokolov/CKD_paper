# The low-frequency contribution of the true layer resolvent

Author: research_bfixed. B3.3-universal. This local author result estimates the same coefficient integral as outer_shell_v01.md. It uses (6) of deep_loglog_v01.md on the unit circle, where τ=0; that formula's proof applies verbatim there, without the spectral-pole argument needed for the outside circle. Its original undeformed source is B3_metric_prefix_to_terminal.md §1.

For one physical output use b_t=ξ_t y_t and the genuine U_t, H_t and u_t(p) of outer_shell_v01.md (1). On the unit circle set p=−1/2+iv, R=|p|. From the homogeneous product bound ||B_t...B_j||≤C(t/j)^{3/4} follows ||H_t||≤C t, by summing bounded physical drives. The denominator |Z_t+p|≥c(t+R) follows from Z_t≥1, Z_t≥q_min t and R≥1/2. Since

    ||∂_v B_t|| = Z_t / |Z_t+p|² ≤ C t/(t+R)²,

differentiating H_{t+1}=B_t H_t+U_{t+1} gives, uniformly in T,v,

    ||∂_v H_T|| ≤ C Σ_{s<T} (T/s)^{3/4} s²/(s+R)² ≤ C' T.
    |u_T(p)|+|∂_v u_T(p)| ≤ C''.                                (1)

The empty summand/product at T=1 obeys the same bounds. The constants use only those in deep_loglog_v01.md §§2–4, the input derivative norm sup_s||U_s|| and q_min,q_max; the latter drive norm is, for example, ≤||a|| sqrt(1+M²) for U_s=κ_s^{-1}∂_aΦ(w_s).

For w=p/(1+p), the exact L-th coefficient integral on an interval of real v is, up to orientation and a fixed unit scalar, (2π)^{-1}∫w(v)^{-L}u_T(p)dv/p. The phase θ=arg w satisfies θ'=1/(p(1+p))=−1/(v²+1/4). For L≥1 integrate by parts on |v|≤V. The two endpoint values of (1+p)u_T have magnitude at most C(1+V); differentiating the same expression costs at most C(1+|v|), by (1). Consequently

    |coefficient contribution on |v|≤V| ≤ C(1+V²)/L                (2)

for every T,L≥1 and V≥0. Physical units cost at most exp(M²/2), followed by the Euclidean norm over the finitely many outputs. The oscillatory cancellation in (2) does not bound the integral of absolute values.

## Remaining quantified gap

For clarity fix V_L=L^{1/3}, H_T=T^{1−c} with c as in outer_shell_v01.md. If V_L<H_T, the sole unhandled portion of the homogeneous coefficient is, up to orientation,

    (2π)^{-1} ∫_{V_L<|v|<H_T} w(v)^{-L} u_T(−1/2+iv) dv/p.       (3)

Together (2) and the high-shell theorem bound its complement by O(L^{-1/3}+T^{-c}(1+log T)). When V_L≥H_T one can choose V=min(V_L,H_T) in (2); the intervening band is empty. The two actual source correction terms r_T^*−[M^L r^*]_T already vanish uniformly in depth by B3_matchedrow_residual_stability.md §2. Hence, for the full remaining fixed-G, nonperiodic contract, it would suffice and is also necessary to show that the physical vector of (3) tends to zero for every jointly diverging T,L not already covered by deep_loglog_v01.md or the older accepted regimes. A fixed-system sequence where the actual vector in (3) stays away from zero would disprove the parent universal assertion. Any alternative V_L→∞ with V_L²/L→0 is equally valid. For fixed linear slope L~c_1 T this lets the lower edge approach order sqrt(T) up to an unbounded divisor, whereas the upper edge is T^{1−c}. Neither endpoint estimate gives convergence on that whole band. Prefix energy loss alone does not give this pointwise signed integral.

The three author results prove an unconditional all-late layer region and two unconditional portions of the physical coefficient integral. B3.3-universal and the prescribed fixed-slope classifications remain open on the previously uncovered general systems.
