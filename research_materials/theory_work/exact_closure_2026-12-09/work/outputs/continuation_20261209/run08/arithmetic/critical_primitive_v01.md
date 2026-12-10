# A-L2.3 · Critical arithmetic shells with fixed radii

Author /root/arith08 · 2026-12-10 · v01 for two independent reviews. A-FAMILY increment. Original parent open.

## 1. Statement

Keep the frozen tuple \(\mathcal P=(d,g_-,g_+,r_-,r_+,c_+,L,\kappa,2)\) of task A §10.1, with \(L,c_+\ge0\), and its real conservative AR(2), actual metric, adjacent states, exponential Fock kernel, physical \(W_g=BG^{-1/2}\pi_1\), zero initialization and chronological unit-gain source updates with true labels. Let \(U\) denote the interior of the realizable frequency set before imposing arithmetic, as in run07/arithmetic §Theorem. Here \(D_N=\|W_N-W_g\Pi_S\|_{\rm HS}\), with \(S\) the infinite trajectory span, \(V=\|W_g\Pi_S\|_{\rm HS}\), and \(N\) counts revealed and used labels.

**Theorem A-L2.3.CRITICAL-PRIMITIVE.** Suppose a closed coordinate square of sup radius \(2\ell\), \(\ell=2^{-m}\) with integer \(m\ge4\), lies in \(U\cap(0,1)^2\). Set
\[
 E=52+4m,\qquad \kappa_0=2^{-6E-34}.
 \tag{1}
\]
For every \(0<\kappa\le\kappa_0\) and **any allowed radius interval including a singleton**, the original class is nonempty. For every sufficiently large integer \(N\),
\[
 \sup_{\mathfrak F_2(\mathcal P),\,V>0}D_N^2/V^2
 \asymp_{\mathcal P}\sup_{\mathfrak F_2(\mathcal P)}D_N^2
 \asymp_{\mathcal P}\frac{M_N^4}{N},
 \qquad M_N=\frac{\log N}{\log\log N}.
 \tag{2}
\]
Both radii can equal \(r_-\), with no constant component, for every lower witness. A complete system can be chosen separately at each specified \(N\). If \(V=0\) its error vanishes.

In §7 we prove that **every geometry compatible with any independent pair admits such a square**. For \(d\ge4,\ L^2\ge d/g_+\), even \(g_-=g_+\) and equality in the readout bound are allowed with \(m=4\), hence \(\kappa_0=2^{-442}\). For \(d\ge2,\ g_-\le1/8,\ g_+\ge2,\ L^2\ge d+2\), the same \(m=4\) works.

The step needed beyond the run07 primitive mass construction is an infinite arithmetic condition at exponent two. We prove the following stronger local assertion. In the fixed square, for **every** sufficiently large positive primitive pair \(h=(A,H)\) with \(1/2\le t=A/H\le2\), there exists \(\alpha\) with
\[
 \|v\cdot\alpha\|_{\mathbb T}\ge\kappa_0\|v\|_\infty^{-2}
 \quad(0\ne v\in\mathbb Z^2),\qquad
 \|h\cdot\alpha\|_{\mathbb T}\le H^{-2}.
 \tag{3}
\]
The construction first avoids short lattice vectors along an exact rational line up to a scale comparable to \(H\). It then leaves the line and continues at every finer scale. No convergence of the sum of excluded strip measures at exponent two is assumed.

## 2. An interval estimate in dimension three

Let \(L(x)=M(x)\mathbb Z^3\) be unimodular, with \(M,M^{-\top}\) affine functions of \(x\) on the entire real line. Index rank-one primitive sublattices by primitive integer vectors up to sign, and rank-two primitive sublattices by their primitive integer normals up to sign, with the usual inclusion order in the original integer coordinates. Their size functions \(f_s\) are respectively the sup norms of \(M(x)u\) and \(M(x)^{-\top}v\). Thus each function is a maximum of absolute affine functions. Only finitely many can be below a fixed bound on a compact interval, by uniform boundedness of the inverse matrices.

On any bounded closed interval \(I\) of positive length suppose
\[
 \sup_I f_s\ge\rho \quad\text{for all }s,\qquad 0<\eta<\rho<1/4 .
\]
Then the set where \(L(x)\) has a nonzero vector of sup norm \(<\eta\) has length at most
\[
 84(\eta/\rho)|I|.
 \tag{4}
\]

