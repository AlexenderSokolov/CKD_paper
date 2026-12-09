# C3.1–C3.4 独立对抗审查

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| C3.1 | 4b71c420d96ba6ba2833f95b0c71bf3dde0db7f8ecb7465cfcc59f596c9bbd86 |
| C3.2 | 3c53bb9f55eb0835473b943521ca62119ea1abee5a9fcf8d62c48d1a736ba85a |
| C3.3 | 5c45bec41a1c42e595421c4b1f4d1cfa58b8cccad7db4796a391e67a91b9cecc |
| C3.4 | 820e1016df9e2b6fb4fb79b7574964e05dc79d356445456d50dbcf22f3d6702f |

**C3.1、C3.2、C3.3、C3.4 均 PASS。** 作者 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab，审稿人未参与推导。所审界是冻结椭球污染族的统一完整均方充分界。实例的有理整数为给定保守包络的首充分值。

## C3.1 边界小球、主分量及实际对象

写 $w=\mathsf Lx$，$\|x\|\le1$。以 $(1-b)x$ 为心、半径 $b=h/(2s_+)$ 的开球满足 $\|u\|<1$ 和 $\|u-x\|\le b(1+\|x\|)\le 2b$，在闭椭球边界仍有整个截球。施以 $\mathsf L$ 时体积同乘 $|\det\mathsf L|$，与归一化均匀概率的分母抵消。故对每个支持点、所有 $0<h\le s_+$ 得 $\mu(B(w,h))\ge\eta_0(h/(2s_+))^p$，不依赖污染密度。$kt=s_-$ 时节点仍在闭支撑，$\eta=1$ 时污染任意，$\eta>0$ 使闭支撑完整。实际 $z=G^{-1/2}w$ 每次给一对相邻初态，唯一真标签仍为 $Bz$。开椭球的 Fock 评价恒零推出全部齐次块恒零，归一化因子正而不改变闭张成。

## C3.2 全支撑样本尾及真实一次方向尾

单位特征的高斯内积给 $1$-Lipschitz。令 $s=\|S_\lambda\nu(w)\|$，半径 $h=\ell s/2\le s_+$，可将方向内积下界 $s/2$ 和全支持质量相乘，得到局部样本指数 $2/(p+2)$。两节点差分的 Fock 余项包含真实的 $e^{-t^2/2}$，步长在 $t=\min(s_-,1)\lambda^{1/[3(p+2)]}$ 时平衡两端，得到所报一次方向尾。

更紧路径按实际外轴界截取整个 Fock 评价，$k>m$ 时 $e s_+^2/k\le1/2$，平方尾至多 $2^{-m}\le\lambda$。由同一分布的真实低谱二次型控制均匀主分量上的多项式 $L^2$ 范数，参数 $\eta_0^{-1/2}$ 来自去掉污染后的权重，未使用不交换谱投影的序关系。在任意最大值点 $x$ 向椭球内各点 $y$ 取短线段，用一元余弦展开得到导数上界；缩至 $[0,1]$ 是 $4m^3$。原体积缩小到 $b^p=(8m^3)^{-p}$，所以最大值与 $L^2$ 的转换适用于包括边界的全部最大点。目标一次系数在 $[-s_-,s_-]e$ 用同一一元导数界。由此得样本 $\lambda m^{3p}$ 与一次方向 $\lambda m^{3p+6}$。正谱层饼和 $m\le M+1+2\log(1/\lambda)$ 给全支撑负矩，积分仅需严格 $\gamma<1$。两类实际例，即单位盘带原点污染和正轴不等的椭球，均代入了同一认证参数范围。

## C3.3 非交换真实二阶递推与整数

真实投影乘序给 $Q_{n+1}=\mathbb E[P_wQ_nP_w]$，条件化依赖下一重启与前缀独立。$a_n-a_{n+1}=\operatorname{tr}(\mathsf C Q_n)$，期望的迹类范数由 $a_0$ 支配。审查用单位盘的物理 $g=y$ 作非交换检验，$\mathsf Cg$ 在正规三次坐标 $y^3/\sqrt{6}$ 上有系数 $\mathbb E[e^{-\|w\|^2}y^4]/\sqrt6>0$，所以一般 $Q_0=g\otimes g$ 不与 $\mathsf C$ 交换。正文只把 $H_\delta=(\mathsf C\vee\delta I)^{-\gamma}$ 与 $\mathsf C$ 交换；先用有界算子把两个投影展开，再用正 $Q_n$ 进行迹配对。最后在正谱测度上单调收敛，无零谱质量。负矩累计、Hölder、倒幂递推、已有误差为零的吸收边界和 $a_0\le A_0$ 均成立。固定分布的共同概率一事件来自 C0 的单位方向强收敛，族一致结论通过同一常数约束每个实际分布的期望。

