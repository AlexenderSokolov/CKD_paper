# General all-depth propagation of local defects in second-order CKD

Date: 2026-12-12. New analytic result. This document proves general finite-prefix and all-depth propagation bounds, then connects them to arithmetic precision. See [the project explanation](00_README.md), [the specified arithmetic](02_roundoff_and_range.md), and [the proof review](05_PROOF_REVIEW.md).

## 1. Fixed-prefix definitions, norms, and the actual readout

Fix an integer T >= 1. Let K be a real symmetric positive semidefinite T by T matrix with every entry strictly positive. Write

$$
\kappa_t=K_{tt}>0,\quad S=\operatorname{diag}(\sqrt{\kappa_t}),\quad
R=S^{-1}KS^{-1},\quad C=\operatorname{tril}(R),\quad N=C-I.
$$

Then R is positive semidefinite, R_tt = 1, and 0 < R_ts <= 1. The physical source matrix is

$$
Q=\operatorname{tril}(K)\operatorname{diag}(\kappa)^{-1}=SCS^{-1}.
$$

For a T by d value array X define

$$
\|X\|_\kappa=\|S^{-1}X\|_F.
$$

All matrix spectral-norm bounds below also control multiplication of T by d arrays in Frobenius norm, without any extra output-dimension factor. The physical last-slot readout is

$$
\|X_T\|_2\le\sqrt{\kappa_T}\,\|S^{-1}X\|_F.
$$

The strict-past label array uses the available labels in slots 1 through T-1 and a zero placeholder in slot T. The fixed-point prediction depends only on the strict past. The zero placeholder is legitimate in every label norm appearing below.

Let the difference between an actual and ideal iteration obey

$$
d^{\ell+1}=Md^\ell+\delta_\ell,\qquad \ell\ge0.
$$

Here delta is the total local defect relative to the ideal layer map. It can include input and weight preparation, denominator preparation, and arithmetic. It can depend on the current computed state, have arbitrary signs, and need not be independent or mean-zero. With tildes denoting multiplication by S^{-1},

$$
\widetilde d^{\ell+1}=\widetilde M\widetilde d^\ell+\widetilde\delta_\ell.
$$

Repeated substitution gives the exact Duhamel identity, for every L >= 0,

$$
\boxed{\widetilde d^L=\widetilde M^L\widetilde d^0+
\sum_{\ell=0}^{L-1}\widetilde M^{L-1-\ell}\widetilde\delta_\ell.}
\tag{1}
$$

## 2. Gram conditioning and a terminal residual certificate

### Lemma 1

$$
C+C^*=I+R\succeq I,\qquad
\|C^{-1}\|_2\le2,\qquad \|I-C^{-1}\|_2\le1.
\tag{2}
$$

Proof. For every x,

$$
2\operatorname{Re}\langle Cx,x\rangle
=\|x\|_2^2+\langle Rx,x\rangle\ge\|x\|_2^2.
$$

Cauchy-Schwarz gives ||Cx|| >= ||x||/2. Let H = I - C^{-1}. Direct multiplication gives

$$
I-H^*H=C^{-*}(C+C^*-I)C^{-1}=C^{-*}RC^{-1}\succeq0.
$$

This proves both norm bounds. QED.

The normalized strict-past fixed point is

$$
C\widetilde V^*=(C-I)\widetilde Y,\qquad
\widetilde V^*=(I-C^{-1})\widetilde Y,
$$

so

$$
\boxed{\|V^*\|_\kappa\le\|Y\|_\kappa.}
\tag{3}
$$

### Lemma 2

Because H = I - C^{-1} is strictly lower triangular,

$$
\|e_T^*C^{-1}\|_2^2
=1+\|e_T^*H\|_2^2\le2.
\tag{4}
$$

For any candidate output Vhat, define the ideal normalized equation residual

$$
\mathfrak r=CS^{-1}\widehat V-(C-I)S^{-1}Y.
$$

Then

$$
\boxed{\|\widehat V_T-V_T^*\|_2
\le\sqrt{2\kappa_T}\,\|\mathfrak r\|_F.}
\tag{5}
$$

Indeed, the normalized output error is C^{-1} mathfrak-r and (4) controls its last row. These are fixed-point conditioning statements. They do not replace the local-defect convolution (1).

## 3. Source propagation: an explicit finite path sum

Here

$$
\widetilde M_{\rm src}=I-C=-N,\qquad N^T=0.
$$

Set rho = max_{s<t} R_ts <= 1; set rho = 0 if T = 1. Define b_0 = 1 and

