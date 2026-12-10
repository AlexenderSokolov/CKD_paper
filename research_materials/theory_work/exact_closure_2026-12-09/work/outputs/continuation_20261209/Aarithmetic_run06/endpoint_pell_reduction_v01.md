# A-L2.3: quantitative endpoint transfer, simultaneous Pell remainders, and the exact literature boundary

Author: `/root/arithmetic06`. Version 01, 2026-12-10. **Author-proved candidate and dated source audit; no self-acceptance.** This supplement preserves the frozen original radical orbit and the existing endpoint theorem. It gives a quantitative arithmetic bridge and an entirely integer quadratic-remainder formulation, and distinguishes what a CKD endpoint decision would and would not settle. It does not assert that either endpoint sign has been proved.

## 1. Fixed object and new quantitative statement

Use the original A1 physical AR(2), actual \(G\), adjacent initial states, target \(W_g=BG^{-1/2}\pi_1\), original source protocol, and

\[
 \alpha=(\sqrt2-1,2-\sqrt3),\qquad
 Y_N=ND_N^2/V^2,\qquad M_N=\log N/\log\log N.
\]

Integer shifts and a sign change of the second coefficient preserve both ordinary approximation constants, so write \(\beta=(\sqrt2,\sqrt3)\). Define

\[
 \lambda_d=\liminf_{\substack{h\in\mathbb Z^2\\\|h\|_\infty\to\infty}}
 \|h\|_\infty^2\|h\cdot\beta\|,
 \qquad
 E(q)=\max(\|q\sqrt2\|,\|q\sqrt3\|),
 \qquad
 \lambda_s=\liminf_{q\to\infty}qE(q)^2.
 \tag{1}
\]

Both constants are finite by elementary Dirichlet pigeonholing. They are nonnegative. The first is exactly the \(\lambda=\liminf_Q Q^2d(Q)\) of the accepted CKD endpoint theorem. To check this last identification, \(d(\|h\|_\infty)\le\|h\cdot\beta\|\) gives one inequality. Conversely, a vector realizing \(d(Q)\) must have unbounded height along any sequence with bounded \(Q^2d(Q)\), since each fixed nonzero vector has positive distance; its own score is at most \(Q^2d(Q)\).

**Theorem A-L2.3.RADICAL-CONSTANT-TRANSFER.**

\[
 \frac{\lambda_s^2}{16}\le\lambda_d\le2\sqrt{\lambda_s}.
 \tag{2}
\]

The constants in (2) are explicit and independent of the pair; the proof in section 2 in fact applies whenever \(1,\beta_1,\beta_2\) are rationally independent. It is a specialized quantitative form of ordinary transference, not a claim to a new general transference theorem.

Let \(p_q,r_q\) be nearest integers to \(q\sqrt2,q\sqrt3\), respectively, and put

\[
 U_q=p_q^2-2q^2,\qquad V_q=r_q^2-3q^2,
 \qquad
 \mu=\liminf_{q\to\infty}
 \max\left\{\frac{U_q^2}{8q},\frac{V_q^2}{12q}\right\}.
 \tag{3}
\]

**Theorem A-L2.3.PELL-REMAINDER.** One has \(\mu=\lambda_s\). Consequently the following are equivalent:

1. The original radical CKD endpoint \(D_N^2=O(M_N^4/N)\) fails.
2. \(\lambda_d=0\).
3. \(\lambda_s=0\).
4. \(\mu=0\).
5. For every \(\varepsilon>0\), there are infinitely many positive integer triples \((q,p,r)\) with
   \[
    |p^2-2q^2|<\varepsilon\sqrt q,
    \qquad |r^2-3q^2|<\varepsilon\sqrt q.
    \tag{4}
   \]

The CKD equivalence in item 1 is the accepted same-orbit endpoint theorem, `A_L2_A1_algebraic_endpoint.md`, equation (2); it is not reproved by changing its target. The new content here is the explicit bridge (2), the exact integer expression (3), and the literal simultaneous remainder criterion (4).

## 2. Proof of the quantitative ordinary transfer

### 2.1 A direct residue-pigeonhole inequality

Choose unbounded \(q\) along which \(qE(q)^2\) tends to \(\lambda_s\). Let \(p\in\mathbb Z^2\) be nearest to \(q\beta\), and put \(s=\lfloor\sqrt q\rfloor\). The \((s+1)^2>q\) pairs in \(\{0,\ldots,s\}^2\) cannot have different values of their dot product with \(p\), modulo \(q\). Subtract two with the same residue. The resulting \(h\ne0\) has \(H=\|h\|_\infty\le s\le\sqrt q\), and

\[
 \|h\cdot\beta\|\le2HE(q)/q,
 \qquad
 H^2\|h\cdot\beta\|\le2\sqrt q E(q).
 \tag{5}
\]

