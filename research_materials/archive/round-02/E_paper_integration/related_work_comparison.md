# D6 · Related work：只做定位，不做首创性声明

> **方法与界限（必须先读）**
> 1. 本轮**没有**做系统文献综述。下面六条定位依据的是一次**主题检索**（OpenAlex / arXiv，
>    2026-11-25）返回的**题录与摘要**；正文未逐篇核对，因此这些文献只能用于“把工作放进哪个邻域”，
>    **不能**用于“谁先做了”。凡涉及文献内容的句子都写成“该文献群处理的是……”，不写“某某证明了……”。
> 2. 因此本包对**所有**条目的 novelty 一律标 `unverified`（D6-60）。论文中不得出现
>    “we are the first”“novel”“new”一类断言。
> 3. 这一态度与 SPEC L96（“若无法检索文献，就将 novelty 标为 unverified，不可凭直觉写首创”）
>    以及 D4 §8.1（“没有做文献检索，novelty 一律 unverified”）一致。

## 1 一张表

| # | 文献群 | 代表条目（题录级） | 与本包的关系 | 本包的差异 | 本包**不**声称 |
|---|---|---|---|---|---|
| 1 | 归一化投影 / 投影估计算法（Kaczmarz、normalized LMS 一系） | Tomei–Marino, *A generalized projection estimation algorithm*, Automatica 2025 `cit_01M88B1NPD99BM0XGNZPRA4B9D` | CKD 的每次更新是一个归一化投影步；本包的 `P_t = I − u_tu_t^T` 与能量恒等式属于这一族的标准工具 | 本包的对象是**因果三角矩阵 + 指数核 + 两 lag 伴随结构**，关注的是“固定点是否存在优化刻画 / 算法是否梯度流”，而不是估计器的收敛速率 | 不声称新的投影算法，也不声称新的收敛定理 |
| 2 | 持续激励（PE）与参数估计 | Cui–Gaudio–Annaswamy, *New Algorithms for Discrete-Time Parameter Estimation*, ACC 2022 `cit_01M88B1NNYEHT6GYT3T1TFFXW9`；Chowdhary–Johnson, *Concurrent learning … without persistency of excitation*, CDC 2010 `cit_01M88B1NP3M2YKCCPJYD26MAD0`；Korotina et al., *Persistent Excitation is Unnecessary …*, arXiv 2021 `cit_01M88B1NNRZ58K4S3R00T62EZV` | 本包 PE-2/PE-3 的区分、以及“PE 不是恢复的必要条件”属于“弱化或绕开 PE”的同一动机 | 本包给的是**精确的分离反例**（log t 轨道：PE-2 真、PE-3 假）与**精确的充分常数**（`q = (1−μ/(4L²))^{1/2}`），而不是新的估计器 | 不声称“PE 不必要”是新的；恰恰相反，第 2 群的题目已表明这一方向存在 |
| 3 | 线性注意力 / in-context learning 作为梯度下降 | von Oswald et al., *Transformers learn in-context by gradient descent*, arXiv 2022 `cit_01M88B1NNC86TGSXA2P75GCW1Y`；Gatmiry et al., *Can Looped Transformers Learn to Implement Multi-step Gradient Descent …*, arXiv 2024 `cit_01M88B1NPAHREC7X8QVM2B4BK7` | 本包的 Corollary 2 是“两层头 + 精确 prepared token 实现一步 CKD”的**可实现性**陈述，与“Transformer 实现梯度下降”同一邻域 | 差别有三：(a) 本包是**构造**（权重显式给出），不是“训练后可学到”；(b) 实现的是**因果核下降**而非梯度下降——而且 Theorem 2.4 证明它**不是**任何固定内积下的梯度流；(c) 结论是**网络族** `{N_{d,τ,T}}_T`，不是单一固定深度 | 不声称训练可学性、不声称一般 Transformer 会自动学得该构造（SPEC L60） |
| 4 | 深度 / 循环与有限层精确性 | 同 #3 的 looped-transformer 条目 | `prop:depth` 的 `(I−L)^T = 0` 是一个**有限前缀精确终止**陈述 | 本包的终止来自**单位下三角的幂零性**，与循环次数是否足够逼近不动点是两件事；`B-P15` 明确否证“固定深度对所有 T 成立” | 不声称深度-精度权衡的一般结论 |
| 5 | 核方法与 Fock 空间特征 | 指数核 `K(p,q)=e^{p^T G q}` 的对称 Fock 空间表示是标准构造 | 本包用它把 `W_g = B_Q R^{-1}` 写成 HS 算子并算出 `‖W_g‖² = d/(1−τ²)` | 差异只在**常数**：对一般 `Q` 得 `‖Q‖_F² + τ²d/(1−τ²)`，正交时化为 `d/(1−τ²)` | 不声称核表示是新的 |
| 6 | 系统辨识中的“预测一致但参数不恢复” | 与 #2 同一邻域 | 本包 `prop:r02-separation` 给出一条**解析轨道**上残差趋零、算子误差趋于正常数 `λ = 0.4871488244…` | 差异在“把常数算出来”：`λ²` 恰是预算缺口，且 `‖E_t‖` 有显式下界 `364/(545√2)` | 不声称该现象本身是新的；只声称这条轨道的常数与判据是显式的 |

