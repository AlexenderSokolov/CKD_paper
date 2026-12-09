# A3.4. The unique successful expanding source parameter

**Frozen original question A3.4** · SHA-256 `a9ca7293f60cf9ba1bac5a67a7188e75d2ae9fb68311e4875fe1dea3f51818f0`. Full-domain assembly author **/root/review_aexp_high**. The immutable companion `FULL_FREEZE.json` identifies each cited proof, certificate, source and review by its work-relative path and SHA-256. This document assembles the original expanding-branch theorem for the two full-sequence errors.

## Theorem

For each fixed real \(\lambda>1\), take the genuine scalar AR(2) with \(A_1=1+\lambda,\ A_2=-\lambda,\ Z_1=(\lambda,1)\) and \(G=(2\log2/5)I_2\). Use the exponential Fock kernel with this \(G\), physical target \(W_g=BG^{-1/2}\pi_1\), \(B=(1+\lambda,-\lambda)\), zero initialization, prediction before label revelation, and one unit-gain update at each slot of the single trajectory. Write \(y_t=BZ_t\) and let \(r_t\) be the prediction residual in original units.

There is exactly one expanding parameter at which either physical error tends to zero:
\[
 \boxed{\{\lambda>1:\ |r_t|\longrightarrow0\}
       =\{\lambda>1:\ |r_t|/y_t\longrightarrow0\}
       =\{\lambda_\star\}.}
\]
Both limits are along all integer slots for their fixed system. The number \(\lambda_\star\) is the unique root **in the first lag band** of the coefficient defined constructively below. It is simple and satisfies
\[
                 1743/1000<\lambda_\star<1744/1000 .
\]
At every other fixed \(\lambda>1\) both error magnitudes are unbounded. On some ranges the proof gives divergence along the whole sequence; unboundedness suffices on the remaining ranges. Other bands have zeros of the same primary coefficient, all of which fail the physical success test.

## Exact coefficient and a certified tail

The actual states are \(Z_t=q_t(\lambda,1)\), \(q_t=\lambda^{t-1}\), so \(y_t=\lambda^2q_t>0\). With \(a=(2\log2/5)(1+\lambda^2)\), the causal, physical row is
\[
 r_t=y_t-\sum_{s<t}e^{a(q_tq_s-q_s^2)}r_s,\qquad r_1=\lambda^2 .
\]
To specify the exceptional parameter directly from \(\lambda\), set \(C=a/(1+\lambda)\), \(S_t=C(q_t^2-1)\), \(f_t=y_t e^{-S_t}\). Compute \(u_1=\lambda^2\) and the finite increments
\[
 d_t=(-1)^{t-1} f_t+
 \sum_{s=1}^{t-2}(-1)^{t-s+1}e^{-C(q_t-q_s)(q_t-\lambda q_s)}u_s,
 \qquad u_t=u_{t-1}+d_t,\quad t\ge2.
\]
Use the convergent series \(U(\lambda)=\lambda^2+\sum_{t\ge2}d_t\). The factorization of the exponent and the vanishing long-jump cost at \(s=t-1\) give the exact equality \(u_t=(-1)^{t-1}e^{-S_t}r_t\).

Here is an explicit error bound for the finite computation. Put \(H_2=0\), \(H_t=(t-2)e^{-a\lambda(\lambda-1)^2q_{t-2}^2}\) for \(t\ge3\). Each long jump costs at least the exponent in \(H_t\). Thus \(|d_t|\le f_t+H_t\max_{s<t}|u_s|\). For \(T\ge3\), enlarge \(T\) until both consecutive ratios from index \(T+1\) on are at most \(1/2\) and \(H=2H_{T+1}<1\). A single check at \(T+1\) suffices for each ratio: the source ratio is \(\lambda e^{-a(\lambda-1)q_t^2}\); the row-sum ratio is \(\frac{t-1}{t-2}e^{-a\lambda(\lambda-1)^2(\lambda^2-1)q_{t-2}^2}\). Both decrease to zero. Put \(F=2f_{T+1}\) and \(M_T=\max_{s\le T}|u_s|\). Summing the increment bound through each finite prefix yields
\[
              |U-u_T|\le F+H\frac{M_T+F}{1-H}.
\]
Indeed all later prefix maxima are at most \((M_T+F)/(1-H)\); summable increments then identify the limit. This gives arbitrarily accurate, outward-certifiable approximations from the stated physical parameters. If \(U\ne0\), then \(|r_t|\sim|U|e^{S_t}\), and \(e^{S_t}/y_t\to\infty\).

