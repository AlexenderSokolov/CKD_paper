# A3.4. Continuous exclusion on the remaining compact interval

Author **/root/review_aexp_high**. For every fixed \(\lambda\in[1.012,1.0527]\), the actual one-pass source for \(B=(1+\lambda,-\lambda),Z_1=(\lambda,1), G=(2\log 2/5)I\), zero initialization and unit gain has both \(|r_i|/\lambda^{i+1}\) and \(|r_i|\) unbounded. This statement covers every tie and common-trace candidate in that interval. The argument uses a necessary bound on the physical Gaussian masses; it does not locate zeros of normalized trace functions.

## A physical necessary inequality

Keep \(h=\log\lambda,\ a=(2\log2/5)(1+\lambda^2),\ q_i=\lambda^{i-1},\ b_i=r_i e^{-a q_i^2/2}\). The finite rows in these units are exactly
\[
    b_i=Y_i-\sum_{j<i}G_{ij}b_j,\qquad
    Y_i=\lambda^2 q_i e^{-a q_i^2/2},\qquad
    G_{ij}=e^{-a(q_i-q_j)^2/2}.
    \tag{1}
\]
The diagonal coefficient before solving this row is one. Suppose some fixed trajectory has bounded relative residuals. In the shifted Gram proof of `theorem_v1.md`, allow \(h\le.052\) and keep \(B_0=2.3,\;q_m\ge B_0/\sqrt h\) at the first crossing. Take \(\eta=\lambda^{\lfloor\log(1.99)/h\rfloor}\), \(A=a\eta/2,\;\beta=a(\eta-1)/2\). The wider range gives \(\eta>1.888,\ .52<A<.59,\ .245<\beta<.29\). The hypothesized bounded relative error still makes \(z_i=b_i e^{\beta q_i^2}\) square summable since \(\eta<2\). For \(d=hq_m\) the Fourier-window prefactor \(4(1-\pi^2/12)/\sqrt{4\pi A}>1/4\). Its exponent \(4/(Ad^2)\) is less than \(1.46/h\). The removed operator norm is at most \((1+9/d)e^{-1.94/h}\); use \(.9(.52)(.888)^2(2.3)^2>1.94\) and the remaining one tenth Gaussian for both Schur sums. We have \(8(d+9)e^{-(1.94-1.46)/h}<1\), so the truncated inverse costs at most \(8d e^{1.46/h}\). The same forcing, prefix and energy estimates apply since \(\|BG^{-1/2}\|_F<10,\ \lambda<1.054\). In particular the pointwise forcing-square majorant \(10e^{-Aq_n^2}\) still holds. Now \(\beta q_m^2<1.71/h\), giving
\[
 \|z\|_2\le810 h^{-2}e^{3.17/h}\le e^{3.83/h}.
\]
The last logarithmic prefactor times \(h\) is increasing on this range and is below .66 at .052. Consequently bounded relative errors on this fixed system imply for every slot
\[
       q_i^2h\ge36 \quad\Longrightarrow\quad
       |b_i|\le e^{(3.83-.245\cdot36)/h}<3\cdot10^{-42}.
       \tag{2}
\]
The bound is independent of the unknown relative supremum. Equation (2) concerns actual knots of a single trajectory and follows from an infinite square-summable inverse, so a finite violation suffices to disprove boundedness at that \(\lambda\).

## Finite rows at real parameters

The point engine `mesh_prefix.c` evaluates (1) on the integer grid of step \(S^{-1}=2^{-256}\). Its inputs are exact dyadic \(\lambda\). The following stability estimate prevents amplification of its row residuals. For the real lower triangular system \(\sum_{s\le i}G_{is}e_s=E_i\), set \(E_0=0\). Subtracting adjacent rows gives
\[
 e_i=E_i-E_{i-1}+\sum_{s<i}(G_{i-1,s}-G_{i,s})e_s.
\]
All coefficients in this last sum are nonnegative. Each column of the strictly lower triangular coefficient matrix has sum at most one by telescoping from \(G_{ss}=1\). For the first \(T\) slots the matrix is nilpotent, so the \(\ell^1\) norm of its inverse after subtraction from the identity is at most \(T\). Therefore on this prefix
\[
       \max_i |e_i|\le 2T^2\max_i |E_i|.
       \tag{3}
\]

