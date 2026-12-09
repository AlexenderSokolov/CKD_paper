# B3.6｜固定混合交叉块的岭增量：实际近似范围引理

对[受审稿的固定立方数双频系统及其实际创建源](B3_fixed_nonconformal_high_frequency_compact.md)，可以用实际 Fourier–Fock 特征构造有明确代价的近似范围元素。岭增量的低角色贡献和远高角色贡献都可压到指数小。剩下的量是一个宽度 $O(K/\log K)$ 的角色环带中，**内盒插值的外推值在实际 Schur 补逆平方根下的范数**。若该范数是 $o(K^{-2})$，受审稿式 (6) 成立。本文证明这一归约及直接标签项的指数小界；尚未证明该外推范数所需的衰减。

## 1. 同一实际算子与有限角色预像

沿用 $\rho=\sqrt[3]{2}$、$\alpha=2\pi(\rho-1,\rho^2-1)$，以及对角块 $2I_2$、交叉块 $\frac12 I_2+\frac14\operatorname{diag}(1,-1)$ 的实际度量。工作在 $\mathcal H=L^2(d_G\xi^2\,dm)$。以下内积对第二变量线性。记
$$
Pa=d_G^{-1}\langle\Phi_\theta,a\rangle,\qquad
S=P^*P,\qquad \mathcal A=PP^*,\qquad a=a_y,\qquad Pa=y .
$$
这里 $a_y=\int \xi_\varphi^2 C_\ell\Phi_\varphi\,dm(\varphi)$ 是真实物理标签的创建向量。每项估计均对标签的任一分量成立；常数只依赖固定系统和该分量。轨道小除数指数仍取受审稿的 $\sigma=2$。以下近似只用实际 Haar 算子，在固定核与标签后不再用采样频率。

记 $L_K=\{h\in\mathbb Z^2:|h|_1\le K\}$，
$$
\Psi_h=\int\Phi_\theta e^{ih\cdot\theta}\,dm(\theta),\quad
V_K=\operatorname{span}\{\Psi_h:h\in L_K\},\quad Q_K=\operatorname{proj}_{V_K}.
$$
于是 $\langle\Psi_h,a\rangle=\widehat{d_Gy}(h)$。将 $K=1$ 以下的常数并入 $C$，对整数 $K\ge2$ 有以下两个界：
$$
\begin{aligned}
&P^*x_K=Q_Ka,\qquad
\|x_K\|_{\mathcal H}\le C e^{\frac12 K\log K+CK}\|a\|,\\
&\|P(I-Q_K)\|_{\mathcal F\to\mathcal H}\le C e^{-\frac12 K\log K+CK}.
\end{aligned}
\tag{1}
$$

第一行的构造如下。由于白化后的四坐标是两圆坐标的可逆实线性变换，$e^{\pm i\theta_j}$ 是 $w(\theta)$ 的复线性形式。将 $e^{ih\cdot\theta}$ 写成这些形式的乘积，给出一个只在 $n=|h|_1$ 阶的 Fock 向量 $b_h$，满足 $\langle\Phi_\theta,b_h\rangle=e^{ih\cdot\theta}$、$\|b_h\|\le C_0^n\sqrt{n!}$。因此 $\langle\Psi_k,b_h\rangle=\mathbf1_{k=h}$。对 $v=\sum_{h\in L_K}c_h\Psi_h$ 逐个配对得
$$
\sum_{h\in L_K}|c_h|^2\le \left(\sum_{h\in L_K}\|b_h\|^2\right)\|v\|^2
\le C e^{K\log K+CK}\|v\|^2 .
\tag{2}
$$
对 $v=Q_Ka$ 取 $x_K=\xi^{-2}\sum_{h\in L_K}c_h e^{ih\cdot\theta}$。实际伴随 $P^*x=\int\Phi_\theta\xi_\theta^2x(\theta)\,dm(\theta)$ 给出第一行；有界权重和 Parseval 给出代价。相应地，$\mathcal A x_K$ 是实际范围元素，且其半阶误差等于 $\|Q_\infty a-Q_Ka\|$，其中 $Q_\infty$ 为到 $\overline{\operatorname{ran}P^*}$ 的投影。这由 $P=\mathcal A^{1/2}U$ 的极分解得到，$U$ 在 $\overline{\operatorname{ran}P^*}$ 上等距。三角多项式乘 $\xi^{-2}$ 在 $\mathcal H$ 中稠密，因此 $\overline{\bigcup_K V_K}=\overline{\operatorname{ran}P^*}$，该半阶误差趋零；这一步不给出误差速率。

第二行中，$\langle\Phi_\theta,(I-Q_K)v\rangle$ 没有 $L_K$ 内的 Fourier 系数。第 $n$ 阶 Fock 项的角色支撑在 $|h|_1\le n$，故 $L^2(m)$ 高频尾至多为 $\|v\|\sum_{n>K}R^n/\sqrt{n!}$，其中 $R=\sup_\theta\|w(\theta)\|$。该级数用 $n!\ge (n/e)^n$ 和相邻项比值 $R/\sqrt{n+1}$ 估计，再乘有界行权重，给出 (1)。两行中的 $\tfrac12$ 来自同一阶乘尺度，余项都是 $O(K)$。

## 2. 岭增量只剩窄环带

