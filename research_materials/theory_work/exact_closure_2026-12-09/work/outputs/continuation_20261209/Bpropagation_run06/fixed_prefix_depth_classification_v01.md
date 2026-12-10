# Exact physical depth classification at every fixed prefix

Author: `/root@ckd-20261210-run06`. Date: 2026-12-10. Candidate scoped result for B3.4/B3.6, and a finite-prefix interface for BP.2. This manuscript does not claim the unresolved arbitrary joint limit or change the original task contracts.

## 1. Objects and result

Fix one original real compact finite-frequency AR(2), the actual SPD metric G, its legal adjacent initial state, its true vector labels y_t=x_(t+1), and a finite prefix T. Retain zero predictions, gain one, and the matched-row(source) denominator including the diagonal. In physical coordinates set

    Q_ts = 1_(s<=t) exp(z_t^T G z_s - z_s^T G z_s),
    Z_t = sum_(s<=t) Q_ts,  A=diag(Z)^(-1) Q,  M=I-A,
    r*=Q^(-1)y,  w=y-r*.

Then the actual residual is r^(L)=r*+M^L w, for every integer L>=0. All statements below are about the physical Euclidean norm of its terminal vector. No arbitrary test input replaces w. For T=1 every residual equals y_1, so classification is immediate; assume T>=2 below.

We prove the following complete **fixed-prefix** statements.

1. There is an exact terminal exponential-polynomial representation, including every repeated eigenvalue, and an explicit representation of F_epsilon(L)=||r_T^(L)||^2-epsilon^2 for L>=1.
2. Unless F_epsilon is identically zero on that real-depth extension, it has only finitely many real zeros. Consequently the acceptable integer depths are a finite union of integer intervals, possibly with a final infinite interval and isolated equality points.
3. Its eventual sign and a sufficient integer start for that sign are determined by its largest nonzero exponential base and the leading coefficient at that base. This settles epsilon=||r_T*|| as well as strict inequalities.
4. The true terminal solving error has a matching two-sided polynomial-times-geometric asymptotic using its actually visible spectral coefficient. When r_T*=0, this gives the small-tolerance first-hit asymptotic after explicitly separating exact earlier hits.

These are pointwise-in-T results. Constants and the finite search length may depend on T. They do not provide a T-uniform joint theorem. For general exact-real input, coefficient-zero decisions are mathematical conditions, not a claimed algorithm to decide equality of arbitrary computable reals. Rational or otherwise certified inputs admit the finite certificate procedure below whenever the stated equality/sign data are supplied exactly or by certified bounds.

## 2. Actual spectral coefficients

Every entry of Q below its diagonal is strictly positive, Q_tt=1, Z_1=1, and Z_t>1 for t>=2. The eigenvalues of M are

    0,  mu_t=1-1/Z_t in (0,1),  t=2,...,T.

The zero eigenvalue is simple. Let E be the distinct positive eigenvalues. For mu in E, let n_mu be its algebraic multiplicity and P_mu its spectral projector. These objects are unambiguously specified without a choice of eigenvectors: P_mu is the unique degree<T polynomial in M whose scalar polynomial is 1 modulo (X-mu)^(n_mu) and 0 modulo every other characteristic factor, including X. The Chinese remainder identity proves their existence, sum-to-identity, mutual annihilation, and commutation with M. Let N_mu=(M-mu I)P_mu, so N_mu^(n_mu)=0.

Define actual vector coefficients

    v_(mu,k) = [ (M-mu I)^k P_mu w ]_T,  0<=k<n_mu,
    Pmu(L) = sum_(k=0)^(n_mu-1) binom(L,k) mu^(-k) v_(mu,k).

Here binom(L,k) denotes its ordinary real polynomial extension. The binomial theorem on each generalized eigenspace gives, for all integers L>=1,

    r_T^(L) = r_T* + sum_(mu in E) mu^L Pmu(L).                 (1)

The zero block vanishes after the first multiplication. Formula (1) includes all physical-coordinate signs and vector cancellations. A repeated diagonal entry alone does not imply a terminal polynomial factor: only the nonzero v_(mu,k) decide that.

## 3. Exact threshold polynomial and finite crossing structure

Expanding the Euclidean squared norm in (1) gives

    F_epsilon(x) = ||r_T*||^2-epsilon^2
       +2 sum_mu mu^x <r_T*,Pmu(x)>
       +sum_(mu,eta) (mu eta)^x <Pmu(x),Peta(x)> .              (2)

This is a real function for real x, and it agrees with the actual threshold difference at all integer x=L>=1. Combine **all equal bases**, including coincidences between a single eigenvalue and a product of eigenvalues, and remove zero coefficient polynomials. Write the result as

    F_epsilon(x)=sum_(nu in V) nu^x Rnu(x),  0<nu<=1.           (3)

The set V can be empty, meaning identically zero. Otherwise put D=sum_(nu in V)(deg Rnu+1).

**Finite crossing lemma.** A nonzero expression (3) has at most D-1 distinct real zeros, counted with multiplicities.

