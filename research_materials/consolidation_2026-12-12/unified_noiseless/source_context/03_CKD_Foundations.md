# 03｜理论基础：表示、目标、预测预算、共享几何

先读近期统一定义 S1、相容性 S2，再查早期 REP/TAR/CMP/PRED/GEO 的完整证明。末尾附原稿主结果与附录，历史记号与最新定义有差异时不要直接混用。


---

## 原始证据：research_materials/theory_work/2026-11-30/01_definitions_and_baseline.md

[固定版本原文](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory_work/2026-11-30/01_definitions_and_baseline.md)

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


---

## 原始证据：research_materials/theory_work/2026-11-30/02_target_compatibility.md

[固定版本原文](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory_work/2026-11-30/02_target_compatibility.md)

# T1｜有效目标与六周期的局部有符号残差

对指定的单位幅度六周期和仿射核 $K(z,z')=1+z^\top z'/64$，按 $t=1,\ldots,6$ 访问，raw 的六相位稳态物理残差为
$$
r_i^\infty(\vartheta)=\frac{(-1)^i}{130}\cos(3\vartheta),\qquad i=1,\ldots,6.
$$
在相容相位 $\vartheta_0=\pi/6$ 两侧，令 $\delta=\vartheta-\vartheta_0$。各位置的一阶系数为 $(-1)^{i+1}3/130$，逐相余项至多为 $(9/260)|\delta|^3$。同轨迹、同核下的 source 对所有相位均有零稳态残差。

<a id="claim-cmp-02"></a>

## CMP-02、CMP-03、CMP-04｜周期评价空间、稳态公式与尺度

**对象与条件。** 周期 $P\ge1$，特征 $\phi_i$ 属于实 Hilbert 空间，标签 $y_i\in\mathbb R^d$。特征和标签从起点按同一固定访问顺序重复。周期证明中的正来源尺度 $c_i$ 也按该周期重复，$\kappa_i=\|\phi_i\|^2>0$。取 $S_P=\operatorname{span}\{\phi_1,\ldots,\phi_P\}$ 的正交坐标，$n=\dim S_P$。令 $\Phi\in\mathbb R^{P\times n}$ 的第 $i$ 行是 $\phi_i^\top$，$\Gamma=\Phi\Phi^\top$，$D=\operatorname{diag}(\kappa_i)$，$J=\operatorname{tril}(\Gamma,-1)$，$M=D+J$。令 $Z\in\mathbb R^{P\times(P-n)}$ 的列构成 $\mathcal N=\ker\Phi^\top$ 的正交基。每列 $\xi$ 是一条特征关系 $\sum_i\xi_i\phi_i=0$。$\mathbf h,\mathbf y,\mathbf r\in\mathbb R^{P\times d}$ 逐行堆叠各相位的列标签或残差的转置。

**时序与单位。** 在任意固定前缀 $T$，记 $H_{ts}=\mathbf1_{s\le t}\langle\phi_t,\phi_s\rangle$，即该前缀 Gram 阵的因果下三角部分。三角固定点满足 $H D_c(\mathbf y-\mathbf v^*)=D D_c\mathbf y$，其中此式的 $D,D_c$ 均按前缀取对角。正的查询行尺度同步乘在方程两侧时从固定点方程消去。第 $t$ 行右端的预测形式只用 $s<t$ 已揭晓的标签，故从 $W_0=0$ 的在线算子为
$$
h_t=\kappa_tc_ty_t,\quad
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t},\quad
r_t=y_t-v_t^*,\quad
W_t=W_{t-1}+c_t r_t\phi_t^*.
$$
于是 raw 取 $c_t=1$，其 $h_t=\kappa_t y_t$，约束残差 $h_t-W_{t-1}\phi_t=\kappa_t r_t$。source 取 $c_t=1/\kappa_t$，其 $h_t=y_t$，约束残差等于物理残差。matched row 保留相应规则的固定点，适用于所用正行尺度。

**证明。** 写 $P_i=I-\phi_i\phi_i^*/\kappa_i$ 为正交投影。在线更新为
$$
W_i=W_{i-1}P_i+\frac{h_i\phi_i^*}{\kappa_i}.
$$
一周期的行算子线性部分按访问顺序在右侧乘 $P_1\cdots P_P$。在 $S_P$ 上，若列向量依次经过 $P_1,\ldots,P_P$ 后范数保持，则它在每步范数保持，故逐步不变且与全部 $\phi_i$ 正交。唯一满足条件的可见向量为零。$S_P$ 有限维，单位球面紧，所以 $\rho=\|P_P\cdots P_1|_{S_P}\|_2<1$。一周期的仿射映射因此有唯一可见固定点，所有初值的可见分量以 $O(\rho^k)$ 收敛。$S_P^\perp$ 上的分量在所有读出中消失。

在稳态周期开始处写算子 $W_\circ$。令 $\mathbf u=D_c\mathbf r^\infty$，其中本段 $D_c=\operatorname{diag}(c_i)\in\mathbb R^{P\times P}$。周期更新首尾相等给出 $\Phi^\top\mathbf u=0$。逐相位展开更新前读出得
$$
M\mathbf u=\mathbf h-\Phi W_\circ^\top.
$$
对于自由度 $P-n>0$，压缩矩阵 $M_{\mathcal N}=Z^\top MZ$ 满足
$$
M_{\mathcal N}+M_{\mathcal N}^\top
= Z^\top(D+\Gamma)Z=Z^\top DZ\succ0.
$$
所以 $M_{\mathcal N}$ 可逆。用 $\mathbf u=Z\Theta$ 代入并左乘 $Z^\top$ 得
$$
\mathbf u=Z(Z^\top MZ)^{-1} Z^\top\mathbf h.
$$
当 $P=n$ 时，$\mathcal N=\{0\}$ 直接给出 $\mathbf u=0$。对 raw，$\mathbf r^\infty=\mathbf u$，约束残差为 $D\mathbf r^\infty$。对 source，$\mathbf r^\infty=D\mathbf u$，约束残差同样为 $D\mathbf u$。对两种规则，稳态残差全为零等价于 $Z^\top\mathbf h=0$，也等价于 $\mathbf h$ 的每列属于 $\operatorname{col}\Phi$，即存在一个共同算子实现全部有效标签。结论适用于固定顺序的重复访问。

对 raw 且 $P>n$，令 $\varepsilon_{\rm mis}=\|Z^\top\mathbf h\|_F$。由于 $Z$ 的列正交，
$$
\frac{\varepsilon_{\rm mis}}{\sigma_{\max}(M_{\mathcal N})}
\le\|\mathbf r^\infty\|_F
\le\frac{\varepsilon_{\rm mis}}{\sigma_{\min}(M_{\mathcal N})},\qquad
\max_i\|r_i^\infty\|_2\ge
\frac{\varepsilon_{\rm mis}}{\sqrt P\,\sigma_{\max}(M_{\mathcal N})}.
$$
若 $\mathbf y=\Phi W_g^\top$，则 $Z^\top\mathbf h=Z^\top D\Phi W_g^\top$。对任意常数 $\bar\kappa$，可用
$$
\varepsilon_{\rm mis}
\le \|\kappa-\bar\kappa\mathbf 1\|_\infty\|\Phi\|_2\|W_g\|_F
$$
给出上界。若要从 $U_\kappa=Z^\top D\Phi$ 得到正下界，大小由 $W_g^\top$ 在 $\operatorname{row}(U_\kappa)$ 的投影决定，其乘上 $\sigma_{\min}^{+}(U_\kappa)$ 即给出下界。投影为零时目标仍相容。

**来源与状态。** 有效标签和同步行缩放见 S02（TAR-01、TAR-02、TAR-04）。周期公式、相容性和奇异值界为 S08（CMP-02、CMP-03、CMP-04）的既有结果，本轮复核。满行秩边界见 S09 的仿射三周期，独立复核记录见 [proof_review.md](proof_review.md)。

<a id="claim-t1-p6-01"></a>

## T1-P6-01｜固定幅度的全相位稳态公式

**对象。** 取 $\omega=\pi/3$，$x_t=\cos(t\omega+\vartheta)$ 和 $x_{t+1}=x_t-x_{t-1}$。初态为 $x_0=\cos\vartheta,x_1=\cos(\vartheta+\omega)$，故改动初相时幅度保持为 $1$。采用 $z_t=(x_t,x_{t-1})$、$y_t=x_{t+1}$、$\phi_t=(1,z_t/8)^\top$。设 $u=\cos\vartheta$，$v=\cos(\vartheta+\omega)$，$w=v-u$。按下表从上到下访问，然后从首相位开始重访。

| $i$ | $z_i$ | $y_i$ | $\phi_i^\top$ | $\kappa_i$ |
| --- | --- | --- | --- | --- |
| 1 | $(v,u)$ | $w$ | $(1,v/8,u/8)$ | $1+(v^2+u^2)/64$ |
| 2 | $(w,v)$ | $-u$ | $(1,w/8,v/8)$ | $1+(w^2+v^2)/64$ |
| 3 | $(-u,w)$ | $-v$ | $(1,-u/8,w/8)$ | $1+(u^2+w^2)/64$ |
| 4 | $(-v,-u)$ | $-w$ | $(1,-v/8,-u/8)$ | $1+(v^2+u^2)/64$ |
| 5 | $(-w,-v)$ | $u$ | $(1,-w/8,-v/8)$ | $1+(w^2+v^2)/64$ |
| 6 | $(u,-w)$ | $v$ | $(1,u/8,-w/8)$ | $1+(u^2+w^2)/64$ |

令 $a_i=i\omega+\vartheta$。恒等式 $2\cos\omega=1$ 给出指定递推。对任意 $\vartheta$，两坐标 $\cos a_i,\cos(a_i-\omega)$ 决定 $\cos a_i,\sin a_i$，因为 $\sin\omega\neq0$。因此这六个状态对互异，基本周期为 6。自核的统一界为
$$
1+1/128\le \kappa_i\le 1+3/128,
$$
因为 $\cos^2 a_i+\cos^2(a_i-\omega)=1+\tfrac12\cos(2a_i-\omega)$。

**相位变化下的评价空间。** 记 $C_i=\cos(i\omega)$、$S_i=\sin(i\omega)$，$\mathbf 1$ 为六维全一向量。两条输入坐标是 $C,S$ 的线性组合，系数矩阵的行列式为 $\sin\omega$，因此
$$
E=\operatorname{col}\Phi(\vartheta)=\operatorname{span}\{\mathbf 1,C,S\}.
$$
三个方向互相正交且非零，所以对所有 $\vartheta$，$\operatorname{rank}\Phi=3$，左零空间 $\mathcal N=E^\perp$ 及其正交投影固定。令 $q_i=(-1)^i$ 则 $q\in\mathcal N$，且 $y\in E$，其中 $W_g=(0,8,-8)$ 实现原标签。

**第一步，求有效标签在左零空间里的分量。** 对 raw 用 $h_i=\kappa_i y_i$ 并展开三角乘积，
$$
\begin{aligned}
h_i
&=\frac{65}{64}\cos(a_i+\omega)
  +\frac{1}{128}\cos(2a_i-\omega)\cos(a_i+\omega)\\
&=\frac{65}{64}\cos(a_i+\omega)
  +\frac{1}{256}\big[\cos(3a_i)+\cos(a_i-2\omega)\big]\\
&=\frac{259}{256} y_i+\frac{\cos(3\vartheta)}{256}\,q_i .
\end{aligned}
$$
最后一步用 $3\omega=\pi$，所以 $\cos(a_i-2\omega)=-\cos(a_i+\omega)$。于是
$$
\Pi_{\mathcal N}\mathbf h=\frac{\cos(3\vartheta)}{256}\,q,
\qquad
\varepsilon_{\rm mis}=\frac{\sqrt6}{256}|\cos(3\vartheta)|.
$$
在相容点 $\vartheta_0=\pi/6$ 可取 $W_h=(259/256)W_g$，source 在所有相位可用 $W_g$。

**第二步，保留访问顺序并求压缩矩阵在 $q$ 上的作用。** 写 $b_i=z_i/8$。由上表 $b_3=b_2-b_1$、$b_{i+3}=-b_i$、$q_{i+3}=-q_i$，以及 $\sum_{j=1}^3q_jb_j=0$。对 $i=1,\ldots,6$，
$$
(Mq)_i=\sum_{j\le i}q_j+b_i^\top\sum_{j\le i} q_jb_j=\frac{q_i-1}{2}+e_i .
$$
加权部分和 $\sum_{j\le i}q_jb_j$ 在第二个三相与第一个三相相同，故 $e_{i+3}=-e_i$。六维空间中满足这一反对称性的向量组成三维子空间，由 $C,S,q$ 张成。去掉 $E$ 后，$\Pi_{\mathcal N}Mq$ 因此平行于 $q$。又 $\Gamma q=0$ 且 $M+M^\top=D+\Gamma$，故
$$
\frac{q^\top Mq}{q^\top q}
=\frac{q^\top Dq}{2q^\top q}
=\frac{1}{12}\sum_{i=1}^6 \kappa_i
=\frac{65}{128}.
$$
这里 $\sum_i\cos(2a_i-\omega)=0$。因此对所有 $\vartheta$，$\Pi_{\mathcal N}Mq=(65/128)q$。由 CMP-03 的可逆性，解 $\Pi_{\mathcal N}M\mathbf r^\infty=\Pi_{\mathcal N}\mathbf h$、$\mathbf r^\infty\in\mathcal N$ 即得
$$
\boxed{r_i^\infty(\vartheta)=q_i\cos(3\vartheta)/130.}
$$
这是更新前物理残差。对应的 raw 约束残差为 $\kappa_i q_i\cos(3\vartheta)/130$。

**退化条件与幅度边界。** 对指定核和幅度，raw 相容当且仅当 $\vartheta=\pi/6+k\pi/3$（$k\in\mathbb Z$），这些零点均为一阶。上述同一证明也适用于 $x_t=\alpha\cos(t\omega+\vartheta)$、$\phi_i=(1,z_i/s)^\top$ 的任意 $\alpha>0,0<s<\infty$：有效标签的 $q$ 分量系数变为 $\alpha^3\cos(3\vartheta)/(4s^2)$，压缩特征值变为 $(1+\alpha^2/s^2)/2$，故
$$
r_i^\infty=q_i\frac{\alpha^3}{2(s^2+\alpha^2)}\cos(3\vartheta).
$$
任意正幅度和有限正尺度的零点均保持一阶。$\alpha=0$ 时轨迹退化成零固定轨迹，有效标签为零，从 $W_0=0$ 的残差处处为零。单独取 $\alpha=2,s=1,\vartheta=0$ 复得 S09 的 $\pm4/5$。冻结生成器中 $\alpha=2,s=4$ 的整数初态例为 $\pm1/5$。这两例的具体幅度来源与指定的单位幅度、$s=8$ 例各有明确的参数对应。

**来源与状态。** 目标对象与既有回归点见 F00.1、E02、E03，未缩放仿射核的整数例见 S09。全相位闭式及其余项为本轮候选结论，独立复核记录见 [proof_review.md](proof_review.md)。

<a id="claim-t1-p6-02"></a>

## T1-P6-02｜有符号系数、严格余项和配对

对任意实数 $\delta=\vartheta-\pi/6$，
$$
r_i^\infty(\pi/6+\delta)=\frac{(-1)^{i+1}}{130}\sin(3\delta)
=\frac{3(-1)^{i+1}}{130}\delta+R_i(\delta),
\qquad |R_i(\delta)|\le\frac{9}{260}|\delta|^3.
$$
Taylor 定理在零点的二阶展开给出 $|\sin u-u|\le |u|^3/6$，因为三阶导数绝对值至多为一，故上述界在整个实轴成立。$\delta\neq0$ 时相对于线性项的误差至多为 $(3/2)\delta^2$。在 $0<|\delta|<\pi/3$ 内，$\sin(3\delta)$ 与 $\delta$ 同号，所以奇数相位的首项同侧，偶数相位反侧。最近的非零相位根在 $|\delta|=\pi/3$。当 $|\delta|\le0.1$ 弧度，线性项的相对余项至多为 $1.5\%$。

这里特征和标签都随相位改变。$E$ 固定来自两条特征列的可逆旋转表示，$M$ 仍随相位变化。闭式对全部相位成立，因为 $\Pi_{\mathcal N}M(\vartheta)q=(65/128)q$ 对全部相位成立。另一种核对是在相容点微分方程，$M'\mathbf r^\infty$ 因 $\mathbf r^\infty=0$ 消失，$(259/256)\mathbf y'$ 位于固定的 $E$，$\Pi_{\mathcal N}\mathbf h'=-(3/256)q$ 给出同一系数。约束残差的对应一阶系数为 $\kappa_i(\pi/6)(-1)^{i+1}3/130$。按相位顺序，$\kappa(\pi/6)=(259/256,259/256,131/128,259/256,259/256,131/128)$。

**给 T6 的配对。** 取 $\delta\in\{0,\pm0.01,\pm0.04\}$ 弧度，每条轨迹的初态分别由 $x_0,x_1$ 的余弦式生成，共用系统、幅度、核与访问顺序。signed 量统一定义为真值减更新前预测，使用原始 $x$ 单位。$\delta>0$ 时首相位的 raw 稳态为正，依次交替。配对 $-\delta$ 时六相位同幅反号，单位幅度 source 对照全为零。独立复核记录见 [proof_review.md](proof_review.md)。

## 暂态、有限前缀计算与数值核对

| 对象 | 预测误差或差值 | 极限或对照 |
| --- | --- | --- |
| 周期暂态 | $r_{6k+i}-r_i^\infty$ | 固定相位与核，按周期数几何收敛 |
| 固定前缀深度误差 | $v_t^L-v_t^*$ | 固定 $T$，取 $L\to\infty$ 时由层迭代稳定性控制 |
| 稳态物理残差 | $r_i^\infty$ | 长期重复访问各相位，使用原标签单位 |

在固定前缀中 $V^L-V^*=(I-\eta\mathsf A)^L(V^0-V^*)$，实际残差为 $y_t-v_t^L=r_t-(v_t^L-v_t^*)$。例如指定 raw 核取 $\eta=1$，下三角误差矩阵的对角元模至多 $3/128$，对每个固定 $T$ 层求解收敛。在相容点，复算得到第 256 周期与稳态的最大差为 $0.00429655045$。第 256 周期的六相残差与 E03 的记录最大相差 $2.09\times10^{-14}$。E03 的 $\mathtt{limit\_signed}$ 与 $\mathtt{cycle256\_signed}$ 分别对应前述两种时间对象。联合长度和层数则见 T3。

[check_t1.py](verification/check_t1.py) 用周期仿射映射的三维固定点作独立参照，也复算左零空间公式。冻结相容点、零相位以及 $\delta=\pm0.01$ 作为回归点，$\delta=\pm0.04$ 和 $\pm0.003$ 检查未参与推导的两侧扰动。在 $|\delta|=0.04$ 时，算得首相位残差幅度约为 $0.000920863133$，线性余项为 $2.21379\times10^{-6}$，解析上界为 $2.21539\times10^{-6}$。脚本还核对 E03 的第 256 周期、source 的残差单位，以及 S09 的整数对照。余项和相容条件由上面的解析证明保证，精度提升核对用于查出访问次序和读出换算错误。


---

## 原始证据：research_materials/theory/01_representation.md

[固定版本原文](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory/01_representation.md)

# 01｜动力学与状态表示