## Why the isolated root succeeds

Let \(\mu_j>1\) be the unique root of \(\lambda^{j+1}=\lambda+1\). These strictly decrease to 1. The lag index \(k\) is selected by \(\lambda^k<1+\lambda\le\lambda^{k+1}\); \(\mu_k\) is its lower tie, and \(\mu_1=(1+\sqrt5)/2\). The growth proof §§1–4 constructs a bounded relative tail, for fixed early physical slots, by solving the strictly contractive reversed physical equations. After fixing those early slots, exactly \(k\) adjacent physical matching equations remain. Boundedness of the actual relative residual holds exactly when all of them are satisfied. A matched tail on a strict band has absolute residual tending to zero. At a matched tie the possible alternating original-unit limit additionally has to vanish for absolute success (growth proof (5)–(7)).

For the strict first band there is just one matching coordinate. Increasing the cutoff so the sum of the long-jump row bounds is \(\le1/4\), the normalized difference between the actual solution and the bounded candidate obeys the homogeneous increment bound with one free slot \(v_m\). Its supremum is \(\le4|v_m|/3\) and its limiting value differs from \(v_m\) by at most \(|v_m|/3\). The bounded relative candidate itself has normalized limit zero. Thus \(U=0\) if and only if the one physical matching equation holds. This proves both success implications at a zero on \(\lambda>\mu_1\).

