# A3.4. The complete tenth band

Author `research_aexp`. Frozen A3.4 contract SHA-256 `a9ca7293f60cf9ba1bac5a67a7188e75d2ae9fb68311e4875fe1dea3f51818f0`. This is a new subtheorem pending two nonauthor reviews.

**Theorem.** Let \(\mu_j>1\) solve \(\mu_j^{j+1}=1+\mu_j\). For every fixed \(\lambda\in[\mu_{10},\mu_9)\), both \(|r_t|\) and \(|r_t|/\lambda^{t+1}\) tend to infinity along all integer times for the frozen one-pass source. Exactly four interior parameters annul the leading trace. The conditional second trace has signs \(+,-,+,-\) there, respectively. The lower tie has strictly negative leading trace.

## Model and two traces

Use \(A_1=1+\lambda, A_2=-\lambda\), \(Z_1=(\lambda,1)\), \(G=(2\log2/5)I_2\), zero initialization, unit gain and prediction before observation. With \(q_t=\lambda^{t-1}\), the actual trajectory is \(Z_t=q_t(\lambda,1)\), and its next label is \(y_t=\lambda^2q_t\). Set \(a=(2\log2/5)(1+\lambda^2)\), \(C=a/(1+\lambda)\), \(S_t=C(q_t^2-1)\), \(f_t=y_te^{-S_t}\) and \(u_t=(-1)^{t-1}e^{-S_t}r_t\). The scalar recursion is
\[
 u_1=\lambda^2,\qquad u_t=u_{t-1}+(-1)^{t-1}f_t+
 \sum_{s=1}^{t-2}(-1)^{t-s+1} e^{-C(q_t-q_s)(q_t-q_{s+1})}u_s .
\]
The normalized limit \(U=\lim u_t\) exists. On its exact zero set use \(V_t=e^{\xi_t}u_t\), \(\xi_t=C\lambda(\lambda-1)(q_t^2-1)\), and the convergent second trace \(V_\infty\). The physical residual has magnitude asymptotic to \(|U|e^{S_t}\) if \(U\ne0\). At a primary zero with \(V_\infty\ne0\) it is asymptotic to \(|V_\infty|e^{C(1+\lambda-\lambda^2)(q_t^2-1)}\). Both exponents have a positive quadratic coefficient here. Both exponentials dominate the actual label. These statements use `../../theory/A3_growth.md` §§1–4 and `../../theory/A3_expanding_two_scale_separation.md` §§1–3.

## Real tails for the leading trace and its derivative

Work on the larger closed rational segment \([L,R]=[1.0682,1.0758]\). The real long-jump row sum is at most \(H_n=(n-2)e^{-D_n}\), \(D_n=a\lambda(\lambda-1)^2q_{n-2}^2\). For \(T=96,110\) respectively,
\[
 D_{T+1}>\tfrac12 L(L-1)^2L^{2(T-2)}>600,3800,
 \qquad S_{T+1}>(L^{2T}-1)/6>50000,330000
\]
where paired thresholds correspond to the two cutoffs. Thus one can use exponent thresholds \(b=600,3800\) respectively for both quantities. The consecutive exponent increments are at least \(b(L^2-1)\). Even after multiplying by \(nR^{2(n-1)}\), the ratios between successive positive majorants of either tail are below \(1/2\) since \(4R^2e^{-b(L^2-1)}<1/2\). In particular \(F=2R^{T+2}2^{-b}\), \(H=2(T-1)2^{-b}\) bound their unweighted sums. Prefix bounds \(M_T=10^5 2^{T-1}\) follow from \(f_t<10^5\), \(e^{-\Delta_{ts}}\le1\), and induction on rows. Thus the entire sequence is bounded by \(M'=(M_T+F)/(1-H)\), and \(|U-u_T|\le F+HM'\). For \(T=110\) this is below \(10^{-300}\).

