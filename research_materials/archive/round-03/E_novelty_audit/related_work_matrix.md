# E · 先行工作对照矩阵（novelty 定位审稿）

> Round 03 · P1 · Task E。交付目录 `results/E_novelty_audit/`。
> 冻结输入：`C_story_and_claims/{central_idea.md, claim_gate.csv, manuscript_outline.md, limitations.md, ledger_routing.csv}` + R02 `status_ledger.csv`（60 条，sha256 `a4508576…`）。
> **本文件不做优先权判断，不出现 first / novel / new / 「首次」**；四类标签只描述**逻辑关系**，`证据等级` 另行标注（见 §0.2）。

---

## 0. 阅读范围与标签口径

### 0.1 本轮实际读到哪一层

| 工作 | 读到哪一层 | 依据的副本 | 可核验页码 |
|---|---|---|---|
| Sander & Peyré, ICLR 2025 | **全文**（正文 1–10 页 + 附录 A.1–A.9 + 附录 B，20 页） | arXiv:2410.03011**v2**（2025-03-02），页眉 "Published as a conference paper at ICLR 2025" | 有（按 PDF 页 = 印刷页） |
| Sander, Giryes, Suzuki, Blondel, Peyré, ICML 2024 | **全文**（正文 1–9 页 + 附录 A，20 页） | arXiv:2402.05787v2（2024-06-05）；PMLR 235 页码 43235–43254 由 PMLR 页面 `citation_firstpage/lastpage` 核验 | 有 |
| Haller & Szwarc, Studia Math. 169 (2005) | **全文**（123–132 页，10 页） | IMPAN 官方 PDF（产品号 90175，DOI 由 Crossref 核验为 `10.4064/sm169-2-2`） | 有（印刷页 123–132） |
| Zou, Ren, Liu, arXiv 2605.08587 | **全文**（正文 1–6 页 + 附录 A，20 页） | arXiv:2605.08587v1（2026-05-09，"Preprint"） | 有 |

**证据等级的独立说明（必须与标签分列）**：以上四篇的全文是我从 arXiv / PMLR / IMPAN 的**出版方 PDF** 读取的；Worker Kit 的 `cite` 副本对这四篇只有题录与摘要（Haller–Szwarc 连摘要都没有，`copy: unavailable`），两次 `parse_document` 均在 300 s 内未返回。因此：
- 本文件中**逐字引文**的核对路径是"出版方 PDF + 页码"，**不是** Kit 存储副本；
- 提交结果里能挂 `cit_` 引文的只有各篇摘要句；
- 这一限制不改变"已读全文"的事实，但改变引文的可复核路径，须在 `limitations.md` 记录。

### 0.2 四类标签的口径（本轮冻结）

| 标签 | 判据 |
|---|---|
| **前作已有** | 前作已给出同型对象、同型假设与同型结论；本文若把它当贡献陈述，读者可指出"这是已知结果"。 |
| **直接推论** | 把前作的定理直接特化／代入本文对象即可得到，本文只做记号翻译与常数显式化。 |
| **条件下区别** | 前作与本文结论形式相近，但**假设不同且该差异是本文的实质内容**（如去掉单位范数、换度量、换对象）。 |
| **需继续检索** | 本轮四篇（及其直接引文）不足以判定；不排除其他文献群已覆盖。 |

> **注意**：`条件下区别` 不等于"本文更强"。它只表示"差别在假设上"，差别是否构成贡献由 `priority_notes.md` 的表述纪律决定。

---

## 1. 总览表（每篇一行）

