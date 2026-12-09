# A zero-DC, genuinely signed physical critical counterexample

Author `/root/research_source_04`. Candidate refinement of `critical_liouville_witness_v02.md` for the source parts of B3.3-paths, B3.4 and B3.6. Keep the notation and phase convention of that manuscript. There is a fixed Liouville rotation, initial phase and actual SPD metric for which **every physical output has zero Haar mean**, but (1) of that manuscript still holds at the one fixed system's own critical slope. The same proof gives a nonzero signed entrance at that slope.

## 1. Delete the DC coordinate while keeping the actual chain

Take $x_i=(\cos(2\pi(\theta+(i-1)\alpha)),\sin(2\pi(\theta+(i-1)\alpha)))$, actual AR(2) matrices $A_1=2\cos(2\pi\alpha)I_2$, $A_2=-I_2$, and $G=g\operatorname{diag}(2,1,1,1)$ in current/previous coordinate order. The two deleted constant features in the three-output system had equal values in every slot. Their contributions to $w_i\cdot w_j-\|w_j\|^2$ and to $\|w_i-w_j\|^2$ vanish. Thus both the actual source row $q$ and the Gaussian edges $k$ are identical to those of the prior construction for **every** parameter triple $(\alpha,\theta,g)$, including rational trials. This observation concerns the kernels. The lower bound for the new physical vector requires a new signed argument below.

Here $\|w_i\|^2\le3g$, $k\in[a,1]$ with $a=e^{-6g}$, and the two-output $y_i=x_{i+1}$ has norm one. Every scalar linear output has mean zero for irrational $\alpha$. Its actual coordinates and the same nonconvolution kernel vary around the orbit. Let $N=T-1$, $1\le L<N$, $M_j$ be the total unmarked Gaussian chain weight of cardinality $L$ with first index $j$, including the edge to the terminal query $w_T$. The positive endpoint coefficient is $a_{T,L}=\sum_jM_j$. The true marked transient is the bounded endpoint gauge times $\sum_j M_j b_j$, with $b_j=e^{-\|w_j\|^2/2}(y_j-r_j^*)$.

## 2. A switching bound at fixed cardinality

For $L\le N-1$ with $M_2>0$,
$$
 \frac{\sum_{j\ge3}M_j}{M_2}\le
                  a^{-3}\frac{N-L-1}{L}.                          \tag{1}
$$
For any $L$-element set $S$ with minimum at least 3, choose one of its $L$ selected sites $v$, remove $v$, then insert 2. The toggling ratio upon insertion lies in $[a^2,a^{-1}]$, including the terminal edge and the singleton/empty cases. The removal ratio lies in $[a,a^{-2}]$. The new subset has minimum 2 and at least $a^3$ times the weight of its preimage. Every target set of minimum 2 has at most $N-L-1$ reverse choices for the site in $\{3,\ldots,N\}$ outside that target. Summing these inequalities proves (1).

We have $b_1=0$, while the first update gives $y_2-r_2^*=q_{21}y_1$. With $\ell=y_1$ at this initial pair, $\|\ell\|=1$ and
$$
 \ell\cdot b_2=e^{-\|w_2\|^2/2} q_{21}\ge e^{-15g/2}.            \tag{2}
$$
Indeed $w_2\cdot w_1-\|w_1\|^2\ge-6g$. The true readout $B=[2\cos(2\pi\alpha)I_2,-I_2]$ has $\|BG^{-1/2}\|_{\rm HS}\le\sqrt{10/g}$. Successive source orthogonal error projections give $\|r_i^*\|\le e^{3g/2}\sqrt{10/g}$ at every slot. Thus $\sup_j\|b_j\|\le1+e^{3g/2}\sqrt{10/g}$. There is no positivity assertion about $b_j$ at later sites. Combining (1) and (2) gives
$$
 \ell\cdot\sum_jM_jb_j\ \ge\
 M_2\left[e^{-15g/2}-
     (1+e^{3g/2}\sqrt{10/g})\, e^{18g}\frac{N-L-1}{L}\right].      \tag{3}
$$

## 3. Uniform dominance at small scale and the actual critical path

