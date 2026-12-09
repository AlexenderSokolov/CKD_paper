# Signed source paths on every periodic orbit, for every actual metric

Author `/root/research_bsource_general`. Frozen B3.3-paths, B3.4, B3.6. This is an author theorem awaiting nonauthor review. Fix one real conservative AR(2), one initial pair and one actual SPD G. Assume the state orbit has finite period p and is nonzero. All errors and comparisons use the original vector label y_i=Bz_i, and T−1 observed labels. The period need not be minimal. No lag-invariance, sign, DC, genericity or simplicity of the subdominant spectrum is assumed.

## Conclusions

1. Each fixed positive layer fails on a subsequence by the fixed-layer physical theorem. Every prescribed positive logarithmic slope and every positive sublinear-power slope also fails: every sufficiently late dyadic window contains slots whose errors diverge to infinity with the window. The argument actually applies to L(n)→∞, L(n)=o(n), wherever there are a fixed finite number of complete consecutive cycles at a common depth.
2. A nonconstant periodic orbit has the unique c_*∈(0,1) from the pressure theorem. At every c_*≤c≤1, including the critical equality, the physical residual on L=⌊cT⌋ converges to zero at all slots. At every 0<c<c_* it diverges on a subsequence whenever one explicit nonzero analytic Perron amplitude does not vanish at the saddle; the same failure holds at *every irrational* such c, including amplitude zeros. Each rational c, including any exceptional amplitude zero, has the exact, finite algebraic criterion in §5, giving a successful or failed path for the actual signed readout, with an effective decision on the stated arithmetic interface. For constants, the binomial physical identity gives the c<1 failures and c≥1 exactness directly.
3. Zero outputs and fixed prefixes use the separate physical termination theorem. For periodic nonzero orbits the first nonzero actual y has index 1 or 2. The additional logarithmic and power results do not assume that the output itself has no zeros.

## 1. Group cycles before taking coefficients

Use slot T=pn+j for n≥0 and 1≤j≤p. In p-by-p phase matrices put q_{ij}=exp(w_i·w_j−||w_j||²) and

    B(z)_{ij}=q_{ij} times (1 if j<i, z if j≥i),    M(z)=B(z)/(1−z).

Here the symbol B(z) is a cycle matrix, distinct from the physical linear AR readout B. Its strictly-past orientation follows directly by summing over cycles of source j that precede query i. Let Y be the p-row array of physical y_j and R(z) the generating series of the p-row fixed-point residual r*. The finite triangular source equations imply, in ordinary power series in cycle count,

    R(z)=(I+M(z))⁻¹Y/(1−z),      V(z)=Y/(1−z)−R(z),
    g_j(n,L)=[z^n](M(z)^L V(z))_j,  r_src,T^(L)=r_T*+(−1)^L g_j(n,L).       (1)

The inverse is defined at z=0 since B(0) is strictly lower triangular. R(z) is analytic on a neighborhood of the closed unit disk. Indeed the p periodic normalized features span a finite-dimensional Hilbert space. A full cycle of their orthogonal-complement projections has norm strictly below one on that span: if a unit vector retains norm, every projection retained the norm, so the vector was orthogonal to all the spanning features. Finite-dimensional compactness makes the inequality strict; reversed order works too. Evaluating the physical representer gives uniform geometric decay in the cycle number (with bounded prefix and final slot factors). Thus V(z) has at most a simple pole at z=1 near the closed disk.

For real 0<s≤1 the positive matrix B(s) has a simple positive Perron eigenvalue b(s), strictly larger in modulus than its remaining eigenvalues. Normalize its analytic left row l(s) so l(s)·1=1, choose the positive right column h(s) with l(s)h(s)=1. Both and the projection h(s)l(s) extend analytically in a neighborhood of every s∈(0,1]. This follows from the simple root in the characteristic polynomial and the nonsingular normalization; the ordinary finite-dimensional Perron theorem applies also when p=1. Write H(s)=b(s)/(1−s) for 0<s<1. Then

    A(s):=l(s)V(s)= [H(s)/(1+H(s))] l(s)Y/(1−s).                 (2)