$$
b_j=\rho^j\binom{T-1}{j}\quad(1\le j<T),\qquad b_j=0\quad(j\ge T).
$$

Then

$$
\boxed{\|\widetilde M_{\rm src}^j\|_2\le b_j.}
\tag{6}
$$

Proof. For j >= 1, each entry (N^j)_ts is a sum over strictly increasing paths with j edges. Every path weight is at most rho^j, and there are binomial(t-s-1,j-1) such paths. Thus

$$
0\le(N^j)_{ts}\le\rho^j\binom{t-s-1}{j-1}.
$$

The maximum row and column sums are each at most rho^j binomial(T-1,j). The bound ||A||_2 <= sqrt(||A||_1 ||A||_infty) proves (6). QED.

Define

$$
H_{T,L}(\rho)=\sum_{j=0}^{\min(L-1,T-1)}\rho^j\binom{T-1}{j},\qquad H_{T,0}=0,
$$

with the j=0 summand interpreted as 1. If ||delta_l||_kappa <= eta then

$$
\boxed{\|d^L\|_\kappa\le b_L\|d^0\|_\kappa+H_{T,L}(\rho)\eta,}
\tag{7}
$$

$$
\boxed{\|d_T^L\|_2\le\sqrt{\kappa_T}
\bigl[b_L\|d^0\|_\kappa+H_{T,L}(\rho)\eta\bigr].}
\tag{8}
$$

In particular,

$$
\boxed{H_{T,\infty}(\rho)=(1+\rho)^{T-1}\le2^{T-1}.}
\tag{9}
$$

The same path sum bounds the normalized slotwise maximum norm. Arbitrary defects generally have T steps of propagation memory. If the first-slot initial error and every first-slot local defect are separately known to vanish, the paths can be restricted to slots 2,...,T, yielding T-1 steps and the corresponding (1+rho)^{T-2} bound for T >= 2. The ideal zero-initialized T-1-layer termination does not by itself justify that additional assumption for arbitrary defects.

## 4. Matched-row all-depth theorem

Define

$$
Z_t=\sum_{s\le t}Q_{ts},\quad D=\operatorname{diag}(Z_t),\quad
Z_*=\max_{t\le T}Z_t,\quad \widetilde M=I-D^{-1}C.
$$

Positive weights and Q_tt = 1 imply Z_t >= 1. Set

$$
\boxed{r=1+\frac1{4Z_*},\qquad \beta=\frac r{1+r},}
\tag{10}
$$

$$
\boxed{P_T=\prod_{j=2}^{T-1}\left(1-\frac\beta{Z_j}\right)^{-1}.}
\tag{11}
$$

An empty product is 1. Define

$$
\boxed{C_T=\frac{20}{9}P_T\left(\sum_{s=1}^T Z_s^2\right)^{1/2},}
\tag{12}
$$

$$
\boxed{B_T=\sqrt T\,C_T
=\frac{20}{9}P_T\left(T\sum_{s=1}^T Z_s^2\right)^{1/2}.}
\tag{13}
$$

### Theorem 3

For every integer k >= 0,

$$
\boxed{\|e_T^*\widetilde M^k\|_2\le C_T r^{-k},\qquad
\|\widetilde M^k\|_2\le B_T r^{-k}.}
\tag{14}
$$

The full-matrix constant can alternatively be replaced by

$$
B_T^{\rm sharp}=\frac{20}{9}P_T
\left(\sum_{s=1}^T(T-s+1)Z_s^2\right)^{1/2}\le B_T.
\tag{15}
$$

For arbitrary local defects,

$$
\boxed{\|d^L\|_\kappa\le B_T r^{-L}\|d^0\|_\kappa
+B_T\sum_{\ell=0}^{L-1}r^{-(L-1-\ell)}\|\delta_\ell\|_\kappa,}
\tag{16}
$$

$$
\boxed{\|d_T^L\|_2\le\sqrt{\kappa_T}C_T
\left[r^{-L}\|d^0\|_\kappa+
\sum_{\ell=0}^{L-1}r^{-(L-1-\ell)}\|\delta_\ell\|_\kappa\right].}
\tag{17}
$$

Define the cumulative infinite-horizon gains

$$
\boxed{\mathcal G_{T,\infty}=B_T(4Z_*+1),\qquad
\mathcal G^{\rm out}_{T,\infty}=C_T(4Z_*+1).}
\tag{18}
$$

The infinity subscript refers to the layer horizon, not a change from the normalized 2/Frobenius state norm. If ||delta_l||_kappa <= eta, then for every L,