Root-isolation §§1–2 certify \(U'>199/100\) throughout \([17/10,9/5]\) and opposite signs at \(1743/1000,1744/1000\). The endpoint signs use row six with error \(<1/1000\); the derivative uses a uniform derivative tail \(<1/100\). On \([8/5,17/10]\), \(U<0\); on \([9/5,199/100]\), \(U>0\). On \([199/100,\infty)\), the explicit maximal-chain estimate gives \(U/\lambda^2>161/1025\). These facts give the unique simple first-band root and prove divergence at every other parameter there, including the tie \(\mu_1\). In particular its success is established in original units, as well as relative to the growing label.

There is a different exceptional *finite slot*. Direct substitution gives \(r_2=\lambda^2[\lambda-e^{a(\lambda-1)}]\). Its unique expanding zero is in \((709/500,71/50)\) by opposite monotonicity of \(a(\lambda)\) and \(\log\lambda/(\lambda-1)\) and certified endpoint signs. On this entire closed bracket \(U>69/1000\). Both errors at this parameter therefore tend to infinity.

## Coverage below the first band

All decimals in the coverage table are rational endpoints except for the explicitly written exponential. Each row applies to every fixed parameter in the indicated range.

| Range | Decisive physical comparison | Frozen proof and section |
|---|---|---|
| \([\mu_6,\mu_1)\), bands 2–6 | Outside the 15 isolated primary-root boxes \(U\ne0\). In each box the finite physical prefix violates a necessary coordinate of any bounded relative tail. The five lower ties have \(U\)-signs \( -,+,-,-,+\) in order \(\mu_2,\ldots,\mu_6\). The upper sliver \([8/5,\mu_1)\) has \(U<0\). | `A3_expanding_higher_lag_roots.md`, sections on the finite-prefix sign, the long-jump bound, the maximal-chain coefficient and the ties; `A3_expanding_root_isolation.md` §2 for the sliver. |
| \([\mu_7,\mu_6)\), band 7 | The continuous sign/derivative cover isolates four primary roots. The first two physical matching differences are nonzero on each closed root box. \(U(\mu_7)>0\). | `A3_expanding_near_one.md`, section “\(k=7\) 段的有理排除”. |
| \([\mu_8,\mu_7)\), band 8 | Four primary roots isolated; both physical matching differences separate on every root box. The left tie belongs to the strictly positive primary interval. | `A3_expanding_k_ge_8.md` §6. |
| \([\mu_9,\mu_8)\), band 9 | Eleven continuous cells isolate five primary roots. There the conditional secondary coefficient has signs \(+,-,+,-,+\) in increasing parameter order. \(U(\mu_9)<0\); both physical errors tend to infinity throughout this band. | `A3_expanding_two_scale_separation.md` §5, with the full 11-cell segmented recomputation. |
| \([1.0682,1.0758]\) | Four primary roots; the conditional secondary signs are \(+,-,+,-\). Both physical errors tend to infinity at every parameter. The strictly negative first cell contains \(\mu_{10}\). | `Aexp/theorem_band10.md`, continuous cover, signed-root tests and tie brackets. |
| \([1.0527,1.0682]\) | The three continuous rational blocks isolate 14 further primary roots, each with strictly nonzero conditional secondary coefficient. Both errors tend to infinity throughout. Together with the preceding row this covers all of bands 11–13 and their ties. | `Aexp/theorem_bands11_13.md`, continuous certificates and signed tests. |
| \([1.012,1.0527]\) | Bounded relative error on a single fixed system would force \(|r_i|e^{-a q_i^2/2}<3\cdot10^{-42}\) on **every** eligible slot \(h q_i^2\ge36,\ h=\log\lambda\). A continuous certificate supplies an actual eligible slot with mass above \(2.00\cdot10^{-37}\) at every parameter. Both magnitudes are unbounded. | `Abridge/compact_v1.md`, (1)–(3), full 83-cell angular cover and physical conclusion. |
| \(1<\lambda\le e^{.012}\) | Bounded relative error would imply a Gaussian bound for the actual infinite tail, hence an exact weighted mesh identity. A certified zero of the half-Gaussian transform would then give modulus \(<.63\) for the physical source pairing, whereas the same pairing has modulus \(>.74\). Both magnitudes are unbounded. | `Abridge/theorem_v1.md`, (1)–(4) and the source moment. |

The secondary tests in bands 9–13 are conditional on the actual equality \(U=0\). They use \(V_t=e^{C\lambda(\lambda-1)(q_t^2-1)}u_t\) and a certified nonzero limit \(V_\infty\). In those bands \(C(1+\lambda-\lambda^2)>0\), so \(|r_t|\sim |V_\infty|e^{C(1+\lambda-\lambda^2)(q_t^2-1)}\) dominates the original label. The compact and near-one proofs work directly from a necessary consequence of bounded relative error and therefore apply at simultaneous trace cancellations as well as at ties.

To check the seams, the symbolic bands share consecutive endpoints with each lower tie assigned to its own band. Exact polynomial endpoint tests give \(1.075766066086<\mu_9<1.075766066088<1.0758\) and \(1.0682<\mu_{10}<1.0683\). Thus the enlarged tenth-band cover joins the ninth, and covers the top slice of band 11 above \(1.0682\). The two rational joins \(1.0682,\;1.0527\) are included on both sides. Finally \(1.012=1+.012<e^{.012}\). Since \(\mu_j\downarrow1\), these closed joins and the half-open symbolic bands cover every \(\lambda>1\). No tie passes relative matching, so none requires evaluation of an alternating constant on a matched physical trajectory. Since the labels exceed one, unbounded relative errors give unbounded absolute errors on the same subsequence.

## Evidence and scope of this assembly

The frozen model and the physical row come from `A3.md`, its A3.1 reduction, and `A3_growth.md` §§1–4. The explicit primary tail and its large-\(\lambda\) lower bound are in `A3_expanding_raw.md`. The signed conditional remainder for the compact upper bands uses `A3_near_one_signed_separation.md` §§2–3. The interval proofs and their applicable sections are named in the table. The manifest binds the original contract, the exact proof versions and scope of each lemma, the arithmetic engines, interval outputs, and the corresponding local-review records. A new replay of the embedded first-band certificate is in `FULL_K1_REPLAY.log`.

Historical local equation reviews of bands 2–6, 7 and 8 include independent computations. The archive supplies one such standalone historical audit for each of these three results. For band 8 its coverage is §6. For band 9 the original two review records and the additional eleven-cell replay are linked separately. The two current full-contract nonauthor reviews are separate records, to be bound by the integrating controller. Earlier authors’ status headers are preserved as historical records of the state at their respective dates.

The theorem classifies the expanding eigentrajectories specified at its start. It uses the two physical prediction errors and the exact source dynamics throughout. The decay and constant branches have their own A3 contracts.
