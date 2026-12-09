# L3 目标相关的完整恢复

I0.1 规范工作稿。使用[共同合同](00_OBJECTS_AND_PROTOCOLS.md)的同一物理 $W_g$、实际 $G$、单位增益和真实无噪标签。必须先固定访问过程。此卷的概率结论使用独立单行重启，静态缺口由相应分布的支持决定。

## C0 的完整目标充要条件

固定白化初值的 Borel 分布 $\mu$，每次从中独立抽取 $w_i$，用 $Z_i=G^{-1/2}w_i$ 和单一真实标签 $BZ_i$ 执行一次 source 更新。令 $S=\overline{\operatorname{span}}\{\nu(w):w\in\operatorname{supp}\mu\}$。归一化映射连续，单位特征分布的支撑与该像有相同闭张成。可分空间上，C0 使用独立有效性定理和可数稠密集，取得共同概率一事件，使 $P_N\cdots P_1\Pi_S$ 强趋于零。在同一事件上对有限输出基展开，再以正交投影的收缩作支配，有
$$
W_N\longrightarrow W_g\Pi_S\quad\text{几乎必然且均方},\qquad
a_N\longrightarrow\|W_g\Pi_{S^\perp}\|_{\rm HS}^2 .
$$
因此完整恢复 $W_g$ 的充要条件是 $\operatorname{ran}W_g^*\subseteq S$。该条件只需要覆盖实际一次目标方向。若 $\operatorname{supp}\mu$ 含非空实开集，Fock 评价的解析唯一性给 $S=\mathcal H$。证明及乘序订正见 [C0](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)与 [R0.4](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md)。

在 $W_g\ne0$ 和固定核度量下，$\mu_\eta=(1-\eta)\delta_0+\eta\,\operatorname{Unif}(R_0\mathbb B_p)$ 对每个 $\eta>0$ 都有完整恢复。前 $N$ 次均落在 0 的事件概率为 $(1-\eta)^N$，这些真实标签全零。由此 $a_N\ge(1-\eta)^Na_0$，对每个固定有限 $N$，$\eta\downarrow0$ 的族上确界为 $a_0$。这个结果限定了只知道开集支撑的分布族。定量结论在下一卷使用统一质量、几何和目标能量参数。见 [C0 的混合反例](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)。

## C3 可检验支持条件及退化界

$\Omega=\mathsf L\mathbb B_p$ 是中心白化椭球，$\mu=\eta U_\Omega+(1-\eta)\nu_\Omega$，污染概率 $\nu_\Omega$ 全部位于同一闭椭球。预先给定 $\eta\ge\eta_0>0$、$0<s_-\le \sigma_{\min}(\mathsf L)\le\sigma_{\max}(\mathsf L)\le s_+<\infty$。C3.1 的全支持小球界为
$$
\mu(B(w,h))\ge\eta_0(h/(2s_+))^p,\qquad w\in\Omega,\quad 0<h\le s_+ .
$$
把单位球内的小球中心向内平移，再经 $\mathsf L$ 映射，两侧体积比例给出该式，即使 $w$ 在边界。$\Omega$ 包含 $B(0,s_-)$，每个一次方向有可用的正负差分节点，故支持稠密而完整目标可恢复。族一致均方还使用统一 $\|BG^{-1/2}\|_{\rm HS}^2\le A_0$。C3.2–.3 的谱条件和整数见 [L4 卷](05_L4_RATES_AND_COMPLEXITY.md)。C3.4 分别用主分量权重 $\eta\downarrow0$、轴趋零和实际物理读出能量放大给出退化边界。轴精确退化到第一坐标轴时，真实一次第二坐标方向可以完全不可见。去掉 $A_0$ 约束而保持同一白化盘时可用 $G_s=s^2I_2$，固定物理系统 $B=[0,-1]$，使真实误差按 $s^{-2}$ 放大。见 [族参数](../theory/C3_distribution_family.md)、[可检验表](../checks/C3_parameter_schema.json)和[C3.4](../theory/C3_boundaries.md)。

## 历史完整壳、轴点与归一化缺口