令 $\mathcal R(r)=\langle y,(\mathcal A+rI)^{-1}y\rangle_{\mathcal H}$、$\Delta(r)=\mathcal R(r/2)-\mathcal R(r)$。由 $P^*(\mathcal A+rI)^{-1}P=S(S+rI)^{-1}$，
$$
\Delta(r)=\|g_r(S)^{1/2}a\|^2,\qquad
g_r(\lambda)=\frac{\lambda r/2}{(\lambda+r/2)(\lambda+r)} .
$$
对 $\lambda\ge0$，$0\le g_r(\lambda)\le C\min(1,\lambda/r)$；还由 $\lambda g_r(\lambda)\le Cr$ 和极分解得 $\|g_r(S)^{1/2}P^*\|\le C\sqrt r$。将 $a$ 分成 $Q_{K_-}a$、$(Q_{K_+}-Q_{K_-})a$、$(I-Q_{K_+})a$ 三项，使用 (1) 得
$$
\Delta(r)^{1/2}
\le C\Big(\sqrt r\, e^{\frac12 K_-\log K_-+CK_-}\|a\|
+\|(Q_{K_+}-Q_{K_-})a\|
+r^{-1/2}e^{-\frac12 K_+\log K_++CK_+}\|a\|\Big).
\tag{3}
$$

取 $r=2^{-j}$，令实数 $K>1$ 解 $K\log K=j\log 2$。对固定且充分大的 $A_0$ 取 $K_-=\lfloor K-A_0 K/\log K\rfloor$、$K_+=\lceil K+A_0 K/\log K\rceil$。由中值定理，$K_\pm\log K_\pm-K\log K=\pm A_0 K+o(K)$。故 (3) 首末项均为 $O(e^{-cK})$。受审稿的 $W_j=(1+j)/\log(e+j)$ 满足 $W_j\asymp K$，所以加权岭增量趋零只需
$$
\|(Q_{K_+}-Q_{K_-})a\|=o(K^{-2}).
\tag{4}
$$

## 3. 可界的目标项与未界的外推项

记 $L=L_{K_-}$、$B=L_{K_+}\setminus L$，$M_{hk}=\langle\Psi_h,\Psi_k\rangle$，$f_h=\langle\Psi_h,a\rangle$。定义实际 Schur 补 $D_B=M_{BB}-M_{BL}M_{LL}^{-1}M_{LB}$。由 (2)，$M_{L\cup B,L\cup B}\succeq C^{-1}e^{-K_+\log K_+-CK_+}I$。将其二次型在内盒系数上取最小值得到 $D_B$ 同一下界。对残量特征 $(I-Q_{K_-})\Psi_h$，$h\in B$，其 Gram 正是 $D_B$，与 $a$ 的配对为 $f_B-M_{BL}M_{LL}^{-1}f_L$。因此
$$
\|(Q_{K_+}-Q_{K_-})a\|=\|D_B^{-1/2}(f_B-M_{BL}M_{LL}^{-1}f_L)\|_{\ell^2(B)} .
\tag{5}
$$

其中直接目标项可估计。实际函数是
$$
d_G(\theta)y(\theta)=y(\theta)\int \xi_\varphi^2
e^{\langle w(\theta),w(\varphi)\rangle}\,dm(\varphi).
$$
指数的第 $n$ 项乘 $y$ 后支撑在 $|h|_1\le n+1$，其 $L^2(m)$ 范数至多 $C(R^2)^n/n!$。因此 $\|f_B\|_2\le C e^{-K_-\log K_-+CK_-}$，结合 $D_B$ 的下界和 $K_\pm\log K_\pm=K\log K+O(K)$ 得
$$
\|D_B^{-1/2}f_B\|_2\le C e^{-\frac12 K\log K+CK}.
$$
从而有可直接代入受审稿式 (6) 的界
$$
\boxed{\displaystyle
\Delta(2^{-j})^{1/2}
\le C e^{-cK}+
C\|D_B^{-1/2}M_{BL}M_{LL}^{-1}f_L\|_2 .
}
\tag{6}
$$
式 (4) 等价于方框中外推范数为 $o(K^{-2})$，由 (5) 和直接目标项的上界得到。该外推范数由实际核的有限 Gram 和真实标签计算。它不是岭增量的下界；若无法证明它小，仍可能有别的岭增量估计。

## 4. 为什么实际创建向量的阶乘尾不能直接填补 (6)

对这个系统，未投影的 $a_y$ 与 $\overline{\operatorname{ran}P^*}$ 的距离严格为正。设 $B_j w=(\cos\theta_j,\sin\theta_j)$，选择一个使 $B_j\ell\ne0$ 的 $j$，这在 $\ell\ne0$ 时必然存在。取实多项式
$$
p(w)=(\|B_jw\|^2-1)L(w),\qquad L(w)=(B_jw)\cdot(B_j\ell),
$$
令 $b_p$ 为其有限阶 Fock 读出。$p$ 在实际两圆上恒为零，故 $P b_p=0$。创建算子的伴随作用在多项式读出上是方向导数 $\partial_\ell$，可由第 $n$ 阶的 $\sqrt{n}$ 系数逐阶核对。于是
$$
\langle b_p,a_y\rangle=\int \xi_\varphi^2\,\partial_\ell p(w(\varphi))\,dm(\varphi)
=2\int \xi_\varphi^2 L(w(\varphi))^2\,dm(\varphi)>0 .
$$
严格正性来自 $L$ 是该圆上非零的一阶角色组合，且 $\xi^2>0$。因此任意 $P^*x$ 都不能在 Fock 范数下逼近未投影的 $a_y$。式 (3) 用谱滤波消除了这个不可见分量；它仍需控制式 (6) 的实际外推。创建向量的阶乘阶数尾和 $d_Gy$ 的阶乘角色尾已用于 (1) 与直接目标项，均未给出 $M_{LL}^{-1}f_L$ 经交叉 Gram 传到窄环带后的加权界。该界是这条近似范围路线的第一个未解决量。