$$
\boxed{\|d^L\|_\kappa\le B_T r^{-L}\|d^0\|_\kappa+
\mathcal G_{T,\infty}(1-r^{-L})\eta,}
\tag{19}
$$

$$
\boxed{\|d_T^L\|_2\le\sqrt{\kappa_T}
\left[C_T r^{-L}\|d^0\|_\kappa+
\mathcal G^{\rm out}_{T,\infty}(1-r^{-L})\eta\right].}
\tag{20}
$$

## 5. Full resolvent proof of Theorem 3

### 5.1 The outer circle and the exact endpoint maximum

Let

$$
\mu_t=1-\frac1{Z_t}\in[0,1),\qquad d_t(w)=1-\mu_t w.
$$

Since Mtilde is lower triangular with diagonal mu_t and r mu_t < 1, its resolvent

$$
\mathscr R(w)=(I-w\widetilde M)^{-1}
$$

is analytic on a neighborhood of the closed disk |w| <= r. On |w|=r,

$$
|d_t(w)|\ge1-r\mu_t
=\frac{1-(r-1)(Z_t-1)}{Z_t}\ge\frac3{4Z_t},
$$

hence

$$
\boxed{|d_t(w)|^{-1}\le\frac43 Z_t.}
\tag{21}
$$

Set

$$
p_t(w)=\frac{w}{Z_t d_t(w)}
=\frac{w}{Z_t-(Z_t-1)w},
$$

$$
a_t(w)=1-p_t(w)=\frac{1-w}{d_t(w)}
=\frac{Z_t(1-w)}{Z_t-(Z_t-1)w}.
\tag{22}
$$

The following endpoint computation is essential; no lower bound on the real part of a Mobius variable is used. First,

$$
\begin{aligned}
r^2\mu_t
&\le\left(1+\frac1{4Z_*}\right)^2\left(1-\frac1{Z_*}\right)\\
&=1-\frac1{2Z_*}-\frac7{16Z_*^2}-\frac1{16Z_*^3}<1.
\end{aligned}
\tag{23}
$$

For w = r exp(i theta), x = cos(theta),

$$
|a_t(w)|^2=\frac{1+r^2-2rx}{1+r^2\mu_t^2-2r\mu_t x}.
$$

Its derivative with respect to x is

$$
-\frac{2r(1-\mu_t)(1-r^2\mu_t)}
{(1+r^2\mu_t^2-2r\mu_t x)^2}\le0.
$$

The maximum therefore occurs at w=-r, and

$$
\boxed{\max_{|w|=r}|a_t(w)|
=\frac{1+r}{1+r\mu_t}
=\left(1-\frac\beta{Z_t}\right)^{-1}.}
\tag{24}
$$

For completeness the positive-real endpoint satisfies

$$
|a_t(r)|=\frac{r-1}{1-r\mu_t}
=\frac{Z_t}{4Z_*-(Z_t-1)}<\frac13.
$$

### 5.2 The causal Gram induction

Choose unit vectors f_t in a Hilbert space such that R_ts = f_t^* f_s, and let P_t = f_t f_t^*. Complexify this space for complex w. Consider a scalar-output equation

$$
(I-w\widetilde M)x=b.
$$

Its t-th row is

$$
d_t(w)x_t+\frac w{Z_t}\sum_{s<t}R_{ts}x_s=b_t.
$$

Define u_0 = 0 and u_{t-1} = sum_{s<t} f_s x_s. Then

$$
x_t=\frac{b_t}{d_t(w)}-p_t(w)f_t^*u_{t-1},
$$

and therefore

$$
\boxed{u_t=(I-p_t(w)P_t)u_{t-1}+\frac{b_t}{d_t(w)}f_t.}
\tag{25}
$$

This is an exact induction, not a comparison recursion. An orthogonal projection gives

$$
\|I-p_t(w)P_t\|_2\le\max\{1,|1-p_t(w)|\}
=\max\{1,|a_t(w)|\}
\le\left(1-\frac\beta{Z_t}\right)^{-1}.
\tag{26}
$$

### 5.3 Resolvent entries and norms

The induction (25) gives Rscript_tt = 1/d_t. For s<t it gives exactly

$$
\mathscr R(w)_{ts}
=-\frac{p_t(w)}{d_s(w)}f_t^*
\left[\prod_{j=t-1}^{s+1}(I-p_j(w)P_j)\right]f_s,
\tag{27}
$$

where the product is ordered from the later index on the left to the earlier index on the right. For t=s+1 the product is the identity. Hence

$$
|\mathscr R(w)_{ts}|\le
\frac r{Z_t|d_t(w)||d_s(w)|}
\prod_{j=s+1}^{t-1}\left(1-\frac\beta{Z_j}\right)^{-1}.
$$