The distance in (5) tends to zero, so the produced \(H\) tend to infinity after passage to a subsequence: a bounded set of nonzero integer pairs has a positive minimum distance by rational independence. Taking lower limits proves
\(\lambda_d\le2\sqrt{\lambda_s}\).

### 2.2 The reverse direction with an explicit planar constant

Let

\[
 \Lambda=\{(a,b,a\beta_1+b\beta_2-m):a,b,m\in\mathbb Z\},
 \quad
 D_t=\operatorname{diag}(t^{-1},t^{-1},t^2).
\]

These are unimodular lattices. Take integer triples with
\(H=\max(|a|,|b|)\to\infty\),
\(e=|a\beta_1+b\beta_2-m|>0\), and \(H^2e\to\lambda_d\). Take \(m\) to be nearest, and define

\[
 t=(H/e)^{1/3},\qquad \rho=(H^2e)^{1/3}.
\]

The vector \(v=(a/t,b/t,t^2(a\beta_1+b\beta_2-m))\in D_t\Lambda\) has Euclidean length at most \(\sqrt3\rho\). Divide it to its primitive part \(v_0\), if necessary.

For any primitive vector of a unimodular lattice \(L\subset\mathbb R^3\), the planar lattice \(v_0^\perp\cap L^*\) has covolume \(|v_0|\). Indeed extend \(v_0\) to a basis of \(L\). The second and third vectors of the dual basis span precisely that planar lattice; their cross product is \(\pm v_0\), because the basis determinant has absolute value one.

A rank-two lattice of covolume \(A\) has a nonzero vector of Euclidean length at most \(2\sqrt{A/\pi}\): a disk of radius \(\sqrt{A/\pi}+\eta\) has area greater than \(A\), so two of its points agree modulo the lattice, and their difference has length at most twice that radius. The lattice minimum is attained, so let \(\eta\downarrow0\). Thus \((D_t\Lambda)^*\) contains a nonzero vector of length at most

\[
 C_0\sqrt\rho,\qquad C_0=2\,3^{1/4}/\sqrt\pi.
\]

It has the form

\[
 (t(p-q\beta_1),\ t(r-q\beta_2),\ q/t^2)
 \quad(p,r,q\in\mathbb Z).
\]

For all sufficiently large input heights, \(q\ne0\): if \(q=0\), its length is at least \(t\), whereas
\(C_0\sqrt\rho/t=C_0\sqrt e\to0\). Change its sign to make \(q>0\). Therefore

\[
 q\le C_0\sqrt\rho\,t^2,
 \qquad E(q)\le C_0\sqrt\rho/t,
 \qquad qE(q)^2\le C_0^3\sqrt{H^2e}.
 \tag{6}
\]

The denominators \(q\) produced here tend to infinity after passage to a subsequence. Indeed the first two coordinate errors tend to zero because \(\rho\) stays bounded and \(t\to\infty\), and no bounded nonzero \(q\) has both errors zero. Now

\[
 C_0^3=8\,3^{3/4}/\pi^{3/2}<4,
\]

using \(\pi>3\) and \(3^{3/4}>2\). Thus (6) proves \(\lambda_s\le4\sqrt{\lambda_d}\), which is the remaining inequality in (2). This proof controls the ordinary maximum norm. It does not replace that norm by a product.

## 3. Proof of the Pell-remainder formulation

Factoring a difference of squares gives the exact identities

\[
 |q\sqrt2-p_q|=\frac{|U_q|}{p_q+q\sqrt2},\qquad
 |q\sqrt3-r_q|=\frac{|V_q|}{r_q+q\sqrt3}.
\]

Since \(p_q=q\sqrt2+O(1)\) and \(r_q=q\sqrt3+O(1)\), uniformly in \(q\),

\[
 qE(q)^2=
 (1+O(q^{-1}))
 \max\left\{\frac{U_q^2}{8q},\frac{V_q^2}{12q}\right\}.
 \tag{7}
\]

A common multiplicative \(1+O(q^{-1})\) bound for the two positive summands justifies (7) even when their maximum changes coordinate. Taking lower limits proves \(\mu=\lambda_s\). If \(\mu=0\), its minimizing unbounded subsequence has \(|U_q|,|V_q|=o(\sqrt q)\), and yields (4) for every \(\varepsilon\).

Conversely, any positive triples in (4) with \(q\to\infty\) have
\(|p-q\sqrt2|,|r-q\sqrt3|=O(\varepsilon q^{-1/2})\). They are therefore the nearest-integer choices for all sufficiently large \(q\). Taking arbitrarily small \(\varepsilon\) yields \(\mu=0\). The requirement of infinitely many triples in (4) forces unbounded \(q\), since each fixed \(q\) permits only finitely many \(p,r\). Items 1--5 now follow from (2) and the inherited endpoint equivalence.