For \(T=96\) the finite derivative bound on the complex disks below is \(M_1=10^{34}/0.006\). Differentiating the finite recurrence gives \(|f'_n|\le4nR^{2(n-1)}f_n\), \(|\Delta'_{ns}|\le2nR^{2(n-1)}\). Indeed \(0<C<1/2\), \(|C'|<1\), \(q_n'=(n-1)q_n/\lambda\), and the two positive differences in the exponent have derivatives between zero and \((n-1)q_n/\lambda\). Putting \(w=(T+1)R^{2T}<2\cdot10^8\) gives a derivative variation bound \(Z=4wF+2wHM'\) before terms coupling to \(u'_s\). Consequently all derivatives are bounded by \((M_1+Z)/(1-H)\); uniform absolute convergence of the differentiated increments identifies the limit with \(U'\). Its error is at most \(Z+H(M_1+Z)/(1-H)\). Both the real value and derivative tail errors at 96 are below \(10^{-85}\).

## Continuous cover and four isolations

Use 38 contiguous cells of width \(w_0=1/5000\) on \([L,R]\), with 41 equally spaced exact rational nodes per cell. At the nodes `certified_prefix.c` evaluates \(u_{96}\) with MPFI's outward binary intervals and exports directed integer endpoints scaled by \(10^{70}\). All subsequent polynomial operations use exact fractions. The polynomial \(P\) of degree at most 40 interpolates the exact finite node values.

For any real center in \([L,R]\), use radius \(r_0=.006\). On that disk \(|z|<1.1\), \(|\arg z|<.0057\), \(|\arg(z-1)|<.097\), \(|\arg(1+z)|<.006\), \(|\arg C|<.018\). For \(A_j(z)=1+\cdots+z^{j-1}\), the convex cone estimate gives \(|\arg A_j|\le(j-1).0057\) for \(j\le192\). The factorizations
\[
 S_t=C(z)(z-1)A_{2(t-1)},\qquad
 \Delta_{ts}=C(z)z^{2s-1}(z-1)^2 A_{t-s}A_{t-s-1}
\]
hold for \(t\ge2\) and \(s\le t-2\), respectively. On these disks the argument of each exponent in absolute value is less than \(.018+2(.097)+192(.0057)<\pi/2\); \(S_1=0\). Thus \(|e^{-S_t}|,|e^{-\Delta_{ts}}|\le1\). Since \(1.1^{97}<10^5\), induction gives \(|u_t|\le 10^5 2^{t-1}<10^{34}\) up to 96.

For any cell of width \(w\le w_0\) and center \(c\), put \(\omega(z)=\prod_{j=0}^{40}(z-z_j)\). The contour interpolation formula on \(|z-c|=r_0\) gives, uniformly on \(|z-c|\le w\),
\[
 |u_{96}-P|\le E=10^{34}\frac{r_0}{r_0-w}
       \left(\frac{3w/2}{r_0-w/2}\right)^{41}.
\]
This follows by integrating \(u_{96}(\zeta)\omega(z)/[(\zeta-z)\omega(\zeta)]\). In particular for real \(|x-c|\le w/2\) the derivative error is at most \(2E/w\) by Cauchy. The polynomial in the coordinate \(x=(\lambda-c+w/2)/w\) is formed in the Newton basis \(\binom{40x}{j}\), with forward-difference coefficients. If its power coefficients are \(p_j\), the Bernstein coefficients are \(b_i=\sum_{j\le i}p_j\binom{i}{j}/\binom{40}{j}\). The convex hulls of these coefficients and \(40(b_{i+1}-b_i)/w\) enclose the polynomial and its physical parameter derivative, respectively. Add the preceding two interpolation bounds and the infinite tails. This proves the reported containment throughout every closed cell, including between nodes.

The checker verifies either the sign of \(U\) or strict monotonicity together with endpoint signs on each cell. The entire list is in `band10_cover.log`. Exactly four cells have opposing endpoint signs. In these cells the direction and the actual signed comparison at the unique zero are as follows. Displayed trace bounds have been expanded outward.

| Exact outer cell | sign of derivative | \(m\) | Enclosure for \(X_m\) | Bound for \(R_m\) |
|---|---:|---:|---:|---:|
| [1.0692,1.0694] | + | 70 | \((7.154,7.156)10^{-6}\) | \(<5.85\,10^{-12}\) |
| [1.0706,1.0708] | − | 69 | \((-9.445,-9.443)10^{-6}\) | \(<1.81\,10^{-13}\) |
| [1.0724,1.0726] | + | 67 | \((1.249,1.250)10^{-5}\) | \(<3.53\,10^{-13}\) |
| [1.0742,1.0744] | − | 65 | \((-1.657,-1.655)10^{-5}\) | \(<6.87\,10^{-13}\) |

For each cell the exact inner box is \([p,p+1]/10^{160}\), in the notation of the four successive integers in `band10_locators.txt`. Each endpoint sign is evaluated independently with \(T=110\) and \(10^{190}\)-scale enclosures. The validated signs follow the derivative direction. The locators are inputs to the proof and have no assumed accuracy.

## Enclosing the second trace on the actual zeros

Take \(\delta_m=C(\lambda-1)(\lambda^2-1)q_m^2\), \(X_m=V_m-e^{-\delta_m}V_{m-1}\). The signed tail inequality in `../../theory/A3_near_one_signed_separation.md` §2 gives, on \(U=0\),
\[
 |V_\infty-X_m|\le F_{m+1}
 +10(m+2)e^{-2h\delta_m}e^{-\delta_m}
     \frac{\max_{s\le m}|V_s|+F_{m+1}}{1-\kappa_{m+1}},
 \qquad h=\log\lambda .
\]
We implement it directly on the whole inner interval before restricting to the actual root. For endpoints \(l,r\), let \(c_b=(2/5)(1+l^2)/(1+l)\),
\(A=c_b(1-1/l)(1-1/l^2)l^{2(m-1)}\), \(d=2^{-A(l^2-1)}\). Then
\[
 \max(\kappa_m,\eta)\le
 K=2^{-A}\left[\frac{2m^2}{1-d}+\frac{4}{(1-d)^3}\right].
\]
Indeed \(\kappa_m\le\sum_{j\ge0}(m+j)^2 e^{-\gamma q_{m+j}^2}\), \(\gamma=C(1-1/\lambda)(1-1/\lambda^2)\), and the leading long-jump exponent equals \(\gamma q_n^2\). The geometric bound follows by \((m+j)^2\le2m^2+2j^2\). Positive quantities in this exponent increase with \(\lambda\). Put \(B=l^{2m}/5\). The established source estimate \(F_{m+1}\le F_m\le 8r^{m+2}2^{-B}\) holds after checking \(r2^{-B(l^2-1)}<1/2\). The implementation bounds \(2^{-x}\) by \(2^{-\min(4000,\lfloor x\rfloor)}\), and uses \(h\ge(l-1)/l>.06\). All four inner boxes give \(K<1/4\), \(e^{-2h\delta_m}\le1/2\), and \(\max_{s\le m}|V_s|<6/5\). The last maximum, the two adjacent actual \(V\) slots and \(X_m\) are outward computed from the original finite recursion. \(\delta_m/\log 2\) is bounded below by \(c_b(l-1)(l^2-1)l^{2(m-1)}\). These bounds give the table. Thus \(|X_m|>R_m\) on all four candidate boxes. This proves noncancellation on the actual primary-zero set.

## Ties and independent re-evaluation of old local boxes

For \(D=10^{40}\), let \(p_{10}=10682971889208412763694295883238782820936\) and \(p_9=10757660660868371580595995241652758206925\). Direct integer inequalities in `poly_box` give \(p_j^{j+1}<(p_j+D)D^j\) and \((p_j+1)^{j+1}>(p_j+1+D)D^j\). Strict monotonicity of the polynomial on \(\lambda>1\) puts each \(\mu_j\) strictly inside its stated grid cell. The whole tenth band lies in the certified cover. Its lower tie is inside the initial strictly negative cell; its upper endpoint belongs to band 9. There is no matched relative tail on either transition by the nonzero primary trace, so the alternating absolute-error condition at matched ties does not arise here.

Independent fixed-grid arithmetic in `audit_J_grid.py` encloses \(u_{96}\) on the entire old \(J\) inside both archived integer endpoints, with \(\max_{t\le96}|u_t|<2\). Grouping outward rounding gives a slightly narrower pair, by respectively 13600015953993 and 13600015953989 units of \(10^{-65}\). Using the old \(b=450\), the row sum and forcing tails give \(|U-u_{96}|<10^{-125}\). A separate MPFI evaluation also gives the claimed strict interval \((-1.767,-1.766)10^{-10}\). For the independent certificate on the old \(I=15/14\pm1/25000\), apply the preceding contour and Bernstein bounds directly to its 41 nodes. The result gives \(-5.083\,10^{-10}<U<-4.683\,10^{-10}\) throughout \(I\), inside the archived bounds.

## Reproduction and scope

Run these from this directory on a system with the GMP headers, MPFR/MPFI runtimes, C compiler, and Python standard library.

```sh
python3 -B audit_J_grid.py
python3 -B certify.py all
python3 -B certify_traces.py
```

The decimal output in the logs is for reading. All sign decisions use enclosing integers or exact fractions. The initial accepted \(k=1\) common-success point \(1.743<\lambda_*<1.744\) is retained. The new continuous exclusion advances the lower endpoint of the resolved bands to \(\mu_{10}\). The infinite set of bands \(k\ge11\) still requires a uniform argument or a complete equivalent classification. The finite certificate supplies no positive lower bound on their true two-trace separation.
