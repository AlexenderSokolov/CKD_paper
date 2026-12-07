# 01｜定义、时序与基线

<a id="claim-t0-rep"></a>

## T0-REP｜预测一次究竟能看到什么

一条轨迹由同一个系统 $B=[A_1\ A_2]\in\mathbb R^{d\times2d}$ 和初态 $(x_1,x_0)$ 生成。位置 $t=1,\ldots,T$ 看到 $x_0,\ldots,x_t$，用 $z_t=(x_t,x_{t-1})$ 预测 $y_t=x_{t+1}=Bz_t$。旧标签 $y_s=x_{s+1}$ 在 $s<t$ 时已揭晓。并行训练可在运算外使用本位标签评分。

| 对象 | 含义 |
| --- | --- |
| $C=\begin{pmatrix}A_1&A_2\\I&0\end{pmatrix}$ | 拼接状态推进器，$z_{t+1}=Cz_t$ |
| $v_t^\ell$, $v_t^*$ | 固定前缀的第 $\ell$ 层 direct 输出、固定点输出 |
| $V^\ell$, $Y$ | 分别把 $v_t^\ell$, $y_t$ 按行堆叠，皆为 $T\times d$ |
| $\phi_t$, $\kappa_t$ | 特征 $\phi(z_t)\in\mathcal H$，自核 $\|\phi_t\|^2$ |
| $W_g$, $W_h$, $W_t$ | 指定物理标签表示、指定有效标签表示、看完第 $t$ 个标签后的在线估计 |
| $\eta$, $\omega_t$ | 固定前缀深度迭代步长、另行定义的在线松弛增益 |
| $T$, $L$, $N$ | 预测位置的数目、在固定前缀上的计算层数、已执行的在线更新次数 |
| $\theta$ | 离线训练后在测试时冻结的网络权重 |
| $S$, $\Pi_S$ | 轨迹特征闭张成空间及正交投影 |

状态拼接的第一块更新为 $Bz_t$，第二块保存 $x_t$。反过来，从任何满足该推进式的拼接轨迹读出第一块，第二块的移动关系保证它满足原二阶递推。Direct 迭代标签 $y_t$。Lifted 迭代标签 $z_{t+1}=(y_t,x_t)$，只读出第一块。对 lifted 递推取第一块，若核权重、步长相同且初值投影一致，得到同一个 direct 递推。逐层归纳即得所有位置、所有层的读出等价。这个条件也约束任何会通过改变输出通道反过来改变注意力权重的实现。

<a id="claim-t0-tar"></a>

## T0-TAR｜固定点和在线更新如何对应

写 $K_{ts}=\langle\phi_t,\phi_s\rangle$，
$\mathsf A_{ts}=\mathbf1_{s\le t}d_t K_{ts}c_s$，$\mathsf A_{<}$ 是去掉对角的部分。只讨论 $d_t,c_t,\kappa_t>0$ 的位置。对固定非零步长 $\eta$，固定前缀迭代和固定点方程为

$$
V^{\ell+1}=V^\ell-\eta(\mathsf A V^\ell-\mathsf A_{<}Y),
\qquad \mathsf A V^*=\mathsf A_{<}Y.
$$

三角矩阵有正对角，故固定点唯一，且各行递推只依赖此前位置的固定点。设物理有符号残差 $r_t=y_t-v_t^*$。第 $t$ 行在消去 $d_t$ 后给出
$\kappa_tc_tv_t^*=\sum_{s<t}K_{ts}c_sr_s=W_{t-1}\phi_t$，其中
$W_{t-1}=\sum_{s<t}c_sr_s\phi_s^*$。因此

$$
h_t=\kappa_tc_ty_t,\quad
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t},\quad
W_t=W_{t-1}+\frac{(h_t-W_{t-1}\phi_t)\phi_t^*}{\kappa_t},\qquad W_0=0.
$$

