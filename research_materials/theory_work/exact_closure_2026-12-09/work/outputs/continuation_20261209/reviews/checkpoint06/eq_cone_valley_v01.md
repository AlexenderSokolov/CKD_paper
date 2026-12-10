# Independent equation review: cone valley lower bound, v01

Reviewer: `/root/review06_equations`. Date: 2026-12-10 UTC. **Verdict: ACCEPT, for the stated incremental theorem only.** First invalid equation: none found.

The reviewed proof is `outputs/continuation_20261209/Aarithmetic_run06/cone_valley_lower_v01.md`, SHA-256 `aa1b92f7adf1525aed9dfb77a8e3b348a98dfd8ec5ebd8b3c751297cedf8829e`. Its author is `/root/arithmetic06`; the author manifest SHA-256 is `381c5a3964c8e5261bc1c0b5f605d5bfdfe5e1da39eb09e0004bf6dcd83997e5`. I did not author, edit, or participate in developing this manuscript. My additional derivations below are verification, not an amendment of the author proof.

Original question: `A-L2.3`, original-question SHA-256 `545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5`. I read the frozen A task, especially section 10.1, and the original A boundary task. The accompanying JSON binds all actual reviewed dependencies, both inherited full-spectrum reviews, both curved-strip reviews, the author manifest and this review note. All declared hashes matched actual bytes.

## 1. Exact accepted statement and physical interface

The acceptance covers every member with V>0 of each one-time frozen nonempty class F2(P), and every integer N above a common P-dependent threshold. It concerns the actual visible squared HS error through Y_N=N D_N^2/V^2. It gives the three lower bounds in equation (2), including sigma=5. It does not identify a sharp lower envelope, decide the radical critical constant, or close A-L2.3.

The state and target are unchanged: true real AR(2), actual SPD G, legal adjacent initial state, Fock kernel, physical W_g, chronological unit-gain source, zero initial readout. N counts true revealed and used labels. S is the span of the whole infinite orbit, not a finite prefix. The lower radius bound is essential to uniformity of the five physical masses. V=0 is explicitly removed before division, and in that case all visible error is zero.

I checked equations (4)-(5) against the actual full-spectrum and near-pole dependencies, not a generic worst-vector lower bound. The identity V^2=sum_a ||v_a||^2/p_a implies that the maximizing actual coefficient has ||v_a||^2/p_a>=V^2/5. The frozen lower mass bound then gives ||v_a||/V>=c>0. Low physical frequencies are uniformly separated by the same arithmetic condition. In the near-pole expansion, their other vector terms are O(V), while the selected term is of order ||v_a||/t_k. Thus cancellation cannot remove its leading contribution. The inherited bounds give

    delta_k ~ p_k t_k^2/p_a^2,
    delta_k ||B_phys(z_k)||^2/V^2 >= c p_k.

If N p_k t_k^2 is bounded, (1+delta_k)^(-N)>=exp(-N delta_k) has a common positive lower bound. The full Hardy Gram/Bessel inequality applies simultaneously to every chosen distinct index. Multiplication by N proves (5); no finite-spectrum truncation is substituted for the actual tail.

## 2. Moving mass level: equations (7)-(12)

Stirling's formula and the bounded Bessel-series correction give p_k comparable to exp(-F1(k1)-F2(k2)) when both coordinates are comparable to X. The comparison constants are uniform because both s_i range in a fixed positive compact interval. Every proposed r has log r=O_P(log X), so log(Nr^2)/(X log X) tends to one. On x in [X/4,X/3], choosing y=X/2 gives limiting scaled sum at most 5/6, whereas y=X gives at least 5/4. These strict margins give a unique positive solution f in the stated range for all sufficiently large N, uniformly in the class.