Here is a proof. For any subcollection of indices say a point is marked if there exists a chain (possibly empty) in that collection with sizes in \([\eta,\rho]\), and all other members of the collection comparable to every element of the chain have size at least \(\rho\). For the full collection a marked point cannot have a primitive vector of size \(<\eta\). If a plane is in the chain the vector must lie in it, since its integer pairing with the normal has magnitude at most \(3\eta\rho<1\). Without a chain line, comparability already gives a contradiction. With a chain line the short vector must be independent of that line. Their cross product yields a plane through them of size at most \(2\eta\rho<\eta\), by unimodularity and division to primitive part. This plane either belongs to the chain or is comparable to the whole chain, again impossible.

For a collection of chain length at most \(r\) satisfying the supremum hypothesis on \(I\), the unmarked fraction is at most \(C_r\eta/\rho\), with \(C_0=0,\ C_r=6(2+C_{r-1})\). Indeed at every unmarked \(x\) some size is below \(\rho\). For each such index take the largest interval centered at \(x\) on which that size is at most \(\rho\). Its radius is at most \(|I|\) since the size reaches \(\rho\) somewhere on \(I\) or crosses it before then. A nonconstant maximum of absolute affine functions starting below \(\rho\) cannot remain equal to \(\rho\) beyond a first hit along that ray. Choose the longest such interval \(J\), with index \(s\). All sizes have supremum at least \(\rho\) on \(J\) by maximality. The set \(f_s<\eta\) on \(J\) has fraction at most \(2\eta/\rho\). Indeed choose a scalar affine component reaching modulus \(\rho\) and use that its range, if it meets \((-\eta,\eta)\), has length at least \(\rho-\eta\). More precisely if its minimum after orienting the sign is \(z\in[-\eta,\eta)\), the fraction is at most \((\eta-z)/(\rho-z)\le2\eta/(\rho+\eta)\), and if \(z<-\eta\) the same bound holds.

Restrict to indices other than \(s\) comparable to it. Their maximum chain length drops by one. A marking there extends by \(s\) wherever \(f_s\ge\eta\) on \(J\). Thus the unmarked length in \(J\) is at most \((2+C_{r-1})(\eta/\rho)|J|\). The interiors of these intervals cover the unmarked subset of \(I\), which is measurable by countability. Cover any compact subset by finitely many and remove redundant intervals. Multiplicity is at most two since among three intervals overlapping at a point one lies in the union of the other two. They lie in the concentric triple of \(I\), hence total length is at most \(6|I|\). Inner regularity proves the recurrence. Now \(C_2=84\), proving (4).

## 3. The rational line

Write \((u,v)\) for the square center and \(I=[u-\ell/2,u+\ell/2]\). We choose \(y=p_0/H\) with
\[
 |y-(v+tu)|\le\ell/4,\qquad
 \max(\|bt\|_{\mathbb T},\|by\|_{\mathbb T})\ge\delta b^{-3/2}
 \quad(1\le b<H),\qquad \delta=\ell/128 .
 \tag{5}
\]
For \(H^{2/3}\le b<H\), primitivity gives \(\|bt\|\ge1/H\). For smaller \(b\), over a full residue system of \(p_0\) the count with \(\|bp_0/H\|<\delta b^{-3/2}\) is at most \(2H\delta b^{-3/2}+2\gcd(b,H)\). Summing gives at most \(6H\delta+2H^{2/3}\tau(H)\), where \(\tau\) counts divisors, by summing the divisors of \(H\) dividing each \(b\). Here \(\tau(H)=O(H^{1/6})\) since \(a+1\le p^{a/6}\) for primes \(p\ge64\), and smaller primes cost fixed bounded factors. The interval in (5) has at least \(\ell H/2-1\) distinct residues for large \(H\). This proves (5). The points \((x,y-tx)\), \(x\in I\), lie within sup distance \(5\ell/4\) of the center.

