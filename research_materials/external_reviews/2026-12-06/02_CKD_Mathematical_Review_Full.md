# 二阶 CKD 理论与收敛研究：Gemini 四十页报告的逐项数学审查与下一阶段方案

全文导出说明：本文件由原始 Deep Research 导出 JSON 的完整正文生成，仅将内部引用标记转换为编号及来源链接，并在文末附原引用元数据对应的来源目录。报告原有观点、文字、公式与表格均予保留。

## 总体结论

这份 Gemini 报告有价值，而且比前几轮建议更接近我们真正的核心问题：它终于把 **L1 自然预测、L2 可见恢复、L3 指定完整算子恢复、L4 同一完整目标恢复率，以及固定前缀计算收敛**放在了中心位置，而不是继续把普通 Transformer 机制研究扩张成主线。它对“静态信息是否存在”和“单遍 CKD 是否能把信息学出来”的区分尤其重要，也正确地把 Kaczmarz、Fock 空间、遍历动力系统、非正规数值分析等工具接到了不同问题上。[[1]](https://chatgpt.com/library?file_id=libfile_f876457093348191afdb2d44a45203c6&account_id=personal)

但是，**这四十页不能直接当作已经完成的数学结果**。它最主要的问题不是方向错，而是把多项很有希望的“证明路线”提前写成了“主定理已经基本成立”，尤其是三处：阻尼/发散轨道的“动态三分律”说得太绝对；无限壳的所谓“精确临界密度”没有处理临界等号和方向覆盖问题；Clark–Hardy 的 \(\widetilde O(1/N)\) 恢复率与 Haar–Bessel 的 \(O(\log(1/\varepsilon))\) 深度，目前都还存在关键桥梁没有证明。报告第 1 页直接把这些称为三大结构性边界和“核心突破”，第 21–33 页又以完整主命题的形式写出，这个定级过早。[[1]](https://chatgpt.com/library?file_id=libfile_f876457093348191afdb2d44a45203c6&account_id=personal)

我会把 Gemini 的内容分成四档：

| 审查档位 | 我目前的判断 | 代表内容 |
|---|---|---|
| **可以正式吸收** | 证明主体可靠，补齐记号即可进入理论稿 | Q01 对象规范；固定前缀基本定理；C2 的全域 raw 不可实现；C1 的**特定阻尼例子**；有限壳的静态障碍；守恒平稳指数核的已有 L2 收敛 |
| **方向正确，但必须加条件** | 核心想法可用，Gemini 的量词太强 | C1 的有限路径变差推广；独立重启的 L3；C3 的有限壳 Bessel 公式；Haar–Bessel 固定 \(L\) 渐近 |
| **目前属于未证研究命题** | 不能写成定理，但值得重点攻 | 非周期守恒指数核 \(\widetilde O(1/N)\) 逐目标率；无限壳精确临界密度；多壳重启真正 L4；matched-row 联合 \(T,L,\varepsilon\) 深度定理；统一 Kreiss 精度界 |
| **按当前表述不成立或明显言过其实** | 必须改写 | “全部 Schur 稳定轨道必然 L2 失败且静态缺口为零”；“所有发散 Riesz 尾都使指定物理目标失败”；“\(\rho_c=1/(2\pi)\) 已是含临界点的精确相变”；“已经实质性超越 Sander–Peyré 猜想”；“Lin–Zhou 直接给无限维 Fock L4” |

这与我们已有仓库的基线是相容的。固定提交里真正已经站住的内容包括：source 在线误差是正交投影积；REC-07 给出静态缺口取等条件；共同尺度线性族有逐轨几何恢复率；R1 明确展示 L1 与 L2/L3 可以分离；守恒指数特征已有 HS 可见收敛到 \(W_g\Pi_S\) 的结果。[[2]](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory_work/2026-11-30/05_operator_recovery.md) 固定前缀部分也已经严格区分了计算层数 \(L\)、历史长度 \(T\) 与在线更新，并给出 source 和 matched-row 的同固定点、有限层误差与固定点偏差分解。[[3]](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory_work/2026-11-30/04_depth_and_length.md)

因此，**Gemini 最有用的作用是给出了几条值得攻的路线；我们现在要做的不是照着它的“三大突破”写稿，而是把这些路线逐条降级为待证命题，再把能真正闭合的部分一个个证完。**

## Gemini 四十页内容的逐页登记

下面先完成你要求的“先把那边到底说了什么完整登记下来”。页码按照上传的四十页文档。[[1]](https://chatgpt.com/library?file_id=libfile_f876457093348191afdb2d44a45203c6&account_id=personal)

| 页码 | Gemini 的实质内容 | 独立初判 |
|---:|---|---|
| 1 | 总结现有基线；提出阻尼/守恒/发散“三分律”；提出 Clark–Hardy 近 \(1/N\) 率；提出 matched-row 对数深度；称 C1–C3 全部成立并可大幅强化 | **混合**：基线可靠；三个“大突破”均尚未完成证明 |
| 2 | 固定物理矩阵 \(B\)、指定核算子 \(W_g\)、可见延拓 \(W_g\Pi_S\)、raw 目标 \(W_h\) 等对象 | **正确且必要** |
| 3 | 固定前缀解、资源计数器 \(N,T,M,L,p\)；开始 L1 成熟度评估 | **正确；成熟度百分比只是主观管理指标** |
| 4 | L2/L3 当前成果与缺口；声称 C1 可覆盖所有 Schur 稳定系统 | **L2/L3 框架对；“全部 Schur 稳定必失败”需条件** |
| 5 | L3/L4、固定前缀收敛现状 | **大体准确** |
| 6 | 联合深度、数值稳定性、噪声成熟度 | **问题拆分正确；部分未来定理尚未证** |
| 7 | Q01、Q02 | **Q01 可封箱；Q02 有用但“四域完整分类”过强** |
| 8 | Q03、Q04、Q05 | **均是核心问题；Q04/Q05 需重写量词** |
| 9 | Q05、Q06、Q07 | **Q06 基线可整理；Q07 是核心但未证** |
| 10 | Q07、Q08、Q09 | **Q08 可以先完成；Q09 值得攻但不应声称已超越既有猜想** |
| 11 | Q10、Q11 | **数值稳定性方向对；噪声中部分条件错配** |
| 12 | Q11、Q12 | **M1/M2/M3 的资源分账很有用** |
| 13 | C1 特定阻尼例子逐步核验 | **这个特定例子的核心下界基本可靠** |
| 14 | 将 C1 推广为有限平方路径变差障碍，并给高精度相对 L1 数值 | **推广需非零可见残差；相对 L1 极限未证** |
| 15 | C1 图；称有“绝热相变”；开始 C2 | **图只能作探索；“相变”未成定理** |
| 16 | C2 四域分类；有限壳插值；聚点/回归方向解析刚性；开始 C3 Bessel Gram | **有限点/有限壳正确；多变量聚点部分不够严谨** |
| 17 | C3 精确有限壳缺口；Bessel 零点无限壳；\(\rho_c=1/(2\pi)\) 精确阈值 | **有限壳值得正式证明；无限壳临界等号未证** |
| 18 | Kaczmarz / alternating projection 文献映射 | **有用；不能从一般慢收敛结果直接推出指定物理目标慢** |
| 19 | Clark/model-space、Fock 零点、遍历理论文献映射 | **工具选择有价值，适用条件需严查** |
| 20 | Kreiss、随机 Kaczmarz、EIV 文献映射 | **方向对；Lin–Zhou 不能直接用于无限维 Fock L4** |
| 21 | 主命题 1：非周期守恒指数核近 \(1/N\) 可见恢复率 | **未证主命题** |
| 22 | 引理 1.1 Clark 谱同构、残差尾；引理 1.2 截断 | **第一步有真实文献基础；等距到 CKD 指定目标的精确识别仍需补桥** |
| 23 | 引理 1.2/1.3：\(H^\infty\) 控制、Montgomery–Vaughan 窗口收缩 | **关键技术缺口集中在这里** |
| 24 | 最优截断平衡；黄金旋转/Liouville 数值图 | **平衡思路可用；图源是 unknown_url，不能作证据** |
| 25 | 主命题 1 的多维扩展；主命题 2 “三分律” | **多维扩展未证；三分律需要明显收窄** |
| 26 | 主命题 2：阻尼、守恒、发散；有限/无限壳；独立重启 L3 | **三部分可信度差异很大，不能捆成一个已证定理** |
| 27 | 发散 Riesz、Carlson/Jensen、独立重启协方差与 Lin–Zhou | **Riesz 与 Lin–Zhou 两处推论过强** |
| 28 | Bessel 缺口、C1 重放、M2 重启数值图 | **图源不可复现，只作探索** |
| 29 | 多壳 L4、混合模态；主命题 3 开始 | **多壳 L4 尚空白；混合模态未证** |
| 30 | 主命题 3：matched-row Haar–Bessel 深度界 | **核心想法好，完整非渐近定理未证** |
| 31 | Kreiss 精度；引理 3.1–3.3 | **3.1 最扎实；3.2 可证明固定型遍历误差；3.3 给出的联合余项仍需推导** |
| 32 | 深度/稳定性数值图 | **unknown_url，不可当作证明或复现证据** |
| 33 | Kreiss 剩余问题；失败机制；M1/M2/M3 | **问题定位准确** |
| 34 | M1 重放、M2 多壳重启、M3 算法/结构修改 | **非常有用的资源分账，需把各自定理范围缩严** |
| 35 | BCLS 修复；七级优先级 | **BCLS 是次线；前三个主命题排序过于激进** |
| 36 | 四阶段攻关计划 | **结构很好，但第二、三阶段验收标准不能预设未证定理成立** |
| 37 | 最终验收：目标、L1、L2、L3 | **框架值得采用；部分“必须证明”项当前表述过强** |
| 38 | L4、有限计算、噪声、可核验性验收 | **总体正确；L4 应严格区分可见率与完整率** |
| 39 | 参考文献 1–22 | **有一些非一手或弱来源；核心引用应换成原论文/正式出版物** |
| 40 | 参考文献 23–39 | **同上；unknown_url 图不能成为研究证据链的一部分** |

这个逐页索引给出一个很清楚的结论：**第 1–20 页是“问题重构和工具选择”，整体价值高；第 21–33 页开始把研究路线写成近乎完成的定理，过度乐观主要发生在那里；第 33–38 页的研究管理框架反而值得保留。**

## Q01–Q12 的逐项审查

Gemini 第 7–12 页把我们之前的问题书重新组织成 Q01–Q12。[[1]](https://chatgpt.com/library?file_id=libfile_f876457093348191afdb2d44a45203c6&account_id=personal) 我逐项给出现在应采用的版本。

| 问题 | Gemini 意见 | 独立结论 | 应采用的修正 |
|---|---|---|---|
| **Q01 对象与规范** | 统一 \(B,W_g,W_g\Pi_S,W_h\)，区分 \(N,T,M,L,p\) | **正确，立即采用** | 这是所有后续定理的前置定义，不再反复改变 |
| **Q02 source/raw/row 可实现性** | 建“四域完整分类” | **部分正确** | 全域 raw 不可实现、有限点/有限壳可实现可正式证明；一般多维聚点轨道不能仅凭“有聚点”判不可实现 |
| **Q03 L1 强度** | 绝对 L1 与相对 L1 分离 | **问题正确，Gemini 的相对极限未证** | 先证明绝对预算；相对误差必须单独给额外条件，不能由 L2 残差非零直接推出 |
| **Q04 单遍 CKD 何时有效** | 构造阻尼/守恒/发散三分律 | **核心问题，但三分律过强** | 先做三个**充分条件/反例族**，不要宣称对所有谱半径情形的完备分类 |
| **Q05 静态 L3 缺口何时为零** | Bessel 有限壳 + 无限壳密度 | **核心问题** | 先完成有限壳；无限壳先给严格的正/零缺口充分条件，临界点暂不叫“精确阈值” |
| **Q06 线性恢复率锐性** | 紧参数集一致率、Krylov 奇异值 | **基本正确，优先级较低** | 线性族已经是良好基线，整理成完整正定理即可 |
| **Q07 非周期守恒指数核速率** | Clark–Hardy + MV 得近 \(1/N\) | **最值得攻，但当前未证** | 先做单频 \(r=1\)；成功后再做多频 |
| **Q08 固定前缀求解** | 统一基础定理 | **几乎可立即完成** | 先封箱；不等 Q07 |
| **Q09 合法轨迹深度** | Haar–Bessel 得 \(L=O(\log1/\varepsilon)\) | **方向好，完整定理未证** | 先证明固定 \(L\)、\(T\to\infty\) 的模式极限，再做联合 \(L(T,\varepsilon)\) |
| **Q10 数值稳定性** | Kreiss + bit complexity | **条件性正确** | Kreiss 常数上界未证前，只能写“若 \(\mathcal K(M_T)\) 满足……则……” |
| **Q11 噪声** | 固定增益、BCLS 截断 | **部分有用但次于确定性主线** | 指数核 \(\kappa=e^{\|w\|^2}\ge1\)，不能把“小自核发散”当主问题；BCLS 明确为离线对照 |
| **Q12 最小修改** | M1/M2/M3 资源分账 | **非常有用** | 保留，尤其要明确“重放”“新增重启数据”“改算法/先验”是三种不同资源 |

Q08 是最容易真正“完全解决”的。仓库现有固定前缀式为

\[
V^{(\ell+1)}
=(I-\eta A)V^{(\ell)}+\eta A_<Y,
\qquad
AV^\star=A_<Y .
\]

当 \(A\) 为正对角下三角矩阵时，迭代对任意初值收敛到唯一固定点当且仅当

\[
\max_t |1-\eta A_{tt}|<1.
\]

对实正对角就是

\[
0<\eta<\frac{2}{\max_t A_{tt}}.
\]

source 归一化、\(\eta=1\)、\(A_{tt}=1\) 时，\(I-A\) 严格下三角，所以是幂零矩阵，固定前缀在有限步内精确到达固定点；但中间层仍可能出现很大的非正规瞬态。这个结构已经在现有固定提交中明确出现。[[3]](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory_work/2026-11-30/04_depth_and_length.md)[[4]](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory_work/2026-11-30/01_definitions_and_baseline.md) **这一块不应该继续作为“开放大问题”，应尽快整理成统一基础定理。**

## C1–C3 与三大主命题的独立数学核验

### C1：特定阻尼例子是好的，但 Gemini 的“所有 Schur 稳定轨道”表述过强

原候选 C1 考虑

\[
x_{t+1}=-a^2x_{t-1},\qquad 0<a<1,
\]

使用标准指数核。特定例子的核心构造是可信的：归一化指数特征满足

\[
\langle \nu(w),\nu(v)\rangle
=
\exp\!\left(-\frac{\|w-v\|^2}{2}\right),
\]

而 source CKD 的误差递推是

\[
E_t=E_{t-1}P_t,\qquad
P_t=I-\nu_t\nu_t^\ast .
\]

这正是无限维 Kaczmarz 的正交投影形式；Kwapień–Mycielski 也给出了相邻投影的乘积下界，其必要条件正是相邻内积乘积必须趋零。[[5]](https://www.impan.pl/shop/en/publication/transaction/download/product/90510?download.pdf=#page=1) 原 C1 的具体阻尼轨道利用 \(\sum_t\|w_t-w_{t-1}\|^2<\infty\)，于是相邻特征始终过度平行，得到严格正的残余下界，这一机制是成立的。原候选文档本身也明确使用了这个投影结构。[[6]](https://chatgpt.com/library?file_id=libfile_0f7c74916b088191a1b875ec0bb005bf&account_id=personal)

Gemini 真正过度推广的地方，是把它写成：

> 任何有限路径变差轨道、尤其所有 Schur 稳定系统，都必然 L2 失败。

正确版本应当加入一个**非零可见残差**条件。更精确地，取某输出行并令

\[
h_t=\Pi_S E_t^\ast e_j .
\]

若 \(h_1\neq0\)，则对于 \(t\ge2\)，因为 \(h_{t-1}\perp\nu_{t-1}\)，可以得到

\[
\|h_t\|
\ge
|\langle\nu_t,\nu_{t-1}\rangle|\,\|h_{t-1}\|,
\]

从而

\[
\boxed{
\|h_N\|
\ge
\|h_1\|
\exp\!\left(
-\frac12\sum_{t=2}^N
\|w_t-w_{t-1}\|^2
\right).
}
\]

因此，如果

\[
\sum_{t=2}^\infty\|w_t-w_{t-1}\|^2<\infty
\]

且 \(h_1\neq0\)，那么可见误差有严格正下界。这里 \(r_2\neq0\) 是保证 \(h_1\neq0\) 的一个方便充分条件，但不是必要条件。

所以应该把 Gemini 的“普遍阻塞定理”改成：

> **有限平方路径变差 + 某一输出行在首次投影后仍有非零可见误差 \(\Rightarrow\) 单遍 source CKD 不可能完成 L2 可见恢复。**

Schur 稳定线性轨道确实通常具有有限平方路径变差，但如果目标在第一次投影后已经在可见空间上完全学对，就不能说“必然失败”。而且“Schur 稳定”也绝不自动推出静态缺口为零：如果轨迹最后只沿一个特征方向塌缩，其他物理方向可能从未被观测。**C1 特定例子的“静态零缺口”来自它特殊的交替方向结构，不是所有 Schur 稳定系统共有的性质。**

Gemini 第 14–15 页还进一步声称相对 L1 会停在显式正平台，并据数值图称 \(a\uparrow1\) 存在“绝热相变”。[[1]](https://chatgpt.com/library?file_id=libfile_f876457093348191afdb2d44a45203c6&account_id=personal) 这目前只能算**未证**。L2 误差算子不趋零，不自动意味着

\[
\frac{\|r_t\|}{\|y_t\|}
\not\to0.
\]

要得到这个结论，至少需要控制 \(E_t\) 在轨道主导一次方向上的强极限，并证明常数分量或更高阶分量不会在归一化后抵消。某个非零算子残差可能恰好落在自然轨道最终不再激发的方向。因此，图上的 68.09%、49.14%、13.34% 可以作为反例探索，但不能称为一般定理，更不能单凭数值曲线称“相变”。报告中的这些图又引用了 `unknown_url`，没有独立可复现来源。[[1]](https://chatgpt.com/library?file_id=libfile_f876457093348191afdb2d44a45203c6&account_id=personal)

**审查结论：C1 原特例 = 可用；有限路径变差强化 = 加条件后可成为很好的主引理；“所有 Schur 稳定/相对 L1 相变” = 当前表述过强。**

### C2：全域 raw 不可实现是扎实结果，“四域完整分类”则没有闭合

原 C2 的一维核心反例非常干净：

\[
K(u,v)=e^{uv},
\qquad g(u)=u,
\]

raw 有效目标变成

\[
h(u)=u e^{u^2}.
\]

在标准指数 Fock 空间中，一个函数的再生核增长最多为

\[
|f(u)|\le\|f\|_{\mathcal H}e^{u^2/2},
\]

而 \(u e^{u^2}\) 超出这个增长级别；也可以直接检查其 Fock 系数平方和发散。因此“raw 目标在全域上可能根本不属于原 RKHS”是可靠结果。[[6]](https://chatgpt.com/library?file_id=libfile_0f7c74916b088191a1b875ec0bb005bf&account_id=personal)

Gemini 把它扩成四域分类，其中两部分确实好：

- 有限相异点：严格正定 Gram 矩阵允许有限范数插值；
- 有限多个完整同心球壳：可以取多项式 \(P\)，满足
  \[
  P(r_j^2)=e^{r_j^2},
  \]
  从而
  \[
  F(w)=P(\|w\|^2)BR^{-1}w
  \]
  是有限阶 Fock 多项式，在这些壳上精确实现 raw 目标。

问题出在第 16 页所谓“有聚点的有界变幅轨道/回归方向阻尼轨道都不可实现”。[[1]](https://chatgpt.com/library?file_id=libfile_f876457093348191afdb2d44a45203c6&account_id=personal) **多变量解析函数有一串聚点，并不像一变量那样自动唯一。** 在 \(\mathbb C^n\) 中，非零全纯函数完全可以在有聚点的高维解析子流形上恒为零。因此必须增加真正的唯一性条件，例如：

- 无穷多个观测点位于同一条复化直线上并在有限点聚积；
- 或观测集合包含非空开集；
- 或方向集足够丰富，使每个齐次多项式分量都被迫为零。

所谓“归一化方向都属于自身积累方向集”仍然不够，必须逐阶控制齐次多项式在方向集上的消失。

因此 C2 应当改成一个**三段式**而不是“完整四域定理”：

\[
\text{有限点/有限壳可实现}
\quad+\quad
\text{全域不可实现}
\quad+\quad
\text{特定唯一集上的不可实现}.
\]

一般有界轨道的完整分类仍开放。

### C3：有限壳 Bessel 结构值得做成正式定理；无限壳的“精确临界密度”尚未成立

Gemini 第 16–17 页给出完整球面观测下的 \(l=1\) 径向偶极子 Gram 矩阵

\[
G_{ij}
=
\Gamma\!\left(\frac n2+1\right)
\left(\frac{r_ir_j}{2}\right)^{-n/2}
I_{n/2}(r_ir_j),
\]

并据此写出一次物理块在 \(m\) 个完整球壳可见空间中的缺口。[[1]](https://chatgpt.com/library?file_id=libfile_f876457093348191afdb2d44a45203c6&account_id=personal) 这一形式与球面指数积分和 modified Bessel Fourier–Gegenbauer 分解是相符的，我认为**值得作为近期可闭合定理认真证明**。

但需要把适用对象写得很窄：

> 观测必须包含每个半径上的**完整球面闭张成**，或者至少其 \(l=1\) 等变分量与完整球面一致。

“方向满秩”只说明一次线性方向被张成，并不等同于完整球面的 Fock 可见空间，所以不能把“完整球面”和“一些方向足够满秩”混用。

对于有限 \(m\) 个半径，存在径向多项式

\[
q(\|w\|^2)=\prod_{j=1}^m(\|w\|^2-r_j^2)
\]

在所有观测球面上为零，这确实给出静态盲区；有限壳不能完全恢复无结构指数 Fock 目标，这个方向是牢靠的。

真正需要降级的是第 17、26 页的所谓

\[
\rho_c=\frac1{2\pi}
\]

“精确临界密度”。Gemini 的思路是：

- 当 \(\rho<1/(2\pi)\) 时，用 sinc 型径向整函数构造非零零化函数；
- 当 \(\rho>1/(2\pi)\) 时，用 Carlson 唯一性定理排除非零零化函数。

这可以支持**两个严格的不等式区域**，但 Carlson 的经典条件是 exponential type **严格小于** \(\pi\)，并不自动决定临界等号。[[7]](https://projecteuclid.org/journals/rocky-mountain-journal-of-mathematics/volume-33/issue-3/Entire-Functions-of-Exponential-Type-and-Uniqueness-Conditions-on-Their/10.1216/rmjm/1181069948.pdf#page=1) 而现代 Bargmann–Fock 零集理论也明确指出，**临界密度处仅靠径向计数甚至有限角矩信息，并不足以决定精确零集性质**。[[8]](https://arxiv.org/abs/2609.37704)

因此现在应写成：

\[
\rho<\frac1{2\pi}
\quad\Rightarrow\quad
\text{存在正静态缺口的构造},
\]

\[
\rho>\frac1{2\pi}
\quad\Rightarrow\quad
\text{在已验证 Carlson 假设下可得唯一性},
\]

而

\[
\rho=\frac1{2\pi}
\]

**保持开放**，除非我们另外完成临界情形证明。

这不是小措辞问题。Gemini 把“严格两侧的充分条件”写成“精确相变阈值”，会让整个 L3 定理被一个临界端点拖垮。

### 主命题一：Clark–Hardy 的逐目标率很有潜力，但现在远没有证明到 \(\widetilde O(1/N)\)

Gemini 第 21–25 页的核心直觉是对的：

- 守恒无理旋转产生平稳单位特征序列；
- 谱测度是 Bessel 加权的纯点奇异测度；
- Kwapień–Mycielski 的平稳序列定理说明：线性稠密的平稳单位序列，当谱测度为纯奇异时是 effective，因此已有定性的 L2 可见收敛。[[5]](https://www.impan.pl/shop/en/publication/transaction/download/product/90510?download.pdf=#page=1)
- 一般无限维空间不能期待对所有目标统一的几何率，所以应该利用物理目标只占低频模态这一特殊性，寻找逐目标 rate。

这是 Q07 最正确的研究逻辑。

Gemini 过头的是从这些事实直接跳到了

\[
\|E_N\Pi_S\|_{\mathrm{HS}}^2
\lesssim
\frac{\mathrm{polylog}(N)}{N}.
\]

当前证明链里至少有四个实质缺口。

第一，Clark/Herr–Weber 型表示确实把奇异测度上的 Kaczmarz/Fourier 重构与 Hardy/model space 联系起来，但**必须完整证明我们这个指定物理目标的 CKD 可见误差，恰好等于报告里那个解析函数的 Taylor 尾能量**。Herr–Weber 等结果支持这种联系，但不自动给出 Gemini 第 22 页写出的全部精确等式。

第二，截断谱测度 \(\mu\to\mu_K\) 会改变整个 Kaczmarz 对偶序列。Gemini 第 22–23 页的“Clark 精确等距截断扰动”需要在两个不同 model space / 两个不同 Clark 变换之间做严谨比较，不能仅靠“尾部上目标为零”就默认整个误差算子只发生小扰动。

第三，Montgomery–Vaughan 给有限频率指数和的 frame-type 下界是合理工具，但把它转成 REC-10 的**顺序单遍 Kaczmarz 窗口收缩率**时，会引入最小谱质量 \(p_{\min}(K)\)、频率最小间隔 \(\delta_K\)、窗口长度 \(L_K\) 和三角逆常数。Gemini 的最终 rate 对这些 \(K\)-依赖压得过快。

第四，多频 \(r>1\) 情况比单频复杂很多：\(\mathbb Z^r\) 权截断的外边界计数、频率碰撞、重复旋转和 \(\pm1\) 模态都必须单独处理。二阶共同尺度正交矩阵并不天然满足“非共振 Diophantine 多环面”假设。

因此，我建议**不要直接攻 Gemini 的多维主命题 1**。先证明一个可审阅的单频版本：

> \(r=1\)、无 \(\pm1\) 模态、旋转数满足明示 Diophantine 条件；对一次物理目标，建立一个显式的 target-specific 非渐近上界。

哪怕最后得到的是

\[
N^{-\alpha}(\log N)^q
\]

而不是近 \(1/N\)，只要证明闭合，就比现在“看起来像 \(1/N\)”有价值。

同时必须强调：Diophantine 条件是一个**充分条件**。Liouville 频率数值变慢并不能证明 Diophantine 是必要条件，也不能证明所有 Liouville 都失败。

### 主命题二：应拆成三个定理，而不是“动态三分律”

Gemini 将 \(a<1,a=1,a>1\) 写成一个漂亮的“三分律”：

- 阻尼：静态足够、动态失败；
- 守恒：动态成功、静态失败；
- 发散：动态和静态都失败。[[1]](https://chatgpt.com/library?file_id=libfile_f876457093348191afdb2d44a45203c6&account_id=personal)

叙事很好，但数学上现在不能作为统一定理。

守恒部分最稳：已有仓库确实证明了守恒指数特征在相应平稳条件下

\[
W_N\to W_g\Pi_S
\]

的 HS 可见收敛。[[2]](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory_work/2026-11-30/05_operator_recovery.md) 这与 KM 的平稳奇异谱 effective 定理一致。[[5]](https://www.impan.pl/shop/en/publication/transaction/download/product/90510?download.pdf=#page=1)

阻尼部分应该用我上面给出的“有限平方路径变差 + 非零可见残差”定理，不要写“全部阻尼系统”。

发散部分问题更大。Czaja–Tanis 的结论是：

> **一个 Riesz basis 如果作为序列对所有目标都 effective，那么它必须是正交基。** [[9]](https://arxiv.org/abs/1409.8310)

这只说明非正交 Riesz 基**不是全目标 effective**。它不能推出“我们的指定物理目标 \(W_g^\ast e_j\) 一定失败”。更不能从某个尾序列非 effective，直接推出加上有限前缀后的整列对该目标仍然失败。

如果要证明发散物理目标失败，必须另做一件事：对指定的 \(h=W_g^\ast e_j\) 建立显式残余下界，例如报告第 26–27 页已经尝试的 tail-energy inequality，并证明右端严格为正。这个路线是可用的；**Czaja–Tanis 只能作为背景说明为什么统一 effective 不可能，不能替代 target-specific 下界。**

主命题 2 的正面部分——独立多壳重启 L3——反而比 Gemini 写得更容易得到一个干净定理。

Kwapień–Mycielski 证明：如果单位向量是 i.i.d.，其分布支撑线性稠密，那么随机 Kaczmarz 序列几乎必然 effective。[[5]](https://www.impan.pl/shop/en/publication/transaction/download/product/90510?download.pdf=#page=1) 对指数核，令

\[
\nu(z)=\frac{\phi(z)}{\|\phi(z)\|}.
\]

如果同一未知系统可以从 i.i.d. 初态重启，而 \(z\) 的分布支撑包含一个非空开集，那么任何 \(f\in\mathcal H\) 若满足

\[
\langle f,\nu(z)\rangle=0
\]

在这个开集上成立，则其解析延拓恒为零，因此 \(\{\nu(z)\}\) 的闭张成就是整个 Fock 空间。于是 KM 的 i.i.d. theorem 可以直接给：

\[
E_N^\ast e_j\to0\quad\text{a.s.}
\]

对有限个输出行求和后得到

\[
\|W_N-W_g\|_{\mathrm{HS}}\to0
\quad\text{a.s.}
\]

这是真正的 L3 正面定理候选，而且不需要先诉诸 compact covariance 的统一谱隙。

但 Gemini 第 27 页把“i.i.d. 独立重启”与“持久遍历重启”放在同一句话里，又用 Lin–Zhou 直接给收敛，这不严谨。Lin–Zhou 的随机 Kaczmarz学习理论是在有限维 \(\mathbb R^d\) 的独立随机测量向量设置中展开的。[[10]](https://www.jmlr.org/papers/volume16/lin15a/lin15a.pdf#page=1) 无限维 Fock 中协方差算子即使严格正，也通常是紧算子，特征值趋零，没有统一正谱隙；因此它不能直接给我们真正的全空间 L4。

**这恰好把 L3 与 L4 分开了：独立重启 L3 很有希望先完整解决；同一设置下的 L4 仍是实质新难题。**

### 主命题三：Haar–Bessel 模式是好突破口，但先证明“固定深度渐近”，不要先宣称统一对数深度

Gemini 第 29–33 页最值得保留的观察，是连续 Haar 极限下的卷积特征值。

对白化守恒多环面轨道，

\[
\langle w(\theta),w(\varphi)\rangle
=
\sum_{m=1}^r s_m^2\cos(\theta_m-\varphi_m),
\]

指数核经过行归一化后，连续卷积算子对 Fourier 模态的特征值可以直接由 Jacobi–Anger 展开得到。对物理基频 \(e_m\)，归一化特征值确实是

\[
\lambda_m(\beta)
=
\frac{I_1(\beta s_m^2)}
{I_0(\beta s_m^2)},
\]

所以对应误差因子

\[
q_m=1-\lambda_m\in(0,1).
\]

**这部分是非常有希望做成严格定理的。**

第二步，Diophantine 旋转下，对实解析零均值函数 \(f\) 的上同调方程

\[
u(\theta+\alpha)-u(\theta)=f(\theta)
\]

可通过 Fourier 系数与小分母估计得到有界解析解；于是 Birkhoff 和有 \(O(1/T)\) 的望远镜余项。把严格过去与全行的差异作为当前自项 \(O(1/T)\) 处理，也是合理路线。

但是最稳妥的第一个定理应该是：

> **对每个固定深度 \(L\)，当 \(T\to\infty\) 时，末位误差相对于对应的 Haar–Bessel \(L\)-步模式预测趋零。**

也就是写成

\[
e_T^{(L)}
-
\sum_m q_m^L y_T^{(m)}
\longrightarrow0.
\]

注意这里 \(y_T^{(m)}\) 本身随 \(T\) 旋转，所以不是说 \(e_T^{(L)}\) 作为向量收敛到一个固定向量。

只有在得到**随 \(L\) 显式增长的余项界**

\[
\|R_{T,L}\|
\le
\frac{C_L}{T^\alpha}
\]

之后，才能讨论选择

\[
L=O(\log(1/\varepsilon))
\]

并同时要求 \(T\) 足够大。也就是说，对数深度是一个**联合 \(T,\varepsilon\) 的上界**，不是“对任意给定的有限 \(T\)，只要 \(L=O(\log1/\varepsilon)\) 就够”。

数值稳定性同样要降级为条件性命题。Kreiss 理论确实把 resolvent/Kreiss 常数与矩阵幂的瞬态放大联系起来，但一般界本身含维度/次数因子。[[11]](https://epubs.siam.org/toc/sjmael/21/1) 报告第 31–33 页测到的 \(\mathcal K\approx2.678\) 只是一个数值实例，不能替代

\[
\sup_T \mathcal K(M_T)<\infty
\]

的证明。

此外，source-only 某个直接层迭代在 A5 上出现 \(2^T/\sqrt T\) 量级瞬态，只能支持：

> 对该直接实现、该扰动传播路径，要避免最坏方向舍入误差被放大，需要线性级额外有效位数。

它不能升级成“所有 source CKD 实现都必须 \(p=\Omega(T)\) 比特”，因为三角前代、严格过去覆写等代数等价实现有不同稳定性。

最后，Gemini 多次说主命题 3 “正面超越 Sander–Peyré 附录 A.9”。这个说法现在不能用。Sander–Peyré 对 softmax 构造写的是：由

\[
u^n-u^\star=(I-A)^n u^\star
\]

和 \(\rho(I-A)\le1-1/t\)，他们**猜测**误差约为 \((1-1/t)^n\)，并指出 \(t/n\to0\) 是一个充分的联合增长条件。[[12]](https://openreview.net/pdf/e89c0fd4719f36c948955cc362e89f5be322b26e.pdf#page=1) Gemini 当前想证明的是“合法二阶物理标签的特殊 target-specific 模式只需对数深度”。两者量词和目标类不同，而且我们的定理尚未闭合，所以最多说“提供一种可能显著改善特殊标签类深度界的路线”，不能说已经超越。

## 文献、数值图、噪声与 M1–M3 的审查

Gemini 的文献工具地图总体比它的定理陈述可靠。

Kwapień–Mycielski 是最关键的一手基础：它既给出了相邻向量乘积的必要障碍，也给出了平稳序列的谱测度 effective 判据；对随机 i.i.d. 线性稠密支撑也有正面结论。[[5]](https://www.impan.pl/shop/en/publication/transaction/download/product/90510?download.pdf=#page=1) Haller–Szwarc 的作用是把 effective 序列刻画为一个三角算子/部分等距条件；Czaja–Tanis 则说明 effective Riesz basis 必须正交。[[9]](https://arxiv.org/abs/1409.8310) 这些都是真实而直接相关的工具，但 Gemini 在发散情形把“全目标 effective”结论错误地强化成了“指定物理目标必失败”。

Clark/model-space 与 Herr–Weber 的方向也值得保留，但应该把它看成 **Q07 的候选证明技术**，而不是现成的 \(1/N\) 定理。Fock 零集理论对 Q05 很重要，尤其提醒我们临界密度问题非常微妙；2026 年的工作甚至明确指出临界密度处，完整径向计数加有限角矩都不能决定精确零集性质。[[8]](https://arxiv.org/abs/2609.37704) 这正是为什么 Gemini 的“\(\rho_c=1/(2\pi)\) 精确相变”必须降级。

Lin–Zhou 适合提醒我们随机 Kaczmarz 的学习率和步长问题，但其基本模型用的是有限维随机测量向量 \(\psi_t\in\mathbb S^{d-1}\)。[[10]](https://www.jmlr.org/papers/volume16/lin15a/lin15a.pdf#page=1) 因此不能把它直接写成无限维 Fock 紧协方差的 L4 证明。我们需要单独寻找/建立 Hilbert 空间随机投影的 target-specific source-condition rate。

四张高精度图——第 15、24、28、32 页——全部应当从正式证据链中拿掉，除非以后我们自己重建代码和精度说明。报告参考文献中它们对应 `unknown_url`。[[1]](https://chatgpt.com/library?file_id=libfile_f876457093348191afdb2d44a45203c6&account_id=personal) 可以保留它们作为“告诉我们哪个命题值得证明”的探索性证据，但不能用于“验证定理”“证明相变”“证明 Liouville 必然慢”等措辞。

噪声部分应当明显降权。对于现在的标准指数核，

\[
\kappa(z)=K(z,z)=e^{\|w\|^2}\ge1,
\]

所以 Gemini/Q11 中反复提到的“小自核 \(\kappa_t\to0\) 导致 \(1/\kappa_t\) 爆炸”并不是指数核主设定的问题。它可以保留为一般核的边界现象，但不该占用核心理论资源。

谱截断 BCLS 的有限样本风险修复是合理的统计旁支，但必须明写 i.i.d./次高斯或其他矩阵浓缩假设，并且它是离线 EIV 对照，不是 CKD 本身。与其现在花大量时间把 BCLS 做成一个完整统计定理，不如先完成确定性的 L1–L4 和计算收敛。

M1/M2/M3 是 Gemini 最值得直接保留的研究组织方式：

| 修改 | 真正改变的资源 | 我建议如何使用 |
|---|---|---|
| **M1 重放/循环计算** | 增加计算 \(M\)，不增加新系统信息 | 用来修复 C1/R1 这类“信息在，但单遍没用好”的动态失败 |
| **M2 同系统独立重启** | 增加新的初态/壳层信息 | 用来消除 L3 静态缺口，并同时改善动态覆盖；先证明 i.i.d. 版本 |
| **M3 改增益或改先验** | 改算法或假设空间 | 明确标注“不再是原始无结构 CKD”，不能拿它替原算法宣称成功 |

这个三分法非常重要，因为它让我们的负面结果不只是“反例”，而是能够回答：**到底缺的是计算、信息，还是模型先验？**

## 下一阶段应怎样真正推进 L1–L4 与收敛

我不建议照 Gemini 的顺序直接攻三个宏大主命题。更稳妥的路线是六个数学工作包，按依赖关系封箱。每项都有明确的验收和停止条件。

| 工作包 | 要解决的核心问题 | 必须固定的假设/对象 | 验收标准 | 停止条件 |
|---|---|---|---|---|
| **基础定理** | Q01/Q02/Q08 | 核、目标、范数、\(N,T,M,L,p\) | 统一定义；raw 的已证域分类；固定前缀充要收敛定理 | 一旦完整证明，不再反复扩展 |
| **单遍动态分类** | L2 / Q04 | source、无噪、指定 \(W_g\) | C1 有限变差定理；守恒 KM 定理；发散只给 target-specific 下界 | 两条证明路线不能给发散物理目标统一结论时，保留条件性结果 |
| **静态完整恢复** | L3 / Q05 | 指数 Fock、同一未知系统 | 有限壳精确 Bessel 缺口；无限壳严格正/零条件；i.i.d. 重启完整 L3 | 临界密度等号若短期无法闭合，明确列 open |
| **逐目标恢复率** | L4 / Q07 | 先 \(r=1\) 守恒无理旋转 | 完整的 target-specific \(N\)-rate，所有常数可追踪 | Clark 路线和第二条独立路线都卡住时，只保留定性 L2，不伪称 L4 |
| **有限深度与精度** | Q09/Q10 | matched row、合法物理标签 | Haar–Bessel fixed-\(L\) 极限 → 定量余项 → 联合 \(L,T,\varepsilon\)；Kreiss 条件性/无条件部分分开 | Kreiss 一致界未证就不升级 bit-complexity 为无条件定理 |
| **噪声边界** | Q11/Q12 | 明确过程噪声/测量噪声 | 原 CKD 能量账；信息下界；必要时给一个正规化对照 | 不让 BCLS 扩成第二篇主论文 |

### 第一阶段：现在就能封箱的基础

先把以下三项写成真正的基础定理。

**固定前缀求解定理。** 明确：

\[
V^{(\ell+1)}=V^{(\ell)}
-\eta(AV^{(\ell)}-A_<Y),
\]

\(A\) 正对角下三角时唯一固定点、步长充要范围、source \(\eta=1\) 的有限步终止、matched-row 同固定点、非正规瞬态与渐近收敛的区别。现有仓库材料已经覆盖大部分内容。[[3]](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory_work/2026-11-30/04_depth_and_length.md)

**raw 可实现性定理。** 只承诺真正能证明的三类：

\[
\text{有限点/有限壳：可实现},
\]

\[
\text{全域：一般不可实现},
\]

\[
\text{满足明确解析唯一集条件的轨道：不可实现}.
\]

不写“所有有界聚点轨道”。

**对象和资源规范。** 把 \(B,W_g,W_g\Pi_S,W_h\) 与 \(N,T,M,L,p\) 永久固定。现有基线已明确这些计数器。[[4]](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory_work/2026-11-30/01_definitions_and_baseline.md)

这部分应该很快完成，而且会消灭大量以后可能出现的概念争议。

### 第二阶段：把 L2/L3 真正做成一组正反闭合定理

动态 L2 先写三个**不同性质的定理**，不要叫“三分律”：

\[
\boxed{\text{有限平方路径变差 + 非零可见残差}
\Rightarrow \text{单遍 L2 失败}}
\]

\[
\boxed{\text{平稳守恒 + 线性稠密 + 奇异谱}
\Rightarrow \text{L2 成功}}
\]

\[
\boxed{\text{发散指定目标若满足显式 tail-energy 条件}
\Rightarrow \text{该目标 L2 失败}}
\]

第二个由 KM 框架支撑。[[5]](https://www.impan.pl/shop/en/publication/transaction/download/product/90510?download.pdf=#page=1) 第三个必须摆脱“Riesz 非 effective \(\Rightarrow\) 我们目标失败”的错误跳步。

静态 L3 则做：

\[
\boxed{\text{有限完整球壳}
\Rightarrow
\text{显式 Bessel 静态缺口}>0}
\]

然后针对无限壳给两个**严格充分条件**，而不是一开始就追求完整临界分类。

最重要的正面定理则是：

\[
\boxed{
\text{同系统 i.i.d. 重启，支撑含开集}
\Rightarrow
\|W_N-W_g\|_{\rm HS}\to0\quad\text{a.s.}
}
\]

这个命题我认为是当前最可能真正闭合 L3 的突破。它直接回答：

> 不是指数核天生不能恢复完整算子；单一自治轨迹的观测几何和访问顺序才是障碍。增加同系统的有效覆盖后，原 source CKD 本身可以完整恢复。

这会让 L3 既有负面边界，又有正面条件，而不是只有“不可恢复”。

### 第三阶段：真正的 L4 要分成两条，不要把可见 rate 冒充完整 rate

第一条是**守恒单轨的 L2 target-specific rate**。先从 \(r=1\) 开始。最终定理形式可以是

\[
\|E_N\Pi_S\|_{\mathrm{HS}}^2
\le
C(\alpha,s)\,R(N),
\]

其中 \(R(N)\to0\) 明确可计算。只有它证明以后，才决定是否称近 \(1/N\)。

第二条才是**完整 L3 条件下的 L4**，例如 i.i.d. 重启：

\[
\mathbb E\|W_N-W_g\|_{\rm HS}^2
\le
R_{\rm full}(N;W_g,\mu).
\]

无限维里不能期待统一谱隙，所以大概率要引入 target source condition，例如

\[
W_g^\ast e_j\in {\rm Range}(T_\mu^\beta),
\qquad
T_\mu=\mathbb E[\nu(Z)\otimes\nu(Z)].
\]

然后问 rate 怎样依赖 \(\beta\) 和协方差特征值衰减。**这才是真正 L4**。Lin–Zhou 的有限维定理不能直接替代这一步。[[10]](https://www.jmlr.org/papers/volume16/lin15a/lin15a.pdf#page=1)

### 第四阶段：收敛先证明固定 \(L\)，再联合 \(L,T\)

我认为 Gemini 的 Haar–Bessel 方向比 Clark rate 更容易先出严谨结果，所以数学执行顺序可以稍微调整。

先证明：

\[
e_T^{(L)}
=
\sum_m q_m^L y_T^{(m)}
+
R_{T,L},
\qquad
R_{T,L}\to0
\quad(T\to\infty)
\]

对每个固定 \(L\)。

再证明显式

\[
\|R_{T,L}\|
\le C_L T^{-\alpha}.
\]

接着研究 \(C_L\) 如何随 \(L\) 增长。如果能够得到

\[
C_L\le C\rho^L
\]

之类的界，才平衡

\[
q_{\max}^L+\rho^L T^{-\alpha}
\]

并得到联合复杂度

\[
L(\varepsilon)=O(\log1/\varepsilon),
\qquad
T(\varepsilon)=\operatorname{poly}(1/\varepsilon).
\]

这会比现在直接声明“长度无关的对数深度”严谨得多。

数值精度则最后接上：

\[
\|\widehat e_T^{(L)}-e_T^{(L)}\|
\le
\sum_{\ell=0}^{L-1}
\|e_T^\ast M_T^{L-1-\ell}\|
\,\|\delta^{(\ell)}\|.
\]

然后再问：

- \(\delta^{(\ell)}\) 是否随中间量增长；
- \(M_T^k\) 的 Kreiss/power bound 能否统一控制；
- 不同实现的扰动模型是否相同。

这样才能真正回答“多少比特够”，而不是用一个实测 Kreiss 常数推一般定理。

### 第五阶段：L1 应当作为其他定理的读出，而不是单独无限扩张

L1 已经有 source 能量预算。下一步只需要补两类关键读出：

- 守恒情形：由逐目标 L2 rate 推自然末时刻 rate；
- 阻尼情形：明确区分
  \[
  \|r_t\|\to0
  \]
  与
  \[
  \frac{\|r_t\|}{\|y_t\|}\to0.
  \]

相对误差如果不能普遍证明，就给成功条件和反例，而不是要求它总有正面结果。

这符合你说的“完全解决”：**完全解决不是要求每个设定都证明收敛，而是对主要设定给出完整的正面条件、负面边界和速率边界。**

### 第六阶段：什么情况下算真正收尾

这一次建议把收尾标准定成数学标准，而不是“做了几轮”。

| 层级 | 允许收尾的最低标准 |
|---|---|
| **L1** | source/raw 各自实际目标清楚；无噪绝对预测保证清楚；阻尼相对误差有定理或反例；守恒末时刻 rate 有明确结论 |
| **L2** | 线性族正定理；守恒指数正定理；阻尼有限变差负定理；发散至少有指定目标条件性负定理；不再混用静态缺口 |
| **L3** | 线性完整恢复条件；有限壳指数静态缺口；无限壳至少有严格正/零充分条件；i.i.d. 同系统重启有完整恢复正定理 |
| **L4** | 线性族 rate；守恒指数至少一个非周期 target-specific rate；完整可恢复设置下至少一个真正 full-target rate 或明确证明无统一 rate |
| **固定前缀收敛** | 步长充要条件、有限步 source 性质、matched-row 固定点、非正规瞬态都闭合 |
| **联合深度** | 至少一个非周期守恒类有可证明的 \(T,L,\varepsilon\) 联合界 |
| **数值稳定性** | 精确算法误差与浮点误差分开；至少一个实现有先验稳定性界；不能把后验实测冒充一般定理 |
| **噪声** | 原 CKD 的过程噪声边界和测量信息边界说清；统计对照不冒充 CKD |

因此，我对 Gemini 这份报告的最终评价是：

> **它给出的“问题地图”很好，C1/C2/C3 的原始核心得到了有价值的推进，M1/M2/M3 的资源分账值得保留；但三大主命题都被写得过早，至少一半强化目前只能作为 conjecture / proposed theorem。**

下一轮最值得真正动手的顺序，我会改成：

**先封 Q01/Q02/Q08 → 证明修正版有限路径变差 C1 → 完成有限壳 Bessel L3 → 证明 i.i.d. 重启完整 L3 → 证明 Haar–Bessel 固定深度非周期极限 → 再集中攻单频 Q07 target-specific rate → 最后把两条 rate 接成真正 L4。**

这个顺序的优点是，每一步都能产生一个独立、可审阅、不会因为下一个宏大猜想失败而一起倒掉的数学结果；而且最终正好覆盖你最关心的 L1—L4 和收敛问题。普通 Transformer 到这里完全可以只作为 CKD 理论的应用背景，不再牵动主证明链。

## 引用来源（按原报告引用元数据导出）

以下编号与正文引用对应；题名与网址保留原导出元数据记录。

[1] [二阶CKD理论与收敛研究.docx](https://chatgpt.com/library?file_id=libfile_f876457093348191afdb2d44a45203c6&account_id=personal)。原始上传报告；已按原文件标识匹配其可访问地址。

[2] [CKD_paper/research_materials/theory_work/2026-11-30/05_operator_recovery.md at 761c1880536f94b68d014fdf7ab9cdd5c0030eb8 · AlexenderSokolov/CKD_paper · GitHub](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory_work/2026-11-30/05_operator_recovery.md)。GitHub。

[3] [CKD_paper/research_materials/theory_work/2026-11-30/04_depth_and_length.md at 761c1880536f94b68d014fdf7ab9cdd5c0030eb8 · AlexenderSokolov/CKD_paper · GitHub](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory_work/2026-11-30/04_depth_and_length.md)。GitHub。

[4] [CKD_paper/research_materials/theory_work/2026-11-30/01_definitions_and_baseline.md at 761c1880536f94b68d014fdf7ab9cdd5c0030eb8 · AlexenderSokolov/CKD_paper · GitHub](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory_work/2026-11-30/01_definitions_and_baseline.md)。GitHub。

[5] [STUDIA MATHEMATICA 148 (1) (2001)](https://www.impan.pl/shop/en/publication/transaction/download/product/90510?download.pdf=#page=1)。波兰科学院数学研究所。

[6] [02_Candidate_Arguments.md](https://chatgpt.com/library?file_id=libfile_0f7c74916b088191a1b875ec0bb005bf&account_id=personal)。原始上传文件；已按原文件标识匹配其可访问地址。

[7] [ROCKY MOUNTAIN](https://projecteuclid.org/journals/rocky-mountain-journal-of-mathematics/volume-33/issue-3/Entire-Functions-of-Exponential-Type-and-Uniqueness-Conditions-on-Their/10.1216/rmjm/1181069948.pdf#page=1)。Project Euclid。

[8] [On the zero sets of the Bargmann Fock space](https://arxiv.org/abs/2609.37704)。arXiv。

[9] [Kaczmarz Algorithm and Frames](https://arxiv.org/abs/1409.8310)。arXiv。

[10] [Journal of Machine Learning Research 16 (2015) 3341-3365](https://www.jmlr.org/papers/volume16/lin15a/lin15a.pdf#page=1)。机器学习研究期刊。

[11] [Table of Contents | SIAM Journal on Matrix Analysis and Applications Volume 21, Issue 1](https://epubs.siam.org/toc/sjmael/21/1)。工业与应用数学学会。

[12] [Published as a conference paper at ICLR 2025](https://openreview.net/pdf/e89c0fd4719f36c948955cc362e89f5be322b26e.pdf#page=1)。开放审查。
