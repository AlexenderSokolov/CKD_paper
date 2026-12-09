# B1｜真实单频圆轨道上的严格传播改进

候选 `PLAN-B1`，作者 Director，待非作者逐式复核。基线 `6aca8d7c842e3ae0e5d8f7dc4c5d7e296e2ce87e`。采用[独立勘误 A.1–A.5 的已核证明](../../inputs/audit/CKD_Proof_Corrections_2026-12-07.md)，同轮对应[B0 替换稿](B0_canonical_corrections.md)的 (B0.1)–(B0.3)。

## 主张与适用范围

保持 B0 的同一个真实实值 AR(2) 系统、固定初态、$B$、实际 $G$ 与物理目标，取实际白化能量 $x>0$ 的纯单频圆，$\theta_t=\theta_0+2\pi\alpha t$、$y_t=\Re(Ue^{i\theta_t})$。对一切整数 $j\ne0$，假定 $\|j\alpha\|_{\mathbb R/\mathbb Z}\ge\varkappa_D|j|^{-\sigma}$，其中 $\varkappa_D>0$、$\sigma\ge1$ 已给定。matched row(source) 采用零初值、单位层步长、同分母两头，末槽标签头只读 $N=T-1$ 条历史标签。

用 B0 的 $q,F,S_L$。令 $I_n=I_n(x)$，并定义

$$
A_x=\frac{1}{2\varkappa_D}\sum_{j\ne0} I_{|j|}|j|^\sigma,\qquad
g=e^x-1,\qquad
t_*=\max\left(1,\left\lceil\frac{2A_x}{I_0}\right\rceil,
                    \left\lceil\left(\frac{12A_x}{I_0 g}\right)^2\right\rceil\right),
$$

$$
K_{\rm orb}=2+e^x-\min\{g/2,\ 2/t_*\}.
\tag{B1.1}
$$

也可在 (B1.1) 中用 $A_x$ 的显式上界替代。设 $m=\lceil\sigma\rceil$，$S(m,k)$ 为第二类 Stirling 数，则可取

$$
A_x\le \frac{e^{x^2/4+x/2}}{\varkappa_D}
          \sum_{k=1}^{m} S(m,k)(x/2)^k.
\tag{B1.2}
$$

于是 $3<K_{\rm orb}<2+e^x$。对任意整数 $T\ge1,\ L\ge0$，同一轨道的末槽残差满足

$$
\|r_T^{(L)}-q^L y_T\|\le \frac{F S_L(K_{\rm orb})}{\sqrt T},\qquad
\|r_T^{(L)}\|\le q^L\|U\|+\frac{F S_L(K_{\rm orb})}{\sqrt T}.
\tag{B1.3}
$$

常数依赖固定实际旋转能量、给定小除数常数和物理谐波的大小，不随 $T,L$ 或相位原点变化。

## 证明

**1. 同一旋转给出的前缀差。** 固定行 $t$，写 $b_s=k_{ts}-I_0$、$k_{ts}=e^{x\cos(\theta_s-\theta_t)}$，$B_{t,r}=\sum_{s=1}^r b_s$，$1\le r\le t$。将双边 Fourier 级数代入。每个 $j\ne0$ 的几何和有

$$
\left|\sum_{s=1}^r e^{2\pi i j\alpha(s-t)}\right|
\le\frac{1}{|\sin(\pi j\alpha)|}
\le \frac{|j|^\sigma}{2\varkappa_D}.
$$

起点的相位因子模为一，Bessel 系数的阶乘界保证绝对收敛。故 $\lvert B_{t,r}\rvert\le A_x$，统一覆盖所有 $t,r$。由 $I_n\le (x/2)^n e^{x^2/4}/n!$、$n^\sigma\le n^m$、$n^m=\sum_{k=1}^m S(m,k)(n)_k$，对正整数 $n$ 求和，得到 (B1.2)。

**2. 由同一前缀差得到大行的带权界。** Abel 求和给

$$
\sum_{s=1}^t \frac{b_s}{\sqrt s}
=\frac{B_{t,t}}{\sqrt t}
  +\sum_{r=1}^{t-1} B_{t,r}\left(\frac1{\sqrt r}-\frac1{\sqrt{r+1}}\right).
$$

权重差非负，连同首项的权重和恰为一，故绝对值至多 $A_x$。记 $D_t=\sum_{s\le t} k_{ts}$，$W_t=\sum_{s\le t} A_{ts}\sqrt{t/s}$，其中 $A_{ts}=k_{ts}/D_t$。于是 $D_t\ge t I_0-A_x$。又由 $\sum_{s=1}^t1/\sqrt s\le2\sqrt t$，当 $t\ge\max(1,2A_x/I_0)$ 时，

$$
W_t
\le\frac{2 t I_0+A_x\sqrt t}{t I_0-A_x}
\le 2+\frac{2A_x}{I_0\sqrt t}+\frac{4A_x}{I_0t}
\le 2+\frac{6A_x}{I_0\sqrt t}.
$$

最后一步用 $t\ge1$。所以 $t\ge t_*$ 时，$W_t\le 2+g/2$，(B0.3) 中 $I-A$ 的第 $t$ 行带权和 $1+W_t-2A_{tt}$ 至多 $3+g/2=2+e^x-g/2$。

**3. 有限小行保留同样严格的亏量。** 当 $1\le t<t_*$ 时，B0 的行盒积分给 $W_t\le1+e^x$。同一行 $A_{tt}=e^x/D_t\ge1/t$，因为 $D_t\le te^x$。故

$$
1+W_t-2A_{tt}\le2+e^x-2/t_* .
$$

两段合并得到所有前缀上的 $\|I-A\|_*\le K_{\rm orb}$，其中 $\|u\|_*=\max_{t\le T}\sqrt t\|u_t\|$。从 B0 的 $\rho^{(0)}=0$、递推 (B0.1) 和 $\|H^{(\ell)}\|_*\le F$ 归纳得到 $\|\rho^{(L)}\|_*\le F\sum_{j=0}^{L-1}K_{\rm orb}^{\,j}$，即 (B1.3)。

## 与 B0 的同指标比较和选参

固定 $T$、$L$、$q$、$F$ 和精度定义。$L\ge2$ 且 $F>0$ 时，$S_L$ 在 $K>0$ 上严格递增，故 (B1.3) 的传播上界严格小于 B0；$L=0,1$ 的 $S_L$ 分别为零、一，没有这一改善。若 $U=0$，标签与各层误差为零。对 $\varepsilon\ge\|U\|$ 也可选 $T=1,L=0$。当 $0<\varepsilon<\|U\|$ 时，固定与 B0 相同的层数

$$
L_\varepsilon=\left\lceil\frac{\log(2\|U\|/\varepsilon)}{\log(1/q)}\right\rceil,\qquad
T_{\rm orb}=\max\left\{1,\left\lceil\left(\frac{2F S_{L_\varepsilon}(K_{\rm orb})}{\varepsilon}\right)^2\right\rceil\right\}.
$$

这样两项各不超过 $\varepsilon/2$。标签充分数为 $T_{\rm orb}-1$，层数为 $L_\varepsilon$。当 $L_\varepsilon\ge2$，其未取整的充分长度严格变小；整数结果可能相等，取整后不会更大。本结论利用真实旋转的时间相关性而给出一条全前缀充分上界，不给出真实轨道的最优传播常数或必要层数。$x=0$ 的常值轨道及一般非圆或多频轨道不属于本主张。