Put
\[
 \epsilon=2^{-E},\quad K=E/2,\quad
 D=18+\lfloor(m-4)/2\rfloor,\quad \rho=2^D\epsilon,\qquad
 n_*=\lceil\log_2 H\rceil .
\]
For \(0\le n\le n_*\) write \(T=2^n\). Use the lattice and dual
\[
 \begin{aligned}
 L_n(x)&=\{(T(p-qx),\ T(r+tp-qy),\ q/T^2):p,r,q\in\mathbb Z\},\\
 L_n(x)^*&=\{(c/T,\ b/T,\ T^2(cx+by-l)):a,b,l\in\mathbb Z,\ c=a-bt\}.
 \end{aligned}
 \tag{6}
\]
Direct pairing and determinant one verify both formulas and the affine hypotheses of (4). Subdivide \(I\) into eight equal children recursively, using closed intervals with disjoint interiors. At depth \(n\) intervals have length \(\ell/T^3\). Retain only children of retained parents, deleting a child if **any** point in it has a nonzero vector in \(L_n\) of sup norm \(<\epsilon\). For \(n<K\) there can be no such vector since \(|q|<\epsilon T^2<1\) forces \(q=0\), then \(p=r=0\). The root is retained. We prove survival through \(n_*\).

## 4. Counting the deletions

Fix \(K\le n\le n_*\). Group deletions first under each retained ancestor \(P\) at depth \(n-K\). Every nonzero vector function in \(L_n\) has supremum of its size at least \(\rho\) on \(P\). Otherwise the first component's variation gives
\[
 |q|/T^2\le 2\rho\,\ell^{-1}2^{-3K}.
\]
The first two components at scale \(n-K\) are smaller by \(2^{-K}\), and the last is larger by \(2^{2K}\). All three would have size below \(\epsilon\) there, because \(D+1+m<K\). This contradicts retention.

If every primitive dual vector also has size supremum at least \(\rho\) on \(P\), apply (4) with \(\eta=2\epsilon\). A whole deleted child lies where the minimum is \(<2\epsilon\). Indeed the short vector at the offending point varies by at most \(\epsilon\ell\) across that child, by (6). Thus such ancestors each lose at most
\[
 168\cdot 2^{-D}\,8^K
 \tag{7}
\]
depth-\(n\) children.

For every other \(P\), select one primitive dual vector of size \(<\rho\) throughout \(P\). Even the loss of the **entire** \(P\) can be charged to earlier retained ancestors. Its coefficients satisfy
\[
 |b|<\rho T<H,\quad
 |c|\ell/(\rho T)\le2\cdot8^{-K},\quad
 |cx+by-l|<\rho/T^2\quad(x\in P).
 \tag{8}
\]
The coefficient \(b\) may vanish, so we treat that case separately.

If \(b\ne0\), (5), \(|x|\le1\) and (8) give
\[
 |c|+\rho/T^2\ge\delta(\rho T)^{-3/2},
 \qquad |c|\ge(\delta/2)(\rho T)^{-3/2}.
\]
This uses \(\rho^{5/2}\le\delta/2\). If \(b=0\), one has \(a\ne0\) since a nonzero \(l\) alone cannot satisfy (8), hence \(|c|\ge1\). In either case
\[
 |c|\ell/(\rho T)\ge T^{-5/2},
\]
using \(\delta\ell\ge2\rho^{5/2}\) and \(\ell\ge\rho\). There is a unique integer \(k\) with
\[
 8^{-k-1}< |c|\ell/(\rho T)\le8^{-k},
 \qquad K-1\le k\le5n/6 .
 \tag{9}
\]
Take \(j=\lfloor7k/6\rfloor\). Then \(K\le j\le n\). Fix one retained ancestor \(J\) at depth \(n-j\) and consider all the selected vectors with this \(k\) from its subintervals \(P\). At the center of \(J\), in \(L_{n-j}^*\), their componentwise sizes are bounded by
\[
 \big(\rho\ell^{-1}2^{j-3k},\quad \rho2^j,\quad 2\rho 2^{j-3k}\big).
 \tag{10}
\]
For the last component move from \(P\) by at most \(\ell8^j/T^3\) before rescaling. Two independent such vectors would have a nonzero cross product in \(L_{n-j}\), of size at most
\[
 2\rho^2\ell^{-1}2^{2j-3k}<\epsilon.
\]
Indeed the middle bound in (10) is the largest, \(2j\le 7k/3\), and \(1+2D+m<E\). This contradicts retention of \(J\). All the primitive vectors thus coincide up to sign, including their integer coefficients. By (8) their intervals \(P\) lie in one interval of length \(2\rho/(T^2|c|)\). By (9) this occupies at most \(16\cdot8^{k-j}\) of \(J\). For this \(k\) we may therefore charge at most
\[
 16\cdot8^{k-j}8^j
 \tag{11}
\]
depth-\(n\) children to each such \(J\). This handles lines that vary too slowly for (4) at the first ancestor.