For clarity, these are the absolute error bounds for the C evaluation:

* The code checks all computed \(|\widetilde b_i|\le10,\ T\le410\) and computed \(q_T\le119\). All exact sampled parameters also have \(q_T<120\) by the cell inequalities below. The floor multiplication of \(q\) incurs at most \(Tq_T/S<50000/S\) error by forward summation. The constant \(a/2=\log(2)(1+\lambda^2)/5\) differs from its grid version by less than \(4/S\). The exact input of each Gaussian exponential differs from its grid input by less than \(10^8/S\) by the difference-of-squares identity. Inputs are nonnegative, so the exponential of the negative input is 1-Lipschitz.
* For a grid argument \(x\ge160\) the routine returns zero with error below \(e^{-160}\). For smaller inputs it decomposes \(x\) into its integer part, three 16-bit fractional chunks and a remainder \(0\le v<2^{-48}\). Lookup tables supply approximate exponentials of the first four pieces. Their base integers are the floors of \(S e^{-1},S e^{-2^{-16}},S e^{-2^{-32}},S e^{-2^{-48}}\). The driver verifies each with two consecutive rational alternating exponential sums. It verifies the \(\log2\) base using the atanh series with argument \(1/3\). The total error after at most 65535 repeated multiplicative floors in each table is at most \(2\cdot65535/S\), since the factors have modulus at most one. The remaining factor uses \(1-v+v^2/2-v^3/6\), with analytic error at most \(2^{-192}/24\) and rounding less than \(5/S\). Including the table products and input perturbation, each absolute kernel error is less than \(2^{-194}\). The exponent ranges and the fixed limb extraction used by the C code are checked in the implementation (64-bit GMP number limbs).
* Using \(q_i<120,\lambda<1.054\), fewer than 410 terms, and the computed magnitude bound 10, the residual of every *exact real row* at the computed mass vector has modulus \(<2^{-180}\). This includes the Gaussian source factor \(\lambda^2 q_i<140\), the \((T+2)/S\)-order product floors and the rounded source prefactor. Equation (3) makes the output error smaller than \(3\cdot10^{-49}\) in every requested mass.

## Enclosures between sampled parameters

`compact.py` constructs adjacent closed rational cells \([l,r]\), \(w=r-l\). Each cell chooses the first \(n\) with \(l^{2(n-1)}(l-1)/l\ge36\). Since \(\log\lambda\ge(\lambda-1)/\lambda\), all six slots \(n,\ldots,T=n+5\) are eligible for (2) throughout the cell. In fact the same two earliest slots suffice in the completed certificate.

All the mass functions in (1) are entire in the parameter, with \(a(z)=(2\log2/5)(1+z^2)\). Put \(d_0=\min((l-1)/4,\ .45/T)\). At complex distance at most \(d_0\) from a real center in the cell, \(\Re z>1,\ |\arg z|\le d_0,\ |\arg(z-1)|\le\arcsin(1/4)<.253,\ |\arg a|\le2d_0\). For \(i>s\),
\[
    q_i-q_s=z^{s-1}(z-1)(1+z+\cdots+z^{i-s-1}).
\]
The geometric sum lies in the cone of its individual terms, of width at most \((i-s-1)d_0<\pi\). Hence the argument of the exponent \(a(q_i-q_s)^2/2\) is bounded by \(2(T-2)d_0+.506+2d_0<\pi/2\). The bound \(2T d_0\le.9\) works for the source exponent. All exponential factors have modulus at most one. The driver checks \((r+d_0)^{T+1}<500\). Row induction yields the uniform disk bound \(M=500\cdot2^{T-1}\).

In angular coordinate \(\lambda=(l+r)/2+(w/2)\cos\theta\), the mass is an even real periodic analytic function. On the strip \(|\Im\theta|\le\log\rho\), \(\rho=1+2d_0/w\), the complex parameter lies within \(d_0\) of its real counterpart, by \(|\cos(\theta+it)-\cos\theta|\le e^{|t|}-1\) for real \(\theta,t\). Therefore each complex Fourier coefficient is bounded by \(M\rho^{-|j|}\). Interpolating at the \(p+1\) angular nodes \(j\pi/p\) aliases each real cosine to a cosine of degree \(\le p\) with the same values; all cosines of degree \(\le p\) are unchanged. Each higher term introduces at most twice its cosine coefficient in uniform error. The degree is chosen by the exact check \(4M\rho^{-p}/(\rho-1)<10^{-45}\).

