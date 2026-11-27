# E · 优先权与表述纪律（priority notes）

> Round 03 · P1 · Task E。配套：`related_work_matrix.md`（逐篇事实）、`bibliography.bib`（题录）、`limitations.md`（检索范围）。
> **本文件的存在前提**：本轮只读了 4 篇指定先行工作（全文）+ 2 篇摘要级线索，**没有做系统检索，没有做优先权排查**。因此下面任何一行都不是优先权判断。

---

## 0. 全局纪律（先于任何风险等级）

1. **本轮不宣称任何"首次提出 / first / novel / new / 首次"**。理由：任务 C 的 `claim_gate.csv` 已把四行 `fulltext_read` 全设为 `no`；`status_ledger.csv` 的 D6-60 仍是 `unverified`；本轮虽然补读了四篇全文，但覆盖面是"四篇"而不是"文献群"，四篇之外完全未检索。
2. **`fulltext_read` 的更新只对本轮四篇有效**。建议在下一轮把 `claim_gate.csv` 的四行改成 `partial`（四篇已读、其余未检索），并在 `status_ledger` 新增一行说明"四篇全文已读，但优先权仍未排查"。**不得**因此把 D6-60 从 `unverified` 升级。
3. **"风险等级"衡量的是"被审稿人指认为已知"的概率**，不是"我们相信它是新的"的程度。
4. 正文 Related Work 只写"该文献群处理的是……"，不写"某某证明了……"（`manuscript_outline.md` §7 已如此规定）；本文件给出的定理内容只用于**内部**定位，不得原样搬进 Related Work 段落。

---

## 1. 四行风险等级

| 行 | 风险 | 判据（一句话） | 触发点 |
|---|---|---|---|
| **C1** 目标与归一化 | **中** | 机制（自核归一化步长）已被 P1 Prop 2 与 P4 式 (3) 覆盖，但"归一化改变**目标**"落在 P1 的单位范数假设之外，且 $9/7$ 见证与"两轨迹不可用 $s_\tau^2$ 互换"是本文自己的 | P1 p.4 的 $\lVert x_t\rVert=1\Rightarrow\kappa_t$ 恒定；P4 p.3 的 $\beta_t=\eta_t/\lVert k_t\rVert^2$ |
| **C2** 共享几何与可实现性 | **高** | 双头、每层一步、权重与隐参数无关、$n\ge t$ 精确、配对提升，五项全部见于 P1；头间正交与正交 $Q$ 族见于 P2。仅 $G_\tau$ 等距未被覆盖，而它可能是经典线性代数 | P1 Thm 1（p.5）、Prop 5/A.8（p.9, 17–18）、p.4；P2 Prop 3/6（p.5–6） |
| **C3** 预测一致 ≠ 算子恢复 | **高** | 现象的定性陈述在 P1 p.8 明写；结构判据（部分等距 vs 等距、载体子空间）在 P3 Thm 1/2 已是定理。剩余增量只有显式 $\lambda$、预算判据、周期推论 | P1 Prop 4 + Thm 3 段（p.8）；P3 式 (1)（p.123）、Thm 1（p.126）、Thm 2（p.129） |
| **B1（= BND）** 无 $T$ 无关深度 | **中** | "深度必须随上下文增长"在 P1 的 $n\ge t$ 里已是正面定理；BND 的否定式与精确误差公式是新的，但现象不新 | P1 p.5 末句 |

**评级说明**
- 没有一行是"低"。原因不是本文弱，而是**四篇先行工作恰好压在本文三条 claim 的骨架位置上**：P1 同时覆盖 C2 的实现层与 C3 的定性层，P3 覆盖 C3 的结构层，P4 覆盖 C1 的机制层。
- C2 与 C3 判"高"的另一个理由：审稿人不需要读过全部文献，只要读过 P1 与 P3 就能提出有效质疑。这比"某处可能有先行工作"更危险。

---

## 2. 每行的一句话可辩护表述

> 规则：一句话必须包含 **(i) 对象**、**(ii) 与前作的差别**、**(iii) 可检验的落点**；不得出现"首次/新/novel/first"；不得用"我们发现"。

