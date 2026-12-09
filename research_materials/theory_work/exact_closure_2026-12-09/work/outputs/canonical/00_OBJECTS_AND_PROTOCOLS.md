# CKD 的对象、协议与误差量纲

I0.1 规范工作稿。作者为 `chat_219d1dee-0554-8520-36c6-4603ef7912c4`。Git 研究基线为 `da55a1387b638aecd6501b41c5520513ee90014c`。注册表 SHA-256 为 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`，I0.1 注册问题对象按键排序并序列化后实测 SHA-256 为 `dbc2c2a7b2d3845a85b849bfc01e0910f199cf31fc78f9520c9075fafdf825dd`。研究范围与校验方法见[冻结规格](../../plan/00_SCOPE_AND_SUCCESS.md)、[问题注册表](../../plan/04_QUESTION_REGISTER.json)、[整合任务卡](../../tasks/99_INTEGRATION.md)和[完成检查](../../scripts/check_completion.py)。

## 物理系统与表示

令状态和输出维数均为 $d$，拼接维数为 $p=2d$。固定实值无噪 AR(2)、相邻初态 $z_1$ 和实际度量 $G\succ0$。自然轨道使用
$$
x_{t+1}=A_1 x_t+A_2 x_{t-1},\quad z_t=(x_t,x_{t-1}),\quad
C_{\rm sys}=\begin{pmatrix}A_1&A_2\\ I_d&0\end{pmatrix},\quad z_{t+1}=C_{\rm sys}z_t .
$$
$B=[A_1\ A_2]$，物理标签为 $y_t=Bz_t$。取 $w=G^{1/2}z$，在实对称 Fock 空间 $\mathcal H=\bigoplus_{k\ge0}\mathrm{Sym}^k(\mathbb R^p)$ 中用
$$
\phi(z)=\bigoplus_{k\ge0}\frac{w^{\otimes k}}{\sqrt{k!}},
\qquad \kappa(z)=\|\phi(z)\|^2=K_G(z,z)=e^{\|w\|^2},
\qquad \nu(w)=\kappa(z)^{-1/2}\phi(z).
$$
原核 $K_G(z,z')=\exp(z^\top Gz')$。$\pi_1$ 是 Fock 一次块，$W_g=BG^{-1/2}\pi_1$，因此 $W_g\phi(z)=Bz$，$\|W_g\|_{\rm HS}^2=\operatorname{tr}(BG^{-1}B^\top)$。$\nu$ 用作单位投影方向。用它写核时，source 的系数为
$$
\frac{K_G(z_t,z_s)}{K_G(z_s,z_s)}
 =\left(\frac{\kappa_t}{\kappa_s}\right)^{1/2}\langle \nu(w_t),\nu(w_s)\rangle .
$$
在实际 $G$ 下自核恒定时该比值前的自核因子为 1。改变实际 $G$ 会同时改变 $w$、核和 $W_g$ 的坐标表达。Fourier 展开可复化这些实算子，$*$ 统一表示 Hilbert 伴随。守恒、多频、对角化和小除数条件随定理声明。见 [A 线共同合同](../../tasks/A_L1_L2_ALL_REMAINING.md#21-系统目标更新和误差)、[B 线共同合同](../../tasks/B_DEPTH_ALL_REMAINING.md#2-每个命题必须冻结的对象与量词)与 [C 线共同合同](../../tasks/C_L3_L4_ALL_REMAINING.md#1-固定模型量词与资源)。

## 访问协议、乘序与计数

| 协议 | 观察与计算 | 支撑子空间 |
| --- | --- | --- |
| 自然单轨单遍 source | 一个固定系统和初态。第 $t$ 次先用 $W_{t-1}$ 预测，再揭晓 $y_t$，更新一次。处理 $N$ 条标签时，更新数 $M=N$。 | $S=\overline{\operatorname{span}}\{\phi(z_t):t\ge1\}$，由整条无限轨道定义。 |
| i.i.d. 单行重启 source | 固定系统与 $G$。每次独立抽取一次初始拼接 $Z_i$，用其真实标签 $BZ_i$ 更新一次，保留跨重启的读出 $W_i$。重启数、新标签数、更新数均为 $N=M$。 | $S=\overline{\operatorname{span}}\{\nu(w):w\in\operatorname{supp}\mu\}$，$\mu$ 为白化状态的 Borel 分布。 |
| 固定前缀同层迭代 | 每个自然前缀从 $v^{(0)}=0$ 出发，单位层步长。前缀长度 $T\ge1$，末槽可见的已揭晓标签数 $N=T-1$，$L\ge0$ 只计计算层。 | 同一前缀、同一真实标签和同一 $G$ 分别定义 source 与 matched row(source)。 |

source 从 $W_0=0$ 起步，约定 $E_t=W_g-W_t$。令 $r_t=y_t-W_{t-1}\phi(z_t)$，$P_t=I-\nu(w_t)\nu(w_t)^*$，$\mathcal Q_N=P_1\cdots P_N$，空积为 $I$。有
$$
W_t=W_{t-1}+\frac{r_t\phi(z_t)^*}{\kappa_t},\qquad
E_t=E_{t-1}P_t,\qquad E_N=W_g\mathcal Q_N,\qquad E_N^*=P_N\cdots P_1W_g^*.
$$
$P_t$ 保持协议对应的 $S$，在 $S^\perp$ 上恒等。使用相反误差符号的历史手稿须先变换符号，平方量保持一致。见 [A0](../../inputs/round2/results/A_L1_L2/A0_errata.md)、[R0.3 勘误](../baseline/L1_CANONICAL_ERRATUM.md)和 [C0](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)。

## 固定前缀的 source 与 matched row(source)

记 $Q_{ts}=\mathbf 1_{s\le t}K_G(z_t,z_s)/K_G(z_s,z_s)$，$Q_{tt}=1$，$Z_t=\sum_{s\le t}Q_{ts}$，$A_{ts}=Q_{ts}/Z_t$，$D_A=\operatorname{diag}(A)$。此处 $Z_t$ 为行分母，重启的随机初始拼接用 $Z_i$ 并由上下文标明。若两种分母同段出现，行分母写作 $Z_t^{\rm row}$。$Q$ 是前缀矩阵，$\mathcal Q_N$ 是 Hilbert 投影积。

对 $H=Q$ 或 $A$，令 $D_H=\operatorname{diag}(H)$，则
$$
v^{(\ell+1)}=(I-H)v^{(\ell)}+(H-D_H)y,\qquad
r^{(\ell+1)}=(I-H)r^{(\ell)}+D_Hy,\qquad r^{(0)}=y,
$$
其中 $r^{(\ell)}=y-v^{(\ell)}$ 是分析中的物理残差。预测的第 $t$ 行只读 $y_s$（$s<t$）。matched row(source) 两头共用含对角的 $Z_t$，$A_{tt}=1/Z_t$，$A_{11}=1$。两系统有同一固定点 $v^*$，由 $v_t^*=\sum_{s<t}Q_{ts}(y_s-v_s^*)$ 给出，$v_T^*=W_{T-1}\phi(z_T)$。有限层传播分别由 $I-Q$ 与 $I-A$ 决定。

在半径平方 $x>0$ 的实际守恒圆中，$Q_{ts}=\mathbf 1_{s\le t}e^{-x}e^{x\cos(\theta_s-\theta_t)}$。裸核分母 $D_t=\sum_{s\le t}e^{x\cos(\theta_s-\theta_t)}$ 给 $Z_t=e^{-x}D_t$，所以 $A_{tt}=e^x/D_t$。保留 $D_Ay$，首槽始终满足 $r_1^{(\ell)}=y_1$。见 [B0 E01–E02、E08](../../inputs/round2/results/B_exact_depth/B0_canonical_corrections.md)和 [B 线公式合同](../../tasks/B_DEPTH_ALL_REMAINING.md#2-每个命题必须冻结的对象与量词)。

## 四层指标

| 层 | 量与阈值 | 条件和边界 |
| --- | --- | --- |
| L1 预测 | 原单位 $\|r_t\|_2$，相对量 $\|r_t\|_2/\|y_t\|_2$。层迭代另用同一物理标签的末槽误差 $\|r_T^{(L)}\|_2$。 | 相对一致性沿全部非零标签位置取极限。其集合有限时相对渐近指标不适用，零标签位置保留原单位残差。 |
| L2 可见恢复 | $D_N=\|W_N-W_g\Pi_S\|_{\rm HS}$，率注明使用 $D_N$ 或 $D_N^2$。 | 静态缺口 $\Delta_S=\|W_g\Pi_{S^\perp}\|_{\rm HS}$。完整误差满足 $\|E_N\|_{\rm HS}^2=\Delta_S^2+D_N^2$。 |
| L3 完整恢复 | $W_N$ 在 HS 中趋于同一物理 $W_g$，概率语义按协议注明。 | i.i.d. 单行重启的目标条件是 $\operatorname{ran} W_g^*\subseteq S$。静态壳覆盖与访问顺序分别给条件。 |
| L4 率与复杂度 | 重启的完整均方 $a_N=\mathbb E\|E_N\|_{\rm HS}^2$。RMS 为 $\sqrt{a_N}$。 | 均方容差 $\varepsilon$ 使用阈值 $h=\varepsilon$，RMS 容差 $\varepsilon$ 使用 $h=\varepsilon^2$。$a_0=\|W_g\|_{\rm HS}^2$，$h\ge a_0$ 时允许 $N=0$。 |

固定前缀另有求解误差 $v_T^{(L)}-v_T^*$。从 L2 接到原单位预测时，用 $(W_{T-1}-W_g\Pi_S)\phi(z_T)$ 及因子 $\|\phi(z_T)\|=e^{\|w_T\|^2/2}$。层误差还需在同一前缀合入求解误差。出现归一化平方缺口时明写分母，例如 $a_0>0$ 时用 $\Delta_S^2/a_0$。传播的带权块最大范数为 $\|u\|_*=\max_{t\le T}\sqrt t\,\|u_t\|_2$，其真实诱导范数为 $\|I-A\|_{*\to *}=\max_t(1-A_{tt}+\sum_{s<t}A_{ts}\sqrt{t/s})$。二槽勘误给出它与对应缩放谱范数的严格差别。见 [R0.1](../baseline/PROPAGATION_NORM_ERRATUM.md)、[R0.3](../baseline/L1_CANONICAL_ERRATUM.md)、[B0](../../inputs/round2/results/B_exact_depth/B0_canonical_corrections.md)与 [C1](../../inputs/round2/results/C_L3_L4/C1_FINITE_N.md)。

每条结论标明固定系统 $\forall N$、固定系统无界坏子序列、或 $\forall N\,\exists\mathcal P_N$ 的族反例。固定 $L$、固定 $T$ 与联合路径分别核对。有限项证书的范围由其索引、余项和认证边界给出。逐项来源、审稿与采用状态见[规范总索引](06_THEOREM_MAP.md)和[覆盖稿](../integration/I0_COVERAGE.md)。