两例的整数证书用 $p=2,\eta_0=1/2,s_-=1/2,s_+=1,M=6,\gamma=1/2$。从 $\sqrt2<3/2,e^{1/2}<2$ 得 $D<64$，$A\le4225,J\le65536$。不调用作者多项式展开，另用 $I_0=2,\ I_q=2\cdot7^q+4q I_{q-1}$ 重算 $\int_0^\infty e^{-u/2}(7+2u)^q\,du$，得到 $H_{\rm upper}=3030763958388294844313$。证书首整数 73484241371723886420743169822624455267535752 满足 $1+2(N-1)<(4H_{\rm upper})^2\le1+2N$，只认证保守包络。$a_0=0$ 时任何非负阈值零步可取，正 $a_0$ 的单分布在 $t\ge a_0$ 时也可直接用零步，族一致可对 $t\ge A_0$ 统一取零。RMS 按平方阈值换算。

## C3.4 删除条件时的实际边界

固定真实 $B=[0,-1],G=I_2$，以每次独立混合的原点成分事件得 $(1-\eta)^N$ 下界，未假定其他路径上的原点更新无效。每个 $\eta>0$ 保持覆盖，$\eta_0\downarrow0$ 的失败先固定 $N$ 再取权重极限。轴缩放用同一批单位盘样本耦合。每个正轴仍满维，固定有限 $N$ 时，连续实际标签和投影更新使 $W_N$ 趋零，误差用 1 支配。零轴极限中第二坐标一次物理目标与第一轴特征真正正交，缺口为 1。

删除能量界的见证固定 AR(2) 而跨系统实例改变度量，物理初态及读出按 $G_s=s^2I_2$ 同步变为 $s^{-1}w$ 和 $s^{-1}[0,-1]\pi_1$，对应白化分布仍是同一单位盘。每个具体实例内读出固定，整个误差过程按 $s^{-2}$ 缩放。由独立性和 Jensen，一阶均值仅给平方误差下界。单位盘协方差正迹为 1、秩大于一，故 $\|\mathsf C\|<1$，相应均值下界在每个有限 $N$ 严格正，能够证明删除能量上界后没有任何有限的绝对族上界。四种退化的量词和实际模型均合格，不把它们写成固定非退化分布的最优性证书。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/C3.md](../theory/C3.md) | b96e2ed03b986c872513b894eb8373f9dc2b0e9fa26744cfbfb9ab9572c21842 |
| [outputs/theory/C3_boundaries.md](../theory/C3_boundaries.md) | fc16a0a8f72ba7514c732b07e126790894f5a5987d511d954660526bdf0f212a |
| [outputs/theory/C3_distribution_family.md](../theory/C3_distribution_family.md) | a21eecab1f7e0d60f477092557ccb39c110845f017e5fd900686417aa0fcf957 |
| [outputs/theory/C3_spectral_conditions.md](../theory/C3_spectral_conditions.md) | d39616f4e8a359b3837b8b6c9ed9ccdc016a36ecd099415ee034fe90662670f9 |
| [outputs/checks/C3_finite_N_certificate.json](../checks/C3_finite_N_certificate.json) | 2cada53a85af89eab0c37f16ea7bbe6c9eb7d2d3cd9fd0497b8a3d2e1972a7a8 |
| [outputs/checks/C3_finite_N_certificate.py](../checks/C3_finite_N_certificate.py) | be3a31fc50140969eca277ca35ffb4b5d8366a5032a1f81495d600837618786d |
| [outputs/checks/C3_parameter_schema.json](../checks/C3_parameter_schema.json) | 1262e4abb97461f1bf8c3adfd81ab603166cc6b11491c87f305673eebc66a5c1 |
| [outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | 32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb |
