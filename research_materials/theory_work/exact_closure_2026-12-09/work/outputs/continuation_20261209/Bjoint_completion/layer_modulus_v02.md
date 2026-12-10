# A uniform square-root-scale depth modulus for the true matched-row output

Author: `/root/matched_joint`, continuation run 05, 2026-12-10. This is a candidate subtheorem for B3.3-universal and B3.3-paths, not an independent review and not a closure of either parent. The original universal contract is `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1`; the prescribed-path contract is `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4`. Dependencies and their byte hashes accompany this version. Version 02 corrects the forward-difference coefficient sign and distinguishes physical and unit-feature matrix coordinates; the theorem and estimates are unchanged.

## 1. Scope and statement

Fix one of the original real compact finite-frequency AR(2) systems, its actual positive definite metric, its initial state, and its true physical labels. Retain zero initial predictions, gain one, the original matched-row denominator including its diagonal, and only the first T−1 revealed labels at the last slot T. Finite or mixed orbit closures and arbitrary small divisors are included. No system parameter is varied with T or the depth.

Use the unit-feature coordinates of `B3_metric_prefix_to_terminal.md`, and first take one scalar physical output. Let S_T=diag(sqrt(kappa_1),...,sqrt(kappa_T)), let M_phys,T=I-A_phys,T be the matrix of the original physical recurrence, and set M_tilde,T=S_T^{-1} M_phys,T S_T. Thus b=S_T^{-1}y. Throughout equations (1)–(15), h and b are in unit-feature coordinates unless explicitly marked phys. Write

    h_{T,L} = (M_tilde,T^L b)_T,       b_t = y_t / sqrt(kappa_t),
    p(v) = -1/2 + i v,           w(v) = p(v)/(1+p(v)).

The exact physical resolvent from that dependency has the form

    R_T(w) = [(I-w M_tilde,T)^{-1}b]_T
           = sum_{L>=0} h_{T,L} w^L = (1+p) u_T(p),
    B_t(p) = I - p P_t/(Z_t+p),
    H_1 = U_1,   H_{t+1} = B_t(p) H_t + U_{t+1},
    u_T(p) = <H_T,f_T>/(Z_T+p).                                  (1)

Here U_t is the bounded genuine derivative-feature drive for that output. In particular it is not independently chosen scalar forcing at each slot. All inner products are complexified with the state in their linear argument.

For every fixed integer k>=1,

    sup_{T>=1} L^{k/2} |Delta_+^k h_{T,L}| --> 0  as L-->infinity, (2)

where Delta_+ h_{T,L}=h_{T,L+1}-h_{T,L}. Consequently there exists a sequence g_L depending only on this fixed system, with

    g_L --> infinity,       g_L <= L^{1/4},

such that the original vector-valued physical residual satisfies

    sup_{|m|<=floor(sqrt(L) g_L)}
          ||r_T^{(L+m)} - r_T^{(L)}|| --> 0                      (3)

jointly as the integers T,L tend to infinity. Only nonnegative depths are included; the displayed range is automatically admissible for all sufficiently large L.

Thus a fixed positive error on a putative sparse bad path must persist throughout a neighboring block of at least 2 floor(sqrt(L) g_L)+1 depths, at the same terminal slot and in the same true system. This excludes an isolated one-layer spike and every spike confined to O(sqrt(L)) neighboring layers. It does not yet give a positive fraction of a comparable-depth band, and hence does not contradict the accepted terminal-layer mean theorem by itself.

## 2. Every fixed boundary derivative is uniformly bounded

The accepted contiguous-product estimate gives, for every real v and every nonempty actual subproduct,

    ||B_t(p)...B_s(p)|| <= C (t/s)^{3/4}.                         (4)

The denominator satisfies |Z_t+p|>=c(t+|v|), with constants of the fixed system and t>=1. For every integer j>=1, direct differentiation gives

    ||partial_v^j B_t(p(v))||
        = j! Z_t / |Z_t+p|^{j+1}
        <= C_j t/(t+|v|)^{j+1}.                                 (5)

For j=0, summing the bounded drives using (4) gives ||H_t||<=C_0 t. Inductively suppose ||partial_v^j H_t||<=C_j t for j<m. Differentiate the recursion (1) m times and solve it by variation of constants. The new forcing at slot s is

    sum_{j=1}^m binom(m,j) (partial_v^j B_s)
                                  (partial_v^{m-j} H_s).

