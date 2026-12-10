# Independent equation review: endpoint transfer and Pell remainders, v01

Reviewer: `/root/review06_equations`. Date: 2026-12-10 UTC. **Verdict: ACCEPT, as quantitative reductions and a limited source audit.** First invalid equation: none found.

The exact proof is `outputs/continuation_20261209/Aarithmetic_run06/endpoint_pell_reduction_v01.md`, SHA-256 `2902823e75e6fa442c04596d271f716021a0f5872f6f219d0c4197d2063c1043`; author `/root/arithmetic06`. The author manifest SHA-256 is `4df7e6d1e174ece360eabbdd458c8027d5990f650b95b7ba4ed38bd8b62d004b`. I had no authored participation in this manuscript or its source note. The companion receipt binds the actual proof, author source note, all local dependencies, author manifest and this review note.

Original question: `A-L2.3`, original-question SHA-256 `545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5`. The original physical fixed radical orbit and source protocol are retained. This packet proves no sign for either approximation constant and does not settle the CKD critical endpoint or exact valley exponent.

## 1. Ordinary constants and their limits

Integer shifts and reversal of the second coordinate preserve all nearest-integer distances and the height norm. Thus the change from (sqrt2-1,2-sqrt3) to (sqrt2,sqrt3) preserves the two ordinary constants in question. Rational independence follows by independently changing the signs of the two radicals in their biquadratic field. In particular every nonzero fixed dual vector has positive distance, and a bounded nonzero denominator cannot have simultaneous error tending to zero.

I checked the identification of the dual liminf with liminf_Q Q^2 d(Q) in both directions. Taking Q equal to a vector height gives the first inequality. If minimizing vectors for a bounded sequence of Q^2 d(Q) stayed in a finite height set, their distances would be bounded away from zero and Q^2 d(Q) would diverge. Their heights must therefore become unbounded, and their individual scores are no greater than Q^2 d(Q). This gives the reverse inequality. Dirichlet pigeonholing provides finite liminfs; it is not an equality-constant theorem.

The inherited CKD endpoint proof, equation (2), identifies positivity of this liminf with the physical O(M_N^4/N) bound. Because all finite-height distances are positive, positivity of the asymptotic liminf is equivalent to a positive infimum over all positive integer heights. This justifies the exact endpoint use here without changing the physical target.

## 2. Direct transference: equations (2), (5)-(6)

For simultaneous denominators q with bounded qE(q)^2, subtracting two residues in the (floor(sqrt q)+1)^2 square produces h!=0 with H<=sqrt q and

    ||h.beta|| <= 2H E(q)/q,
    H^2||h.beta|| <= 2 sqrt q E(q).

The first quantity tends to zero, so the produced h cannot stay bounded. Taking an unbounded subsequence proves lambda_d<=2 sqrt(lambda_s), also when lambda_s=0. The argument does not assume the output h are distinct before passing to a subsequence.

For the reverse bound I recomputed the dual lattice. The lattice Lambda has determinant one in absolute value, as does D_t. Its dual scaled vectors have exactly the form

    (t(p-q beta1), t(r-q beta2), q/t^2).

With t=(H/e)^(1/3) and rho=(H^2e)^(1/3), the input vector has Euclidean length at most sqrt3 rho. Passing to its primitive part can only shorten it. Extending that primitive vector to a unimodular lattice basis shows that the cross product of the other two dual basis vectors is the primitive vector, up to sign. Their planar lattice consequently has covolume equal to its length.

The elementary area-pigeonhole argument on a disk gives a nonzero planar vector of length at most 2 sqrt(A/pi). This yields C0 sqrt(rho), with C0=2*3^(1/4)/sqrt(pi). If its q were zero, its length would be at least t, impossible eventually because C0 sqrt(rho)/t=C0 sqrt(e) tends to zero. Changing sign makes q positive. Direct multiplication of the coordinate bounds gives

    q E(q)^2 <= C0^3 rho^(3/2) = C0^3 sqrt(H^2 e).

The coordinate errors tend to zero, so the q values have an unbounded subsequence. Also C0^3=8*3^(3/4)/pi^(3/2)<8/3^(3/4)<4. Thus lambda_s<=4 sqrt(lambda_d), equivalently lambda_d>=lambda_s^2/16. Both bounds concern the maximum error and not a product. Their limiting passage is valid for positive and zero constants.

## 3. Integer quadratic remainders and amplification

For nearest positive integers p_q and r_q, the difference-of-squares factorizations are exact. Their denominators are 2q sqrt2+O(1) and 2q sqrt3+O(1). Squaring and multiplying by q gives relative errors 1+O(1/q) for U_q^2/(8q) and V_q^2/(12q), uniformly. Taking the maximum preserves a common two-sided relative bound even when the maximizing coordinate changes. This proves mu=lambda_s, with no additive error that could hide the zero case.

If mu=0, select unbounded denominators with maximum normalized remainder score tending to zero; both remainders are o(sqrt q). Conversely, infinitely many positive triples satisfying (4) must have unbounded q. Factoring their remainders gives errors O(epsilon/sqrt q), so p and r eventually equal the nearest-integer choices. Sending epsilon to zero proves mu=0. This verifies all five equivalences, including their infinity and subsequence quantifiers. Mere integrality of the nonzero remainders gives a constant lower bound, which is insufficient at the required sqrt q scale.

