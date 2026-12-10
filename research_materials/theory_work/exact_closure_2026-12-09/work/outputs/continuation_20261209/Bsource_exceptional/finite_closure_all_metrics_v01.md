# Every late terminal on a finite orbit, with an arbitrary actual metric

Author: `/root@ckd-20261210-checkpoint05`. Frozen author corollary v01, pending two distinct nonauthor reviews. Parents B3.3-paths, B3.4, B3.6 remain PARTIAL. This extracts a stronger all-slot conclusion from the accepted periodic cycle proof; its finite-period hypotheses and exact physical data are retained.

## 1. Statement and precise increment

Fix one original real conservative AR(2), its genuine adjacent initial state, a nonzero finite state orbit of period p, and any fixed actual SPD metric G. The actual G need not preserve the dynamics. Use the original source algorithm, zero initial predictions, unit gain, and only T-1 revealed labels. Assume the true vector physical output is not identically zero.

For every integer schedule with

    L=L_T -> infinity,    L/T -> 0,    L/log T -> infinity,

one has at every sufficiently late terminal, with the same fixed system,

    log ||r_src,T^(L_T)|| / [L_T log(T/L_T)] -> 1.              (1)

Thus all prescribed sublinear powers c T^beta, c>0 and 0<beta<1, diverge at every late slot, for every actual metric and every prescribed finite-orbit phase. No assumption that a signed entrance at the Perron point is nonzero is imposed.

The earlier accepted `Bsource_general/periodic_signed_paths_v01.md` proves failure in every late dyadic window, including every positive logarithmic slope. Its finite filter avoids a restriction on small logarithmic slopes. The present statement instead retains the original unfiltered terminal row and uses L/log T -> infinity to suppress the complementary spectrum relative to any finite entrance zero. It therefore strengthens the late-window conclusion to an all-slot growth rate in this specified domain. It does not enlarge the earlier result to every small positive logarithmic slope at every slot, determine first-hit depth, or resolve any infinite nonisometric orbit.

The current isometric all-phase theorem is not an input here. This corollary adds arbitrary actual metrics on finite orbits to its all-slot sublinear conclusion.

## 2. Accepted cycle identities and their physical input

We use the accepted periodic manuscript, Sections 1-2, at its frozen SHA in the manifest. Write T=pn+j with 1<=j<=p, and set

    q_ij=exp(z_i^T G z_j-z_j^T G z_j),
    B(z)_ij=q_ij (1 if j<i, z if j>=i),
    M(z)=B(z)/(1-z).

The cycle matrix B(z) is unrelated to the physical AR readout, whose labels form the p-row vector array Y. Let R(z) be the generating function of the actual fixed-point physical residuals and V(z)=Y/(1-z)-R(z). The accepted exact identities are

    R(z)=(I+M(z))^(-1)Y/(1-z),
    r_src,pn+j^(L)=r*_(pn+j)+(-1)^L [z^n](M(z)^L V(z))_j.     (2)

These identities include the original diagonal convention and chronological order. The fixed point decays geometrically in n, and R(z) is analytic on a neighborhood of the closed unit disk. The p actual Gaussian features span a finite-dimensional space; one full cycle of the orthogonal-complement projections is a strict contraction on that span. This is the same physical proof of fixed-point decay used by the accepted input.

For real s near 1, let b(s)>0 be the simple Perron eigenvalue of B(s), and let l(s),h(s) be its positive left and right eigenvectors with l(s)1=1 and l(s)h(s)=1. All extend analytically to a complex neighborhood of 1. Put

    H(z)=b(z)/(1-z),
    A(z)=l(z)V(z)=[H(z)/(1+H(z))] l(z)Y/(1-z).              (3)

The accepted Section 1 proves that the analytic vector l(z)Y is not identically zero: its weighted-cycle expansion at z=0 has a unique lowest nonzero term at the first nonzero actual label. Consequently its vector order at z=1 is a finite integer h_0>=0. There is a nonzero real vector a such that

    A(z)=(1-z)^(h_0-1) (a+O(1-z)).                          (4)

The analytic scalar factor H/(1+H) tends to 1, so it creates no extra zero. Fix any actual output coordinate in which a is nonzero. The same choice works for every terminal row j because h_j(1)>0. The finite-order conclusion is inherited from the signed physical input, not from positivity of the labels.

## 3. The near-one saddle and the complementary spectrum

For L->infinity and L=o(n), choose the unique real saddle s=s(n,L) near 1 satisfying

    s H'(s)/H(s)=n/L.

