# Independent equation review: fixed-prefix physical depth classification, v01

Reviewer: `/root/review06_equations`. Date: 2026-12-10 UTC. **Verdict: ACCEPT, for every fixed finite prefix with nonnegative physical tolerance.** First invalid equation: none found.

The exact proof is `outputs/continuation_20261209/Bpropagation_run06/fixed_prefix_depth_classification_v01.md`, SHA-256 `0228b3596f0b4cfd84b9a9264e4d5e2535661bffe069c49b72e9ee48f7f07e3d`; author `/root@ckd-20261210-run06`. Its author manifest SHA-256 is `561257ba7fa26e27e30c78b2fc19a2773fe6d37af3f4e89c9fd41643cb1af65d`. I did not author or modify this proof, its formulas, its author checker or certificate. I wrote only this independent review and its separate checker.

The original questions are `B3.4` (SHA-256 `e3d939ad00a496b2f8b7da0af90dd1dab65b2b2b2e2aa8966f617de9ab03456d`) and `B3.6` (SHA-256 `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`). I checked the original B exact-depth task and the frozen B common protocol and sections 7.4/7.6. All author-manifest artifact hashes match. Acceptance of this fixed-T result does not close either parent or BP.2.

## 1. Protocol, fixed point and actual transient

The true real AR(2), adjacent states, actual SPD metric and labels y_t=x_(t+1) remain fixed. Q uses the source self-kernel in the denominator. Matched row divides both heads by the same Z_t including the diagonal. The label head reads only the strict past. The physical recurrence is exactly

    r^(L+1)=(I-A)r^(L)+D_A y,  r^(0)=y.

Since Q_tt=1, A=D_Z^(-1)Q and D_A=D_Z^(-1). Therefore A r*=D_Ay is equivalent to Qr*=y. Subtracting this fixed point gives r^(L)=r*+M^L(y-r*). This proves the opening identity with the actual vector w, rather than an arbitrary initial error. First-slot residual is y1 at every depth; at T=1 the whole classification is immediate.

Each lower-triangular source entry is strictly positive. Consequently Z1=1, Zt>1 for t>=2, and M has one simple eigenvalue zero plus positive eigenvalues strictly below one. Repeated positive diagonal entries are allowed, and no normality or diagonalizability is assumed. Zero labels at some or all slots do not invalidate this reduction.

## 2. Projectors and exponential polynomials: equations (1)-(3)

The characteristic factors X and (X-mu)^(n_mu) are pairwise coprime. Polynomial Chinese remainders therefore produce the stated projectors modulo the characteristic polynomial; Cayley-Hamilton makes the scalar congruences matrix identities. They sum to identity, commute with M and annihilate one another. On the mu block, (M-mu I) has nilpotency order at most n_mu. The binomial expansion gives the stated P_mu(L) and equation (1) for every integer L>=1; the simple zero block vanishes there.

Taking the actual terminal coordinate after applying the projector preserves every physical vector cancellation. A repeated eigenvalue may have no terminal coefficient or no top Jordan coefficient; selecting only nonzero vector polynomials later is therefore necessary. The author's formulation does exactly this.

Expansion of the squared Euclidean norm gives (2), including the ordered double sum over all mu,eta. Equal bases must be merged before checking their coefficient polynomials: collisions between a single eigenvalue and a product are possible. A constant norm threshold contributes base one. All remaining bases are positive real, which is essential for the real zero-count argument. There are no hidden oscillatory complex bases in this particular triangular matched-row setting.

The real-depth function is a chosen exact interpolation of positive integer residuals. It is not asserted to be the physical update at a fractional layer. L=0 is separately checked against ||y_T||, so omission of the zero block from the interpolation causes no indexing gap.

## 3. Finite zeros and exhaustive eventual sign: equations (4)-(6)