The positive endpoint is equivalently a fixed \(c>0\) such that at every sufficiently large denominator at least one nearest-integer Pell remainder has magnitude at least \(c\sqrt q\). This is not supplied by knowing that the individual nonzero remainders are integers: integrality only gives a constant lower bound, smaller than the required square-root scale.

## 4. Quantitative consequence for the original CKD critical amplification

Let

\[
 \mathcal A=\limsup_{N\to\infty}\frac{Y_N}{M_N^4}.
\]

The accepted full-spectrum endpoint proof gives fixed positive physical constants \(c_*,C_*\) with
\(c_*\lambda_d^{-2}\le\mathcal A\le C_*\lambda_d^{-2}\), using the extended value \(+\infty\) at \(\lambda_d=0\). Combining that theorem with (2)--(3), when \(\mu>0\), gives

\[
 \frac{c_*}{4\mu}\le\mathcal A\le\frac{256C_*}{\mu^4}.
 \tag{8}
\]

When \(\mu=0\), \(\mathcal A=+\infty\). These are comparison bounds, not exact evaluations of \(\mathcal A\). They connect the prescribed physical quantity to an integer quadratic-remainder score; a positive value of that score remains unproved.

## 5. Relation to Littlewood: exactly one implication

For each \(q\),

\[
 q\|q\sqrt2\|\,\|q\sqrt3\|\le qE(q)^2.
\]

Consequently **failure** of the original CKD critical bound implies

\[
 \liminf_{q\to\infty}q\|q\sqrt2\|\,\|q\sqrt3\|=0.
 \tag{9}
\]

Equation (9) is Littlewood's conjectured conclusion for this exact prescribed pair. The reverse implication has not been proved here and cannot be inferred from the inequality. A sequence can have a small product while its larger error remains comparatively large. Likewise, a positive ordinary constant \(\lambda_s\) does not contradict (9). Thus deciding the CKD endpoint is not asserted to be *equivalent* to Littlewood, and a lack of a known proof of (9) is not by itself a proof that the positive CKD endpoint is inaccessible.

Chow and Yang's primary paper, *Effective equidistribution for multiplicative Diophantine approximation on lines*, introduction, equation (1.1), explicitly leaves (9) for \((\sqrt2,\sqrt3)\) unsettled. Their positive result is for almost every point on each line; it does not select this point. The author-accepted PDF was opened and checked on 2026-12-10: [Warwick repository, PDF pp. 2--3](https://wrap.warwick.ac.uk/id/eprint/181527/1/WRAP-effective-equidistribution-multiplicative-Diophantine-approximation-lines-Chow-2023.pdf). The claim here is confined to that explicit source statement and the search result described in section 7, not an assertion that a later proof cannot exist.

## 6. Why the obvious special-field methods do not give the missing constant

The field \(K=\mathbb Q(\sqrt2,\sqrt3)\) has basis \(1,\sqrt2,\sqrt3,\sqrt6\) and degree four. The rank-three module used by the endpoint is

\[
 \mathcal M=\mathbb Z+\mathbb Z\sqrt2+\mathbb Z\sqrt3.
\]

Its multiplier ring is exactly \(\mathbb Z\). To prove this, if \(u\mathcal M\subseteq\mathcal M\), then \(u=u_0+u_1\sqrt2+u_2\sqrt3\) with integer coefficients because \(1\in\mathcal M\). Multiplying by \(\sqrt2\) forces \(u_2=0\), and multiplying by \(\sqrt3\) forces \(u_1=0\), by linear independence of the four field basis elements. The only invertible multipliers of \(\mathcal M\) are therefore \(\pm1\). A nontrivial full-field unit orbit does not stay in this three-generator module.

For \(e=a\sqrt2+b\sqrt3-m\), its field norm is the nonzero integer

\[
 \operatorname{Norm}_{K/\mathbb Q}(e)
 =(m^2+2a^2-3b^2)^2-8m^2a^2.
 \tag{10}
\]

The other three conjugates have size \(O(H)\) when \(e\) is small and \(H=\max(|a|,|b|)\). The resulting direct estimate is \(|e|\gtrsim H^{-3}\), the already available effective exponent, and yields no positive lower bound for \(H^2|e|\). Equation (10) and the multiplier computation are exact. They rule out these two particular shortcuts; they do not rule out every argument using the biquadratic field.

The indexed primary abstract of Dhanda, Flynn and Haynes, *A geometric proof of Peck's theorem*, [arXiv:2609.29469](https://arxiv.org/abs/2609.29469), requires a full number-field basis and describes refined logarithmic savings, including the natural biquadratic basis. Here that basis has three nonconstant coordinates. Any estimate of the form \(\|q\sqrt2\|,\|q\sqrt3\|\le Cq^{-1/3}(\log q)^{-A}\), for fixed \(A\), only bounds \(qE(q)^2\) by a quantity of order \(q^{1/3}(\log q)^{-2A}\), which does not tend to zero. Dropping the \(\sqrt6\) coordinate from a three-factor product bound also gives no two-factor upper bound. These are direct exponent and inequality checks, not claims about portions of the 2026 paper that were unavailable in full text.