| # | 工作 | 对象与假设 | 关键定理（准确内容） | 对应 claim_gate 行 | 四选一标签 | 真正增量（扣除前作后） |
|---|---|---|---|---|---|---|
| P1 | Sander & Peyré, ICLR 2025 | $x_{t+1}=f(x_t)$，$x_t\in S^{d-1}$，$f\in$ 向量值 RKHS；**A2** 三种实例：$k=\langle x,y\rangle$ 且 $f(x)=Wx,\ W\in O(d)$；$k=e^{\langle x,y\rangle}$ 且 $f(x)=\Omega x,\ \Omega\in O(d)$；或 $k=e^{\langle x,y\rangle}$ 且 $(x_t)$ 周期 | **Thm 1**（p.5）：存在**显式** attention-only、**一层两头**、因果 Transformer $T$，使 $\lim_t\lim_n\lVert M_n(x_{1:t})-x_{t+1}\rVert=0$；且 $N\in\{id,exp\}$ 时 $M_n=M$ 只要 $n\ge t$。**Prop 4**（p.8）：$W_t-W=-WP_1P_2\cdots P_t$。**Thm 2/3/4**：预测收敛（线性/指数核、周期）。 | **C2**（主）、**C3**、BND、C1（边缘） | **前作已有**（对 C2 的"实现"一半与 C3 的"定性"一半） | C2：只剩 $G_\tau$ 度量共享与 companion 等距；C3：只剩显式常数 $\lambda$ 与充要判据；C1：只剩 $\kappa_t$ 沿轨道变化（被其单位范数假设排除） |
| P2 | Sander et al., ICML 2024 | $s_{t+1}=Ws_t$，$W$ 取值于**交换**正交阵族 $C_O\subset O(d)$（或酉族）；一层线性多头 Transformer；总体损失的最小值刻画 | **Def 1**（p.4）：in-context AR 学习 = 先估 $W$ 再套预测映射。**Prop 3**（p.5）：酉情形零损失 $\theta^\ast$ 满足 $(B^\top A)_{ij}=0\ (i\ne j)$，即**头间正交**，且需 $H\ge d$。**Prop 6**（p.6）：正交情形 $H=\delta$ 个头足够，最优 in-context 映射 $\Gamma=\lambda^2$，预测映射 $\lambda^2\odot e_{T-1}=\lambda^T$，关键恒等式 $2\cos\theta\,R_\theta-I_2=R_{2\theta}$。 | **C2** | **条件下区别**（构造 vs 训练；但"两头 + 正交 $Q$ + 配对提升"三项属前作已有） | C2 的**显式常数权重**与**精确 $T$ 层终止**；P2 只刻画训练最优解，不给构造 |
| P3 | Haller & Szwarc, 2005 | Hilbert 空间单位向量序列 $\{e_n\}$；Kaczmarz $x_n=x_{n-1}+\langle x-x_{n-1},e_n\rangle e_n$ | **式 (1)**（p.123）：$x-x_n=P_nP_{n-1}\cdots P_1P_0x$；有效 $\iff$ 该乘积**强收敛到 0**。**Thm 1**（p.126）：有效 $\iff$ 线性稠密 **且** $U$ 是部分等距（$U^\ast U$ 为正交投影）。**Thm 2**（p.129）：强有效 $\iff U^\ast U=I$。**§4**（p.131）：平稳情形有效 $\iff$ 谱测度为 Lebesgue 或奇异。 | **C3** | **直接推论** | C3 的结构核心（预测收敛 ⟺ 部分等距；强收敛 ⟺ 等距；子空间载体条件）已在 P3；本文增量 = 移动目标 + 预算恒等式 + 显式 $\lambda$ + 伴随族周期推论 |
| P4 | Zou, Ren & Liu, 2026 | 线性注意力状态 $S_t\in\mathbb{R}^{d_k\times d_v}$；每 token 一个约束 $S^\top k_t=v_t$；delta-rule 写入 | **式 (2)/(3)**（p.3）：$S_t=\tilde S_{t-1}+k_t e_t^\top/\lVert k_t\rVert_2^2$，实用版 $\beta_t=\eta_t/(\lVert k_t\rVert_2^2+\varepsilon)$。**Thm 1**（p.4）：同一更新同时是正交投影、精确线搜索、归一化 SGD。**Prop 2**（p.4）：逐 token 残差收缩 $e_t^+=(1-\eta_t\lVert k_t\rVert^2/(\lVert k_t\rVert^2+\varepsilon))e_t$。 | **C1**（归一化机制）、C2（线性注意力一侧） | **条件下区别** | C1 的"自核/键范数归一化步长"= 前作已有；C1 的"归一化改变**目标**、两轨迹不可互换"未被 P4 触及 |

---

## 2. claim × 先行工作 覆盖矩阵（每格给标签与一句话依据）

