# W6 · Tisseur & Meerbergen (SIAM Review 43, 2001) — 全文证据笔记（伴随矩阵不变几何）

## 0. 题录与阅读深度

- Françoise Tisseur, Karl Meerbergen, *The Quadratic Eigenvalue Problem*, **SIAM Review 43(2) (2001), 235–286**.
- DOI `10.1137/S0036144500381988`（Crossref 核验）。Manchester 作者主页公开 PDF，版式即 SIAM 出版版（页眉 "SIAM REVIEW Vol. 43, No. 2, pp. 235–286"），共 52 页。
- **阅读深度：全文**（52 页；重点读 §1 引言、§3.4 Linearization（pp.252–253）、§3.10 陀螺系统与结构保持线性化（pp.261–263）、§5.3 Hamiltonian/斜-Hamiltonian 线性化）。页码 = 印刷页。

## 1. 与本稿 C2 直接相关的两条经典事实

**(a) 二次矩阵多项式的伴随线性化是标准对象（§3.4，pp.252–253）**
> "We say that a $2n\times2n$ linear $\lambda$-matrix $A-\lambda B$ is a **linearization** of $Q(\lambda)$ if ... Most of the linearizations used in practice are of the **first companion form** ..."

即：$Q(\lambda)=\lambda^2M+\lambda C+K$ 用 $2n\times2n$ 伴随 pencil 线性化，是 1960 年代以来的标准工具；本稿的 $C=\begin{psmallmatrix}A_1&A_2\\I&0\end{psmallmatrix}$（$Q(\lambda)=\lambda^2I-\lambda A_1-A_2$ 的伴随矩阵）属于这一族。

**(b) 结构保持线性化是经典问题（§3.10.2，p.263；§5.3）**
> "A Hamiltonian linearization can be obtained from the first companion form $L_1$, and a Hamiltonian/skew-Hamiltonian linearization can be obtained from the second companion form ..."

即：**让伴随线性化保持某个结构（Hamiltonian / symplectic / 对称 / 不定内积）** 是数值线性代数的标准研究纲领。本稿的 $C^\top G_\tau C=G_\tau$ 属于"伴随矩阵落在某个二次型的等距群 $O(G_\tau)$ 里"这一类。

## 2. 本稿 C2 的几何命题（供比较）

$$\boxed{C^\top G_\tau C=G_\tau\iff A_2\in O(d),\ A_1=\tau(A_2-I_d)},\qquad G_\tau=\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix},\ |\tau|<1 .$$

证明（原稿 App. `eq:block`）：直接乘出 $2\times2$ 分块，比较得 $A_2^\top A_2=I_d$、$A_1=\tau(A_2-I_d)$；反向代入即可。**这是三行分块乘法。**

## 3. 哪些是经典、哪些是本稿的

| 成分 | 归属 | 依据 |
|---|---|---|
| 伴随矩阵 / 伴随线性化 | **经典** | Tisseur–Meerbergen §3.4，pp.252–253 |
| "$M^\top GM=G$ 的解构成 $G$-正交群 $O(G)$；$G\succ0$ 时 $O(G)$ 与 $O(2d)$ 共轭" | **经典线性代数**（定义 + 谱定理） | 自明；Tisseur §3.10 的结构保持框架是其应用语境 |
| 结构保持线性化是研究对象 | **经典** | Tisseur §3.10.2，p.263 |
| **具体的** $G_\tau$ 分块族与 $A_1=\tau(A_2-I)$ 的充要刻画 | 本稿（**初等计算**） | 原稿 App. `eq:block`；本轮独立复核 |
| $G_\tau\succ0\ (|\tau|<1)$ ⇒ $C$ 与正交阵相似 ⇒ 谱在单位圆上 | 经典（谱定理） | 同上 |
| "同一 $G_\tau$ 服务整个 $Q$ 族 ⇒ 核 $e^{p^\top G_\tau q}$ 与 $Q$ 无关" | 本稿的**观察**（近乎同义反复） | $G_\tau$ 不含 $Q$ |

**结论**：C2 的几何命题不是新定理，而是"经典 $G$-正交群 + 三行分块计算"。它可以被写成一条干净的引理，但不能作为独立贡献；审稿人只需指出"这是 $G$-正交伴随矩阵的初等特化"即可。

## 4. 未读但必须标注的经典文献（not-reviewed）

- I. Gohberg, P. Lancaster, L. Rodman, *Indefinite Linear Algebra and Applications*, Birkhäuser, 2005（DOI `10.1007/b137517`）——$G$-unitary 矩阵、Krein 空间的标准参考。**未读全文**（只有题录），故不能据此下"known"结论；本笔记的"经典"判断只基于 W6 全文 + 自明的群论/谱定理。
- T. Ya. Azizov, I. S. Iokhvidov, *Linear Operators in Hilbert Spaces with $G$-Metric*, Russian Math. Surveys 26(4) (1971) 45–97，DOI `10.1070/RM1971v026n04ABEH003982`。**未读全文**。
- 与"二阶不变二次型"更贴近的还有离散 Hamilton 系统 / 保结构积分（Hairer–Lubich–Wanner）一支；**本轮未检索、未读**。

> 这三条是 C2 优先权的真正风险区。若其中任一已给出 $G_\tau$ 族或等价的 paraunitary 刻画，C2 的标签应从 `direct_corollary` 降为 `known`。本轮无法排除，故在 `PRIORITY_VERDICT.md` 中把 C2 的"独立性"判为最低。

## 5. 审稿人可能说

"The companion isometry is a textbook $G$-orthogonal matrix; the block computation is three lines. The paper's 'shared geometry' is the definition of an isometry group."