This identity acts on the *actual* signed labels. The analytic vector l(s)Y is not identically zero. Write s=v^p and D(v)=diag(1,v⁻¹,...,v^{−(p−1)}). In D(v)⁻¹B(v^p)D(v) the entries for i>j carry v^{i−j}, and those for j≥i carry v^{p+i−j}. After division by v the limit as v↓0 is the weighted cycle with positive consecutive edges and wrap edge. For p=1 the limit is [q_11]. The limiting Perron eigenvalue is simple, with positive left and right vectors (the other peripheral eigenvalues of an imprimitive cycle are different roots). Its left eigenvector tends to a strictly positive row. Transforming back, l_j(v^p) has nonzero positive leading term times v^{j−1}. The earliest index with nonzero y_j therefore gives a unique lowest power in l(v^p)Y. The analytic identity principle now proves the assertion and shows l(s)Y has a finite zero order, possibly zero, at every interior s and at s=1. This proof does not require any signed combination to have a fixed sign.

## 2. Extracting a true physical component on short growing layers

Let h_0≥0 be the order of the vector l(z)Y at z=1. At least one output coordinate has that order; fix it in this section. The scalar A(z)=l(z)V(z) then has a nonzero leading constant times (1−z)^{h_0−1}. Choose an integer K>h_0+1 and let F(z) be the degree-(K−1) Taylor row of l(z) at 1. In cycle-coefficient space, multiplying M^L V by F(z) forms a fixed finite linear combination of the original physical rows g_j(n−i,L), 0≤i<K. Only actual trajectory rows occur.

For integers L→∞, L=o(n), choose s=s(n,L) near 1 solving

    m(s) = s H'(s)/H(s) = n/L.

Here m=s b'/b+s/(1−s), so d=1−s∼L/n, and s m'(s)∼d⁻². Existence and uniqueness near 1 follow directly by differentiating; derivatives of b stay bounded there. We prove

    [z^n] F(z) M(z)^L V(z)
        = (1+o(1)) H(s)^L s^(−n) A(s) d/sqrt(2π L).               (3)

In (3) take the fixed nonzero real coordinate; the error is relative. The proof needs no inequality of the form r^L≪n^(−h_0), which would lose small logarithmic slopes.

On a fixed small complex neighborhood of z=1 one has F(z)=l(z)+O(|1−z|^K) and l(z)M(z)^L=H(z)^L l(z). On the integration circle z=s exp(it), entrywise |B(z)|≤B(s). Weighted by its positive right Perron vector, B(s) has induced norm b(s); the vector and its reciprocal components remain bounded as s↑1. Thus ||B(z)^L||≤C b(s)^L. The integral error in replacing F M^L V by H(z)^L A(z) on a small fixed arc around 1 is bounded by

    C s^(−n) b(s)^L ∫ |1−s exp(it)|^{−L+K−1}dt
      ≤ C' s^(−n) H(s)^L d^K /sqrt(L).

