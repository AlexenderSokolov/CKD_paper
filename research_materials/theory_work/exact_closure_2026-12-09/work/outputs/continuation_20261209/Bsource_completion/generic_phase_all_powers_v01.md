# Generic physical phases at all sublinear powers for arbitrary actual metrics

Author `/root/research_source_04`. Candidate for the source parts of B3.3-paths, B3.4 and B3.6. Fix a compact finite-frequency conservative real AR(2), an actual SPD metric and one connected orbit closure $X=\mathbb T^r$ in its natural phase representation, with step $\omega$ dense on $X$. The state map $z(v)$ and true next-slot map $y(v)=Bz(v)$ are finite real trigonometric polynomials. Assume $y$ is not identically zero. Changing the start $v\in X$ chooses its actual allowed adjacent initial pair on this one closure and keeps all dynamics, amplitudes and the metric fixed. Assume $\log\Psi(Q)=o(Q)$, where $\Psi(Q)=\max(1,\max_{0<|n|_1\le Q}|1-\chi_n(\omega)|^{-1})$. This includes every fixed polynomial inverse-divisor bound.

**Theorem.** There is a fixed proper real analytic zero set $Z\subset X$, possibly empty, of Haar measure zero, such that for each initial phase outside $Z$ every integer path $\log T\ll L_T\ll T$ gives $\|r_{T,\mathrm{src}}^{(L_T)}\|\to\infty$ at all late slots. In particular every fixed $c>0$, $0<\beta<1$ is covered on $\lfloor cT^\beta\rfloor$. The same $Z$ works for every such schedule. This includes arbitrary fixed actual metrics, signed labels, and any finite number of continuous frequencies under the stated arithmetic hypothesis. The exceptional phases are not classified by this result. For nonzero averaged marked entrance as defined below one can take $Z=\varnothing$.

The proof identifies $Z$ through one integral eigenfunction, the rotation cohomological inverse, and a reduced self-adjoint resolvent. It does not choose a new initial phase along the sequence of observed slots.

## 1. Uniform normalized transfer for an arbitrary positive kernel

Use $w(v)=G^{1/2}z(v)$, $u(v)=\|w(v)\|^2$, $k(d,v)=\exp(-\|w(d)-w(v)\|^2/2)$ and $h(v)=e^{-u(v)/2}y(v)$, with $dm$ Haar probability. We have $a\le k\le1$ on the real torus for some fixed $a>0$; bilinear continuation is analytic in a complex neighborhood of the torus. The positive $A_N(x)$, physical $B_N(x)$ and identity
$$
 (-1)^L r_{T,\mathrm{src}}^{(L)}=e^{u(v_T)/2}[x^L]B_N(x)/(1+x)
$$
are exactly equations (1)–(2) of `all_powers_weak_metric_v01.md`, justified there by subset expansion. Its original shape updates are $U_j f=f+xk(\cdot,v_j)f(v_j)$. Here we prove the required arbitrary-metric, small-$x$ estimates for the initial-shape functional, in place of the near-constant-kernel contraction in that paper.

For a block of $m$ sites write $U=U_{j+m-1}\cdots U_j$ and $F_U(\mu)=\mu U/\mu(U1)$, acting backwards on terminal measures of mass one on $X$. The numerator is the functional $f\mapsto\mu(Uf)$. At real activity $r>0$, for $f$ complex with $\|f\|_\infty\le1$ the positive block satisfies
$$
 \sup U1/\inf U1\le1/a,\qquad
 \operatorname{osc}(Uf/U1)\le 2(1-\delta_r)^m,\qquad
 \delta_r=ra^2/(1+ra^2).                                        \tag{1}
$$
The first inequality follows by changing only the last endpoint edge of each subset, including the empty subset. At each forward step the new normalized shape ratio is a convex combination of its old value at the query and at the current source, with mass at the latter at least $\delta_r$. Subtract the common mass there to get the oscillation contraction. For any real probability measure $\mu$, the derivative of $F_U$ in a complex signed measure $\eta$ is evaluated on $f$ by
$$
 (D F_U(\mu)\eta)(f)=
 \frac{\eta\big((U1)[\,Uf/U1-F_U(\mu)(f)\,]\big)}{\mu(U1)} .
