# Independent equation audit of three general matched-row subtheorems

Reviewer: `/root`. Author: `/root/research_bfixed`. I did not participate in these proofs. This is a scoped PASS for the three immutable v01 texts. Their parent questions remain PARTIAL.

## Physical normalization and finite identities

The diagonal similarity by kappa_t^(-1/2) converts the original causal Q into the lower normalized Gaussian Gram. It leaves the physical row denominator Z_t unchanged. In the complex Hilbert space with first argument linear, P_t v=<v,f_t>f_t and B_t=I-d_t P_t. Direct differentiation of the exponential kernel gives <U_s,f_t>=Q_ts b_t for the actual linear physical label. Substituting the finite lower triangular resolvent yields H_{t+1}=B_t H_t+U_{t+1} and u_t=<H_t,f_t>/(Z_t+p), with exactly the stated product order.

I also derived the propagated source identity from A b*=diag(1/Z_t)b and the finite resolvent identity. Inserting b*_t=<E*_{t-1},f_t> produces the displayed two-term expression; the factor (1+p)(1-d_t) is exactly [1-w(1-1/Z_t)]^(-1). At the first slot it reduces to the unchanged source label. This rules out silently replacing the source correction or its forcing by an arbitrary bounded sequence.

## Outside circle and the T log log T region

On |w|=rho=1+1/(KT), the identity |p|^2=rho^2|1+p|^2 gives 2 Re p=-1-tau |p|^2. I checked |Z+p|^2=Z(Z-1)+(1-tau Z)|p|^2 and tau Z<=1/4. Splitting 1<=Z<=2 and Z>=2 proves uniform comparability with (Z+|p|)^2. Every finite resolvent pole lies strictly outside the contour, and w=1 is removable in the original finite resolvent.

The exact squared-norm increment of B_t is [Z_t-(1-tau Z_t)|p|^2]/|Z_t+p|^2 times |<v,f_t>|^2. Before t<=|p|^2/(2q_max) it is contractive. Beyond a large fixed multiple of 1+|p|^2 each step differs from identity by O(t^(-1/2)). The Haar frame bound S<=I follows from the symmetric positive kernel's weighted Schur test using its positive eigenfunction; it holds for the actual G and for finite, resonant and nonperiodic phase closures. Fixed-window unique ergodicity then gives the normalized frame average with a strict margin.

Dropping negative increments and replacing the vector inside a fixed window by its initial value costs O(a^(-3/2)) at starting time a. The resulting squared window multiplier is at most 1+3n_0/(2a), so the norm grows at most (t/a)^(3/4). Between the first contraction region and that window region there is only a bounded ratio of times, and hence a bounded harmonic sum. The finite initial head is bounded by the denominator inequality. These facts prove the stated bound for every contiguous product, not only products starting at one.

Summing the genuine drives gives ||H_T||=O(T). In the source correction the possible growth max(1,[T/(1+R^2)]^(3/4)) is absorbed by |d_T|<=C R/(T+R), so both complete generating functions are O(|1+p|). Cauchy extraction costs rho^(-L), and the integral of |1-rho exp(i theta)|^(-1) is O(1+log T). This gives the physical solver-error inequality for all T>=2,L>=0. Along joint infinity, source convergence then proves total convergence under the stated condition, including every tail L>=(K+eta)T log log(T+3). At fixed T it proves convergence to r*_T, not to zero. The prefactor is qualitative without the additional relation/fixed-precision averaging interface; the earlier BP.3 effective envelope remains valid independently.

## Complex relaxation and the high-frequency part

For R_i=I-d_i P_i, the contraction margin gamma<=1-|1-d_i|^2 gives both forward and reverse-adjoint measurement energy at most 1/gamma. The causal sampling matrix for d_i times the measurements has Hermitian part bounded below by the real diagonal contribution Re(1/d_i)-1/2>=gamma/8. Since |d_i|>=gamma/2, the stated conservative inverse and innovation bounds follow. The adjoint ordering is essential and is retained.

In the derivative estimate the d_i' term costs D_0/gamma by the two energy sums. The feature derivatives use the accepted all-ranks temporal interpolation filter; bounded d_i and shifted measurements supply the extra powers of gamma. A Lipschitz coefficient can be differentiated almost everywhere along coordinate lines. In rank reduction its Lipschitz constant transforms with the same unimodular matrix as the feature coordinates. Telescoping the perturbed contractions gives the stated quadratic window-length cost. I checked that both the separated and reduced-rank polynomial exponents have slack after including gamma^(-1), gamma^(-4) and D_0; the finite-component rank-zero case uses its Haar estimate, not an erroneous incomplete-period cancellation.

The frozen D_T(theta) retains the original T physical states and varies only the query. Its derivatives and positive bounds are uniform in T. Comparing it with Z_t/T on the last n slots costs O(n/T) per coefficient, hence O(n^2/T) for the contraction product. On |v|>=T^(1-c), the actual and frozen factors are contractive and their margin is at least a constant times T^(-2c). The polynomial window lemma applies with n=floor(T^(1/4)) and tolerance T^(-c). It bounds every older drive by its small endpoint suffix; the last n drives are bounded directly. Thus |u_T|<=C T^(1-c)/(T+|v|). The exact coefficient measure is dv/|p|, and integrating below and above |v|=T gives O(T^(-c)(1+log T)) with absolute values inside. There is no arithmetic hypothesis in this subtheorem.

## Signed central part and what remains

Differentiating the true finite recurrence gives ||H_T'||<=C sum_{s<T}(T/s)^(3/4)s^2/(s+R)^2=O(T). The final denominator then bounds both u_T and its v derivative uniformly. The phase derivative for w=p/(1+p), p=-1/2+iv, is -1/(v^2+1/4). Integration by parts therefore uses amplitude quotient (1+p)u_T, whose endpoint values are O(1+V) and derivative integral O(1+V^2). This proves the signed central bound O((1+V^2)/L); it is not an absolute-integral estimate.

Taking V=min(L^(1/3),T^(1-c)) leaves exactly the stated mesoscopic signed integral. The already accepted uniform source-residual stability controls the two true source terms. The remaining vector integral is therefore the actual obstruction to the universal joint limit on paths not otherwise covered. Nothing in these estimates controls that entire band for general fixed linear slopes, and no necessity, optimality or parent closure follows.

## Independent finite evidence

I replayed the author's exact four-cycle checks and the reviewer's independent three-cycle implementation; both outputs matched the bound JSON bytes. The independent 1,412-assertion calculation uses the characteristic polynomial of the physical finite matrix, a separately represented three-centre Gram space, three unequal actual self-kernels, the physical source and differentiated resolvents. It also checks complex adjoints and the relaxed causal inverse. These are meaningful finite checks of the identities and normalization; the uniform conclusions rely on the estimates above.