Proof. Order the distinct exponents log(nu). Multiply the expression by one exponential inverse, which changes no zeros. Differentiate. The polynomial attached to the now-zero exponent loses one degree (or disappears if constant), while every other polynomial retains its degree because its exponent is nonzero. Thus the derivative lies in an exponential-polynomial space of dimension D-1. Induction and Rolle's theorem show that any finite collection of N zeros, with multiplicities, satisfies N-1<=D-2. The D=1 case is a nonzero exponential times a nonzero constant. If the derivative is identically zero, the undifferentiated expression is a nonzero constant and has no zeros. This proves the bound for arbitrary finite collections and hence for the whole real line. Repeated applications of Rolle count zero multiplicities as usual. No approximation of logarithms is used.

Between consecutive zeros the continuous function (3) has a constant strict sign. Sampling those intervals at integers, and including integer equality zeros, proves the finite-union statement. The depth L=0 is checked separately from y_T. This does not imply that more depth always improves physical accuracy.

## 4. A concrete finite sign certificate

Let nu_0 be the largest base in V. Write

    R_(nu_0)(x)=c x^d + sum_(j<d) c_j x^j,   c!=0,
    A0=sum_(j<d)|c_j|.

If there are lower bases, put

    eta=max_(nu<nu_0) nu/nu_0 in (0,1),   delta=-log eta>0,
    k=max(0, max_(nu<nu_0) deg Rnu-d),
    B0=sum_(nu<nu_0) sum_j |coeff_j(Rnu)|,
    Ck=1 if k=0, otherwise (2k/(e delta))^k.

For all x>=1, direct division of (3) gives

    | F_epsilon(x)/(nu_0^x x^d)-c |
        <= A0/x + B0 x^k exp(-delta x)
        <= A0/x + B0 Ck exp(-delta x/2).                       (4)

The last inequality follows by maximizing x^k exp(-delta x/2) over x>=0 (for k=0 it is at most one). Choose any integer L0>=1 satisfying

    L0>=4 A0/|c|,
    L0>=max(0, (2/delta) log(4 B0 Ck/|c|))                    (5)

when lower bases are present. Omit the second condition when none are present. If B0=0, omit it as well. Equations (4)-(5) give a relative remainder <=|c|/2. Therefore

    sign F_epsilon(L)=sign c for every integer L>=L0.          (6)

Certified upper bounds for A0,B0,Ck and a certified positive lower bound for |c| give a valid, possibly conservative, integer certificate. One may then directly evaluate the actual recurrence at the finitely many L<L0. Thus the certificate determines **all** acceptable depths, the earliest successful depth if it exists, and the first all-later-successful depth if it exists. It also proves the nonexistence of either quantity when appropriate. It never substitutes a sufficient tail bound for the actual first successful integer.

If V is empty, every L>=1 is exactly on the boundary; L=0 is still checked separately. The cases epsilon=0, zero output, and large tolerance are included.

In particular, write R=||r_T*||.

| Tolerance | Eventual classification |
|---|---|
| epsilon>R | Pass at every sufficiently large depth; first hit and all-later start exist. |
| epsilon<R | Fail at every sufficiently large depth; all possible hits lie in a finite prefix of depths. |
| epsilon=R and (3) nonzero | Pass eventually if c<0, fail eventually if c>0. |
| epsilon=R and (3) zero | Exact equality at every positive depth. |

This is a physical classification of equality at the finite-prefix limiting residual; it is distinct from the Haar fixed-L equality examined in the previously accepted first-hit manuscript.

## 5. Matching terminal solving asymptotics

In (1), discard every identically zero vector polynomial Pmu. If none remain, the terminal residual equals r_T* at every positive depth. Otherwise let mu_* be the largest remaining eigenvalue and let d_*=deg P_(mu_*). Let a_*!=0 be its leading vector coefficient. Polynomial expansion and strict exponential separation give

    r_T^(L)-r_T* = mu_*^L L^(d_*) [ a_*+O_T(1/L)
                       +O_T(L^m (mu_2/mu_*)^L) ],            (7)

where mu_2 is the largest smaller active eigenvalue if one exists, and the final term is omitted otherwise. For d_*=0 the same O(1/L) statement remains valid (the actual polynomial remainder is zero). Consequently

    ||r_T^(L)-r_T*|| ~ ||a_*|| L^(d_*) mu_*^L.                (8)

For example, any fixed 0<theta<1 eventually gives matching lower and upper bounds (1-theta)||a_*||L^(d_*)mu_*^L and (1+theta)||a_*||L^(d_*)mu_*^L. This uses the true physical w, actual terminal projector and Euclidean norm. The largest eigenvalue of the matrix can be invisible and must not be used in its place.

If r_T*=0, the left side is the physical residual. Set a=-log(mu_*)>0 and C=||a_*||. Define first hit D_T(epsilon)=min{L>=0:||r_T^(L)||<=epsilon}, allowing infinity if the set is empty.

- If a finite exact zero occurs, D_T(epsilon) stabilizes at the first such zero for all sufficiently small positive epsilon. The preceding finitely many nonzero depths have a positive minimum.
- If there is no finite exact zero and at least one active polynomial, then D_T(epsilon) tends to infinity as epsilon decreases to zero, and

      D_T(epsilon)
        = [log(C/epsilon)+d_* log log(C/epsilon)-d_* log a]/a
           +O_T(1).                                         (9)