$$
The absolute oscillation about the average is bounded by (1), so its operator norm in total variation is at most $2a^{-1}(1-\delta_r)^m$. Choose $K$ fixed sufficiently large and $m=\lceil K/r\rceil$ so this bound is $<1/4$ for every small $r>0$.

We detail why this block bound yields a fixed complex sector/phase strip. Work in coordinates with all real query and site positions translated by the same complex displacement $\xi$; evaluation Dirac masses remain at their real base coordinates while tests and kernels are shifted. For $x=r e^z$ near $r$ and $\xi$ near its real part, each one-step operator differs from the positive baseline by at most $C r (|z|+|\operatorname{Im}\xi|)$ in sup-to-sup norm, and has norm at most $1+Cr$. For each positive real center $r$ the integer $m=\lceil K/r\rceil$ is held fixed throughout its entire complex $z$-disk; there is no analytic differentiation of an integer block length. For every block of length $j\le m$, telescoping gives
$$
 \|U-U^{\rm re}\|\le C_K(|z|+|\operatorname{Im}\xi|),\qquad
 \|U\|+\|U^{\rm re}\|\le C_K .                                  \tag{2}
$$
Here and below $K$ is fixed once; constants may depend on $a,K$ and the phase map. The real baseline uses the real phase displacement and activity $r$. Its unnormalized $U^{\rm re}1$ is at least 1 pointwise. Consequently on a sufficiently small fixed total-variation neighborhood of the real probabilities in the affine space $\mu(1)=1$, all scalar denominators have real part at least $1/2$ and norm bounded by $C'_K$. The displayed quotient derivative (or differentiating numerator and denominator separately) differs from the baseline derivative at a neighboring probability $\mu_0$ by at most $C''_K(\|\mu-\mu_0\|+|z|+|\operatorname{Im}\xi|)$. This follows by subtracting products of uniformly bounded linear maps and scalar inverses bounded by 2.

Choose the neighborhood radius arbitrarily small, then phase and relative-activity widths sufficiently small, to make the derivative norm at most $1/2$ for each complete $m$-block. The neighborhood of the convex probability set is convex. The displacement of $F_U(\mu_0)$ from the real probability $F_{U^{\rm re}}(\mu_0)$ is $O_K(|z|+|\operatorname{Im}\xi|)$ by (2). Thus complete blocks preserve the neighborhood and contract differences there by $1/2$. A final incomplete block starting at the terminal real evaluation also enters the neighborhood by (2), after shrinking those two widths. Grouping the common initial section in complete blocks and bounding the two possible remaining terminal measures this way proves an infinite-future normalized functional $\lambda_v$ and finite-terminal error $O(e^{-bNr})$ for some $b>0$. These estimates hold for the supremum norm of bounded tests. For complex phase displacement the measures in this assertion live in the translated-coordinate convention, so analyticity is asserted for evaluations on analytic tests. For real phases and complex activity they lie arbitrarily close in total variation to the set of real probabilities, uniformly in $v,r$, by choosing the relative-activity sector sufficiently narrow. The scalar normalizers compose multiplicatively. Each block's complex normalizer stays in a bounded right half-plane bounded away from zero, hence summing its chosen logs gives an analytic branch of $\log A_N(r e^z)$ of absolute value at most $C_K(1+Nr)$ on a common relative-activity disk. Terminal evaluation against $h$ gives $B_N(x)/A_N(x)=\lambda_v h+O(e^{-bNr})$ there. All estimates apply to fixed translated angles uniformly on a small positive width independent of $r$.

## 2. The mean of the limiting functional and its first-order correction

We now keep absolute real query coordinates when averaging over $v$. For analytic tests $f$ define $R_f(v,x)=\lambda_v f$ and $D_x(v)=\lambda_{v+\omega} k(\cdot,v)$. Evaluation on analytic tests is analytic in phase and activity, locally uniformly from finite histories using the previous block estimate. This also holds with an independent complex parameter $u$ in tests $f_u=k(\cdot,u)$ on a smaller fixed product strip: shifting all query points by the complex displacement of $v$ only evaluates the analytic test at the shifted query and at its independently prescribed parameter $u$. For real phases define the bounded measure $\bar\lambda_x$ by $\bar\lambda_x f=\int_X R_f(v,x)\,dm(v)$. Integration is well defined first for continuous tests (uniform weak convergence of finite continuous evaluations) and gives a bounded functional. For real $x$ it is a probability. For complex $x$ in a suitably small sector it is close on each fixed positive continuous test to real probability values, by §1.