For irrational or rational averaged pressure as defined in the preceding manuscript, any individual $n$-site positive weight lies between $a^j$ and 1 for a $j$-subset including its terminal edge (at most $j$ edges). Equivalently the grand partition dominates $(1+a e^s)^n$. It follows that $\bar P_\alpha(s)\ge\log(1+a e^s)$ for every real $s$ and all parameters. Therefore its Legendre function satisfies $\bar S_\alpha(c)\ge h(c)+c\log a=h(c)-6gc$, where $h(c)=-c\log c-(1-c)\log(1-c)$. At the root the left side is zero. For all sufficiently small $g$, $c=\bar c_\alpha>1/2$ uniformly, since the lower bound for $\bar S_\alpha(1/2)$ is strictly positive and the unique upper crossing is $\bar c_\alpha$. Alternatively from $h(c)\ge -c\log c$ one directly obtains
$$
 \bar c_\alpha\ge e^{-6g},\qquad (1-\bar c_\alpha)/\bar c_\alpha
                                        \le e^{6g}-1.               \tag{4}
$$
This bound applies even on the near-rational trials. For $N\to\infty$ and $|L-(N+1)\bar c_\alpha|\le2$, the ratio $(N-L-1)/L$ is at most $e^{6g}-1+O(1/N)$, uniformly in $\alpha,\theta$ for fixed small $g$. In (3) the resulting error term is $O(\sqrt g)+O_g(1/N)$. Choose a fixed interval $0<g<g_0<(\log2)/5$ sufficiently small that the bracket is at least $1/2$ for all large $N$. More precisely $g_0$ can ensure its limiting lower bound exceeds $3/4$, and the finite threshold may depend on the ultimately chosen $g$. The generic selection in §2 of the preceding witness manuscript excludes only countably many values of $g$ from this whole nonempty interval; pick one permissible scale here once and for all.

At the interior density of any fixed trial limit or final system, $M_2$ is bounded below by a fixed positive multiple of $a_{T,L}$, as follows. Let $W_j$ count free chains of cardinality $j$ on sites $3,\ldots,N$, without endpoint edge. Then $M_2\ge a^2 W_{L-1}$ (insert first site 2 and the terminal edge), and $a_{T,L}\le W_L+2W_{L-1}+W_{L-2}$ by deleting the two potential initial sites and the terminal edge from every chain. The adjacent ratios $W_{h+1}/W_h$ lie between $a^2(N-2-h)/(h+1)$ and $a^{-1}(N-2-h)/(h+1)$. Thus these three coefficients are comparable throughout any fixed compact interior density band. The comparison constant can depend on the chosen scale and the fixed trial limit or final system. Hence its positive critical trial spikes now yield large positive projections on the actual unit direction $\ell=y_1$ of this fully rotating output. The fixed-point residual is bounded by the previous Fock estimate; it cannot cancel the growing transient after the sign $(-1)^L$. The same neighborhoods with the finite floor tolerance and Baire construction apply to this two-output actual system (the finite residual is continuous in its parameters). The result is one $\alpha,\theta,g$ with $\alpha$ Liouville, one fixed $c=c_*(\alpha,g)$, and unbounded true last-slot residuals on $\lfloor cT\rfloor$. Along the rank-one convergent-denominator critical subsequence the true residual still tends to zero. All the signed projections in the final statement refer to this single system.

Finally the real analytic entrance of this example is nonzero at $t_\alpha$. Under the unmarked positive tilt $x=e^{t_\alpha}$, the total-count distribution in the fixed irrational system has mean $N c+o(N)$ and variance $O(N)$ by the entrance theorem, so its mass on $|L/N-c|<\varepsilon$ tends to one for every fixed $\varepsilon>0$. For this fixed $g$ select $\varepsilon>0$ small enough that (3) still gives a bracket at least $1/2$ on the whole band. The measure comparison $M_2/a_{T,L}\ge b>0$ is uniform there, as the band lies inside a compact subinterval of $(0,1)$. Thus the projection of the conditional expected mark on the band is at least $b/2$. On the complement its magnitude is at most $\sup_i\|b_i\|$ and the complement probability tends to zero. Exponential convergence of the normalized marked transfer to the true entrance gives $\ell\cdot E(e^{t_\alpha})\ge b/2>0$. This proof does not identify the entrance with an unsigned partition or assume a one-sided physical output.
