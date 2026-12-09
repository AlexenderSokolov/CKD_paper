# Depth averages of the physical error at every late terminal slot

Author: research_joint_04. Candidate corollary to imaginary_axis_drive_v01.md for B3.3-universal and B3.3-paths. Use its fixed real compact orbit, arbitrary actual positive definite metric, the two true branches, zero initial predictions and T−1 revealed labels.

For any fixed C>1 and every sequence of integers T,N→∞, the true last-slot errors satisfy

    (1/N) Σ_{N≤L≤floor(CN)} ||r_T^{(L)}||² → 0.                   (1)

This is uniform over the late terminal slot, including each chosen sparse sequence of slots. A stronger form holds: there is a fixed-system sequence δ_N↓0 (depending also on C) such that for every choice of nonempty subsets E_N of [N,floor(CN)] with cardinality at least δ_N N,

    (1/|E_N|) Σ_{L∈E_N} ||r_T^{(L)}||² → 0                     (2)

as T,N→∞. The sets may depend also on T and on the errors themselves. In particular the fraction of layers with error exceeding any fixed positive tolerance tends to zero at every late terminal; even every interval within that layer band of length at least δ_N N contains a layer below tolerance eventually. This conclusion does not fix the exact depth at a given terminal.

Proof. In normalized scalar units put R_T(w)=(1+p)u_T(p) on the unit circle, p=w/(1−w)=−1/2+iv, with the value at w=1 immaterial. The uniform decay already proved in imaginary_axis_drive_v01 implies

    b_N = sup_T (1/N) ∫_{|v|≤N} |u_T(−1/2+iv)|² dv → 0.

Indeed split the integral at a fixed V; its inner part is O(V/N) by the uniform bound, the outer part is bounded by twice the squared tail supremum. The same argument works for the maximum over finitely many output coordinates.

Let c_{T,L,N} be the L-th Fourier coefficient after multiplying R_T by the indicator of |v|≤N. The exact circle identity |1+p|² |d arg w|=dv gives Parseval on that one common cutoff for all L:

    Σ_{L∈Z} |c_{T,L,N}|² = (1/(2π)) ∫_{|v|≤N} |u_T(p)|² dv ≤ N b_N/(2π).

In particular the same upper bound holds with the sum restricted to any E_N. On the complementary two tails let d_{T,L,N} denote the remaining coefficient. The signed_linear_tail_v01 right semicircle proof gives

    sup_{N≤L≤CN}|d_{T,L,N}| → 0   as T,N→∞.

To check the moving ratio explicitly, the two rays may be replaced by p=−1/2+N exp(iφ) in the right half-plane. No pole at 0 or −Z_j lies in the right exterior, and each finite T,L integrand vanishes as O_{T,L}(|p|^{-2}) at infinity. On the semicircle |(1+1/p)^L|≤exp(2C) for N≥2 and |dp/p|≤2dφ. At every fixed interior angle, the right-sector estimate (2) of that manuscript gives u_T(p)→0 jointly as T,N→∞. Its uniform half-plane bound supplies an integrable constant including the endpoints. These estimates are independent of the particular L in this band. The tail conclusion follows by dominated convergence; no integrable majorant on the growing imaginary-axis corridor is invoked.

Choose δ_N=sqrt(sup_{n≥N} b_n)+N^{-1/2}, which decreases to zero and satisfies b_N/δ_N→0. Rounding the set-size condition to the next integer has no effect. The mean of |c_{T,L,N}|² over E_N is at most b_N/(2π δ_N). The tail sup bound and the triangle inequality in the mean-square norm give (2) for the homogeneous output. The true fixed-point correction r_T^*−(M^L r^*)_T tends to zero uniformly in L at late T by the frozen residual-stability theorem, and physical normalization factors are uniformly bounded. Sum the finite output coordinates. This proves (2), then (1) by taking the whole band and noting that its cardinality divided by N tends to C−1.

Both averaging directions can now be distinguished precisely. The earlier prefix_maximal_v01 result controls the fraction of bad slots, with allowed layer selection on each slot. Formula (2) controls a fraction of depths at each specified late slot. The two estimates permit an isolated bad pair on each of infinitely many scales. In particular a counterexample on one prescribed depth per exceptional slot is still logically possible.