C4.0 整理的是已审历史结论。对 $s=r^2$，径向核为
$$
K_{\rm rad}(s,t)=\sum_{k\ge0}\frac{(st)^k}{4^k k!(p/2+1)_k}.
$$
它可写成修正 Bessel 函数。有限互异正壳的归一化静态平方缺口为 $1-\mathbf1^\top K_{\rm rad}^{-1}\mathbf1$，其中矩阵在所有正节点上评价。单壳简化成 $1-1/K_{\rm rad}(s,s)$。采样子集的特征张成较小，完整壳缺口给该子集的下界。以普通 Bessel $J_{p/2}$ 的正零点除以固定 $\sqrt a$ 所得半径（$a>0$），保留历史上的有限范数零化见证，给非零一次目标正缺口。半径零另按原 Fock 常数块处理。见 [C4.0 主入口](../theory/C4_established_shells.md)与 [Bessel 附页](../theory/C4_established_shells_addendum.md)。

等差平方半径 $r_j^2=j/\rho$ 在 $\rho\le1/(2\pi)$ 有非零一次目标的正静态缺口。临界见证保存全部正零点，消去有限负零点。若消去 $J>p/4$ 个，径向加权平方项由 $O(k^{p/2-2J-1})$ 可和。$\rho>1/(2\pi)$ 时使用严格的整函数唯一性条件。沿各坐标轴的正负点覆盖一次块，交叉二次方向仍可遗漏。完整球面则由每条线的奇偶部分覆盖整个对称 Fock 空间。见 [历史 C0](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)、[专项勘误](../../inputs/round2/inputs/audit/CKD_Proof_Corrections_2026-12-07.md)和 [C4.0 附页](../theory/C4_established_shells_addendum.md)。

## C4 指定交替偏移壳的全部参数

令 $s_j=[j+(-1)^j/4]/\rho$（$j\ge1,\ \rho>0$），奇列为 $(2n+3/4)/\rho$，偶列为 $(2n+9/4)/\rho$，两者均从 $n=0$ 开始。$S_\rho$ 为这些半径 $\sqrt{s_j}$ 的完整壳特征闭张成。C4.1 的任何单位一次向量 $L_e(w)=e\cdot w$ 有径向范数
$$
\|L_e(w)F(w\cdot w)\|^2=\|F\|_{\rm rad,p}^2
=\sum_{k\ge0}|a_k|^2\,4^k k!(p/2+1)_k,\quad F(s)=\sum_{k\ge0}a_ks^k .
$$
球面一次角分量的正交提取保持 $F(0)$，缩小范数。故 $\Delta_{S_\rho}^2=a_0G_\rho^2$，其中 $G_\rho^2=\sup_{F\ne0,\,F(s_j)=0}|F(0)|^2/\|F\|_{\rm rad,p}^2$，只取有限径向范数。证明见 [C4.1](../theory/C4_radial_interface.md)。

| 非零物理目标的参数 | 静态平方缺口 | C4.2–C4.4 的决定性证明 |
| --- | --- | --- |
| $0<\rho<1/(2\pi)$ | 严格正 | 双正弦构造零化全部正节点，径向范数有限且常数项非零。 |
| $\rho=1/(2\pi)$ | 严格正 | 移去有限简单负零点，保留全部正节点并由圆周界认证可和系数尾。 |
| $\rho>1/(2\pi)$ | 零 | 右半平面 Green 恒等式限制正零点密度，使任何可行径向函数在 $0$ 的值为零。 |

零读出在所有参数下为零。正缺口区可用任意给定的合法有理 $r\in(0,\rho]$ 和证明给出的 $U(p,(2J-3/4)/r)$，认证 $\Delta_{S_\rho}^2\ge a_0/U(p,(2J-3/4)/r)$。前 $m$ 个完整壳的 Gram 缺口单调从上侧逼近无限缺口。见[严格两侧](../theory/C4_irregular_regions.md)、[临界](../theory/C4_critical.md)、[相图和认证](../theory/C4.md)。历史等差壳与此处的交替节点各用其自身证据。

C4.5 若每一壳选中的概率 $q_j>0$ 且 $\sum q_j=1$，条件角分布在其壳上全支撑，则独立单行重启的真实支撑闭张成为 $S_\rho$，C0 给 $a_N\to\Delta_{S_\rho}^2$。因此非零目标在严格超临界区完整恢复，在其余区有正的动态均方极限。归一化方向恒为单位长，支配界用 $a_0$，不需径向矩假设。确定访问顺序另需相应投影积极限条件。静态遗漏方向则适用于任一只访问该支持的顺序。见[C4.5 动态证明](../theory/C4_dynamic_bridge.md)与[定理索引](06_THEOREM_MAP.md)。