The accepted physical amplification comparison is c_*lambda_d^(-2)<=A<=C_*lambda_d^(-2). For mu>0, lambda_d<=2 sqrt(mu) supplies its lower bound c_*/(4mu), and lambda_d>=mu^2/16 supplies its upper bound 256C_*/mu^4. At mu=0 the inherited theorem gives A=infinity. These are comparisons, not an exact evaluation or a new proof of either endpoint sign.

## 4. Product direction and field limitations

The pointwise inequality q||q sqrt2|| ||q sqrt3||<=qE(q)^2 proves only that the vanishing ordinary constant implies the exact-pair Littlewood conclusion. No reverse implication follows. A small product does not control the larger coordinate. A positive ordinary constant can coexist with a vanishing product liminf, so the packet correctly avoids claiming equivalence to Littlewood or impossibility of a positive endpoint proof.

For the multiplier ring, uM subset M forces u=u0+u1 sqrt2+u2 sqrt3 with integer coefficients, then multiplication by sqrt2 and sqrt3 separately forces u2=u1=0. Thus the only invertible preserving multipliers are +/-1. This rules out a nontrivial whole-field unit orbit staying in this particular rank-three module; it is not a restriction on every field-based argument.

I independently expanded the four conjugate factors of a sqrt2+b sqrt3-m. Their product is exactly (m^2+2a^2-3b^2)^2-8m^2a^2. Rational independence makes this a nonzero integer for a nonzero approximation vector. Bounding the other three factors by O(H) gives only the already available H^(-3) lower bound. No H^(-2) constant is extracted.

The biquadratic field has three nonconstant basis coordinates. A simultaneous bound with power q^(-1/3), even with any fixed logarithmic improvement, yields qE(q)^2 bounded by a multiple of q^(1/3)(log q)^(-2A), which does not approach zero. Deleting a factor from a three-factor product upper bound is also invalid. These are the correct nonimplications; no unseen theorem in a 2026 paper is used.

## 5. Independent primary-source verification

I independently retrieved the two older primary PDFs and the two arXiv-indexed primary abstracts on 2026-12-10. Secondary results were not used as mathematical evidence. No local PDF byte hash is claimed because the search tool exposed extracted text, not local PDF bytes.

| Source | Independently verified location and scope | Assessment |
| --- | --- | --- |
| [Chow and Yang, author-accepted PDF](https://wrap.warwick.ac.uk/id/eprint/181527/1/WRAP-effective-equidistribution-multiplicative-Diophantine-approximation-lines-Chow-2023.pdf) | PDF page 2, introduction and (1.1), explicitly discusses the prescribed radical pair; PDF page 3, Theorem 1.2, has the almost-everywhere-on-a-line quantifier | The author's attribution is accurate. This is a statement of that paper, not a universal assertion about all later literature. |
| [Bennett, author PDF](https://personal.math.ubc.ca/~bennett/B-Binom.pdf) | PDF pages 1-2, abstract and introduction, give effective rational-error exponent 1.79155 for the radical pair | This is weaker than the critical rational exponent 1.5; the conversion to denominator error is kept correct. |
| [Matala-aho, arXiv:2608.20028](https://arxiv.org/abs/2608.20028) | Primary indexed abstract, dated 20 August 2026: a particular class has infinitely many denominators with both errors bounded by q^(-gamma), gamma>1/2 | Only the abstract's stated conclusion was checked. The full paper was not retrieved. |
| [Dhanda, Flynn and Haynes, arXiv:2609.29469](https://arxiv.org/abs/2609.29469) | Primary indexed abstract, dated 24 September 2026: full number-field basis, product conclusion and logarithmic-saving refinements, including a natural biquadratic basis | Only the abstract's scope was checked. The full paper was not retrieved. |

Direct arXiv opens returned inaccessible-source errors in this review as well. Exact-title primary-domain searches exposed both indexed abstracts. I preserve that limitation; this receipt does not certify their unavailable detailed proofs or complete hypotheses. Retrieval references are recorded in the JSON receipt.

The stated exclusion of the radical pair from the strict-super-Dirichlet class also follows explicitly from reviewed local inputs: apply the residue transfer in cone equation (18) to the inherited dual Schmidt bound with sigma=2+2eta. This gives E(q)>=c_eta q^(-1/2-eta). Choosing eta strictly between zero and gamma-1/2 contradicts E(q)<=q^(-gamma) at sufficiently large q. The argument needs no new effective equality constant. The source audit is not a proof that no later result exists.

## 6. Separate valley target and final scope

The final sufficient moving-level target fixes the original orbit and an actual nonzero physical pole. For every fixed epsilon in (0,1/2), one suitable index at every sufficiently large N has Np_k comparable to r^(-2)=X^(2-2epsilon), while Np_kt_k^2 stays bounded. The physical lower interface then gives the stated liminf lower exponent. The existing upper side would yield equality two after letting epsilon decrease to zero. No uniform threshold across all epsilon is needed, and none is claimed. The existence of those indices is not proved here and is not claimed necessary.

I accept equations (1)-(11), the exact implication directions and the limited primary-source attributions. The ordinary critical sign, exact radical valley exponent, matching envelope and original parent remain unresolved.
