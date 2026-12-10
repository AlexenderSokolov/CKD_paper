# A-L2.3: a sharp all-integer family envelope at the critical exponent sigma = 2

Author: `/root/radical_arithmetic`. Version 02, 2026-12-10. Local wording correction edited by `/root@ckd-20261210-checkpoint05`; the original v01 remains preserved. Author-proved candidate, awaiting two different nonauthor reviews of these exact bytes. This adds a previously uncovered parameter region of the original A-FAMILY atom. It does not decide A-ENDPOINT or A-VALLEY and does not close A-L2.3.

## 1. Statement, original objects, and quantifiers

Set

\[
 \kappa_*:=2^{-472}.
\]

Fix one parameter tuple of the original task A section 10.1,

\[
 \mathcal P=(2,g_-,g_+,r_-,r_+,c_+,L,\kappa,2),
\]

with

\[
 0<\kappa\le\kappa_*,\quad
 0<g_-\le\tfrac18,\quad g_+\ge2,\quad
 0<r_-\le1,\quad r_+\ge\sqrt3,\quad c_+\ge0,\quad L\ge8.
 \tag{1}
\]

All entries are fixed before the label count varies. Let \(\mathfrak F_2(\mathcal P)\) be exactly the original real, conservative, two-frequency AR(2) class with actual metric \(G\), physical target \(W_g=BG^{-1/2}\pi_1\), chronological one-pass source, zero initialization, unit gain, true labels, and the common dual condition

\[
 \|h\cdot\alpha\|_{\mathbb R/\mathbb Z}
       \ge \kappa\|h\|_\infty^{-2}\qquad(0\ne h\in\mathbb Z^2).
 \tag{2}
\]

For each member use the original quantities

\[
 D_N=\|W_N-W_g\Pi_S\|_{\rm HS},\qquad
 V=\|W_g\Pi_S\|_{\rm HS},\qquad
 M_N=\frac{\log N}{\log\log N},\qquad
 \mathcal R_{\mathcal P}(N)
   =\sup_{\mathfrak F_2(\mathcal P),\ V>0}\frac{D_N^2}{V^2}.
\]

**Theorem A-L2.3.SIGMA2-SLICE.** The class in (1) is nonempty. There exist constants \(0<c_{\mathcal P}\le C_{\mathcal P}<\infty\) and an integer \(N_{\mathcal P}\) such that every integer \(N\ge N_{\mathcal P}\) satisfies

\[
 c_{\mathcal P}\frac{M_N^4}{N}
 \le \mathcal R_{\mathcal P}(N)
 \le C_{\mathcal P}\frac{M_N^4}{N}.
 \tag{3}
\]

The member used for the lower bound may depend on the specified integer \(N\); it remains a legitimate complete fixed system after that selection. The arithmetic constant, all bounds in (1), and the output dimension do not change with \(N\). A member with \(V=0\) has identically zero visible error and is excluded only from the ratio. Formula (3) concerns the original squared error and gives no all-integer lower rate for every fixed member.

The upper bound is the accepted full-spectrum theorem, `outputs/theory/A_L2_two_frequency_target_tail_remainders.md`, equations (2), (8), and (9), evaluated at the original common exponent 2. The new contribution is a uniform arithmetic slice construction at the critical exponent, followed by an actual physical witness at every large integer. The geometry in (1) is the same sufficient geometry as `Afamily/general_sigma_v02.md`; no bound is relaxed while choosing the witnesses.

## 2. The external input and its quantitative use

