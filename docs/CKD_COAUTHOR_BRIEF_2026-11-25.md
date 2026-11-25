# CKD 论文：给数学合作者的讨论摘要

> **内部保密｜未投稿｜目标 ICML 2027｜整理日期：2026-11-25**  
> 这份材料用于确定研究贡献与论文改写方向，不是将 AI 研究报告视为已经过人类同行审查。

## 一、我们现在研究的究竟是什么？

考虑未知有限阶线性递推，重点是二阶系统

\[
 x_{t+1}=A_1x_t+A_2x_{t-1},\qquad p_t=(x_t,x_{t-1}).
\]

状态拼接使动力学成为一阶形式，但**表示层面的等价不自动保证 CKD 学习规则的预测结论**。对核特征 \(\phi_t=\phi(p_t)\)、自核 \(\kappa_t=\|\phi_t\|^2\)，论文的固定点分析表明：

- 未校正 CKD（raw）的隐含目标是 \(h_t=\kappa_ty_t\)，其中 \(y_t=x_{t+1}\)。
- **源自核归一化**（source normalization）令 \(c_t=1/\kappa_t\)，使隐含目标恢复为 \(h_t=y_t\)。
- 正的行缩放（包括分母匹配的 row-softmax）不改变固定点，但改变有限层迭代。原始双头构造需要正确的边界源与分母匹配。

**特别需要纠正的误解：raw CKD 仍然是 Kaczmarz 式正交投影，只不过投影到 \(W\phi_t=\kappa_ty_t\) 的缩放约束；source 版本投影到 \(W\phi_t=y_t\) 的原目标约束。** 不能把 raw 写成“非正交、在 Kaczmarz 理论之外”。

## 二、已经获得的实质性成果

| 对象 | 结论与证据 | 当前如何使用 |
|---|---|---|
| **原稿的失败反例** | 标量 AR(2) \(x_{t+1}=-x_t-x_{t-1}\)、初值 \((1,2)\)；齐次线性核下 raw 固定点残差严格趋于 \(9/7\) | 作为目标失配与不可实现性的具体例子 |
| **同核的修复/失败证据** | 另有六周期 AR(2) + **仿射核** \(K(p,q)=1+p^\top q\)，raw 周期稳态残差交替 \(\pm4/5\)，source 对照可收敛 | 避免“核不同导致比较失真”；需独立审核原始证明 |
| **有限阶预测保证** | 精确可实现、\(\kappa_t>0\)、\(W_0=0\)、自核有界时，source 的投影预算推出固定点残差 \(r_t\to0\)；有界 AR(p) 用 affine kernel 可实例化 | 这是正向保证，但投影预算属于经典 Kaczmarz 工具 |
| **二阶共享度量** | \(G_\tau=\bigl(\begin{smallmatrix}I&\tau I\\\tau I&I\end{smallmatrix}\bigr)\)，\(|\tau|<1\) 时 \(C^\top G_\tau C=G_\tau\iff A_2=Q\in O(d), A_1=\tau(Q-I)\)；同一 \(G_\tau\) 适用于未知的不同 \(Q\) | 可解释一种结构性路径：保持自核恒定，而非逐来源校正；并非一般 AR(2) 的刻画 |
| **共享家族的定量后果** | \(B_QG_\tau^{-1}B_Q^\top=I/(1-\tau^2)\)；单位能量指数核轨迹的平方残差预算 \(\sum_t\|r_t\|^2\le ed/(1-\tau^2)\) | 预算独立于 \(Q\)，但不是末端速率或算子恢复保证；未缩放轨迹的常数不同 |
| **预测不等于算子恢复** | 另一个 AR(2) \(x_{t+1}=\frac65x_t-\frac15x_{t-1}\)、初值 \((\frac3{10},1)\)；历史输入已满秩，但 \(r_t\to0\)、\(\|W_t-W_*\|\to0.487148824\ldots>0\)，有正下界 \(364/(545\sqrt2)\) | 用于界定一般预测定理的强度；相关投影理论已有经典先例 |
| **有限深度** | 对 source-only、步长 1 的固定前缀，\(T\) 层达到固定点。常值共享族内能明确构造每个固定深度在某个更长上下文上**未精确达到固定点** | 不等于证明固定深度预测必不一致；row-softmax 版本不能直接继承 \(T\) 层精确终止 |

## 三、Round 04 最重要的限制性发现

设历史是**有限周期** \(P\)，\(\Phi_P\) 为一个周期内的特征矩阵，\(D_\kappa=\mathrm{diag}(\kappa_1,\dots,\kappa_P)\)，\(h=D_\kappa\Phi_PB^\top\)。则 raw 目标能否被拟合，归结为

\[
 h\in\operatorname{ran}\Phi_P
 \quad\Longleftrightarrow\quad
 Z^\top D_\kappa\Phi_PB^\top=0,
 \quad Z\text{ 张成 }\ker\Phi_P^\top.
\]

**要点：\(\kappa_t\) 不恒定并不足以推出失败。** 只要 \(\Phi_P\) 行满秩，任意被缩放标签在这一有限周期上仍能插值。特别是相异状态上的严格正定指数核，其 raw CKD 的**周期稳态**残差可以为零。该结论**不**保证有限前缀或有限网络深度误差为零，也**不**涉及任意非周期轨迹。

