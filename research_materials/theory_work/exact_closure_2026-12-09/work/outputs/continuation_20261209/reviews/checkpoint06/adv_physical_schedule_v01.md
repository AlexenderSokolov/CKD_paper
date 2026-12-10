# Independent adversarial review: actual source residual oscillation

Reviewer: `/root/review06_adversarial`. Role: `adversarial_review`. Date: 2026-12-10.

**Verdict: ACCEPT for the dense G-delta fixed-system theorem, including the distinct simultaneous and countable quantifiers.** First invalid equation: none found. This directly concerns the physical source residual, but does not classify all specified exceptional systems or close an entire original parent.

Frozen proof: `outputs/continuation_20261209/Bsource_run06/physical_schedule_oscillation_v01.md`, SHA-256 `d10032580d3555a3f2f5525a351bed01f91823c3f91379973e359ad322b64dfc`. Frozen manifest SHA-256 `6bf63036bb892f988b99752cbe9a001edd20b4a2f991b5a39d1001b16c734037`. Author: `/root@ckd-20261210-run06`. I did not participate in the derivation, and have not modified any author or dependency bytes. I reviewed the two underlying run06 source packets independently, including the entrance-zero authorship addendum and the earlier normalized transfer and guarding-block arguments. This body and all exact artifacts are bound by the receipt.

## 1. What the new result actually proves

The original observable is the last scalar component of r^(L+1)=(I-Q)r^(L)+y, with physical Q normalized at the source and diagonal one. The label y_T appearing here is for evaluating the prediction error; prediction uses only the T-1 earlier labels. The signed residual and its value as a function of the real initial phase are essential. Neither its absolute value nor the infinite-future entrance alone would supply a root by interpolation.

One must distinguish two conclusions. First, a common sequence of slots carries a lower bound simultaneously at **every integer layer in the moving band**, hence for every schedule eventually in that band, without countability restrictions. Second, visits to arbitrarily narrow physical target tubes are guaranteed for **a preselected countable list** of sublinear divergent schedules and countably many targets for each. The visits for different targets or schedules need not occur at the same slots. I find no interchange of these two quantifiers in the proof.

## 2. Fixed physical approximants and signs at identical T and L

The scalar companion is conjugate by J_alpha to a rotation; the actual metric is a positive pullback of g diag(2,1), not the conserving witness. The states and true labels are precisely those of the lagged cosine recurrence. The frequency interval keeps sin(alpha) away from zero, so the actual metric is continuous throughout the construction. For the final irrational system the full-circle half-turn symmetry gives an even Perron density and odd true mark, hence exactly zero weighted mean. The actual metric remains nonisometric.

The odd-grid calculation uses q odd and p coprime to q. A sufficiently large prime achieves both the frequency approximation and a phase period contained in any chosen arc. The two signs of the mean follow from its nonzero Taylor coefficient at the origin and antiperiodicity, after excluding the countable union of discrete zero sets in g. Only one g is fixed throughout. No Taylor lower bound uniform in q is invoked.

The decisive input is the **signed vector equivalent (17)** of the Perron-mean packet, not merely its logarithmic norm conclusion. In the scalar setting its prefactor is strictly positive and the limiting mark at each selected periodic orbit has the prescribed nonzero sign. Each endpoint may have its own translated grid. For each of those two fixed systems the equivalent holds as L->infinity and L/T->0, for all sufficiently late slots along the given schedule. A common sufficiently large T therefore exists, without a constant uniform over all rational approximants. At this one T, the same L is used at both endpoints. The factor (-1)^L changes both signs together; even and odd L both give opposite actual scalar signs.

## 3. The uniform moving band and uncountably many fixed slopes

The lower endpoint floor(sqrt(log T)) tends to infinity and the upper endpoint floor(T/log T) is o(T). If a fixed periodic approximant had infinitely many bad T with a violating layer anywhere in the band, one could select those layers and complete the remaining slots with the lower endpoint. This would be a single admissible divergent sublinear schedule contradicting the signed equivalent and its logarithmic asymptotic. This sequential criterion requires uniformity over neither the rational approximants nor all small activities independently of T.

For fixed T the band has finite cardinality, so the simultaneous strict inequalities in (9) are open in the two physical parameters. Taking a union over T preserves openness. Rational grids with either sign occur in every rectangle; at the selected rational point the whole-band conclusion is eventual, proving density. Intersecting over n and the two signs is countable. T>=n ensures unbounded witness slots, and increasing subsequences may be extracted for each sign. These are common to all layers of the band at those slots.

The upper estimate uses the original strict-chain expansion with all subset sizes 0 through L. Each chain has a uniformly bounded physical endpoint gauge and mark and Gaussian factors of magnitude at most one. Since L<=(T-1)/2, the binomial coefficients are nondecreasing up to L. The resulting logarithmic excess above a(T,L) is at most L+log(L+1)+O_g(1), negligible uniformly on the band because T/L>=log T. This also holds for each individually prescribed divergent o(T) schedule. Zeros are compatible with this one-sided estimate.