## 7. Recent primary-source check and its limits

The web search was performed on **2026-12-10 UTC**, using both available search indexes and exact titles/identifiers. The retrieved primary statements relevant to the fixed pair were:

| Primary source | Statement actually verified | Consequence for this task |
|---|---|---|
| Chow--Yang, author-accepted paper linked in section 5 | Introduction explicitly retains the specified-pair product problem; the main approximation theorem is almost everywhere on a line | Supplies a precise known-open product comparison, with its original quantifiers |
| Bennett, *Simultaneous rational approximation to binomial functions*, Trans. AMS 348 (1996), first two PDF pages, [author PDF](https://personal.math.ubc.ca/~bennett/B-Binom.pdf) | Effective lower bound for the maximum rational approximation error with exponent 1.79155 | The critical rational exponent here is 1.5, so this theorem does not give a positive equality constant |
| Matala-aho, *Simultaneous approximation to pairs of real numbers*, [arXiv:2608.20028](https://arxiv.org/abs/2608.20028), primary indexed abstract | For a particular class, infinitely many denominators have both errors \(\le q^{-\gamma}\) with some \(\gamma>1/2\) | That conclusion cannot hold for the present linearly independent algebraic triple, by the subspace-theorem consequence already proved in the accepted endpoint manuscript |
| Dhanda--Flynn--Haynes, [arXiv:2609.29469](https://arxiv.org/abs/2609.29469), primary indexed abstract | A full-basis number-field statement with logarithmic savings; the natural biquadratic basis is covered by an extension | Full-basis dimension and the critical powers must be kept; section 6 gives the nonimplication calculation |

For the Matala-aho exclusion, the accepted Schmidt consequence says that for every \(\eta>0\), the rational maximum error is at least \(c_\eta q^{-3/2-\eta}\). Equivalently \(E(q)\ge c_\eta q^{-1/2-\eta}\). Given \(\gamma>1/2\), take \(0<\eta<\gamma-1/2\). Then \(E(q)\le q^{-\gamma}\) is impossible for all sufficiently large \(q\). Thus this special sufficient class cannot contain this radical pair; the paper's indexed conclusion has not been misapplied to all pairs.

The full text of the two 2026 arXiv papers could not be opened through the available web retrieval in this turn; only their primary indexed abstracts were used. Secondary pages were used only to locate titles, then discarded as proof sources. No primary proof deciding \(\lambda_s\), \(\lambda_d\), or (9) for this exact pair was located. This is a dated, limited search conclusion. The mathematical packet remains independent of any negative universal claim about the literature.

## 8. The valley obligation is a different question

There is no proved reduction here of the exact lower logarithmic exponent to Littlewood, to \(\lambda_d=0\), or to \(\lambda_d>0\). The new `cone_valley_lower_v01.md` proves the stronger unconditional all-integer bound
\(Y_N\gtrsim M_N^{3/2}/(\log M_N)^2\) without deciding those constants. The accepted attainable upper side still gives lower logarithmic exponent at most two.

A precise sufficient target for exponent two is weaker than a full counting asymptotic. Fix a nonzero actual physical pole \(a\). For every fixed \(0<\varepsilon<1/2\), put \(r=X^{-1+\varepsilon}\). If for every sufficiently large integer \(N\) one can find **one** positive-coordinate index \(k\asymp X\), in a compact interior patch of the true Bessel level, with

\[
 p_k\asymp (Nr^2)^{-1},\qquad
 \|(k-a)\cdot\alpha\|\le r,
 \tag{11}
\]

where the comparison constants may depend on \(\varepsilon\) but not \(N\), the same actual-pole interface gives \(Y_N\gtrsim r^{-2}=X^{2-2\varepsilon}\). Taking every \(\varepsilon>0\) and the accepted upper side would prove that the lower logarithmic exponent equals two. Formula (11) is not established by the current cone argument, nor is it asserted necessary for the original valley conclusion. It identifies a concrete moving-level shrinking-target estimate that would suffice, while preserving the exact fixed orbit and all-integer quantifier.

## 9. Status and dependencies

The new cone bound and the quantitative implications in this note are proposed for independent review. The critical sign, exact radical valley exponent and matching envelope, and remaining original family parameter domains remain unresolved. A solution of the negative CKD endpoint branch would prove (9); no claim of mathematical impossibility is made for either branch. `endpoint_manifest_v01.json` binds these bytes, the companion new theorem, the source-verification note, the frozen task and register, and every reused local proof. No original ledger action has been taken by the author.