**C1**
> 在自核沿轨道变化（$\kappa_t$ 非常数）的因果核回归中，未归一化 CKD 拟合的是被 $\kappa_t$ 缩放的目标 $\kappa_tx_{t+1}$；本文给出该目标不可精确线性实现的显式见证（$9/7$），并证明源归一化轨迹与未归一化轨迹的权重满足 $L_{t,s}=(L^{(S)}_{t,s})^{s_\tau^2}$、预算分别为 $d/(1-\tau^2)$ 与 $e\,d/(1-\tau^2)$，因而二者不能用 $s_\tau^2$ 互换。

*为什么可辩护*：它不说"归一化改变目标"是发现（P1/P4 已有归一化机制），只说"给出见证与不可互换性"，而这两项在四篇中都没有。

**C2**
> 对二阶伴随族 $C=\begin{psmallmatrix}\tau(Q-I)&Q\\I&0\end{psmallmatrix}$ 与度量族 $G_\tau=\begin{psmallmatrix}I&\tau I\\\tau I&I\end{psmallmatrix}$，本文给出 $C^\top G_\tau C=G_\tau\iff A_2\in O(d),\ A_1=\tau(A_2-I)$ 对一切实 $\tau$ 的充要刻画，并据此构造逐层权重只依赖 $(d,\tau)$、对每个 $Q\in O(d)$ 通用、在每个 $T$ 上 $T$ 层精确终止的网络族。

*为什么可辩护*：它把落点从"双头构造"（P1 已有）移到"度量共享 + 充要刻画 + 族"，并明确"权重对 $Q$ 通用"而非"权重不依赖 $Q$"（后者 P1 更强）。**前提**：Thm 3 的充要性必须写全（双向），否则只剩"构造"，与 P1 无法区分。

**C3**
> 在 CKD 的因果核设定中，本文给出一个精确算例，使预测残差 $|r_t|\le12\cdot5^{-t}\to0$ 而算子误差 $\|E_t\|$ 单调下降到一个显式正数 $\lambda=0.4871488244\ldots$（$E_t\to\lambda w^\top$，$1\times2$），并把恢复的充要条件写成 $\Delta_{\mathrm{bud}}=0\iff\mathrm{ran}(W_g^\ast)\subseteq V$；据此得到伴随族周期轨道 $\Delta_{\mathrm{bud}}>0$ 的推论。

*为什么可辩护*：不声称发现"一致≠恢复"（P1/P3 已有），只声称"显式常数 + 充要判据 + 该族的周期推论"。**前提**：必须写清周期轨道在环境特征空间中**不线性稠密**，否则与 P3 的周期乘积压缩定理冲突。

**B1（BND）**
> 在 Theorem 6.1 自身的族内（$d=1$、$Q=I$、$|\tau|<1$、$G_\tau$-单位常值轨道、$v^0=0$、source-only 未归一化指数头），本文给出对每个固定 $\ell$、$T=\ell+2$ 时 $[v^{(\ell)}-v^\star]_T=(-1)^{\ell+1}a$ 的精确误差公式，故不存在与 $T$ 无关的深度能精确到达不动点；该结论只否定"精确到达"，不否定"任何固定深度预测都不一致"。

*为什么可辩护*：P1 的 $n\ge t$ 是正面陈述（深度足够即可），BND 是同一现象在本文族内的**精确化与否证形式**；把范围句写死是它可辩护的前提。

---

## 3. 正文禁用清单（与 Task C 的 §5 对齐并加严）

| 禁用 | 原因 | 替代表述 |
|---|---|---|
| first / novel / new / 首次 / 我们提出 | 无系统检索 | "本文给出……"、"本文的落点是……" |
| "我们发现预测一致不等于算子恢复" | P1 p.8、P3 Thm 1 已有 | "在本文的因果核设定中，可以构造……" |
| "双头构造是本文的关键" | P1 一层两头 | "双头是既有实现模板；本文的差别在度量共享" |
| "自核归一化是我们的贡献" | P1 Prop 2、P4 式 (3) | "沿用 Kaczmarz 自归一化步长" |
| "周期轨道永不恢复算子"（无条件） | 与 P3 周期定理表面冲突 | "在伴随族的周期轨道上（其张成不线性稠密），$\Delta_{\mathrm{bud}}>0$" |
| "Transformer 不能做算子恢复" | 过度外推 | 限定到本文族与本文判据 |
| 把 `fulltext_read` 写成 `yes` | 只读了 4 篇，未检索 | `partial`（四篇已读） |