## 2 四点定位（写进论文 §Related work 时可直接改写的四段）

**(a) 与投影估计算法的关系。**
CKD 的单步更新是“沿当前回归方向做一次归一化投影”，与 Kaczmarz 型 / 归一化 LMS 型算法同族。
本包**不**提出新算法：所有结论都是关于**给定**更新规则的（固定点的刻画、层数语义、预算恒等式）。
因此 Related work 应把 CKD 定位为“带指数核的两 lag 因果投影”，而不是“一种新的估计器”。

**(b) 与 PE 理论的关系。**
经典 PE 讨论的是回归向量的激励性对指数稳定性的作用。本包的贡献是**把“PE”拆成六个可分别判定的量词**
（PE-1…PE-6），并证明：平均意义（PE-2）不足、一致滑窗意义（PE-3）充分、而 PE-3 并非必要。
这既不是“推翻 PE 理论”，也不是“提出新 PE 条件”：PE-3 本来就是标准的一致激励形式。
论文中必须写成“我们把常被混用的两种激励混为一谈的做法分开”，不能写成“我们发现 PE 不必要”。

**(c) 与“Transformer 实现梯度下降”的关系。**
该文献群关心的是**训练动力学**能否归结为某个学习算法；本包关心的是**可实现性**：给定一族两 lag 伴随系统，
是否存在一个权重只依赖 `(d,τ)` 的两头注意力网络，在 `T` 层内精确算出该系统的源归一化 CKD 不动点。
答案是对每个 `T` 存在（Theorem 6.1），且**不存在**与 `T` 无关的固定深度（Proposition 6.3）。
后者是对“一个 Transformer 实现 Corollary 2”这类读法的直接否证，应在 Related work 中显式写出。

**(d) 与“预测一致 ≠ 参数恢复”的关系。**
这条现象在系统辨识中并不陌生（激励不足时参数不可辨识，但预测仍可一致）。本包的增量是把
**常数**算清楚：在一条显式轨道上 `‖E_t‖ ↓ λ = 0.4871488244…`，并且 `λ²` 恰好等于预算缺口
`Δ_bud`；同时给出二维的乘积公式与充要判据 `恢复 ⟺ Σ Δ_ang² = ∞`。
这属于“把已知现象定量化”，**不属于**“发现新现象”。

## 3 与本项目前几轮的关系（内部定位，不是文献）

| 来源 | 本包如何使用 | 是否继承其状态 |
|---|---|---|
| 原稿 `paper/` | 提供对象、label、以及 `thm:geometry`/`thm:budget`/`cor:fixedtau` 的原句 | **不继承**：原稿 `thm:budget` 的假设表被判定不完整（D6-51） |
| R01 A/B/C | 只作为**待核对对象**；R01-B-T3/T5 因不在 D4 复核范围，单独标注 | **不继承** `proved`；逐条重定 |
| D1/D2/D3 | 本包的主要证据来源 | **不继承**平台 `verified`；按 D4 逐条定级 |
| D4 | 定级的最终依据 | 冲突时以 D4 为准 |
| D5 | PE-3 ⇒ 压缩（任意 `m`）、必要性反例、每窗满秩反例 | D4 未复核，本包标 `not-reviewed` |

## 4 novelty 结论

**全部 `unverified`。** 具体地：

- “固定点不是梯度流”：这是线性代数层面的观察（Jacobian 对称性），在任何一本数值线性代数教材里都能找到工具；
  本包**只**声称“把它准确地说出来”，不声称发现。
- “PE-3 ⇒ 几何压缩”：D5 自述“本轮独立证明，不代表首创”；经典投影积文献已有同类结果。
- “Corollary 2 的构造”：原稿 Appendix A.1 已给出 Q/K/V，本包只补齐假设与证明。
- “0.4871 的分离”：R01-B 自述 novelty 为 `candidate / 需文献确认`。
- 六种 PE 的分离表：这是**组织方式**，不宜作为 novelty 声明。

因此 `paper_candidates.tex` 的摘要与正文中不出现任何首创性措辞；若合作者要加，必须先做一次系统检索并把
结果写进 `open_questions.md` Q-9。