Let \(S_n\) count retained intervals. Inductively \(S_n\ge\lambda S_{n-1}\) for \(\lambda=79/10\). Indeed the induction hypothesis gives \(S_{n-i}\le\lambda^{1-i} S_{n-1}\) for \(1\le i\le n\). By (7) and (11), divided by \(8S_{n-1}\), the lost fraction is at most
\[
 168\cdot2^{-D}R^K+
 16\sum_{k\ge K-1}8^{-\lfloor k/6\rfloor}R^{\lfloor7k/6\rfloor},
 \qquad R=80/79 .
 \tag{12}
\]
The extension of the sum uses only positivity. The first term is at most \(168\cdot2^{-18}R^{36}<1/800\) by grouping \(m=4+2s,5+2s\) and using \(R^4<2\). For the second enlarge the sum to start at \(30\), and group six consecutive terms at \(k=6u,\dots,6u+5\). It is at most
\[
 96 R^5 (R^7/8)^5/(1-R^7/8)<1/125.
\]
Both numerical inequalities follow by clearing positive integer denominators. Their sum is below \(1/80=1-\lambda/8\). Thus \(S_n\ge\lambda S_{n-1}\) as claimed. In particular there is \(x_*\in I\) with minimum at least \(\epsilon\) in every lattice (6) through \(n_*\).

## 5. From a short segment of scales to all denominators

Put \(T_*=2^{n_*}\), \(\alpha_*=(x_*,y-tx_*)\). In the closed Euclidean ball centered at \(\alpha_*\) of radius \(r_0=1/(16T_*^3)\), all points satisfy
\[
 \sqrt q\,\|q\alpha\|_{\mathbb T^2,\infty}\ge \epsilon^{3/2}/64
 \qquad (1\le q<\epsilon T_*^2).
 \tag{13}
\]
Indeed take the first dyadic \(T\) with \(q<\epsilon T^2\). Then \(T\le T_*\), \(T\le2\sqrt{q/\epsilon}\). At \(\alpha_*\) the simultaneous distance is at least \(\epsilon/(4T)\), since otherwise nearest integers \(p,r\) give a forbidden vector in (6), using \(|t|\le2\). Perturbation costs at most \(q r_0\le\epsilon/(16T)\). This gives (13) with room.

Construct nested closed Euclidean balls of radii \(r_i=1/(16T_i^3)\), where \(T_i=2^iT_*\). In the concentric double of ball \(i\), all rational points of positive denominator \(q<4\epsilon T_i^2\) lie on a line. Three noncollinear ones would have absolute doubled area at least \((4\epsilon T_i^2)^{-3}\) by the integer determinant, but at most \(16r_i^2\). With zero or one point, choose any line containing the set. Move the center by \(3r_i/4\) normal to the line in the direction increasing its distance. The next ball of radius \(r_i/8\) lies inside the old ball, at distance at least \(r_i/2\) from every such rational point, including those outside the double. Thus its points have sup distance at least \(r_i/4\) from every rational point with
\(\epsilon T_i^2\le q<4\epsilon T_i^2\). Multiplication by \(q^{3/2}\) proves (13) in that range. The common point of the balls therefore satisfies (13) for every positive integer \(q\). It is inside the required square for large \(H\), and
\[
 \|h\cdot\alpha\|_{\mathbb T}\le |h|_2 r_0\le \sqrt5 H/(16 T_*^3)\le H^{-2},
\]
because \(h\cdot\alpha_*=p_0\).

The elementary uniform transfer lemma of Asharp_completion/sigma2_frozen_family_v02.md §3, equations (7)–(8), applies directly to the two coordinates in (13). For simultaneous constant \(c_0\le1\) it gives the dual constant \(c_0^4/729\) at every nonzero integer form. Taking \(c_0=\epsilon^{3/2}/64\) gives a constant at least \(2^{-6E-34}\). No coordinate change is needed at this step. This finishes (3).

