# 第七轮进展｜对数深度的 source 失败已覆盖所有指定初相

2026 年 12 月 10 日，北京时间。接续版本 `8a8da670d07115e15a94ae857badbd47ce64d41b`。五份稿件完成十份同版、非作者的数学复核，另有独立范围审计。**S-LOG-FIXED 已解决。冻结原题仍为 53/62，通过数不变。** 本轮完成一项原题内部的完整分支，另有四项范围扩展。

[五篇证明与十份复核](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/integration/accepted_results.json) · [原合同覆盖审计](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/integration/scope_audit.md) · [当前余项](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/integration/remaining.json) · [上轮报告](CKD_Research_Progress_2026-12-10_Run06.md)

## 1. 研究对象和决定性问题

固定一条真实的无噪二阶轨道及初态，
\[
 x_{t+1}=A_1x_t+A_2x_{t-1},\qquad z_t=(x_t,x_{t-1}),\qquad
 y_t=[A_1\ A_2]z_t.
\]
在原紧致有限频域上，算法使用固定的实际正定矩阵 \(G\)。它可以不保持轨道几何。长度 \(T\) 时可用 \(N=T-1\) 个标签，计算 \(L\) 层，记真实末槽预测误差为 \(r_T^{(L)}\)。两种方法都从零预测出发，使用单位增益。记
\[
 Q_{ts}=\mathbf 1_{s\le t}e^{z_t^\top Gz_s-z_s^\top Gz_s},\quad Z_t=\sum_{s\le t}Q_{ts}.
\]
source 使用 \(Q\)，matched row 逐行再除以 \(Z_t\)。前者对角为 1，固定前缀的严格下三角传播最终终止。**当输入和层数同时增长，固定前缀上的终止结论不足以判断末槽误差。** 后者每行质量为 1，仍须控制全部层的有序传播。

| 深度随长度的变化 | source，真实标签不恒零 | matched row |
|---|---|---|
| 任意固定 \(c>0\) 的 \(\max(1,\lfloor c\log T\rfloor)\) | 每个固定初相都有无界误差子序列，全域已判定 | 截断判据域内收敛，包含下述小除数增长条件 |
| \(L=\max(1,\lfloor cT^\beta\rfloor),\ 2/3<\beta<1\) | 每个固定初相都有无界误差子序列，无额外算术条件 | 有新的充分域，原全域仍开放 |
| 同上，\(0<\beta\le2/3\) | 连通闭包及通过周期和检验的分量上，同一例外集外均有无界误差子序列。保留旧结果 | 由下文的路径不等式判定一批新情形 |
| 线性深度或更深 | 沿用已有压力、临界、终止分类 | 扩大了所有联合路径均收敛的充分域 |

若物理标签恒零，两种方法均恒为零。不同初相、不同调度可以有各自的坏槽。上表针对既定系统的末槽，不能直接读成逐槽误差下界或首次达到容差的最少层数。

## 2. source 的三项新结果

用自然对数，取 \(\log0=-\infty\)。下述成功证明发散子序列的情形都达到相同的最高对数尺度
\[
 \boxed{\quad\limsup_{T\to\infty}
 \frac{\log\|r_T^{(L_T)}\|}{L_T\log(T/L_T)}=1.\quad}
\]
因此，无论事先给出多大的固定有限容差，往后仍有位置超过它。即使同一条轨道在另一些槽位预测很准，两种现象也可以并存。

### 2.1 解决对数调度下的例外初相

[完整证明](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/source/source_log_all_phases.md)适用于任何非降、趋于无穷且满足 \(L_T=O((\log T)^d)\) 的整数调度，其中 \(d\) 为固定正整数。它覆盖任意实际度量、任意算术性质和任意预先指定的初相，包括有限分量。

**关键困难是符号抵消。** 写 \(H=Q-I\) 后，真实残差为 \(\sum_{k=0}^L(-H)^ky\)。独立放大每一项会丢掉真实的符号关系。证明先利用频率秩有限，选出有尺度间隔的前缀，把极近共振放到辅助的精确陪集。在层数不变的一段真实槽位上取有限差分，消去低阶多项式，再用均匀平均压低非零频率。保留下来的最高阶项由真实标签与核算子的正谱矩给出严格下界。最后估计辅助频率与原始频率的全部路径误差，把下界送回原轨道。

### 2.2 指定初相的高幂次深度

[宽扇区与整数鞍点证明](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/powers/sector_saddle_v01.md)覆盖 \(2/3<\beta<1\)。上轮已发现真实入口函数可以有无穷多个正零点逼近零。本轮只在每一尺度选取合适的一小段参数，允许其余参数处有零点。

正参考函数取自 Gaussian 积分算子的首特征函数。将物理标记和正参考一起通过同一有序乘积，二者的极限比值在右半平面的任意严格内扇区有界全纯。对局部零点计数后，可选出好点并限制邻域中的相对波动。相邻真实前缀的鞍点在对数坐标中的步长至多 \(O(1/L)\)，小于积分主区宽度 \(O(1/\sqrt L)\)。由此能在真实整数调度上取回带符号的系数。

本证明需要在 \(1\) 与 \(\beta/[2(1-\beta)]\) 之间选出两个严格有序的指数。这解释了 \(2/3\) 来自哪里。等号还需新估计，目前缺少此处发生算法相变的证据。

### 2.3 所有次线性幂调度共用一个例外集

