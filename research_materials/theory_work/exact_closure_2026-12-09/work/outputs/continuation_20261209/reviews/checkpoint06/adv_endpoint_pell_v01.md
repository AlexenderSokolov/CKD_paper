# Independent adversarial review: ordinary transference and Pell remainders

Reviewer: `/root/review06_adversarial`. Role: `adversarial_review`. Date: 2026-12-10.

**Verdict: ACCEPT for the quantitative reductions and the bounded source-audit claims.** First invalid equation: none found. Neither endpoint sign nor the original A-L2.3 contract is decided.

The frozen proof is `outputs/continuation_20261209/Aarithmetic_run06/endpoint_pell_reduction_v01.md`, SHA-256 `2902823e75e6fa442c04596d271f716021a0f5872f6f219d0c4197d2063c1043`. The author is `/root/arithmetic06`. This review excludes that author and was produced without participation in the derivation or author-file edits. The author source-verification note and every manifest artifact/dependency are included in the receipt. I independently read the original fixed radical model, accepted endpoint theorem, and physical lower interface before evaluating the new reductions.

## 1. The fixed object is unchanged

The original frequency alpha=(sqrt(2)-1,2-sqrt(3)) and beta=(sqrt(2),sqrt(3)) give the same ordinary approximation constants after integer shifts and a sign change. The height is the sup norm on the two nonconstant coefficients. The body's liminf over individual vectors equals the inherited liminf of Q²d(Q): a vector attaining d(Q) along a bounded-score sequence must have unbounded height, while its own height is at most Q. Conversely evaluating d at a vector's height gives the other inequality. A bounded-height vector cannot recur indefinitely with distance tending to zero because 1,sqrt(2),sqrt(3) are rationally independent.

I checked that the inherited physical statement is actually the one used: `A_L2_A1_algebraic_endpoint.md` (2) compares the physical critical amplification with lambda_d^(-2), including the extended value infinity, and equates the O(M_N^4/N) bound with a positive uniform ordinary dual constant. The new packet neither changes the target nor silently replaces an ordinary maximum by a product.

## 2. Quantitative transfer: attempts to break the subsequence argument

The residue argument has (floor(sqrt q)+1)²>q candidate pairs. Its difference h is nonzero, has H<=sqrt q, and satisfies H²||h.beta||<=2sqrt(q)E(q). Along a bounded qE(q)² subsequence, the linear-form errors tend to zero. Rational independence forces the produced heights to become unbounded after a subsequence. This supplies a legitimate liminf inequality, including lambda_s=0; it does not assume a uniform-in-q best approximant.

For the reverse inequality, the chosen scaling has determinant one in absolute value and maps the selected primal vector to Euclidean length at most sqrt(3)rho. Dividing to the primitive part only improves that bound. In a unimodular three-dimensional lattice, the two dual basis vectors perpendicular to a primitive first basis vector have cross product equal to that primitive vector up to sign; hence the planar covolume is its Euclidean length. The disk pigeonhole argument yields the displayed constant C0=2*3^(1/4)/sqrt(pi).

The dual vector has the stated coordinate form. A vector with q=0 would have norm at least t, whereas C0 sqrt(rho)/t=C0 sqrt(e)->0. Thus q is nonzero eventually. The coordinate errors tend to zero, so bounded nonzero q also cannot persist. These two exclusions are both necessary and both present. The resulting qE(q)² bound gives lambda_s<=C0³sqrt(lambda_d)<4sqrt(lambda_d), hence lambda_s²/16<=lambda_d. The elementary estimate pi>3 and 3^(3/4)>2 suffices for the last strict constant.

The proof therefore supports both directions of (2) without an unchecked general transference constant. The constants are comparison constants, not asserted optimal values.

## 3. Pell equivalence and critical amplification

For nearest integers p_q and r_q, p_q+q sqrt(2) and r_q+q sqrt(3) are positive and equal to twice the corresponding radical multiple up to O(1). The difference-of-squares factorization yields a uniform multiplicative 1+O(1/q) comparison for each nonnegative score and hence for their maximum. Multiplicative comparison is essential here: an additive O(1) error would not preserve a zero liminf. The displayed comparison does preserve it.

