# A3.4. A physical transient on every sufficiently high band

Author `research_aexp`. New subtheorem, pending independent verification. This proof uses the original forward residuals on a time window that increases as \(\lambda\downarrow1\).

**Theorem.** Write \(h=\log\lambda\) and \(Q=(\log(1/h))/16\). There are numerical \(c,h_0>0\) such that for every \(0<h<h_0\) some original slot satisfies
\[
 1+Q/2\le q_t\le1+Q,\qquad
 \frac{|r_t|}{\lambda^{t+1}}\ge \exp[c(\log(1/h))^2].
 \tag{1}
\]
In particular this holds on every sufficiently high full lag band and at every sufficiently high tie. The slot index is at most \(1+h^{-1}\log(1+Q)\). If any sequence of these parameters has successful eventual relative prediction, its running maxima must nevertheless satisfy (1). The theorem does not exclude eventual success for one fixed member.

## An exact signed Gaussian moment

Keep the system, protocol and metric of `theorem_band10.md`. Let \(x_t=q_t-1\), \(g_a(s)=e^{-a s^2/2}\), \(b_t=r_t e^{-a q_t^2/2}\), and
\[
 Y_h(x)=\lambda^2(1+x)e^{-a(1+x)^2/2}.
\]
Multiplying the original row by \(e^{-a q_t^2/2}\) gives the exact (one-sided) Gaussian collocation system
\[
 \sum_{j\le t}b_jg_a(x_t-x_j)=Y_h(x_t).
 \tag{2}
\]
Energy descent of the exact Hilbert-space rank-one projection gives \(\sum_{j\ge1}|b_j|^2\le\|W_g\|_{\rm HS}^2\), since the squared error decrement at slot \(j\) is \(r_j^2/e^{a q_j^2}\). The target has \(\|W_g\|_{\rm HS}=\|BG^{-1/2}\|_F\), uniformly bounded for \(0<h<.01\) by the given fixed \(G\) and bounded \(B=[1+\lambda,-\lambda]\). This is an upper bound only on normalized residuals.

Put \(F(z)=\int_0^\infty e^{-v^2/2-zv}\,dv\). The exact certificate below gives a zero \(z_0\) within distance .02 of \(-1.916+2.816i\). Set \(s=s_h=\sqrt a\,z_0\) and \(\sigma=-\Re s\). For all sufficiently small \(h\), \(0<\sigma<2\), \(0<\Im s<\pi\), and \(\int_0^\infty e^{-sx}g_a(x)dx=0\). Meanwhile
\[
 M_h=\int_0^\infty Y_h(x)e^{-sx}dx
 =\frac{\lambda^2 e^s}{a}\left(1-a\int_0^1 u e^{-a u^2/2-su}du\right).
 \tag{3}
\]
To verify (3), shift the variable by one and split the integral of \(u e^{-au^2/2-su}\) at \(u=1\). On the full half-line its integral is \(1/a\) by integration by parts and the zero of the Gaussian transform. On \(0<u<1\) the integrand inside the residual integral has strictly negative imaginary part since \(0<\Im s<\pi\). Hence the bracket in (3) cannot vanish. The same strict sign holds at the limit \(a_0=4\log 2/5\). By continuity there is \(c_0>0\) with \(|M_h|\ge c_0\) for all sufficiently small \(h\).

## Passing to the original nodes up to a growing cutoff

On \([0,Q]\), set \(E(x)=Y_h(x)-\sum_{x_j\le x}b_jg_a(x-x_j)\). Equation (2) gives \(E(x_t)=0\). At all other points between consecutive nodes the derivative has magnitude at most \(C(1+\sqrt{N})\), by the uniform bounds on \(Y_h',g_a'\) and \(\sum_{x_j\le Q}|b_j|\le C\sqrt N\), where \(N\le1+h^{-1}\log(1+Q)\). On the last interval use the distance to its left node. All intersecting gaps to the right of a node \(x_j\le Q\) have length at most \((e^h-1)(1+Q)\le 2h(1+Q)\). Consequently
\[
 \left|\int_0^Q E(x)e^{-sx}dx\right|
 \le C e^{2Q} Q(1+Q)h(1+\sqrt N)=o(1).
 \tag{4}
\]
The omitted true source integral over \([Q,\infty)\) is also \(o(1)\), uniformly, by its Gaussian decay. Importantly, this argument uses (2) exactly at each interpolation node, without interpolating the unknown residual amplitudes.

