# 噪声阶段准备稿｜从统一无噪基线接续

日期：2026-12-12（Asia/Shanghai）。

**本页的交付是下一阶段的清楚起点：固定误差入口、目标、算法与验收问题。无噪统一稿和计算精度定理是已有基础；本页列出的新风险率与识别任务尚未启动。** 下文的标签噪声能量式是为交接直接展开的一步代数恒等式，未据此宣布完整带噪 L1–L4 已完成。

## 1. 沿用同一对象，再指定扰动进入哪里

继续使用

$$
x_{t+1}=A_1x_t+A_2x_{t-1},\quad z_t=(x_t,x_{t-1}),\quad
B=[A_1\ A_2],\quad K_G(z,q)=e^{z^\top Gq},
$$

$$
\phi_t=\phi_G(z_t),\quad\kappa_t=\|\phi_t\|^2,\quad
\nu_t=\phi_t/\sqrt{\kappa_t},\quad
W_g=BG^{-1/2}\pi_1.
$$

进入某个噪声模型后，明确保留哪些量，哪些量变为随机或受扰量。

| 入口 | 最小模型 | 对数学对象的直接影响 | 已有可复用基础 |
| --- | --- | --- | --- |
| **过程创新** | $x_{t+1}=Bz_t+\xi_t$ | 下一标签含新创新；后续状态与特征也随之改变 | 线性特征的条件能量式、方向覆盖、递减增益结果 |
| **观测误差** | $\widetilde x_t=x_t+\epsilon_t$ | 两个输入滞后和标签共享测量误差，误差与输入相关 | T5.3 总体回归偏差、T5.4 信息下界、T5.5 去偏矩一致性 |
| **准备与表征扰动** | $\widetilde\phi_t=\phi_t+\Delta\phi_t$，或状态/度量字段受扰 | 特征方向、自核、投影空间及有效目标改变 | 本轮核准备的几何误差半径和输入存储合同 |
| **计算误差** | 层或在线递推另加 $\delta_\ell$ / $\Delta W_t^{\rm comp}$ | 同一数学更新的实际输出发生偏移 | 已完成的任意缺陷传播、反馈闭合、有效位数与范围 |

四种入口可以并存。每条定理先固定单一模型；组合时保留同一目标与读出。零均值、独立性、尾部、相关性是额外概率条件，不由“噪声”这个名称自动给出。

## 2. 首个研究模型：干净特征与带噪标签

建议先处理同一系统的独立单行重启：

$$
Z_t\overset{\rm iid}{\sim}\mu,\qquad
\widetilde y_t=W_g\phi(Z_t)+\xi_t,
$$

$$
\mathbb E[\xi_t\mid Z_t,\mathcal F_{t-1}]=0,\qquad
\mathbb E[\|\xi_t\|^2\mid Z_t,\mathcal F_{t-1}]
\le\sigma^2(Z_t).
$$

$\mu$ 固定在无噪 L3/L4 已研究的分布或分布族中。$\mathcal F_{t-1}$ 包含此前已见状态、已揭晓标签及算法已用随机性；独立重启还明确要求 $Z_t$ 与整个 $\mathcal F_{t-1}$ 独立。仅声明状态序列自身 iid，并不足以排除过去噪声透露未来状态的情形。令标签揭晓前的信息为 $\mathcal F_t^-=\sigma(\mathcal F_{t-1},Z_t)$，标签揭晓后再把 $\xi_t$ 加入 $\mathcal F_t$。这一模型可以是标签通道噪声，也可以表示独立重启只取一步的过程创新。后续将真实长轨迹的过程创新单独处理。

建议先同时记录三种评价量：

| 目标 | 误差 | 要求的结论 |
| --- | --- | --- |
| 干净条件均值 | $\VertW_g\phi(Z)-W_t\phi(Z)\Vert^2$ | 对新的同分布查询的预测风险 |
| 指定完整算子 | $\VertW_t-W_g\Vert_{\rm HS}^2$ | 带噪 L3/L4、目标覆盖、样本复杂度 |
| 含创新的新标签 | $\Vert\widetilde y-W_t\phi(Z)\Vert^2$ | 估计误差与不可预知创新方差的分解 |