---

## 4. 必须补读的全文（按优先级）

| 优先级 | 文献 | 为什么必须读全文 | 现在凭什么 |
|---|---|---|---|
| **P0** | Kwapień & Mycielski, *On the Kaczmarz algorithm of approximation in infinite-dimensional spaces*, Studia Math. 148 (2001) 75–86 | C3(d) 的周期/平稳结论直接建立在"谱测度奇异 $\Rightarrow$ 有效"上；不读无法判断"周期不恢复"是否为该定理的平凡推论 | 仅见 P3 §4 的转述与 P1 A.7 的引用 |
| **P0** | Kaczmarz 1937, Bull. Acad. Polon. Sci. Lett. A 35, 355–357 | 周期 + 线性稠密 $\Rightarrow$ 有效；这是 C3(d) 张力的另一半 | 仅见 P3 引言转述；题录未独立核验 |
| **P1** | Oveissi & Goel 2026, arXiv:2610.12353 | 摘要已明写 "a small prediction error does not imply parameter convergence"，是 C3 定性句在自适应控制中的同型陈述；需读全文确认其对象（参数估计 vs 算子）与条件 | 仅摘要（已登记 `cit_01M88MTKTGHHAGA7AM3Y0PG185`） |
| **P1** | Wang, Shi & Fox 2025, arXiv:2501.12352 | 把线性注意力/softmax 统一为 test-time regression，可能覆盖 C1 的"目标"框架与 C2 的实现视角 | 仅摘要（已登记 `cit_01M88MTKTMQPWY4T1AM4B1EDHG`） |
| **P2** | Sander et al. 2024 附录 A.3/A.5 | 若要主张"训练 vs 构造"，需确认 Prop 2/3/6 的最优解唯一性与 $H\ge d$ 的必要性 | 正文证明梗概已读 |
| **P2** | Zou et al. 2026 附录 A | Thm 1 三重等价的证明细节；确认无序列长度结论 | 正文已读 |

---

## 5. 检索缺口（本轮没做的检索）

| 缺口 | 检索式（建议） | 可能命中什么 |
|---|---|---|
| $G_\tau$ 等距 / companion 的优先权 | `"G-orthogonal" companion matrix`, `indefinite metric isometry companion`, `Krein space quadratic eigenvalue problem` | 若命中，C2 的几何一半降为"经典结果 + 应用" |
| 投影乘积的窗口压缩条件（PE-3） | `product of projections norm bound angle`, `uniformly ergodic projections product` | PE-3 充分性可能已有一般定理 |
| 系统辨识：预测误差 vs 参数收敛 | `prediction error does not imply parameter convergence`, `persistent excitation identifiability` | C3 定性句的教科书级来源 |
| 序列模型的 test-time regression | `test-time regression sequence models`, `online regression linear attention` | C1/C2 的统一框架 |
| 二阶/higher-order in-context | `second-order autoregressive in-context transformer`, `higher-order recurrence attention lifting` | C2 的"二阶"表述可能已被做过 |
| 中文文献 | 知网：`Kaczmarz 注意力`、`因果核回归 归一化` | 本轮完全未检索中文库 |

> 上述六项全部**未执行**。`limitations.md` §2 有完整的数据库与检索式记录；本表只是把它们提前到"与 novelty 直接相关"的粒度。

---

## 6. 一句话总结

本轮能守住的立场是：**"三个具体化"**（C3 的显式 $\lambda$ 与判据、C2 的 $G_\tau$ 充要刻画、C1 的 $9/7$ 见证与不可互换性），加上**一条边界**（BND 的精确误差公式）；**守不住**的是"双头构造""预测一致≠恢复""自核归一化"这三项——它们分别属于 P1、P1/P3、P1/P4。
