# Actual source residuals: common bad slots and arbitrarily accurate returns on one fixed system

Author: `/root@ckd-20261210-run06`. 2026-12-10, run06. New physical theorem submitted for two independent nonauthor reviews. Dependencies include the run06 finite odd-period calculation and nonzero-Perron-mean coefficient theorem, with their exact manuscript hashes in the manifest. No original question is closed by the author.

## 1. What is proved

Fix the original scalar system family

    alpha=2 pi tau,                       1/12<tau<1/8,
    x_t=cos(theta+(t-1)alpha),            y_t=x_(t+1),
    A_1=2 cos alpha,   A_2=-1,            z_t=(x_t,x_(t-1)),
    J_alpha=[[1,0],[cos alpha,sin alpha]],
    G=g J_alpha^(-T) diag(2,1) J_alpha^(-1).                 (1)

The frequency and phase are parameters only while constructing the system. Every final conclusion is for one fixed frequency, one fixed adjacent initial state, one fixed actual SPD metric, and the true labels in (1). In particular, no system is changed with T. The companion preserves J_alpha^(-T)J_alpha^(-1); the actual metric G is nonisometric. For irrational tau the actual closure is the full circle, and the true Gaussian Haar Perron mean is zero by simultaneous half-turn symmetry.

Use the original zero-prediction, unit-gain **source** iteration. More explicitly, on each prefix T set

    Q_ts=1_(s<=t) exp(z_t^T G z_s-z_s^T G z_s),
    r^(0)=y,     r^(L+1)=(I-Q)r^(L)+y,
    r(T,L;tau,theta)=r_T^(L).                               (2)

Only T-1 earlier labels are revealed. The diagonal term in I-Q vanishes; y_T in (2) evaluates the prediction error. All signs below refer to this actual physical scalar residual, not an infinite entrance, an idealized coefficient, or an auxiliary operator norm.

Define, for large T,

    ell_T=max(1,floor(sqrt(log T))),    u_T=floor(T/log T),
    I_T={integers L: ell_T<=L<=u_T},    a(T,L)=L log(T/L).   (3)

For the rest of the paper only sufficiently large T with 1<=ell_T<=u_T<= (T-1)/2 are used. All logarithms are natural. Let log 0=-infinity for a zero residual.

**Theorem.** Fix any countable list of prescribed integer schedules L_i(T) tending to infinity with L_i(T)/T tending to zero. The list may be empty. For each i optionally specify countably many real targets b_ij(T) and strictly positive absolute tolerances delta_ij(T) such that

    limsup_T log(max(1,|b_ij(T)|))/a(T,L_i(T)) < 1.           (4)

No regularity, effective rate or lower bound on delta_ij(T) is needed. The schedules and target sequences are prescribed before choosing the system.

There is a countable exceptional set of positive metric scales g. For every fixed g in (1/100,1/50) outside that set there is a dense G-delta set of (tau,theta) in (1/12,1/8) times the phase circle such that tau is irrational Liouville and **both** assertions hold on each resulting fixed system:

1. There exist two sequences of terminal slots T_n^+ and T_n^- tending to infinity, common to every layer in I_T, with

       sign[(-1)^L r(T_n^+,L)]=+1,   sign[(-1)^L r(T_n^-,L)]=-1,
       log|r(T_n^+,L)|/a(T_n^+,L) -> 1,
       log|r(T_n^-,L)|/a(T_n^-,L) -> 1                       (5)

   uniformly over L in the respective bands. Thus every schedule eventually lying in this band has limsup log|r|/a=1 and fails every fixed tolerance infinitely often. In particular **all** original fixed positive logarithmic slopes and **all** original fixed positive sublinear power schedules, with arbitrary real c>0 and 0<beta<1, fail on the very same fixed system. This part needs no countability restriction on the choices within the band.