对新的查询与新标签 $(Z,\widetilde y=W_g\phi(Z)+\xi)$，假设 $\mathbb E[\xi\mid Z,\mathcal F_t]=0$ 且相应二阶矩有限。平方损失下，条件零均值给

$$
\mathbb E[\|\widetilde y-W_t\phi(Z)\|^2\mid Z,\mathcal F_t]
=\|(W_g-W_t)\phi(Z)\|^2+
\mathbb E[\|\xi\|^2\mid Z,\mathcal F_t].
\tag{N.1}
$$

这个目标表将贯穿后续所有噪声结果。

## 3. 一步能量恒等式：噪声如何进入原无噪证明

保留 source 算法，允许在线增益 $\omega_t$：

$$
W_t=W_{t-1}+
\omega_t\frac{\widetilde y_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*.
$$

定义 $E_t=W_g-W_t$、干净更新前残差 $e_t=E_{t-1}\phi_t$。精确展开

$$
E_t=E_{t-1}
-\omega_t\frac{e_t+\xi_t}{\kappa_t}\phi_t^*,
$$

得到逐样本恒等式

$$
\boxed{
\begin{aligned}
\|E_t\|_{\rm HS}^2
={}&\|E_{t-1}\|_{\rm HS}^2
-\omega_t(2-\omega_t)\frac{\|e_t\|^2}{\kappa_t}\\
&-2\omega_t(1-\omega_t)
\frac{\operatorname{Re}\langle e_t,\xi_t\rangle}{\kappa_t}
+\omega_t^2\frac{\|\xi_t\|^2}{\kappa_t}.
\end{aligned}}
\tag{N.2}
$$

**推导。** 使用
$\|a\phi_t^*/\kappa_t\|_{\rm HS}^2=\|a\|^2/\kappa_t$
和
$\langle E_{t-1},(e_t+\xi_t)\phi_t^*/\kappa_t\rangle_{\rm HS}
=\langle e_t,e_t+\xi_t\rangle/\kappa_t$，
将平方项和交叉项合并即可。

$W_{t-1}$ 对 $\mathcal F_{t-1}$ 可测；$\phi_t,\kappa_t,e_t$ 和实增益 $\omega_t$ 对 $\mathcal F_t^-$ 可测。假设 $\kappa_t>0$，噪声满足 $\mathbb E[\xi_t\mid\mathcal F_t^-]=0$，且下式各项具有有限条件期望。条件期望的交叉项消失，给

$$
\boxed{
\mathbb E[\|E_t\|_{\rm HS}^2\mid Z_t,\mathcal F_{t-1}]
=\|E_{t-1}\|_{\rm HS}^2
-\omega_t(2-\omega_t)\frac{\|e_t\|^2}{\kappa_t}
+\omega_t^2\frac{\mathbb E[\|\xi_t\|^2\mid Z_t,\mathcal F_{t-1}]}{\kappa_t}.}
\tag{N.3}
$$

该恒等式只需要上述可测性和鞅差条件，不需要 iid。要把 $\omega_t(2-\omega_t)\|e_t\|^2/\kappa_t$ 称为非负的能量耗散，再要求 $0\le\omega_t\le2$；等式本身对任意满足可积条件的实增益成立。无噪项和噪声注入项由此使用同一记号。

### 单位增益的实际含义

$\omega_t=1$ 时，交叉项逐样本恰好消失：

$$
\|E_t\|_{\rm HS}^2
=\|E_{t-1}\|_{\rm HS}^2
-\|e_t\|^2/\kappa_t+\|\xi_t\|^2/\kappa_t.
\tag{N.4}
$$

因此单位增益每次完整拟合当前带噪约束。固定查询方向、标量输出、$\kappa=1$ 的例子中，更新后预测就是 $g+\xi_t$；下一次对干净值 $g$ 的误差为 $-\xi_t$，均方误差为噪声方差。

这为后续算法选择提供依据：先给原单位增益的准确风险表现，再分析递减增益、平均或正则化等明确变体。每个变体另写更新式，保留 $N$ 新标签、$M$ 更新和计算预算。

## 4. 带噪二阶矩：沿用真实随机过程

先在 $\mathcal F_t^-$ 可测的实增益和当前噪声条件零均值下，令

$$
P_{\omega,t}=I-\omega_t\nu_t\nu_t^*,\qquad
\Xi_t=\mathbb E[E_t^*E_t].
$$

记 $s_t^2=\mathbb E[\|\xi_t\|^2\mid\mathcal F_t^-]$。在相应二阶矩有限时，逐样本算子恒等式的条件期望为

$$
\mathbb E[E_t^*E_t\mid\mathcal F_t^-]
=P_{\omega,t}E_{t-1}^*E_{t-1}P_{\omega,t}
+\omega_t^2\frac{s_t^2}{\kappa_t}\nu_t\nu_t^*.
$$

两个算子交叉项因条件零均值消失。进一步假设 $\omega_t$ 为确定性序列、$Z_t\sim\mu$ 与整个 $\mathcal F_{t-1}$ 独立、$\mathbb E\|E_{t-1}\|_{\rm HS}^2<\infty$ 及 $\mathbb E[\omega_t^2\|\xi_t\|^2/\kappa_t]<\infty$，精确二阶递推为

$$
\Xi_t=
\mathbb E_{Z}[P_{\omega_t,Z}\Xi_{t-1}P_{\omega_t,Z}]
+\omega_t^2
\mathbb E_Z\left[
\frac{\mathbb E[\|\xi_t\|^2\mid Z_t=Z]}{\kappa(Z)}
\,\nu(Z)\nu(Z)^*
\right].
\tag{N.5}
$$

(N.5) 的条件方差已经对过去再取条件平均，可以随 $t$ 改变；要将噪声注入写成时间不变的固定算子，还需相应平稳方差条件。若增益依赖过去，应保留上面的联合期望，不能将它与 $\Xi_{t-1}$ 解耦。若增益仅为当前输入的确定函数 $\omega_t(Z)$，可利用新输入与过去独立，将该函数连同其平方留在相应的两个积分内。

无噪 L4 已经研究第一项的低谱控制。新问题集中在第二项的累计传播，以及增益怎样平衡目标学习和噪声注入。无限维情形继续使用真实双侧二阶过程，所有范数、目标和数据分布保持一致。

## 5. 真实过程创新为何作为下一步单独处理

考虑

$$
x_{t+1}=Bz_t+\xi_t,\qquad z_{t+1}=Cz_t+(\xi_t,0).
$$

$\phi_t$ 在本步标签揭晓前可见，所以适当鞅差条件下仍可使用 (N.3)。但长期轨道分布、核尺度与激励结构随过程改变，需要新增论证。

| 必须固定的条件 | 作用 |
| --- | --- |
| 初态、创新的条件均值与二阶矩 | 定义预测目标和能量注入 |
| 状态分布的矩或尾条件 | 控制物理输出风险、核尺度、计算范围 |
| 轨道的稳定性或守恒加创新后的增长 | 确定适用的时间尺度 |
| 方向覆盖与依赖结构 | 将预测耗散连接到算子学习 |
| 在线增益和计算精度随时间的选择 | 同时控制统计噪声与实际算术 |

指数核有 $\kappa(z)=e^{z^\top Gz}\ge1$，所以 source 更新中的 $1/\kappa$ 本身不会在原点发散。物理误差和权重准备仍涉及核尺度；有高斯尾的状态也需核实所需指数矩。原线性核中“小自核导致逆矩不可积”的反例继续按原核使用。

## 6. 观测噪声先处理识别

设

$$
\widetilde x_t=x_t+\epsilon_t,\quad
\widetilde z_t=(\widetilde x_t,\widetilde x_{t-1}),\quad
\widetilde y_t=\widetilde x_{t+1}.
$$

代入物理规律：

$$
\widetilde y_t=B\widetilde z_t+
\underbrace{\xi_t+\epsilon_{t+1}-A_1\epsilon_t-A_2\epsilon_{t-1}}_{\zeta_t}.
\tag{N.6}
$$

$\widetilde z_t$ 和 $\zeta_t$ 共享 $\epsilon_t,\epsilon_{t-1}$。因此先明确：

1. 要恢复干净 $B$、指定 $W_g$，还是从观测历史预测下一观测？
2. 已知哪些噪声协方差、独立性或额外观测结构？
3. 单条轨迹的可识别信息够不够，是否需要同系统独立重启？
4. 去偏后求逆如何受到谱截断或正则化保护？

既有成果应直接复用：

| 已有结果 | 当前采用方式 |
| --- | --- |
| T5.3 两滞后测量误差及总体回归极限 | 作为目标偏移和内生相关的起点 |
| T5.4 稳定高斯两点信息下界 | 按原观察预算解释识别限制 |
| T5.5 已知协方差独立块去偏一致性 | 保留原估计器与假设 |
| BCLS 有限样本风险修正 | 在已分析连续高斯模型中，正定即求逆规则可有无限平方风险；有限风险新定理须写明谱截断/正则化与相应偏差 |

原文和修订：[T5](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/2026-11-30/06_noise_and_information.md)、
[N6](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/next_work/2026-11-30/06_noise_information.md)、
[风险复核](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/reviews/2026-12-05/CKD_Next_Results_Review_2026-11-30.md)。

## 7. 建议执行顺序与验收物

```mermaid
flowchart TD
  A["统一无噪对象与计算合同"] --> B["干净特征与噪标签"]
  B --> C["单位增益风险及改动后的算法"]
  C --> D["真实二阶矩与带噪恢复率"]
  B --> E["真实过程创新"]
  E --> F["轨道矩、尺度与方向覆盖"]
  D --> G["合并统计误差与计算误差"]
  F --> G
  H["观测模型与识别条件"] --> I["受控去偏或滤波"]
  I --> G
```

| 顺序 | 具体任务 | 首个交付 | 验收口径 |
| --- | --- | --- | --- |
| N0 | 冻结噪声入口、目标、协议与算法 | 一页模型卡 | 每个随机量的可测性、条件均值/矩、更新和风险明示 |
| N1 | 干净特征/标签噪声 | (N.2)–(N.5) 的完整条件稿，单位增益边界，选定一种变体 | 全部交叉项、噪声注入和目标一致 |
| N2 | 带噪可见/完整恢复 | 在已有分布族下给出均方风险、噪声底或一致性条件 | 真实二阶过程；保留不可见目标误差 |
| N3 | 带噪样本复杂度 | 可检查的 $N(\varepsilon,\sigma)$ 或精度下限 | 偏差、噪声项、参数依赖和算法资源齐全 |
| N4 | 真实过程创新 | 轨道尺度、条件激励及风险定理 | 本步可预测性与长期依赖分别处理 |
| N5 | 观测噪声与去偏 | 可识别目标及受控求逆的有限风险 | 一致性、有限风险、有限仿真均值分别记录 |
| N6 | 准备/计算合成 | 与统一精度章衔接的实际输出界 | 不重复计数；同一前缀、同一读出、同一物理单位 |

本轮仅完成准备，不启动新训练、噪声扫描或长期作业。下一阶段直接从 N0–N1 开始，沿已经固定的对象推进。

## 8. 冻结输入和交接要求

- 主定义、符号和无噪命题：统一总稿。
- 计算条件：NUM-01–08，尤其式 (C.35)–(C.43)。
- 原噪声基础：T5、N6、BCLS 风险修订。
- 每个新增命题记录对象、假设、结论、证明、旧定理依赖、适用范数和状态。
- 单位增益、递减增益、重放、平均、正则化分别写出实际更新；新标签数与更新数各自计数。
- 原始历史材料保持原字节；新的修正与范围变化用单独说明连接。