To prove (9), bound (8) between fixed positive multiples of C L^(d_*) exp(-aL), which is strictly decreasing for L>d_*/a. The two scalar threshold roots differ by O_T(1); substituting x=log(C/epsilon) into aL-d_*log L=x yields the stated expansion. A fixed finite initial range cannot contain the first hit once epsilon is below its positive minimum. This argument also gives the same expansion for the first all-later-successful depth in the nonzero-tail case. If there is an exact early zero but an active nonzero tail, the first-hit budget stabilizes while the all-later budget still has expansion (9).

These conditions are necessary: omitting the exact-early-hit branch would turn a valid tail asymptotic into an invalid first-hit claim. For R>0, (8) concerns solving error; physical threshold decisions use (2)-(6) instead.

## 6. A legal nonisometric three-cycle with a repeated eigenvalue

Let P be the cyclic permutation of R^3, P e_1=e_2, P e_2=e_3, P e_3=e_1. Set A_1=0, A_2=P^2, x_0=e_3, x_1=e_1. The true sequence is x_1=e_1,x_2=e_2,x_3=e_3,x_4=e_1,..., and the full companion is orthogonal. Put z_i=(e_i,e_(i-1)) with cyclic indices and Zcal=[z_1,z_2,z_3], so Zcal^T Zcal=2 I. Let

    B=log(2) [[4,3,2],[3,4,2],[2,2,4]],
    G=(1/4) Zcal B Zcal^T + log(2)(I-(1/2)Zcal Zcal^T).

The displayed integer matrix has leading principal minors 4,7,20, so B and G are strictly positive definite. On the physical orbit z_i^T G z_j=B_ij. The actual metric is nonisometric because the adjacent inner products change from 3log2 to 2log2. At T=3,

    Q=[[1,0,0],[1/2,1,0],[1/4,1/4,1]],
    Z=(1,3/2,3/2),
    M=[[0,0,0],[-1/3,1/3,0],[-1/6,-1/6,1/3]].

The eigenvalue 1/3 has a genuine two-dimensional Jordan block. The true labels are (e_2,e_3,e_1). Direct substitution in the physical recurrence gives, for every integer L>=0,

    r_3^(L)=(1, -1/8+(1-2L)/(8*3^L), -1/4+1/(4*3^L)),
    r_3*=(1,-1/8,-1/4),  ||r_3*||^2=69/64.                  (10)

At epsilon^2=69/64,

    64*9^L F_epsilon(L)=(4L-10)3^L+4L^2-4L+5.               (11)

The values at L=0,1,2 are -5,-13,-5, respectively. For every L>=3 both terms on the right are strictly positive. Hence depths {0,1,2} pass this exact equality tolerance and **every L>=3 fails**, while the error tends to the threshold. This gives a concrete true-label failure of depth monotonicity and makes the equality branch substantive.

To exhibit both other cancellation patterns without changing Q, choose any invertible C with C^T C=H, replace x_t by C x_t, A_2 by C P^2 C^(-1), and G by diag(C,C)^(-T) G diag(C,C)^(-1). The transformed full companion conserves the corresponding pulled-back metric, the actual G is SPD, Q is unchanged, and all output norms are the H-norms of (10).

For H=[[1,1/2,0],[1/2,1,0],[0,0,1]], the squared limiting norm is 61/64 and

    64*9^L F_epsilon(L)=(-12L-2)3^L+4L^2-4L+5.              (12)

This is strictly negative for every integer L>=1, whereas F_epsilon(0)=3/64>0. The exact first hit at the equality tolerance is therefore one layer. To see the sign for all L>=1, it holds directly at L=1,2; for L>=3 use 3^L>=L^2, obtained at L=3 and preserved by induction, so the negative term dominates.

For H=[[1,1/8,1/4],[1/8,1,0],[1/4,0,1]], the leading principal minors are positive and det(H)=59/64. Now r_3* is H-orthogonal to both transient coordinate directions e_2,e_3. All linear cross terms disappear, and

    F_epsilon(L)=(4L^2-4L+5)/(64*9^L)>0                    (13)

at epsilon=||C r_3*||. The dominant threshold base is 1/9 rather than the solving-error base 1/3. This verifies why threshold bases must be combined after the actual physical vector expansion.

## 7. Evidence and original-contract boundary

The accompanying exact rational checker independently iterates the original two-head residual recurrence on these physical kernels, checks the formulas and all three metrics, verifies the repeated eigenvalue algebra and SPD minors, and checks the scalar constant-orbit example. Finite checks support the transcription; the all-depth conclusions follow from (1)-(13).

This result completes the fixed-prefix classification of the actual terminal spectral coefficients, equality to the fixed-point norm, first-hit versus tail behavior, and repeated-mode asymptotics. It can be inserted into the original B3.4/B3.6 comparison table. Remaining growing-prefix tasks, general specified source phases, and arbitrary matched-row joint paths retain their original status. No parent closure is asserted by this manuscript alone.