2. For each i, the actual residual on L_i(T) visits every prescribed target tube

       |r(T,L_i(T))-b_ij(T)|<delta_ij(T)                    (6)

   for infinitely many T. In addition it has every real number as a subsequential limit, liminf |r|=0, limsup log|r|/a=1 and liminf log|r|/a=-infinity. Its positive and negative values are both unbounded. The return subsequences can depend on i and the target; simultaneous small residuals at the same T for different schedules are not asserted.

The same fixed parameters can also be required to have the previously constructed infinite sequence of positive entrance zeros tending to zero; this optional conjunction is proved below. No inference from those zeros to (5) or (6) is made.

The theorem gives genuine **physical** failure and return subsequences in the zero-mean infinite nonisometric exceptional region. It does not classify every specified phase of every system, does not assert a measure-one domain, and does not assert (6) simultaneously for uncountably many prescribed schedules. It makes no assertion about linear-depth schedules outside (3) or the matched-row iteration.

## 2. Two finite-orbit inputs, with the phase convention checked

Take an odd prime q and an integer p with p/q in (1/12,1/8), and put alpha=2 pi p/q. The physical orbit from theta consists of the q points theta+2 pi j/q, with its chronological order given by p. In (1), the actual norm is g(1+cos^2 v); the Gaussian kernel is

    k_g(d,v)=exp[-g{2(cos d-cos v)^2+(sin d-sin v)^2}/2].

The first physical mark is exp[-g(1+cos^2 v)/2] cos(v+alpha). Write M_pq(theta,g) for its mean against the positive Perron density of this finite grid, normalized to grid mean one.

The odd-grid calculation in `physical_entrance_zeros_v01.md`, Sections 2-4, gives, for n=(q-1)/2,

    M_pq(theta+pi/q,g)=-M_pq(theta,g),
    M_pq(theta,g)=(-1)^n g^n cos(q theta+alpha)/(n!4^n)
                                          +O_q(g^(n+1)).   (7)

In particular M_pq(0,g) is a nontrivial real analytic function of g>0, since cos alpha>0. Its zero set is discrete and hence countable. Remove the union over the countably many eligible p,q. Fix one g outside that union for the entire argument. For every eligible p,q the continuous grid mean is 2pi/q-periodic, nontrivial and antiperiodic over pi/q. Every open phase arc longer than 2pi/q therefore contains two points theta_+,theta_- with M_pq(theta_+,g)>0 and M_pq(theta_-,g)<0.

At each of these two fixed periodic systems, apply the **signed physical equivalent** (17) from `perron_mean_arithmetic_free_v01.md`, not merely the logarithm of a norm. Its positive scalar prefactor and real nonzero mark imply that along every L->infinity, L/T->0,

    sign[(-1)^L r(T,L;p/q,theta_+)] eventually equals +1,
    sign[(-1)^L r(T,L;p/q,theta_-)] eventually equals -1,
    log|r(T,L;p/q,theta_+/-)|/a(T,L) -> 1.                   (8)

The two grids may be different translates. Each application of that theorem uses only its own fixed physical grid and mark. We take a common sufficiently large T for these two applications. We do not assume an invariant metric or substitute a new label.

For clarity, the uniformity in depth needed below follows by the sequential criterion. If, at one such fixed periodic system, the sign or an arbitrarily prescribed positive accuracy in (8) failed somewhere in I_T for infinitely many T, choose one violating L from each of those bands. Complete this subsequence to a full schedule by using ell_T at the other large T. It tends to infinity and is o(T), contradicting (8). Thus (8) holds uniformly in I_T at each of the two systems. Constants can depend on the rational approximant; no uniform control as q grows is used.

## 3. Common bad slots on the full layer band

For any fixed T,L the map (tau,theta) -> r(T,L;tau,theta) is continuous by (1)-(2). All matrix products are finite; sin alpha is bounded away from zero on the frequency interval. For n>=2 and sign eta in {+1,-1}, let U_n^eta be the union over all sufficiently large T>=n of the open conditions

    eta (-1)^L r(T,L;tau,theta)>exp[(1-1/n)a(T,L)]
                                      for every L in I_T.   (9)