Every intermediate index belongs to {2,...,T-1}, so this product is bounded by P_T. Since r <= 5/4 and (21) holds,

$$
|\mathscr R(w)_{ts}|
\le\frac r{Z_t}\frac43Z_t\frac43Z_sP_T
\le\frac{20}{9}P_TZ_s.
\tag{28}
$$

The diagonal satisfies the same bound because 4/3 <= 20/9 and P_T >= 1. Thus

$$
\boxed{|\mathscr R(w)_{ts}|\le\frac{20}{9}P_TZ_s\quad(s\le t).}
\tag{29}
$$

Taking the last-row Euclidean norm yields C_T. Taking the Frobenius norm of the complete triangular resolvent yields B_T^sharp, which is no greater than B_T:

$$
\|e_T^*\mathscr R(w)\|_2\le C_T,\qquad
\|\mathscr R(w)\|_2\le\|\mathscr R(w)\|_F\le B_T^{\rm sharp}\le B_T.
\tag{30}
$$

### 5.4 Cauchy coefficients and cumulative defects

The Taylor coefficients of the analytic resolvent are Mtilde^k. Cauchy's coefficient formula gives

$$
\widetilde M^k=\frac1{2\pi}\int_0^{2\pi}
\mathscr R(re^{i\theta})r^{-k}e^{-ik\theta}\,d\theta.
$$

Using (30) proves (14). Substitution into (1) proves (16) and (17). Finally,

$$
\sum_{j=0}^{L-1}r^{-j}
=\frac{1-r^{-L}}{1-r^{-1}}
=(4Z_*+1)(1-r^{-L}),
$$

which proves (18)-(20). QED.

## 6. Explicit kernel-scale polynomial bounds

Define

$$
q_-=\min_{s\le t\le T}Q_{ts}\in(0,1],\qquad
q_+=\max_{s\le t\le T}Q_{ts}\ge1.
$$

Then

$$
1+(t-1)q_-\le Z_t\le1+(t-1)q_+\le q_+t.
\tag{31}
$$

For T>=2, using log(1+x)<=x and a decreasing-function integral,

$$
\begin{aligned}
\log P_T
&=\sum_{j=2}^{T-1}\log\left(1+\frac\beta{Z_j-\beta}\right)\\
&\le\beta\sum_{k=1}^{T-2}\frac1{1-\beta+kq_-}\\
&\le\frac\beta{q_-}\log\left(1+\frac{(T-2)q_-}{1-\beta}\right).
\end{aligned}
$$

Since beta <= 5/9, this gives, also for T=1 by the empty-product convention,

$$
\boxed{P_T\le\left[1+\frac94(T-2)_+q_-\right]^{5/(9q_-)}.}
\tag{32}
$$

Moreover,

$$
\sum_{s=1}^T Z_s^2\le q_+^2\frac{T(T+1)(2T+1)}6,
\tag{33}
$$

so

$$
C_T\le\frac{20}{9}P_Tq_+\sqrt{\frac{T(T+1)(2T+1)}6},
\tag{34}
$$

$$
B_T\le\frac{20}{9}P_Tq_+T\sqrt{\frac{(T+1)(2T+1)}6}.
\tag{35}
$$

Together with 4 Z_* + 1 <= 4 q_+ T + 1, this proves

$$
\mathcal G_{T,\infty}=O_{q_-,q_+}(T^{3+5/(9q_-)}),\qquad
\mathcal G^{\rm out}_{T,\infty}=O_{q_-,q_+}(T^{5/2+5/(9q_-)}).
\tag{36}
$$

These are sufficient bounds, with no optimality claim.

### Exponential kernel scale

For w_t = G^{1/2} z_t with max_t ||w_t|| <= A,

$$
1\le\kappa_t=e^{\|w_t\|^2}\le e^{A^2},
$$

$$
\boxed{e^{-2A^2}\le Q_{ts}
=e^{w_t^\top w_s-\|w_s\|^2}\le e^{A^2/4}.}
\tag{37}
$$

The lower bound follows from Cauchy-Schwarz. The upper bound follows from

$$
w_t^\top w_s-\|w_s\|^2
=\frac{\|w_t\|^2}{4}-\left\|w_s-\frac{w_t}{2}\right\|^2.
$$

Thus q_- = exp(-2 A^2), q_+ = exp(A^2/4) are valid common parameters for every such finite prefix. No invariance or frequency hypothesis is needed.

## 7. Closing a state-dependent local arithmetic contract