I rederived the zero count by induction on D=sum(deg R_nu+1). Multiplication by an exponential never adds zeros. Differentiating after removing one exponent lowers its polynomial degree by one; each other nonzero exponent retains its degree and leading coefficient. The new function belongs to a space of dimension D-1. Rolle's theorem with multiplicities bounds any finite collection of zeros by D-1. If the derivative vanishes identically, the undifferentiated function is a nonzero constant. This also excludes an infinite discrete or accumulating set of zeros. The intended bound counts total multiplicity, and hence also bounds distinct zeros.

For a largest surviving base nu0, dividing by nu0^x x^d for x>=1 gives A0/x from lower terms at that base. Every lower-base polynomial contributes at most its coefficient absolute sum times x^k exp(-delta x). The maximum of x^k exp(-delta x/2) is (2k/(e delta))^k for k>0; for k=0 its supremum is one. Thus (4) is correct including d=0, k=0 and lower-degree terms.

The two inequalities (5) bound those two remainder parts separately by |c|/4. Their sum is at most |c|/2, so the eventual sign is strictly the sign of c. Negative logarithmic lower requirements cause no problem; the corresponding coefficient is already small enough. Missing lower bases or B0=0 correctly remove that logarithmic condition. Certified one-sided bounds and a certified nonzero leading coefficient produce a valid integer cutoff.

Finite direct evaluation below that cutoff, including L=0, decides every acceptable integer depth. It also decides the earliest hit and the earliest all-later-successful depth separately. When F is identically zero, every positive integer is on the equality boundary. For arbitrary exact-real parameters, zero-coefficient and exact-sign decisions need not be algorithmically available; the manuscript explicitly keeps them as mathematical conditions. It claims effective certificates only with exact/certified equality-sign input. I do not upgrade that condition to a computable-real equality algorithm.

The tolerance table is valid for epsilon>=0. If epsilon is strictly above or below R=||r_T*||, the constant base-one coefficient decides the tail. At epsilon=R, the first nonzero lower base decides it, unless all coefficients vanish. For epsilon=0 the squared norm is nonnegative, so impossible eventual-negative algebra is automatically excluded by the actual coefficients. Total zero output, exact finite hits and large tolerances are included. No monotonicity of physical error is assumed.

## 4. Visible spectral asymptotics and first hit: equations (7)-(9)

At the largest active mu*, factoring out mu*^L L^d* leaves its nonzero leading vector a*, lower-degree corrections O(1/L), and exponentially separated lower bases times fixed powers of L. This proves (7). Continuity of the Euclidean norm at a*!=0 gives (8) and eventual matching two-sided bounds. The matrix spectral radius may be invisible at the actual terminal output; replacing mu* by it would be wrong, and the proof never does so.

When r_T*=0, the distinction between exact early zeros and a nonzero tail is essential. An early exact zero makes the first-hit depth stabilize once epsilon is below the positive minimum over the earlier finite depths. Without an exact zero, every finite set of depths has a positive minimum; therefore first-hit depths tend to infinity. In that regime the scalar envelope L^d* exp(-aL) is decreasing for L>d*/a. Fixed multiplicative bounds shift its two real threshold roots by O_T(1), and integer rounding costs at most one additional layer.

Writing x=log(C/epsilon), the equation aL-d*log L=x gives

    L=(x+d*log x-d*log a)/a+O_T(1).

The fixed early segment can no longer contain a hit for sufficiently small epsilon. This proves the actual first-hit expansion (9), not merely a tail sufficient bound. The same sandwich controls the all-later depth; it still diverges with (9) if an early exact hit coexists with a later active tail. When no active polynomial remains and r_T*=0, all positive depths are exact zeros and the earlier branch applies. For R>0, the solving-error asymptotic alone is not a physical threshold statement; equations (2)-(6) remain necessary.

## 5. Legal repeated-mode witness: equations (10)-(13)

