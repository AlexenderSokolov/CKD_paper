# W3 · Haller & Szwarc (Studia Math. 169, 2005) — 全文证据笔记

## 0. 题录与阅读深度

- Rainis Haller, Ryszard Szwarc, *Kaczmarz algorithm in Hilbert space*, **Studia Mathematica 169(2) (2005), 123–132**.
- DOI `10.4064/sm169-2-2`（Crossref 核验）；IMPAN 官方 PDF（产品号 90175）。
- **阅读深度：全文**（10 页，pp.123–132 逐页读完，含全部证明）。页码 = 印刷页（PDF 页与印刷页一一对应）。

## 1. 设定（p.123）

$\{e_n\}_{n\ge0}\subset\mathcal H$ 是**单位向量**序列。Kaczmarz：
$$x_0=\langle x,e_0\rangle e_0,\qquad x_n=x_{n-1}+\langle x-x_{n-1},e_n\rangle e_n .$$
称 $\{e_n\}$ **有效（effective）** 若 $x_n\to x$ 对任意 $x\in\mathcal H$ 成立。

> **关键**：单位向量假设在 p.123 第一行；$\langle e_n,e_n\rangle=1$ 是后面所有投影 $P_n=I-e_ne_n^\ast$ 正交性的来源。

## 2. 逐条定理（精确内容 + 页码）

**式 (1)（p.123）**
$$x-x_n=P_nP_{n-1}\cdots P_1P_0x,\qquad P_n=\text{onto } e_n^\perp .$$
原文："Therefore the sequence $\{e_n\}$ is effective if and only if the operators $P_nP_{n-1}\cdots P_1P_0$ tend to zero strongly."

**能量恒等式（p.124）**：由 $\|x-x_{n-1}\|^2=\|x-x_n\|^2+|\langle x,g_n\rangle|^2$ 求和得
$$\|x\|^2-\lim_n\|x-x_n\|^2=\sum_{n=0}^\infty |\langle x,g_n\rangle|^2 .$$
原文："Therefore the sequence $\{e_n\}$ is effective if and only if [上式对所有 $x$ 成立]。This equation means that $\{g_n\}$ is a tight frame with constant 1."

**Theorem 1（p.126）**："The sequence $\{e_n\}_{n=0}^\infty$ is effective if and only if it is linearly dense and $U$ is a partial isometry, i.e. $U^\ast U$ is an orthogonal projection."
（$U$ 是由 Gram 矩阵 $M$ 定义的严格下三角矩阵，$(I+M)^{-1}=I+U$，$m_{ij}=\langle e_i,e_j\rangle$。）

**Definition 1 + Theorem 2（pp.129–130）**：**强有效**（删去任意有限项仍有效）$\iff U^\ast U=I$。原文（p.129）："Assume the sequence $\{e_n\}$ is linearly dense in a Hilbert space $\mathcal H$. Then $\{e_n\}$ is strongly effective if and only if $U^\ast U=I$."

**Theorem 3（pp.130–131）**：若 $U^\ast U=I$，则对任意 $j$，$\sum_{i=0}^\infty |\langle e_i,e_j\rangle|^2=\infty$。

**§4 平稳情形（p.131）**："Kwapień and Mycielski showed that the sequence $\{e_n\}$ is effective if and only if either $\mu$ is the Lebesgue measure (orthogonal case) or it is singular with respect to the Lebesgue measure."（重证 K–M 的定理，用 Thm 1。）

**§1 引述的 Kaczmarz 1937 定理（p.123）**："if $\dim\mathcal H<\infty$ and the sequence $\{e_n\}$ is linearly dense and periodic then it is effective."

## 3. 与本稿 C3 的逐项对应

本稿 C3 的递推是 $E_t=E_{t-1}P_t$，$E_t=W_g-W_t\in\mathbb R^{d\times\mathcal H}$（HS 算子），$P_t=I-u_tu_t^\top$，$u_t=\varphi(p_t)/\sqrt{\kappa_t}$。**这与式 (1) 是同一个式子**，取 $\mathcal H'=$ Hilbert–Schmidt 空间、$x=W_g$、$e_t=u_t$：