For each fixed c>0, both c log T and c T^beta with 0<beta<1 eventually lie strictly inside the band, surviving the integer floors and max(1,.) convention. The threshold can depend on c and beta. There is no assertion that all arbitrarily large or small positive real slopes lie inside at one finite T. The common band inequalities avoid an invalid uncountable Baire intersection. Comparison with the upper estimate gives limsup exactly one and infinitely many failures for each fixed tolerance.

## 4. Arbitrarily narrow target tubes and subsequences

For one prescribed i,j,m, take a rational frequency inside an arbitrary open rectangle and two opposite-mean phases in a single connected subarc. The target-growth restriction permits gamma strictly between the limsup in (4) and one. Since a(T,L_i(T))->infinity, at the same sufficiently large T both endpoint magnitudes exceed |b_ij(T)|. Their physical residuals have opposite signs. Continuity at this fixed T,L yields **the exact target value** at some intermediate phase. The tolerance is strictly positive at this slot, so the target tube persists on a nonempty open neighborhood in both parameters, no matter how fast its radius shrinks. A shrinking radius does not require a uniform lower bound on the sizes of these neighborhoods.

This proves the required open density of each V_ijm. It is the actual finite residual that is interpolated. The eventual irrational system is only required to hit the tube; equality at the rational approximant is not asserted to persist as equality at the irrational point.

The augmentation of the prescribed list is countable. Approximating any real number by a sequence of rational centers, with accuracy 1/k and increasing minimum-slot cutoffs, gives that number as a subsequential limit on the final fixed system. The opposite exponentially growing targets each satisfy the strict growth restriction for their fixed k; absolute tolerance one does not affect their asymptotic logarithmic lower bound. Taking k arbitrarily large gives lower limsup one, matched by the chain upper bound. The zero target with tolerance exp(-a²) forces log|r|/a below -a, hence liminf minus infinity; exact zeros are covered by the stated convention. Countable visits do not become a claim of common simultaneous small returns for all real slopes.

## 5. Baire category, Liouville frequency and fixed parameters

The product of the open frequency interval and circle is locally compact Hausdorff and is a Baire space. All asserted parameter constraints are countable intersections of open dense sets: the two sign families, each scheduled target family with unbounded T cutoffs, the complements of rational lines, and the rational approximation neighborhoods for each exponent and minimum denominator. Arbitrarily large prime denominators establish density directly. Avoiding all rational lines prevents an exact rational equality from masquerading as arbitrarily accurate approximation. The resulting irrational frequency is Liouville.

This is a category statement, not a full-measure assertion. In fact the frequencies satisfying all these conditions lie in a null set: even for fixed exponent three, the length of the union at denominator q in a bounded interval is O(q^(-2)), summable over q. The infinitely-often set has measure zero by the elementary tail union bound. There is no conflict between density in category and nullity in measure.

The optional entrance-sign sets are also open dense by positive-activity continuity and the fixed rational-grid limit. Intersecting them adds only countably many requirements. Choosing activities recursively below the preceding one and below 1/n gives alternating signs and intervening entrance zeros. This optional conjunction plays no role in the physical residual proof.

The final point is selected only once, after the schedules, targets, and permitted g have been fixed. Its A1,A2,G,x0,x1 remain identical on every witness subsequence. The construction is an existence theorem, not a numerical sampler or an effective arbitrary-real oracle.

## 6. Independent rational interval certificate

I independently checked the illustrative T=12,L=3,tau=1/11,g=1/64 bracket by a different angle and residual algorithm. The largest root of the degree-22 Chebyshev polynomial T_22 is cos(pi/44); exact rational root isolation and a root-count check enclose it without using the author's Machin formula. A Chebyshev recurrence and the complementary-angle identity enclose the required cosine and sine values. I directly enumerated the 1,11,55,165 chronological chains at degrees 0,1,2,3, respectively, summing one combined physical exponent per chain. Outward integer intervals with scale 10^75 and a certified exponential remainder give strict brackets (-10,-9) and (24,25). Both independent enclosures lie inside the narrower-than-unit author enclosures.

The independent checker `adv_physical_schedule_checker_v01.py` passed, and the separate author script reproduced its frozen certificate byte for byte only in a temporary copy. Every manifest artifact and dependency was hashed before and after. See `adv_physical_schedule_certificate_v01.json`. This finite rational example is not a proof that the chosen illustrative g avoids the theorem's countable exception and is not the final irrational system. The infinite conclusions rest on the signed theorem, interpolation, and Baire argument above.

## 7. Original contract boundary

The result gives physical failure on all original logarithmic and strictly sublinear power schedules in the selected dense G-delta domain. On each schedule in the preselected countable list there are also arbitrarily good returns. It therefore rules out an all-late-slot maximal-growth conclusion for every fixed zero-mean system, while leaving convergence classification of every other specified exceptional phase unresolved. It does not cover linear depths, the matched-row rule, a measure-one parameter set, or a complete universal first-hit or optimality theorem. B3.3-paths, B3.4 and B3.6 remain PARTIAL; no original completion count changes.