Each fixed T condition is an intersection of finitely many strict inequalities, hence open. To prove density, consider any nonempty open rectangle of frequency and phase. Choose a prime q so large that some p/q lies inside its frequency interval and that its phase arc contains a subarc longer than 2pi/q. This is possible by the elementary grid spacing and unboundedness of primes. Choose theta_eta as in (7) inside this arc. At that one rational-frequency parameter point, (8) supplies every sufficiently large T in (9). Thus the rectangle meets U_n^eta. This proves open density for both signs.

We will use also the elementary upper bound, for any fixed actual system (1) and 1<=L<=(T-1)/2,

    |r(T,L)| <= C_g (L+1) binom(T-1,L).                      (10)

Indeed (2) expands into the original signed source subset formula. A strict decreasing chain of length j has physical weight equal to its endpoint gauge times the product of j Gaussian kernel factors times its first normalized mark; each kernel factor is <=1 and the compact gauge and mark are uniformly bounded. There are binom(T-1,j) strict chains, and j ranges from zero to L. Summing absolute values gives (10). Equivalently one can apply (19) of the nonzero-mean manuscript, whose upper bound does not use nonzero mean. Thus

    log|r(T,L)| <= a(T,L)+L+log(L+1)+log C_g.                (11)

The relative excess in (11) tends to zero uniformly for the band in (3), since T/L>=log T and ell_T tends to infinity. It also tends to zero along each individual prescribed sublinear schedule. The bound permits zeros of the residual.

In the intersection over n and eta of (9), witnesses have T>=n and hence diverge. Extract increasing subsequences. Equations (9)-(11) prove (5). Every fixed c>0 and 0<beta<1 has both floor(c log T) and floor(c T^beta) in I_T for all sufficiently large T, including the original max(1,.) convention. This proves the simultaneous all-slope failure assertion when we take the dense intersection in Section 5.

## 4. Direct interpolation of the finite **physical residual**

For a fixed i,j and integer m>=1 consider the set V_ijm of parameters satisfying (6) for at least one T>=m at which the schedule lies between 1 and (T-1)/2. It is open by continuity of (2); the tolerance delta_ij(T) is a strictly positive fixed number at that slot.

In an arbitrary open rectangle choose one and the same p/q and two phases theta_+,theta_- in a single connected subarc of the phase interval as in Section 2. At common large T set L=L_i(T). The two scalar residuals have opposite signs by (8), including when L is odd, because both signs are multiplied by the same (-1)^L. By (4) and (8), their two absolute values eventually both exceed |b_ij(T)|. To see this explicitly, choose gamma strictly between the limsup in (4) and 1. For all sufficiently large T the target has magnitude <=exp(gamma a), while both endpoint magnitudes are >exp(gamma a). Here a=a(T,L_i(T)) tends to infinity. The continuous function

    theta -> r(T,L_i(T);p/q,theta)

therefore takes the **exact desired real value b_ij(T)** between those phases, by the intermediate value theorem on the selected subarc. The point lies inside the rectangle. Its strict target tube remains valid in a nonempty open neighborhood in both parameters. In particular V_ijm is dense.

There is no use of an infinite-transfer entrance zero in this step. Both signs come from actual finite residuals at the identical T and L, with the same rational frequency and the same actual G; it is the finite residual itself that is interpolated. The rational-frequency target hit serves to construct an open set. The final fixed irrational parameter is required to enter the open tube, not to have exactly the same algebraic equality as an approximant.

Augment the target list for every i by the following countable family. All additions obey (4):

* For each rational r and integer k>=1, take b(T)=r and delta(T)=1/k.
* For each integer k>=2 and both signs take b(T)=+/-exp[(1-1/k)a(T,L_i(T))] and delta(T)=1.
* Take b(T)=0 and delta(T)=exp[-a(T,L_i(T))^2].