The first and second differentiated equations give

    f' = -F1'/F2',
    -f'' = (F1''+F2''(f')^2)/F2'.

Here F_i'=log X+O(1) and F_i'' is between positive multiples of 1/X. Therefore f'=-1+O(1/log X) and -f'' is comparable to 1/(X log X). For the jth derivative, the sole term containing f^(j) has coefficient F2'. All other chain-rule terms have size O_j(X^(1-j)); dividing by F2' proves (10). This explicitly validates the repeated nonstationary integration by parts on the moving level.

The strip thickness w=1/log X changes F2 by only O(1), so its support stays inside a fixed-factor band with p_k comparable to 1/(N r^2). Its integral is exactly Xw times the two fixed positive bump integrals. The Fourier transform (12) follows by the substitution y=f(x)+wv, with no omitted phase factor.

## 3. Global and cone Fourier bounds: equations (13)-(17)

I rechecked the inherited global estimate (13). When |xi2|>=|xi|/4, the second derivative has a fixed sign and magnitude at least c|xi|/(X log X); the one-dimensional second-derivative bound supplies sqrt(X log X/|xi|). Four integrations by parts in the vertical bump supply the factor (1+w|xi|)^(-4). When |xi2|<|xi|/4, the first derivative is separated from zero and five integrations by parts in the scaled horizontal variable give the stronger X(1+X|xi|)^(-5) bound. The trivial integral bound covers the small-frequency crossover. Thus (13) holds at all nonzero frequencies.

Outside the cone, eta=xi1-xi2 obeys |eta|>C_*|xi|/log X. Choosing C_* larger than twice the slope-error constant yields |xi1+xi2 f'|>=|eta|/2. After rescaling x=Xv, every derivative of the phase divided by X eta is uniformly bounded: for order j>=2, its contribution is bounded by

    (|xi2|/|eta|) X^(j-1)|f^(j)| <= C_j.

The first derivative stays away from zero. This proves (15) with constants independent of the translate, the moving level and the particular member.

The translated cone count (16) retains the one-dimensional lattice-boundary term. A dyadic annulus of radius R>=1 contains at most C(1+R+theta R^2) translated lattice points in the cone. Enlarging by a fixed radius bounds this count uniformly even if a cone edge nearly contains a lattice line. Weighted summation gives C(w^(-1/2)+theta w^(-3/2)); the bounded number of points within radius one contribute C d_u^(-1/2). Setting theta=C_*w gives the decisive w^(-1/2), rather than w^(-3/2), error.

For completeness, noncone points at distance below one cannot be absorbed in a uniform superpolynomial remainder. The proof correctly applies (13) to those points and charges them to d_u^(-1/2). For the remaining noncone points, J>2 makes sum |m-u|^(-J) uniformly finite, and (15) gives O_J(X^(1-J)(log X)^(J-1)); choosing J sufficiently large proves the O_A(X^(-A)) term. At integral u the unique zero mode is explicitly omitted and retained later as the main term. Thus no frequency class is lost in (17).

## 4. Arithmetic and absolute convergence: equations (18)-(24)

The residue-pigeonhole argument works also at h=1. With s=floor(sqrt h), there are more than h candidate pairs and the nonzero difference has sup norm at most s. The displayed inequalities imply

    ||h alpha-p||_infinity >= kappa h/(2 s^(sigma+1))
                              >= (kappa/2) h^(-(sigma-1)/2).

Euclidean distance is no smaller. Two close returns have a difference return at distance at most 2z, which proves the stated temporal separation. Summing dyadic distance bins down to cH^(-tau) gives the three regimes in (19): H, H log(2H), and H^(tau/2). The equality tau=2 is exactly where the bin sum has equal contributions; it cannot be merged with either strict case.

The periodized angular bump has Fourier coefficients bounded by Cr(1+r|h|)^(-J), whose absolute sum is bounded uniformly in r. Negative h have the same lattice distances as positive h and are included. For h up to 1/r, (19), multiplied by r, gives 1, log(2/r), or r^(1-tau/2); dyadic blocks above 1/r converge for the stated J. The uniform noncone remainder is also summable against this Fourier bound. These facts justify the exchanges in (21) and not merely the formal Poisson identity.

The cone-lattice contribution is

    w sqrt(X log X) w^(-1/2) = sqrt X.

The arithmetic contribution is sqrt(X/log X) A_tau(r). This exactly reproduces (24), including its h=0 treatment. No critical bad-approximability assertion for the radicals is used.

## 5. Balance and boundaries: equations (25)-(27)

For tau<2, the main count is proportional to B sqrt X and its error is O(sqrt X). At tau=2, the main count is proportional to B sqrt(X log X), matching the logarithmic arithmetic error. For tau>2, division of the arithmetic error by rX/log X yields

    sqrt(log X/X) r^(-tau/2) = B^(-tau/2).

The other error ratio tends to zero since 1-1/tau>1/2. A single sufficiently large fixed B and then a common sufficiently large N0 therefore work in each frozen class. N0 also ensures log X>0, w<=1, theta<=1 and r<1/4. This theorem makes no unsupported claim about the small integers before that threshold.

Both counting weights lie in [0,1], so a positive lower weighted count yields at least that many distinct integer indices. Each chosen r has a fixed negative power of X up to logarithms; hence t_k<=2 pi r is at most C X^(-gamma) for some fixed positive gamma. The actual mass condition gives N p_k t_k^2=O(1). Applying the reviewed physical interface gives Y_N>=cX/(r log X). Substitution produces exactly the three exponents and logarithmic powers in (2).

The proof is analytic and all-integer. No finite scan is used to establish it. Common constants may deteriorate as frozen radii, arithmetic constants or sigma change; no cross-class uniformity is asserted. Resonance and vanishing rotation amplitude are outside this nonempty two-frequency arithmetic class, while zero visible target is handled separately.

## 6. Scope decision

The gain is one logarithm for the original radical member: X^(3/2)/(log X)^2. The liminf interval [3/2,2] and limsup value 4 remain as stated. The proposed r=X^(-1+o(1)) next counting target is presented only as a missing estimate of this route. It is not a proved necessary condition on the original error. I accept the scoped theorem and do not authorize closure of A-L2.3 or any original parent.
