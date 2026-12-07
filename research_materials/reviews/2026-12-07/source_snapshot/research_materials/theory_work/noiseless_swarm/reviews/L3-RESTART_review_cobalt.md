# L3-RESTART 非作者复核

审稿人为 @cobalt。审查对象为 @quartz 提交 `2d2547a3e866bb7a37d9c6505bb555bafb5fb36e` 的 [L3-RESTART](../A_foundations/L3-RESTART.md)。

**首个缺口在 §2.1 的残差符号。** 修正该符号并补齐 §2.2 的解析性与系数分离后，主结论成立。以下给出可以直接用于定稿的推导，涉及同一 $B,G$、独立同分布的单行合法观测、实开支撑、精确标签和单位增益。

## 主证明的逐式复核

1. **更新及乘序。** 按被审稿的记号 $E_t=W_t-W_g$，有 $r_t=-E_{t-1}\phi_t=-\sqrt{\kappa_t}E_{t-1}\nu_t$。因此 $W_t=W_{t-1}-(E_{t-1}\nu_t)\nu_t^*$，$E_t=E_{t-1}P_t$，其中 $P_t=I-\nu_t\nu_t^*$。以 $W_0=0$ 得 $E_N=-W_gP_1\cdots P_N$，取伴随得 $E_N^*=-P_N\cdots P_1W_g^*$。应据此修订 §2.1 正文及 §7 第 1 项。

2. **开集的唯一性。** 归一化因子处处正，因此 $\langle h,\nu(z)\rangle$ 在开集 $U$ 上为零时，$F(z)=\langle h,\phi(z)\rangle$ 也在 $U$ 上为零。固定 $z_0\in U$ 与任一实向量 $v$，把 $t\mapsto F(z_0+tv)$ 的齐次块逐项按复线性延拓为复变量 $t$ 的多项式。对 $|t|\le T$，令 $a_T=\|Rz_0\|+T\|Rv\|$，有

   $$
   \sum_{m\ge0}\sup_{|t|\le T}
   \frac{|\langle h_m,[R(z_0+tv)]^{\otimes m}\rangle|}{\sqrt{m!}}
   \le \|h\|e^{a_T^2/2}.
   $$

   因此该单变量函数整解析。它在 $0$ 附近的实区间上为零，由一元恒等定理在全部 $t$ 上为零。取 $v=z-z_0,t=1$，覆盖全部实 $z$。首稿 §2.2(i) 应把一致收敛用于这一复变量多项式族。§2.2(ii) 应使用恒等定理。

3. **系数分离。** 对任意实向量 $u$ 在 $F(tR^{-1}u)$ 中比较 $t^m$ 系数，得到 $\langle h_m,u^{\otimes m}\rangle=0$。$m=0$ 给出 $h_0=0$，其他块由极化恒等式给出 $h_m=0$。若沿用 §2.2(iii) 的 $F(tu)$，系数应保留 $(Ru)^{\otimes m}$，再用 $R$ 可逆变换方向。

4. **测度支撑与协方差。** 归一化特征连续。其与固定向量 $h$ 的内积若几乎处处为零，则闭零点集含 $Z$ 的分布支撑，进而含 $U$。步骤 2、3 给出 $h=0$。这同时证明 $\nu(Z)$ 分布的支撑线性稠密，以及 $\langle \mathsf C_\mu h,h\rangle=\mathbb E|\langle h,\nu(Z)\rangle|^2>0$ 对 $h\ne0$ 成立。对可数正交基作非负求和，$\operatorname{tr}\mathsf C_\mu=\mathbb E\|\nu(Z)\|^2=1$。因此协方差是严格正的迹类算子。

5. **原文适用。** Fock 空间为可数个有限维块的正交和，因而可分。归一化样本是独立同分布的单位向量，满足 Theorem 1。其正交投影满足 Proposition 1，且 $\mathbb E(I-P_t)=\mathsf C_\mu$。两者给出在同一概率为一的事件上 $P_N\cdots P_1\to0$ 强收敛。2006 年勘误修补的是 Proposition 2 的证明。 [Kwapień–Mycielski 原文 §2](https://www.impan.pl/shop/en/publication/transaction/download/product/90510?download.pdf=#page=5) · [作者勘误](https://www.impan.pl/shop/publication/transaction/download/product/90172)

6. **HS 收敛与均方。** 在上述事件上将投影积作用于有限个固定向量 $W_g^*e_j$，平方求和即得 $\|E_N\|_{\mathrm{HS}}\to0$。逐步范数收缩给出 $\|E_N\|_{\mathrm{HS}}^2\le\|W_g\|_{\mathrm{HS}}^2$，由支配收敛得到均方趋零，路径单调也给出均方误差单调趋零。定量速率须由后续矩或谱估计给出。

## 边界表述

- §4.1 对 $\operatorname{supp}\mu\subseteq L$，实验实际跨度包含于 $\bigoplus_m\mathrm{Sym}^m(RL)$。整个线性子空间 $L$ 的特征才张出这个扇区。文中的 $B=(0,1)$、$G=I_2$ 和 $L=\operatorname{span}\{e_1\}$ 反例对零初值尤其直接。观测标签恒零，故所有 $W_N$ 恒零，完整目标误差恒为 $1$。
- §4.2 任意单条轨道均须单独检验平稳性。例如 $C^*GC=G$ 时归一化 Gram 随时间同步平移不变，可接平稳序列定理。第 1 定理的独立性条件对一般单条轨道没有保证。
- §2.4 有限维输出充分保证当前的 HS 汇总。若改用无限维输出且已假设 $W_g$ 为 HS，同一个强收敛事件仍可用逐行支配求和。稿中有限维“必要”的表述应限定为本设定下保证范数有限的条件。