| 规则 | $c_s$ | $d_t$ | 有效标签 $h_t$ | 更新前物理读出 |
| --- | --- | --- | --- | --- |
| raw | $1$ | $1$ | $\kappa_ty_t$ | $W_{t-1}\phi_t/\kappa_t$ |
| source | $1/\kappa_s$ | $1$ | $y_t$ | $W_{t-1}\phi_t$ |
| row(raw) | $1$ | $1/\sum_{s\le t}K_{ts}$ | $\kappa_ty_t$ | 同 raw |
| row(source) | $1/\kappa_s$ | $\big(\sum_{s\le t}K_{ts}/\kappa_s\big)^{-1}$ | $y_t$ | 同 source |

两种 row 的适用条件是相应行和为正。用度量指数核时，两者分别使用 logits $z_t^\top Gz_s$ 与 $z_t^\top Gz_s-z_s^\top Gz_s$。行尺度同乘方程两侧，有限层矩阵仍会改变。双头使用移位标签时，正负支路各自的 softmax 分母也必须按目标方程匹配。S05 §5.4 给出零值 BOS 的打分和边界条件。

秩一增量使 $W_t\phi_t=h_t$。与任何保持 $W\phi_t$ 不变的增量 $D$ 相比，它沿正交方向，因为
$\langle (h_t-W_{t-1}\phi_t)\phi_t^*,D\rangle_{\rm HS}=\langle h_t-W_{t-1}\phi_t,D\phi_t\rangle=0$。
所以这是到约束集的正交投影。$\omega_t=1$ 对应该固定点解释。一般在线增益 $\omega_t$ 乘在秩一增量上，需要单独构造固定前缀方程或网络。

**编号对齐。** 项目原稿 Theorem 2 是下一节的预测预算。Sander–Peyré (2025) Theorem 2 是一阶正交线性任务下的预测一致性及几乎处处以指数速率恢复线性算子，核为点积。两份稿子的编号重合。原论文 §4.3 Proposition 5 与附录 A.8 给出显式 Attention，包括 softmax。§4.1 Proposition 3 给出核下降的三角系数，§4.2 Proposition 4 接到投影积。其 softmax 的联合长度深度主张在 Appendix A.9 中是猜想。出处见 [Sander–Peyré，arXiv v2](https://arxiv.org/html/2410.03011v2)。

<a id="claim-t0-pred"></a>

## T0-PRED｜已有预测预算的核对

设同一个有界线性算子 $W_g:\mathcal H\to\mathbb R^d$ 在所有研究时刻实现 $y_t=W_g\phi_t$，令 $E_t=W_g-W_t$。有限维输出保证有界算子具有有限 HS 范数。对 source 或 matched row(source) 的精确固定点，$r_t=E_{t-1}\phi_t$。令 $P_t=I-\phi_t\phi_t^*/\kappa_t$，则 $E_t=E_{t-1}P_t$。由于 $P_t$ 与 $I-P_t$ 的值域正交，

$$
\|E_{t-1}\|_{\rm HS}^2-\|E_t\|_{\rm HS}^2
=\frac{\|r_t\|^2}{\kappa_t},\qquad
\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}=\|E_0\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2.
$$

若 $\sup_t\kappa_t<\infty$，原单位残差的平方和也有限，因而趋零。无噪预算、有限前缀插值、在线算子恢复是三项独立检查。四层研究目标如下。

| 层级 | 固定对象 |
| --- | --- |
| L1 | 轨迹同一时间线上 $y_t-v_t^*$ |
| L2 | $(W_N-W_g)\Pi_S$ |
| L3 | 完整、预先指定的 $W_g$ 在 HS 范数下的恢复 |
| L4 | 同一完整目标的定量恢复率 |

以纯线性特征时物理算子 $B$ 可直接兼任 $W_g$。在指数核，$B$ 嵌入一次特征块后才得到指定的 $W_g$。固定 $T$ 增加 $L$ 的求解误差、给定 $L$ 增加 $T$ 的真实末位误差、随 $N$ 更新的恢复是不同的量词。证书还分开浮点输出、精确同层输出、数学固定点和真实末位标签。

<a id="claim-t0-geo"></a>

## T0-GEO｜三类系统

