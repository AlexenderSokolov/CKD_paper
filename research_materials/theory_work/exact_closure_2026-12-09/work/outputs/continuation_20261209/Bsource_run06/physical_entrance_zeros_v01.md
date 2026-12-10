# A legal physical entrance with positive zeros accumulating at zero

Author: `/root/source06`. Author counterexample v01, pending two distinct nonauthor reviews. The counterexample targets the optional universal finite-power entrance lower bound stated in the checkpoint-five source audit. It does **not** assert convergence of a prescribed source path and does not close B3.3-paths, B3.4 or B3.6. All objects are an original scalar conservative AR(2), one fixed actual SPD metric, one fixed adjacent initial pair, and the true physical labels.

## 1. Exact statement and consequence for the remaining route

There exist a fixed irrational Liouville frequency alpha/(2pi) in (1/12,1/8), a fixed phase theta, and a fixed actual SPD 2 by 2 metric G such that the scalar physical AR(2)

    x_t=cos(theta+(t-1)alpha),
    x_(t+1)=2 cos(alpha) x_t-x_(t-1),
    z_t=(x_t,x_(t-1)),       y_t=x_(t+1)                     (1)

has the following property. Its actual normalized infinite-future source entrance R(theta,x), with the original Gaussian gauge and first physical mark, has a sequence of positive zeros x'_n decreasing to zero.

Consequently no finite m>=0 and c>0 can satisfy

    |R(theta,x)|>=c x^m for every sufficiently small x>0.    (2)

This is a counterexample to (2) in the actual physical model, stronger than the observation that sectorial analyticity alone cannot prove it. It uses one final fixed system and one final fixed initial phase; periodic systems appear only as finite-dimensional approximants in an existence construction. The actual source dynamics, labels and metric are never changed along the final zero sequence.

The final orbit has a connected infinite closure and a nonisometric actual metric. Its true Gaussian Haar Perron mean is zero. The entrance is real analytic for positive x and is not identically zero; it alternates signs along another sequence tending to zero. Thus the failure of (2) here is caused by infinitely many endpoint-accumulating real zeros. We neither need nor claim that this entrance is infinitely flat in absolute value.

The coefficient identity for the original residual remains

    (-1)^L r_src,T^(L)
       =exp(u(v_T)/2)[x^L] B_(T-1)(x)/(1+x).                (3)

A zero of the infinite-future entrance at a chosen activity is not a zero of that finite coefficient. In particular this construction does not give a successful logarithmic or power source schedule. A direct physical path proof may still use a displaced saddle, a lower covariance mode, or another argument; (2) is unavailable as a universal prerequisite.

## 2. A physical family with one common elliptic kernel

For a frequency alpha in the compact interval [pi/6,pi/4], put

    J_alpha = [[1,0],[cos alpha,sin alpha]],
    H=diag(2,1),
    G_(alpha,g)=g J_alpha^(-T) H J_alpha^(-1),     g>0.       (4)

For v denoting the current scalar phase,

    z_alpha(v)=J_alpha (cos v,sin v)^T,
    z_alpha(v)^T G_(alpha,g) z_alpha(v)=g U(v),
    U(v)=2 cos^2 v+sin^2 v=1+cos^2 v.                       (5)

The metric is strictly positive definite. The factor sqrt(g) H^(1/2) J_alpha^(-1) has Gram matrix G_(alpha,g), so it gives precisely the same actual inner products and Gaussian kernel as the symmetric positive square root of G. It is only a convenient exact factorization, with no change of kernel or target. The actual Gaussian kernel is

    k_g(d,v)=exp[-g/2 {2(cos d-cos v)^2+(sin d-sin v)^2}],    (6)

independent of alpha. The true physical first mark is

    h_(alpha,g)(v)=exp[-g U(v)/2] cos(v+alpha).               (7)

The companion C_alpha=[[2 cos alpha,-1],[1,0]] satisfies C_alpha J_alpha=J_alpha R_alpha, with R_alpha the ordinary real rotation. Thus J_alpha^(-T)J_alpha^(-1) is a conserving SPD witness. The actual metric in (4) is nonisometric because R_alpha^T H R_alpha!=H on the stated interval. Equivalently, the actual norm gU(v) is nonconstant on an irrational orbit. The final metric will be (4) evaluated once at the final fixed alpha and g.

