# Equation review of the physical depth-96 spectral certificate

Reviewer `/root`; author `/root/research_bspectral`. **Scoped PASS.** This is a separate nonauthor mathematical and implementation review. It covers the first physical next-slot output, the strict witness `q*>0.98009420`, and the stated recovery of the earlier two thresholds. It does not identify the spectral edge, certify a full-vector rate by this certificate alone, or close B3.6.

## Physical and operator identities

I checked the actual phase-plane metric, its eigenvalue interval [5/4,11/4], the invertible pullback to adjacent AR(2) states, and the label cos(theta1+alpha1). The implemented label uses the first cubic frequency and cosine addition. Rational independence follows from the degree-three minimal polynomial of cuberoot(2). Thus the sampling closure is the full two-torus for this fixed system. No frequency or metric is selected anew as the grid grows.

The unnormalized balance is b*d times Haar probability. Detailed balance gives a selfadjoint Markov operator; the exponential feature factorization gives positivity. Hence both A and I-A are contractions in the exact balance Hilbert norm. The scaled computational kernel exp(-11/2)*k cancels out of each normalized row, while the moment weight correctly restores exp(11/2). There is no missing grid-area or normalization factor.

For P:a -> <a,Phi>/d, the creation vector integral a=int b*C_l Phi gives Pa=y by the degreewise creation identity. Its norm is at most one using ||l||<=sqrt(4/5) and (1+E)exp(-E)<=1. The positive spectral measures transfer by the factor s, with zero atom removed because y is in the range of P. The displayed moment is exactly int (1-s)^192(s-x) dnu_y. A negative moment therefore implies mass in the **open** interval (0,x), bounded below by -J/x. The two-stage root-rate argument uses uniform bounded evaluation for the upper bound and the balance L2 norm for the lower bound. It does not exchange T and L limits.

## Arithmetic and continuous-grid transfer

I read all three numerical sources. The input generator encloses pi by an alternating Machin sum and the cubic root by integer cubing. Its Taylor evaluation is an interval evaluation of the degree-90 polynomial, including the zero even coefficient for sine; the stated order-91 remainder applies. Sine quadrant handling, the cardinal sine quotient, and all positive and negative fixed-point values preserve outward containment. Each table entry differs by at most two ticks.

The six factors in the coarse kernel have coefficients 2,2,1/2,1/2,1/4,1/4, summing to 11/2. The two source transforms each supply c/n, the kernel transform supplies 1/c^2, and both query transforms are unscaled. The net Haar weight is therefore 1/n^2. I checked the source/query array orientations, the first-label replication, the saved final state, and the final A action. Every variable-length integer dot has an absolute row-sum overflow check. The remaining products fit the claimed signed 128-bit range. Conversion excludes the signed-minimum absolute-value exception.

The one-variable analytic kernel estimate keeps the other variables real. Its four interpolation errors are propagated with the cardinal operator norm; it does not silently assume a bound on a four-variable complex polydisc. The input b error, each dot truncation, each source rescaling, kernel-table error and denominator perturbation are separately present. Exact balance contraction accumulates state errors additively in its Hilbert norm rather than by an invalid maximum-norm contraction.

For the infinite Haar transfer I rederived the complex denominator lower bound by pairing opposite real source phases. The Fourier alias sum for a two-dimensional n-grid is 4t/(1-t)^2. The covariance integrand has norm exp(2||Im w||^2)/|d|; the creation integrand has its distinct exponential factor. These establish the stated full Fock covariance and source-vector radii. In J=||Su||^2-x<u,Su>, replacing S costs (2q+x)*eta+eta^2, and replacing u costs 2e_u(q+eta)+e_u^2. The small computed norm q is essential and is used legitimately through positivity and contraction.

`root_bound_check.py` independently recomputes the decisive transcendental inequalities with rational Taylor sums and geometric remainders; it imports none of the author's code. It also checks the interpolation budget, the exact alias sum, and the sign-to-mass interface. Its output is PASS. I separately ran the full author program and obtained a byte-identical `certificate.json`; the replay is reproduction, not a claim of a second independent full-grid implementation. The historical binary64 shadow computation is explicitly conditional on its stated forward arithmetic model. The new witness is independent of that model and of archived floating-point centers.

## Precision and acceptance

At x=.01990580 the outward printed Haar upper endpoint is -1.099072766e-19, already including the grid radius and Haar transfer. At x=.0205 it is -2.27568246801629e-14. Both are strict exact-rational decisions before display. The table's mass lower bounds also follow conservatively from the printed endpoints. The more precise machine-readable mass bound uses the unrounded rational endpoint; rounding an endpoint before reconstructing the mass can give a slightly weaker last digit. This is ordinary outward display loss and does not invalidate the certified mass.

The old .0205 margin equals -1.779e-13+.0045*(3.90e-11)=-2.4e-15; the first quantity is already a Haar bound. Charging a second quadrature radius there would double count it. The new calculation directly certifies both values without this subtraction.

No unresolved issue affects this local theorem. A distinct nonauthor adversarial review remains necessary for project acceptance. Full-parent obligations, exact edge determination and critical joint paths remain open. `root_equation_review.json` binds this note, the proof, the actual code and certificate, the independent check and the replay.