The first step of the exact backward update gives
$$
 (I-S)R_f=xD_x(f-R_f),\qquad (Sb)(v)=b(v+\omega).                \tag{3}
$$
In particular the right-hand side divided by $x$ has zero mean. Denote by $D_\omega$ the centered inverse of $I-S$. Dividing its nonconstant Fourier modes by $1-\chi_n(\omega)$ gives a bounded map on analytic supremum norms from any fixed phase strip to any strictly smaller one: for every width loss $\delta>0$, the required Fourier sum is bounded by a constant times $\sum_{n\ne0}\exp(-\delta|n|_1)\Psi(|n|_1)<\infty$. Thus
$$
 B_{x,f}=D_\omega[D_x(f-R_f)],\qquad R_f=\bar\lambda_x f+xB_{x,f}. \tag{4}
$$
For each fixed analytic $f$ the centered $B_{x,f}$ is uniformly bounded on a smaller strip. The same holds jointly for the parameterized kernel tests above, as the inverse acts only on the initial-phase variable. Set $C_x(u)=B_{x,k(\cdot,u)}(u+\omega)$. Then $D_x(u)=\bar\lambda_x k(\cdot,u)+x C_x(u)$. Integration of (3) and substitution of (4) give an exact first-order balance, with the symmetric Gaussian integral operator $Kf(d)=\int k(d,v) f(v)\,dm(v)$ and $d_x=\bar\lambda_x K1$:
$$
 \bar\lambda_x(Kf)-d_x\bar\lambda_x f=x E_{x,f},\qquad
 E_{x,f}=\int_X\big[D_x B_{x,f}-C_x(f-\bar\lambda_x f)\big]\,dm. \tag{5}
$$
The right-hand coefficient is uniformly bounded for each such test, also for complex small activities in the fixed sector. Only a fixed finite number of analytic strip losses is used.

The compact self-adjoint $K$ on $L^2(m)$ has a strictly positive real top eigenfunction $\phi$ and simple positive top eigenvalue $d_0>0$. Indeed a maximal Rayleigh quotient is attained by compactness and positivity; replacing an eigenfunction by its modulus only increases the quotient. The positive kernel makes a nonnegative eigenfunction strictly positive everywhere after applying $K/d_0$. Comparing the maximum ratio of two positive eigenfunctions forces proportionality, because the kernel is strictly positive everywhere; a sign-changing real eigenfunction for the same maximum cannot achieve equality under the modulus replacement. This also proves simplicity on the complexification. Normalize $\int\phi\,dm=1$. The eigenfunction is analytic by the query smoothing of $K$. Write $\lambda_0(f)=\int\phi f\,dm$.

For real $x\downarrow0$, every weakly convergent subsequence of probabilities $\bar\lambda_x$ has limiting mass one. Equation (5) on analytic tests gives for its limit $\mu$ the equation $\mu K=d\mu$, $d=\mu K1>0$. By uniform density of trigonometric polynomials this holds on continuous tests. Symmetry gives the strictly positive continuous density $d^{-1}\int k(\cdot,v)\,d\mu(v)$, and it must equal $\phi$ (testing against $\phi$ gives $d=d_0$, then use simplicity). Hence $\bar\lambda_x\to\lambda_0$. The real $R_f$ converge uniformly in phase to $\lambda_0 f$ by (4), and $D_x(v)\to D_0(v)=\lambda_0 k(\cdot,v)>0$ uniformly by the corresponding kernel-test identity. For kernel-test families weak convergence is uniform on a compact analytic parameter set by uniform continuity and a finite parameter net.

All the above analytic families are uniformly bounded on fixed strips. Normal-family compactness, uniqueness from the real phases and, for kernel tests, the same argument in both variables, upgrade the real-activity limits to uniform convergence on narrower closed phase strips. Consequently (4) and its Fourier inverse show along real $x\downarrow0$ that
$$
 B_{x,f}\longrightarrow B_{0,f}=D_\omega[D_0(f-\lambda_0 f)],\qquad
 C_x(u)\longrightarrow C_0(u)=B_{0,k(\cdot,u)}(u+\omega).
