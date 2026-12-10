# Source audit for the critical arithmetic slice

Author: `/root/radical_arithmetic`. Version 01, 2026-12-10. This note records a primary source and the exact interface used in `sigma2_frozen_family_v01.md`; it does not replace independent mathematical review.

## Fixed source

Jinpeng An, *Badziahin--Pollington--Velani's theorem and Schmidt's game*, Bulletin of the London Mathematical Society 45 (2013), 721--733. DOI: <https://doi.org/10.1112/blms/bds124>.

Exact author version used: <https://arxiv.org/pdf/1203.2996v1>, dated 14 March 2012, 12 PDF pages. Directly retrieved bytes on 2026-12-10: **206836 bytes**, SHA-256 **`8bfd44f692e6cfefb9c4f7261094234d9f957d8ea379f5db6b5dbfe460ce282e`**. The response began with `%PDF`. The source PDF was also opened through the web retrieval tool and PDF page 4 was visually inspected to disambiguate the exponent in equation (3.2).

The exact inputs are **equation (3.2)**, **equations (3.3)--(3.7)**, and **Proposition 3.1**, on PDF pages 4--5 (printed author-version pages 4--5). Theorem 1.2 alone would give a qualitative winning assertion; it is not by itself our justification for a uniform constant.

## Checked substitution

| Source variable or condition | Value used in the new proof |
| --- | --- |
| Positive weights \(s,t\), sum 1 | \(s=t=1/2\) |
| Fixed coordinate \(\theta\) | The already chosen \(\theta_N=1-\xi_N\) |
| \(\inf_{u\ge1}u^{1/s}\|u\theta\|\) | At least \(3/10\), proved for every constructed \(N\) in section 4 |
| Bob's initial closed interval | \(I=[3/10,5/12]\), independent of \(N\) |
| Alice's first closed half interval | \(A_0=[79/240,93/240]\subset I\) |
| Length \(l\) | \(7/120\) |
| Game parameter denoted beta in the source | \(b=1/2\), not the frequency coordinate |
| \(R=16b^{-4}\) | \(256\) |
| Three entries in source (3.2) | At least \(3/10\); \(7/122880\); exactly \(2^{-115}\) |
| Selected source constant \(c\) | Exactly \(c_0=2^{-115}\), for every line \(\theta_N\) |
| Integer degree of the regular subtree | \([R]-5=251>0\) |

The nested intervals along an infinite subtree path shrink to a point of \(A_0\) avoiding the union of all source forbidden rectangles. At equal weights this gives \(\max(\|u\theta_N\|,\|ux_N\|)\ge c_0u^{-1/2}\) for all denominators. Source rational points are reduced triples; reducing a general triple improves rather than weakens this inequality. Section 3 of the new proof independently transfers it to every dual form, including exclusion of an exact integer relation. The resulting constant after the fixed integer coordinate change is \(c_0^4/2916>2^{-472}\).

## Limits of the invocation

The source is used as an established theorem; its proof is not reproduced here. Its quantitative construction is explicitly available at the cited locations. The new manuscript proves the required common lower bound on each line parameter before invoking it. The limiting slice point is an existence choice; no claim that the game strategy computes that real number is made. Nothing in this invocation addresses the prescribed radical pair, and there is no inference from winning to a fixed-pair conclusion.