Its norm is at most a constant depending on m, because

    s^2/(s+|v|)^{j+1} <= s^{1-j} <= 1,       s>=1, j>=1.

The initial derivative is zero. Applying (4) and summing
sum_{s<t}(t/s)^{3/4}<=C t proves ||partial_v^m H_t||<=C_m t. Leibniz differentiation in the last equation of (1), and the same denominator bound, therefore yield

    sup_{T>=1,v in R} |partial_v^m u_T(p(v))| <= K_m < infinity   (6)

for every fixed m>=0. Constants may depend on m and the fixed system, not on T or v. This argument uses no all-frequency averaging rate.

## 3. Every fixed derivative also decays in the high-frequency tail

The accepted `imaginary_axis_drive_v01.md` proves

    a_0(V) := sup_{T>=1, |v|>=V} |u_T(p(v))| --> 0.               (7)

Its extension from jointly large T,|v| to the supremum over every positive T follows there from |u_T(p)|<=CT/(T+|v|) on each finite set of terminal slots. We preserve this stronger quantifier.

For clarity, the derivative consequence requires more than merely differentiating a little-o assertion. Suppose a_j(V):=sup_{T,|v|>=V}|partial_v^j u_T(p(v))| tends to zero. Taylor's formula in the real variable v, together with (6) at order j+2, gives, for |v|>=2V and 0<s<=V,

    |partial_v^{j+1}u_T(p(v))|
          <= 2 a_j(V)/s + K_{j+2} s/2.                         (8)

Take s=sqrt(a_j(V)) when a_j(V)>0; this is <=V for large V. If a_j(V)=0 the relevant derivative is already zero on the open tail. Equation (8) proves a_{j+1}(2V)-->0. Induction from (7) yields

    a_j(V) --> 0       for every fixed j>=0.                    (9)

This is a uniform statement over T. No factor v is asserted in (9).

## 4. Extracting the k-th depth difference

For n>=k, the backward k-th difference of h is the n-th coefficient of

    (1-w)^k R_T(w) = (1+p)^{-(k-1)} u_T(p).                     (10)

At fixed T all finite-prefix poles lie outside the closed unit disk, so coefficient extraction and the following finite integrations by parts are legitimate. Set D(v)=v^2+1/4. On the boundary, |d arg w|=dv/D(v), and (d/dv)arg w=-1/D(v). Apart from a fixed orientation sign, the coefficient in (10) is

    (1/(2 pi)) integral_R e^{-i n arg w(v)}
                  u_T(p(v)) / ((1+p(v))^{k-1} D(v)) dv.        (11)

Choose V=sqrt(n). The two exterior tails have total absolute value at most

    C_k a_0(V) integral_V^infinity v^{-k-1} dv
        <= C'_k a_0(V) n^{-k/2} = o(n^{-k/2}),                 (12)

uniformly in T.

Here are explicit bookkeeping details for the central interval [-V,V]. Let

    b_0(v)=u_T(p(v))/((1+p(v))^{k-1}D(v)),
    b_{r+1}(v)=(D(v)b_r(v))'.

Since (e^{-i n arg w})'=i n e^{-i n arg w}/D, k integrations by parts produce boundary terms n^{-r-1}D b_r at v=+/-V for 0<=r<k, and a remaining integral with integrand n^{-k} b_k. The harmless powers of i have modulus one.

For r>=0 one has b_r=sum_{j=0}^r c_{r,j}(v) partial_v^j u_T(p(v)). The rational scalar coefficients are smooth on the real axis and, for |v|>=1,

    |c_{r,j}(v)| <= C_{r,j,k} |v|^{r+j-k-1}.                    (13)

This follows inductively from c_{0,0}=((1+p)^{k-1}D)^{-1}: differentiating a coefficient reduces its order by one, while multiplication by D raises it by two. The same order rule holds for any fixed number of coefficient derivatives, which makes the induction exact.

By (6) and (13), each central boundary term is O(n^{-(k+1)/2}), since

    n^{-r-1} V^{2r-k+1}=n^{-(k+1)/2}.

