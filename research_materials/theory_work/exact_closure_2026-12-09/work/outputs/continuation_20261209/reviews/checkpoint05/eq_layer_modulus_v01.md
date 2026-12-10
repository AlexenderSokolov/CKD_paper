# Independent equation review: depth modulus v01, retained correction record

Reviewer `/root/review05_equations`, role `equation_review`, 2026-12-10. Author `/root/matched_joint`. I am a distinct nonauthor and did not edit the manuscript.

**Verdict: NEEDS_REVISION for these frozen bytes.** Proof SHA-256: `d8ec11242b2dbaa1b38ef3f3ba51db93518fdc011e87d93db494cfca453cef8f`.

The last paragraph of §4 incorrectly says the forward difference is (-1)^k times the coefficient of (1-w)^k R at n=L+k. Reindexing the coefficient gives the forward difference itself. At k=1 the coefficient is h_(L+1)−h_L, already the defined Delta_+ h_L. The additional sign is false. The norm estimates are unaffected because they use absolute values, but the stated coefficient identity requires correction.

The normalization in §5 also needs an explicit notation declaration: the matrix acting on b=y/sqrt(kappa) in §1 is the unit-feature similarity, while the matrix acting on the original r* in the physical residual decomposition is I−A in physical coordinates. The dependency contains both operators; the new manuscript should not leave the switch implicit.

I reported both points to the coordinator without editing the author's file. The derivative induction, high-frequency derivative-tail argument, rational coefficient orders in the integrations by parts, and same-terminal telescoping were checked and showed no additional gap. All direct v01 dependency hashes matched. There is no author numerical certificate for this analytic theorem. The independent finite-series check confirms the coefficient identity and its sign, but does not certify any infinite limit.

The detailed review of corrected v02 is separate. This original review is retained and does not close either B3.3 parent.