The driver approximates the phases on a \(2N\)-point circle via an exact Machin enclosure of \(\pi\), rational alternating Taylor at \(\pi/N\), and rounded integer complex multiplications. Each step has unit-direction error \(<5/S\) and each product-rounding error \(<2/S\). At \(j<2N\) the error is at most \(7j(1+5/S)^j/S<16N/S<10^{-64}\) for every used grid. Real values of \(\lambda\) are replaced by exact dyadics differing by \(<10^{-67}\) since all cell widths are \(<.001\).

For the resulting node perturbation, differentiate (1) at a real parameter on this tiny enlarged cell. We have \(q_i<120\) from \(r^{T-1}<110\), \(q'_i<50000\), \(|G'_{is}|<8\cdot10^6,\ |Y_i'|<10^9\), and \(|b_i|<10\) by the projection energy. This bounds the forcing of the differentiated triangular system by \(10^{11}\). Applying (3) bounds all \(|b'_i|\) by \(2(410)^2 10^{11}\). Consequently each sample differs from the exact value at its nominal angular node by \(<10^{-48}\), including the C point error.

The cosine coefficients of the unique degree-\(p\) interpolant are exactly those of DCT-I with half-endpoint sample weights and half-endpoint frequency weights. Rounded cosine and grid mass inputs make each stored coefficient differ by \(<3\cdot10^{-48}\) (the quadrature weights in any one coefficient have total magnitude at most two). The one fixed-point coefficient floor costs \(1/S\), included here. As \(p<240\), adding the analytic truncation bound gives total uniform discrepancy **less than \(10^{-44}\)** for each computed real trigonometric polynomial.

To test the resulting real-parameter intervals, the driver divides \([0,\pi]\) into \(g\) equal subintervals. At each midpoint \(c\), computed phases enclose the derivatives of \(P(\theta)=\sum a_k\cos(k\theta)\). For \(m\ge1\) the following lower bound is used throughout that full closed subinterval:
\[
 |P(c)|-\sum_{j=1}^{m-1}|P^{(j)}(c)|\frac{\delta^j}{j!}
       -\frac{\delta^m}{m!}\sum |a_k| k^m,\qquad
 \delta=\frac{11}{7g}>\frac{\pi}{2g}.
\]
The code rounds the center modulus down, derivative moduli up, includes \(10^{-64}\sum |a_k|k^j\) for the phase error, and rounds each Taylor error up in units of \(1/S\). It tests \(m=1,\ldots,9\) and covers each subinterval whenever at least one of the six actual prefix slots has a computed-polynomial lower bound above \(10^{-41}\).

## Result and reproduction

The run `python3 -B compact.py --workers 5` used **83 contiguous rational cells**, 7339 real prefix evaluations, polynomial degrees 55–132, and **14512** complete angular subintervals. All were certified. The lowest reported outward floor in units of \(10^{-45}\) was 200233958, hence the worst certified physical mass magnitude exceeds \(2.00\cdot10^{-37}\) even after subtracting the uniform \(10^{-44}\) discrepancy. There were 14358 subintervals certified by slot \(n\) and 154 by slot \(n+1\). Absolute values are tested; a switch of witness slot across subintervals is allowed in (2). The log records the exact rational endpoints, prefix rows, degree, witness-slot counts and lower floor for every cell. All endpoint tests are inclusive.

For **each fixed** parameter in this compact domain a true slot violates (2). The contradiction proves relative unboundedness for that fixed parameter; the positive labels \(\lambda^2 q_i>1\) give absolute unboundedness on the same subsequence. No claim about divergence on every large integer is needed on the compact bridge.

The exact inequality \(1.012<e^{.012}\) gives overlap with `theorem_v1.md`. The right endpoint \(1.0527\) is in the separately certified interval for bands 11–13, which connects with the earlier tenth and higher-parameter results. Thus the new two proofs eliminate the former expanding gap. Combining them with the previously accepted higher-parameter classification leaves the unique expanding common-success parameter \(\lambda_\star\in(1.743,1.744)\). Higher-parameter source conclusions, their ties and the separate branches \(\lambda\le1\) retain their original proof dependencies. The full parent classification requires independent reviews of the new results and the assembled scope.