$$W_g-W_t = W_g\,P_1P_2\cdots P_t \quad\Longleftrightarrow\quad x-x_n=P_n\cdots P_1x .$$

因此：

| C3 的分句 | H–S 的对应 | 页码 |
|---|---|---|
| $r_t\to0$（预测残差趋零） | $\|x-x_{t-1}\|^2-\|x-x_t\|^2=|\langle x,g_t\rangle|^2$ 的望远镜 | p.124 |
| $\lambda^2=\|W_g\|^2-\sum_t r_t^2/\kappa_t$（预算恒等式） | 能量恒等式 $\|x\|^2-\lim\|x-x_n\|^2=\sum|\langle x,g_n\rangle|^2$ | p.124 |
| $\Delta_{\mathrm{bud}}=0\iff\mathrm{ran}(W_g^\ast)\subseteq V$ | "effective" 需要**线性稠密** + 部分等距；非稠密时只在闭张成上一致 | Thm 1, p.126 |
| 周期轨道不恢复算子 | 非线形稠密 ⇒ 对张成外的 $x$ 不有效；强有效 $\iff U^\ast U=I$ | Thm 1 p.126, Thm 2 p.129 |
| $\|E_t\|\downarrow\lambda>0$ | $\lim\|x-x_n\|>0$ 的具体取值（无一般公式，需算例） | p.124 |

**结论**：C3 的**结构核心、判据、预算恒等式**都在 H–S 里以定理形式存在；本稿只多出 (i) 把 $x$ 取成 $W_g$（HS 算子）这一步翻译，(ii) 一条具体 AR(2) 轨道上的数值常数 $\lambda$，(iii) $V\cap H_1=\{0\}$ 的指数核引理。

## 4. 本稿必须回应的张力（否则被判错）

H–S 的**周期**结果（p.123 引 Kaczmarz 1937；p.131 §4）说：有限维 + 周期 + 线性稠密 ⇒ 有效，即乘积**指数衰减到 0**，算子误差趋零。而 C3(d) 说"伴随族周期轨道永不恢复算子"。两者只能靠**线性稠密假设失效**来调和：CKD 的周期轨道只张成有限维 $V$，在无穷维特征空间 $\mathcal H$ 中不线性稠密，且 $\mathrm{ran}(W_g^\ast)\subseteq H_1$ 而 $V\cap H_1=\{0\}$。

正文必须写出这一句并引 Thm 1 的 "linearly dense" 前提，否则审稿人会直接拿 H–S 的周期定理判 C3(d) 为假。

## 5. 覆盖 / 不覆盖

- 覆盖：C3 的全部结构性内容（有效 vs 强有效、载体条件、能量恒等式、周期乘积压缩）。
- 不覆盖：移动目标（CKD 的 $r_t=y_t-W_{t-1}p_t$）这一**表述**；具体常数；核的指数结构。
- 对 C1：H–S 的单位向量假设就是"源归一化"要满足的条件；raw CKD 的 $A_{t,s}=K(p_t,p_s)$ 对应 $\langle e_t,e_t\rangle=\kappa_t\ne1$，**落在 H–S 的假设之外**。这给 C1 一个精确的定位：不是"新机制"，而是"删掉 Kaczmarz 定理的标准归一化假设后会发生什么"。

## 6. 标签约束

- C3 = `known`（定性 + 判据 + 恒等式）；显式 $\lambda$ 只是算例，不足以升级为 `potential_increment` 的**定理**，可在正文标为 "quantitative instance"。
- BND：H–S 只讨论 $n\to\infty$，不讨论有限 $n$；BND 的有限深度结论与 H–S 无关，属平凡幂零性（见 W1 笔记 §2.5）。