Only one new external theorem is needed. We use Jinpeng An, *Badziahin--Pollington--Velani's theorem and Schmidt's game*, Bull. London Math. Soc. **45** (2013), 721--733, DOI [10.1112/blms/bds124](https://doi.org/10.1112/blms/bds124), in the fixed author version [arXiv:1203.2996v1](https://arxiv.org/pdf/1203.2996v1), PDF pages 4--5, equations (3.2)--(3.7) and Proposition 3.1. The PDF bytes were retrieved and hashed; see the source audit and manifest. This argument uses the quantitative construction, not merely the qualitative assertion that a set is winning.

Here is the precise consequence, with the letters for the game separated from the frequencies. If \(s,t>0\), \(s+t=1\), and

\[
 \chi_s(\theta):=\inf_{u\ge1}u^{1/s}\|u\theta\|>0,
\]

choose an initial interval \(I\), a closed half-length subinterval \(A_0\), \(l=|A_0|\), a game parameter \(b\in(0,1)\), and \(R=16b^{-4}\). An's construction with

\[
 c_{\rm An}=\min\left\{
 \chi_s(\theta),\ \tfrac14 lR^{-1},\ \tfrac18R^{-2-3/t^2}
 \right\}
 \tag{4}
\]

produces \(x\in A_0\) for which

\[
 \max\{u^s\|u\theta\|,u^t\|ux\|\}\ge c_{\rm An}
                 \qquad(u\in\mathbb Z_{\ge1}).
 \tag{5}
\]

To extract (5), take an infinite path in the regular subtree of Proposition 3.1. The nested intervals avoid every forbidden rational rectangle in (3.3)--(3.7). For a nonprimitive triple $(p,q,r)=d(p\prime,q\prime,r\prime)$ with $d\ge1$, its first normalized error is $q^s|q\theta-p|=d^{1+s}(q\prime)^s|q\prime\theta-p\prime|$, and its second normalized error scales by $d^{1+t}$. Thus an unreduced triple has normalized maximum at least that of its primitive reduction. The primitive lower bound consequently holds at every denominator. No parameter in (4) depends on a winning strategy's limiting point.

Specialize to

\[
 s=t=\tfrac12,\quad I=[3/10,5/12],\quad
 A_0=[79/240,93/240],\quad l=7/120,\quad b=\tfrac12,\quad R=256.
\]

Whenever \(\inf_{u\ge1}u^2\|u\theta\|\ge3/10\), the minimum (4) is exactly

\[
 c_0=\tfrac18\,256^{-14}=2^{-115}.
 \tag{6}
\]

Thus the *same* \(c_0\) works for every such \(\theta\). In particular, this is a uniform slice assertion and is stronger than just applying qualitative nonemptiness separately to a sequence of lines.

## 3. A self-contained constant transfer to the required dual form

**Lemma.** Suppose \(\gamma=(\theta,x)\) satisfies

\[
 \max\{\|u\theta\|,\|ux\|\}\ge c_0u^{-1/2}\qquad(u\ge1),
 \quad 0<c_0\le1.
 \tag{7}
\]

Then for every nonzero \((A,B)\in\mathbb Z^2\), with \(H=\max(|A|,|B|)\),

\[
 \|A\theta+Bx\|\ge \frac{c_0^4}{729H^2}.
 \tag{8}
\]

**Proof.** Let

\[
 \Lambda=\{(A,B,A\theta+Bx-m):(A,B,m)\in\mathbb Z^3\}.
\]

It has determinant 1. We first recall an elementary planar fact. If \(v\) is a primitive vector of a determinant-one lattice \(\mathcal L\), the plane lattice \(v^\perp\cap\mathcal L^*\) has covolume \(|v|_2\). Indeed, extend \(v\) to a lattice basis; the last two dual basis vectors generate that plane lattice, and their cross product is \(\pm v\). A disk of area exceeding the covolume has two points differing by a nonzero lattice vector, by integrating its translates over a fundamental parallelogram. Consequently that plane lattice has a nonzero vector of length less than \(2\sqrt{|v|_2}\). Dividing an arbitrary lattice vector to its primitive part only improves this bound.

Put \(U=\|A\theta+Bx\|\). If \(U\ge1/9\), (8) follows at once. Otherwise choose any \(U<u<1/9\), set

\[
 T=(H/u)^{1/3},\quad \rho=(H^2u)^{1/3},\quad
 D_T=\operatorname{diag}(T^{-1},T^{-1},T^2).
\]

The vector corresponding to a nearest integer \(m\) in \(D_T\Lambda\) has sup norm at most \(\rho\). The preceding planar argument supplies a nonzero vector of the dual lattice with sup norm less than \(3\sqrt\rho\), because \(2\,3^{1/4}<3\). This dual vector has the form

\[
 \bigl(T(p-q\theta),T(r-qx),q/T^2\bigr),\qquad p,r,q\in\mathbb Z.
\]

If \(q=0\), a nonzero integer \(p\) or \(r\) gives \(T<3\sqrt\rho\), whereas \(T/\sqrt\rho=u^{-1/2}>3\). Therefore \(|q|\ge1\). Writing \(e=\max(|q\theta-p|,|qx-r|)\), (7) and the bounds on the three coordinates give

\[
 c_0^2\le |q|e^2
       <(3\sqrt\rho T^2)(3\sqrt\rho/T)^2
       =27\rho^{3/2}=27\sqrt{H^2u}.
\]

Hence \(H^2u>c_0^4/729\). Letting \(u\downarrow U\) proves (8), and also excludes \(U=0\). This argument controls every integer linear form, not a finite height range. \(\square\)

For the physical coordinates set

\[
 \alpha=(x,\theta-x).
\]

Then \(h\cdot\alpha=h_2\theta+(h_1-h_2)x\), and the transformed coefficient height is at most \(2\|h\|_\infty\). Applying (8) gives

\[
 \|h\cdot\alpha\|\ge
 \frac{c_0^4}{2916}\|h\|_\infty^{-2}
 >2^{-472}\|h\|_\infty^{-2},
 \tag{9}
\]

because \(2916<2^{12}\) and \(c_0^4=2^{-460}\). Thus every chosen slice point has the original common constant \(\kappa_*\). This also proves rational independence of \(1,\alpha_1,\alpha_2\).

## 4. A one-dimensional resonance at every requested factorial scale

For integers \(j\ge1\), define

\[
 \mathcal B_j=j^4(j-1)!j!,\qquad
 q_0=\max\{j:\mathcal B_j\le N\}.
\]

This definition applies to each specified integer \(N\). The adjacent ratio is

\[
 \frac{\mathcal B_{j+1}}{\mathcal B_j}
       =(1+1/j)^4j(j+1),
\]

so Stirling's inequalities yield

\[
 \log N=2q_0\log q_0+O(q_0),\qquad q_0\sim M_N/2.
 \tag{10}
\]

Take a finite initial segment of \([0;3,3,3,\ldots]\) whose last denominator \(m\) is the first at least \(\sqrt{q_0}\); let \(m_-\) be the preceding denominator. Thus

\[
 \sqrt{q_0}\le m<4\sqrt{q_0},\qquad 0\le m_-<m.
\]

Append the partial quotient

\[
 a_*:=\left\lfloor\frac{q_0-m_-}{m}\right\rfloor,
 \qquad q=a_*m+m_-.
\]

For sufficiently large \(N\), \(a_*\ge3\), and

\[
 q_0-m<q\le q_0,\qquad q_0-q=O(\sqrt{q_0}),\qquad q\sim M_N/2.
 \tag{11}
\]

Now append the partial quotient \(q\), then append 3 forever. Write the resulting quadratic irrational as \(\xi_N\), and put \(\theta_N=1-\xi_N\). The successor denominator of the selected convergent \(q\) is

\[
 q'=q^2+m.
\]

The standard consecutive-convergent bounds give

\[
 \frac1{2q^2}<\|q\theta_N\|=\|q\xi_N\|<\frac1{q^2}.
 \tag{12}
\]

For clarity, the bounds used here are
\(1/(s'+s)<|s\xi_N-p_s|<1/s'\) at a convergent denominator \(s\) with successor \(s'\), and the second-kind best-approximation inequality \(\|u\xi_N\|\ge\|s\xi_N\|\) for \(s\le u<s'\). They follow from the determinant-one basis of two successive convergents and apply regardless of later partial quotients.

We need a *uniform* condition on the entire line parameter, not just (12). Every convergent denominator \(s\ge3\) in this construction has

\[
 s'+s\le2s^2.
 \tag{13}
\]

At a usual partial quotient 3, \(s'+s<5s\le2s^2\). At the inserted \(a_*\) step, \(q+m\le q_0+m\le m^2+m\le2m^2\). At the inserted \(q\) step, \(q'+q=q^2+m+q\le2q^2\) for all large \(N\), since \(m<q\) and \(q\ge2\). These exhaust the exceptional steps. Best approximation and (13) imply

\[
 \|u\xi_N\|>\frac1{2u^2}\qquad(u\ge3).
\]

All partial quotients are at least 3 and the first is 3, so \(3/10<\xi_N<1/3\). In particular, \(\|\xi_N\|>3/10\) and \(\|2\xi_N\|>1/3\). Consequently, uniformly over all constructed \(N\),

\[
 \frac23<\theta_N<\frac7{10},\qquad
 \inf_{u\ge1}u^2\|u\theta_N\|\ge\frac3{10}.
 \tag{14}
\]

Apply section 2 to this exact line \(\theta=\theta_N\), obtaining \(x_N\in A_0\subset I\), and define \(\alpha_N=(x_N,\theta_N-x_N)\). Equations (9) and (14) show that every such pair obeys (2) with the same \(\kappa_*\), while (12) supplies its selected resonance at \(h=(q,q)\). Also

\[
 \alpha_{N,1},\alpha_{N,2}\in[1/4,5/12].
 \tag{15}
\]

No effective selection of a particular limiting point of An's tree is asserted or needed for this existence theorem. The common arithmetic constant has already been fixed explicitly before making that choice.

## 5. A legal physical AR(2) in the unchanged geometry

Put \(\vartheta_i=2\pi\alpha_{N,i}\), \(c_i=\cos\vartheta_i\). For a scalar \(s\in[1/2,3/2]\) to be chosen below, take

\[
 A_1=\operatorname{diag}(2c_1,2c_2),\quad A_2=-I_2,\quad
 x_0=0,\quad x_1=(r,r)^\top,\quad r=\sqrt{2s}.
 \tag{16}
\]

In coordinate-paired adjacent-state order use the actual metric blocks

\[
 G_i=\begin{pmatrix}1&-c_i\\-c_i&1\end{pmatrix},\qquad
 C_i=\begin{pmatrix}2c_i&-1\\1&0\end{pmatrix}.
\]

The usual adjacent-state order is related by a fixed permutation. Direct multiplication gives \(C_i^\top G_iC_i=G_i\). By (15), \(\vartheta_i\in[\pi/2,5\pi/6]\), so the eigenvalues \(1\pm c_i\) belong to

\[
 [1-\sqrt3/2,1+\sqrt3/2]\subset[1/8,2].
\]

Each whitened rotation has radius \(r\in[1,\sqrt3]\): at \((x_{1,i},x_{0,i})=(r,0)\), its squared \(G_i\)-norm is exactly \(r^2\). There is no constant component. The physical target is the actual next-slot map \(B=[A_1\ A_2]\). In fact,

\[
 \|BG^{-1/2}\|_{\rm HS}^2
   =\sum_{i=1}^2(2c_i,-1)G_i^{-1}(2c_i,-1)^\top
   =\sum_{i=1}^2\frac1{1-c_i^2}\le8<8^2.
 \tag{17}
\]

Thus all of (1), including the original conservative dynamics, actual metric, radii, output dimension, constant bound, and readout norm, hold uniformly. We retain the stipulated \(L\ge8\) even though (17) is stronger. The labels are nonzero: the trajectory is \(x_{t,i}=r\sin(t\vartheta_i)/\sin\vartheta_i\), and its next-slot output contains the two nonzero physical frequency pairs. Hence \(V>0\).

## 6. Tune one permitted radius to the given integer N

For the physical character \(a=-e_1\), set \(k=(q-1,q)=a+(q,q)\). Its actual normalized spectral mass and its angular chord are

\[
 p_k(s)=e^{-4s}I_{q-1}(2s)I_q(2s),\qquad
 t_k=|\zeta_k-\zeta_a|=2|\sin(\pi q\theta_N)|,
 \quad \zeta_j=e^{2\pi i j\cdot\alpha_N}.
\]

Equation (12) gives \(2q^{-2}<t_k<2\pi q^{-2}\). The positive Bessel series gives, uniformly for \(s\in[1/2,3/2]\),

\[
 1\le\frac{I_j(2s)}{s^j/j!}\le\exp\!\left(\frac{s^2}{j+1}\right),
 \qquad
 p_k(s)\asymp \frac{s^{2q-1}}{(q-1)!q!}.
 \tag{18}
\]

By (11) and the adjacent ratio of \(\mathcal B_j\),

\[
 0\le\log\frac{N}{\mathcal B_q}
    \le C(q_0-q+1)\log(q_0+1)
    =O(\sqrt{q_0}\log q_0)=o(q).
 \tag{19}
\]

Combining (18)--(19) proves

\[
 \frac{Np_k(1/2)}{q^4}\longrightarrow0,
 \qquad \frac{Np_k(3/2)}{q^4}\longrightarrow\infty.
\]

Continuity therefore supplies \(s_N\in[1/2,3/2]\) such that

\[
 Np_k(s_N)=q^4.
 \tag{20}
\]

This changes a member's allowed radius within the original fixed interval and changes no bound in \(\mathcal P\). The frequency pair and its common arithmetic guarantee are already independent of this choice. The physical system is fully fixed once \(N\), the slice point, and \(s_N\) have been selected.

## 7. The same true physical numerator supplies the lower bound

We verify the physical numerator condition explicitly. Let \(p_1(s)=e^{-4s}I_1(2s)I_0(2s)\), the common mass of each of \(\pm e_i\). The normalized actual next-label coefficient at either sign of \(e_i\) has norm

\[
 \|v_{\pm e_i}\|=\frac{e^{-2s}r}{2\sin\vartheta_i}.
\]

Only its phase depends on the integer origin. Thus

\[
 V^2=\frac{e^{-4s}r^2}{2p_1(s)}
       \sum_{i=1}^2\frac1{\sin^2\vartheta_i},\qquad
 \frac{\|v_a\|^2}{V^2}\ge\frac{p_1(s)}{10}\ge\frac{e^{-6}}{20}>0.
 \tag{21}
\]

Here \(1\le\sin^{-2}\vartheta_i\le4\), and the Bessel first terms give \(p_1(s)\ge e^{-6}/2\). In particular, our designated \(a\) remains physically nonzero with a uniform normalized coefficient. We have not replaced \(B\) by a convenient artificial feature target.

For completeness, the accepted full-spectrum near-pole interface can be applied directly as follows. Its exterior zero corresponding to \(k\) is \(z_k\), and \(\delta_k=|z_k|^2-1\). In its background sum \(b_k\), separate the term at \(a\) and cut the remaining indices at \(J=\lfloor\log q\rfloor\). For \(\|\ell\|_\infty\le J\), \(\ell\ne a\), the common dual constant and \(t_k=O(q^{-2})\) give separation comparable to \((1+\|\ell\|)^{-2}\); the Bessel second moment bounds the resulting weighted sum. For the remaining background indices, inverse separation is \(O(q^2)\) and the mass beyond \(J\) has a factorial tail. Hence uniformly over the selected members,

\[
 b_k=\frac{p_a}{1-\zeta_k\overline{\zeta_a}}+O(1).
\]

The accepted zero formula, its factorial remainder, and (21) consequently give

\[
 \delta_k\asymp p_k t_k^2,\qquad
 |z_k-\zeta_k|=O(p_k)=o(t_k),\qquad
 \frac{\|B_{\rm phys}(z_k)\|}{V}\ge\frac{c}{t_k}.
 \tag{22}
\]

For the last estimate, the term \(v_a/(1-z_k\overline{\zeta_a})\) dominates: all other physical characters stay a fixed positive distance away by the same dual inequality on bounded differences, so their combined vector has norm \(O(V)\). This also controls possible cancellation between physical outputs.

Equations (12), (20), and (22) imply \(N\delta_k\le C\), with constants independent of \(N\) and of the choices permitted by An's construction. The true Hardy tail lower bound (full-spectrum equation (7)), keeping only this one actual exterior zero, gives

\[
 \frac{D_N^2}{V^2}
 \ge c\,\delta_k(1+\delta_k)^{-N}t_k^{-2}
 \ge c' p_k=\frac{c'q^4}{N}.
 \tag{23}
\]

We used \((1+\delta_k)^{-N}\ge e^{-N\delta_k}\ge e^{-C}\). Since \(q\sim M_N/2\), (23) proves the lower half of (3). Every construction began with the prescribed integer \(N\); no favorable subsequence of label counts was selected. The already accepted common upper bound proves the other half. Taking one sufficiently large \(N\) supplies a member and proves nonemptiness. \(\square\)

## 8. What has changed, and the first missing statements elsewhere

| Question | Previously available | Added here | Remaining |
| --- | --- | --- | --- |
| Fixed-family supremum, sigma = 2, geometry (1), small common kappa | Common upper bound and subsequence peaks | Both sides of (3) at every sufficiently large integer, with explicit common \(\kappa_*\) | No gap in this displayed subdomain after independent acceptance |
| Fixed-family supremum, sigma > 2 | Accepted matching continuum in `general_sigma_v02.md` | No alteration | Other legal frozen tuples retain their existing status |
| Prescribed radical critical constant | Exact arithmetic reduction and finite certified information | No alteration | \(\inf_QQ^2d(Q)>0\) or its negation remains unproved |
| Prescribed radical valleys | Lower logarithmic exponent in \([3/2,2]\) | No alteration | Accurate exponent and matching envelope remain unproved |

For a tuple at sigma = 2 with a larger required \(\kappa\), the first unavailable assertion in this particular construction is the uniform inequality

\[
 \inf_{0\ne h\in\mathbb Z^2}\|h\|_\infty^2
 \|h\cdot(x_N,\theta_N-x_N)\|\ge\kappa
 \quad\text{for some permitted }x_N\text{ at every required scale}.
 \tag{24: unproved outside (1)}
\]

The explicit transfer proved only (9). Equation (24) is a sufficient missing step of this route, not a necessary condition for the original family problem and not a newly imposed contract obligation. Tuples not containing the geometry of section 5 require their own same-domain physical construction as well. In particular, the theorem does not classify every nonempty legal tuple.

There is no new finite-height scan in this packet. The small exact certificate checks the rational constants and byte bindings only. The infinite arithmetic guarantee comes from An's quantitative subtree theorem plus section 3; the all-integer rate comes from sections 4--7 and the already accepted full-spectrum interface.

## 9. Frozen evidence and handoff

The companion `sigma2_manifest_v01.json` binds this file, `sigma2_source_audit_v01.md`, the exact constant checker and its output, and all reused local dependencies by SHA-256. The author is `/root/radical_arithmetic`. Acceptance remains pending; no original ledger or accepted file was modified. Reviewers should independently check: the quantitative rather than qualitative use of An's result; the all-denominator bound (14); the determinant-one transfer and the zero-denominator exclusion; unchanged physical geometry and the actual coefficient (21); and the order of the fixed-parameter/all-integer/supremum quantifiers.