| claim_gate 行 | P1 Sander–Peyré | P2 Sander 2024 | P3 Haller–Szwarc | P4 Zou 2026 |
|---|---|---|---|---|
| **C1** 目标与归一化 | **条件下区别**：P1 的 A2 明写 $\lVert x_t\rVert=1\Rightarrow k(x_t,x_t)=k(x_1,x_1)$（p.4），$\kappa_t$ 恒定，恰好把 C1 的问题排除；但 P1 Prop 2 的 $\eta^\star=1/k(x_1,x_1)$（p.7）就是自核归一化机制 | — 无对应（其一阶 AR + 交换正交阵设定不涉及源归一化） | — 无对应（无核、无 $\kappa_t$、无目标缩放） | **前作已有**（机制层）：$\beta_t=\eta_t/\lVert k_t\rVert^2$ 即 $\kappa_t^{-1}$；**条件下区别**（命题层）：P4 不讨论"目标被缩放" |
| **C2** 二阶动力学与共享几何 | **前作已有**（实现层）：显式一层两头（p.5, p.9, 附录 A.8 p.17–18）；高阶递推经 token 提升（p.4）；权重为固定矩阵、与序列隐参数无关；$n\ge t$ 精确（p.5）。**无覆盖**（几何层）：无 $G_\tau$、无 companion、无 $\tau$ 族 | **前作已有**（组件层）：头间正交（p.5）、$Q\in O(d)$ 交换族、配对 token $e_t=(0,s_t,s_{t-1})$（p.3）、二倍角恒等式（p.6）。**条件下区别**（整体）：其结果是**训练最优解**，不是构造 | — 无对应 | **条件下区别**：P4 是 rank-one delta 写入的**矩阵状态**，无 $G_\tau$、无二阶、无 $T$ 层终止 |
| **C3** 预测一致 ≠ 算子恢复 | **前作已有**（定性）：Prop 4（p.8）给出同一个算子误差递推；Thm 3 的证明段明写"预测收敛不蕴含 $W_t-W\to0$"（p.8）。**无覆盖**：显式 $\lambda>0$、充要判据、周期推论 | — 无对应（其设定下零预测损失与已知映射同时成立） | **直接推论**：式 (1) 就是 $E_t=E_0P_1\cdots P_t$；Thm 1/Thm 2 给出"有效 vs 强有效"两级判据，即"在数据张成上一致 vs 载体为全空间"。**无覆盖**：CKD 的移动目标与预算恒等式 | — 无对应（只有逐 token 收缩，无序列长度极限） |
| **BND** 无与 $T$ 无关的深度 | **条件下区别**：P1 证到 $n\ge t$ 时精确（p.5），即"深度至少等于上下文长度"的**正面**版本；P1 未给"任何固定深度都不行"的否定式与误差公式 | — 无对应 | — 无对应（其"有效"是 $n\to\infty$ 的极限，不讨论有限 $n$） | — 无对应 |

图例：`前作已有` = 该 claim 的核心在该篇里已有同型陈述；`直接推论` = 代入即得；`条件下区别` = 差别在假设/对象；`—` = 该篇无对应对象（不参与四选一）。

---

## 3. 逐篇详审

### 3.1 P1 · Sander & Peyré, *Towards Understanding the Universality of Transformers for Next-Token Prediction*, ICLR 2025

**题录（可核验）**：Michael E. Sander, Gabriel Peyré. ICLR 2025. arXiv:2410.03011（v2，2025-03-02），DOI `10.48550/arxiv.2410.03011`。20 页（正文 10 + 附录 9 + 附录 B）。

**假设的准确内容**
- **Assumption 1（p.4）**：序列 $x_{t+1}=f(x_t)$，$x_1\in S^{d-1}$，$f\in\mathcal H$（向量值 RKHS）。
- **Assumption 2（p.4）** 三实例：(1) $k_{id}=\langle x,y\rangle$，$f(x)=Wx$，$W\in O(d)$；(2) $k_{exp}=e^{\langle x,y\rangle}$，$f(x)=\Omega x$，$\Omega\in O(d)$；(3) $k=k_{exp}$，$(x_t)$ 周期且 $x_t\in S^{d-1}$。
- **关键假设句（p.4）**："because $\lVert x_t\rVert=1$, one has $k(x_t,x_t)=k(x_1,x_1)$ for all $t$." — 自核沿轨道**恒定**。这是 C1 的整个问题被排除的地方。
- **高阶递推（p.4）**："Note that although we focus on first-order recursions here, higher-order recursions can be considered by embedding tokens in a higher-dimensional space." 随后给出 $y_t=(x_t,\dots,x_{t-\tau})$。**C2 的"配对提升"在这一句里已被点名**（但不是定理，只是"can be considered"）。