Suppose the exact and computed iterations both initialize at zero, and a specified implementation satisfies

$$
\boxed{\|\delta_\ell\|_\kappa
\le u\bigl(a+b\|\widehat V^\ell\|_\kappa\bigr)}
\tag{38}
$$

at every layer, with certified a,b>=0. This can include preparation and arithmetic errors. Let

$$
\sup_{\ell\ge0}\|V^\ell\|_\kappa\le\mathcal V.
$$

Let G be the cumulative full-state gain and Gout the cumulative normalized output gain. For matched-row use (18). For source one may use G=Gout=(1+rho)^{T-1}. If

$$
\boxed{ub\mathcal G<1,}
\tag{39}
$$

then every L satisfies

$$
\boxed{\|\widehat V^L-V^L\|_\kappa
\le\frac{u\mathcal G(a+b\mathcal V)}{1-ub\mathcal G},}
\tag{40}
$$

$$
\boxed{\|\widehat V_T^L-V_T^L\|_2
\le\sqrt{\kappa_T}\frac{u\mathcal G^{\rm out}(a+b\mathcal V)}{1-ub\mathcal G}.}
\tag{41}
$$

Proof. For finite L let E_L = max_{0<=j<=L} ||Vhat^j-V^j||_kappa. The local contract gives ||delta_l||_kappa <= u(a+b Vbound+b E_L), l<L. Convolution gives E_L <= u G(a+b Vbound+b E_L). Rearranging proves (40); substituting into the output convolution proves (41). All constants are independent of L. QED.

The fixed-point contraction and power bounds yield the directly usable amplitude choices

$$
\mathcal V=(1+B_T)\|Y\|_\kappa\quad\text{for matched-row},
\tag{42}
$$

$$
\mathcal V=(1+B_{\rm src})\|Y\|_\kappa,
\qquad B_{\rm src}=\max_{0\le j<T}\rho^j\binom{T-1}{j}
\quad\text{for source}.
\tag{43}
$$

For a desired physical last-slot arithmetic error epsilon_fp>0, a sufficient precision is

$$
\boxed{u\le\min\left\{\frac1{2b\mathcal G},
\frac{\varepsilon_{\rm fp}}{2\sqrt{\kappa_T}\mathcal G^{\rm out}(a+b\mathcal V)}\right\}.}
\tag{44}
$$

A constraint with zero denominator is omitted. For u=2^{-p}, this directly yields a sufficient mantissa length. The propagation always uses the ideal Gram matrix. The stored floating-point matrix need not itself preserve the exact Gram structure, provided its deviation is included in the certified local defect.

## 8. Depth and the physical prediction error

For zero initialization, matched-row exact finite-depth error satisfies

$$
\|V_T^L-V_T^*\|_2
\le\sqrt{\kappa_T}C_T r^{-L}\|Y\|_\kappa.
\tag{45}
$$

Thus a sufficient depth for epsilon_dep>0 is

$$
\boxed{L\ge\left\lceil\frac{\log_+(\sqrt{\kappa_T}C_T\|Y\|_\kappa/\varepsilon_{\rm dep})}{\log r}\right\rceil.}
\tag{46}
$$

When Y=0 the numerator is taken as zero. Since log r >= 1/(4 Z_*+1), this also gives an elementary conservative budget with denominator 1/(4 Z_*+1). Under common kernel scales it is O(T[log T+log(1/epsilon_dep)]), with label-scale logarithms retained.

Combining the sufficient depth and precision choices,

$$
\boxed{\|\widehat V_T^L-y_T\|_2
\le\|V_T^*-y_T\|_2+\varepsilon_{\rm dep}+\varepsilon_{\rm fp}.}
\tag{47}
$$

The first term is the established noiseless online prediction target; the second is finite-layer solution error; the third is implementation error. All are measured at the same actual last slot in physical output units.

## 9. Scope and provenance

The setup and defect accounting are consistent with the repository's existing finite-precision notes, but the matched-row outer-circle product argument above is an independent general derivation. The proof uses only finite-prefix positivity, a PSD Gram matrix, causal lower-triangular structure, and the specified common matched-row denominator. It makes no assumption about special frequencies, periodicity, harmonic separation, orbit averages, or particular rounding signs.

The existing repository references consulted were the consolidation file `research_materials/consolidation_2026-12-12/02_NOISELESS_GUARANTEES.md`, `research_materials/theory_work/2026-11-30/03_finite_precision.md`, and `research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/B3_matchedrow_residual_stability.md` at commit `8ba581570ae71d0e1644cdf8f48521382fa79854`. No assertion from their special-frequency portions is used in this proof.