For any alpha, phase v and positive activity x, define R_(alpha,g)(v,x) by the normalized positive transfer using (6) and the actual mark (7). The arithmetic-free contraction input in Section 1 of `Bsource_completion/generic_phase_all_powers_v01.md` makes this limit uniform in terminal query and supplies an exponentially small finite-future error. On every compact positive-x set it is therefore jointly continuous in alpha, v and g: each finite product is continuous, and the uniform convergence constants can be chosen from the common compact kernel lower bound and bounded mark. In x it is real analytic on (0,infinity). Only small fixed positive x will be used below.

## 3. A finite odd orbit has a nontrivial, sign-switching Perron mean

Take alpha=2pi p/q in (pi/6,pi/4), with q an odd prime and 1<=p<q. Its phase orbit from v is the q-point grid

    X_(q,v)={v+2pi j/q: 0<=j<q},

with uniform probability m_(q,v). The chronological order depends on p, but the Haar/Perron mean used here does not. Let d_(q,v,g)>0 and phi_(q,v,g)>0 be the top eigenvalue and positive eigenfunction of the symmetric integral matrix K_g on that grid, normalized by its grid mean being one. Define

    M_(p,q)(v,g)=integral_(X_(q,v))
           phi_(q,v,g)(t) exp[-gU(t)/2] cos(t+alpha)
                                             dm_(q,v)(t).  (8)

Three exact facts will be used.

**(a) Small positive activity.** For each fixed p,q,v,g,

    R_(alpha,g)(v,x) -> M_(p,q)(v,g) as x decreases to zero.  (9)

For a self-contained proof in this finite case, let lambda_j(x) be the normalized entrance probability beginning at grid point j. The first-step identity says that lambda_j f-lambda_(j+1) f=O(x)||f|| for every grid test. Compactness of the finite probability simplex makes all subsequential limits one common probability mu. Divide that same identity by x and average over the q grid points. With D_j(x)=lambda_(j+1)(x)k_g(.,j), the exact balance is integral D_j(f_j-lambda_j f) dm=0. Its limit gives mu K=d mu, where d=mu K1>0. Symmetry makes mu a strictly positive density eigenvector; testing against the positive top eigenvector identifies d with its top eigenvalue. Simplicity of the positive eigenvector identifies mu=phi_(q,v,g)m_(q,v). This is the unique subsequential limit and proves (9). No rate or small divisor is involved.

**(b) Antiperiodicity in the initial phase.** Since q is odd,

    M_(p,q)(v+pi/q,g)=-M_(p,q)(v,g).                         (10)

Indeed the shifted grid is the negative of the original grid, up to a permutation: pi/q equals pi minus ((q-1)/2)(2pi/q). The kernel (6) is invariant under negating both points, while (7) changes sign. The normalized positive eigenvector follows the same permutation by uniqueness. The function also has period 2pi/q and is real analytic in v.

**(c) Nontriviality for all but a discrete set of g.** Write n=(q-1)/2. Then, as g tends to zero,

    M_(p,q)(v,g)
      = [(-1)^n g^n/(n! 4^n)] cos(qv+alpha)+O_q(g^(n+1)).   (11)

The remainder here is a local finite-q analytic remainder; no uniform-in-q bound is claimed or needed.

Here are the details of (11). At g=0 the finite kernel is the rank-one averaging matrix and its top eigenvalue is simple. The normalized Perron eigenfunction and eigenvalue therefore have convergent Taylor expansions near zero. The same is true for the continuous-circle operator, by solving the centered part of its eigenfunction equation near the simple rank-one eigenvalue. The Taylor coefficient of order j of either extended eigenfunction has trigonometric degree at most 2j in its query variable. To verify this inductively, expand exp(-gQ(d,v)) with Q={U(d)+U(v)-2[2cos d cos v+sin d sin v]}/2. Its order-l coefficient has degree at most 2l in either variable. Multiply it by an eigenfunction coefficient of order j-l and integrate in the source variable; the source degree is at most 2j and the resulting query degree is at most 2j. The scalar eigenvalue and normalization equations do not increase degree.

For j<=n, 2j<=q-1. The q-point grid integrates every trigonometric polynomial of degree below q exactly as circle Haar measure, regardless of v. The finite-grid and continuous-circle normalized coefficient recursions consequently agree through order n. In the continuous problem the eigenfunction, and its product with exp(-gU/2), are invariant under t->t+pi. Their product with cos(t+alpha) has zero circle mean.