**定理的准确内容**
- **Theorem 1（p.5）**：对 A2 每个实例，存在 attention-only、**一层、两头**、因果 Transformer $T$（归一化 $N$），使 $M_n(x_{1:t})$ 随 $n$ 指数收敛；$M=\lim_n M_n$ 满足 $\lim_t(M(x_{1:t})-x_{t+1})=0$。末句："when $N=id$ or $N=exp$, we have $M_n(x_{1:t})=M(x_{1:t})$ as long as $n\ge t$."
- **Proposition 4（p.8）**："For all $t\ge1$, we have $W_t-W=-WP_1P_2\cdots P_t$." — 与 CKD 的 $E_t=E_{t-1}P_t$ 是同一个递推。
- **Theorem 2/3/4（p.8）**：$k_{id}$ 线性情形指数收敛；$k_{exp}$ 线性情形 $(W_t^\ast-W^\ast)x\to0$ 且 $u_t^\star-x_{t+1}\to0$；周期情形指数收敛。
- **Prop 5 + 附录 A.8（p.9, p.17–18）**：两个头分别承担 $\sum_s A_{t,s}u_s$ 与 $\sum_s A_{t,s}x_{s+1}$ 两项。这正是 CKD"双头"的同一分工。
- **A.7（p.17）**：周期情形的证明引用 "Rainis Haller (2005), page 2" 的 $\sup_\nu\|\Pi\nu\|<1$。**P1 与 P3 是直系**：P1 的周期定理建立在 P3 的周期乘积压缩上。

**对应 claim 与差异**
- **C2**：实现层 = **前作已有**。差异只剩两点：(i) P1 的核是欧氏内积，没有 $G_\tau$ 度量；(ii) P1 的"同一个 $T$ 适用所有 $W/\Omega$"已包含"权重与隐参数无关"，所以 C2 不能把"权重不依赖 $Q$"单独当贡献——必须把落点放在**度量族 $G_\tau$ 使二阶 pair 的注意力核本身对 $Q$ 不变**。
- **C3**：定性 = **前作已有**。p.8 的句子已经把"预测收敛不蕴含算子强收敛"写死。差异只剩：显式 $\lambda=0.4871\ldots$、预算恒等式 $\lambda^2=\Delta_{\mathrm{bud}}$、充要判据 $\mathrm{ran}(W_g^\ast)\subseteq V$、周期轨道推论。
- **BND**：$n\ge t$ 的精确性是 BND 的正面镜像（"深度必须随上下文增长"）。差异：BND 是**否定式 + 精确误差公式** $(-1)^{\ell+1}a\binom{T-2}{\ell}$，P1 没有。
- **C1**：**条件下区别**。P1 的 $\kappa_t$ 恒定假设恰好删掉了 C1 的全部内容；C1 的合法增量是"该假设不可去掉，并给出见证"。

**可能被覆盖的贡献（若按现稿写法）**
1. "双头、每层一步、$T$ 层精确终止"——P1 全有（$n\ge t$）。
2. "权重不依赖隐参数"——P1 的构造矩阵是固定的。
3. "预测一致不蕴含算子恢复"——P1 明写。

---

### 3.2 P2 · Sander, Giryes, Suzuki, Blondel, Peyré, *How do Transformers Perform In-Context Autoregressive Learning?*, ICML 2024

**题录（可核验）**：PMLR 235:43235–43254（2024），arXiv:2402.05787，DOI `10.48550/arxiv.2402.05787`。