所以原稿的 \(9/7\) 与仿射六周期的 \(\pm4/5\)，应放在**特征秩不足造成目标不相容**的框架下理解；不能宣称“升维后自核变化必然导致指数 softmax 失败”。一般的正残差下界只依赖自核变异度也已被反例否证。

Round 04 进一步将以上判据写成了有限周期命题，但其中线性相容性与循环投影部分可能直接落在经典不相容 Kaczmarz 文献中，**优先权未确认**。

## 四、关于创新性的现阶段裁决

我们应当避免将以下内容单列为新发明：state lifting；按 key 范数归一化的 Kaczmarz；现有 CKD 双头实现；投影能量恒等式；预测与算子恢复的普遍区别；三角矩阵的幂零性。

最有可能形成一个集中故事的是：

> **高阶状态拼接以后，CKD 的隐含目标与特征可实现性如何变化；何时出现可证实的失败，何时通过源归一化或不变几何恢复正确目标，以及这些保证为什么不包括算子恢复。**

但请注意，**这是研究问题与论文故事，不等于已确立的独立新定理**。Round 04 给出的保守判断是“当前四项主张没有确认的独立新定理，有限周期判据仍可能与经典结果重合”。我们应把它视为需要数学合作者重新判断的严肃警告，而不是无限检索后已经证明“零创新”的定论。

直接近邻：Sander & Peyré（ICLR 2025）；Sander et al.（ICML 2024）；Haller & Szwarc（Studia Mathematica 2005）；Kwapień & Mycielski（2001）；Zou et al.（Kaczmarz Linear Attention，2026）；**待重点查证** Censor–Eggermont–Gordon（1983）不相容循环 Kaczmarz。

## 五、请你重点帮我们判断的五个问题

1. **定理核验：**有限周期判据 \(Z^\top D_\kappa\Phi_PB^\top=0\) 及周期稳态残差公式是否严格成立？与 Censor 等人 1983 的关系是特例、重述，还是有额外内容？
2. **真正的增量：**“lifting 后目标变动”加上一般相容性判据，能否形成足以支撑 ML 理论论文的结果？还是应当承认它主要是经典投影理论的特化？
3. **是否值得做一个针对性新定理：**能否找到**有界、非周期、变自核**的二阶动力系统，在论文实际使用的指数核下，给出严格的预测或算子误差边界？这应是一个可证伪的有限任务，而不是无限扩展的研究方向。
4. **共享几何应占多大位置：**\(G_\tau\) 对整族未知 \(Q\) 的共享性与统一预算，能否体现超出简单分块代数的价值？如果没有，请作为几何引理和结构例子，而不是主要原创定理。
5. **哪些论证需要最终签字：**投影能量预算的全部可实现性假设；显式 AR(2) 的 \(0.4871\) 极限；周期 RKHS 预算缺口判据；窗口 PE 的双向定量界；T3 有限周期失配判据与核范围。

## 六、我们希望这次讨论形成的决定

请优先给出 **A / B / C 三选一的判断**：

- **A · 继续以 ICML 2027 Theory 为目标：**存在有希望完成、确实超出前作的中心定理，明确其陈述、假设和最小验证实验。
- **B · 以严谨的失败条件/Negative Results 组织：**如果机制性负结果本身足够普遍、重要且与前作有实质区别，收紧稿件到可验证的贡献。
- **C · 收缩定位：**如果新增结果主要是经典算法的推论，优先完成一篇严谨的技术稿或另选合适发表渠道，而非增加无关模块来凑贡献。

请对五个问题给出你的学术判断，尤其是**第 1、2、3 项**。不需要逐条复审全部 AI 研究报告。

---

### 可查来源（按优先顺序）

- 原稿：随讨论包的 `original_paper.pdf`；原始 LaTeX 在私有仓库的 `paper/`。
- Round 04：`T3/statement.md`、`T3/proof.md`、`T3/STOP.md`、`SIGNOFF_PACKET.md`、`T2_novelty/PRIORITY_VERDICT.md`。
- Round 01：`B_operator_gap/proof.md`（预测与算子恢复分离）。
- 仓库：[CKD_paper（私有，仅授权人员可访问）](https://github.com/AlexenderSokolov/CKD_paper)。
- 文献：[Sander–Peyré, ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d846c59be138a704e800f36e7fcb696a-Abstract-Conference.html)；[Sander et al., ICML 2024](https://proceedings.mlr.press/v235/sander24a.html)；[Haller–Szwarc 2005](https://www.impan.pl/en/publishing-house/journals-and-series/studia-mathematica/all/169/2/90175/kaczmarz-algorithm-in-hilbert-space)；[Censor–Eggermont–Gordon 1983](https://math.haifa.ac.il/yair/numermath1983reprint.pdf)。

**提交纪律：**研究过程实质使用了多轮生成式 AI 辅助数学推导、实验代码、文献分析和文字草稿。ICML 2027 官方要求在论文中进行 AI Disclosure，明确使用范围和人工核验过程；作者承担最终科学责任。