For the highest harmonics one can avoid calculating any of the lower coefficients. Let F_g(t)=phi_g(t)exp(-gU(t)/2), using either normalized Perron problem. Its exact eigenfunction equation is

    F_g(t)=d_g^(-1) exp(-gU(t))
       integral exp(g[2cos t cos s+sin t sin s]) F_g(s) dm(s).

At order j, the factor following exp(-gU(t)) has query degree at most j. Therefore the harmonics of degree 2j in the order-j coefficient of F_g come only from (-U(t))^j/j!. Since U(t)=3/2+(exp(2it)+exp(-2it))/4, its +2j coefficient is (-1)^j/(j!4^j), and the -2j coefficient is its real conjugate.

For j<n, multiplying by cos(t+alpha) still has degree less than q, so the grid mean is its zero circle mean. At j=n, only the harmonics +q and -q can survive the grid averaging. Their coefficients are respectively (-1)^n exp(i alpha)/(2n!4^n) and its conjugate. Averaging at the shifted grid yields (11).

In particular, at v=0 the leading coefficient is nonzero because cos alpha>0 on the chosen frequency interval. The finite positive matrix has a simple Perron eigenvalue for every real g>0, so M_(p,q)(0,g) is real analytic on the connected interval (0,infinity) and is not identically zero there. Its real zeros form a discrete set.

## 4. Fix the actual metric scale before constructing the frequency and phase

There are countably many pairs (p,q) with q an odd prime and p/q in (1/12,1/8). By (c), the union of the zero sets

    {g>0: M_(p,q)(0,g)=0}

over these pairs is countable. Fix once a number

    g_* in (1/100,1/50)

outside this union. This is a single positive metric scale, held fixed from now on. Then for every such pair the analytic function v->M_(p,q)(v,g_*) is nontrivial, and (10) makes both signs occur in every phase interval of length greater than 2pi/q.

This selection need not be interpreted as an unspecified frequency-dependent parameter. One exact recursive specification is available: enumerate the pairs (p,q), start with a closed rational interval strictly inside (1/100,1/50), and at step j choose a nondegenerate closed rational subinterval of its interior, of length less than 2^(-j), on which the first j functions M_(p,q)(0,g) are all nonzero. Choose the first such interval in a fixed enumeration of rational intervals. A finite union of discrete zero sets leaves an open dense set, so the choice exists. The unique point in the nested intervals is g_* and avoids every listed zero set. Only finite positive matrices are involved in each nonzero condition. This construction fixes g_* before all subsequent choices.

## 5. One Liouville frequency and one fixed initial phase

Write tau=alpha/(2pi). Fix initial closed intervals J_1 strictly inside (1/12,1/8) for tau and I_1 for the real phase v, each with nonempty interior. Enumerate the rational numbers in J_1. We construct nested nondegenerate closed intervals J_n,I_n, increasing odd primes q_n, rationals tau_n=p_n/q_n in the interior of J_n, and activities x_n>0 as follows.

Suppose J_n,I_n have been chosen. Choose an odd prime q_n larger than all previous denominators and sufficiently large that 2pi/q_n is smaller than the length of the interior of I_n, and that some p_n/q_n lies in the interior of J_n. Primes are unbounded, and any interval contains a grid point once its grid spacing is sufficiently small. Because p_n is strictly between 0 and q_n, this fraction is reduced. Put alpha_n=2pi p_n/q_n.

The antiperiodicity and nontriviality in Section 4 supply a point v_n in the interior of I_n with

    sign M_(p_n,q_n)(v_n,g_*)=(-1)^n.

By (9), choose

    0<x_n<min(2^(-n),x_(n-1)/4)

(omit the previous-activity restriction at n=1) sufficiently small that R_(alpha_n,g_*)(v_n,x_n) has that same nonzero sign. Joint continuity at this **positive** x_n supplies an open rectangle about (tau_n,v_n) on which the sign remains (-1)^n. It can be made to lie inside the interiors of J_n and I_n.

Choose nondegenerate closed intervals J_(n+1),I_(n+1) within that rectangle, with lengths less than 2^(-n), and also impose

    J_(n+1) is contained in (tau_n-q_n^(-n),tau_n+q_n^(-n));
    J_(n+1) contains neither tau_n nor the first n enumerated rationals.