$$
This uses one additional fixed strip loss for the cohomological inverse. In particular $E_{x,f}\to E_{0,f}$ in (5), with $E_{0,f}$ obtained by inserting these limits. This conclusion concerns real activities; the needed complex bounds follow separately from (5).

Apply (5) to $\phi$. Shrink the admissible complex sector so that for real phases $\operatorname{Re}\bar\lambda_x\phi\ge\frac12\min_X\phi>0$, using the total-variation neighborhood from §1. Since $K\phi=d_0\phi$, this shows $|d_x-d_0|\le C|x|$ throughout that sector. If the physical vector has $\lambda_0 h=0$, solve $(K-d_0)f=h$ coordinatewise with $\lambda_0 f=0$. This solution exists in $L^2(m)$ by the self-adjoint spectral gap at the simple nonzero top eigenvalue. It is analytic because $f=(Kf-h)/d_0$ and $Kf$ is analytic in the query angles (compactness and bounded analytic kernel). Then (5) gives
$$
 \bar\lambda_x h=(d_x-d_0)\bar\lambda_x f+xE_{x,f}=O(|x|)
$$
also in the complex sector. Along real $x\downarrow0$, $\bar\lambda_x f\to0$, whence $\bar\lambda_x h/x\to E_{0,f}$. By (4) the true entrance has the uniform real small-activity expansion
$$
 R_h(v,x)=x\,[\,W(v)+o(1)\,],\qquad
 W(v)=E_{0,f}+D_\omega[D_0 h](v),                                \tag{6}
$$
and has complex-sector bound $R_h=O_\alpha(|x|)$ on real phases (constants may depend on the entire fixed system). The analytic vector $W$ cannot be identically zero, since $(I-S)W=D_0h$, $D_0>0$ and $h$ is not identically zero. A nonzero analytic scalar coordinate has a zero set of Haar measure zero on a connected torus. For instance one may prove this by induction on dimension using the power series in one coordinate: the exceptional base points where the entire one-variable analytic slice vanishes lie in the zero set of at least one non-identically-zero Taylor coefficient, while every other slice has a one-dimensional zero set of measure zero. Thus the common zero set of $W$ is proper and has measure zero. For $v$ outside it, some fixed physical coordinate has magnitude at least $c(v)x$ for real small $x$.

If $\lambda_0 h$ is a nonzero vector, the earlier uniform limit from (4) gives an entrance coordinate bounded away from zero at every initial phase. In this case take $Z=\varnothing$ and use the uniformly bounded complex-sector entrance from §1. In the zero-mean case take $Z=\{W=0\}$ from (6). Cauchy's estimate in a fixed centered disk of relative log activity bounds the log-activity derivative of the entrance by $O(x)$ or $O(1)$, respectively. The lower estimate need hold only at the fixed real initial phase, which is the same in every slot.

## 3. Return to the signed finite coefficient

The successful-flank block estimate (6) of `all_powers_weak_metric_v01.md` for the entire characteristic circle uses only the Gaussian edge lower bound and boundedness of the physical first mark. It applies without a small-metric assumption. The mean-$L$ positive optimizer satisfies $x\asymp L/N$ by the single-site odds, and $V\asymp Nx$ by that characteristic bound and the uniform log-analytic derivative bound $O(1+Nx)$ of §1. At the given $v\notin Z$, choose a coordinate with the preceding real entrance lower bound. Its finite-activity signed saddle extraction is exactly the argument of §§4–5 of the same paper: normalized terminal error $O(e^{-bNx})=o(x)$, common relative-activity disk with derivative $O(x)$ in case (6) or $O(1)$ for a nonzero mean, and the exponentially suppressed far arc since $\log T\ll L$. This gives a relative coordinate equivalent with scalar multiplier $R_h(v,x)/(1+x)$ in that coordinate. The lower bound for its magnitude is at least a constant depending on the fixed phase times $x\, A_N(x)x^{-L}/\sqrt L$, and $A_N(x)\ge1$. That lower bound tends to infinity, proving the claimed physical all-slot result.

This theorem leaves the analytic exceptional phases in (6) open for general metrics. Finite disconnected components require a componentwise nonvanishing check to conclude that the common zero set there has measure zero. The separate weak-metric rotation result removes exceptional phases for its explicit two-output family. This manuscript makes no assertion about a system whose arithmetic fails the stated condition.