The three-cycle is a genuine fixed AR(2): A1=0, A2=P^2, x0=e3, x1=e1. The companion is orthogonal and sends each adjacent z_i to z_(i+1). With Zcal^T Zcal=2I, the proposed G equals a positive quadratic form on span(Zcal) plus log2 times the identity on its orthogonal complement. Its orbit Gram is exactly the displayed matrix times log2. The principal minors 4,7,20 certify positivity, and cyclic inner products are not preserved by the actual G. Thus this is inside the arbitrary-actual-metric physical domain.

Reconstructing the exponential source kernel gives Q entries 1,1/2,1/4 exactly and row sums (1,3/2,3/2). Solving Qr*=y with the true labels (e2,e3,e1) yields r3*=(1,-1/8,-1/4). The lower two-dimensional transient block has diagonal 1/3 and a nonzero subdiagonal -1/6, so it has a genuine length-two Jordan block. Its actual w2=e2/2 and w3=e2/8+e3/4 produce

    r3^(L)-r3* = 3^(-L) ((1-2L)e2/8+e3/4),

which also holds at L=0 in this example. This independently recovers equation (10).

At the original Euclidean threshold, expansion gives (4L-10)3^L+4L^2-4L+5 after multiplication by 64*9^L. Its first three values are -5,-13,-5. For L>=3 both displayed contributions are positive, so exactly depths 0,1,2 pass and all later depths fail even as the residual tends to the threshold.

For the first output metric, the added cross term changes the coefficient to -12L-2 and the limiting squared norm to 61/64. At L=0 the difference is 3/64; at L=1,2 it is negative. For L>=3, 3^L>=L^2 by induction, and (12L+2)L^2 exceeds 4L^2-4L+5. This proves strict negativity for every positive depth. For the second output metric, r3* is orthogonal to both transient coordinate directions, the limit squared norm is 59/64, and the threshold difference is ((2L-1)^2+4)/(64*9^L)>0. These are actual output-coordinate transformations with pulled-back SPD G and transformed real AR(2), preserving Q; they are not arbitrary choices of test-vector norm on an unchanged physical system.

## 6. Independent exact checker and preserved author replay

I created `eq_fixed_prefix_checker_v01.py`, SHA-256 `2811fe9e4910cc9075ca6e8aa144b2953b871fa3d2dbbd4a20fc4c6bc403028b`, and its certificate `eq_fixed_prefix_certificate_v01.json`, SHA-256 `19c6fc84fbceb2fc95c0838affd9f98333e245ea9f31fa11fce2c57cfc32c877`.

The independent route constructs the actual six-dimensional metric, adjacent states and true labels. It then solves the formal identity

    (I-uM) R(u) = y + u/(1-u) D_A y

over exact rational functions. Polynomial division extracts coefficients, independently of the author's layer recurrence and matrix-power implementation. The terminal generating functions agree symbolically with the claimed closed forms; all three threshold polynomials and coordinate pullbacks are exact symbolic identities. Coefficients and signs are separately checked for layers 0 through 24. The constant physical orbit for T=2 through 8 is checked by a pole residue, recovering the actual top coefficient (-1)^T. These direct checks use exact SymPy 1.14.0 algebra and total 152 assertions.

The original author checker was separately copied into a temporary directory and replayed there. Its 612-assertion certificate reproduced byte for byte, SHA-256 `5636e2e82f9ba001e25b0a51f7a218b218a0265182e80af9dab185ed50c35711`. Hashes before and after confirm that neither author checker nor author certificate changed. Finite checks are transcription and witness evidence; the infinite zero-count, eventual-sign, asymptotic and first-hit statements are justified analytically above.

## 7. Original-contract decision

This is a complete classification at each fixed T, with constants and finite search lengths allowed to depend on that prefix. It supplies the actual physical spectral visibility and the limiting-tolerance equality branches required for the fixed-prefix row comparison. It does not provide T-uniform bounds, solve arbitrary T,L joint limits, or fill every source path/phase obligation. The manuscript correctly distinguishes this equality problem from equality at a Haar fixed-L budget. I accept the frozen scoped packet and leave all original parent statuses unchanged.
