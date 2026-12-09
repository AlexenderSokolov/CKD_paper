# Equation review of the physical boundary-frequency estimate

Reviewer `/root`, author `/root/research_joint_04`. **PASS_SCOPED** for frozen manuscript SHA `a3454fac251428430378f8e0daa902398ebbf3ca6cc3128ac53b2cf7deda30d3`. This is not an acceptance of the full B3.3-universal statement.

The normalized forward substitution, original physical derivative drive, true diagonal-inclusive denominator and unit-feature projectors agree with the frozen prefix-to-terminal identity. Projection onto the closed span of actual features preserves every scalar output and reduces every step. It places the mean drive in the span where the positive Haar frame operator has trivial kernel; this is required for the oscillatory mean-ergodic step.

For R=|v|→infinity with R/T→0, and fixed eta,M_0, the local expansion on a block beginning at a>=eta T is B_s=I−(R/a)q J_s+o(R/a), uniformly across its length floor(M_0 a/R). Both the changing denominator and time normalization have relative o(1) error. Subblocks of length floor(h^(−1/2)) have first-order mean h b S and error O((hb)²+hb epsilon_b). There are O(M_0/(hb)) such subblocks, so their accumulated approximation error tends to zero at fixed M_0. The same estimate applies to all subproducts. No rate of arithmetic equidistribution is used.

Replacing the drive by its Haar mean inside a block is justified by its uniform Banach-valued consecutive averages and the bounded semigroup derivative. The local state divided by block length therefore approaches M_0^(−1) integral_0^M_0 exp(−xqS) Ubar dx. The scalar spectral multiplier is bounded by one and tends to zero at each positive spectral value. Injectivity of S on the actual feature span gives convergence to zero in state norm for both imaginary signs.

Crucially, reassembly uses the exact contiguous-product estimate C(t/j)^(3/4). The local errors are o(n) uniformly over block starts, and their disjoint lengths sum to at most T. They are not accumulated by multiplying O(R) approximate large-block transfer matrices. The head is bounded by C T eta^(1/4), the incomplete last block has relative length O(M_0/R), and subsequent propagation on the late history has norm at most C eta^(−3/4). Taking M_0 to infinity before eta goes to zero gives H_T/T→0.

The derivative insertion is B'_s=−iZ_s P_s/(Z_s+p)². Its norm is at most Cs/(s+R)². The same head bound and the uniform late consequence H_s/s=o(1) give H'_T/T→0. The statement concerns the partial derivative at fixed finite prefix; no differentiation of the sequence of chosen blocks is performed.

The old outer-shell estimate handles all extracted sequences with R/T bounded away from zero. For bounded T, direct finite forward substitution and the denominator give u_T(p)=O_T(1/R). Hence the new sequential conclusion implies the uniform tail a(x)=sup_(T,|v|>=x)|u_T(p)|→0. On a multiplicatively bounded annulus, the coefficient measure dv/|p| has bounded mass, giving vanishing absolute integral. The signed central bound C(1+V²)/L, followed by the annular result at V=epsilon sqrt(L), proves the fixed-multiple sqrt(L) statement. Finally the displayed g_L tends to infinity and satisfies a(sqrt(L)) log g_L→0, validating its enlarged central window.

I verified all packet and dependency hashes and replayed the 720 exact scalar identities byte for byte. The separate nonauthor implementation tests projected physical state, tangent and reassembly on a different mixed period-six system. These checks support the exact identities; the infinite limits are established by the proof above.

The estimate still does not sum an unbounded number of intermediate annuli, nor establish the conditional sandwich bound J. It gives no fixed-system counterexample and no full all-terminal matched-row conclusion.