[例外集维数证明](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/phase/common_exception_v01.md)面向连续秩 \(r\ge1\)。在连通闭包上存在一个集合 \(E\)，满足
\[
 \dim_{\mathrm H} E\le r-1,\qquad
 \forall v\notin E,\ \forall c>0,\ \forall\,0<\beta<1,
 \quad\limsup\frac{\log\|r_T^{(L_T)}(v)\|}{L_T\log(T/L_T)}=1 .
\]
多分量闭包上，逐分量要求正文式 (1) 的加权周期和不恒为零。同一个例外集合先于调度选定。以往的一般算术结论先固定一条调度，再得到几乎处处结论。新的顺序允许研究者先固定初相，再自由挑选任意幂指数和常数。

证明用一列 \(x_n=e^{-n}\) 检查入口。若某相位在一切充分晚的尺度上都极端小，它才进入候选例外集。对这些紧集构造球质量受控的概率，平滑后沿直线切片。在一条切片上，若所有受测点都如此小，零点计数与对数势上界会互相矛盾。由此得到维数界。**一维时，零维集合仍可含有点。** 对给定初相的无条件结论须采用已覆盖的全相位定理。

## 3. matched row 的新收敛域

[截断 Fourier 误差与有序传播](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/joint/truncated_discrepancy_v01.md)中，\(D(k)\) 是实际轨道上长度不超过 \(k\) 的非平凡角色对应的 \(|1-\chi(\omega)|^{-1}\) 的最大值，至少取 1。精确共振已合并。\(b>0\) 是 Haar 行分母倒数的可用 Fourier 指数宽度，\(c_0>0\) 取已审外段估计的固定指数。对 \(0<\sigma<b\) 定义
\[
 E_\sigma(T)=\sup_{k\ge1} e^{-\sigma k}\min(1,D(k)/T),\qquad
 V=\min(L,T^{1-c_0}).
\]
若存在固定 \(0<\rho<1,\ \varepsilon>0\) 使
\[
 E_\sigma(T)^\rho V^{1/2+\varepsilon}\min(V,\sqrt T)\longrightarrow0,
\]
则任意满足该条件的联合序列上真实末槽误差趋零。证明只移动原系数积分的中段到虚轴，保留原槽位顺序。该轴上伴随向量增量的平方和可以精确抵消，有限前缀的几何和再按实际长度截断。

| 可直接使用的条件 | 新保证 |
|---|---|
| \(\gamma=\limsup k^{-1}\log D(k)<b/(1-c_0/2)\) | 任意 \(T,L\to\infty\) 联合收敛，包括此前严格门槛 \(\gamma=b\) |
| \(\log\log(e+D(k))=o(k)\) | 每个固定正对数斜率收敛，包括全部有限 \(\gamma\) 和部分 \(\gamma=\infty\) 的情形 |
| 有限 \(\gamma\)，令 \(a=\min(1,b/\gamma)\)，\(\gamma=0\) 时 \(a=1\)，\(x=\min(\beta,1-c_0)\) | 若 \(x/2+\min(x,1/2)<a\)，相应正幂路径收敛 |

上述均为充分条件。未覆盖域的真伪仍须独立判断。BP.2 的定量改进落在真实有序传播的中段，其余项使用已有联合趋零结论。

## 4. A-L2.3 的固定半径族

[本原整数向量与阶乘壳层](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/arithmetic/primitive_shell_v01.md)处理 \(\sigma>2\)。在原物理几何可实现频率的内部，要求存在一对频率满足
\[
 \inf_{h\in\mathbb Z^2\setminus\{0\}}\|h\|_\infty^\sigma
       \|h\cdot\alpha\|_{\mathbb R/\mathbb Z}>\kappa.
\]
对这样的冻结参数组，即使半径只能取一个固定值，每个充分大的整数标签数 \(N\) 都有
\[
 \sup_{\mathfrak F_2,\,V>0}\frac{D_N^2}{V^2}
 \asymp_{\mathcal P}\frac{M_N^{2\sigma}}{N},\qquad
 M_N=\frac{\log N}{\log\log N}.
\]
这里 \(D_N\) 是可见算子的 Hilbert–Schmidt 误差，\(V\) 是可见目标范数，和上一节的记号分开使用。未归一化平方误差的族上确界同阶。见证系统可以随 \(N\) 改变。证明在固定总阶数内调整两个整数坐标，选取本原向量，再在满足指定近共振的圆上保留其他全部算术约束。固定根式 \((\sqrt2-1,2-\sqrt3)\) 的逐轨道端点和低谷仍须单独研究。

## 5. 原合同余项与复查

| 原题 | 本轮后的首要缺口 |
|---|---|
| A-L2.3 | 固定根式端点常数正负、准确低谷、未覆盖的边界族与其余 \(\sigma=2\) 族 |
| BP.2 | 真实有序差在剩余增长域的定量控制及紧性所需的物理下界 |
| B3.3-paths | source 在 \(0<\beta\le2/3\) 仍未覆盖的指定初相和分量，以及其余 matched row 路径 |
| B3.3-universal | 任意算术、一般实际度量下 matched row 的统一末槽尾，或同一合法固定系统的反例 |
| B3.4、B3.6 | 剩余同系统、同容差下首达、全尾、上下界的必要与充分配对 |
| I0.1–I0.3 | 七卷最终审查、最终版本同步、运行与交付归档 |

[原始 62 题账本](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/CLOSURE_LEDGER.json)保持不动。稿件中的提交待审字样是冻结时状态，接受范围取[双审索引](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/integration/accepted_results.json)。复算入口见[检查点七](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/README.md)。有限代数脚本核对 270 个边界例、35 个滤波例和 4 条近共振等式。无限路径的结论来自解析证明。