| 系统 | 参数与用途 |
| --- | --- |
| 守恒族 | $a=1$，$Q\in O(d)$，$|\tau|<1$，$A_1=\tau(Q-I)$，$A_2=Q$。$G_\tau$ 的特征值为 $1\pm\tau$ |
| 共同阻尼族 | $A_1=a\tau(Q-I)$，$A_2=a^2Q$，$a>0$；$a<1$ 时全部模态模长为 $a$。线性特征的方向恢复另见 T4 |
| R1 | 根为 $1,\rho$，$0<\rho<1$，方向向单个方向塌缩。用作同一前缀的单遍与批量识别分离例 |

令 $H=G_\tau=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix}$。在 $a=1$，$C_1^\top HC_1$ 的三个独立块为
$(A_1+\tau I)^\top(A_1+\tau I)+(1-\tau^2)I$、
$(A_1+\tau I)^\top A_2$、$A_2^\top A_2$。代入得到 $I,\tau I,I$。反过来右下块给 $A_2\in O(d)$，右上块即给 $A_1=\tau(A_2-I)$。令 $D_a=\operatorname{diag}(aI,I)$，直接分块乘得 $C_a=aD_aC_1D_a^{-1}$。对应度量为 $D_a^{-\top}HD_a^{-1}$，每更新一次平方能量乘 $a^2$。比较 R1 与共同阻尼时要用方向、根模长和归一化噪声单位一起核对。

## 版本和既有证据

| 层次 | 本轮定位 |
| --- | --- |
| 本地基线 | 新克隆在 `02698c446bd0357e2626da279e547ed02c96d21f`，启动时工作树干净，切出本地研究分支。仓库无受跟踪的 AGENTS.md，工作区祖先路径亦未发现。采用用户给出的项目指令与仓库 `docs/WORKFLOW.md` |
| 论文与历史证明 | 基线 `paper/ckd_two_lag_revised.tex` 索引章节。源标签在 `paper/sections`；较早整理位于 `research_materials/theory`，历史来源路径由 `research_materials/provenance` 追溯 |
| 当前专题整理 | 附件 S00–S13，含较新的证明、问题定位和命题状态。S10 映射原稿九项，S11 映射 REP/TAR/PRED/GEO/IMP/REC/CMP。从 S00–S13 的来源标注可定位原 Notion 页 |
| 冻结实验 | `68dfcbe609d47c9437132970b9fb252772a807f4` 的 `runs/route_a` 和 `experiments/route_a_local`。这些路径当前 main 有移除，冻结版本的 Git 对象及远端引用仍可读取 |
| 本轮材料 | 新增证明、CPU 核对和实验预案。已存在的周期闭式、R1、A5、交替固定层候选另登记为复核或修正 |

| 已有证据 | 本轮用途 |
| --- | --- |
| M1 | 校准有效标签、指定六周期和相位签名，分开稳态与 cycle256 |
| M2 | 共享度量与合法状态轨迹的生成参照，复用既有预算和两滞后对照 |
| M3 | 双头逐层、A5、长序列 FP64 异常的既有证据。19/380 配置越某项阈值，均发生于 $T=64$、source 求和、$\eta=1$ |
| R1 | 20 个历史可辨识系统，固定同一前缀区分真实尾部、全域误差、OLS 与重放 |
| 正式训练 | 7 模型 × 2 数据组 × 5 种子，70 次，各 100 epochs。调参 84 次，各 10 epochs |
| 训练协议 | 原单位、所有有效位置 MSE。训练位置数 16、32、64。正式选模和主测试的评价为 $T=32$ 末八步的逐轨迹 NMSE，输入真实历史 |

冻结证据来源见 [evidence_index.csv](evidence_index.csv)。输入 ZIP 与两份指定文件的哈希分别为 `3eb5a5fc29d5e13210b0030b4ed78cd208004e25b3b025cb7e40229adfb4f987`、`b85be602729f5669ef07c683cb7df5dc65e7863fafd5c6d066a1a2cce29f54e4`（计划）和 `814b3a1dc521ba28c86e610a06afce58a3d3eb4c3bc2a6d0739d7593149b14df`（背景）。