## 6. From (3) to the physical error

Use run07/arithmetic/primitive_shell_v01.md §3 with exponent two. That mass argument is independent of arithmetic and uses only a fixed exponent in its polynomial threshold. Explicitly, write \(s=r_-^2/2,\ a=-e_1\), and
\[
 P(n,j)=e^{-4s}s^n/(j!(n-j)!).
\]
For the specified integer \(N\), the last degree \(n\) with \(NP(n,\lceil n/2\rceil)\ge n^4\) satisfies \(n\sim M_N\), with logarithmic excess \(O(\log n)\) by the next central ratio \(s/(\lfloor n/2\rfloor+1)\) and Stirling bounds. Moving \(j\) upward from the center, consecutive log losses are \(\log((j+1)/(n-j))\asymp (1+j-\lceil n/2\rceil)/n\) up through distance \(n/8\). The first crossing of \(n^4\) therefore occurs within \(O(\sqrt{n\log n})\) of the center with \(o(1)\) log overshoot. A further move by at most \(\lceil n^{1/4}\rceil\) can make \(j+1\) coprime to \(n+1\), still at \(o(1)\) log cost. Indeed inclusion-exclusion in \(Z\) successive integers gives at least \(Z2^{-\omega}-2^\omega\) coprime choices with \(\omega\) the distinct prime count of \(n+1\), and \((\omega+1)!\le n+1\).

Take \(k=(j,n-j)\), \(h=k-a=(j+1,n-j)\). This is a primitive pair with both entries asymptotic to \(M_N/2\). By the positive Bessel series \(1\le I_j(2s)j!/s^j\le\exp(s^2/(j+1))\), so the true mass \(p_k=e^{-4s}I_j(2s)I_{n-j}(2s)\) satisfies \(Np_k\sim n^4\). Choose \(\alpha\) by (3) for this \(h\). Writing \(\zeta_l=e^{2\pi i l\cdot\alpha}\), we get
\[
 t_k=|\zeta_k-\zeta_a|\asymp M_N^{-2},\qquad Np_kt_k^2=O(1).
 \tag{14}
\]

Take a realizing companion \(C\) with actual \(G\), and put \(O=G^{1/2}CG^{-1/2}\), \(F=G^{-1/2}\) with block rows \(P,Q\). Initialize the two whitened components at length \(r_-\) and the others at zero. Applying \(F\) gives a legal adjacent state pair. The identity \(CF=FO\) gives \(QO=P,\ BF=PO\). On either orthogonal rotation plane \(E_i\) this gives
\[
 \|BF|_{E_i}\|_{\rm HS}^2=\tfrac12\|F|_{E_i}\|_{\rm HS}^2\in[1/g_+,1/g_-].
\]
Thus the actual A1 coefficient at \(a\) has squared norm \(e^{-2r_-^2}r_-^2\|BF|_{E_1}\|_{\rm HS}^2/4\), uniformly positive. Hence \(0<c\le V\le L\) here by A1's projection identity.