In the reverse direction of the triple criterion, positivity of p and r selects the positive square roots. For large q the stated small Pell remainders force errors less than 1/2, so these are the actual nearest integers. Infinitely many triples force unbounded q. Requiring every epsilon supplies arbitrarily small normalized remainders and gives mu=0. The quantifiers do not permit one finite triple to satisfy the infinitely-many condition.

The inequality lambda_d<=2sqrt(mu) gives lambda_d^(-2)>=1/(4mu), while lambda_d>=mu²/16 gives lambda_d^(-2)<=256/mu^4. The direction of both amplification bounds (8) is correct. If mu=0, the inherited same-orbit theorem gives infinite critical amplification. Nothing in this reasoning determines whether mu vanishes.

## 4. Product and field-method boundary

The product is at most E(q)², so a zero ordinary simultaneous constant implies the specified-pair Littlewood conclusion. Reversing that implication is unsupported and is expressly avoided. A positive ordinary constant does not rule out a small product obtained from unequal coordinate errors.

The module multiplier computation is exact: membership of u itself first removes its sqrt(6) component, multiplication by sqrt(2) then removes its sqrt(3) coefficient, and multiplication by sqrt(3) removes its sqrt(2) coefficient. Only integers remain. I read the phrase “full-field unit orbit” in its specific full-field/module-preserving sense. A generator of degree four cannot have all its powers times a fixed nonzero seed in this rank-three module, since the first four such vectors are rationally independent. The multiplier computation does **not** exclude an individual orbit lying in a proper quadratic subfield: for example, (1+sqrt(2))^n lies in the module. This is a nonblocking scope clarification and does not affect (2)-(9); no blanket exclusion of arbitrary individual subfield orbits is accepted. I also independently expanded the four conjugates and obtained the integer norm polynomial (10). Its three other conjugates supply only the existing cubic-height lower estimate. Integrality of the Pell remainders alone likewise gives no square-root lower scale.

## 5. Independent primary-source check

I independently opened the [Chow-Yang author-accepted PDF](https://wrap.warwick.ac.uk/id/eprint/181527/1/WRAP-effective-equidistribution-multiplicative-Diophantine-approximation-lines-Chow-2023.pdf). Its introduction explicitly singles out the pair sqrt(2),sqrt(3), and its line result has an almost-everywhere quantifier. I also opened the [Bennett author PDF](https://personal.math.ubc.ca/~bennett/B-Binom.pdf); the abstract states the effective rational-error exponent 1.79155. It is weaker than the critical rational exponent 1.5 needed here. These readings confirm the packet's use of those sources.

The primary indexed abstracts for [Matala-aho, arXiv:2608.20028](https://arxiv.org/abs/2608.20028) and [Dhanda-Flynn-Haynes, arXiv:2609.29469](https://arxiv.org/abs/2609.29469) were retrieved independently. Direct abstract/full-text opens failed in this review as well. The first abstract asserts a strict-super-Dirichlet conclusion only for a particular class. The second specifies a full number-field basis and discusses logarithmic savings. The manuscript confines its claims to those retrieved statements and uses only elementary exponent checks to explain why they do not settle its ordinary constant. No unavailable full theorem is an input to (2)-(8).

I accept the source note as a dated record of what was retrieved, not a universal negative assertion about the literature. No proof of mathematical impossibility or justification for terminating the original endpoint task follows from it.

## 6. Evidence and decision boundary

The independent checker expands the field norm, verifies the dual lattice pairing symbolically, checks 49 exact unimodular cross-product cases, checks difference-of-squares algebra and exact nearest-integer inequalities for q=1,...,64, and verifies the amplification constants. It passed with every frozen manifest hash intact. No finite scan is used to decide lambda_d, lambda_s, mu, Littlewood, or a valley exponent. The certificate is `adv_endpoint_pell_certificate_v01.json`; this packet has no author script to replay.

The companion cone theorem has been independently reviewed on its own scope. The one-point moving-level criterion in (11) remains explicitly sufficient and unproved. All original A-L2.3 endpoint, sharp-envelope, and unfilled family obligations remain open; this receipt records only the proved reductions and their carefully limited implications.
