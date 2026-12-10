# Independent equation review: sigma=2 family v01, retained correction record

Reviewer `/root/review05_equations`, role `equation_review`, 2026-12-10. Author `/root/radical_arithmetic`. I am a distinct nonauthor and have not edited the author's files or supplied a replacement derivation.

**Verdict: NEEDS_REVISION for these frozen bytes.** Proof SHA-256: `e96a9bbcca2eb3fccd926827c8c4df232326e4bc55dc520d1c4220e750a3391a`.

The sentence immediately after equation (5), “Reducing a nonprimitive rational triple can only increase its normalized error,” reverses the scaling direction. If (p,q,r)=d(p',q',r'), then the unreduced first error is d^(1+s) times the reduced first error, and similarly d^(1+t) for the second. Reduction therefore decreases these quantities. This is a false local assertion in the stated all-denominator justification.

This finding does **not** refute the theorem or require changing c_0. The reduced lower bound implies the same lower bound for the unreduced triple. I independently retrieved the specified An primary PDF, verified its exact 206836-byte SHA-256 `8bfd44f692e6cfefb9c4f7261094234d9f957d8ea379f5db6b5dbfe460ce282e`, and inspected equations (3.2)–(3.7), Proposition 3.1, and page 4 visually. Those source statements support the intended quantitative avoidance argument with c_0=2^-115.

All local v01 artifact/dependency hashes matched. The author's checker replayed exactly against the frozen rational-constant certificate. The subsequent equation review covered the continued-fraction all-denominator bounds, lattice transfer, permitted physical geometry, actual numerator and full-spectrum Hardy-tail interface; no further issue was identified within the stated subdomain. The complete accepted review is versioned separately after the author/editor correction. This v01 record is preserved rather than silently overwritten.

The finite checks do not certify an infinite arithmetic inequality or asymptotic rate. No endpoint/valley result for the fixed radical pair, arbitrary frozen-tuple classification, or parent closure is granted by this record.