Let \(H_a(v)=\int_v^\infty g_a(x)e^{-sx}dx\) for \(v\ge0\). There are numerical \(C,c_1>0\) with \(|H_a(v)|\le C e^{-c_1v^2}\) uniformly for the parameters under discussion. Finite interchange of the terms in (4) and the vanishing of the full Gaussian transform now give the signed boundary identity
\[
 M_h=-\sum_{x_j\le Q} b_j e^{-s x_j} H_a(Q-x_j)+o(1).
 \tag{5}
\]
The contribution from \(x_j<Q/2\) has absolute value at most \(C\sqrt N e^{2Q-c_1 Q^2/4}=o(1)\). The sum of terms for \(Q/2\le x_j\le Q\) therefore has modulus at least \(c_0/2\) for sufficiently small \(h\). It follows that at one such true slot,
\[
 |b_j|\ge\frac{c_0 e^{-2Q}}{2 C N}.
\]
In original units \(|r_j|/y_j=e^{a(1+x_j)^2/2}|b_j|/[\lambda^2(1+x_j)]\). Using \(a>1/2\) and \(x_j\ge Q/2\), the logarithm of the lower bound is at least \(Q^2/16-2Q-\log N-\log(1+Q)-O(1)\). The leading term is \((\log(1/h))^2/4096\); all the negative terms are \(O(\log(1/h))\). Thus for example \(c=1/8192\) works after reducing \(h_0\). The lag-band statement follows from \(kh<\log(1+e^h)\le(k+1)h\).

## Existence of the complex zero

The entire function \(F\) obeys \(F'=zF-1\), \(F(0)=\sqrt{\pi/2}\), by integration by parts. Its Taylor coefficients satisfy \(c_1=-1\), \(c_{n+2}=c_n/(n+2)\). At \(z_c=-1.916+2.816i\), the rational certificate `continuum_pole.py` gives \(|F(z_c)|<.0005\) via the first 102 coefficients. The two parity tails each have term ratio below \(1/5\) after degree 100 since \(|z_c|^2<16\). To bound the constant term the script uses Machin's identity and adjacent alternating arctangent sums with rational input, then squares rational bounds for \(\sqrt{\pi/2}\). Linearity in the one uncertain Taylor coefficient permits evaluation at its two enclosing endpoints.

In the disk of radius \(r=.02\) around \(z_c\), integration of the ODE along segments gives \(|F|\le e^{4r}(.0005+r)<.023\), using \(|z|<4\) there. As \(F''=(1+z^2)F-z\), the second derivative is at most 4.4. Further \(|F'(z_c)+1|=|z_cF(z_c)|<.002\). Thus on its boundary
\[
 |F(z)+(z-z_c)|\le .0005+.002r+2.2r^2<r.
\]
Rouché's theorem proves exactly one zero counted with multiplicity in this disk. This proof requires no tabulated zero or root finder. Reproduce with `python3 -B continuum_pole.py`.

## Obstruction to a fixed-parameter tail result

Estimate (4) depends on \(e^{2Q}h^{1/2}\) up to powers of \(Q\) and \(\log Q\). For fixed \(h>0\) its upper bound grows as the cutoff goes to infinity. Further, the signed moment is tested while \(q=O(\log(1/h))\). The established primary/secondary tail reconstruction starts at \(hq\gg1\). Between these regions the physical inter-node gap changes from small to order one. A kernel sampled at a constant gap \(d\) there has symbol \(\sum_{j\ge0}e^{-a d^2j^2/2}z^j\); the true gaps vary with the row. Controlling transport of the signed signal through that range, or constructing a variable-gap adjoint moment there with a rigorously nonzero source pairing, remains necessary to deduce a fixed-parameter classification. The old boundedness and signed tail comparisons do not by themselves transport it.