These conditions leave a nonempty open frequency interval: they remove only finitely many points from a positive-radius neighborhood. The phase interval is independently chosen inside the sign-preserving rectangle. Thus every stage exists.

Let tau_* and theta_* be the unique points in the two nested interval chains, and put alpha_*=2pi tau_*. Avoidance of the enumerated rationals makes tau_* irrational. For every n,

    0<|tau_*-p_n/q_n|<q_n^(-n).

The increasing denominators and unbounded exponents make tau_* Liouville. At the same time the closed-rectangle choices give, for the one fixed final phase and frequency,

    sign R_(alpha_*,g_*)(theta_*,x_n)=(-1)^n.                 (12)

The activities decrease to zero. Continuity in positive x and (12) yield a zero x'_n in (x_(n+1),x_n) for every n. Those disjoint intervals give a sequence of positive zeros decreasing to zero.

Finally freeze exactly

    A_1=2 cos alpha_*,  A_2=-1,
    z_1=(cos theta_*,cos(theta_*-alpha_*)),
    actual G=G_(alpha_*,g_*) from (4).                       (13)

This is the single system claimed in Section 1. All constants and infinitely many zeros belong to (13). The rational frequencies and temporary phases used to define (13) are not substituted into its observed slots or its source depth recursion.

Because its irrational closure is the full circle, simultaneous half-turn is an actual symmetry of the Gaussian kernel. The unique positive circle Perron function is pi-periodic and the true mark (7) is pi-antiperiodic. Its actual physical Perron mean is therefore zero. The actual metric remains nonisometric by Section 2. These are precisely the infinite nonisometric, zero-mean conditions in which the proposed universal entrance lower bound was missing.

## 6. Scope of the counterexample and required next physical step

Equation (12) and the intervening exact zeros disprove the universal assertion (2). They also disprove an extension that assigns every specified phase a finite nonzero real leading Taylor power at x=0. They do not disprove the already accepted isometric finite-character result or the arbitrary-metric finite-orbit result: (13) is in neither domain.

No theorem about a prescribed source path follows merely by choosing its positive saddle close to one x'_n. The finite signed coefficient includes variation of the entrance across its Gaussian saddle window, nonprincipal arcs, and finite-transfer corrections. Some derivative, a nearby activity, or a different positive covariance mode may still force a physical bad subsequence. Treating an entrance zero as a successful original residual would repeat the forbidden replacement of the physical target by an auxiliary amplitude.

The new nonzero-Perron-mean theorem in `perron_mean_arithmetic_free_v01.md` settles a separate original physical path domain. The present construction establishes that completing the remaining zero-mean class requires an argument that permits infinitely many small positive entrance zeros, or a genuine counterexample directly to the physical path statement. No parent acceptance is requested from this route obstruction alone.

## 7. Dependency hashes and review boundary

All paths are relative to `research_materials/theory_work/exact_closure_2026-12-09/`.

| Dependency | SHA-256 | Use |
|---|---|---|
| `work/plan/04_QUESTION_REGISTER.json` | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` | Frozen source path and physical-depth contracts |
| `work/tasks/B_DEPTH_ALL_REMAINING.md` | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` | Actual system, metric, labels and algorithm |
| `work/outputs/continuation_20261209/integration/REMAINING_CONTRACT_AUDIT_v03.md` | `7bd39e6013c822804621c3ebe93a383bc58c3fce6758f98aadef2c96d3f4d010` | Optional finite-power entrance route being tested |
| `work/outputs/continuation_20261209/Bsource_completion/generic_phase_all_powers_v01.md` | `21e198a52e09bf7607e2e1e8caefbdbd9f18e0175d14241ac287f728c8285fd1` | Section 1 only: true normalized transfer, positive-activity continuity, first-step identity |
| `work/outputs/continuation_20261209/Bsource_completion/all_powers_weak_metric_v01.md` | `b889233f5a9b6eb3fb9a0065878a9ce582573dcf4731c31d8066746222c075df` | Exact finite physical subset/coefficient identity |

The accompanying check script verifies the finite companion/metric identities and the leading Fourier coefficient for its explicitly listed finite orders. It does not certify the infinite nested construction or any physical path asymptotic. Those arguments require two distinct nonauthor reviews of this exact version. No old proof, receipt, contract or ledger is altered.