← [CKD 研究总纲](../README.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [02｜目标与归一化](02_targets.md) →

二阶递推可以通过状态拼接写成一阶系统。CKD 的研究从这里继续：**给定同一条拼接轨迹，核、归一化和因果更新怎样决定预测结果？**

本页先说明拼接表示，再定义可用的历史信息与 CKD 更新。核心结论是：同一标量权重下，direct 预测与 lifted 预测的第一块在每一层完全相同；正对角的因果系统则给出唯一、前缀一致的固定点。这两个接口把后续的目标分析和预测理论接到同一套算法上。

返回 [CKD 研究总纲](../README.md)。


## 1. 研究对象：时间阶数、状态与核特征

### 1.1 时间阶数、状态维数和特征维数

统一令 $x_t\in\mathbb R^d$。二阶线性递推是

$$
x_{t+1}=A_1x_t+A_2x_{t-1},
\qquad A_1,A_2\in\mathbb R^{d\times d}.
$$

“阶数为二”描述右端使用了 $t$ 和 $t-1$ 两个时刻；“状态维数为 $d$”描述同一时刻有多少个坐标。拼接后

$$
p_t=\begin{pmatrix}x_t\\x_{t-1}\end{pmatrix}\in\mathbb R^{2d}.
$$

当 $d=1$ 时，拼接状态是二维；当每一步有 $d$ 个坐标时，拼接状态有 $2d$ 个坐标。核随后把这个状态映到特征空间，例如仿射特征 $(1,p_t)$ 或指数核的无限维特征。时间阶数、拼接维数和特征维数分别描述这三个环节。


<a name="page-detail-01"></a>

<details>
<summary>维数示例：标量、向量与有限阶递推</summary>


| 例子 | 时间阶数 | 每步状态维数 | 拼接或自然状态维数 |
|---|---|---|---|
| 标量 $x_{t+1}=-x_t-x_{t-1}$ | 二阶 | $d=1$ | $p_t\in\mathbb R^2$ |
| 向量 $x_{t+1}=A_1x_t+A_2x_{t-1}$，$d=4$ | 二阶 | $d=4$ | $p_t\in\mathbb R^8$ |
| 向量 $x_{t+1}=Mx_t$，$x_t\in\mathbb R^2$ | 一阶 | $d=2$ | 自然状态已在 $\mathbb R^2$ |
| 标量 AR($p$) | $p$ 阶 | $d=1$ | 拼接状态在 $\mathbb R^p$ |
| 二阶标量配仿射核 | 二阶 | $d=1$ | 状态二维，特征三维 |


</details>


本文以给定递推及其拼接表示为对象。特定初值可能让轨迹落在更小的不变子空间，退化系数也可能降低最小实现阶数。若要进一步确定最小阶数，就需要结合系数、定义域和允许的初始历史，检查两个滞后是否都发挥作用。

### 1.2 同一个线性目标可以使用不同核特征

数据可以来自线性递推，但算法使用非线性特征。设

$$
B=[\,A_1\ \ A_2\,]\in\mathbb R^{d\times2d},
\qquad y_t=x_{t+1}=Bp_t.
$$

使用线性核时，$\phi(p)=p$，目标表示矩阵就是 $B$。使用仿射核时，$\phi(p)=(1,p)$，目标表示为 $(0,B)$。使用度量指数核时，目标可以只作用在指数特征的 degree-one 分量，其余分量的系数取零。三种选择都可能表示同一个线性目标，但它们的自核 $\kappa_t=\lVert\phi_t\rVert^2$、周期评价矩阵的秩和 CKD 权重不同。

状态拼接提供递推所需的历史，核特征决定哪些目标能由一个线性算子表示。对 raw CKD，这项检查落在实际约束 $\kappa_ty_t$ 上：原目标 $y_t$ 与缩放目标的可实现性都影响预测分析。[02｜目标与归一化](02_targets.md) 的 TAR-02 将给出这个有效目标，[03｜可实现性与周期失配](03_compatibility.md) 再用特征关系判断其相容性。


<a name="rep-01"></a>

## 2. REP-01｜状态拼接精确重写动力学

### 结论

给定确定性的二阶递推

$$
x_{t+1}=g(x_t,x_{t-1}),\qquad x_0,x_1\in\mathbb R^d,
$$

定义 $z_t=(x_t,x_{t-1})$，则

$$
z_{t+1}=F(z_t),
\qquad
F(a,b)=(g(a,b),a).
$$

原序列与从 $z_1=(x_1,x_0)$ 出发的拼接序列一一对应。在线性情形，

$$
z_{t+1}=Cz_t,\qquad
C=\begin{pmatrix}A_1&A_2\\I_d&0\end{pmatrix}.
$$

这个等价只依赖递推定义与初始历史。证明的思路是逐块检查：第一块执行原更新，第二块保存上一时刻的状态。


<a name="rep-01-proof-1"></a>

<details>
<summary>REP-01 证明：正向构造、反向恢复与有限阶推广</summary>


从满足原递推的序列出发，直接计算

$$
z_{t+1}=(x_{t+1},x_t)
=(g(x_t,x_{t-1}),x_t)
=F(z_t).
$$

反过来，从初值 $z_1=(x_1,x_0)$ 迭代 $F$。写 $z_t=(a_t,b_t)$，则更新的第二块满足 $b_{t+1}=a_t$。由初值和归纳，$a_t=x_t$、$b_t=x_{t-1}$；第一块满足 $a_{t+1}=g(a_t,b_t)$，正好恢复原递推。拼接状态恰好保留原递推所需的历史，全部坐标都由同一条观测序列确定。

在线性情形，把两个块写成矩阵乘法便得到 companion 矩阵 $C$。其第一块输出是 $Bz_t$，第二块只是把当前状态移到历史槽中。

对于有限阶

$$
x_{t+1}=\sum_{j=1}^pA_jx_{t-j+1},
\qquad
\zeta_t=(x_t,x_{t-1},\ldots,x_{t-p+1}),
$$

拼接空间为 $\mathbb R^{pd}$；第一块行是 $[A_1\ \cdots\ A_p]$，其余块行在次对角位置放置 $I_d$，把历史逐格后移。相同归纳证明给出一阶表示。这就给出了有限阶递推的一阶表示。采用某个核分析学习时，接下来应在这个拼接空间中核验该核及其收敛条件。


</details>


### 从表示进入学习问题

在拼接空间应用 CKD 保证，需要进一步给定核表示、表示范数、几何结构，以及深度与上下文的关系。原稿追踪的是其中一个具体机制：自核沿轨迹变化时，raw CKD 的有效目标随位置缩放，缩放后的目标可能失去线性可实现性。

例如，$x_{t+1}=-x_t-x_{t-1}$、$(x_0,x_1)=(1,2)$ 的三周期轨迹，在齐次线性核下具有唯一的深度固定点，而该固定点的预测残差趋于 $9/7$。它把表示、求解和预测三个问题放在同一个可手算实例中，完整证明见 [03｜可实现性与周期失配](03_compatibility.md)。

同一三周期改用仿射核后，常数特征使三个周期点的评价矩阵满秩，raw 的周期稳态预测残差为零。这个对照紧接 $9/7$ 例说明：核决定有效目标的评价空间。结论的范围是该有限周期上的约束。

## 3. 因果更新：用已经观察到的目标预测下一步

原稿从 $t=1$ 开始预测。初始观测为 $x_0,x_1$；位置 $t$ 的输入是 $p_t=(x_t,x_{t-1})$，待预测目标是 $y_t=x_{t+1}$。对任意 $s<t$，$y_s=x_{s+1}$ 已经出现在当前上下文中；而 $y_t$ 尚未观察到。

因此 direct CKD 写成

$$
v_t^{\ell+1}
=v_t^\ell-\eta\sum_{s\le t}A_{t,s}
\bigl(v_s^\ell-\mathbf1_{s<t}y_s\bigr),
\qquad v_t^\ell\in\mathbb R^d.
$$

两个索引条件对应信息流的两个部分：$s\le t$ 保留自位置预测值 $A_{t,t}v_t^\ell$；$s<t$ 只读取已经观察到的历史目标。若目标和也包含对角项 $A_{t,t}y_t$，当前位置便会提前读到待预测的答案。

对于长度为 $T$ 的前缀，令 $V^\ell$ 的第 $t$ 行为 $(v_t^\ell)^\top$，$Y$ 的第 $t$ 行为 $y_t^\top$，并令 $D_A=\operatorname{diag}(A_{11},\ldots,A_{TT})$。正确矩阵式是

$$
V^{\ell+1}=V^\ell-\eta\bigl(AV^\ell-(A-D_A)Y\bigr).
$$

矩阵 $A-D_A$ 严格下三角：第 $t$ 行只读取 $s<t$ 的目标，$Y$ 的最后一行也随之被排除。这个矩阵形式统一表达了每个位置可见的历史。prepared-token 的移位目标头按同一信息结构构造，详见 [07｜Attention 实现与深度](07_realization.md)。

lifted CKD 使用整块目标 $z_{s+1}=(x_{s+1},x_s)$，同样限于 $s<t$。在当前位置，第二块已经可见，第一块仍是待预测值；逐项检查这两个块的数据索引，就能核验实现的因果性。


<a name="rep-02"></a>

## 4. REP-02｜原稿 Theorem 1：direct 与 lifted 逐层等价

### 完整陈述

固定同一条数据序列、同一个因果标量矩阵 $A$、同一步长 $\eta$ 和相同深度。direct 迭代使用上节公式；lifted 迭代使用

$$
u_t^{\ell+1}
=u_t^\ell-\eta\sum_{s\le t}A_{t,s}
\bigl(u_s^\ell-\mathbf1_{s<t}z_{s+1}\bigr),
\qquad u_t^\ell\in\mathbb R^{2d}.
$$

令 $\Pi_x:\mathbb R^{2d}\to\mathbb R^d$ 取第一块。如果每个位置的初始化满足

$$
v_t^0=\Pi_xu_t^0,
$$

则对每个 $t$、每个 $\ell\ge0$，

$$
v_t^\ell=\Pi_xu_t^\ell.
$$

这就是原稿 **Theorem 1, Exact direct–lifted equivalence**（thm:equivalence）。共同的标量权重是关键条件：线性投影能与每项加权更新交换，再由初始化开始逐层归纳。


<a name="rep-02-proof-1"></a>

<details>
<summary>REP-02 完整证明：投影与标量加权更新交换</summary>


由于 $\Pi_x$ 为线性映射，而每个 $A_{t,s}$ 和 $\eta$ 都是标量，将 $\Pi_x$ 作用于 lifted 更新得到

$$
\begin{aligned}
\Pi_xu_t^{\ell+1}
&=\Pi_xu_t^\ell
-\eta\sum_{s\le t}A_{t,s}
\bigl(\Pi_xu_s^\ell-\mathbf1_{s<t}\Pi_xz_{s+1}\bigr)\\
&=\Pi_xu_t^\ell
-\eta\sum_{s\le t}A_{t,s}
\bigl(\Pi_xu_s^\ell-\mathbf1_{s<t}y_s\bigr).
\end{aligned}
$$

第二个等号使用了 $\Pi_xz_{s+1}=x_{s+1}=y_s$。因此 $\Pi_xu^\ell$ 遵循与 direct 输出 $v^\ell$ 完全相同的递推。

在 $\ell=0$ 时，假设保证二者一致。若某一层对所有位置都有 $\Pi_xu_s^\ell=v_s^\ell$，则把它代入上式，右侧逐项等于 direct 的更新，故 $\Pi_xu_t^{\ell+1}=v_t^{\ell+1}$。由深度归纳，结论对所有层成立。

上述证明使用线性投影、共同标量权重和初始化匹配。它适用于任意对角值；正对角将在固定点唯一性中使用。若同一有限前缀上的两套迭代都收敛，对逐层等式取极限，还得到固定点第一块相同。


</details>


### 在同一计算上比较两种表示

给定共同权重，直接预测第一块与先预测整块再投影，具有完全相同的输出。这让 direct pair-kernel 和 lifted predictor 可以共用后续的固定点分析。lifted 第二块的性质则由它自己的读出对象决定。

实现这条等式时，要同时匹配输入 $p_t$、特征 $\phi_t$、列校正、步长和初始化投影。标准 softmax 的权重实现与 prepared tokens 见 [07｜Attention 实现与深度](07_realization.md)；目标在特征中的可实现性进入下一页的目标分析。


<a name="rep-03"></a>

## 5. REP-03｜固定点唯一与前缀一致

### 当前陈述

固定前缀长度 $T$，设 $A$ 下三角且 $A_{t,t}>0$，深度步长 $\eta\ne0$。CKD 固定点是

$$
AV^*=(A-D_A)Y
$$

的唯一解。若不同长度前缀上的 $A_{t,s}$ 在共同位置保持相同，则两个前缀的固定点在共同位置也相同。

前缀一致性要求共同位置使用相同权重。原稿的核公式 $A_{t,s}=\mathbf1_{s\le t}d_tK(p_t,p_s)c_s$ 在标度由该行可见信息确定时满足这一条件。若标度依赖最终截断长度，应先核验共同位置的权重。


<a name="rep-03-proof-1"></a>

<details>
<summary>REP-03 证明：逐行回代只读取过去</summary>


因为 $A$ 下三角且对角非零，它可逆；固定点唯一。逐行看，第 $t$ 行可改写为

$$
A_{t,t}v_t^*
=\sum_{s<t}A_{t,s}(y_s-v_s^*).
$$

第一行右侧为空和，所以 $v_1^*=0$。已知前 $t-1$ 行的值后，上式唯一确定 $v_t^*$。这给出无需调用一般逆矩阵公式的递归构造。

现取长度 $T'<T$ 的前缀。第一行相同；假设共同前 $t-1$ 行相同，由权重在共同位置相同、历史目标相同，第 $t$ 行回代式也相同，因而固定点相同。对 $t\le T'$ 归纳即可。

逐行回代也给出了固定点的因果构造：第 $t$ 个预测只依赖 $p_1,\ldots,p_t$ 确定的权重与 $y_1,\ldots,y_{t-1}$。得到预测后，再以 $y_t-v_t^*$ 评价误差。


</details>


因此，同一条无限轨迹上各个有限前缀的固定点能够拼成定义一致的预测序列。随后可以分别研究：步长 $\eta$ 使深度迭代怎样到达该解，以及有效目标使这一序列具有怎样的预测误差。

## 6. 从计算等价走向预测与恢复

后续理论依次控制四类对象。

- **表示与精确实现**比较状态表示、direct/lifted 输出和 prepared attention 更新。REP-02 的等式是 $v_t^\ell=\Pi_xu_t^\ell$，条件是共同标量权重与初始化投影；具体两头实现还使用精确特征。
- **固定前缀的深度求解**控制 $v_t^\ell-v_t^*$。它固定 $T$ 后令 $\ell\to\infty$，使用三角结构、对角与步长；特定 source 条件下还可在 $T$ 层精确终止。
- **沿轨道预测一致性**控制 $r_t=y_t-v_t^*$，目标是随 $t\to\infty$ 有 $\lVert r_t\rVert\to0$。所用条件包括目标可实现、自核有界和指定归一化。
- **算子恢复**控制 $E_t=W_g-W_t$，目标是 $\lVert E_t\rVert\to0$，或在指定子空间恢复。恢复范围由激励、投影积和可辨识条件决定。

对于 source-normalized CKD，$r_t=E_{t-1}\phi_t$：预测误差读取算子误差在当前特征方向上的作用。若未来特征集中到越来越窄的方向，历史曾经满秩也可能留下其它方向上的误差。原稿 Theorem 2 给出平方残差预算，[06｜预测与算子恢复](06_recovery.md) 则进一步分析整个算子的恢复。

在有界特征轨迹上，算子范数收敛可以控制预测误差。使用一般核时，这里的有界性应落实到 $\lVert\phi_t\rVert$，并同时说明所用范数与恢复子空间。

### 6.1 深度与上下文沿什么路径增长

固定 $T$ 后增加深度 $\ell$，对应同一个有限维下三角系统的求解；增加 $T$，则同时增加历史和系统维数。研究一个随上下文增长的网络族，需要明确给出深度路径 $\ell(T)$。

原稿 Corollary 2 使用一条明确的对角路径：对长度为 $T$ 的上下文使用 $T$ 层，先由 source-only、$\eta=1$ 的幂零性得到 $v_T^{(T)}=v_T^*$，再调用预测残差收敛得到

$$
\lVert v_T^{(T)}-y_T\rVert
=\lVert v_T^*-y_T\rVert\longrightarrow0.
$$

这一推论选择 $\ell(T)=T$。若固定深度并增加上下文，则需要直接控制该路径上的求解误差；固定深度是否预测一致也由总误差决定。相关深度结果见 [07｜Attention 实现与深度](07_realization.md)。

### 6.2 将总误差拆成求解误差与预测误差

对任意有限深度，三角不等式给出

$$
\lVert v_T^\ell-y_T\rVert
\le
\lVert v_T^\ell-v_T^*\rVert
+\lVert v_T^*-y_T\rVert.
$$

第一项衡量计算距离固定点还有多远，第二项衡量固定点本身的预测质量。原稿 $9/7$ 例在第一项趋零后仍保留第二项的非零极限。实验分别记录两项，就能定位误差平台来自层数还是有效目标；研究算子恢复时，再加入对应的算子指标。


<a name="page-detail-05"></a>

<details>
<summary>对象字典：维度、作用空间与表示范数</summary>


| 符号 | 所在空间或维度 | 含义 |
|---|---|---|
| $A_1,A_2$ | $d\times d$ | 真实动力学的两个滞后系数 |
| $B$ | $d\times2d$ | 从拼接状态读出下一状态的第一块行 |
| $C$ | $2d\times2d$ | 真实 companion 动力学 |
| $A$ | $T\times T$ | 沿上下文位置作用的因果 CKD 权重 |
| $K(p,q)$ | 标量 | 核函数；完整 Gram 矩阵对称半正定 |
| $\phi_t,\kappa_t$ | $\mathcal H$、正实数 | 特征和其平方范数 |
| $W_g$ | $\mathcal H\to\mathbb R^d$ | 真目标在所选特征空间中的表示 |
| $W_t$ | $\mathcal H\to\mathbb R^d$ | 固定点分析导出的在线隐式参数 |
| $E_t$ | $\mathcal H\to\mathbb R^d$ | 指定目标表示与在线参数之差 |
| $P_t$ | $\mathcal H\to\mathcal H$ | 正交于当前单位特征的投影 |
| $G_\tau$ | $2d\times2d$ | 共享几何中的状态度量 |
| $Q$ | $d\times d$ | 共享几何族内的正交参数 |

这些对象沿不同空间作用：动力学矩阵 $C$ 作用于状态，CKD 矩阵 $A$ 作用于位置。完整 Gram 矩阵对称半正定；施加因果掩码后的下三角权重通常不对称，其梯度判据见 TAR-05。$W_t$ 是时间方向的隐式参数；在原稿的精确构造中，Transformer 权重可以固定，由输入上下文决定有效在线计算。

本项目输出为有限维 $\mathbb R^d$，因此有界表示算子自动具有有限 Hilbert–Schmidt 范数。有限周期的插值涉及有限张成，整条无限轨迹的预算则要求由同一算子实现全部目标，并统一控制其表示范数。


</details>


## 7. 用例与实验怎样接入这条主线

算子恢复使用另一条轨迹：$x_{t+1}=\frac65x_t-\frac15x_{t-1}$、$(x_0,x_1)=(\frac3{10},1)$。它展示 source 预测正确而算子仍有误差的情形，完整论证见 [06｜预测与算子恢复](06_recovery.md)。比较 raw 与 source 的算子系数时，还要统一目标和读出：source 的 $W_g$ 表示原目标，raw 的参数可能表示缩放目标。

表示等价的数值实验用于核验实现。比较 direct 与 lifted 第一块时，应匹配 prepared tokens、权重、步长和初始化投影；发现差异后，可沿索引、边界 token、核与归一化逐项定位。

深度实验给出 $T$、$\ell$ 和三角系统固定点基准。预测实验给出递推、核、自核、可实现条件及归一化。算子实验说明比较的是状态空间中的 $B$，还是特征空间中的 $W_g$，并说明表示非唯一时的比较方式。案例参数统一见 [09｜实例与反例](../experiments/cases.md)，证据安排见 [08｜实验与后续研究](../experiments/README.md)。

后续阅读从 [02｜目标与归一化](02_targets.md) 的有效目标 $h_t=\kappa_tc_ty_t$ 开始，经 [03｜可实现性与周期失配](03_compatibility.md) 的相容性进入 [04｜预测误差预算](04_prediction.md) 的预测预算。[05｜二阶共享几何](05_geometry.md) 通过 $C^\top G_\tau C=G_\tau$ 给出共享几何，[07｜Attention 实现与深度](07_realization.md) 把几何、表示范数、attention 实现和深度终止接起来。原稿的对应链条是 Theorem 1 → Lemma 1 → Theorem 2 → Corollary 1 → Theorem 3 → Corollary 2；Proposition 2 提供其中的精确失败实例。


<a name="page-detail-06"></a>

<details>
<summary>版本、原稿映射与来源</summary>


### 原稿映射与版本记录

- **REP-01** 对应 Introduction 的 eq:lift，是标准状态拼接；本页展开正反向构造和有限阶推广。
- **REP-02** 对应 Theorem 1（thm:equivalence），保留共同标量权重、步长与初始化投影条件。
- **REP-03** 对应 Framework 的固定点说明，以稳定编号记录正对角三角系统的唯一性和前缀一致性。

稳定 ID 用于跨页引用，原稿编号用于定位来源。证明、人工审阅与新颖性记录集中在 [11｜结论版本与开放问题](../reference/versions-and-open-questions.md)。原稿、R01–R04 原件保留历史版本；本页作为统一阅读稿。

本次整理明确区分时间阶数、状态维数与核特征维数，统一保留目标端的严格因果条件 $s<t$，并分别使用“深度求解”“预测一致性”和“算子恢复”描述结论。旧材料中遗漏目标对角排除的矩阵式由 TAR-01 的公式覆盖；误写的 $\sum_{s\le t}A_{t,s}(v_s^\ell-y_s)$ 在 $s=t$ 处读入了未来目标。

原稿 Table 1 的 direct/lifted 与两头误差用于实现核验，Fig. 1 的 raw/source/metric 对照用于分析固定点预测机制。参数训练、噪声、有限精度、近似 token、近似位置识别、模型容量最优性与固定深度的一般预测能力，属于后续需要单独建立对象和证据的研究方向。

### 来源

1. [原稿 Framework：Theorem 1、direct/lifted 与固定点定义](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex)。
2. [原稿 Introduction：有限阶递推与状态拼接](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/01_introduction.tex)。
3. [原稿 Main Results：预测预算、深度、共享几何及其推论](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)。
4. [全量理论与完整证明材料包](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal)：原论文源码位于“07_原论文源码_完整”；R02 对固定点和矩阵化的修正在“01_按新增定理分组_陈述与完整证明/A2_固定点优化表述勘误_R02”。
5. [R04 原始结果包](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)：有限周期与恢复边界按后续主题页引用，不在本页重做新研究。

原稿入口 [10｜原论文与新增成果](../reference/original-paper.md)；统一来源索引 [12｜材料与完整来源](../provenance/README.md)；相关原件 [R01 A｜目标与归一化](../provenance/modules/normalization-r01.md)、[R02 A｜固定点与优化](../provenance/modules/normalization-r02.md)。


</details>

---

← [CKD 研究总纲](../README.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [02｜目标与归一化](02_targets.md) →


---

## 原始证据：research_materials/theory/02_targets.md

[固定版本原文](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory/02_targets.md)

# 02｜目标与归一化

← [01｜动力学与状态表示](01_representation.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [03｜可实现性与周期失配](03_compatibility.md) →

CKD 的深度固定点把历史信息汇成什么预测？沿因果方程逐行展开，会得到一个在线投影过程，其第 $t$ 步处理的目标是

$$
h_t=\kappa_tc_ty_t.
$$

**source 校正取 $c_t=1/\kappa_t$，使有效目标回到 $y_t$；正的 row 缩放保留固定点。** raw 与 source 都执行正交 Kaczmarz 投影，它们使用的目标约束与预测读出由同一个公式确定。

本页先从因果方程导出这条目标公式，再比较归一化对固定点和有限层计算的影响，最后给出深度迭代的优化刻画。返回 [CKD 研究总纲](../README.md)。


## 1. 对象与条件：特征、因果权重和可见目标

固定前缀长度 $T<\infty$。输入 $p_t$ 的特征是 $\phi_t=\phi(p_t)\in\mathcal H$，核与自核为

$$
K(p_t,p_s)=\langle\phi_t,\phi_s\rangle,
\qquad
\kappa_t=K(p_t,p_t)=\lVert\phi_t\rVert^2>0.
$$

$K$ 是实半正定核，完整 Gram 矩阵因此对称半正定。施加因果掩码后，记

$$
H_{t,s}=\mathbf1_{s\le t}K(p_t,p_s),
\qquad
D_\kappa=\operatorname{diag}(\kappa_1,\ldots,\kappa_T).
$$

$H$ 是施加因果掩码后的下三角矩阵，一般不对称。它的每个对角元严格为正，因此无论完整 Gram 矩阵是否秩亏，$H$ 都可逆。

取正标度 $d_t,c_t>0$，令

$$
D_d=\operatorname{diag}(d_t),\quad
D_c=\operatorname{diag}(c_t),\quad
A=D_dHD_c.
$$

其中 $d_t$ 是行标度，$c_s$ 是源位置的列标度。分量形式为

$$
A_{t,s}=\mathbf1_{s\le t}d_tK(p_t,p_s)c_s.
$$

目标 $y_t\in\mathbb R^d$；在二阶预测中是 $x_{t+1}$。位置 $t$ 可读取的目标是 $y_s$、$s<t$；核和中的 $s\le t$ 则保留自位置预测值。因此预测项包含对角，目标项严格位于对角下方。

以下固定点公式适用于任意目标序列。需要预测预算时，再加入原目标可实现条件 $y_t=W_g\phi_t$；研究缩放目标失配时，也会明确使用这一条件。


<a name="tar-01"></a>

## 2. TAR-01｜因果方程给出唯一固定点

### 陈述

令 $V^\ell,Y\in\mathbb R^{T\times d}$ 的第 $t$ 行分别为 $(v_t^\ell)^\top,y_t^\top$，$D_A=\operatorname{diag}(A_{t,t})$。原稿深度更新等价于

$$
V^{\ell+1}
=V^\ell-\eta\bigl(AV^\ell-(A-D_A)Y\bigr).
$$

对 $\eta\ne0$，固定点唯一，满足

$$
AV^*=(A-D_A)Y,
\qquad
V^*=A^{-1}(A-D_A)Y.
$$

令残差矩阵 $R=Y-V^*$，则

$$
H D_cR=D_\kappa D_cY,
$$

从而

$$
R=D_c^{-1}H^{-1}D_\kappa D_cY,
\qquad
V^*=Y-D_c^{-1}H^{-1}D_\kappa D_cY.
$$

闭式中的行标度 $D_d$ 已经消去，因而所有正行缩放都对应同一个固定点。证明只需展开因果索引，再利用下三角矩阵的可逆性。


<a name="tar-01-proof-1"></a>

<details>
<summary>TAR-01 证明：对角目标排除与三角回代</summary>


逐行展开原更新：

$$
v_t^{\ell+1}
=v_t^\ell-\eta\sum_{s\le t}A_{t,s}v_s^\ell
+\eta\sum_{s<t}A_{t,s}y_s.
$$

第一组和是 $(AV^\ell)_t$，第二组和是 $((A-D_A)Y)_t$，所以得到矩阵式。由于 $A-D_A$ 严格下三角，第 $t$ 行只读取过去目标，最后一行目标 $y_T$ 也被排除。

固定点要求 $\eta(AV^*-(A-D_A)Y)=0$。由于 $\eta\ne0$，等价于上述线性系统。$A$ 下三角且 $A_{t,t}=d_t\kappa_tc_t>0$，因此可逆，解唯一。

用 $R=Y-V^*$，有

$$
AR=AY-AV^*=D_AY.
$$

又 $D_A=D_dD_\kappa D_c$ 且 $A=D_dHD_c$，左乘 $D_d^{-1}$ 得

$$
HD_cR=D_\kappa D_cY.
$$

再依次左乘 $H^{-1}$、$D_c^{-1}$ 得到闭式。矩阵乘法次序决定这个结果，其中 $H^{-1}$ 与 $D_\kappa$ 或 $D_c$ 一般不可交换。

逐行也可写成

$$
\kappa_tc_tv_t^*
=\sum_{s<t}K(p_t,p_s)c_s(y_s-v_s^*).
$$

第一位置的右端为空，故 $v_1^*=0$；以后每一行由过去残差确定。这与 [01｜动力学与状态表示](01_representation.md) 的 REP-03 一致。


</details>


### source 的单位对角形式

未做行缩放的 source 权重记为 $L$，其对角为 $1$。上述因果更新因此写成

$$
V^{\ell+1}=V^\ell-\eta LV^\ell+\eta(L-I)Y,
\qquad L_{t,t}=1.
$$

预测项与目标项分别使用 $L$ 和 $L-I$，对应自位置预测与严格历史目标。


<a name="tar-02"></a>

## 3. TAR-02｜原 Lemma 1：固定点插值的有效目标

### 完整陈述

沿用第 1 节条件，定义更新前预测残差

$$
r_t=y_t-v_t^*,
\qquad
W_t=\sum_{s\le t}c_sr_s\phi_s^*,
\qquad W_0=0.
$$

这里 $\phi_s^*:\mathcal H\to\mathbb R$ 是与 $\phi_s$ 对应的线性泛函，$c_sr_s\phi_s^*$ 是从 $\mathcal H$ 到输出空间的秩一算子。则

$$
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t},
\qquad
h_t=\kappa_tc_ty_t,
$$

并且

$$
W_t
=W_{t-1}
+\frac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*.
$$

因此固定点诱导的隐式在线算法依次处理约束 $W\phi_t=h_t$。这是原稿 **Lemma 1, The fixed-point interpolation target**（lem:target）。推导的关键是把第 $t$ 行历史残差和识别为 $W_{t-1}\phi_t$。


<a name="tar-02-proof-1"></a>

<details>
<summary>TAR-02 完整证明：从固定点方程导出在线投影</summary>


第 $t$ 行固定点方程除以 $d_t$ 后为

$$
\kappa_tc_tv_t^*
=\sum_{s<t}K(p_t,p_s)c_sr_s.
$$

由核表示和 $W_{t-1}$ 定义，右端正好是 $W_{t-1}\phi_t$，故

$$
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t}.
$$

从 $h_t=\kappa_tc_ty_t$ 中减去 $W_{t-1}\phi_t$：

$$
h_t-W_{t-1}\phi_t
=\kappa_tc_t(y_t-v_t^*)
=\kappa_tc_tr_t.
$$

又定义直接给出 $W_t-W_{t-1}=c_tr_t\phi_t^*$，代入即可得到

$$
W_t-W_{t-1}
=\frac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*.
$$

正自核、正标度、核特征和因果方程保证每一步更新都定义良好。共同插值算子是否存在，决定这些逐步约束在长期访问时能否相容。


</details>


### 从当前约束到长期预测

第 $t$ 次隐式更新把 $W_{t-1}$ 投影到当前约束集合 $W\phi_t=h_t$。全部约束若有共同插值算子，就可以相对于该算子分析误差；周期约束彼此不相容时，更新则可能进入带有非零预测残差的周期。这个长期问题由 [03｜可实现性与周期失配](03_compatibility.md) 的评价空间判据处理。

这里有两种初始化。$V^0$ 初始化深度迭代；唯一的有限前缀固定点由因果方程决定。$W_0=0$ 则来自本引理中残差和的定义。给在线规则另设非零 $W_0$，相当于加入先验项；CMP-03 会在周期张成空间中分析一般初始化的长期影响。


<a name="tar-03"></a>

## 4. TAR-03｜raw 与 source 都是正交 Kaczmarz

### 4.1 共同的投影形式

对任意非零 $\phi_t$，考虑 Hilbert–Schmidt 算子空间中的仿射集合

$$
\mathcal C_t(h_t)=\{W:W\phi_t=h_t\}.
$$

TAR-02 的更新是从 $W_{t-1}$ 到这个集合的正交投影。多输出时，各输出行共同满足指定向量值。证明把任意可行修正分解为沿 $\phi_t$ 的最小修正和一个正交分量。


<a name="tar-03-proof-1"></a>

<details>
<summary>TAR-03 证明：可行修正与正交最小范数性质</summary>


令 $\delta_t=h_t-W_{t-1}\phi_t$。取

$$
U_0=\frac{\delta_t}{\kappa_t}\phi_t^*.
$$

因为 $\phi_t^*\phi_t=\kappa_t$，有 $U_0\phi_t=\delta_t$，所以 $W_{t-1}+U_0$ 满足当前约束。

任意另一修正 $U$ 若同样满足 $U\phi_t=\delta_t$，可写成 $U=U_0+Z$，其中 $Z\phi_t=0$。Hilbert–Schmidt 内积满足

$$
\langle U_0,Z\rangle_{\mathrm{HS}}
=\frac{\langle\delta_t,Z\phi_t\rangle}{\kappa_t}=0.
$$

于是

$$
\lVert U\rVert_{\mathrm{HS}}^2
=\lVert U_0\rVert_{\mathrm{HS}}^2+\lVert Z\rVert_{\mathrm{HS}}^2
\ge\lVert U_0\rVert_{\mathrm{HS}}^2.
$$

最小修正唯一地在 $Z=0$ 时取得，这就证明了正交投影性质。有限维时，它是 Frobenius 内积下的最小范数修正。


</details>


### 4.2 两个算法投影到不同的约束

**raw：** $c_t=1$，约束为 $W\phi_t=\kappa_ty_t$。更新前读出为 $v_t^*=W_{t-1}\phi_t/\kappa_t$，参数更新为 $W_t=W_{t-1}+r_t\phi_t^*$。

**source：** $c_t=1/\kappa_t$，约束为 $W\phi_t=y_t$。更新前读出为 $v_t^*=W_{t-1}\phi_t$，参数更新为 $W_t=W_{t-1}+r_t\phi_t^*/\kappa_t$。

raw 投影到缩放目标，source 投影到原目标；各自的读出和参数更新共同定义了对应的预测器。

若原目标有表示 $y_t=W_g\phi_t$，source 的误差相对于 $W_g$ 作齐次投影。raw 的相应形式则包含缩放目标产生的附加驱动。


<a name="tar-03-proof-2"></a>

<details>
<summary>以原目标为参照的误差递推</summary>


设原目标有表示 $y_t=W_g\phi_t$。对 source，误差 $E_t=W_g-W_t$ 满足齐次投影递推 $E_t=E_{t-1}P_t$，这是预测预算的起点。对 raw，若仍以同一个 $W_g$ 为参照，则

$$
P_t=I-\frac{\phi_t\phi_t^*}{\kappa_t},
\qquad
E_t=E_{t-1}P_t
+\left(\frac1{\kappa_t}-1\right)y_t\phi_t^*.
$$

这项附加驱动记录了 raw 的缩放目标相对于 $W_g$ 的偏差。若缩放目标有共同表示 $W_h$，相对于 $W_h$ 便得到齐次投影式。能量分析因此以各自约束的共同表示为参照。


</details>


### 4.3 预测残差与约束残差差一个尺度

统一记

$$
\delta_t=h_t-W_{t-1}\phi_t.
$$

则

$$
\delta_t=\kappa_tc_tr_t.
$$

raw 中 $\delta_t=\kappa_tr_t$；source 中 $\delta_t=r_t$。后续周期闭式统一以原目标单位下的 $r_t$ 为预测残差；约束残差则记为 $\delta_t$。这两种单位决定平方误差、加权预算和下界中的尺度。

因果预测先用 $W_{t-1}$ 读出，再以 $y_t$ 评价残差。读取目标并完成更新后，恒等式 $W_t\phi_t=h_t$ 验证的是当前投影约束。两项检查分别对应预测质量和更新正确性。


<a name="tar-04"></a>

## 5. TAR-04｜source/row 四格与两组固定点

定义在行和为正的情形下

$$
S_t=\sum_{s\le t}K(p_t,p_s),
\qquad
\widetilde S_t=\sum_{s\le t}\frac{K(p_t,p_s)}{\kappa_s}.
$$

这两种行和给出四种权重。raw 的行归一化对角为 $\kappa_t/S_t$，source 的对应对角为 $1/\widetilde S_t$。

| 规则 | 因果权重 | 对角 | 有效目标 |
|---|---|---|---|
| raw | $H_{t,s}$ | $\kappa_t$ | $\kappa_ty_t$ |
| row(raw) | $H_{t,s}/S_t$ | $\kappa_t/S_t$ | $\kappa_ty_t$ |
| source | $L_{t,s}=H_{t,s}/\kappa_s$ | $1$ | $y_t$ |
| row(source) | $L_{t,s}/\widetilde S_t$ | $1/\widetilde S_t$ | $y_t$ |

当前结论是

$$
\operatorname{FP}(\mathrm{raw})
=\operatorname{FP}(\mathrm{row(raw)}),
\qquad
\operatorname{FP}(\mathrm{source})
=\operatorname{FP}(\mathrm{row(source)}),
$$

其中每组使用同一核、同一目标，行归一化有定义且属于正行缩放。不同组之间的固定点一般不同。


<a name="tar-04-proof-1"></a>

<details>
<summary>TAR-04 证明：两边同步行缩放保留因果方程</summary>


设 $R_d$ 为任意正对角矩阵。对新权重 $\widehat A=R_dA$，有

$$
D_{\widehat A}=R_dD_A,
\qquad
\widehat A-D_{\widehat A}=R_d(A-D_A).
$$

故新固定点方程为

$$
R_dAV=R_d(A-D_A)Y.
$$

左乘 $R_d^{-1}$ 后恰好回到原方程。因此正行缩放保持全部固定点；在当前可逆条件下就是保持同一个唯一固定点。raw 与 row(raw)、source 与 row(source) 分别属于这种关系。

这一等价要求方程两侧同步缩放。对于两个 softmax 头，它对应预测端与目标端使用匹配的行分母；不同分母会改变两侧的相对比例。

有限深度更新分别由 $I-\eta A$ 和 $I-\eta R_dA$ 控制，通常沿不同路径到达共同固定点。


</details>


### 5.1 两位置例子：同一固定点，两条有限层路径

取两个重复的单位自核特征、$y_1=1$，从零初始化并取 $\eta=1$ 时，source 第一步到达 $(0,1)$，row(source) 第一步到达 $(0,1/2)$；两者固定点都是 $(0,1)$。


<a name="tar-04-proof-2"></a>

<details>
<summary>TAR-04 计算：重复单位特征的两位置例子</summary>


取

$$
L=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\qquad
\overline L=\begin{pmatrix}1&0\\1/2&1/2\end{pmatrix},
\qquad y_1=1,\quad v^0=0,\quad\eta=1.
$$

source 的第一步为 $(v_1^1,v_2^1)=(0,1)$；row(source) 的第一步为 $(0,1/2)$。两者固定点都为 $(0,1)$，但到达方式不同。这个例子可以由重复的单位自核特征得到，是直接检查矩阵语义的最小算例。

两者对应的有限层预测、终止层数与数值稳定性，由各自的实际矩阵决定。


</details>


### 5.2 列校正为什么一般改变固定点

将 TAR-01 的闭式分别代入 raw 与 source，固定点之差就是自核矩阵与因果逆矩阵的交换子作用于目标。


<a name="tar-04-proof-3"></a>

<details>
<summary>TAR-04 计算：raw 与 source 的固定点之差</summary>


从 TAR-01 得

$$
V^{\mathrm{raw}}=Y-H^{-1}D_\kappa Y,
\qquad
V^{\mathrm{src}}=Y-D_\kappa H^{-1}Y.
$$

于是

$$
V^{\mathrm{src}}-V^{\mathrm{raw}}
=\bigl(H^{-1}D_\kappa-D_\kappa H^{-1}\bigr)Y.
$$


</details>


差别由这个交换子在 $Y$ 上的作用决定。自核恒定时，$D_\kappa$ 是标量倍单位阵，两者固定点相同；自核变化时，具体差值由核耦合与目标共同确定。

在两个位置时，这个关系尤其直观：

$$
v_2^{\mathrm{raw}}=\frac{K(p_2,p_1)}{\kappa_2}y_1,
\qquad
v_2^{\mathrm{src}}=\frac{K(p_2,p_1)}{\kappa_1}y_1.
$$

两个分母分别对应当前自核与源自核，直接显示列校正怎样改变预测。

### 5.3 行归一化的适用条件

TAR-04 要求行和为正。若还要保证归一化对角位于 $(0,1]$，则使用非负权重条件。指数核满足这两点；一般 PSD 核允许非对角值带符号。


<a name="tar-04-proof-4"></a>

<details>
<summary>TAR-04 计算：带符号核的正行和与零行和</summary>


PSD 核允许非对角核值为负。以线性特征 $p_1=(1,-1)$、$p_2=(-2,1)$ 为例，$\kappa_1=2,\kappa_2=5,K(p_2,p_1)=-3$；第二行 raw 行和为 $2$，虽然为正，但 row(raw) 的第二对角为 $5/2>1$。因此，对角位于 $(0,1]$ 的结论使用非负权重这一附加条件。

若改用 $p_2=(-1,1)$，第二行核和为零，行归一化没有定义。对指数核，因果块中的权重严格为正，行和为正且归一化对角不超过一，与原稿 softmax 的条件一致。


</details>


### 5.4 指数头中的两种归一化

“unnormalized”在原稿中有两个含义，分别对应列与行：$c_s=1$ 表示省去 source 校正，得到 raw 或 row(raw)；指数权重直接求和表示省去行分母，其分数仍可包含 $-\log\kappa_s$，得到 source-only。

原稿 Proposition 1 的无行分母指数头使用 $p_t^\top Gp_s-\log\kappa_s$，权重为 $K(p_t,p_s)/\kappa_s$，属于 source。Corollary 2 在 $\eta=1$ 下的 $T$ 层终止，也使用这个 source-only 矩阵。

row-softmax 实现 TAR-04 时，预测头与目标头需要匹配分母。source-corrected 自分数为零，移位目标头加入零分数、零值边界源后即可匹配。若两个分母不同，两侧受到不同的行缩放，就得到另一条固定点方程。具体构造见 [07｜Attention 实现与深度](07_realization.md)。raw 指数权重的匹配实现还可在允许查询依赖边界分数的设定下研究。


<a name="tar-05"></a>

## 6. TAR-05｜深度方向的 Richardson 迭代

固定前缀，记 $b=(A-D_A)Y$。深度更新是

$$
V^{\ell+1}=V^\ell-\eta(AV^\ell-b).
$$

它是对线性系统 $AV=b$ 的 Richardson 迭代。若 $V^*$ 为解，误差满足

$$
V^{\ell+1}-V^*=(I-\eta A)(V^\ell-V^*).
$$

在每个输出坐标上，向量场 $g(v)=Av-b$ 是某个欧氏标量势函数的梯度，当且仅当 $A$ 对称。因果 $A$ 通常含有非零严格下三角项，因此其深度更新一般属于 Richardson 求解。这里的对象是位置向量 $v$；TAR-03 的正交投影作用于时间方向的算子 $W_t$。

对 source-only 的单位对角下三角矩阵 $L$，当 $L\ne I$ 时，$g(v)=Lv-b$ 在任何固定正定内积下都不是标量势函数的梯度。


<a name="tar-05-proof-1"></a>

<details>
<summary>TAR-05 证明：欧氏梯度判据与固定内积的准确限定</summary>


若存在标量势 $\Psi$ 使 $\nabla\Psi(v)=Av-b$，右端是光滑仿射函数，故 $\Psi$ 有常数 Hessian $A$。Hessian 必须对称，所以 $A=A^\top$。反过来，若 $A=A^\top$，取

$$
\Psi(v)=\frac12v^\top Av-b^\top v
$$

即有 $\nabla\Psi(v)=Av-b$。这证明欧氏判据。

若改用固定正定内积 $\langle u,v\rangle_M=u^\top Mv$，$M\succ0$，则 $g$ 是某个 $M$-梯度的条件是 $MA$ 对称。若存在这样的 $M$，矩阵 $M^{1/2}AM^{-1/2}$ 对称，因此 $A$ 可在实数域对角化。反过来，若 $A=S\Lambda S^{-1}$，$\Lambda$ 为实对角阵，取 $M=S^{-\top}S^{-1}\succ0$，则 $MA=S^{-\top}\Lambda S^{-1}$ 对称。

对 source-only 的 $A=L$，所有特征值均为 $1$。如果它可对角化，便必有 $L=SIS^{-1}=I$。所以当 $L\ne I$ 时，不存在任何固定正定内积使这一个位置空间向量场成为梯度。这个结论的范围是非平凡的单位对角 $L$ 和固定正定内积。随状态改变的度量与更一般的变分表示属于另一个问题。


</details>


### 一个瞬态例子：误差先放大，再精确归零

非正规误差矩阵可以先放大欧氏误差，再在有限步归零。下面的两位置例子依次得到范数 $1,2,0$。


<a name="tar-05-proof-2"></a>

<details>
<summary>TAR-05 计算：两步终止前的误差放大</summary>


取

$$
A=\begin{pmatrix}1&0\\2&1\end{pmatrix},
\qquad\eta=1,
\qquad e^0=\begin{pmatrix}1\\0\end{pmatrix}.
$$

则 $e^1=(0,-2)^\top$，$e^2=0$。误差先从范数 $1$ 放大到 $2$，随后精确归零。原因是误差矩阵可以非正规；谱半径控制渐近行为，不要求每一步在欧氏范数下都是压缩。


</details>


原稿 Proposition 3 的固定前缀收敛判据与 $T$ 层终止见 [07｜Attention 实现与深度](07_realization.md)。深度 Richardson 控制位置空间中的求解误差；隐式时间 Kaczmarz 则以算子空间的投影分析预测。


<a name="tar-06"></a>

## 7. TAR-06｜固定点是强凸可行性损失的唯一最小点

### 当前陈述

对任意可逆 $A$ 和任意 $b$，令

$$
\Phi(V)=\frac12\lVert AV-b\rVert_F^2.
$$

则 $\Phi$ 是强凸函数，其唯一全局最小点是 $V^*=A^{-1}b$，最小值为零。证明来自 $A^\top A$ 的严格正定性。这个刻画给出了固定点的标量目标；实际深度更新方向仍由 TAR-05 的 Richardson 公式给出。


<a name="tar-06-proof-1"></a>

<details>
<summary>TAR-06 完整证明：强凸性、唯一最小点与更新方向</summary>


按每个输出列求导，得到

$$
\nabla\Phi(V)=A^\top(AV-b).
$$

其 Hessian 在每个输出列上都是 $A^\top A$。因为 $A$ 可逆，

$$
u^\top A^\top Au=\lVert Au\rVert^2
\ge\sigma_{\min}(A)^2\lVert u\rVert^2>0
$$

对任何非零 $u$ 成立。因此 $\Phi$ 强凸，有唯一最小点。$V=A^{-1}b$ 使残差为零，所以正是该最小点。

原 CKD 使用 $AV-b$ 作为更新方向，这个损失的梯度下降使用 $A^\top(AV-b)$。两种方向通常不同，其步长和收敛条件应按各自迭代矩阵计算。

更一般地，对任意固定正定 $P$，

$$
\Phi_P(V)=\frac12\operatorname{tr}\bigl((AV-b)^\top P(AV-b)\bigr)
$$

具有同一个唯一最小点，因为 $\Phi_P\ge0$ 且等号当且仅当 $AV=b$。这一整族损失都刻画同一个固定点；算法的更新方向则由所采用的迭代规则决定。


</details>


### 两种损失各自评价什么

$\Phi(V^*)=0$ 表示因果线性方程已经精确满足。预测损失还需要独立评价；下式一般不成立：

$$
\sum_{t=1}^T\lVert y_t-v_t^*\rVert^2=0.
$$

原稿 $9/7$ 例中，每个有限前缀的唯一固定点都使系统可行性损失为零，原目标预测残差却趋于非零常数。可行性损失评价因果方程，预测损失评价固定点输出与未来目标之间的差。

[04｜预测误差预算](04_prediction.md) 的 source 预算 $\sum_t\lVert r_t\rVert^2/\kappa_t$ 累计沿时间出现的预测残差，它连接的是原目标可实现性与长期预测质量。

## 8. 从固定点解到预测结论

有限前缀的因果方程求解的是位置矩阵 $V^*\in\mathbb R^{T\times d}$，正对角下三角结构保证解唯一。共同目标表示求解的是单个算子 $W:\mathcal H\to\mathbb R^d$，要求全部约束 $W\phi_t=h_t$ 同时成立。Lemma 1 用随时间变化的 $W_t$ 将两者连接起来：每一步满足当前约束，更新前读出给出预测。

这也说明两种时间记号的作用。$\ell$ 表示在同一个上下文前缀上增加计算深度；$t$ 表示固定点预测和隐式参数沿数据轨迹前进。每个前缀的深度固定点确定以后，$W_t$ 仍然随新位置更新；周期轨迹上的 $W_t$ 可以收敛到一个按相位变化的周期。

下一步由 [03｜可实现性与周期失配](03_compatibility.md) 判断缩放目标的共同可实现性。在原目标精确可实现时，常自核使 raw 的缩放目标也可实现；变动自核则需要结合特征关系和目标方向计算。无限非周期轨迹的长期控制还涉及统一表示范数和访问结构。

实验可以按这些对象定位差异：正行缩放保留固定点；列校正改变有效目标；换核改变特征和自核；目标索引决定因果信息；双头分母决定方程两侧的相对比例。source 的理论更新与 attention 分数应同时使用相应读出和因果目标索引。实验安排见 [08｜实验与后续研究](../experiments/README.md)。


<a name="page-detail-12"></a>

<details>
<summary>版本、原稿映射与来源</summary>


### 原稿映射

- **TAR-01**：原 Eq. (7)、Framework 与 R02 A4，包含因果矩阵化、唯一解和残差闭式。
- **TAR-02**：原 Lemma 1（lem:target），给出有效目标和在线递推。
- **TAR-03**：Lemma 1、R04 T3 §6 及独立纠错，给出 raw/source 的正交投影性质。
- **TAR-04**：原稿行缩放说明与 R01 A，整理四种权重、行缩放不变性和列校正差异。
- **TAR-05**：Proposition 3 接口与 R02 A1-P3/P4，区分 Richardson、欧氏梯度和固定内积梯度。
- **TAR-06**：R02 A1-P2，以强凸可行性损失刻画唯一固定点。

当前证明、人工审阅与相对先行工作的增量统一记录于 [11｜结论版本与开放问题](../reference/versions-and-open-questions.md)。Kaczmarz 与线性代数本身是现有理论；这些编号用于定位它们在 CKD 中承担的作用。

### 历史公式与本次统一

原 Eq. (7) 保留正确的目标对角排除。早期矩阵化写成 $V^{\ell+1}=V^\ell-L(V^\ell-Y)$，得到 $LV=LY$，在 $L$ 可逆时会令 $V=Y$，从而引入当前待预测目标。现统一使用 $AV-(A-D_A)Y$，原错误矩阵式记为 $A(V-Y)$；source 的目标项为 $(L-I)Y$。这项修正保留误差迭代矩阵，却改变固定点，见 [R02 A｜固定点与优化](../provenance/modules/normalization-r02.md)。

raw 的约束是 $W\phi_t=\kappa_ty_t$，source 的约束是 $W\phi_t=y_t$；两者都是正交 Kaczmarz。R04 先行工作材料中关于 raw“非正交”的说法由 TAR-03 覆盖。固定点的强凸最小化刻画由 TAR-06 给出，替换 R01 中“不能最小化任何标量目标”及“只有对称才有凸目标”的过强表述；实际梯度方向仍按 TAR-05 判定。

本页以 $H$ 专指施加因果掩码后的下三角矩阵，完整 Gram 矩阵仍对称半正定。row(raw) 对角统一为 $\kappa_t/S_t$，修正旧表漏掉分子的形式。自核变化对固定点差异和长期残差的影响分别由交换子公式与相容性判据确定。

噪声、近似 token 和有限精度下的鲁棒性，需要指定扰动模型与误差项；本页呈现精确设定中的恒等式。[R01 A｜目标与归一化](../provenance/modules/normalization-r01.md)、[R02 A｜固定点与优化](../provenance/modules/normalization-r02.md)、[R04 T3｜周期相容性](../provenance/modules/periodic-compatibility-r04.md) 保留原交付历史，统一来源索引为 [12｜材料与完整来源](../provenance/README.md)。

### 来源

1. [原稿 Framework：Eq. (7)、source 权重与 attention 实现](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex)。
2. [原稿 Main Results：Lemma 1、Theorem 2、Proposition 3](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)。
3. [原稿 Appendix A.1：匹配的两头构造](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)。
4. [全量理论与完整证明材料包](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal)：本页使用“01_按新增定理分组_陈述与完整证明/A1_目标失配与归一化_R01”及“A2_固定点优化表述勘误_R02”的陈述、证明和勘误，按上节纠错读取。
5. [R04 原始结果包](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)：`results/T3/statement.md` §6、`proof.md`，以及该包关于 raw Kaczmarz 定位的修正材料。

统一来源索引 [12｜材料与完整来源](../provenance/README.md)；原稿 [10｜原论文与新增成果](../reference/original-paper.md)；原件档案 [R01 A｜目标与归一化](../provenance/modules/normalization-r01.md)、[R02 A｜固定点与优化](../provenance/modules/normalization-r02.md)、[R04 T3｜周期相容性](../provenance/modules/periodic-compatibility-r04.md)。


</details>

---

← [01｜动力学与状态表示](01_representation.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [03｜可实现性与周期失配](03_compatibility.md) →


---

## 原始证据：research_materials/theory/03_compatibility.md

[固定版本原文](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory/03_compatibility.md)

# 03｜可实现性与周期失配

← [02｜目标与归一化](02_targets.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [04｜预测误差预算](04_prediction.md) →

raw CKD 在有限周期上的长期预测，由一个相容性问题决定：**缩放目标 $h_i=\kappa_i y_i$ 是否保留了周期特征之间的全部线性关系？** 保留这些关系时，稳态预测残差为零；破坏其中任意关系时，残差收敛到一个非零周期。

本页从原稿的三周期 $9/7$ 例进入这一问题，随后给出评价空间判据、周期残差的精确公式和实例级上下界。仿射核上的两个例子展示同一判据的不同结果：三周期残差为零，六周期残差交替为 $\pm4/5$。

研究对象固定为给定核、给定目标与给定访问顺序的有限周期。后半部分再用精确反例说明普适正下界与非周期推广的范围。返回 [CKD 研究总纲](../README.md)。


## 1. 研究对象：raw 预测残差与周期稳态

由 [02｜目标与归一化](02_targets.md) 的原 Lemma 1，raw CKD 的深度固定点等价于以下隐式时间递推：

$$
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_t},
\qquad
r_t=y_t-\frac{W_{t-1}\phi_t}{\kappa_t},
\qquad
W_t=W_{t-1}+r_t\phi_t^*,
\qquad W_0=0.
$$

定义缩放约束目标 $h_t=\kappa_ty_t$，以及约束残差

$$
\delta_t=h_t-W_{t-1}\phi_t=\kappa_tr_t.
$$

**$9/7$、$\pm4/5$ 和本页稳态公式均以 $r_t$ 为预测残差，单位与原目标相同。** 约束残差由 $r_t$ 乘对应相位的 $\kappa_t$ 得到，即 $\delta_t=\kappa_tr_t$；平方和、加权均值和下界常数随之换算。

周期为 $P$ 时，长期行为按相位描述：

$$
r_{kP+i}\longrightarrow r_i^\infty,
\qquad i=1,\ldots,P.
$$

“周期稳态残差为零”指每个 $r_i^\infty=0$。零初始化仍可能带来瞬态：固定点首位置的预测是零，非零首目标就会产生初始残差。

分析先在每个有限前缀上求解 CKD 固定点，再利用前缀一致性把对应的隐式 $W_t$ 沿时间接起来。周期重复来自数据轨迹；周期稳态描述这些固定点预测在反复访问各相位时的长期行为。


<a name="cmp-01"></a>

## 2. CMP-01｜原稿 $9/7$ 反例的完整结构

### 2.1 数据、核与算法

取标量二阶递推

$$
x_0=1,\qquad x_1=2,\qquad x_{t+1}=-x_t-x_{t-1}.
$$

轨迹按 $1,2,-3$ 重复，自核为 $\kappa_t=\lVert p_t\rVert^2$。一个周期的 pair、目标与自核为

| 相位 | pair $p_t$ | $(y_t,\kappa_t,h_t)$ |
|---|---|---|
| 1 | $a=(2,1)$ | $(-3,5,-15)$ |
| 2 | $b=(-3,2)$ | $(1,13,13)$ |
| 3 | $c=(1,-3)$ | $(2,10,20)$ |

使用 $K(p,q)=p^\top q$ 和 raw CKD。原目标由行向量 $B=(-1,-1)$ 精确表示。三个特征满足 $a+b+c=0$，但三个缩放目标相加为 $18$，所以不存在单个线性泛函同时满足 $wa=-15,wb=13,wc=20$。

这条特征关系给出了缩放目标失配的直接见证。要计算残差幅度，接下来证明周期映射收敛，再将稳态净更新为零代入逐周期恒等式。

### 2.2 结论

原稿 **Proposition 2, A bounded AR(2) counterexample** 断言：

1. 对每个固定前缀，选择深度步长 $\eta=1/13$，raw 深度迭代收敛到唯一固定点。
2. 其固定点预测残差满足

$$
4r_{3m+2}+10r_{3m+3}=18,\qquad m\ge0.
$$

3. 沿时间的残差具有精确极限

$$
\lim_{t\to\infty}r_t=\frac97.
$$


<a name="cmp-01-proof-1"></a>

<details>
<summary>CMP-01 完整证明：深度收敛、逐周期恒等式与精确极限</summary>


先核对内积：

$$
a^\top b=-4,\qquad a^\top c=-1,\qquad b^\top c=-9.
$$

对任意有限前缀，因果 raw 矩阵的对角按 $5,13,10$ 重复。深度误差矩阵 $I-A/13$ 下三角，其特征值只来自

$$
\frac8{13},\quad0,\quad\frac3{13}.
$$

谱半径严格小于一，所以每个固定前缀的深度迭代都收敛到其唯一固定点。以下残差分析直接针对这个解。

接着令 $w$ 为一轮周期开始前的行参数，$\rho_i=r_{3m+i}$。raw 时间更新每步加 $\rho_ip_i^\top$。由更新前预测定义依次得到

$$
\begin{aligned}
wa&=-15-5\rho_1,\\
wb&=13+4\rho_1-13\rho_2,\\
wc&=20+\rho_1+9\rho_2-10\rho_3.
\end{aligned}
$$

例如第二式中，在读出 $b$ 前参数已经加了 $\rho_1a^\top$，所以 $13(1-\rho_2)=wb+\rho_1a^\top b=wb-4\rho_1$。第三式同理同时扣除前两次更新。

三式相加，左端为 $w(a+b+c)=0$；$\rho_1$ 的系数抵消，得到

$$
4\rho_2+10\rho_3=18.
$$

于是每个三位置块至少有一个残差的绝对值不小于 $18/(4+10)=9/7$，已经排除了残差趋零。

为取得精确极限，写

$$
P_i=I-\frac{p_ip_i^\top}{\kappa_i}.
$$

列参数的一步映射为 $w_{\mathrm{col,new}}=P_iw_{\mathrm{col,old}}+y_ip_i$；完整周期的线性部分为 $P_3P_2P_1$。在二维中 $P_1,P_2$ 是到两条直线的正交投影，因此

$$
\lVert P_3P_2P_1\rVert
\le\lVert P_2P_1\rVert
=\frac{\lvert a^\top b\rvert}{\lVert a\rVert\lVert b\rVert}
=\frac4{\sqrt{65}}<1.
$$

周期映射是严格仿射压缩，有唯一周期起点，任意初始化的周期起点都收敛到它；每个相位残差因而有极限。

在稳态，一个周期的净参数更新为零：

$$
\rho_1a+\rho_2b+\rho_3c=0.
$$

$a,b$ 线性无关，且 $c=-a-b$，故唯一的特征关系是等系数关系，得到 $\rho_1=\rho_2=\rho_3=\rho$。再代入 $4\rho_2+10\rho_3=18$，得到 $14\rho=18$，即 $\rho=9/7$。三个相位的极限相同，故整个残差序列收敛到 $9/7$。


</details>


### 2.3 从实例中抽出的机制

这个反例使用指定的齐次线性核，允许负的非对角核值。状态拼接和 direct/lifted 等价仍成立，两种算法在共同权重下共享同一残差。指数核的有限周期性质将在 CMP-06 中单独讨论。

决定本例失败的是 $a+b+c=0$ 与缩放目标关系之间的冲突。下一节把这项检查推广到任意有限周期的特征关系。


<a name="cmp-02"></a>

## 3. CMP-02｜有限周期的评价空间相容性

### 3.1 设定与维度

本节假设特征和目标按同一有限周期重复。对确定性递推产生的周期 pair，目标随 pair 一同重复。具体设 $p_{t+P}=p_t$ 从起点开始成立，$\phi_i\ne0$，$i=1,\ldots,P$。令

$$
V_P=\operatorname{span}\{\phi_1,\ldots,\phi_P\},
\qquad n=\dim V_P\le P.
$$

即使原 RKHS 无限维，$V_P$ 仍有限维。在 $V_P$ 选取正交坐标，令评价矩阵

$$
\Phi\in\mathbb R^{P\times n},
\qquad \Phi_{i,:}=\phi_i^\top.
$$

令周期 Gram 矩阵 $\Gamma=\Phi\Phi^\top$，$D=\operatorname{diag}(\kappa_1,\ldots,\kappa_P)$。堆叠目标为 $\mathbf y,\mathbf h\in\mathbb R^{P\times d}$，第 $i$ 行分别为 $y_i^\top,h_i^\top$，其中

$$
\mathbf h=D\mathbf y.
$$

定义评价算子

$$
\mathrm{Ev}_P(W)=
\begin{pmatrix}(W\phi_1)^\top\\ \vdots\\(W\phi_P)^\top\end{pmatrix}
=\Phi W^\top.
$$

评价算子的值域位于 $\mathbb R^{P\times d}$，用于容纳周期目标矩阵 $\mathbf h$；$V_P$ 则是特征 Hilbert 空间中的有限张成。相容性在前一个空间中判断。

令左零空间及其基为

$$
N=\ker\Phi^\top
=\left\{z\in\mathbb R^P:\sum_{i=1}^Pz_i\phi_i=0\right\},
\qquad Z\in\mathbb R^{P\times m},
\qquad m=P-n.
$$

需要范数公式时，取 $Z^\top Z=I_m$；只判断相容性时，任意满列秩基都可以。

### 3.2 相容性的四个等价条件

下列条件等价：

1. 存在共同线性算子 $W_h$，使 $W_h\phi_i=h_i$ 对所有相位成立。
2. $\mathbf h\in\operatorname{ran}\mathrm{Ev}_P$。
3. $Z^\top\mathbf h=0$。
4. 对每个特征关系 $\sum_i z_i\phi_i=0$，都有 $\sum_i z_i\kappa_i y_i=0$。

若另有原目标精确表示 $y_i=B\phi_i$，$B\in\mathbb R^{d\times n}$，则记

$$
Q_\kappa=Z^\top D\Phi,
$$

上述条件也等价于

$$
Q_\kappa B^\top=0.
$$

判据把问题化为一次左零空间计算：特征的每条线性关系，都应由缩放目标以相同系数保留。证明使用 $\operatorname{col}\Phi$ 与 $\ker\Phi^\top$ 的正交关系。


<a name="cmp-02-proof-1"></a>

<details>
<summary>CMP-02 完整证明：特征关系必须被目标关系保留</summary>


在所选坐标中，$\mathrm{Ev}_P(W)=\Phi W^\top$。因此评价算子的值域是每个输出列都属于 $\operatorname{col}\Phi$ 的矩阵集合。有限维线性代数给出

$$
\operatorname{col}\Phi=(\ker\Phi^\top)^\perp=N^\perp.
$$

故 $\mathbf h$ 可实现，当且仅当它的每一列都与 $N$ 正交，即 $Z^\top\mathbf h=0$。由于 $Z$ 的列张成所有特征关系，该条件等价于每个 $\sum_i z_i\phi_i=0$ 都导出 $\sum_i z_ih_i=0$。代入 $h_i=\kappa_i y_i$ 即得第四条。

若 $\mathbf y=\Phi B^\top$，则

$$
Z^\top\mathbf h=Z^\top D\Phi B^\top=Q_\kappa B^\top.
$$

对任意常数 $\bar\kappa$，又有

$$
Q_\kappa=Z^\top(D-\bar\kappa I)\Phi,
$$

因为 $Z^\top\Phi=0$。所以判据看的是自核偏差与特征关系、目标方向共同产生的分量，而不只是自核的最大值和最小值。


</details>


### 3.3 自核、秩与目标方向各自起什么作用

在原目标精确可实现的条件下，常自核 $\kappa_i\equiv\kappa$ 使 $W_h=\kappa W_g$ 直接插值缩放目标。因此，**变动自核是失配的必要条件；实际失配还由 $Z^\top\mathbf h$ 决定。**

失配还要求 $\operatorname{rank}\Phi<P$。满行秩的评价空间覆盖全部周期目标；秩亏时，则通过 $Z^\top\mathbf h$ 检查具体目标是否保留所有特征关系。

对状态空间线性特征 $p_i\in\mathbb R^{2d}$，$P>2d$ 足以保证特征相关。特征若只张成更低维子空间，较短周期也可相关。只有在 $\operatorname{rank}\Phi=2d$ 时，秩条件 $\operatorname{rank}\Phi<P$ 才等价于 $P>2d$。


<a name="cmp-03"></a>

## 4. CMP-03｜周期稳态与 raw 预测残差的精确公式

### 4.1 顺序进入哪个矩阵

定义严格下三角 Gram 部分

$$
J_{i,j}=
\begin{cases}
\langle\phi_j,\phi_i\rangle,&j<i,\\
0,&j\ge i,
\end{cases}
\qquad M=D+J.
$$

这里 $J$ 表示周期 Gram 的严格下三角部分，$M$ 的对角为 $\kappa_i>0$。$J$ 记录周期内的访问次序，完整 Gram 矩阵则为 $\Gamma=D+J+J^\top$。source 权重矩阵继续使用 $L$。

取 $Z$ 为 $N$ 的正交基，定义

$$
M_N=Z^\top MZ.
$$

若 $m>0$，$M_N$ 可逆。raw 预测残差的稳态堆叠矩阵满足

$$
\boxed{\ \mathbf r^\infty
=Z\bigl(Z^\top(D+J)Z\bigr)^{-1}Z^\top\mathbf h.\ }
$$

若 $N=\{0\}$，公式按 $\mathbf r^\infty=0$ 解释；以下涉及 $M_N$ 奇异值的界限于 $m>0$。约束残差由同一预测残差换算：

$$
\boldsymbol\delta^\infty=D\mathbf r^\infty.
$$

### 4.2 为什么会收敛到这个周期

一个完整周期的投影积在周期特征张成空间上严格压缩，因此得到唯一的稳态可见分量。稳态的净参数更新为零，再与逐相位读出方程联立，就给出上面的残差公式。


<a name="cmp-03-proof-1"></a>

<details>
<summary>CMP-03 完整证明：投影积严格压缩、稳态闭合与尺度</summary>


令 $\nu_i=\phi_i/\sqrt{\kappa_i}$，$P_i=I-\nu_i\nu_i^*$。raw 更新可写成

$$
W_i=W_{i-1}P_i+y_i\phi_i^*.
$$

一个周期后，

$$
W_P=W_0A+C,
\qquad
A=P_1P_2\cdots P_P,
\qquad
C=\sum_{i=1}^P y_i\phi_i^*P_{i+1}\cdots P_P.
$$

这里 $W$ 是行作用算子，因而按时间顺序在右边乘 $P_1,\ldots,P_P$。若转成列向量检验，乘积顺序反过来：$A^*=P_P\cdots P_1$。以下压缩证明使用列向量形式，避免混淆。

每个 $P_i$ 保持 $V_P$，并在 $V_P^\perp$ 上等于恒等映射。对任意 $z$，

$$
\lVert P_i z\rVert^2
=\lVert z\rVert^2-\lvert\langle z,\nu_i\rangle\rvert^2.
$$

假设某个单位 $z\in V_P$ 满足 $\lVert A^*z\rVert=1$。依次作用 $P_1,\ldots,P_P$，每步范数不增；首尾范数相同迫使每步取等。第一步取等说明 $z\perp\nu_1$，因此第一步没有改变 $z$；继续归纳，$z$ 与全部 $\nu_i$ 正交，且始终不变。因为这些向量张成 $V_P$，只能 $z=0$，矛盾。

有限维单位球紧，因此

$$
\rho=\lVert A|_{V_P}\rVert
=\lVert A^*|_{V_P}\rVert<1.
$$

周期仿射映射在 $V_P$ 支持的算子分量上严格压缩，具有唯一不动点；任意初值的该分量以周期数的几何速率收敛。$V_P^\perp$ 分量不被更新，也不被 $\phi_i$ 读出。故每个相位的预测残差有唯一极限，且与初值的不可见分量无关。

现在在周期稳态写 $W_P=W_0$。求和更新得

$$
0=\sum_{i=1}^P r_i^\infty\phi_i^*.
$$

逐输出坐标看，$\mathbf r^\infty$ 的每一列都属于 $N$，所以可写 $\mathbf r^\infty=Z\Theta$。

令 $u_i=W_0\phi_i$，并将其堆叠成 $\mathbf u\in\operatorname{ran}\mathrm{Ev}_P$。在相位 $i$ 预测之前，

$$
W_{i-1}\phi_i
=u_i+\sum_{j<i}\langle\phi_j,\phi_i\rangle r_j^\infty.
$$

又 $\kappa_i r_i^\infty=h_i-W_{i-1}\phi_i$，所以

$$
(D+J)\mathbf r^\infty=\mathbf h-\mathbf u.
$$

左乘 $Z^\top$，利用 $Z^\top\mathbf u=0$，得到

$$
M_N\Theta=Z^\top\mathbf h.
$$

$M_N$ 的可逆性来自其对称部分。由 $\Gamma=D+J+J^\top$ 及 $\Gamma Z=0$，

$$
M_N+M_N^\top
=Z^\top(D+\Gamma)Z
=Z^\top DZ\succ0.
$$

若 $M_Na=0$，则

$$
0=a^\top M_Na
=\tfrac12a^\top Z^\top DZa,
$$

严格正定性迫使 $a=0$，故可逆。于是 $\Theta=M_N^{-1}Z^\top\mathbf h$，代回得到精确公式。

最后，该公式给出

$$
\mathbf r^\infty=0
\iff Z^\top\mathbf h=0
\iff \mathbf h\in\operatorname{ran}\mathrm{Ev}_P.
$$

这将周期稳态预测成功与缩放目标相容性严格连接。全过程用的是更新前预测残差；若换成 $\delta_i^\infty$，须另乘 $D$。


</details>


### 4.3 这个公式为何包含访问顺序

同时重排输入和目标，保留评价空间的相容性，因此“零或非零”的结论保持不变。具体残差通过 $J$ 记录访问次序；任意置换可能改变各相位残差及其范数。

循环平移同一周期相当于重命名相位，稳态过程按相位对应；一般置换则改变访问顺序。这两种操作在有限周期分析中分别处理。


<a name="cmp-04"></a>

## 5. CMP-04｜由失配距离计算残差上下界

在 $m>0$ 时定义

$$
\varepsilon_{\mathrm{mis}}
=\operatorname{dist}_F(\mathbf h,\operatorname{ran}\mathrm{Ev}_P)
=\lVert Z^\top\mathbf h\rVert_F.
$$

由 CMP-03，

$$
\frac{\varepsilon_{\mathrm{mis}}}{\sigma_{\max}(M_N)}
\le\lVert\mathbf r^\infty\rVert_F
\le\frac{\varepsilon_{\mathrm{mis}}}{\sigma_{\min}(M_N)}.
$$

于是

$$
\max_i\lVert r_i^\infty\rVert
\ge
\frac{\varepsilon_{\mathrm{mis}}}
{\sqrt P\,\sigma_{\max}(M_N)}.
$$

当且仅当实际目标失配时，右端严格为正。这个下界直接把失配距离换算为至少一个相位的残差幅度；双边估计来自 $M_N^{-1}$ 的奇异值。


<a name="cmp-04-proof-1"></a>

<details>
<summary>CMP-04 完整证明：奇异值界与目标方向</summary>


$Z$ 的列正交，故

$$
\lVert\mathbf r^\infty\rVert_F
=\lVert M_N^{-1}Z^\top\mathbf h\rVert_F.
$$

对 $M_N^{-1}$ 应用最大、最小奇异值界，即得到双边不等式。再用 $\lVert\mathbf r^\infty\rVert_F\le\sqrt P\max_i\lVert r_i^\infty\rVert$ 得到单相位下界。

当原目标 $\mathbf y=\Phi B^\top$ 时，失配量为

$$
\varepsilon_{\mathrm{mis}}=\lVert Q_\kappa B^\top\rVert_F.
$$

即使 $B\ne0$、$Q_\kappa\ne0$，$B^\top$ 的各列也可能位于 $\ker Q_\kappa$，使实际失配为零。因此只知道 $\lVert B\rVert$ 不足以给严格正下界。

若 $Q_\kappa\ne0$ 且 $B\ne0$，可定义

$$
\alpha_B=
\frac{\lVert\Pi_{\operatorname{row}(Q_\kappa)}B^\top\rVert_F}
{\lVert B\rVert_F}.
$$

将每个目标方向正交分解到 $\operatorname{row}(Q_\kappa)$ 和 $\ker Q_\kappa$，可得

$$
\varepsilon_{\mathrm{mis}}
\ge\sigma_{\min}^{+}(Q_\kappa)\alpha_B\lVert B\rVert_F.
$$

这条形式保留了目标沿失配方向的分量。$Q_\kappa=0$ 或 $B=0$ 时，实际失配为零，单独按零失配处理。


</details>


自核变化可以进入一个上界。对任意常数 $\bar\kappa$，

$$
\varepsilon_{\mathrm{mis}}
\le
\lVert\kappa-\bar\kappa\mathbf1\rVert_\infty
\lVert\Phi\rVert_2\lVert B\rVert_F.
$$

再结合 $\sigma_{\min}(M_N)$ 就得到稳态残差上界。若一族实例中的其余几何因子一致受控，尤其分母保持正下界，自核趋于常数便给出残差一致趋零。


<a name="cmp-05"></a>

## 6. CMP-05｜同一个仿射核：三周期成功，六周期失败

统一使用

$$
K(p,q)=1+p^\top q,
\qquad
\phi(p)=(1,p)\in\mathbb R^3.
$$

两例共用这一核和同一 raw 读出、更新规则，由轨迹的评价空间与目标关系解释不同结果。

### 6.1 例 A′：原三周期加入常数特征后成功

对原三周期 $x_{t+1}=-x_t-x_{t-1}$、$(x_0,x_1)=(1,2)$，加入常数特征后，评价矩阵行列式为 $21$。它可以插值缩放目标，三个稳态预测残差都为零。


<a name="cmp-05-proof-1"></a>

<details>
<summary>CMP-05 计算：仿射三周期的满秩评价与显式插值</summary>


仍取 $x_{t+1}=-x_t-x_{t-1}$、$(x_0,x_1)=(1,2)$，则

$$
\Phi=
\begin{pmatrix}
1&2&1\\
1&-3&2\\
1&1&-3
\end{pmatrix},
\qquad
\det\Phi=21.
$$

正确原目标行是

$$
B=(0,-1,-1),
\qquad
\mathbf y=(-3,1,2)^\top.
$$

自核与缩放目标为

$$
\kappa=(6,14,11),
\qquad
\mathbf h=(-18,14,22)^\top.
$$

评价矩阵满秩，因此缩放目标可实现；显式插值行是

$$
W_h=(6,-8,-8).
$$

逐行代入得到 $W_h\phi_1=-18$、$W_h\phi_2=14$、$W_h\phi_3=22$。由 CMP-03，raw 的三个稳态预测残差都为零。这给出了自核变化而预测成功的显式实例。

本例 $W_h\ne B$：$W_h$ 表示缩放目标，$B$ 表示原目标，raw 读出再除以 $\kappa$。比较算子系数时，应先采用共同的目标和读出；[06｜预测与算子恢复](06_recovery.md) 的 source 算子恢复问题使用这种一致的表示语义。


</details>


### 6.2 例 B：六周期在仿射核下仍有 $\pm4/5$

改用

$$
x_{t+1}=x_t-x_{t-1},
\qquad (x_0,x_1)=(2,1).
$$

该轨迹有六个 pair：

| 相位 | pair $p_i$ | $(y_i,\kappa_i,h_i)$ | $r_i^\infty$ |
|---|---|---|---|
| 1 | $(1,2)$ | $(-1,6,-6)$ | $-4/5$ |
| 2 | $(-1,1)$ | $(-2,3,-6)$ | $4/5$ |
| 3 | $(-2,-1)$ | $(-1,6,-6)$ | $-4/5$ |
| 4 | $(-1,-2)$ | $(1,6,6)$ | $4/5$ |
| 5 | $(1,-1)$ | $(2,3,6)$ | $-4/5$ |
| 6 | $(2,1)$ | $(1,6,6)$ | $4/5$ |

这里原目标表示为 $B=(0,1,-1)$。六个三维特征张成 $\mathbb R^3$，但 $\operatorname{rank}\Phi=3<6$。取关系系数

$$
z=(-1,1,-1,1,-1,1)^\top,
$$

可核对 $\Phi^\top z=0$，而 $z^\top\mathbf h=12\ne0$，故缩放目标不相容。

精确幅度由下面的周期参数见证给出，再由 CMP-03 的唯一周期极限连接到零初始化。同一实例使用 source 时，预测残差平方和至多为 $12$，并趋于零。


<a name="cmp-05-proof-2"></a>

<details>
<summary>CMP-05 证明：显式周期参数见证给出精确交替残差</summary>


取一轮开始前的 raw 行参数

$$
W_0^\infty=\left(\frac25,\frac{64}{15},-\frac{44}{15}\right).
$$

按 $v_i=W_{i-1}\phi_i/\kappa_i$、$r_i=y_i-v_i$、$W_i=W_{i-1}+r_i\phi_i^\top$ 逐步计算：

| 相位 | 更新前预测 $v_i$ | 残差 $r_i$ | 更新后 $W_i$ |
|---|---|---|---|
| 1 | $-1/5$ | $-4/5$ | $(-2/5,\ 52/15,\ -68/15)$ |
| 2 | $-14/5$ | $4/5$ | $(2/5,\ 8/3,\ -56/15)$ |
| 3 | $-1/5$ | $-4/5$ | $(-2/5,\ 64/15,\ -44/15)$ |
| 4 | $1/5$ | $4/5$ | $(2/5,\ 52/15,\ -68/15)$ |
| 5 | $14/5$ | $-4/5$ | $(-2/5,\ 8/3,\ -56/15)$ |
| 6 | $1/5$ | $4/5$ | $(2/5,\ 64/15,\ -44/15)$ |

第六步回到 $W_0^\infty$，所以这是一条精确周期解。六个特征张成整个 $\mathbb R^3$；由 CMP-03 的严格周期压缩，周期起点唯一，任意初始化都趋向该周期。因此，原始 $W_0=0$ 出发的固定点残差也趋向上述交替值。

对同一轨迹使用 source 校正，目标变回 $y_i=B\phi_i$，自核满足 $\kappa_i\le6$，且 $\lVert B\rVert_F^2=2$。原稿 Theorem 2 因而给出

$$
\sum_{t\ge1}\frac{\lVert r_t^{\mathrm{src}}\rVert^2}{\kappa_t}\le2,
\qquad
\sum_{t\ge1}\lVert r_t^{\mathrm{src}}\rVert^2\le12,
\qquad
r_t^{\mathrm{src}}\to0.
$$

这就在相同仿射核、相同轨迹上给出了 raw 失败与 source 修复的对照。


</details>


### 6.3 三例放在同一张表里

| 案例与核 | 周期 / 特征秩 | 自核 | raw 稳态预测残差 |
|---|---|---|---|
| A：齐次线性 | $P=3$，$n=2$ | $(5,13,10)$ | 全部 $9/7$ |
| A′：仿射 | $P=3$，$n=3$ | $(6,14,11)$ | 全部 $0$ |
| B：仿射 | $P=6$，$n=3$ | $(6,3,6,6,3,6)$ | $-4/5,+4/5$ 交替 |

满行秩使 A′ 可以插值全部周期目标；A 和 B 的秩亏留下特征关系，而对应的 $Z^\top\mathbf h\ne0$ 给出了失配的具体见证。


<a name="cmp-06"></a>

## 7. CMP-06｜严格正定指数核的有限周期边界

若周期中的相异输入点在所选核下产生严格正定 Gram 矩阵，特征向量线性无关，评价算子满射。因此任意缩放目标都可在这些有限点上插值，raw 的周期稳态预测残差为零。

原稿度量指数核

$$
K_G(p,q)=\exp(p^\top Gq),\qquad G\succ0,
$$

在有限组两两相异的点上满足这一严格正定性质。因此，这一指数核在有限周期上可插值任意缩放目标，raw 的稳态预测残差为零。证明由指数特征展开和有限点的多项式插值给出。


<a name="cmp-06-proof-1"></a>

<details>
<summary>CMP-06 证明：指数特征的严格正定性与周期结论</summary>


写 $G=R^\top R$，$R$ 可逆，令 $z_i=Rp_i$。指数核的特征分解为

$$
\phi_G(p)=\bigoplus_{m\ge0}\frac{(Rp)^{\otimes m}}{\sqrt{m!}}.
$$

对任意系数 $a_1,\ldots,a_P$，

$$
\sum_{i,j}a_ia_j e^{z_i^\top z_j}
=\sum_{m\ge0}\frac1{m!}
\left\lVert\sum_i a_i z_i^{\otimes m}\right\rVert^2
\ge0.
$$

若左侧为零，每个非负项都为零，因此对任意多项式 $f$ 都有 $\sum_i a_if(z_i)=0$。由于点两两相异，对每个 $j$ 可以选取

$$
f_j(z)=
\prod_{i\ne j}
\frac{\langle z-z_i,z_j-z_i\rangle}
{\lVert z_j-z_i\rVert^2},
$$

它满足 $f_j(z_j)=1$、$f_j(z_i)=0$（$i\ne j$）。于是 $a_j=0$。因此 Gram 二次型仅在零系数处为零，Gram 矩阵严格正定。

严格正定性说明周期特征线性无关，$N=\{0\}$，评价空间覆盖全部有限目标。也可直接用可逆 Gram 矩阵构造插值：每个输出坐标的函数取有限核展开，系数解为 Gram 逆乘该坐标的目标向量，因而有有限范数。

再用 CMP-03，周期稳态 raw 预测残差为零。若非最小周期重复同一输入，只要目标来自同一确定性可实现关系，重复约束一致，可以先合并相同输入；结论仍针对实际有限的相异点集。


</details>


### 有限周期结论的使用范围

这条结论使用固定的有限点集及其周期投影积。推广到点数不断增长或非周期的轨迹时，需要进一步控制插值器的统一范数和访问结构，CMP-08 给出相应边界。

有限上下文还受到瞬态和深度误差影响：病态 Gram 矩阵或较弱周期压缩会延长瞬态，实际有限层的求解误差则按 [07｜Attention 实现与深度](07_realization.md) 分析。因此，指数核的周期实验适合观察条件数、收敛速度和深度误差；低秩核的 $9/7$ 与 $\pm4/5$ 例则展示缩放目标失配。


<a name="cmp-07"></a>

## 8. CMP-07｜两类普适正下界的精确反例

### 8.1 只依赖自核比与 Gram 条件数的正下界

第一类候选要求存在严格正常数 $c$，只依赖 $\max_i\kappa_i/\min_i\kappa_i$ 与周期 Gram 条件数，使所有原目标精确可实现的有限周期实例都满足

$$
\frac1P\sum_{i=1}^P
\frac{\lVert r_i^\infty\rVert^2}{\kappa_i}
\ge c\,\lVert B\rVert_{\mathrm{op}}^2.
$$

仿射三周期 A′ 使这项候选失败：其自核比为 $7/3$，Gram 条件数为 $7$，目标算子非零，稳态残差却为零。


<a name="cmp-07-proof-1"></a>

<details>
<summary>CMP-07 计算：有限条件数下的零残差反例</summary>


这条候选的“所有实例”量词不成立。直接取仿射三周期 A′：

$$
\Gamma=
\begin{pmatrix}
6&-3&0\\
-3&14&-8\\
0&-8&11
\end{pmatrix},
\qquad
\operatorname{spec}(\Gamma)=\{3,7,21\}.
$$

它的自核比为 $7/3$，Gram 条件数为 $7$，均有限；正确 $B=(0,-1,-1)$ 满足 $\lVert B\rVert_{\mathrm{op}}^2=2$，但 $\mathbf r^\infty=0$。候选不等式要求 $0\ge2c(7/3,7)>0$，矛盾。

反例针对的量词是“全部精确可实现实例”，其中包含缩放目标相容的实例。加入实际失配或目标方向条件后，可以使用 CMP-04 的实例级下界。


</details>


### 8.2 即使限制不相容，也没有与实例无关的统一幅度

第二类候选要求存在通用 $c>0$，使每个不相容有限周期实例都满足 $\max_i\lVert r_i^\infty\rVert\ge c\lVert\mathbf h\rVert_\infty$。下面构造始终不相容的有理参数族，其残差相对幅度趋于零，从而否定这项候选。


<a name="cmp-07-proof-2"></a>

<details>
<summary>CMP-07 证明：不相容有理族的残差可以任意小</summary>


取 $P=3$、$b\in\mathbb Q$、$0<b<1$，

$$
\phi_1=(1,0),\quad
\phi_2=(-1/2,b),\quad
\phi_3=(-1/2,-b),
\qquad B=(1,0).
$$

于是

$$
\mathbf y=(1,-1/2,-1/2)^\top,\qquad
\kappa=(1,1/4+b^2,1/4+b^2).
$$

特征左零空间由 $z=(1,1,1)^\top$ 张成。计算

$$
z^\top\mathbf h=\frac34-b^2,
\qquad
z^\top Mz=\frac34+b^2.
$$

第二个等式可由 $z^\top\Gamma z=0$ 和 $M+M^\top=D+\Gamma$ 得出。对于一维零空间，CMP-03 的公式不依赖基是否归一化，直接给出

$$
r_i^\infty=\frac{3/4-b^2}{3/4+b^2},
\qquad i=1,2,3.
$$

取有理 $b$ 趋近 $\sqrt3/2$。因 $\sqrt3/2$ 无理，所取有理点始终有 $b^2\ne3/4$，故每个实例都不相容；同时 $r_i^\infty\to0$。在此范围

$$
\lVert\mathbf h\rVert_\infty=1.
$$

因此任何与实例无关的正 $c$ 最终都会被违反。


</details>


第一例的 Gram 条件数有限，否定“只依赖自核比与条件数、对所有实例严格为正”的候选。第二族在不相容实例内部排除统一幅度，其 Gram 矩阵秩亏，结论限于上述与实例无关的常数。

保留几何因子和实际失配距离后，CMP-04 给出可计算的实例级正下界。


<a name="cmp-08"></a>

## 9. CMP-08｜非周期轨迹上的相容性边界

有限周期的关键是每个相位无限重复：若某个稳态相位残差非零，它会持续出现。因此有

$$
r_t\to0
\iff \mathbf r^\infty=0
\iff \mathbf h\in\operatorname{ran}\mathrm{Ev}_P.
$$

第一项描述时间序列的尾部，第二项描述各相位的稳态极限。零初始化的瞬态仍由第 1 节的读出规则决定。

对一般无限轨迹，早期约束可能再也不出现。全局缩放目标不能被一个共同算子拟合，仍可能不妨碍后来预测残差趋零。


<a name="cmp-08-proof-1"></a>

<details>
<summary>CMP-08 严格反例：一次早期失配不强迫尾部残差非零</summary>


在一般特征序列层面，取 $e=(1,0)$，

$$
\phi_1=2e,\qquad \phi_t=e\ (t\ge2),
\qquad W_g=(1,0).
$$

于是 $y_1=2$、$y_t=1$（$t\ge2$），$\kappa_1=4$、其余自核为 $1$。缩放目标为 $h_1=8$、$h_t=1$（$t\ge2$）。

不存在共同 $W$ 同时插值全部缩放目标：尾部要求 $We=1$，却会使第一位置 $W(2e)=2\ne8$。

从 raw 的 $W_0=0$ 出发，第一步 $r_1=2$，更新后 $W_1=(4,0)$。

第二步 $r_2=1-4=-3$，更新后 $W_2=(1,0)$。

以后所有预测都为 $1$，所以 $r_t=0$ 对 $t\ge3$ 成立。

因此，这个一般特征序列的全局缩放目标不相容，而预测残差从第三步起为零。它给出了特征层面的非周期边界。


</details>


对最终周期轨迹，判据应用于尾部特征、目标和周期张成，早期输入决定进入尾部时的参数初始化。稠密、非周期或近似重复轨迹的长期分析，还需要统一可实现范数、访问结构或其它误差控制。

## 10. 两条修复机制与对应实验

source 把有效目标恢复为 $y_t$。若原目标具有精确的有限 HS 范数表示，它便消除了这里的缩放失配；结合有界特征，[04｜预测误差预算](04_prediction.md) 的预算给出一般轨迹上的预测一致性。

共享几何通过核改变自核。原三周期取 $G_{1/2}$ 时，$p_t^\top G_{1/2}p_t\equiv7$，raw 缩放目标成为 $7y_t$，由原线性目标的整体缩放表示。source 修改列标度，metric control 使用使自核恒定的几何，两条机制分别见目标公式和 [05｜二阶共享几何](05_geometry.md)。

现有 R03/R04 材料包含 $9/7$ 与 $\pm4/5$ 的精确有理数计算、三角系统固定点核验，以及隐式递推与稳态相位的数值对照。展示时可分别呈现固定点求解、周期残差和有限层瞬态，并统一采用 $r_t$ 的尺度；若使用 $\delta_t$，则按相位乘自核换算。案例参数见 [09｜实例与反例](../experiments/cases.md)，实验安排见 [08｜实验与后续研究](../experiments/README.md)。

指数核的有限周期实验适合测量相容情形下的瞬态、条件数与深度误差。非周期指数核的长期目标失配仍是独立研究范围，长周期实验为有限周期结论提供证据。


<a name="page-detail-11"></a>

<details>
<summary>版本、原稿映射与来源</summary>


### 原稿与研究材料映射

- **CMP-01**：原 Proposition 2、Appendix A.2，含深度收敛、逐周期恒等式和精确 $9/7$ 极限。
- **CMP-02**：R04 T3 定理 1，用评价空间、左零空间和目标方向判断相容性。
- **CMP-03**：R04 T3 定理 2，含周期压缩、稳态闭合和 raw 预测残差公式。
- **CMP-04**：R04 T3 定理 3、3′，给出失配距离的奇异值界与方向依赖。
- **CMP-05**：R03 同核脚本、R04 T3 例 A′/B，含满秩插值和六相位精确参数见证。
- **CMP-06**：R04 T3 满秩推论与原稿指数特征，给出有限相异点的严格正定性及周期结论。
- **CMP-07**：R04 T3 定理 4、`STOP.md`，以两组反例否定不同量词的普适下界。
- **CMP-08**：R04 T3 定理 5，保留周期等价与非周期特征层反例。

证明文本、精确核验、人工审阅及相对文献的增量统一记录于 [11｜结论版本与开放问题](../reference/versions-and-open-questions.md)。CMP-02 使用经典线性相容性；CMP-03 的增量需结合已有不相容循环 Kaczmarz 理论评价。各稳定 ID 用于引用当前结论。

### 统一记号与历史勘误

例 A′ 的原目标行统一为 $B=(0,-1,-1)$，对应 $\mathbf y=(-3,1,2)^\top$。旧文某些位置写成 $(0,1,-1)$；修正后的 $\lVert B\rVert^2=2$，原下界反例保持成立。

原目标精确可实现时，变动自核是失配的必要条件；充分判据为实际 $Z^\top\mathbf h\ne0$。旧文“也不是必要条件”的措辞由常自核推论覆盖。维数条件统一写成 $\operatorname{rank}\Phi<P$；写成 $P>2d$ 时，另保留 $\operatorname{rank}\Phi=2d$ 条件。

周期公式统一以 $r_i^\infty$ 表示稳态预测残差；旧文 $r\equiv0$ 或 $r_t\equiv0$ 的简写按稳态解释。约束残差为 $\delta_i^\infty=\kappa_i r_i^\infty$，等价地 $r_i^\infty=\delta_i^\infty/\kappa_i$。raw 与 source 都是正交 Kaczmarz。A′ 的 $W_h$ 与 $B$ 分别表示缩放目标和原目标，其系数比较先统一读出语义。

投影积按行算子右乘写为 $P_1\cdots P_P$，列向量使用对应的逆序乘积。周期结论在正文显式使用“特征和目标按同一周期重复”的条件；确定性递推的周期 pair 满足这一要求。CMP-08 的早期失配例保留在一般特征层面。评价空间的类型统一为 $\mathbb R^{P\times d}$ 中的值域；旧写法 $h\in V_P$ 将目标空间与特征空间混在一起，按 CMP-02 的评价算子改写。

[R04 T3｜周期相容性](../provenance/modules/periodic-compatibility-r04.md) 保留原始交付及停止记录；上述勘误用于当前阅读层。相关来源统一见 [12｜材料与完整来源](../provenance/README.md)。

### 来源

1. [原稿 Main Results：Lemma 1、Proposition 2、Theorem 2](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)。
2. [原稿 Appendix A.2：$9/7$ 恒等式与周期压缩证明；A.3：指数特征](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)。
3. [全量理论与完整证明材料包](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal)：相关原件位于“01_按新增定理分组_陈述与完整证明/B1_有限周期失配判据与稳态残差_R04”；同核实验脚本位于`03_实验源码与证明核验/matched_affine_counterexample.py`。
4. [R04 原始结果包](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)：权威本轮材料为 `results/T3/statement.md`、`proof.md`、`STOP.md`、`limitations.md`、`checks.py`、`counterexamples.py`。本页按上述逐条勘误读取。

原稿入口 [10｜原论文与新增成果](../reference/original-paper.md)；原始 T3 档案 [R04 T3｜周期相容性](../provenance/modules/periodic-compatibility-r04.md)；来源索引 [12｜材料与完整来源](../provenance/README.md)；实验与案例分别见 [08｜实验与后续研究](../experiments/README.md)、[09｜实例与反例](../experiments/cases.md)。


</details>

---

← [02｜目标与归一化](02_targets.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [04｜预测误差预算](04_prediction.md) →


---

## 原始证据：research_materials/theory/04_prediction.md

[固定版本原文](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory/04_prediction.md)

# 04｜预测误差预算

← [03｜可实现性与周期失配](03_compatibility.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [05｜二阶共享几何](05_geometry.md) →

source-normalized CKD 的预测预算来自一个简单的几何事实：每次更新都把当前算子投影到新标签所确定的约束上。精确可实现时，这次修正消耗的算子误差能量，恰好等于归一化预测残差的平方。

本页先建立这条恒等式，再说明它怎样给出预测一致性、有界 AR(p) 的具体预算，以及初始化和模型误差的影响。共享几何中的常数见 [05｜二阶共享几何](05_geometry.md)，恢复问题见 [06｜预测与算子恢复](06_recovery.md)。


## 预测预算的设定

设 $\mathcal H$ 为实 Hilbert 特征空间，输出空间为 $\mathbb R^d$。输入状态可以是二阶 pair state，也可以是更一般的有限阶状态。记

$$
\phi_t=\phi(p_t),\qquad
K(p_t,p_s)=\langle\phi_t,\phi_s\rangle_{\mathcal H},\qquad
\kappa_t=\lVert\phi_t\rVert_{\mathcal H}^2\in(0,\infty).
$$

source-normalized 权重按**来源位置**归一化：

$$
L_{t,s}=\mathbf 1_{\{s\le t\}}\frac{K(p_t,p_s)}{\kappa_s},
\qquad L_{t,t}=1.
$$

其固定点满足因果三角方程

$$
v_t^*=\sum_{s<t}L_{t,s}(y_s-v_s^*).
$$

本页统一使用**更新前**预测残差

$$
r_t:=y_t-v_t^*=y_t-W_{t-1}\phi_t,
$$

以及在线算子递推

$$
W_0=0,\qquad
W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^*,
\qquad
\phi_t^*(h)=\langle\phi_t,h\rangle.
$$

$W_t$ 是从 $\mathcal H$ 到 $\mathbb R^d$ 的算子。有限维时它是矩阵，Hilbert–Schmidt 范数就是 Frobenius 范数。初始化的两种作用在 PRED-05 中说明。

本页采用精确可实现性假设：

$$
\exists W_g\in\mathrm{HS}(\mathcal H,\mathbb R^d)
\quad\text{使得}\quad
y_t=W_g\phi_t\quad\text{对每个 }t\ge1\text{ 成立}.
$$

它把标签、特征和比较算子连接起来；含模型误差的情形由 PRED-06 给出相应恒等式。


<a name="pred-01"></a>

## PRED-01｜每一步残差都对应一份能量下降

在上述设定下，对每个有限 $N$，

$$
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{\kappa_t}
=\lVert W_g\rVert_{\mathrm{HS}}^2
-\lVert W_g-W_N\rVert_{\mathrm{HS}}^2
\le \lVert W_g\rVert_{\mathrm{HS}}^2.
$$

因而

$$
\sum_{t\ge1}\frac{\lVert r_t\rVert^2}{\kappa_t}<\infty,
\qquad
\frac{\lVert r_t\rVert}{\sqrt{\kappa_t}}\longrightarrow0.
$$

每一步预测误差消耗同样多的算子误差能量。证明把 source 更新写成正交投影，再对能量差求和。


<a name="pred-01-proof-1"></a>

<details>
<summary>完整证明：固定点接口、正交投影与能量求和</summary>


**第一步：固定点与在线递推一致。** 从 $W_0=0$ 展开，

$$
W_{t-1}=\sum_{s<t}\frac{r_s}{\kappa_s}\phi_s^*.
$$

因此

$$
W_{t-1}\phi_t
=\sum_{s<t}\frac{\langle\phi_s,\phi_t\rangle}{\kappa_s}r_s
=\sum_{s<t}L_{t,s}(y_s-v_s^*).
$$

令 $v_t^*=W_{t-1}\phi_t$，便得到固定点三角方程。反之，该方程先唯一确定 $v_1^*=0$，再依次唯一确定 $v_2^*,v_3^*,\ldots$；以这些残差构造的 $W_t$ 满足同一递推。因此固定点方程与在线递推等价。对任何包含位置 $t$ 的有限前缀，前 $t$ 个三角方程相同，故同一个在线序列与不同前缀的固定点相容。

**第二步：每个算子均在所需空间中。** 若 $u\in\mathbb R^d$、$\phi\in\mathcal H$，则秩一算子 $u\phi^*$ 的 HS 范数为

$$
\lVert u\phi^*\rVert_{\mathrm{HS}}^2
=\lVert u\rVert^2\lVert\phi\rVert_{\mathcal H}^2.
$$

有限个此类算子的和仍为 HS 算子，故每个 $W_t$ 和 $E_t:=W_g-W_t$ 都具有有限 HS 范数。所有后续能量差都因此良定。

**第三步：精确可实现性给出投影递推。** 令

$$
\nu_t=\frac{\phi_t}{\sqrt{\kappa_t}},\qquad
P_t=I-\nu_t\nu_t^*.
$$

因为 $\lVert\nu_t\rVert=1$，有 $P_t^*=P_t$、$P_t^2=P_t$。它是到 $\nu_t^\perp$ 的正交投影。由精确可实现性，

$$
r_t=y_t-W_{t-1}\phi_t=(W_g-W_{t-1})\phi_t=E_{t-1}\phi_t.
$$

于是

$$
\begin{aligned}
E_t
&=E_{t-1}-\frac{r_t}{\kappa_t}\phi_t^*\\
&=E_{t-1}\left(I-\frac{\phi_t\phi_t^*}{\kappa_t}\right)
=E_{t-1}P_t.
\end{aligned}
$$

精确可实现性在这一步给出了投影递推。

**第四步：计算一步减少的能量。** 取一组包含 $\nu_t$ 的正交基。$P_t$ 消去 $\nu_t$ 分量并保持其正交补，所以

$$
\lVert E_{t-1}\rVert_{\mathrm{HS}}^2
-\lVert E_{t-1}P_t\rVert_{\mathrm{HS}}^2
=\lVert E_{t-1}\nu_t\rVert^2.
$$

也可以把 $E_{t-1}$ 分成 $E_{t-1}P_t$ 与 $E_{t-1}(I-P_t)$ 两个 HS 正交分量，得到同一个勾股恒等式。再用

$$
E_{t-1}\nu_t=\frac{r_t}{\sqrt{\kappa_t}},
$$

便得到

$$
\lVert E_{t-1}\rVert_{\mathrm{HS}}^2
-\lVert E_t\rVert_{\mathrm{HS}}^2
=\frac{\lVert r_t\rVert^2}{\kappa_t}.
$$

**第五步：望远镜求和。** 对 $t=1,\ldots,N$ 求和，中间能量项相消。$E_0=W_g$，故

$$
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{\kappa_t}
=\lVert W_g\rVert_{\mathrm{HS}}^2-\lVert E_N\rVert_{\mathrm{HS}}^2.
$$

右侧不超过初始能量。左侧是非负项的单调部分和，因而收敛；收敛级数的通项趋零，得到加权残差结论。证明完毕。

### 仿射约束的投影解释

同一个 source 更新也是把 $W_{t-1}$ 正交投影到仿射集合

$$
\{W\in\mathrm{HS}(\mathcal H,\mathbb R^d):W\phi_t=y_t\}.
$$

其修正量 $r_t\phi_t^*/\kappa_t$ 使约束恰好满足，而且与所有满足 $H\phi_t=0$ 的可行方向 HS 正交。raw 更新对应约束 $W\phi_t=\kappa_ty_t$，两种目标的关系见 [02｜目标与归一化](02_targets.md)。


</details>



<a name="pred-02"></a>

## PRED-02｜有界自核把预算转成预测一致性

在 PRED-01 的条件下，再假设

$$
\kappa_{\max}:=\sup_{t\ge1}\kappa_t<\infty.
$$

则

$$
\sum_{t\ge1}\lVert r_t\rVert^2
\le \kappa_{\max}\lVert W_g\rVert_{\mathrm{HS}}^2,
\qquad
\lVert r_t\rVert\longrightarrow0.
$$

证明只需用自核上界比较两种平方和。


<a name="pred-02-proof-1"></a>

<details>
<summary>完整证明：从加权预算到残差趋零</summary>


对每个 $N$，

$$
\sum_{t=1}^{N}\lVert r_t\rVert^2
=\sum_{t=1}^{N}\kappa_t\frac{\lVert r_t\rVert^2}{\kappa_t}
\le\kappa_{\max}
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{\kappa_t}
\le\kappa_{\max}\lVert W_g\rVert_{\mathrm{HS}}^2.
$$

取单调极限可得非加权平方和有限；非负可和数列的通项趋零，故残差趋零。


</details>


自核上界把加权预算转成通常的预测误差预算；一般正自核对应的结论是 PRED-01 的 $\lVert r_t\rVert/\sqrt{\kappa_t}\to0$。

### 前缀平均误差

记 $C=\kappa_{\max}\lVert W_g\rVert_{\mathrm{HS}}^2$。有限前缀有

$$
\frac1N\sum_{t=1}^{N}\lVert r_t\rVert^2\le\frac CN.
$$

前 $N$ 个位置的最小平方误差也不超过 $C/N$。最后位置的 $\lVert r_N\rVert^2\le C/N$ 或几何速率需要额外的轨迹结构；持续激励下的结果见 [06｜预测与算子恢复](06_recovery.md)。

### 有限层输出的误差分解

本页的 $r_t=y_t-v_t^*$ 使用三角系统的精确固定点。若实际网络只有 $\ell$ 层，

$$
y_t-v_t^{(\ell)}
=(y_t-v_t^*)+(v_t^*-v_t^{(\ell)}).
$$

第一项由预测预算控制，第二项由 [07｜Attention 实现与深度](07_realization.md) 的矩阵幂和实现条件控制。两部分合起来给出有限层输出的误差。


<a name="pred-03"></a>

## PRED-03｜有界 AR(p) 的仿射核预算

设状态和目标满足

$$
\zeta_t=
\begin{pmatrix}
x_t\\x_{t-1}\\\vdots\\x_{t-p+1}
\end{pmatrix}\in\mathbb R^{pd},
\qquad
y_t=x_{t+1}=\sum_{j=1}^{p}A_jx_{t-j+1}=B\zeta_t,
$$

其中 $B=[A_1\ \cdots\ A_p]$，每个 $A_j\in\mathbb R^{d\times d}$。假设轨迹有界：

$$
\sup_t\lVert\zeta_t\rVert\le R_0.
$$

采用仿射核及其显式特征

$$
K(\zeta,\xi)=1+\zeta^\top\xi,\qquad
\phi(\zeta)=\begin{pmatrix}1\\\zeta\end{pmatrix}.
$$

**预测预算。** 对零在线初始化的 source-normalized CKD，

$$
\sum_{t\ge1}\lVert y_t-v_t^*\rVert^2
\le (1+R_0^2)\sum_{j=1}^{p}\lVert A_j\rVert_F^2.
$$


<a name="pred-03-proof-1"></a>

<details>
<summary>完整证明与这个核的作用</summary>


定义表示矩阵

$$
W_g=[0\ B]\in\mathbb R^{d\times(1+pd)}.
$$

则对每个状态，

$$
W_g\phi(\zeta_t)=0+B\zeta_t=y_t.
$$

因此递推式与所选特征直接给出精确可实现性。特征空间有限维，$W_g$ 自动为 HS 算子，且

$$
\lVert W_g\rVert_{\mathrm{HS}}^2
=\lVert B\rVert_F^2
=\sum_{j=1}^{p}\lVert A_j\rVert_F^2.
$$

同时

$$
1\le\kappa_t=1+\lVert\zeta_t\rVert^2\le1+R_0^2.
$$

PRED-01 的全部假设满足，再以 $\kappa_{\max}=1+R_0^2$ 使用 PRED-02，便得到所述预算。证明完毕。

仿射常数特征使自核至少为1，因此零状态不会产生分母为零。对齐次线性核 $\phi(\zeta)=\zeta$，若出现 $\zeta_t=0$，则更新公式中的 $\kappa_t$ 为零，必须另行定义跳过或退化规则；本推论没有这个问题。

轨迹有界是本推论的条件；它可由具体递推和初值进一步验证。阶数与输出维度通过 $\zeta_t$、$B$ 的尺寸进入同一预算。


</details>


该预算也适用于只激励少数方向的轨迹。沿轨迹预测趋准以后，参数恢复还取决于这些方向如何覆盖目标算子，见 [06｜预测与算子恢复](06_recovery.md)。


<a name="pred-04"></a>

## PRED-04｜剩余预算衡量尚存的算子误差

沿用 PRED-01 的记号，定义

$$
\Delta_N:=\lVert W_g-W_N\rVert_{\mathrm{HS}}^2.
$$

由一步恒等式，$\Delta_N$ 非增且非负，因此它有极限。记

$$
\Delta:=\lim_{N\to\infty}\Delta_N
=\lVert W_g\rVert_{\mathrm{HS}}^2
-\sum_{t\ge1}\frac{\lVert r_t\rVert^2}{\kappa_t}.
$$

**恢复判据。**

$$
\Delta=0
\quad\Longleftrightarrow\quad
W_N\longrightarrow W_g
\quad\text{于 HS 范数}.
$$


<a name="pred-04-proof-1"></a>

<details>
<summary>完整证明：能量剩余量与 HS 恢复</summary>


证明只用定义：$\Delta=0$ 等价于 $\lVert W_g-W_N\rVert_{\mathrm{HS}}\to0$。零误差极限直接给出 $W_N$ 收敛到 $W_g$；当 $\Delta>0$ 时，恢复失败，而 $W_N$ 是否另有极限取决于投影积。


</details>


这说明预算可以严格没有耗尽，同时 $r_t\to0$。每一步残差只检测当下方向 $\phi_t$，并不检测算子的全部方向。具体 AR(2) 的严格正误差极限、周期缺口公式及 RKHS 空间结构见 [06｜预测与算子恢复](06_recovery.md)。

预算剩余量总有能量表达

$$
\Delta=\lVert W_g\rVert_{\mathrm{HS}}^2-
\sum_t\frac{\lVert r_t\rVert^2}{\kappa_t}
$$

在周期或相应投影积收敛条件下，还可以写成

$$
\Delta=\lVert W_g(I-P_V)\rVert_{\mathrm{HS}}^2
$$

其中 $V$ 是特征闭张成。这个空间公式的条件及非周期反例见 [06｜预测与算子恢复](06_recovery.md)。


<a name="pred-05"></a>

## PRED-05｜在线初值和深度初值各自进入哪里

若采用同一在线更新，但令 $W_0$ 为任意 HS 算子，PRED-01 的证明完全保留；唯一变化是初始误差为 $E_0=W_g-W_0$：

$$
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{\kappa_t}
=\lVert W_g-W_0\rVert_{\mathrm{HS}}^2
-\lVert W_g-W_N\rVert_{\mathrm{HS}}^2.
$$

这里对应的固定点含有附加项

$$
v_t^{*,W_0}=W_0\phi_t+
\sum_{s<t}L_{t,s}(y_s-v_s^{*,W_0}).
$$

在线初值通过这一附加项进入固定点；若 $W_0$ 在全部已出现特征上为零，附加项消失。预算常数统一为 $\lVert W_g-W_0\rVert_{\mathrm{HS}}^2$。

深度初值 $v^{(0)}$ 决定同一固定点系统的迭代误差：

$$
v^{(\ell)}-v^*=(I-\eta L)^\ell(v^{(0)}-v^*).
$$


<a name="pred-05-proof-1"></a>

<details>
<summary>完整计算：有限输出维度下的 Hilbert–Schmidt 范数</summary>


对于当前有限输出空间 $\mathbb R^d$，一个**有界**线性算子 $W_g:\mathcal H\to\mathbb R^d$ 自动是 HS 算子。若 $(e_j)_{j=1}^d$ 是输出的标准正交基，则

$$
\lVert W_g\rVert_{\mathrm{HS}}^2
=\sum_{j=1}^{d}\lVert W_g^*e_j\rVert_{\mathcal H}^2
\le d\lVert W_g\rVert_{\mathrm{op}}^2<\infty.
$$

这里的有限范数结论适用于已经实现全部目标的有界算子。


</details>



<a name="pred-06"></a>

## PRED-06｜模型误差通过交叉项进入预算

保留 source 更新，选一个比较算子 $W_g$，用 $\epsilon_t$ 记录标签与该算子的偏差。定义

$$
\epsilon_t:=y_t-W_g\phi_t.
$$

此时 $r_t=E_{t-1}\phi_t+\epsilon_t$。

对每个 $N$，能量恒等式为

$$
\sum_{t=1}^{N}
\frac{\lVert r_t\rVert^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}
=\lVert W_g-W_0\rVert_{\mathrm{HS}}^2
-\lVert W_g-W_N\rVert_{\mathrm{HS}}^2.
$$

将一次更新的误差平方直接展开，就得到上述修正。


<a name="pred-06-proof-1"></a>

<details>
<summary>完整计算：模型失配时的能量差</summary>


直接展开误差平方：

$$
\begin{aligned}
\lVert E_t\rVert_{\mathrm{HS}}^2
&=\left\lVert E_{t-1}-\frac{r_t}{\kappa_t}\phi_t^*\right\rVert_{\mathrm{HS}}^2\\
&=\lVert E_{t-1}\rVert_{\mathrm{HS}}^2
-\frac{2\langle E_{t-1}\phi_t,r_t\rangle}{\kappa_t}
+\frac{\lVert r_t\rVert^2}{\kappa_t}\\
&=\lVert E_{t-1}\rVert_{\mathrm{HS}}^2
-\frac{\lVert r_t\rVert^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}.
\end{aligned}
$$


</details>


交叉项 $2\langle\epsilon_t,r_t\rangle$ 记录模型误差与预测残差的相互作用。它可正可负，因此含噪或近似可实现问题的预算需要进一步控制这一项。

raw 更新的比较算子应实现缩放目标 $h_t=\kappa_ty_t$，并使用相应尺度的残差；这一目标接口见 [02｜目标与归一化](02_targets.md)、[03｜可实现性与周期失配](03_compatibility.md)。


<a name="page-detail-07"></a>

<details>
<summary>版本、证明来源与审签记录</summary>


原稿 Theorem 2、Corollary 1 和 Lemma 1 提供 PRED-01/02/03 的基线；R02 补全初始化、模型误差交叉项及尺度区分，R04 明确预算剩余量与恢复的接口。PRED-01/02/03 为上述条件下的证明与推论，PRED-04 为能量意义的等价，PRED-05/06 为已有解析补充。材料经过 R01–R04 的 AI 推导和复核，人类最终审签尚未记录；状态与后续变更统一见 [11｜结论版本与开放问题](../reference/versions-and-open-questions.md)。

能量分解与经典 Kaczmarz 投影相接；这里按依赖关系整理现有数学内容，文献归属及优先权继续沿台账管理。最后位置的统一速率、带噪保证、参数恢复和有限深度输出分别需要对应条件。

- [固定 SHA 的原稿 Main Results](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)。
- [R02 C｜预算与尺度](../provenance/modules/prediction-budgets-r02.md)：R02 抽象预算、两种尺度、初始化及交叉项；[R04 T1B｜周期缺口与 RKHS](../provenance/modules/rkhs-recovery-r04.md)：R04 缺口与恢复接口。
- [原稿及四轮全量材料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal)；[R04 权威回传包](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)。


</details>

---

← [03｜可实现性与周期失配](03_compatibility.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [05｜二阶共享几何](05_geometry.md) →


---

## 原始证据：research_materials/theory/05_geometry.md

[固定版本原文](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory/05_geometry.md)

# 05｜二阶共享几何

← [04｜预测误差预算](04_prediction.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [06｜预测与算子恢复](06_recovery.md) →

一个二阶递推可以在同一套几何下保持能量，即使它的 companion 矩阵在欧氏内积下并不正交。本页刻画这样的共享度量族，并把几何结构转换成对整个族一致的预测预算。

核心是 $G_\tau$：它由 $d,\tau$ 决定。系统成员的未知矩阵 $Q$ 可以变化，而度量、指数核和表示范数的常数保持一致。


## 从二阶递推寻找共同能量

考虑实向量递推

$$
x_{t+1}=A_1x_t+A_2x_{t-1},\qquad
x_t\in\mathbb R^d,\qquad d\ge1.
$$

令

$$
p_t=\begin{pmatrix}x_t\\x_{t-1}\end{pmatrix},
\qquad
C=\begin{pmatrix}A_1&A_2\\I_d&0\end{pmatrix},
\qquad p_{t+1}=Cp_t.
$$

我们希望在保留二阶递推结构的同时，找到对整族系统共同适用的守恒能量。为此考虑固定参数 $\tau$ 下的块度量

$$
G_\tau=
\begin{pmatrix}
I_d&\tau I_d\\
\tau I_d&I_d
\end{pmatrix},
\qquad -1<\tau<1.
$$

这里固定 $d,\tau$，再让未知 $Q$ 遍历 $O(d)$；“共享”指整族系统都使用这一个 $G_\tau$。


<a name="geo-01"></a>

## GEO-01｜欧氏正交会消去第一 lag

对实方阵 $A_1,A_2$，

$$
C^\top C=I_{2d}
\quad\Longleftrightarrow\quad
A_1=0,\qquad A_2\in O(d).
$$

直接要求 companion 矩阵欧氏正交，会把第一 lag 系数固定为零。选择合适的状态空间内积，才能容纳两条 lag 同时作用的等距系统。


<a name="geo-01-proof-1"></a>

<details>
<summary>完整证明：companion 矩阵的欧氏正交条件</summary>


直接相乘：

$$
C^\top C=
\begin{pmatrix}
A_1^\top A_1+I_d&A_1^\top A_2\\
A_2^\top A_1&A_2^\top A_2
\end{pmatrix}.
$$

若它等于 $I_{2d}$，左上块给出 $A_1^\top A_1=0$。由于

$$
\operatorname{tr}(A_1^\top A_1)=\lVert A_1\rVert_F^2,
$$

必有 $A_1=0$；右下块则给出 $A_2^\top A_2=I_d$。反之，代入 $A_1=0$ 和 $A_2^\top A_2=I_d$，四个块分别为 $I_d,0,0,I_d$，结论成立。


</details>



<a name="geo-02"></a>

## GEO-02｜块度量给出正定能量与有界轨迹

$G_\tau$ 的两个特征值是 $1+\tau$ 与 $1-\tau$，各有重数 $d$，所以 $|\tau|<1$ 恰好保证正定性。它给出与欧氏范数等价的能量；若 $C^\top G_\tau C=G_\tau$，轨迹便保持该能量，因而有界。

证明沿当前状态与上一状态的和、差方向分解二次型，再用 $G_\tau^{1/2}$ 把系统变换成欧氏正交系统。


<a name="geo-02-proof-1"></a>

<details>
<summary>完整计算：正定性、逆矩阵、范数等价与白化</summary>


对 $p=(a,b)\in\mathbb R^{2d}$，

$$
p^\top G_\tau p
=\lVert a\rVert^2+\lVert b\rVert^2+2\tau a^\top b.
$$

用和、差方向分解，

$$
p^\top G_\tau p
=\frac{1+\tau}{2}\lVert a+b\rVert^2
+\frac{1-\tau}{2}\lVert a-b\rVert^2.
$$

因此两个特征值为 $1+\tau$ 与 $1-\tau$，各有重数 $d$，并有

$$
G_\tau\succ0
\quad\Longleftrightarrow\quad
\lvert\tau\rvert<1.
$$

在这一范围，

$$
G_\tau^{-1}
=\frac1{1-\tau^2}
\begin{pmatrix}
I_d&-\tau I_d\\
-\tau I_d&I_d
\end{pmatrix},
$$

且

$$
(1-\lvert\tau\rvert)\lVert p\rVert^2
\le p^\top G_\tau p
\le(1+\lvert\tau\rvert)\lVert p\rVert^2.
$$

令 $R_\tau=G_\tau^{1/2}$ 为对称正定平方根，则 $\lVert R_\tau p\rVert^2=p^\top G_\tau p$。这套状态空间几何同时度量当前状态、上一状态及二者的交叉项。

若 $C^\top G_\tau C=G_\tau$，则白化后的矩阵

$$
O=R_\tau C R_\tau^{-1}
$$

满足

$$
O^\top O
=R_\tau^{-1}C^\top G_\tau C R_\tau^{-1}=I_{2d}.
$$

因此这个 $C$ 与欧氏正交矩阵相似。也可直接迭代等距恒等式得到

$$
p_t^\top G_\tau p_t=p_1^\top G_\tau p_1,
$$

再由范数等价推出该轨迹有界。


</details>



<a name="geo-03"></a>

## GEO-03｜共享度量恰好刻画一个正交参数族

固定 $d\ge1$、$\lvert\tau\rvert<1$。则

$$
C^\top G_\tau C=G_\tau
\quad\Longleftrightarrow\quad
A_2=Q\in O(d),\qquad A_1=\tau(Q-I_d).
$$


<a name="geo-03-proof-1"></a>

<details>
<summary>完整证明：必要方向与四个块的充分方向</summary>


先计算

$$
G_\tau C=
\begin{pmatrix}
A_1+\tau I_d&A_2\\
\tau A_1+I_d&\tau A_2
\end{pmatrix}.
$$

再左乘 $C^\top$，得到

$$
C^\top G_\tau C=
\begin{pmatrix}
A_1^\top A_1+\tau(A_1^\top+A_1)+I_d
&(A_1^\top+\tau I_d)A_2\\
A_2^\top(A_1+\tau I_d)
&A_2^\top A_2
\end{pmatrix}.
$$

**必要方向。** 假设该矩阵等于 $G_\tau$。右下块给出

$$
A_2^\top A_2=I_d.
$$

因为 $A_2$ 是方阵，它可逆且 $A_2^{-1}=A_2^\top$。记 $Q=A_2\in O(d)$。右上块满足

$$
(A_1^\top+\tau I_d)Q=\tau I_d.
$$

右乘 $Q^\top$，

$$
A_1^\top+\tau I_d=\tau Q^\top,
$$

再转置即得 $A_1=\tau(Q-I_d)$。右下块同时给出了 $A_2$ 的可逆性。

**充分方向。** 设 $A_2=Q\in O(d)$、$A_1=\tau(Q-I_d)$。

右下块为 $Q^\top Q=I_d$；右上块为

$$
(\tau(Q^\top-I_d)+\tau I_d)Q=\tau Q^\top Q=\tau I_d.
$$

左下块是它的转置，亦为 $\tau I_d$。左上块可直接展开。其超出 $I_d$ 的部分为

$$
\begin{aligned}
A_1^\top A_1+\tau(A_1^\top+A_1)
&=\tau^2(Q^\top-I_d)(Q-I_d)
+\tau^2(Q^\top+Q-2I_d)\\
&=\tau^2(2I_d-Q^\top-Q)
+\tau^2(Q^\top+Q-2I_d)\\
&=0.
\end{aligned}
$$

故左上块恰为 $I_d$，四块均与 $G_\tau$ 相同，充分方向成立。证明完毕。


</details>


### 共享度量下的系统族

固定 $\tau$ 后，成员为

$$
C_Q=
\begin{pmatrix}
\tau(Q-I_d)&Q\\
I_d&0
\end{pmatrix},
\qquad Q\in O(d).
$$

$G_\tau$ 不依赖 $Q$。当 $\tau\ne0$ 且 $Q\ne I_d$，$A_1,A_2$ 都非零，族内因此包含两条 lag 同时作用的系统。

在 $\tau\ne0$ 时，两个系数成比例的条件为

$$
\exists c\in\mathbb R:\ A_1=cA_2
\quad\Longleftrightarrow\quad Q\in\{I_d,-I_d\}.
$$


<a name="geo-03-proof-2"></a>

<details>
<summary>完整证明：两个 lag 系数何时成比例</summary>


证明直接来自 $\tau(Q-I_d)=cQ$，即 $(\tau-c)Q=\tau I_d$。因 $\tau\ne0$，必有 $c\ne\tau$，所以 Q 是标量倍数的单位阵；再用 Q 正交，标量只能为正负1。反向分别取 $c=0$ 与 $c=2\tau$。当 $\tau=0$ 时，任何 $Q$ 都有 $A_1=0=0A_2$。在 $d=1$ 时，$O(1)=\{1,-1\}$，所以该成比例条件对全族成立。


</details>


对原稿三周期例 $A_1=A_2=-1$，可取 $\tau=1/2$。其 pair state 的 $G_{1/2}$ 能量恒为7；因此度量线性核的自核恒为7。raw 规则仍投影到缩放目标，但缩放变成常数，可由 $7W_g$ 表示。这个例子展示了不变度量怎样把自核变成常数，实例定义见 [09｜实例与反例](../experiments/cases.md)。


<a name="geo-04"></a>

## GEO-04｜等距缺陷由一个矩阵控制

在已经满足

$$
A_1=\tau(A_2-I_d)
$$

的子族内，令 $D=A_2^\top A_2-I_d$，则

$$
C^\top G_\tau C-G_\tau
=
\begin{pmatrix}\tau I_d\\I_d\end{pmatrix}
D
\begin{pmatrix}\tau I_d&I_d\end{pmatrix}
=
\begin{pmatrix}
\tau^2D&\tau D\\
\tau D&D
\end{pmatrix}.
$$

在这条系数关系下，$A_2$ 偏离正交的矩阵 $D$ 决定整个等距缺陷。公式通过逐块展开得到，为进一步分析近似守恒系统提供了一个明确的代数量。


<a name="geo-04-proof-1"></a>

<details>
<summary>完整计算：等距缺陷的四个块</summary>


右下块直接是 $D$。右上块为

$$
(\tau(A_2^\top-I_d)+\tau I_d)A_2-\tau I_d
=\tau(A_2^\top A_2-I_d)=\tau D.
$$

左下块由转置得到 $\tau D$。左上块减去 $I_d$ 后，

$$
\begin{aligned}
&\tau^2(A_2^\top-I_d)(A_2-I_d)
+\tau^2(A_2^\top+A_2-2I_d)\\
&\hspace{1cm}=\tau^2(A_2^\top A_2-I_d)=\tau^2D.
\end{aligned}
$$

四块合并即得恒等式。


</details>



<a name="geo-05"></a>

## GEO-05｜整族的公共对称不变型是一维的

固定 $\tau\in(-1,1)$。若对称矩阵 $H\in\mathbb R^{2d\times2d}$ 对**每个** $Q\in O(d)$ 都满足

$$
C_Q^\top H C_Q=H,
$$

则

$$
H=\rho G_\tau,\qquad \rho\in\mathbb R.
$$

若还要求 $H\succ0$，则必须 $\rho>0$。因此公共对称不变型空间是一维的；公共正定度量只差一个正标量。


<a name="geo-05-proof-1"></a>

<details>
<summary>完整证明与单个系统的反例</summary>


写

$$
H=\begin{pmatrix}S&T\\T^\top&U\end{pmatrix},
$$

其中 $S,U$ 对称。

**第一步：使用 $Q=I_d$。** 此时 $C_I$ 交换两块，

$$
C_I=\begin{pmatrix}0&I_d\\I_d&0\end{pmatrix},
\qquad
C_I^\top H C_I=
\begin{pmatrix}U&T^\top\\T&S\end{pmatrix}.
$$

与 $H$ 相等给出 $U=S$、$T=T^\top$。

**第二步：使用所有 $Q$ 的右下块。** 一般 $C_Q^\top H C_Q$ 的右下块为 $Q^\top S Q$，所以

$$
Q^\top S Q=S\qquad\text{对所有 }Q\in O(d).
$$

取对角元为 $\pm1$ 的符号矩阵。对任何 $i\ne j$，可令两个符号相反，从而迫使 $S_{ij}=0$。再取交换坐标的置换矩阵，迫使所有对角元相等。因此 $S=\rho I_d$。

**第三步：使用右上块。** 代入 $A_1=\tau(Q-I_d)$、$A_2=Q$、$S=\rho I_d$，该块的等式为

$$
\rho\tau(Q^\top-I_d)Q+TQ=T.
$$

利用 $Q^\top Q=I_d$，等价于

$$
(T-\rho\tau I_d)(Q-I_d)=0
\qquad\text{对所有 }Q\in O(d).
$$

明确取 $Q=-I_d$，则 $Q-I_d=-2I_d$ 可逆，得到 $T=\rho\tau I_d$。故 $H=\rho G_\tau$。反之，由 GEO-03，任意标量倍数都对整个族不变。正定性由 GEO-02 给出 $\rho>0$。

**单个系统的情形。** 当 $d=1,Q=1$ 时，$C_Q$ 只是交换矩阵。每个

$$
H=\begin{pmatrix}a&b\\b&a\end{pmatrix}
$$

都满足 $C_Q^\top H C_Q=H$；当 $a>\lvert b\rvert$ 时它还是正定的。其中有与固定 $G_\tau$ 不成比例的度量；因此一维性来自整个 $O(d)$ 族的共同约束。


</details>



<a name="geo-06"></a>

## GEO-06｜目标表示的范数与 Q 无关

设

$$
B_Q=[\tau(Q-I_d)\ \ Q]\in\mathbb R^{d\times2d},
\qquad Q\in O(d).
$$

**矩阵恒等式。**

$$
B_QG_\tau^{-1}B_Q^\top=\frac{I_d}{1-\tau^2}.
$$

对点积指数核

$$
K_G(p,q)=e^{p^\top G_\tau q},
$$

取对称 Fock 特征实现

$$
\phi_G(p)=\bigoplus_{m\ge0}\frac{(R_\tau p)^{\otimes m}}{\sqrt{m!}},
\qquad R_\tau=G_\tau^{1/2},
$$

并令 $\pi_1$ 为一次分量投影，则

$$
W_g=B_QR_\tau^{-1}\pi_1
$$

满足

$$
W_g\phi_G(p)=B_Qp,\qquad
\lVert W_g\rVert_{\mathrm{HS}}^2=\frac{d}{1-\tau^2}.
$$

目标算子随 $Q$ 变化，而表示范数在整族上相同。一次特征块提供目标表示，矩阵恒等式给出其范数。


<a name="geo-06-proof-1"></a>

<details>
<summary>完整证明：矩阵恒等式与一次特征表示</summary>


由 GEO-02 的逆矩阵，

$$
\begin{aligned}
B_QG_\tau^{-1}
&=\frac1{1-\tau^2}
[\tau(Q-I_d)\ \ Q]
\begin{pmatrix}I_d&-\tau I_d\\-\tau I_d&I_d\end{pmatrix}\\
&=\frac1{1-\tau^2}
[-\tau I_d\ \ (1-\tau^2)Q+\tau^2I_d].
\end{aligned}
$$

右乘

$$
B_Q^\top=
\begin{pmatrix}
\tau(Q^\top-I_d)\\Q^\top
\end{pmatrix}
$$

后，分子为

$$
\begin{aligned}
&-\tau^2(Q^\top-I_d)
+\big((1-\tau^2)Q+\tau^2I_d\big)Q^\top\\
&=-\tau^2Q^\top+\tau^2I_d
+(1-\tau^2)I_d+\tau^2Q^\top=I_d.
\end{aligned}
$$

故矩阵恒等式成立。

特征内积满足

$$
\langle\phi_G(p),\phi_G(q)\rangle
=\sum_{m\ge0}\frac{(p^\top G_\tau q)^m}{m!}
=e^{p^\top G_\tau q}.
$$

一次块是 $R_\tau p$。$W_g$ 只在该块非零，所以

$$
W_g\phi_G(p)=B_QR_\tau^{-1}R_\tau p=B_Qp.
$$

它只作用在 $2d$ 维一次块上，因此为有限秩 HS 算子，且

$$
\begin{aligned}
\lVert W_g\rVert_{\mathrm{HS}}^2
&=\lVert B_QR_\tau^{-1}\rVert_F^2\\
&=\operatorname{tr}(B_QR_\tau^{-1}R_\tau^{-\top}B_Q^\top)\\
&=\operatorname{tr}(B_QG_\tau^{-1}B_Q^\top)
=\frac{d}{1-\tau^2}.
\end{aligned}
$$

证明完毕。


</details>


这里使用点积指数核 $e^{p^\top Gq}$ 的对称 Fock 表示。完整 RKHS 的空间结构与一次块坐标约定见 [06｜预测与算子恢复](06_recovery.md)。


<a name="geo-07"></a>

## GEO-07｜输入尺度决定两条具体预测预算

设 $p_1\ne0$，记

$$
s_\tau=\sqrt{p_1^\top G_\tau p_1}>0,\qquad
\bar p_t=p_t/s_\tau,\qquad
\bar y_t=y_t/s_\tau.
$$

由 GEO-03，

$$
p_t^\top G_\tau p_t=s_\tau^2,\qquad
\bar p_t^\top G_\tau\bar p_t=1.
$$

两者使用同一核函数 $K_G(p,q)=e^{p^\top G_\tau q}$，但在不同尺度的输入上运行 source CKD，因而得到不同的核矩阵和在线算子。

从 $W_0=0$ 出发，两种输入尺度分别给出

$$
\sum_{t\ge1}\lVert r_t\rVert^2\le e^{s_\tau^2}\frac{d}{1-\tau^2},
\qquad
\sum_{t\ge1}\lVert\bar r_t\rVert^2\le e\frac{d}{1-\tau^2}.
$$

两条残差均趋零。归一化算法再换回物理单位后，其误差预算为 $s_\tau^2ed/(1-\tau^2)$。这些常数对 $Q$ 一致，来自共同能量和 GEO-06 的表示范数。


<a name="geo-07-proof-1"></a>

<details>
<summary>完整计算：原尺度、单位能量与物理单位的预算</summary>


### 原尺度轨迹 U

令 $y_t=B_Qp_t$、$W_0=0$，预测和残差记为 $v_t^*,r_t$。自核恒为 $e^{s_\tau^2}$。使用 GEO-06 与 [04｜预测误差预算](04_prediction.md) 的 PRED-01/02：

$$
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{e^{s_\tau^2}}
=\frac{d}{1-\tau^2}
-\lVert W_g-W_N\rVert_{\mathrm{HS}}^2,
$$

$$
\sum_{t\ge1}\lVert r_t\rVert^2
\le e^{s_\tau^2}\frac{d}{1-\tau^2},
\qquad r_t\longrightarrow0.
$$

### 单位能量轨迹 S

输入 $\bar p_t$，标签 $\bar y_t=B_Q\bar p_t$，预测、残差和在线算子记作 $\bar v_t^*,\bar r_t,\bar W_t$。自核恒为 $e$；同一个表示算子 $W_g=B_QR_\tau^{-1}\pi_1$ 仍满足 $W_g\phi_G(\bar p_t)=\bar y_t$。因此

$$
\sum_{t=1}^{N}\frac{\lVert\bar r_t\rVert^2}{e}
=\frac{d}{1-\tau^2}
-\lVert W_g-\bar W_N\rVert_{\mathrm{HS}}^2,
$$

$$
\sum_{t\ge1}\lVert\bar r_t\rVert^2
\le e\frac{d}{1-\tau^2},
\qquad\bar r_t\longrightarrow0.
$$

若将这一条归一化算法的输出换回物理单位，误差为

$$
\varepsilon_t:=y_t-s_\tau\bar v_t^*
=s_\tau\bar r_t,
\qquad
\sum_{t\ge1}\lVert\varepsilon_t\rVert^2
\le s_\tau^2e\frac{d}{1-\tau^2}.
$$

物理单位下的 $\varepsilon_t$ 对应归一化算法的输出。


</details>



<a name="geo-07-proof-2"></a>

<details>
<summary>完整计算：权重缩放关系与精确反例</summary>


对因果位置 $j\le t$，原尺度与单位能量 source 权重分别为

$$
L_{t,j}
=e^{p_t^\top G_\tau p_j-s_\tau^2},
\qquad
\bar L_{t,j}
=e^{\bar p_t^\top G_\tau\bar p_j-1}.
$$

由 $p_t=s_\tau\bar p_t$，

$$
L_{t,j}=(\bar L_{t,j})^{s_\tau^2}.
$$

输入缩放因此转化为权重的逐项幂。第一位置预测为零，第二位置给出

$$
r_2=y_2-L_{2,1}y_1,
\qquad
s_\tau\bar r_2=y_2-\bar L_{2,1}y_1,
$$

所以

$$
r_2-s_\tau\bar r_2=(\bar L_{2,1}-L_{2,1})y_1.
$$

只要权重不同且 $y_1\ne0$，两种残差便不同。

R02 的具体反例取 $d=1,\tau=1/2,Q=-1,p_1=(2,0)$。此时 $s_\tau=2$，

$$
p_2=(-2,2),\qquad
p_1^\top G_\tau p_2=-2,\qquad
y_1=-2,\quad y_2=0.
$$

于是

$$
L_{2,1}=e^{-6},\qquad \bar L_{2,1}=e^{-3/2},
$$

$$
r_2=2e^{-6},\qquad s_\tau\bar r_2=2e^{-3/2}.
$$

这给出了两条残差不同的精确例子；各自仍满足相应预算。实例入口为 [09｜实例与反例](../experiments/cases.md)。


</details>



<a name="geo-08"></a>

## GEO-08｜从几何预算连接到深度 T 的网络

对单位能量轨迹，exact prepared tokens、source-only 指数头和步长 $1$ 组成一层显式 CKD 更新。长度为 $T$ 的前缀重复这层规则 $T$ 次，得到

$$
v_T^{(T)}=v_T^*,\qquad
\lVert v_T^{(T)}-\bar x_{T+1}\rVert
=\lVert\bar r_T\rVert\longrightarrow0.
$$

共享几何给出有界自核，表示范数给出残差预算，下三角幂零性把固定点结论接到深度为 $T$ 的网络。完整双头构造见 [07｜Attention 实现与深度](07_realization.md)。


<a name="geo-08-proof-1"></a>

<details>
<summary>完整依赖证明：几何、预算、双头实现与幂零</summary>


Corollary 2 由以下四个环节连接起来。

1. **几何环节**：GEO-03 使单位能量轨迹的指数自核恒为 $e$。
2. **表示与预算环节**：GEO-06 提供精确 HS 表示；PRED-01/02 给出 $\bar r_T\to0$。
3. **实现环节**：[07｜Attention 实现与深度](07_realization.md) 的两个显式指数头，在 exact prepared tokens 下实现一次 source CKD 更新。其参数依赖 $d,\tau$，不需要把未知 Q 作为网络权重输入。
4. **深度环节**：长度 T 的 source-only 矩阵 L 为单位下三角；步长1时，$I-L$ 严格下三角，故 $(I-L)^T=0$，T 层精确到达该前缀的固定点。

正确的深度系统是

$$
Lv^*=(L-I)\widehat y,\qquad
v^{(\ell+1)}=v^{(\ell)}-
\big(Lv^{(\ell)}-(L-I)\widehat y\big).
$$

严格下三角右端 $(L-I)\widehat y$ 保证位置 $t$ 只使用已经观察到的标签。

在上述条件下，

$$
v_T^{(T)}=v_T^*,\qquad
\lVert v_T^{(T)}-\bar x_{T+1}\rVert
=\lVert\bar r_T\rVert\longrightarrow0.
$$

这条结论沿 $\ell=T$ 取极限：每个前缀长度 $T$ 使用 $T$ 层构造，由预测残差归零得到下一状态预测一致性。

分母匹配的 row-softmax 保留固定点，并产生另一条深度迭代；其收敛条件与读出定义见 [07｜Attention 实现与深度](07_realization.md)。


</details>


## 共享几何与完整 RKHS 恢复

共享几何也限定了轨迹所在的集合：

$$
C^\top G_\tau C=G_\tau
\quad\Longrightarrow\quad
\{p_t\}\subseteq
\{p:p^\top G_\tau p-s_\tau^2=0\}.
$$

对非零初态，这个二次多项式在原点的值为 $-s_\tau^2\ne0$。REC-06 的指数 RKHS 候选命题（对称 Fock 与坐标整理待审签）利用这一点，得到特征闭张成 $V$ 与一次分量 $H_1$ 的分离：

$$
V\cap H_1=\{0\}.
$$

这一空间论证适用于周期和非周期轨迹；在周期投影积的收敛条件下，它进一步给出精确恢复缺口。完整论证见 [06｜预测与算子恢复](06_recovery.md)。

因此，共享几何同时决定预测预算和完整 RKHS 的可观察空间。物理系数 $B_Q:\mathbb R^{2d}\to\mathbb R^d$ 的可辨识性，以及表示算子 $W_g:\mathcal H\to\mathbb R^d$ 的恢复，分别在相应空间中讨论。


<a name="page-detail-11"></a>

<details>
<summary>参数边界与适用对象</summary>


| 参数或对象 | 数学作用 |
|---|---|
| $\tau=0$ | $G_0=I$，$A_1=0,A_2=Q$；等距刻画和预算仍成立，奇偶子序列按 $x_{t+1}=Qx_{t-1}$ 解耦。 |
| $Q=I_d$ | $A_1=0$，$C$ 交换两块，仍属于共享族。 |
| $p_1=0$ | 原尺度轨迹与标签恒零，指数自核为 $1$；$s_\tau=0$，单位能量归一化无定义。 |
| $\lvert\tau\rvert=1$ | $G_\tau$ 退化；平方根的逆、范数等价和现有预算常数失去适用性。 |
| $\lvert\tau\rvert\to1$ | 度量条件数 $(1+\lvert\tau\rvert)/(1-\lvert\tau\rvert)$ 和表示范数常数增大；它们描述上界中的常数。 |
| 一个固定 $Q$ | 不变型空间可以多维；GEO-05 的一维结论以整个 $O(d)$ 为量词。 |
| 一般 AR(2) | companion 状态表示适用；本页共享度量的系数条件为 $A_1=\tau(Q-I_d),A_2=Q$。 |
| 点积指数核 | 一次特征块给出有限范数的线性目标表示。 |

在 $\tau=1,Q=-I_d$ 的边界，标量特征多项式为 $(\lambda+1)^2$，轨迹可出现带交替符号的线性增长。原稿 Corollary 2 采用 $0<|\tau|<1$；$\tau=0$ 是保留代数结构的退化边界。


</details>



<a name="page-detail-12"></a>

<details>
<summary>版本、证明来源与审签记录</summary>


GEO-01/02 是 companion 与块度量的基础代数；GEO-03 对应原稿 Theorem 3，本页保留四个块的完整证明。GEO-04/05 来自 R01 的 defect 与 G7；GEO-06/07 来自 R01/R02 的表示范数和尺度分析；GEO-08 的实现条件由 [07｜Attention 实现与深度](07_realization.md) 展开。以上已有解析文本与 AI 复核，人类最终审签和文献优先权仍按 [11｜结论版本与开放问题](../reference/versions-and-open-questions.md) 管理。

保留的版本修订包括：P6 的成比例判据采用 $\tau\ne0$；表示范数计算保留 $(1-\tau^2)Q+\tau^2I_d$ 的完整项；深度系统采用 $Lv^*=(L-I)\widehat y$。R01 中 $Lv^*=L\widehat y$ 的旧式留在档案供追溯。全页在实数域使用普通转置；复数版本另需共轭转置与酉矩阵。

- [固定 SHA 的原稿 Theorem 3 / Corollary 2](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)；[companion geometry 附录](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)。
- [R01 C｜共享几何](../provenance/modules/shared-geometry-r01.md)：分块、defect、G7、B1/B2 表示范数；[R02 C｜预算与尺度](../provenance/modules/prediction-budgets-r02.md)：尺度、预算及初始化；[R04 T1B｜周期缺口与 RKHS](../provenance/modules/rkhs-recovery-r04.md)：RKHS 空间结构；[R03 A｜证明修正与边界](../provenance/modules/proof-repairs-r03.md)：旧稿修订。
- [原稿及四轮全量材料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal)；[R04 权威回传包](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)。


</details>

---

← [04｜预测误差预算](04_prediction.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [06｜预测与算子恢复](06_recovery.md) →


---

## 原始证据：paper/sections/02_framework.tex

[固定版本原文](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/paper/sections/02_framework.tex)

```latex
\section{Problem and Causal Kernel Descent}

The initial states $x_0,x_1$ are observed. At position $t\ge1$, the input
pair is $p_t=(x_t,x_{t-1})$, the lifted state is $z_t=p_t$, and the target
is $y_t=x_{t+1}$. We use $p_t$ and $z_t$ to distinguish prediction in
$\R^d$ from prediction in $\R^{2d}$ followed by projection.

Let $K_2$ be a real positive-semidefinite kernel on $\R^{2d}$, with feature
map $\phi_2$ in a Hilbert space $\Hcal_2$. Write
\begin{equation}
 \phi_t=\phi_2(p_t),\qquad \kappa_t=K_2(p_t,p_t)>0,
 \qquad g(p)=W_g\phi_2(p).
 \label{eq:features}
\end{equation}
The residual theorem assumes that $W_g:\Hcal_2\to\R^d$ is
Hilbert--Schmidt. For finite-dimensional features, this is simply a matrix
with finite Frobenius norm.
Set
\begin{equation}
    K_2(p,q)=p^\trans q,
    \qquad
    K_{2,G}(p,q)=\exp(p^\trans Gq),
    \qquad G\succ0.
    \label{eq:pair-kernels}
\end{equation}

For source normalization, set
\begin{equation}
 L_{t,s}=\ind_{s\le t}\frac{K_2(p_t,p_s)}{\kappa_s},
 \qquad L_{t,t}=1.
 \label{eq:source}
\end{equation}

For a causal scalar matrix $A$ and step size $\eta>0$, direct CKD is
\begin{equation}
 v_t^{\ell+1}=v_t^\ell-\eta\sum_{s\le t}A_{t,s}
          (v_s^\ell-\ind_{s<t}y_s),\qquad v_t^\ell\in\R^d.
 \label{eq:direct}
\end{equation}
Lifted CKD uses the same weights and lifted targets:
\begin{equation}
 u_t^{\ell+1}=u_t^\ell-\eta\sum_{s\le t}A_{t,s}
          (u_s^\ell-\ind_{s<t}z_{s+1}),\qquad u_t^\ell\in\R^{2d}.
 \label{eq:lifted}
\end{equation}
Since all target terms have $s<t$, the updates are causal. If $A$ has
positive diagonal, the finite-prefix fixed point is unique and is
consistent across prefixes at common positions.

Let $\Pi_x:\R^{2d}\to\R^d$ select the first block.
\begin{theorem}[Exact direct--lifted equivalence]\label{thm:equivalence}
Run \eqref{eq:direct} and \eqref{eq:lifted} with the same scalar attention
matrix, step size, and depth. If $v_t^0=\Pi_xu_t^0$ at every position, then
\begin{equation}
 v_t^\ell=\Pi_xu_t^\ell\qquad\text{for every }t\text{ and }\ell\ge0.
 \label{eq:equivalence}
\end{equation}
\end{theorem}
\begin{proof}
Apply $\Pi_x$ to \eqref{eq:lifted} and use $\Pi_xz_{s+1}=y_s$.
The resulting recursion is \eqref{eq:direct}; induction gives the claim.
\end{proof}
A prepared token contains the current and previous pair, the shifted
observed target, a prediction slot, boundary flags, and the required
self-kernel features. For exponential kernels the latter are
$\ell_s=\log\kappa_s$. These are token-wise preprocessing features.

For $K_2(p,q)=\exp(p^\trans Gq)$, the source-normalized score is
\begin{equation}
 \widetilde h_{t,s}=p_t^\trans Gp_s-\ell_s,
 \qquad \widetilde h_{t,t}=0.
 \label{eq:score}
\end{equation}
One head supplies the weighted prediction values, and a second supplies
the shifted observed targets. Their signs implement the two terms in
\eqref{eq:direct}.

\begin{proposition}[Attention realization]\label{prop:attention}
On exact prepared tokens, two unnormalized exponential heads with
score~\eqref{eq:score} implement one CKD update with $A=L$.
With row-softmax, a zero-score, zero-value boundary source in the shifted
head matches the two normalizers and implements the row-normalized matrix
$\overline L_{t,s}=L_{t,s}/\sum_{r\le t}L_{t,r}$.
Projection of the value maps gives the direct construction from the lifted
one.
\end{proposition}

Both $L$ and $\overline L$ have the same fixed point, since positive row
scaling leaves a triangular fixed-point equation unchanged.
Appendix~\ref{app:attention} gives the query, key, and value features.
```


---

## 原始证据：paper/sections/03_main_results.tex

[固定版本原文](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/paper/sections/03_main_results.tex)

```latex
\section{Main Results}

\subsection{Source Normalization and Prediction Consistency}
\begin{lemma}[The fixed-point interpolation target]\label{lem:target}
Let $A_{t,s}=\ind_{s\le t}d_tK_2(p_t,p_s)c_s$, where $d_t,c_t>0$.
Set $r_t=y_t-v_t^*$ and $W_t=\sum_{s\le t}c_sr_s\phi_s^*$, with $W_0=0$.
Then
\begin{equation}
 \begin{split}
 v_t^*&=\frac{W_{t-1}\phi_t}{\kappa_tc_t},\qquad h_t=\kappa_tc_ty_t,\\
 W_t&=W_{t-1}+\frac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*.
 \end{split}
 \label{eq:scaled-target}
\end{equation}
\end{lemma}
\begin{proof}
The $t$th fixed-point equation, divided by $d_t$, reads
$\kappa_tc_tv_t^*=\sum_{s<t}K_2(p_t,p_s)c_sr_s=W_{t-1}\phi_t$.
Subtract from $\kappa_tc_ty_t$ and substitute in $W_t-W_{t-1}$.
\end{proof}
Unnormalized CKD has $c_t=1$ and fits $h_t=\kappa_ty_t$.
Source normalization has $c_t=1/\kappa_t$ and fits $h_t=y_t$.
When the self-kernel varies, these targets can have different realizability
properties even on a bounded orbit.

\begin{proposition}[A bounded AR(2) counterexample]\label{prop:counterexample}
Let $x_0=1$, $x_1=2$, and $x_{t+1}=-x_t-x_{t-1}$.
For the unnormalized linear kernel $A_{t,s}=\ind_{s\le t}p_t^\trans p_s$,
the depth iteration converges at every fixed prefix with $\eta=1/13$.
Its fixed-point residual satisfies
\begin{equation}
 4r_{3m+2}+10r_{3m+3}=18\quad(m\ge0),
 \qquad \lim_{t\to\infty}r_t=\frac97.
 \label{eq:counterexample}
\end{equation}
\end{proposition}

The three inputs are $(2,1)$, $(-3,2)$, and $(1,-3)$, with self-kernels
$5,13,10$. Their sum is zero, whereas the scaled targets $-15,13,20$ sum
to $18$. A linear function cannot interpolate those scaled targets.
The first identity in \eqref{eq:counterexample} already gives a residual
of magnitude at least $9/7$ in every three-position block.
Appendix~\ref{app:counterexample} proves the identity and the exact limit.

\begin{theorem}[Direct pair-kernel residual budget]\label{thm:budget}
Assume \eqref{eq:features} with $W_g$ Hilbert--Schmidt. The fixed point
of \eqref{eq:direct} with $A=L$ satisfies, for every $N$,
\begin{equation}
 \sum_{t=1}^N\frac{\|y_t-v_t^*\|^2}{\kappa_t}
 =\|W_g\|_{\HS}^2-\|W_g-W_N\|_{\HS}^2
 \le\|W_g\|_{\HS}^2,
 \label{eq:budget}
\end{equation}
where $W_N=\sum_{s\le N}(r_s/\kappa_s)\phi_s^*$.
If $\kappa_t\le\kappa_{\max}<\infty$, then
\begin{equation}
 \sum_{t\ge1}\|y_t-v_t^*\|^2\le
 \kappa_{\max}\|W_g\|_{\HS}^2,
 \qquad \|y_t-v_t^*\|\longrightarrow0.
 \label{eq:raw-budget}
\end{equation}
\end{theorem}
\begin{proof}
Lemma~\ref{lem:target} gives $v_t^*=W_{t-1}\phi_t$.
Set $E_t=W_g-W_t$, $\nu_t=\phi_t/\sqrt{\kappa_t}$, and
$P_t=I-\nu_t\nu_t^*$. Then $E_t=E_{t-1}P_t$ and
\[
 \|E_{t-1}\|_{\HS}^2-\|E_t\|_{\HS}^2
 =\|E_{t-1}\nu_t\|^2=\frac{\|r_t\|^2}{\kappa_t}.
\]
Summation proves \eqref{eq:budget}. The self-kernel bound gives
\eqref{eq:raw-budget}. In finite dimension these are ordinary Frobenius
norm identities.
\end{proof}

\begin{corollary}[Bounded linear recursions of finite order]\label{cor:porder}
Let $x_{t+1}=B\zeta_t=\sum_{j=1}^pA_jx_{t-j+1}$, where
$\zeta_t=(x_t,\ldots,x_{t-p+1})$ and $\sup_t\|\zeta_t\|\le R$.
For source-normalized CKD, the kernel $K(\zeta,\xi)=1+\zeta^\trans\xi$
gives
\begin{equation}
 \sum_{t\ge1}\|y_t-v_t^*\|^2
 \le (1+R^2)\sum_{j=1}^p\|A_j\|_F^2.
 \label{eq:porder}
\end{equation}
\end{corollary}
The affine feature $(1,\zeta)$ has representing matrix $(0,B)$ and
self-kernel at most $1+R^2$. Theorem~\ref{thm:budget} gives the bound.

\begin{proposition}[Fixed-context depth convergence]\label{prop:depth}
At prefix length $T$, let $A$ be lower triangular with positive diagonal.
If $\max_{t\le T}|1-\eta A_{t,t}|<1$, then the depth iteration converges
to its unique fixed point. For $A=L$, every $0<\eta<2$ suffices, and
at $\eta=1$ the iterate equals the fixed point after $n\ge T$ layers.
\end{proposition}
Indeed, the error is $(I-\eta A)^n$ times the initial error. For $A=L$
and $\eta=1$, the iteration matrix is strictly lower triangular and its
$T$th power is zero. Combining this observation with
Corollary~\ref{cor:porder} gives $\|v_T^{(T)}-x_{T+1}\|\to0$.
The row-normalized matrix has the same fixed point and positive diagonal
at most one; its depth convergence also holds for $0<\eta<2$.

\subsection{Companion Geometry and Shared Construction}
\label{sec:geometry}
\begin{theorem}[Companion isometries of $G_\tau$]\label{thm:geometry}
Fix $\tau\in(-1,1)$ and the matrices in \eqref{eq:companion-metric}.
Then
\begin{equation}
 C^\trans G_\tau C=G_\tau
 \quad\Longleftrightarrow\quad
 A_2\in\Ocal(d),\qquad A_1=\tau(A_2-I_d).
 \label{eq:geometry}
\end{equation}
\end{theorem}
The family has nonzero coefficients on both lags when $\tau\ne0$ and
$A_2\ne I_d$. For fixed $\tau$, the metric $G_\tau$ is independent of $A_2$.

For the counterexample, $A_1=A_2=-1$ and $\tau=1/2$, so
$p_t^\trans G_{1/2}p_t=7$. The Euclidean self-kernel varies and produces
the incompatible scaled targets in Proposition~\ref{prop:counterexample};
the invariant metric makes the scale constant.

\begin{corollary}[Fixed-$\tau$ causal realization]\label{cor:fixedtau}
Fix $d\ge1$ and $0<|\tau|<1$. For each $Q\in\Ocal(d)$ let
$A_2=Q$ and $A_1=\tau(Q-I_d)$. For a nonzero initial pair, normalize the
prompt by $s_\tau=(z_1^\trans G_\tau z_1)^{1/2}$ and write
$\bar x_t=x_t/s_\tau$.
There is a prepared-token attention construction whose parameters depend
on $(d,\tau)$, but not on $Q$, such that its exact-token, source-normalized
iterate with step size $\eta=1$ satisfies
\begin{equation}
 \lim_{T\to\infty}
 \|v_T^{(T)}-\bar x_{T+1}\|=0.
 \label{eq:limits}
\end{equation}
\end{corollary}
The normalized trajectory is $G_\tau$-unit, so the metric-exponential
self-kernel is the constant $e$. Its linear target has a finite-norm
representation (Appendix~\ref{app:geometry}). Theorem~\ref{thm:budget}
gives residual convergence, Proposition~\ref{prop:attention} realizes
the update, and Proposition~\ref{prop:depth} reaches the fixed point in
$T$ layers.
```


---

## 原始证据：paper/sections/appendix_core.tex

[固定版本原文](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/paper/sections/appendix_core.tex)

```latex
\section{Proofs and Experimental Details}

\subsection{Query, key, and value maps}\label{app:attention}
Write $G=R^\trans R$. The residual head has
\[
 q_t^-=(Rp_t,1),\quad k_s^-=(Rp_s,-\ell_s),\quad
 a_s^-=-\eta v_s^\ell.
\]
For the shifted-target head, use the same query, and for $s>1$ set
\[
 k_s^+=(Rp_{s-1},-\ell_{s-1}),\qquad a_s^+=\eta x_s.
\]
At $s=1$, the shifted value is zero and the key has score zero.
With unnormalized exponentials the two sums are
\[
 -\eta\sum_{s\le t}L_{t,s}v_s^\ell
 +\eta\sum_{s<t}L_{t,s}y_s,
\]
which gives \eqref{eq:direct} after adding the residual connection.
For softmax the denominators are respectively
$\sum_{s\le t}e^{\widetilde h_{t,s}}$ and
$1+\sum_{s<t}e^{\widetilde h_{t,s}}$.
They agree because $\widetilde h_{t,t}=0$.
Using $u_s^\ell$ and $z_s$ as values gives the lifted construction.

\subsection{The AR(2) counterexample}\label{app:counterexample}
One period has inputs $a=(2,1)$, $b=(-3,2)$, $c=(1,-3)$ and targets
$-3,1,2$. The inner products are
$\|a\|^2=5$, $\|b\|^2=13$, $\|c\|^2=10$,
$a^\trans b=-4$, $a^\trans c=-1$, $b^\trans c=-9$.
At fixed prefix length, the diagonal entries of the depth error matrix
$I-A/13$ are $8/13,0,3/13$, so its spectral radius is less than one.

Let $w$ be the online parameter before a period, with residuals
$\rho_i=r_{3m+i}$. Lemma~\ref{lem:target} gives
\[
\begin{aligned}
w^\trans a&=-15-5\rho_1,\\
w^\trans b&=13+4\rho_1-13\rho_2,\\
w^\trans c&=20+\rho_1+9\rho_2-10\rho_3.
\end{aligned}
\]
Since $a+b+c=0$, summation gives $4\rho_2+10\rho_3=18$.

For the exact limit, write each parameter step as
$w_i=P_iw_{i-1}+y_ip_i$, where
$P_i=I-p_ip_i^\trans/\kappa_i$.
The linear part of a full period is $P_3P_2P_1$, and
$\|P_3P_2P_1\|\le\|P_2P_1\|=4/\sqrt{65}<1$.
The period map is therefore an affine contraction. At its unique periodic
steady state, the net update is $\rho_1a+\rho_2b+\rho_3c=0$.
As the only relation among $a,b,c$ has equal coefficients,
$\rho_1=\rho_2=\rho_3=\rho$. Hence $14\rho=18$, proving the limit.

\subsection{Companion geometry}\label{app:geometry}
The eigenvalues of $G_\tau$ are $1+\tau$ and $1-\tau$, each repeated
$d$ times. Direct multiplication gives
\begin{equation}
 C^\trans G_\tau C=
 \begin{bmatrix}
 A_1^\trans A_1+\tau(A_1^\trans+A_1)+I_d & (A_1^\trans+\tau I_d)A_2\\
 A_2^\trans(A_1+\tau I_d) & A_2^\trans A_2
 \end{bmatrix}.
 \label{eq:block}
\end{equation}
Equality with $G_\tau$ first gives $A_2^\trans A_2=I_d$.
The off-diagonal equation then gives $A_1=\tau(A_2-I_d)$.
Conversely, substituting $A_2=Q$ and $A_1=\tau(Q-I_d)$ in
\eqref{eq:block} returns $G_\tau$.

Along the normalized orbit, $p_t^\trans G_\tau p_t=1$.
With $R=G_\tau^{1/2}$, the metric-exponential kernel has feature map
\[
 \phi_G(p)=\bigoplus_{m\ge0}\frac{(Rp)^{\otimes m}}{\sqrt{m!}}.
\]
Its degree-one block is $Rp$. The target matrix
$B_Q=[\tau(Q-I_d)\ Q]$ is represented on
that block by $B_QR^{-1}$, with finite Frobenius norm.
Thus Theorem~\ref{thm:budget} applies with $\kappa_t=e$.

\subsection{Experimental protocol}\label{app:experiments}
\paragraph{Core comparison.}
The scalar trajectory in Proposition~\ref{prop:counterexample} is
evaluated for $T=400$ prediction positions.
All online parameters start at zero.
For source-normalized linear CKD the update is
$v_t^*=W_{t-1}p_t$,
$W_t=W_{t-1}+r_tp_t^\trans/\|p_t\|^2$.
For unnormalized linear CKD it is
$v_t^*=W_{t-1}p_t/\|p_t\|^2$,
$W_t=W_{t-1}+r_tp_t^\trans$.
The metric control applies the latter rule to $Rp_t$ with
$R^\trans R=G_{1/2}$.
The target row is $[-1,-1]$. The residual-energy identity is checked
at each source-normalized update. The fixed-point equations are independently
checked by a triangular linear solve on the first 24 positions.
The $9/7$ steady cycle is also checked with rational arithmetic.

\paragraph{Implementation checks.}\label{app:implementation}
Table~\ref{tab:identities} reports the largest numerical discrepancies
for the shared-metric construction.
The first two columns verify the relative isometry defect
$\|C^\trans G_\tau C-G_\tau\|_F/\|G_\tau\|_F$ and the orbit energy
error $\max_{t\le200}|p_t^\trans G_\tau p_t-1|$.
The remaining columns check direct--lifted outputs, the two explicit
attention heads, and the source-normalized depth-$T$ iterate against its
triangular fixed point. These checks use both unnormalized exponential
and matched row-softmax heads where applicable.

\begin{table}[!htbp]
\centering\small
\caption{Maximum discrepancies over 16 prompts per $\tau$.
Construction checks use prefixes of length 12. The depth column uses
source-normalized exponential CKD at $\eta=1$.}
\label{tab:identities}
\setlength{\tabcolsep}{4pt}
\input{sections/geometry_rows}
\begin{tabular}{cccccc}
\toprule
$\tau$ & Isometry & Orbit energy & Direct/lifted & Two heads & Depth $T$\\
\midrule
\geometryrows
\bottomrule
\end{tabular}
\end{table}

We use $d=4$ and NumPy's default random generator with seed 20260919.
For each $\tau\in\{0.2,0.4,0.7\}$ in increasing order, 16 Gaussian $4\times4$ matrices
undergo QR factorization with positive diagonal correction, producing
orthogonal $Q$. Each Gaussian initial pair is scaled to unit
$G_\tau$ norm. The orbit energy is checked for 200 positions.
Construction checks use the first 12 positions, zero predictions,
eight layers, and $\eta=0.25$. Both exponential and row-softmax
heads use the source-corrected scores, with a matched boundary score of
zero. Direct and lifted updates use the same scalar matrix.
The depth-termination check instead uses unnormalized exponential heads,
$\eta=1$, and 12 layers, compared with a direct triangular solve.
All errors in the last three columns of Table~\ref{tab:identities} are
maximum absolute coordinate discrepancies.

The source package includes the verification script and all plotted data.
\FloatBarrier
```


---

## 原始证据：paper/sections/geometry_rows.tex

[固定版本原文](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/paper/sections/geometry_rows.tex)

```latex
\newcommand{\geometryrows}{%
0.2 & $4.0\times10^{-16}$ & $5.2\times10^{-14}$ & $0$ & $1.1\times10^{-16}$ & $2.0\times10^{-15}$ \\
0.4 & $5.1\times10^{-16}$ & $5.3\times10^{-14}$ & $0$ & $1.1\times10^{-16}$ & $9.4\times10^{-16}$ \\
0.7 & $5.5\times10^{-16}$ & $5.1\times10^{-14}$ & $0$ & $1.1\times10^{-16}$ & $9.4\times10^{-16}$ \\
}
```