For the last estimate use |1−s exp(it)|²≥d²+C_1 t² on [−π,π] and the integral of (1+u²)^{−m/2}≤C_2/sqrt(m) for m≥2 (e.g. u=tan v). The error above divided by the proposed main term is O(d^{K−h_0}). Away from the small fixed arc, F and V are bounded and the original integral is at most C s^(−n)H(s)^L (C'd)^L, negligible on the same scale for every L→∞.

For the scalar main term, |b(z)|≤b(s) since it is an eigenvalue of B(z), whose entrywise modulus is at most B(s). On a smaller fixed arc we have |A(z)|≤C|1−z|^{h_0−1}. Put t=d u/sqrt(L). For fixed u, A(s exp(it))/A(s)→1 and

    (H(s exp(it))/H(s))^L exp(−int) → exp(−u²/2).

Expand log H near s; its first and second angular derivatives are i m(s), −s m'(s), and the third derivative is O(d⁻³) on |t|≤d/2. The linear term cancels exactly and L times the cubic remainder is O(|u|³/sqrt(L)). To justify the integral limit, the absolute normalized integrand is bounded by C(1+C_1 u²/L)^{−(L−h_0+1)/2} using the preceding modulus bounds and |A(s)| comparable to d^{h_0−1}. If h_0=0 this follows by combining the negative powers directly. For L large it is bounded by a constant times (1+C_1 u²/L_0)^{−L_0/4} for a fixed L_0>8, by monotonicity of (1+x/L)^L. Dominated convergence proves (3).

The magnitude in (3) diverges: H(s) is comparable to d⁻¹, s^(−n)≥1, and a fixed power d^{h_0} is dominated by (b(s)/d)^L/sqrt L. If a common depth L holds over the last K full cycles then at least one of those pK *actual* physical outputs has norm bounded below by the magnitude in (3) divided by the fixed sum of absolute filter coefficients. The fixed point tends to zero. Both the logarithmic and the sublinear power prescribe o(T) jumps in [T,2T], hence some constant-depth stretch there has unbounded length. Choosing a complete pK-slot window inside such a stretch for every sufficiently late dyadic interval proves conclusion 1. No phase shift of the starting system, sign choice in a path weight, or comparison between different initial states has entered.

## 3. Interior saddle at fixed linear density

The matrix B(s) is entrywise log-convex as a function of log s (its monomial entries have affine logarithms). For the Perron eigenvalue the same convexity follows without an entrywise eigenvalue theorem: log of the sum of entries of B(s)^k is a log-sum-exp of affine functions, and its value divided by k tends to log b(s). Consequently v(s)=s m'(s)>0 from the strictly convex term −log(1−s). The cycle expansion at zero gives m(0+)=1/p (analytically b(v^p)=v(b_0+O(v)) with b_0>0). At 1 the mean diverges. For any fixed 0<c<1 choose the unique s_c with m(s_c)=1/(pc). Denote Λ(c)=c log H(s_c)−(1/p)log s_c.

The exponential rate for the unsigned coefficient identified in the pressure paper is Λ(c). To verify this claim independently, use strictly positive scalar starting weights at the first selected slot in H^L 1, replace V(z) in (1) by the constant-cycle data 1/(1−z), and apply the saddle argument immediately below; every phase row has a strictly positive amplitude. In scalar notation H^L 1 here means the actual triangular (Q−I)^L on constant test data. The resulting positive chain sum is bounded above and below by fixed multiples of W_{T−1}(L), using the single final edge and bounded gauge. This argument computes the path pressure and does not use constant test data as the physical lower bound.

Here are details of the saddle estimate, also used for actual data. On z=s_c exp(it) outside any fixed neighborhood of t=0, the bound ||M(z)^L||≤C H(s_c)^L |(1−s_c)/(1−z)|^L gives a strict exponential loss. On a sufficiently small arc its simple top part is H(z)^L h(z)l(z); the remaining powers have norm O(H(s_c)^L γ^L), γ<1, uniformly on the arc. This follows from spectral separation and a contour resolvent bound for the complementary finite matrix power, after shrinking that arc. The local scalar exponential has expansion

    log(H(s_c exp(it))/H(s_c))=i m t−v t²/2+O(|t|³).

Its real part provides Gaussian domination. For each phase row, if A(s_c)≠0, the coefficient equals

    (h_j(s_c)A(s_c)+o(1)) H(s_c)^L s_c^(−n)/sqrt(2π L v).        (4)

Indeed n−Lm is bounded when T=pn+j, L=⌊cT⌋. At arbitrary amplitude including a zero one always has the upper bound O(H(s_c)^L s_c^(−n)/sqrt L); at c=c_* the exponential factor is bounded, so the physical error tends to zero. For 0<c<c_* with A(s_c)≠0, (4) implies exponential divergence at every slot. Entirely constant trajectories use the separate exact binomial formula.

## 4. Signed zeros and irrational fixed slopes

Suppose A(s_c) vanishes to order k≥1 and choose an output coordinate with exactly this order. In the scalar integral for row j the amplitude h_j(s_c exp(it))A(s_c exp(it)) has a Taylor expansion a_j(it)^k+b_j(it)^{k+1}+O(t^{k+2}) with a_j real and nonzero. Put δ=n−Lm. If k is even the first nonzero Gaussian moment at order L^{−k/2} gives a nonzero real leading coefficient, uniformly for bounded δ. If k is odd, the first moment is zero, but the coefficient at order L^{−(k+1)/2} in the normalized integral is a real affine function of δ whose slope is nonzero. In detail the slope arises only from multiplying a_j(it)^k by −iδt; its Gaussian moment of even order k+1 is nonzero. The other contributions at this order are the b_j term and the cubic term in the logarithm times L. These statements follow by using u=t sqrt L, expanding on |u|≤L^{1/20} through that order with a uniform Gaussian times polynomial remainder, and bounding the complementary arc by Gaussian decay. The integral includes the common factor H(s_c)^L s_c^(−n)/sqrt(L). All expansions are uniform for δ in a fixed compact set.

Fix a single phase index j. For irrational c the offsets δ=( {c(pn+j)}−cj)/(pc) are dense in an interval of positive length. An affine function of nonzero slope is bounded away from zero on some open subinterval. There is therefore an unbounded subsequence with an exponential physical lower bound times a fixed inverse power of L whenever Λ(c)>0. An odd-order amplitude zero thus cannot imply success on an irrational slope in the positive side of the pressure crossing. Rational slopes with a possible exact cancellation of this affine function for every relevant phase use the independent algebraic calculation next.

## 5. Rational slopes without a noncancellation hypothesis

For c=a/b in lowest terms and 0<c<1, write T=pb n+r, 1≤r≤pb, j=1+((r−1) mod p), d=floor((r−1)/p), and e=floor(ar/b). The cycle count is bn+d and the depth is ap n+e. For every output coordinate the generating function of the transient with its harmless layer sign removed on this precise progression is the following single Laurent constant term:

    D_{r,j}(w)=CT_z z^(−d) [ M(z)^e (I−w z^(−b)M(z)^(ap))⁻¹ V(z) ]_j.       (5)

All factors are rational in z,w. On any sufficiently small fixed circle |z|=s<1 the inverse has a convergent geometric series for |w| small. Coefficient extraction term by term gives exactly (1), including the original signed V. The integral of this rational function times dz/z is a finite sum of residues at z poles inside the circle. The poles are algebraic functions of w, hence so are their residues (combine identical poles and use the derivative formula for multiple roots). The selected sum is analytic at w=0 and algebraic over the coefficient field in w. This also gives a constructive branch selection by small-circle continuation, or by expansion of the polynomial roots in fractional powers of positive w near zero and selecting their limits. Any fixed radius avoiding limiting poles suffices; only (5)'s Taylor branch is used.

For each r and each real output coordinate, an identically zero or polynomial D passes. For each other D compute its nearest genuine singularity modulus R from the Taylor branch, skipping any removable candidate. If R>1 it passes; if R<1 it fails. If R=1 inspect every genuine singularity on the unit circle. It passes precisely when every nonzero singular Puiseux term has exponent >−1, with all ordinary nonnegative integer powers ignored. (Equivalently check the smallest singular exponent at each such point.) The path converges to zero iff every coordinate in every progression passes. This follows because r*→0. To verify the boundary test, a term C(1−w/w_0)^α has coefficients w_0^(−n) C n^{−α−1}/Γ(−α)(1+O(1/n)), including negative integer poles; this follows directly from the generalized binomial coefficients and their gamma ratio. Removing sufficiently many terms leaves an analytic function on the open unit disk with a continuous first derivative along its boundary (the higher Puiseux remainder has that property locally). Its coefficients are o(1) by Fourier integration, or O(1/n) by one integration by parts. The most singular terms of exponent ≤−1 have a nonzero finite sum of distinct unit exponentials after normalization. Its limsup modulus is positive because the averages of its squared modulus tend to the sum of squared coefficients. This proves necessity even where complex singularities share a modulus. For R<1 the Cauchy–Hadamard formula yields an exponentially divergent subsequence. All tests are finite algebraic branch computations with identically zero recognized first. On an effective exact ordered-real field interface supporting equality/sign for the input q_{ij}, physical entries, and algebraic extensions, these constitute an actual decision: form (5), isolate the zeros of its leading coefficient and discriminant after obtaining its square-free minimal branch polynomial, continue from 0 by algebraic root isolation along paths in successive disks, and check local Puiseux expansions at candidates. Singular points of other sheets and removable candidates are traversed using local analytic expansions; no circle beyond the first genuine singularity is required. Algebraic root isolation and Puiseux expansions require equality decisions in the coefficient field. Mere black-box intervals of arbitrary real data cannot justify exact ties, zero coefficients or root-modulus equality. This is a necessary and sufficient computable criterion on the specified interface, not an assertion that all rational exceptional subcritical slopes fail. Finitely many such exceptional tests on each closed interior slope interval suffice, as the analytic vector l(s)Y has finitely many zeros on compact subintervals.

## Scope

The finite period and actual q_{ij} must be given for the effective finite algebraic test. For general effective inputs and a strictly nonzero amplitude, ordinary interval evaluations at trial s and implicit bracketing suffice. The proof covers all physically signed outputs of periodic conservative AR(2), including purely rotating vectors with no DC and periods for which the kernel is genuinely nonconvolutional. General infinite orbit closures are outside the cycle rationality argument.