Write d=1-s. The accepted differentiation gives

    d ~ L/n,    v(s):=s (s H'(s)/H(s))' ~ d^(-2).             (5)

Let Pi(z)=h(z)l(z). On a sufficiently small fixed complex neighborhood of 1,

    B(z)^L=b(z)^L Pi(z)+C_L(z),
    ||C_L(z)|| <= C gamma^L b(s)^L,    0<gamma<1,             (6)

uniformly on z=s exp(it) in a fixed small arc and for all late s. To obtain (6), choose a fixed spectral circle enclosing the complementary eigenvalues of B(1) and lying strictly inside its Perron modulus. Continuity preserves the separation for z near 1. The contour formula for the complementary matrix power gives C times that radius to the L. By shrinking the neighborhood again, this radius is at most gamma b(s). No semisimplicity of the complementary eigenvalues is needed.

The Cauchy integral of the complementary contribution, multiplied by s^(-n), has norm at most

    C s^(-n) gamma^L b(s)^L
       integral_|t|<eta |1-s exp(it)|^(-L-1) dt
      <= C' s^(-n) H(s)^L gamma^L / sqrt(L).                (7)

Here ||V(z)||<=C/|1-z| near 1, and

    |1-s exp(it)|^2 >= d^2+c t^2

on the fixed arc for s close to 1. Rescaling t=d u reduces the integral to the integral of (1+c u^2)^(-(L+1)/2), which is O(L^(-1/2)).

The principal contribution in row j has amplitude h_j(z)A(z). Its magnitude at s is comparable to d^(h_0-1), with a nonzero chosen physical coordinate. The usual saddle expansion from the accepted Section 2 therefore gives

    [z^n] principal part in row j
       = H(s)^L s^(-n) / sqrt(2 pi L v(s))
                    (h_j(s)A(s)+o(d^(h_0-1))).             (8)

For completeness, set t=d u/sqrt(L). The linear term of L log H(s exp(it))-int cancels by the saddle equation; its quadratic term tends to -u^2/2, and its fixed-u cubic remainder is O(|u|^3/sqrt(L)). Equation (4) and analyticity of h_j make the relative amplitude tend to 1 on each bounded u interval. The modulus bound |b(s exp(it))|<=b(s) follows because it is an eigenvalue of a matrix with entrywise modulus at most B(s). It supplies the integrable domination used in the accepted Section 2, with the same fixed power h_0-1. This argument applies also to h_0=0 by combining the negative powers of |1-z|. There are finitely many rows, so all remainders can be taken uniform in j.

Relative to the principal scale H(s)^L s^(-n) d^h_0/sqrt(L), (7) is bounded by

    C gamma^L d^(-h_0).                                     (9)

Since log(1/d)=O(log T) and L/log T -> infinity, (9) tends to zero. This is the additional comparison needed to recover each unfiltered terminal row.

## 4. The outer arc and the actual vector residual

On the complementary fixed arc eta<=|t|<=pi, the positive Perron vector of B(s) gives a weighted induced norm satisfying

    ||B(s exp(it))^L|| <= C b(s)^L.

Indeed entrywise modulus is bounded by B(s), whose positive right eigenvector has components and reciprocal components bounded near s=1. The vector V(z) is uniformly bounded on this complementary compact region because R(z) is analytic near the closed disk and the only possible pole of Y/(1-z) is at 1. Thus the complementary arc contributes at most

    C s^(-n) H(s)^L (C_1 d)^L.                              (10)

Relative to the scale in (8), this is at most C sqrt(L) d^(-h_0)(C_1 d)^L, which tends to zero for every L->infinity and d->0. Combining (7)-(10), for each physical row j,

    [z^n](M(z)^L V(z))_j
      = H(s)^L s^(-n) / sqrt(2 pi L v(s))
                    (h_j(s)A(s)+o(d^(h_0-1))).             (11)

The leading physical vector has norm comparable to d^(h_0-1). It is nonzero in the same coordinate chosen after (4). Thus the additive vector estimate yields a norm estimate without dropping any sign or cross-mode cancellation.

From b(s)->b(1)>0, d~L/n, and -n log s=O(L), formula (11) gives

    log ||[z^n](M(z)^L V(z))_j||
      = L log(n/L)+O(L+log L+log(n/L)).                      (12)

The implicit constants depend only on the fixed physical system and metric. In particular the main term diverges in norm. The geometrically decaying fixed point in (2) cannot cancel it. Finally n=T/p+O(1), so replacing log(n/L) by log(T/L) changes (12) by O(L). Because log(T/L)->infinity, dividing by L log(T/L) proves (1).

No finite numerical checks are used as evidence for the infinite statement. All new steps are the explicit complementary-spectrum estimate (7), its relative comparison (9), and recovery of the actual row in (11); the remaining identities are bound to the accepted cycle proof.

## 5. Remaining original scope

The finite-orbit, arbitrary-metric conclusion is pointwise at all late terminals and includes actual signed zeros at individual labels. Zero-output systems have residual identically zero and are excluded from (1). Every initial phase in a finite closure is an actual cyclic shift and satisfies the theorem separately, with its genuine adjacent state. Constants are allowed to depend on that fixed system.

This result leaves the infinite nonisometric orbit's specified exceptional initial phases, smaller logarithmic all-slot behavior where only prior window failure is known, and the original physical minimum-depth comparisons unresolved. The former finite-filter theorem remains necessary for its stronger small-logarithmic-slope failure quantifier. No new mandatory classification is added to the original contracts, and no parent is promoted.