Apply the reviewed full-spectrum theorem FS, outputs/theory/A_L2_two_frequency_target_tail_remainders.md (3)–(7). For \(K'=\|k\|_\infty\), the FS background at \(\zeta_k\) equals
\[
 b_k=p_a/(1-\zeta_k\bar\zeta_a)+O_{\mathcal P}(1).
\]
Indeed the other terms through height \(\log K'\) have inverse separation bounded by \(C(1+\|l\|_\infty)^2\) by separation from \(a\) and (14). The remaining terms through \(6K'\) have inverse separation \(O(K'^2)\), absorbed by the factorial tail. Thus FS gives the full exterior zero with \(|z_k-\zeta_k|=O(p_k)=o(t_k)\) and \(\delta_k=|z_k|^2-1\asymp p_kt_k^2\). The physical numerator has magnitude at least \(cV/t_k\) since the other physical frequencies remain uniformly separated from \(a\). FS (7) at this one true zero gives
\[
 D_N^2/V^2\gtrsim \delta_k(1+\delta_k)^{-N}t_k^{-2}\gtrsim p_k\asymp M_N^4/N .
\]
The common upper bound is FS (2), (8)–(9). It passes to absolute energy because \(V\le L\) throughout the class. This proves (2) and nonemptiness. All constants may use one square fixed by the geometry before varying \(N\), for example one of the largest dyadic sizes allowed in (1).

## 7. Which geometries admit a square?

Before imposing the common arithmetic constant, there exists a realizable pair with \(1,\alpha_1,\alpha_2\) rationally independent if and only if
\[
 d\ge2,\qquad L^2\ge d/g_+,\qquad
 \big[d\ge4\ \text{or}\ (g_-<g_+\ \text{and}\ L^2>d/g_+)\big].
 \tag{15}
\]
In every such case some closed square as in §1 exists.

For necessity two planes require \(d\ge2\). The identities for \(F,P,Q\) give
\[
 \|BF\|_{\rm HS}^2=\tfrac12\operatorname{tr}G^{-1}\ge d/g_+ .
\]
Equality forces \(G=g_+I\), as does \(g_-=g_+\). Then \(C\) is orthogonal, which by its bottom row forces \(A_1=0,\ A_2\) orthogonal. Since \(C^2=\operatorname{diag}(A_2,A_2)\), the two squared rotations require two distinct nonreal conjugate eigenvalue pairs in \(A_2\), by independence. Thus \(d\ge4\).

Conversely for \(d\ge4\) choose \(G=g_+I,\ A_1=0\), and \(A_2\) block diagonal with rotations by \(4\pi\alpha_i\) on separate coordinate pairs and identity otherwise. On each pair the subspace of states \((R_i v,v)\), with \(R_i\) rotation by \(2\pi\alpha_i\), realizes \(R_i\) under \(C\), via the scaled isometry \(v\mapsto(R_i v,v)/\sqrt2\). This realizes all frequencies at the readout minimum. For the remaining strict case choose \(g_-<g<g_+\) with \(d/g<L^2\). On scalar coordinate pairs use the companion row \((2c_i,-1)\) and metric block
\[
 g\begin{pmatrix}1&-c_i\\-c_i&1\end{pmatrix},
 \qquad c_i=\cos(2\pi\alpha_i)
\]
on the two active coordinates and \(c_i=0\) elsewhere. Direct multiplication gives metric preservation, metric eigenvalues \(g(1\pm c_i)\), and squared readout contribution \(1/[g(1-c_i^2)]\). The two independent angles near \((1/4,1/4)\) can be varied freely, choosing plane orientations as needed. Strict inequalities persist in a neighborhood. Every open square contains rationally independent pairs by exclusion of countably many lines. This proves (15). In the second explicit domain of §1 take \(g=1\). On the square \([1/8,3/8]^2\) one has \(|c_i|\le1/\sqrt2\), so the metric bounds have slack and the sum is at most \(d+2\). To put even the closed square in the **interior** when \(L^2=d+2\), increase \(g\) slightly above one, preserving both metric bounds. This proves the claimed \(m=4\) cases.

## 8. Scope and comparison

| Previous upper | New upper | Pointwise lower | Family lower | Unmatched gap | Optimality |
|---|---|---|---|---|---|
| FS \(M_N^4/N\) at \(\sigma=2\) | unchanged | no new fixed-orbit claim | \(M_N^4/N\) for every large integer in (1) | larger \(\kappa\) outside this sufficient test and prior results | same order for both suprema in (2) |

The earlier critical slice result required \(d=2,\ g_-\le1/8,\ g_+\ge2,\ L\ge8,\ r_-\le1,\ r_+\ge\sqrt3,\ \kappa\le2^{-472}\). It is contained in the explicit \(m=4\) range. The present construction retains a single radius and prescribes primitive directions rather than varying the radius along a diagonal resonance. The argument giving (15) classifies physical feasibility before arithmetic. It does not classify realizability at a specified larger arithmetic constant.

For \(\sigma>2\), (3) also supplies a strict arithmetic witness in \(U\) whenever \(\kappa<\kappa_0\). The previously accepted run07 primitive-shell theorem then applies with its original \(M_N^{2\sigma}/N\) rate. We do not claim an extremal arithmetic constant, a fixed-member lower bound at this family rate, or a decision of the prescribed radical endpoint or valley exponent. Outside the sufficient range, a first missing step of this route is a witness meeting the requested common constant at each tuned shell. Such witnesses need not be necessary for a different proof.

The companion manifest binds the task, register, mathematical dependencies and this version. This proof uses no finite numerical scan or new external theorem.
