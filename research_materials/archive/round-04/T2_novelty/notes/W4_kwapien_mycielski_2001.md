# W4 · Kwapień & Mycielski (Studia Math. 148, 2001) — 全文证据笔记

## 0. 题录与阅读深度

- Stanisław Kwapień, Jan Mycielski, *On the Kaczmarz algorithm of approximation in infinite-dimensional spaces*, **Studia Mathematica 148(1) (2001), 75–86**.
- DOI `10.4064/sm148-1-7`（Crossref 核验）；IMPAN 官方 PDF（产品号 90510）。
- **阅读深度：全文**（12 页，pp.75–86，含证明）。页码 = 印刷页。
- **勘误**：Kwapień & Mycielski, *Erratum*, Studia Math. **176(1) (2006), 93**, DOI `10.4064/sm176-1-7`（已读全文）。勘误只修正 **§4 中 Proposition 2（Banach 空间 $C(\mathbb T)$ 情形）的证明**（p.83），**不影响 Theorem 2（p.81，平稳序列刻画）**，也不影响 §1 的恒等式。本稿引用的正是 Theorem 2 与 §1，故不受影响。这一点必须写进正文的引用管理（否则第三方复核会以为引了有错版本）。

## 1. 设定（pp.75–77）

Banach 空间版本：$(e_k,f_k)$，$f_k(e_k)=1$；Hilbert 空间取 $e_k=f_k$，于是 **$\|e_k\|=1$**。迭代 $x_0=0$，$x_n=x_{n-1}+f_n(x-x_{n-1})e_n$。

## 2. 逐条结果（精确内容 + 页码）

**式 (1.0)（p.77）**：$x-K_n(x)=P_nP_{n-1}\cdots P_1(x)$，$P_k=\mathrm{Id}-e_k\otimes f_k$。

**式 (1.1)–(1.2)（p.77）**：有效 $\iff$ $\|P_n\cdots P_1\|\le C$ 且 $P_n\cdots P_1(x)\to0$ 在一个线性稠密子集上。

**能量恒等式（p.77）**："$\|x-x_n\|^2=\|x\|^2-(|g_1(x)|^2+\dots+|g_n(x)|^2)$。Therefore the sequence $\{e_k\}$ is effective in the Hilbert space $X$ if and only if the associated sequence $\{g_k\}$ satisfies $\|x\|^2=\sum_{k=1}^\infty|\langle x,g_k\rangle|^2$ for all $x\in X$."

**Proposition 1（p.79）**：$(P_k)$ i.i.d. 随机正交投影，$R=\mathbb E(\mathrm{Id}-P_1)$ 核算子且严格正，则 $Q_n=P_n\cdots P_1\to0$ 强算子拓扑 a.s.

**Theorem 1（p.79）**：可分 Hilbert 空间、支撑线性稠密的概率测度 ⇒ 随机序列 a.s. 有效。

**Corollary 2（p.80）**：任何线性稠密的单位向量序列都有有效子序列。

**Theorem 2（p.81）**："A stationary sequence of unit vectors which is linearly dense in a Hilbert space is effective if and only if its spectral measure either coincides with the normalized Lebesgue measure or is singular with respect to Lebesgue measure."

**Remark 2（p.83）**：平稳序列谱测度奇异时，有显式预测公式 $e_{m+1}=-\sum_{l=-\infty}^{m}c_{m+1-l}e_l$。

## 3. 与本稿的关系

### 3.1 对 C3（核心）
- 本稿的"预算恒等式" $\lambda^2=\|W_g\|_{\mathrm{HS}}^2-\sum_t r_t^2/\kappa_t$ **就是 p.77 的能量恒等式**，取 $x=W_g$、$e_t=\varphi(p_t)/\sqrt{\kappa_t}$。
- 本稿的"预测一致（$r_t\to0$）但算子不恢复（$\|E_t\|\to\lambda>0$）"就是 p.77 的"$\sum|\langle x,g_k\rangle|^2<\|x\|^2$"，即能量没有全部被吸收。
- 平稳刻画（Thm 2，p.81）与本稿的周期轨道**不是同一情形**：CKD 的轨道特征是有限周期序列，其 Gram/谱测度是离散的，落在"奇异"一侧——但 Thm 2 的前提是**线性稠密**；CKD 的 $V$ 有限维，不线性稠密，因此不能直接引用 Thm 2 得"不恢复"，只能引 Thm 1 的"linearly dense"前提来说明"不有效"。**这个区别必须在正文写清楚。**

### 3.2 对 C1
- K–M 的 $f_k(e_k)=1$ 出现在 **p.75**（引言）并在 **p.77**（§1 开头）重述；p.76 讨论的是 Hilbert 情形 $e_k=f_k$ 与随机化动机，没有该式。Hilbert 情形 $\|e_k\|=1$（p.77）是**全篇的归一化假设**。（按 T1REV S-03 更正页码。）
- raw CKD 的 $A_{t,s}=K(p_t,p_s)$ 对应 $f_t(e_t)=\kappa_t\ne1$；它的固定点不是 K–M 意义下的 Kaczmarz 固定点。
- 因此 C1 的精确表述可以是：**"源归一化 = 恢复 Kaczmarz 定理的标准假设 $f_k(e_k)=1$；未归一化 CKD 落在该定理之外，其固定点拟合的是 $\kappa_t y_t$。"** 这是一个准确的定位，但也说明它不是一个新定理。

### 3.3 对 C2 / BND
- 无对应对象（K–M 无核、无二阶、无有限深度）。

## 4. 覆盖 / 不覆盖

| 本稿分句 | K–M 对应 | 页码 |
|---|---|---|
| 预算恒等式 | 能量恒等式 | p.77 |
| 残差趋零但算子不恢复 | $\sum|\langle x,g_k\rangle|^2<\|x\|^2$ | p.77 |
| 周期轨道不恢复 | **不直接**：Thm 2 要求线性稠密 | p.81 |
| 源归一化 | 假设 $f_k(e_k)=1$ / $\|e_k\|=1$ | p.75 / p.77 |

## 5. 标签约束

- C3 的定量核心（$\lambda^2=\Delta_{\mathrm{bud}}$）是 K–M p.77 的直接特化 → `known`。
- C1 的归一化是 K–M 的假设本身 → `direct_corollary`（"恢复假设"不是新定理）。
- 不能把"Kaczmarz 能量恒等式"当作本文贡献；只能作为工具引用，并明确给出 $x=W_g$ 的翻译。