In the intersection of the V sets for all these targets and all m, each tube is visited at arbitrarily large slots. Rational approximation with increasing m and k gives every real number as a subsequential limit of the original scalar residual. The two signed growing targets give unbounded excursions of both signs, with log limsup at least one by letting k grow. Equation (11) supplies the matching upper limsup. The final shrinking tube gives liminf |r|=0 and liminf log|r|/a=-infinity, with the stated log-zero convention. None of the visits requires distinct physical systems or rechoosing a phase along the final sequence.

## 5. A single fixed irrational Liouville system, with all quantifiers retained

The product of the open frequency interval and the circle is a Baire space. The countable intersection of all U and V sets above is dense G-delta. To require irrational Liouville frequency, intersect also with the complement of each rational frequency line, and for every k,m>=1 with

    union over integers q>=max(2,m), p of {tau: |tau-p/q|<q^(-k)}

times the whole phase circle. These sets are open dense: every interval contains a rational with arbitrarily large denominator, even with prime denominator. Avoiding rational lines and imposing all k,m gives an irrational frequency with unbounded approximation exponents. If desired prime denominators can be imposed in this last union as well, ensuring reduced fractions inside the frequency interval. The intersection remains dense G-delta. Equivalently, the existence of a point in every rectangle follows by nesting closed nondegenerate subrectangles of decreasing diameter inside the successive open dense conditions.

For the optional simultaneous entrance-zero assertion, for every n>=1 and eta=+1,-1 take the union over 0<x<1/n of

    eta R_(2 pi tau,g)(theta,x)>0.

These sets are open by positive-activity continuity as established in Section 2 of `physical_entrance_zeros_v01.md`. They are dense by selecting the same kind of rational grid and sign in (7), then using its finite-grid small-activity limit. Intersecting these further countably many open dense sets allows a decreasing positive sequence of alternating signs, hence exact entrance zeros tending to zero. This last conjunction is optional and was not used to obtain the residual conclusion.

Fix any point of the final intersection once and for all. Equation (1) now fixes A_1,A_2,G,x_0,x_1, with no dependence on later T or L. Equations (5) and (6) refer exclusively to this one system. At this irrational parameter the actual Gaussian kernel has simultaneous half-turn symmetry and the true mark is odd. The positive normalized Perron density is therefore even, so its true Perron mean is zero. This verifies the exceptional physical domain and concludes the proof.

## 6. Contract and evidence boundaries

| Original obligation | Contribution | What remains |
|---|---|---|
| B3.3-paths | Simultaneous strict physical bad subsequences for every positive logarithmic slope and every sublinear power in this dense G-delta two-parameter domain at fixed g. In addition, every preselected countable list of sublinear schedules has arbitrarily accurate physical returns and maximal logarithmic excursions on one and the same fixed system. | Universal classification of other specified exceptional phases and systems; no claim of a common success subsequence for uncountably many paths. |
| B3.4 | Every fixed tolerance fails infinitely often for every prescribed schedule in the band. For the preselected countable schedules the same tolerance succeeds infinitely often as well. | No statement of least depth for the remaining full domain or unclassified paths. |
| B3.6 | Physical log limsup equals one, with matching upper and lower scales. For each preselected schedule the same physical log liminf is minus infinity. | No pointwise-in-T equivalence, no measure-one claim, no full-parent optimality statement. |

In particular a universal assertion of an all-late-slot lower bound of scale exp((1-o(1))L log(T/L)) on every fixed zero-mean system is false, even for one chosen logarithmic or sublinear power schedule. Failure of asymptotic accuracy on a path and occasional arbitrarily good accuracy on the very same path are compatible here. This is stronger than an obstruction to a proof technique: (5) and (6) concern the original prediction error itself.

The companion finite checker verifies an explicit bracket for one actual rational orbit and the exact finite signed recurrence by rigorous rational intervals. It illustrates the finite interpolation step only. The infinite intersection, the odd-grid analytic calculation, and the signed coefficient theorem are mathematical proof inputs, not consequences of finite scans. The manifest binds the exact submitted versions; final acceptance is left to two different nonauthor reviewers.
