# A3.4. Three further whole bands

Author `research_aexp`. Separate finite-interval subtheorem, pending two nonauthor reviews. The tenth-band proofs and original evidence are immutable dependencies.

**Theorem.** For the original zero-initialized, unit-gain source with the same physical system, metric, labels, and residuals specified in `theorem_band10.md`, both \(|r_t|\) and \(|r_t|/\lambda^{t+1}\) tend to infinity for every fixed \(\lambda\in[1.0527,1.0682]\). Together with the full tenth-band proof this covers every parameter in bands 11, 12, and 13, including the ties. Exactly 14 additional primary zeros lie in these three rational blocks. At each zero the conditional second trace strictly separates, with the same sign as the primary derivative.

## Continuous finite certificates

All formulas and the complexity-independent interpolation remainder are those proved in `theorem_band10.md`. The new checker `multi_band_cover.py` solves separately for each block's cutoff \(T\), analytic radius \(r\), true uniform Cauchy bound \(M\), infinite value and derivative tail bound, and the interpolation remainder. Its inputs and certified outputs are as follows.

| Closed block | Cells, 41 nodes per cell | \(T\) | Complex radius | Root count | Signs of the second traces, in increasing order |
|---|---:|---:|---:|---:|---|
| [1.0621,1.0682] | 50 | 108 | 1/216 | 5 | −, +, −, +, − |
| [1.0570,1.0621] | 60 | 119 | 1/238 | 4 | −, +, −, + |
| [1.0527,1.0570] | 60 | 130 | 1/260 | 5 | +, −, +, −, + |

To check the changed complex bounds, on a block \([l,r']\) the disk radius is at most \((l-1)/12\) and \(1/(2T)\). Its points have \(\Re z>1\). Therefore \(|\arg z|\le r\), \(|\arg(z-1)|\le 1/11\), and \(|\arg C|\le3r\). In the same factorization as in the tenth-band proof, the sum of arguments of the two long-jump geometric factors and the power of \(z\) is at most \((2T-4)r\), since it is bounded by the sum of their degrees times \(r\). The total absolute argument is consequently below \((2T+3)r+2/11<\pi/2\); the source exponent satisfies the same bound. The finite induction gives \(M=10^5 2^{T-1}\) because \((r'+r)^{T+1}<10^5\), which the script checks.

Set \(b=\lfloor\min[\frac12 l(l-1)^2 l^{2(T-2)}, (l^{2T}-1)/6]\rfloor\). The script checks \(b\ge700\), \(b(l^2-1)>10\) and the explicit value/derivative errors from the tenth-band proof with \(F=2(r')^{T+2}2^{-b}\), \(H=2T2^{-b}\), \(w=(T+1)(r')^{2T}\) and the new \(M/r\) bound. They are below \(10^{-75}\) on each block. Since \(r'<1.1\), the ratio after adding \(n(r')^{2(n-1)}\) is below \(4(r')^2e^{-10}<1/2\). With cell width \(w_0\), the correct contour remainder is \(Mr/(r-w_0)[(3w_0/2)/(r-w_0/2)]^{41}\); the derivative error multiplies this by \(2/w_0\). The enclosures at all nodes, the Newton and Bernstein coefficients and every sign comparison use outward MPFI values and exact fractions. In particular no crossing count is taken from a plot or extrapolated from a neighboring band.

## Narrow root boxes and signed tests

The final line of each \(`band{k}_cover.log`\) for \(k=11,12,13\) lists the disjoint strict-monotonicity cells with opposite endpoint signs. Adjacent certified cells span the entire block and either have a strict value sign or strict derivative sign with same-signed endpoints. Each successive integer \(p\) in the corresponding \(`band{k}_locators.txt`\) generates the closed box \([p/10^{220},(p+1)/10^{220}]\). Its containment in the indicated cell and the actual endpoint signs are both checked by `multi_band_traces.py`. The endpoint computation uses enough rows to certify a true value-tail error below \(10^{-300}\). The optional `locate` command generates locators, and their correctness is independent of that generation procedure.

At each box choose the first \(m\) for which \(c_b(l-1)(l^2-1)l^{2(m-1)}\ge52\), with \(c_b=C(l)/\log 2\). The signed-tail bound, \(X_m\), \(P\), \(F\), and \(K\) are the exact same quantities as in `theorem_band10.md`. In this lower parameter range use \(h\ge(l-1)/l\) directly when evaluating \(\theta\). The computed signed certificates are in \(`band{k}_traces.log`\), with separate outward comparisons at every root. In particular all 14 comparisons give \(|X_m|-R_m>10^{-10}\). The smallest magnitude of any displayed \(X_m\) exceeds \(1.760\cdot10^{-7}\). Each distinct parameter thus has either a nonzero primary trace or a rigorously nonzero conditional second trace. Both alternatives give the claimed full-sequence divergence in this domain.

For \(D=10^{40}\), the lower numerators of the bracketing unit grid cells for \(\mu_{11},\mu_{12},\mu_{13}\) are respectively
```text
10621691678642551484589442761431269231465
10570505752212283848816867278047539300461
10527109201475582227135069345532572152050
```
These integers satisfy the negative/positive polynomial checks on adjacent fractions as in the tenth-band manuscript. All three ties lie strictly within the continuous cover. \(\mu_{10}\), the upper boundary of band 11, lies inside the archived tenth-band lower box and above 1.0682. The previously proved enclosure on \([1.0682,1.0758]\) supplies the short overlap needed to complete the whole band 11. The present proof also covers \([1.0527,\mu_{13})\), a sliver of band 14.

## Reproduction

From this directory run
```sh
python3 -B multi_band_cover.py 1.0621 1.0682 50 > band11_cover.log
python3 -B multi_band_cover.py 1.057 1.0621 60 > band12_cover.log
python3 -B multi_band_cover.py 1.0527 1.057 60 > band13_cover.log
python3 -B multi_band_traces.py certify 11
python3 -B multi_band_traces.py certify 12
python3 -B multi_band_traces.py certify 13
```
The prefix engine and polynomial arithmetic reside in `certified_prefix.c` and `certify.py` from the tenth-band proof. The power-of-two outward bound `negpow2` comes from `certify_traces.py`. The fractional comparisons, including each strict sign, are the evidence; decimal summaries facilitate checking their magnitude.