For the remaining integral, r=k in (13) gives exponents j-1<=k-1. Split it at any fixed V_0>=1. The part |v|<=V_0 is O_{V_0,k}(n^{-k}). On V_0<=|v|<=V its magnitude is at most

    C_k n^{-k} max_{0<=j<=k} a_j(V_0)
                                 integral_{V_0}^V v^{k-1} dv
      <= C'_k max_{0<=j<=k} a_j(V_0) n^{-k/2}.

First let n tend to infinity, then V_0 tend to infinity and use (9). Together with (12), this proves that the coefficient (10) is o(n^{-k/2}), uniformly in T. The forward difference Delta_+^k h_{T,L} equals that backward difference at n=L+k: reindexing j=k-r in sum_{r=0}^k (-1)^r binom(k,r) h_{T,L+k-r} gives the defining forward difference. No additional sign occurs. This proves (2).

## 5. Restoring the true residual and widening a possible bad layer

Apply k=1 to all finitely many physical outputs and multiply by their bounded factors sqrt(kappa_T). Precisely, h_{T,L}^{phys}=sqrt(kappa_T) h_{T,L}=(M_phys,T^L y)_T, with the scalar equality applied coordinatewise. Let h_{T,L}^{phys} denote this homogeneous vector. Define the nonincreasing tail modulus

    eta_N = sup_{T>=1, n>=N} sqrt(n)
                    ||h_{T,n+1}^{phys}-h_{T,n}^{phys}||.

Equation (2) gives eta_N-->0 and finiteness of eta_N. For L large enough put

    g_L = min(L^{1/4}, (eta_{floor(L/2)}+1/L)^{-1/2}).            (14)

Then g_L-->infinity, g_L<=L^{1/4}, and g_L eta_{floor(L/2)}-->0. Telescoping, for |m|<=floor(sqrt(L)g_L), yields

    ||h_{T,L+m}^{phys}-h_{T,L}^{phys}||
        <= sqrt(2) g_L eta_{floor(L/2)} --> 0,                  (15)

uniformly over T. For the original residual the exact decomposition is

    r_T^{(L)} = h_{T,L}^{phys} + r_T^* - (M_phys,T^L r^*)_T.

Here r^* is the physical source fixed-point residual on the same prefix. Equivalently, with b^*=S_T^{-1}r^*, the correction is sqrt(kappa_T)[b_T^*-(M_tilde,T^L b^*)_T].

The accepted true-residual-stability theorem gives

    e(T):=sup_{L>=0}||r_T^*-(M_phys,T^L r^*)_T|| --> 0.

Subtracting the two endpoint decompositions costs at most 2e(T), not |m| times this quantity. Equation (15) proves the joint conclusion (3).

## 6. Exact remaining gap and excluded inferences

The bound (3) concerns the same terminal slot and its neighboring actual depths. It is stronger than an isolated-layer increment estimate, but its width is still sublinear in L. The accepted `terminal_layer_means_v01.md` permits a sparse set of that size inside a band [L,CL]. Its sequence delta_L need not satisfy delta_L L <= sqrt(L)g_L, so that theorem cannot yet be applied to the entire new block.

A sufficient next estimate would be a true physical logarithmic-depth modulus, for example

    lim_{epsilon down to 0} limsup_{T,L to infinity}
       sup_{|m|<=epsilon L}
          ||r_T^{(L+m)}-r_T^{(L)}|| = 0.                        (16)

Together with the already accepted terminal-depth mean, (16) would exclude every fixed-system bad joint path: any fixed positive error would persist through a positive fraction of [L/2,2L]. Equation (2) does not establish (16).

Likewise, uniform boundary decay of u_T and even all the fixed-order tail derivative statements (9) do not by themselves provide a uniform Dini/Besov bound for a_T(w)=u_T(w/(1-w)), or a bound on v partial_v u_T. The singular change of variables has d v/d arg w of order v^2. Treating a_T/(1-w) as an analytic Fourier partial sum still leaves the growing logarithmic norm of that summation operation. No Arzela-Ascoli or interchange of fixed-variable limits is invoked to remove it.

No violation of (16), of an operator sandwich bound, or of any candidate method is offered here as a physical counterexample. B3.3-universal remains open in the untouched general matched-row domain after this subtheorem.