**假设的准确内容**
- **设定（p.3）**：$s_{t+1}=Ws_t$，$s_1=\mathbf 1_d$；$W$ 均匀取自**交换**正交阵子集 $C_O\subset O(d)$（或酉族 $C_U$）。
- **模型（p.3）**：一层线性多头注意力，$A^h_{t,t'}=P_{t,t'}\langle W_Q^h e_t,W_K^h e_{t'}\rangle$，可训练位置编码 $P$。
- **Definition 1（p.4）**：in-context AR 学习 = 先由 $\Gamma$ 估 $W$（或 $W$ 的幂），再用 $\psi$ 预测。
- **增广 token（p.3）**：§4 用 $e_t:=(0,s_t,s_{t-1})$。**配对提升在这里也是既有做法。**

**定理的准确内容**
- **Prop 3（p.5，酉情形）**：任何零损失 $\theta^\ast$ 满足 $P^\ast_{T-1,t}=0\ (t\ne T)$、$(B^{\ast\top}A^\ast)_{ii}=1$、$(B^{\ast\top}A^\ast)_{ij}=0\ (i\ne j)$，故 $H\ge d$；并明写"The equality $(B^\top A)_{ij}=0$ for $i\ne j$ corresponds to an **orthogonality property between heads**."
- **Prop 6（p.6，正交情形）**：$H=\delta$ 个头足够；最优 in-context 映射 $\Gamma_{\theta^\ast}(e_{1:T})=\lambda^2$，预测映射 $\psi=\lambda^2\odot e_{T-1}=\lambda^T$；关键恒等式 "$2\cos\theta R_\theta-I_2=R_{2\theta}$"。
- 注意：这些是**训练损失最小点**的刻画，不是构造。

**对应 claim 与差异**
- **C2**：标签 **条件下区别**（构造 vs 训练），但必须承认三项组件是前作已有：两头/多头正交结构、正交 $Q$ 族、配对 token。二倍角恒等式是"两步 = 一次旋转加倍"，与 companion 的二阶关系同源，审稿人可能直接类比。
- **增量**：P2 的最优解依赖 $d$ 个头、且 $\Gamma$ 是**训练得到**；C2 是**显式常数权重 + 对每个 $T$ 一个 $T$ 层网络 + 精确终止**。这一条差别是真实的，但它是"构造 vs 训练"，不是新几何。

---

### 3.3 P3 · Haller & Szwarc, *Kaczmarz algorithm in Hilbert space*, Studia Math. 169 (2005) 123–132

**题录（可核验）**：Rainis Haller, Ryszard Szwarc. Studia Mathematica 169(2):123–132, 2005. DOI `10.4064/sm169-2-2`（Crossref 核验）。

**假设与结果的准确内容**
- **对象（p.123）**：单位向量 $\{e_n\}_{n\ge0}\subset\mathcal H$；$x_n=x_{n-1}+\langle x-x_{n-1},e_n\rangle e_n$；称 $\{e_n\}$ **有效（effective）** 若 $x_n\to x$ 对任意 $x$ 成立。
- **式 (1)（p.123）**：$x-x_n=P_nP_{n-1}\cdots P_1P_0x$；"the sequence $\{e_n\}$ is effective if and only if the operators $P_nP_{n-1}\cdots P_1P_0$ tend to zero strongly." — **这就是 CKD 的 $E_t=E_0P_1\cdots P_t$，逐字同型**。
- **能量恒等式（p.124）**：$\|x\|^2-\lim\|x-x_n\|^2=\sum_n|\langle x,g_n\rangle|^2$；有效 $\iff\{g_n\}$ 是常数 1 的紧框架。C1 的"投影能量恒等式"属这一族。
- **Theorem 1（p.126）**："The sequence $\{e_n\}$ is effective if and only if it is linearly dense and $U$ is a partial isometry, i.e. $U^\ast U$ is an orthogonal projection."
- **Definition 1 + Theorem 2（p.129）**：强有效（去掉任意有限项仍有效）$\iff U^\ast U=I$。
- **§4（p.131）**：平稳情形 $a_n=\int z^n d\mu$，有效 $\iff\mu$ 为 Lebesgue 或奇异（Kwapień–Mycielski）。
- **周期情形**：Kaczmarz 1937 的有限维周期 + 线性稠密 $\Rightarrow$ 有效；P3 引言复述并推广。

**对应 claim 与差异 —— 这是本轮最重要的判定**
- **C3 = 直接推论**。理由：C3 的两级结构（"残差/重构收敛"vs"算子/载体恢复"）在 P3 已经是**定理形式**：Thm 1 说有效 $\iff$ $U$ 部分等距（不是等距）；Thm 2 说更强结论需要 $U^\ast U=I$。CKD 的 $\mathrm{ran}(W_g^\ast)\subseteq V$ 是同一类**载体子空间包含条件**的有限维翻译；"周期轨道不恢复"是"序列不线性稠密 $\Rightarrow$ 只在闭张成上有效"的直接特化。
- **真正增量**（三处，均需在正文显式写出，否则会被读成 P3 的改写）：
  1. **移动目标**：P3 重构固定 $x$；CKD 的 $r_t=y_t-W_{t-1}p_t$ 是逐步预测误差，$\|\cdot\|$ 的对象不同；
  2. **预算恒等式**：$\lambda^2=\|W_\star\|^2-\sum_t r_t^2/\|p_t\|^2$ 把失败量写成可计算量（P3 无此等式）；
  3. **显式常数**：$\lambda=0.4871488244\ldots$ 与 $364/(545\sqrt2)$ 下界（P3 无常数）。
- **必须解释的张力（写进正文，否则是致命漏洞）**：P3 的周期定理说周期 + 线性稠密时 $\|P_{N-1}\cdots P_0\|<1$，乘积指数衰减，**算子误差会趋于 0**。而 C3(d) 说"周期轨道永不恢复算子"。两者只能靠**线性稠密假设失效**来调和：CKD 的周期轨道只张成有限维 $V$，$V\cap H_1=\{0\}$，在环境空间 $\mathcal H$ 中不线性稠密。正文必须把这句话写出来，并引用 P3 Thm 1 的"linearly dense"前提；否则审稿人会直接引用 P3 判 C3(d) 为错。

---

### 3.4 P4 · Zou, Ren & Liu, *Kaczmarz Linear Attention*, arXiv 2605.08587 (2026)

**题录（可核验）**：Jiaxuan Zou, Ruifeng Ren, Yong Liu. arXiv:2605.08587v1，2026-05-09，DOI `10.48550/arxiv.2605.08587`；标注 "Preprint"。3 位作者，单位西安交大 / 人大。

**假设与结果的准确内容**
- **对象（p.2–3）**：状态 $S_t\in\mathbb{R}^{d_k\times d_v}$；约束 $S^\top k_t=v_t$；$S_t=\tilde S_{t-1}+\beta_t k_t e_t^\top$，$\tilde S_{t-1}=\alpha_t S_{t-1}$。
- **式 (2)（p.3）**：精确投影 $S_t=\tilde S_{t-1}+k_te_t^\top/\lVert k_t\rVert_2^2$；式 (3)：$\beta_t=\eta_t/(\lVert k_t\rVert_2^2+\varepsilon)$。
- **Theorem 1（p.4）**：该更新同时是 (i) Frobenius 范数下到约束集的正交投影、(ii) 沿线方向的精确极小、(iii) 归一化 SGD。
- **Prop 2（p.4）**：逐 token 残差收缩，$e_t^+=(1-\eta_t\lVert k_t\rVert^2/(\lVert k_t\rVert^2+\varepsilon))e_t$。
- **范围（p.2）**："Thus KLA changes the coefficient, not the architecture." 全文无序列长度极限、无算子恢复、无二阶动力学。

**对应 claim 与差异**
- **C1**：**条件下区别**（机制 = 前作已有）。$\beta_t=\eta_t/\lVert k_t\rVert^2$ 与 CKD 的 $\kappa_t^{-1}=1/K(p_t,p_t)$ 是同一个 Kaczmarz 步长；因此"用自核/键范数归一化"本身不能当贡献。C1 的合法内容只能是"归一化改变的是**目标**"（$y_t$ vs $\kappa_tx_{t+1}$）与"两条轨迹不可用 $s_\tau^2$ 互换"。
- **C2**：**条件下区别**。P4 的状态是 rank-one 外积记忆，CKD 的行向量 $W_t$ 是对增长设计矩阵 $A$ 的行作用；两者在"每步一次投影"上同构，在"$\phi(p_t)$ 特征 + 因果核矩阵"上不同。P4 无 $G_\tau$、无二阶、无 $T$ 层终止。
- **对问题 (d) 的回答**：**差别不只是条件性**，理由见 §4(d)。

---

## 4. 四个重点判断（规范 §4 Task E 的四问）

### (a) "Transformer 实现算法 / 线性注意力"是否已覆盖 C2 的双头构造与"权重不依赖 Q"？

**是，覆盖了大部分。** 具体到三项：
1. **双头**：P1 Prop 5 与附录 A.8（p.9, p.17–18）的两个头分别实现 $\sum_sA_{t,s}u_s$ 与 $\sum_sA_{t,s}x_{s+1}$；定理陈述本身写 "one-layer, two-head"。
2. **权重与隐参数无关**：P1 Thm 1 的 $W_Q,W_K,W_V$ 是显式固定矩阵（p.5），对全部 $W\in O(d)$ / $\Omega\in O(d)$ 通用。这比"不依赖 $Q$"更强。
3. **精确深度**：P1 已有 "$M_n=M$ as long as $n\ge t$"（$N=id,exp$）。
4. **头间正交**：P2 Prop 3/6（p.5–6）把"多头"与"正交 $Q$"绑在一起。

**未被覆盖的只剩**：$G_\tau$ 度量使**二阶 pair** 的注意力核 $e^{p_t^\top G_\tau p_s}$ 本身对 $Q$ 不变，以及 $C^\top G_\tau C=G_\tau\iff A_2\in O(d),A_1=\tau(A_2-I)$ 的充要刻画。**结论：C2 的表述必须从"双头构造"移到"度量共享 + 族而非单网络"，否则与 P1 无法区分。**

### (b) Kaczmarz 文献是否已覆盖 C3 的"预测一致但不恢复算子"？

**覆盖了定性核心，未覆盖定量与判据。**
- P3 式 (1) 与 CKD 的 $E_t=E_0P_1\cdots P_t$ 同型；P3 Thm 1/Thm 2 给出"有效 ⟺ 部分等距；强有效 ⟺ 等距"——这正是"在数据张成上一致 ≠ 载体/算子完全恢复"的抽象版。
- P1 p.8 明写预测收敛不蕴含 $W_t-W\to0$。
- **未被覆盖**：(i) 显式 $\lambda>0$ 与下界；(ii) 充要判据 $\Delta_{\mathrm{bud}}=0\iff\mathrm{ran}(W_g^\ast)\subseteq V$；(iii) 伴随族周期轨道 $\Delta_{\mathrm{bud}}>0$。
- **风险**：C3 的三条里，(c) 的"并存"与 (d) 的"判据"在结构上都是 P3 的推论；只有"显式常数 + 具体族"是新的。**C3 不能写成"我们发现预测一致不等于算子恢复"。**

### (c) 二阶 companion 等距 / 共享 $G_\tau$ 是否被 P3 或 P1/P2 覆盖？

**没有。**
- P3 完全在 Hilbert 空间的投影序列层面：无 companion、无 $G_\tau$、无 $\tau$ 参数族、无核。
- P1 的核是欧氏 $\langle x,y\rangle$ 或 $e^{\langle x,y\rangle}$；P2 的 $2\cos\theta R_\theta-I_2=R_{2\theta}$ 是 2×2 旋转的二倍角恒等式，形式上最接近，但它是**训练得到的 in-context 映射**，不是 $d$ 维 companion 对不定度量的等距刻画。
- **但**：$C^\top G_\tau C=G_\tau$ 这类"不定度量下的等距/正交矩阵"是 Krein 空间与二次特征值问题的经典对象；本轮未检索该文献群，故 C2 的几何一半标 **需继续检索**，不能标"前作已有"，也不能标"未被覆盖"。

### (d) Zou et al. 2026 与 CKD 的差别是否只是条件性？

**不是。** 三处结构差异：
1. **对象**：P4 是固定形状矩阵状态的 rank-one 编辑（$S_t\in\mathbb{R}^{d_k\times d_v}$，约束 $S^\top k_t=v_t$）；CKD 是对增长因果设计矩阵 $A$ 的行作用（$W_t$ 为行向量，$\kappa_t=K(p_t,p_t)$）。前者是"在线记忆编辑"，后者是"因果核回归的增量解"。
2. **归一化的对象**：P4 归一化**键**（$\lVert k_t\rVert^2$，回归量）；CKD 归一化**源 token 的自核**（$\kappa_t$，标签侧）。$\kappa_t$ 随轨道变化正是 C1 的整个内容；P4 的 $k_t$ 不携带"目标被缩放"的问题。
3. **结论范围**：P4 只有逐 token 残差收缩（Prop 2），无序列长度极限、无算子恢复、无二阶动力学；C2/C3 完全在 P4 的适用范围之外。
**但**：$\beta_t=\eta_t/\lVert k_t\rVert^2$ 这一 Kaczmarz 步长本身是 P4 的内容，CKD 不能把"自核归一化"当贡献。

---

## 5. 三类清单

### 5.1 可能被前作覆盖的贡献（按风险排序）

| 现稿表述 | 覆盖它的前作 | 覆盖位置 | 处置 |
|---|---|---|---|
| "双头、每层一步 CKD、$T$ 层精确终止" | P1 | Thm 1（p.5）、Prop 5 + A.8（p.9, p.17–18） | 改为"在 $G_\tau$ 度量下、对 $Q$ 族共享权重"的表述；把"双头"降为实现细节 |
| "权重不依赖 $Q$" | P1 | Thm 1 的显式矩阵（p.5） | 改为"同一组权重服务**整个 $Q$ 族**，因为 $C$ 是 $G_\tau$ 等距" |
| "预测一致不蕴含算子恢复" | P1、P3 | P1 p.8；P3 式 (1)、Thm 1/2（p.123, 126, 129） | 改为"给出显式 $\lambda$ 与充要判据"; 现象句降为背景 |
| "自核/键范数归一化" | P1、P4 | P1 Prop 2（p.7）；P4 式 (3)/Thm 1（p.3–4） | 不作贡献陈述；只作机制引用 |
| "深度必须随上下文增长" | P1 | $n\ge t$（p.5） | BND 改为"精确误差公式 + 族边界"，不作现象陈述 |
| "高阶递推可经配对提升为一阶" | P1 | p.4 的 "can be considered" | 不作贡献；引用为已知 |

### 5.2 只是条件性扩展的部分

| 部分 | 为什么是条件性扩展 | 建议表述 |
|---|---|---|
| C1 的"源归一化改变目标" | 把 P1 的单位范数假设去掉后，"$\kappa_t$ 变化 $\Rightarrow$ 目标被缩放"是直接推论 | 贡献落在"该假设不可去掉，$9/7$ 是见证"与"两轨迹不可用 $s_\tau^2$ 互换" |
| C2 的"$Q$ 族共享权重" | 若 Thm 3 是经典等距结果，则 C2 = 经典线性代数 + P1 构造 | 必须把 Thm 3 的**充要性**与 $\lVert W_g\rVert_{\\mathrm{HS}}^2=d/(1-\tau^2)$ 的 $Q$ 无关性写成可检验断言 |
| C3 的"周期轨道不恢复" | 是 P3"非线形稠密 $\Rightarrow$ 只在闭张成上有效"的特化 | 必须写出周期轨道的 $V$ 不线性稠密，并引用 P3 Thm 1 的前提 |
| BND 的"无 $T$ 无关深度" | P1 的 $n\ge t$ 已是同一现象 | 贡献落在精确误差公式与"族 vs 单网络"的量词 |

### 5.3 必须补读 / 补检的文献（我未读全文或未检索的）

| 项 | 为什么必须 | 状态 |
|---|---|---|
| Kwapień & Mycielski, Studia Math. 148 (2001) 75–86 | P3 §4 的平稳刻画来源；C3(d) 的周期结论依赖其"奇异谱测度 $\Rightarrow$ 有效" | **未读全文**（仅见 P3 转述） |
| Kaczmarz 1937（Bull. Acad. Polon. Sci. Lett. A 35, 355–357） | 周期 + 线性稠密 $\Rightarrow$ 有效；C3(d) 的张力必须用它说清 | **未读原文**（仅见 P3 转述） |
| Krein 空间 / 不定度量下的 companion 等距 | $C^\top G_\tau C=G_\tau$ 的优先权 | **未检索** |
| 系统辨识："prediction error 小 $\ne$ 参数收敛" | C3 的定性句在自适应控制里是常识级陈述 | **仅摘要级**：Oveissi & Goel 2026（arXiv:2610.12353）摘要明写 "a small prediction error does not imply parameter convergence"；未读全文 |
| test-time regression（Wang, Shi, Fox 2025, arXiv:2501.12352） | 把线性注意力/softmax 统一为回归，可能覆盖 C1 的"目标"框架与 C2 的实现视角 | **仅摘要级**，未读全文 |
| P2 附录 A.3/A.5 的证明细节 | 若要主张"训练 vs 构造"，需确认其最优解的唯一性与 $H\ge d$ 的必要性 | 正文证明梗概已读，附录细节未逐行读 |
| P4 附录 A 的证明 | Thm 1 的三重等价 | 正文已读，附录未逐行读 |

---

## 6. 一句话结论

四篇中，**P1 覆盖 C2 的实现层与 C3 的定性层，P3 覆盖 C3 的结构核心，P4 覆盖 C1 的归一化机制**；唯一没被这四篇触及的是 **$G_\tau$ 共享几何（C2 的几何一半）**，而它的优先权仍未检索。因此本轮的可辩护增量是"三个具体化"（显式 $\lambda$、充要判据、$G_\tau$ 等距的充要刻画），不是"三个发现"。
