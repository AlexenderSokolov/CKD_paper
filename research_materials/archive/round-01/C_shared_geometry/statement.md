# Task C 陈述：二阶系统的共享几何 —— Theorem 3 的独立审查

> 交付物 **D4**（Task C，P1）。对象：`paper/sections/03_main_results.tex` 的 `thm:geometry`（渲染为 Theorem 3）、
> `cor:fixedtau`（Corollary 2）、`paper/sections/appendix_core.tex` 的 `app:geometry`，以及 `01_introduction.tex` L37–61、
> `02_framework.tex` 的核与特征定义。
>
> **独立性声明**：本文件不把原稿的证明、也不把 Task A（D2 `/A_normalization`）与 Task B（D3 `/B_operator_gap`）的结论
> 当作已知正确。原稿的每一处代数都重新计算；D2/D3 仅在 §5.6 用于**交叉一致性对照**，且只对照它们的*陈述*，
> 不引用其证明作为依据。所有仓库内结论一律标注来源等级。
>
> 状态标签只用规范的五种：`proved` / `conditional` / `unverified` / `refuted` / `blocked`。
> 证据等级（相对原稿）：**L1** = 原稿已给完整证明；**L2** = 原稿声明但证明要点式/构造说明；**L3** = 本审查独立证明（新增补证）；
> **L4** = 候选/解释性，需文献或进一步工作。

---

## 0. 结论状态总表

| 编号 | 命题（压缩） | 状态 | 等级 | 与原稿关系 | 证明位置 | 检查 ID |
|---|---|---|---|---|---|---|
| **T3** | $C^{\mathsf T}G_\tau C=G_\tau \iff A_2\in O(d),\ A_1=\tau(A_2-I_d)$，$\tau\in(-1,1)$ | **`proved`** | L1 + L3（补一行） | `thm:geometry`（`03` L105–114） | `proof.md` §3 | A1, A2, B1–B3, C-*, D1–D4 |
| **P1** | 欧氏正交条件（$\tau=0$）：$C^{\mathsf T}C=I_{2d}\iff A_1=0,\ A_2\in O(d)$ | **`proved`** | L3（=T3 的 $\tau=0$ 特例） | `01` L53–58 正文断言 | `proof.md` §2 | H1, H2 |
| **P2** | 闭式 defect：若 $A_1=\tau(A_2-I)$，则 $C^{\mathsf T}G_\tau C-G_\tau=\begin{bmatrix}\tau I\\ I\end{bmatrix}(A_2^{\mathsf T}A_2-I_d)\begin{bmatrix}\tau I&I\end{bmatrix}$ | **`proved`** | L3（新；补齐 T3 的唯一缺口） | 原稿无 | `proof.md` §3.1 | A1, A2, B1–B3 |
| **P3** | 解集恰为 $\{(A_1,A_2)=(\tau(Q-I),Q):Q\in O(d)\}$，微分同胚于 $O(d)$，维数 $d(d-1)/2$ | **`proved`** | L3 | `03` L115–116 部分断言 | `proof.md` §3.3 | C-* |
| **P4** | 每个成员满足 $\det C=\pm1$，与正交矩阵相似，故可对角化、谱在 $|z|=1$、保体积、轨道在椭球上 | **`proved`** | L3（新；原稿只隐含"有界"） | `app:geometry` L56 只给 $G_\tau$ 特征值 | `proof.md` §3.4 | H4, I5 |
| **P5** | $|\tau|<1$ 时 $C$ 总可对角化；$|\tau|=1,\ Q=-I$ 时 $C$ 不可对角化且轨道无界 | **`proved`** | L3（新，边界收紧） | 原稿未讨论 | `proof.md` §3.5 | H3, H4 |
| **P6** | 族内 $A_1\propto A_2$（两条 lag 共线）$\iff Q\in\{I,-I\}$ | **`proved`** | L3（新） | 原稿无 | `proof.md` §3.6 | H5 |
| **G1** | $G_\tau$ 对称、$\tau\mapsto G_\tau$ 仿射、$G_\tau\succ0\iff|\tau|<1$、无 Loewner 单调性、$\tau\to\pm1$ 退化 | **`proved`** | L3 | `app:geometry` L56 部分 | `proof.md` §4.1 | I1, I2, I6 |
| **G2** | 和差分解 $p^{\mathsf T}G_\tau p=\frac{1+\tau}{2}\|x+y\|^2+\frac{1-\tau}{2}\|x-y\|^2$；$R=G_\tau^{1/2}=[[aI,bI],[bI,aI]]$ | **`proved`** | L3 | 原稿未显式给 | `proof.md` §4.2 | I3, I4 |
| **G3** | $RCR^{-1}\in O(2d)$（白化把族变成欧氏等距） | **`proved`** | L3 | `app:geometry` L72 隐含 | `proof.md` §4.2 | I5 |
| **G4** | 沿轨道 $p_t^{\mathsf T}G_\tau p_t\equiv s_\tau^2$；指数核自核 $\kappa_t\equiv e^{\beta}$，$\beta=s_\tau^2$；归一化后 $\beta=1,\ \kappa=e$ | **`proved`** | L3（补 $\beta$ 定义） | `app:geometry` L71, L79 只给 $e$ | `proof.md` §4.3 | F-*, F-paper |
| **G5** | 重参数化：$p\mapsto Sp$ 时 $C\mapsto SCS^{-1}$、$G_\tau\mapsto S^{-\mathsf T}G_\tau S^{-1}$（$G_\tau$ 随坐标变） | **`proved`** | L3 | 原稿无 | `proof.md` §4.4 | I5 |
| **G6** | $G_\tau$ **不是**参数空间度量、**不是** Fisher 型、**不是**数据协方差；它是状态空间 $\mathbb R^{2d}$ 上的固定度量 | **`proved`**（否定性事实） | L3 | 原稿未区分 | `proof.md` §4.5 | — |
| **G7** | 整族 $\{C_Q\}_{Q\in O(d)}$ 的**公共**对称不变型空间是 1 维，恰为 $\mathbb R G_\tau$；但**单个**成员的不变型空间维数 $\ge1$（$d=2$ 一般点维数 3，$Q=I$ 时 6） | **`proved`** | L3（新） | 原稿无 | `proof.md` §4.6 | J1, J2 |
| **B1** | $B_QG_\tau^{-1}B_Q^{\mathsf T}=\dfrac{1}{1-\tau^2}I_d$ | **`proved`** | L3（候选恒等式，成立） | spec C-4 候选；原稿无 | `proof.md` §5.1 | E-* |
| **B2** | $\|B_QR^{-1}\|_F^2=\|W_g\|_{\mathrm{HS}}^2=\dfrac{d}{1-\tau^2}$，与 $Q$ 无关 | **`proved`** | L3 | `app:geometry` L77–79 只断言"有限范数" | `proof.md` §5.2 | E-*, G-* |
| **B3** | 统一预算 $\sum_{t\ge1}\|r_t\|^2\le \kappa_{\max}\dfrac{d}{1-\tau^2}$（$\kappa_{\max}=e^{\beta}$），对整族一致 | **`proved`**（作为显式条件下的命题） | L3（**新增**，原稿未陈述） | 由 `thm:budget` + `app:geometry` 组合 | `proof.md` §5.3 | G-* |
| **B4** | 预算缺口恰为 $\lim_N\|W_g-W_N\|^2_{\mathrm{HS}}$；缺口可严格为正而 $r_t\to0$ | **`proved`**（缺口等式）/ **`unverified`**（族内正缺口的一般判定） | L3 | 呼应 `thm:budget` 的严格性 | `proof.md` §5.5 | G2, G3 |
| **C2** | `cor:fixedtau`：存在参数只依赖 $(d,\tau)$ 的 prepared-token 构造，使 $\lim_T\|v_T^{(T)}-\bar x_{T+1}\|=0$ | **`conditional`** | L2 | `cor:fixedtau`（`03` L123–142） | `proof.md` §6 | — |
| **R1** | 原稿认为核校正/几何是"必要"的机制 | **`refuted`**（作为必要性读法） | L3 | `03` L118–121 的措辞 | `proof.md` §6.3 | — |

> 一句话：**Theorem 3 成立**，原稿证明只差"$(1,1)$ 块在代换后自动成立"这一行；补上后（P2 的闭式 defect 使其只需两行）证明完整。
> 真正的薄弱处在 **Corollary 2**（构造未给出，`conditional`），以及**原稿对 $G_\tau$ 的几何定位**（形式相似不等于几何等价，见 §4.4、G6）。

---

## 1. 记号、对象与"两条 lag"的内积空间

### 1.1 对象

- 维数 $d\ge1$，状态 $x_t\in\mathbb R^d$，二阶线性递推 $x_{t+1}=A_1x_t+A_2x_{t-1}$，$A_1,A_2\in\mathbb R^{d\times d}$。
- 提升（pair）状态 $p_t=(x_t,x_{t-1})\in\mathbb R^{2d}=\mathbb R^d\oplus\mathbb R^d$，$p_{t+1}=Cp_t$，
  $$C=\begin{bmatrix}A_1&A_2\\ I_d&0\end{bmatrix}\in\mathbb R^{2d\times2d}.$$
- 目标 $y_t=x_{t+1}=B_Qp_t$，$B_Q:=[A_1\ A_2]\in\mathbb R^{d\times2d}$。
- 块度量
  $$G_\tau=\begin{bmatrix}I_d&\tau I_d\\ \tau I_d&I_d\end{bmatrix}\in\mathbb R^{2d\times2d},\qquad |\tau|<1 .$$

### 1.2 "两条 lag"的两个读法（必须先固定，否则"正交条件限制两条 lag"会歧义）

| 读法 | 对象 | 所在空间 / 内积 | 正交条件的含义 |
|---|---|---|---|
| **(a) 算子读法（本审查主用）** | 两条 lag 算子 $A_1,A_2:\mathbb R^d\to\mathbb R^d$ | 各自 $\mathbb R^d$（标准欧氏）；联合对象 $C$ 在 $\mathbb R^{2d}$（标准欧氏，或 $G_\tau$） | $C$ 是 $(\mathbb R^{2d},\langle\cdot,\cdot\rangle_{G_\tau})$ 的等距 |
| **(b) 状态向量读法** | 两个 lag 向量 $x_t,\ x_{t-1}\in\mathbb R^d$ | $\mathbb R^{2d}$ 上由 $G_\tau$ 诱导：$\langle(x,y),(x',y')\rangle_{G_\tau}=x\cdot x'+\tau(x\cdot y'+y\cdot x')+y\cdot y'$ | 轨道落在椭球 $\{p:p^{\mathsf T}G_\tau p=s^2\}$ 上 |

Theorem 3 是**关于算子 $(A_1,A_2)$ 的代数命题**；读法 (b) 是它作用在轨道上的几何后果。两者不可互换：
$C^{\mathsf T}G_\tau C=G_\tau$ 是关于 $2d\times2d$ 矩阵的等式，等价于对**所有** $p,q$ 有 $\langle Cp,Cq\rangle_{G_\tau}=\langle p,q\rangle_{G_\tau}$。

### 1.3 三个不同的"度量"（§4.4 详述，先立此存照）

1. **坐标欧氏内积**：$\mathbb R^{2d}$ 上的 $p^{\mathsf T}q$，即 $G_0=I_{2d}$，$\tau=0$。
2. **参数诱导度量（pullback / Fisher 型）**：参数流形 $\Theta$ 上的 $g_{ij}(\theta)$（如 Fisher 信息）。$G_\tau$ **不是**这类对象：它不定义在参数空间上，$\tau$ 只是族标号。
3. **数据协方差度量**：$\hat\Sigma=\mathbb E[pp^{\mathsf T}]$ 或白化用协方差。$G_\tau$ **不是**数据估计量：它先验给定，与轨道无关。

---

## 2. Theorem 3 逐字重述与证明条件审计

### 2.1 逐字重述（原文 + 展开）

原稿（`03_main_results.tex` L105–114）：

> **Theorem 3 (Companion isometries of $G_\tau$).** Fix $\tau\in(-1,1)$ and the matrices in (eq:companion-metric).
> Then $C^{\mathsf T}G_\tau C=G_\tau \iff A_2\in\mathrm O(d),\ A_1=\tau(A_2-I_d)$.

逐项展开为规范形式：

- **对象**：实矩阵 $C=\begin{bmatrix}A_1&A_2\\ I_d&0\end{bmatrix}$，$G_\tau=\begin{bmatrix}I_d&\tau I_d\\ \tau I_d&I_d\end{bmatrix}$。
- **维数**：$d\in\mathbb N$（$d\ge1$），$A_1,A_2\in\mathbb R^{d\times d}$，$C,G_\tau\in\mathbb R^{2d\times2d}$。
- **参数**：$\tau\in(-1,1)\subset\mathbb R$。
- **假设**：除上述外**无**。不假设 $A_2$ 可逆、对称、正规或可对角化；不假设 $A_1,A_2$ 交换。
- **量词**（原文隐含、必须补明）：
  $$\forall d\ge1\ \forall \tau\in(-1,1)\ \forall A_1,A_2\in\mathbb R^{d\times d}:\quad
  \big[C^{\mathsf T}G_\tau C=G_\tau\big]\iff\big[A_2^{\mathsf T}A_2=I_d\ \wedge\ A_1=\tau(A_2-I_d)\big].$$
- **结论**：双向等价；$A_2\in\mathrm O(d)$ 与 $A_2^{\mathsf T}A_2=I_d$ 在实方阵上等价。

### 2.2 分块展开（转置方向逐项核对）

先算 $G_\tau C$：
$$G_\tau C=\begin{bmatrix}I&\tau I\\ \tau I&I\end{bmatrix}\begin{bmatrix}A_1&A_2\\ I&0\end{bmatrix}
=\begin{bmatrix}A_1+\tau I&A_2\\ \tau A_1+I&\tau A_2\end{bmatrix}.$$
再左乘 $C^{\mathsf T}=\begin{bmatrix}A_1^{\mathsf T}&I\\ A_2^{\mathsf T}&0\end{bmatrix}$：
$$C^{\mathsf T}G_\tau C=
\begin{bmatrix}
A_1^{\mathsf T}A_1+\tau(A_1^{\mathsf T}+A_1)+I & (A_1^{\mathsf T}+\tau I)A_2\\[2pt]
A_2^{\mathsf T}(A_1+\tau I) & A_2^{\mathsf T}A_2
\end{bmatrix}. \tag{2.1}$$
与 $G_\tau=\begin{bmatrix}I&\tau I\\ \tau I&I\end{bmatrix}$ 逐块相等，得**四个**方程：
$$\text{(I,I)}:\ A_1^{\mathsf T}A_1+\tau(A_1^{\mathsf T}+A_1)=0,\quad
\text{(I,II)}:\ (A_1^{\mathsf T}+\tau I)A_2=\tau I,\quad
\text{(II,I)}:\ A_2^{\mathsf T}(A_1+\tau I)=\tau I,\quad
\text{(II,II)}:\ A_2^{\mathsf T}A_2=I. \tag{2.2}$$
转置方向核对：$G_\tau C$ 的 $(1,2)$ 块是 $A_2$（列数 $d$），左乘 $C^{\mathsf T}$ 的 $(1,\cdot)$ 行是 $[A_1^{\mathsf T},I]$，故 $(1,2)$ 块为 $A_1^{\mathsf T}A_2+\tau A_2=(A_1^{\mathsf T}+\tau I)A_2$ ✓；$(2,1)$ 是其转置 ✓。
（符号检查脚本 A1/A2 以符号矩阵验证 (2.1) 对 $d=1,2$ 成立。）

### 2.3 证明实际使用的每一个条件

| # | 条件 | 类别 | 用在哪一步 | 若不成立 |
|---|---|---|---|---|
| c1 | $d\ge1$、$A_1,A_2$ 为实方阵 | **隐含**（未写） | 使 $A_2^{\mathsf T}A_2=I$ 蕴含 $A_2$ 可逆、$A_2\in O(d)$；使 $A_1^{\mathsf T}A_1=0\Rightarrow A_1=0$ | 非方阵时 $C$ 不是 $2d\times2d$；复矩阵须用共轭转置，结论变形 |
| c2 | $G_\tau$ 对称 | 自动 | 分块公式 | 不对称则 $C^{\mathsf T}G_\tau C$ 不对称 |
| c3 | 块乘法兼容（$A_1,A_2$ 同尺寸） | 隐含 | (2.1) | 维数不匹配 |
| c4 | $(2,2)$ 块给出 $A_2^{\mathsf T}A_2=I$ | 显式（"first gives"） | 反方向第一步 | 无 |
| c5 | 由 $(1,2)$ 得 $A_1^{\mathsf T}=\tau(A_2^{\mathsf T}-I)$，需右乘 $A_2^{-1}=A_2^{\mathsf T}$ | **隐含**：$A_2$ 可逆 | 反方向第二步 | 可逆性**由 c4 免费获得**，不是额外假设 |
| c6 | 代换 $A_2=Q,\ A_1=\tau(Q-I)$ 后 $(1,1)$ 块自动成立 | **隐含且原稿未验证** | 正方向（"conversely substituting returns $G_\tau$"） | 这是唯一实质缺口（见 §2.4 G1），结论仍真 |
| c7 | $\tau\in(-1,1)$ | 显式 | **在代数中完全没用到**；只用于 $G_\tau\succ0$ 的度量解释 | 等价式对一切 $\tau\in\mathbb R$ 仍成立（含 $|\tau|=1$）；但 $G_\tau$ 在 $|\tau|=1$ 半正定奇异 |
| c8 | 无交换极限 / 无谱分解 / 无范数等价 | — | 证明是有限维逐块代数，不涉及极限、特征值重数、可对角化 | 无缺口 |

**结论**：不存在循环论证（$A_2$ 可逆性来自结论的 (2,2) 块，而非预设）；不存在未证明的交换极限（无极限）；不依赖特征值重数与可对角化；不依赖范数等价。**唯一缺口是 c6**。

### 2.4 缺口清单

- **G1（实质，可补）**：原稿在 ⟸ 方向只说"substituting returns $G_\tau$"，没有核对 $(1,1)$ 块。实际上代换后
  $$(1,1)\text{ 块} = A_1^{\mathsf T}A_1+\tau(A_1^{\mathsf T}+A_1)=\tau^2(A_2^{\mathsf T}A_2-I_d),$$
  由 $(2,2)$ 自动为 $0$。**补一行即可**；本审查用闭式 defect（P2）把它变成恒等式，见 §3.1。
- **G2（陈述）**：定义域写作 $\tau\in(-1,1)$，但代数对 $\tau\in\mathbb R$ 成立；$(-1,1)$ 只为 $G_\tau\succ0$。建议拆成两句。
- **G3（陈述）**：未声明 $d\ge1$、$A_1,A_2\in\mathbb R^{d\times d}$、实数域。
- **G4（外部一致性）**：$|\tau|=1$ 时等价式仍成立但 $G_\tau$ 奇异，原稿未讨论；`cor:fixedtau` 又排除 $\tau=0$，与 Theorem 3 定义域不一致（D1 的 R-13 已指出，本审查确认该不一致**只是陈述层面**，数学上 $\tau=0$ 完全可用）。
- **G5（解释）**：原稿用"Euclidean orthogonality forces $A_1=0$"作为 Motivation，但未说明它是 $\tau=0$ 特例，也未说明该条件极强（$d=1$ 时只剩两个系统）。

### 2.5 判定

**Theorem 3 的陈述为真，证明在补上 G1 后完整。** 本审查独立给出更短的证明（§3.1，闭式 defect），并把它升级为
"解集 = $O(d)$ 的像"（P3）与动力学推论（P4/P5）。

---

## 3. 欧氏正交条件（Q-C1）与 Theorem 3 的完整刻画

### 3.1 闭式 defect：Theorem 3 的两行证明（新，P2）

**引理 P2.** 设 $A_1=\tau(A_2-I_d)$。则
$$C^{\mathsf T}G_\tau C-G_\tau=\begin{bmatrix}\tau I_d\\ I_d\end{bmatrix}\big(A_2^{\mathsf T}A_2-I_d\big)\begin{bmatrix}\tau I_d&I_d\end{bmatrix}. \tag{3.1}$$
证明：把 $A_1=\tau(A_2-I)$ 代入 (2.1) 并与 $G_\tau$ 相减，逐块化简（$D:=A_2^{\mathsf T}A_2-I$）：
$$(1,1)=\tau^2D,\qquad (1,2)=\tau D,\qquad (2,1)=\tau D,\qquad (2,2)=D,$$
右端正是 $\begin{bmatrix}\tau I\\ I\end{bmatrix}D\begin{bmatrix}\tau I&I\end{bmatrix}$。∎

**由 P2 立即得到 T3 的两个方向**：
- **⟸**：$A_2\in O(d)\Rightarrow D=0\Rightarrow$ defect $=0$，即 $C^{\mathsf T}G_\tau C=G_\tau$。
- **⟹**：设 defect $=0$。由 $(2,2)$ 块 $D=0$，即 $A_2^{\mathsf T}A_2=I$。写 $A_1=\tau(A_2-I)+E$；由 (2.1) 直接算 $(1,2)$ 块
  $$(A_1^{\mathsf T}+\tau I)A_2-\tau I=\big(\tau(A_2^{\mathsf T}-I)+E^{\mathsf T}+\tau I\big)A_2-\tau I=\tau A_2^{\mathsf T}A_2+E^{\mathsf T}A_2-\tau I=E^{\mathsf T}A_2,$$
  故 $(1,2)=0\Rightarrow E^{\mathsf T}A_2=0\Rightarrow E=0$（$A_2$ 正交可逆）。$\therefore A_1=\tau(A_2-I)$。∎

P2 同时填平 G1：$(1,1)$ 块恰为 $\tau^2D$，无需单独验证。**符号检查 B1–B3** 在 $d=1,2,3$ 上以符号矩阵确认 (3.1)。

### 3.2 欧氏正交条件（$\tau=0$，P1）对两条 lag 的限制

$\tau=0$ 时 $G_0=I_{2d}$，(2.2) 化为
$$A_1^{\mathsf T}A_1=0,\qquad A_1^{\mathsf T}A_2=0,\qquad A_2^{\mathsf T}A_2=I_d.$$
**结论（充要）**：
$$C^{\mathsf T}C=I_{2d}\iff A_1=0\ \text{且}\ A_2\in O(d).$$
证明：$A_1^{\mathsf T}A_1=0\Rightarrow \operatorname{tr}(A_1^{\mathsf T}A_1)=\|A_1\|_F^2=0\Rightarrow A_1=0$（**实数域**；复数域不成立，如非零幂零阵）。$A_1=0$ 后 $(1,2)$ 自动成立，$(2,2)$ 即 $A_2\in O(d)$。∎

**它给出的是充要条件**，且对两条 lag 的限制是**不对称**的：

| lag | 条件 | 类型 | 自由度 |
|---|---|---|---|
| lag-1 算子 $A_1$ | $A_1=0$ | **线性子空间**（单个点） | $0$ |
| lag-2 算子 $A_2$ | $A_2\in O(d)$ | **非线性流形** | $d(d-1)/2$ |

即：**欧氏正交性把一阶 lag 完全杀掉**，只剩"纯二阶、且二阶系数正交"的系统。整个解集 $\{0\}\times O(d)$ 在 $\mathbb R^{2d^2}$ 中维数为 $d(d-1)/2$，是低维流形（$d=1$ 时为两个孤立点）。

因此**困难来自额外的几何假设**（要求 $C$ 是欧氏等距）**而不是 state lifting 本身**：提升 $z_t=(x_t,x_{t-1})$ 对任意 $(A_1,A_2)$ 都成立（原稿 `thm:equivalence`），而等距要求把可行动力学压到极小的子族。

### 3.3 显式例子（满足 / 不满足）

**满足 $C^{\mathsf T}C=I$：**

| $d$ | $A_1$ | $A_2$ | 动力学 | 说明 |
|---|---|---|---|---|
| 1 | 0 | 1 | $x_{t+1}=x_{t-1}$ | 周期 2 |
| 1 | 0 | $-1$ | $x_{t+1}=-x_{t-1}$ | 周期 4 |
| 2 | 0 | $J=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$ | $x_{t+1}=Jx_{t-1}$ | 周期 8（$C^4=-I_d$，$C^8=I_{2d}$），复特征值 $\pm i$ |
| 2 | 0 | 任意反射（$\det=-1$） | — | $C$ 仍正交，$\det C=\pm1$ |

**不满足：**

| $d$ | $A_1$ | $A_2$ | $C^{\mathsf T}C$ | 说明 |
|---|---|---|---|---|
| 1 | $-1$ | $-1$ | $\begin{bmatrix}2&1\\1&1\end{bmatrix}\neq I$ | 原稿 `prop:counterexample` 的系统；它属于 $G_{1/2}$ 族而不属于欧氏族 |
| 1 | $6/5$ | $-1/5$ | $\neq I$ | Task B 的 AR(2) |
| 1 | 0 | $0$ | $\operatorname{diag}(1,0)\neq I$ | 零系统；$C$ 幂零（$C^2=0$） |
| 1 | 0 | $0.9$ | $\operatorname{diag}(1,0.81)\neq I$ | 只差一点也不是等距 |

（检查 H1/H2/H6/H7。）

### 3.4 退化情形（结论是否仍成立）

| 退化 | 是否影响 T3 / P1 | 说明 |
|---|---|---|
| 零向量：$p=0$ | 不影响代数；影响归一化 | $s_\tau=0$，$s_\tau^{-1}$ 无定义；轨道恒为 0 |
| 零 lag：$A_1=A_2=0$ | **不满足**（不在族内） | $C$ 幂零，$C^{\mathsf T}C=\operatorname{diag}(I,0)$ |
| 重根：$A_2=I$（$A_1=0$） | 仍成立 | $C=\begin{bmatrix}0&I\\I&0\end{bmatrix}$，特征值 $\pm1$ 各重数 $d$，仍正交、仍可对角化 |
| 非对称 $A_2$：旋转 | 仍成立 | 正交矩阵可非对称；$A_1=\tau(A_2-I)$ 随之非对称 |
| 非正规 | **不可能出现在族内** | $A_2$ 正交 $\Rightarrow$ 正规；$A_1$ 是 $A_2$ 的多项式 $\Rightarrow$ 正规。族外非正规 $A_1$ 必使 defect $\neq0$ |
| 复特征值：$d=2$ 旋转 | 仍成立 | $A_2$ 的特征值 $e^{\pm i\theta}$；$C$ 谱在单位圆（P4） |
| $|\tau|\to1$ | 代数仍成立，度量退化 | $G_\tau$ 半正定奇异；$s_\tau$ 可 $\to0$；见 §3.5 |
| 复数域 | **不成立**（按原表述） | $A_1^{\mathsf T}A_1=0\not\Rightarrow A_1=0$；须改共轭转置与 $U(d)$ |

> 注：$O(d)$ 紧致、**无边界**，所以"正交群的边界"只能指 (i) 度量族的边界 $|\tau|=1$，或 (ii) $Q=\pm I$ 这类特殊点（$Q=I$ 使 $A_1=0$；$Q=-I$ 在 $|\tau|=1$ 时产生 Jordan 块）。两者均在上表覆盖。

---

### 3.5 解集、维数与 $Q$ 的作用（P3）

由 T3，映射 $O(d)\to\{C:C^{\mathsf T}G_\tau C=G_\tau\}$，$Q\mapsto\big(\tau(Q-I),Q\big)$ 是双射（$A_2=Q$ 可直接读出）。故：
- 解集微分同胚于 $O(d)$，$\dim=d(d-1)/2$ 个参数；
- 固定 $(\tau,d)$ 时，$Q$ 自由变动；$\tau=0$ 时 $A_1\equiv0$；
- 当 $\tau\neq0$ 且 $A_2\neq I$ 时 $A_1\neq0$（两条 lag 都非零），与 `03` L115 一致；
- 若 $\tau=0$，则 $A_1=0$，族退化为单 lag（对任意 $A_2\in O(d)$ 仍是"二阶形式"但一阶系数为零）。

**检验"$\tau=0$ 应被排除"的说法（R-13）**：不需要排除。$\tau=0$ 给出 $G_0=I$，一切构造（$R=I$、$s_0=\|p_1\|$、$\kappa=e$）照常工作；`cor:fixedtau` 排除 $\tau=0$ 是**不必要的收紧**，不是数学必需。

### 3.6 动力学后果（P4/P5，原稿未给）

**命题 P4.** 设 $C^{\mathsf T}G_\tau C=G_\tau$，$|\tau|<1$，$R=G_\tau^{1/2}$。则
1. $O:=RCR^{-1}$ 是正交矩阵（$O^{\mathsf T}O=I_{2d}$）；
2. $C=R^{-1}OR$ 与正交矩阵相似，故在 $\mathbb C$ 上**可对角化**，谱满足 $|\lambda|=1$（含重数）；
3. $\det C=\pm1$，$C$ 保 $\mathbb R^{2d}$ 的 Lebesgue 体积；
4. 对任意 $p_1$，$p_t^{\mathsf T}G_\tau p_t\equiv p_1^{\mathsf T}G_\tau p_1$，轨道含于紧椭球，**有界且不衰减**。

证明：$O^{\mathsf T}O=R^{-\mathsf T}C^{\mathsf T}R^{\mathsf T}RCR^{-1}=R^{-1}C^{\mathsf T}G_\tau CR^{-1}=R^{-1}G_\tau R^{-1}=I$（用 $R^{\mathsf T}=R$、$R^2=G_\tau$）。其余为标准推论：正交阵可对角化（正规），$|\det|=1$，等距保持二次型。∎

**命题 P5（边界收紧）.** 
- $|\tau|<1$：$C$ 总可对角化（P4），**不存在 Jordan 块**。
- $|\tau|=1$：等价式仍成立（代数），但 $G_\tau$ 奇异，P4 的证明失效。取 $d=1,\ \tau=1,\ Q=-1$，得 $A_1=-2,\ A_2=-1$，$C=\begin{bmatrix}-2&-1\\1&0\end{bmatrix}$，$(\lambda+1)^2$ 为特征多项式，$\operatorname{rank}(C+I)=1<2$ ⇒ **不可对角化**；且 $x_t=(a+bt)(-1)^t$，**轨道线性增长无界**（$x_0=1,x_{-1}=0$ 时 $|x_t|\sim t$）。

这把原稿隐含的"有界轨道"从 $|\tau|<1$ 显式化，并说明 $|\tau|\to1$ 是真正的相变点：**代数等距 → 度量退化 → 轨道可无界**。检查 H3/H4。

### 3.7 族内两条 lag 的共线性（P6）

**命题 P6.** 在族内（$A_2=Q\in O(d)$，$A_1=\tau(Q-I)$），$A_1=cA_2$（某 $c\in\mathbb R$）$\iff Q\in\{I,-I\}$。
证明：$c=0$ 时 $A_1=0\Rightarrow Q=I$。$c\neq0$ 时 $\tau(Q-I)=cQ\Rightarrow(\tau-c)Q=\tau I\Rightarrow Q=\frac{\tau}{\tau-c}I$；$Q$ 正交 $\Rightarrow|\frac{\tau}{\tau-c}|=1\Rightarrow c=0$（$Q=I$）或 $c=2\tau$（$Q=-I$，此时 $A_1=-2\tau I=2\tau A_2$）。∎

即：**除 $Q=\pm I$ 两个退化点外，族内两条 lag 永不共线**；而 $Q=-I$ 恰是 $|\tau|=1$ 时产生 Jordan 块的同一族参数，$Q=I$ 给出 $A_1=0$。

---

## 4. 共享度量 $G_\tau$ 的几何意义（Q-C3）

### 4.1 定义层：$G_\tau$ 是**哪个空间**上的对象

$G_\tau\in\mathbb R^{2d\times2d}$ **作用在状态(pair)空间 $\mathbb R^{2d}$ 上**，即 $p=(x,y)\mapsto\sqrt{p^{\mathsf T}G_\tau p}$ 是状态范数。它
- **不是**参数空间 $\tau$（或 $Q$）上的度量——$\tau$ 只是族的标号；
- **不是**特征空间 $\mathcal H$ 上的对象（特征空间的内积由核 $K_{2,G}$ 诱导，见 §5）；
- **不是**观测数据的协方差——它先验给定，与 $\{p_t\}$ 无关。

### 4.2 基本性质（G1–G3）

- **对称**：$G_\tau^{\mathsf T}=G_\tau$（$I$ 与 $\tau I$ 均对称）。
- **正定**：$\operatorname{spec}(G_\tau)=\{1+\tau,\ 1-\tau\}$，各重数 $d$；$\succ0\iff|\tau|<1$。$\det G_\tau=(1-\tau^2)^d$。
- **随 $\tau$ 的单调性**：$G_\tau=I+\tau J$，$J=\begin{bmatrix}0&I\\I&0\end{bmatrix}$，$\operatorname{spec}(J)=\{\pm1\}$（各 $d$ 重）。故对 $\tau\neq\tau'$，$G_\tau-G_{\tau'}=(\tau-\tau')J$ **不定** ⇒ **无 Loewner 单调性**。点态二次型 $p^{\mathsf T}G_\tau p=\|p\|^2+2\tau\,x\cdot y$ 关于 $\tau$ 是仿射的，斜率 $2x\cdot y$ 可正可负。
- **极限 $\tau\to\pm1$**：$G_{\pm1}=\begin{bmatrix}I&\pm I\\ \pm I&I\end{bmatrix}$ 半正定、秩 $d$、核 $\{(u,\mp u)\}$；$\det\to0$。
- **$\tau$ 无 $\infty$**：定义域是**有界**区间 $(-1,1)$。若强行取 $|\tau|>1$，$G_\tau$ 的特征值 $1-\tau<0$，$G_\tau$ **不定**，不再是度量（等价式的代数仍成立，但"等距/能量"解释失效）。
- **条件数**：$\kappa(G_\tau)=\dfrac{1+|\tau|}{1-|\tau|}\to\infty$（$|\tau|\to1$）。
- **重参数化 / 状态重标度**：$p\mapsto Sp$（$S$ 可逆）时 $C\mapsto SCS^{-1}$、$G_\tau\mapsto S^{-\mathsf T}G_\tau S^{-1}$；即 $G_\tau$ 是 $(0,2)$ 型张量，**随坐标变**。特别地，取 $S=R=G_\tau^{1/2}$ 时度量变为 $I$、族变为欧氏正交（G3）。因此 $G_\tau$ 不是"坐标无关的几何"，而是**与 $(x_t,x_{t-1})$ 这组坐标绑定的**度量；它的几何内容在 $R$-坐标下就是欧氏几何。

### 4.3 和差分解、白化、轨道能量、自核常数（G2/G4）

- **和差能量分解**：
  $$p^{\mathsf T}G_\tau p=\frac{1+\tau}{2}\|x+y\|^2+\frac{1-\tau}{2}\|x-y\|^2,\qquad p=(x,y). \tag{4.1}$$
  即 $G_\tau$ 用权重 $\frac{1\pm\tau}{2}$ 加权"和能量"与"差能量"。
- **平方根**：$R=G_\tau^{1/2}=\begin{bmatrix}aI&bI\\bI&aI\end{bmatrix}$，$a=\frac{\sqrt{1+\tau}+\sqrt{1-\tau}}{2}$，$b=\frac{\sqrt{1+\tau}-\sqrt{1-\tau}}{2}$，$a^2+b^2=1,\ 2ab=\tau$。$R$ 是对称正定、只依赖 $\tau$，故称"**共享白化坐标**"：$q=Rp$ 后 $p^{\mathsf T}G_\tau p=\|q\|^2$，且 $RCR^{-1}\in O(2d)$。
- **轨道能量守恒**：$C^{\mathsf T}G_\tau C=G_\tau\Rightarrow p_t^{\mathsf T}G_\tau p_t\equiv s_\tau^2:=p_1^{\mathsf T}G_\tau p_1$。这正是"共享"二字的动力学含义。
- **指数核自核常数**：取 $K_{2,G}(p,q)=\exp(p^{\mathsf T}G_\tau q)$。因 $p_t^{\mathsf T}G_\tau p_t\equiv s_\tau^2$，
  $$\kappa_t=K_{2,G}(p_t,p_t)=e^{p_t^{\mathsf T}G_\tau p_t}\equiv e^{s_\tau^2}=:e^{\beta}.$$
  即 **$\beta:=s_\tau^2=p_1^{\mathsf T}G_\tau p_1$**（轨道能量，非原稿记号；原稿 spec 的 $e^\beta$ 无定义，D1 的 R-16）。归一化 $\bar x_t=x_t/s_\tau$ 后 $s_\tau=1$、$\beta=1$、$\kappa_t\equiv e$，这正是 `app:geometry` L79 的 "$e$"。

  **注意**：原稿在 Fig.1 的"metric control"用的是**线性**度量核 $K(p,q)=p^{\mathsf T}G_\tau q$（此时 $\kappa_t=p_t^{\mathsf T}G_\tau p_t=s_\tau^2$ 仍为常数）；`app:geometry` 用**指数**度量核（$\kappa_t=e^{s_\tau^2}$）。两者自核都常数，但数值不同；引用时必须说明是哪一个。

### 4.4 三类度量之辨（G6）—— 形式相似 ≠ 几何等价

| 候选解释 | $G_\tau$ 是否属于 | 理由 |
|---|---|---|
| **坐标欧氏内积** | 是，当且仅当 $\tau=0$ | $G_0=I_{2d}$ |
| **参数诱导（pullback / Fisher 型）** | **否** | 不存在参数流形使 $G_\tau$ 为其度量张量；$\tau$ 是族标号而非参数坐标。形式上的相关块 $[[I,\tau I],[\tau I,I]]$ 与相关系数矩阵同形，但那是 $2d\times2d$ **状态**矩阵，不是 $\dim\Theta\times\dim\Theta$ 的参数矩阵 |
| **数据协方差度量** | **否** | $G_\tau$ 不含 $\{p_t\}$，是先验固定的；数据只通过"落在 $G_\tau$-椭球上"这一**后果**与它相关 |
| **状态空间上的固定 Riemann 度量** | **是** | 对称正定、$\tau$-参数化、$R$-白化下为欧氏 |

**判定**：$G_\tau$ 是**状态空间上的真度量**（几何解释成立，见 §4.5），但它**不是**参数几何、也不是数据几何。把它读成"参数空间的相关性度量"或"数据白化度量"都是**形式相似被误当几何等价**。原稿的措辞（"prescribed block metric"）本身没有错，但如果读者把它理解为"数据诱导的几何"，那是过度解读。

### 4.5 可证的几何解释

| 几何对象 | 公式 | 状态 |
|---|---|---|
| **水平集** | $\{p:p^{\mathsf T}G_\tau p=s^2\}$ 是 $\mathbb R^{2d}$ 中的椭球，特征方向为 $(u,u)$（特征值 $1+\tau$）与 $(u,-u)$（特征值 $1-\tau$）；沿这两条方向的欧氏半轴分别为 $s/\sqrt{1+\tau}$ 与 $s/\sqrt{1-\tau}$（因 $p=(\pm u,\pm u)$ 时 $p^{\mathsf T}G_\tau p=(1\pm\tau)\|p\|^2$） | `proved` |
| **体积元** | $d\mathrm{Vol}_{G_\tau}=\sqrt{\det G_\tau}\;dp=(1-\tau^2)^{d/2}dp$；椭球体积 $\omega_{2d}s^{2d}(1-\tau^2)^{-d/2}$，$\tau\to\pm1$ 时发散（退化为无穷柱） | `proved` |
| **测地线** | 常数度量 ⇒ 测地线是 $R$-坐标下的直线（等价地 $p$-空间直线，仿射参数化）；曲率恒 0 | `proved`（平凡） |
| **条件数** | $\kappa(G_\tau)=\frac{1+|\tau|}{1-|\tau|}$，各向异性度量 | `proved` |
| **等距群** | $O(G_\tau)=\{M:M^{\mathsf T}G_\tau M=G_\tau\}\cong O(2d)$；$C_Q\in O(G_\tau)$，族是其中"companion 形"子流形 | `proved` |
| **轨道** | 含于椭球，$G_\tau$-范数守恒；不收敛（$|\lambda|=1$），是"边际稳定"系统 | `proved`（P4） |

**"$G_\tau$ 是典范几何"这一较强读法**：单个成员的不变型空间维数可 $>1$（$d=1,Q=I$ 时 2 维；$d=2,Q=I$ 时 6 维；$d=2$ 一般点 3 维），所以对**单个系统**不能说 $G_\tau$ 唯一。但对**整族**有：

**命题 G7（新）.** 若对称 $G$ 满足 $C_Q^{\mathsf T}GC_Q=G$ 对**所有** $Q\in O(d)$ 成立，则 $G=\rho G_\tau$（$\rho\in\mathbb R$；若 $G\succ0$ 则 $\rho>0$）。
证明：取 $Q=I$，$C_I=\begin{bmatrix}0&I\\I&0\end{bmatrix}$，不变性给出 $G=\begin{bmatrix}P&R\\R&P\end{bmatrix}$（$P,R$ 对称）。取一般 $Q$：$(2,2)$ 块 $Q^{\mathsf T}PQ=P\ \forall Q\Rightarrow P=pI$；$(1,2)$ 块 $pA_1^{\mathsf T}Q+RQ=R$，代入 $A_1=\tau(Q-I)$ 并用 $Q^{\mathsf T}Q=I$ 得 $p\tau(I-Q)+R(Q-I)=0$，即 $(R-p\tau I)(Q-I)=0\ \forall Q\Rightarrow R=p\tau I$。故 $G=pG_\tau$。∎

即 **$G_\tau$（相差正标量）是整族唯一的公共不变对称型**；这是比原稿更强的"共享"陈述。检查 J1/J2（数值维数：单成员 $d=2,Q=I$ 为 6；整族公共维数 1）。

### 4.6 哪些只能标为解释性候选

- "**$G_\tau$ 是这类系统的自然几何**"：在"整族公共不变型"意义下可证（G7）；但"自然"若指"由数据或参数导出"，则 **`unverified` 且倾向否定**（G6）。
- "**$G_\tau$ 使 CKD 必然收敛更快 / 更优**"：**`unverified`**，且本审查没有证据；预算（§5）只给能量上界，不给速率。
- "**$G_\tau$ 与 Fisher 度量等价**"：**`refuted`**（对象空间不同）。

---

## 5. 统一残差预算（Q-C4）

### 5.1 候选恒等式（B1）

**命题 B1.** 设 $A_1=\tau(Q-I_d)$、$A_2=Q\in O(d)$、$B_Q=[A_1\ A_2]\in\mathbb R^{d\times2d}$。则
$$B_QG_\tau^{-1}B_Q^{\mathsf T}=\frac{1}{1-\tau^2}I_d,\qquad
G_\tau^{-1}=\frac{1}{1-\tau^2}\begin{bmatrix}I&-\tau I\\-\tau I&I\end{bmatrix}. \tag{5.1}$$
证明（逐项、含转置方向）：先算行向量
$$B_QG_\tau^{-1}=\frac{1}{1-\tau^2}\big[\tau(Q-I)-\tau Q,\ -\tau^2(Q-I)+Q\big]
=\frac{1}{1-\tau^2}\big[-\tau I,\ (1-\tau^2)Q+\tau^2I\big].$$
右乘 $B_Q^{\mathsf T}=\begin{bmatrix}\tau(Q^{\mathsf T}-I)\\ Q^{\mathsf T}\end{bmatrix}$：
$$(-\tau I)\tau(Q^{\mathsf T}-I)+\big((1-\tau^2)Q+\tau^2I\big)Q^{\mathsf T}
=-\tau^2Q^{\mathsf T}+\tau^2I+(1-\tau^2)I+\tau^2Q^{\mathsf T}=I.$$
再除 $1-\tau^2$。∎（**易漏项**：$(1-\tau^2)Q+\tau^2I$ 中的 $\tau^2I$ 不可省，否则结论错；D1 的 R-14 已警告。）

**候选恒等式成立**；`check_blocks.py` E-* 在 $(d,\tau)=(1,1/2),(2,-7/10),(2,0),(4,2/5),(4,7/10),(4,-3/10)$ 上以精确有理数确认（偏差 $0$）。

### 5.2 表示与 $\|W_g\|^2$（B2）

取度量指数核 $K(p,q)=\exp(p^{\mathsf T}G_\tau q)$，特征
$$\phi_G(p)=\bigoplus_{m\ge0}\frac{(Rp)^{\otimes m}}{\sqrt{m!}},\qquad \langle\phi_G(p),\phi_G(q)\rangle=\sum_{m\ge0}\frac{(p^{\mathsf T}G_\tau q)^m}{m!}=e^{p^{\mathsf T}G_\tau q}.$$
一次块为 $Rp$。目标 $y_t=B_Qp_t$。定义 $W_g$ 在一次块上为 $B_QR^{-1}$、其余块为 $0$，则
$$W_g\phi_G(p)=B_QR^{-1}\cdot Rp=B_Qp=y(p).$$
故
$$\|W_g\|_{\mathrm{HS}}^2=\|B_QR^{-1}\|_F^2=\operatorname{tr}\!\big(B_QR^{-2}B_Q^{\mathsf T}\big)=\operatorname{tr}\!\big(B_QG_\tau^{-1}B_Q^{\mathsf T}\big)=\frac{d}{1-\tau^2}. \tag{5.2}$$
（用 $R^{\mathsf T}=R$、$R^{-2}=G_\tau^{-1}$、$\operatorname{tr}(I_d)=d$。）**关键：与 $Q$ 无关**——整族所有目标算子的 HS 范数相同。检查 E-* 与 G-*（矩阵直接算 $\|B R^{-1}\|_F^2$ 与 $d/(1-\tau^2)$ 一致到 $10^{-9}$）。

### 5.3 统一预算（B3，新增；原稿未陈述）

**定理 B3（条件命题）.** 设 $d\ge1$、$|\tau|<1$、$Q\in O(d)$、$A_1=\tau(Q-I)$、$A_2=Q$；轨道 $p_t=C^{t-1}p_1$ 非零，$s_\tau^2=p_1^{\mathsf T}G_\tau p_1$；核 $K=\exp(p^{\mathsf T}G_\tau q)$；source-normalized CKD（$A=L$）的固定点残差 $r_t=y_t-v_t^*=y_t-W_{t-1}\phi(p_t)$。则对每个 $N$，
$$\sum_{t=1}^{N}\frac{\|r_t\|^2}{\kappa_t}=\|W_g\|_{\mathrm{HS}}^2-\|W_g-W_N\|_{\mathrm{HS}}^2\le\frac{d}{1-\tau^2}, \tag{5.3}$$
从而（$\kappa_t\equiv e^{s_\tau^2}<\infty$）
$$\sum_{t\ge1}\|r_t\|^2\le e^{s_\tau^2}\,\frac{d}{1-\tau^2},\qquad \|r_t\|\to0. \tag{5.4}$$
若先把状态归一化 $\bar x=x/s_\tau$（则 $s=1$、$\kappa\equiv e$），则 $\sum_{t\ge1}\|\bar r_t\|^2\le \dfrac{e\,d}{1-\tau^2}$。

**证明**：这是 `thm:budget`（原稿已证，本审查 §5.4 独立复核）在下列三项验证后的直接应用：(i) $y_t=W_g\phi(p_t)$ 精确（§5.2）；(ii) $\kappa_t=K(p_t,p_t)=e^{s_\tau^2}$ 常数（G4）；(iii) $W_g$ 是 HS（(5.2)）。代入得 (5.3)(5.4)。∎

### 5.4 独立重推 `thm:budget`（不引用原稿证明）

设 $W_t=\sum_{s\le t}(r_s/\kappa_s)\phi_s^*$，$E_t=W_g-W_t$，$\nu_t=\phi_t/\sqrt{\kappa_t}$，$P_t=I-\nu_t\nu_t^*$。
1. $\|\nu_t\|^2=\kappa_t/\kappa_t=1$ ⇒ $P_t$ 是正交投影（$P_t^2=P_t=P_t^*$）。
2. $r_t=y_t-W_{t-1}\phi_t=E_{t-1}\phi_t$；$W_t=W_{t-1}+E_{t-1}\phi_t\phi_t^*/\kappa_t$ ⇒ $E_t=E_{t-1}(I-\phi_t\phi_t^*/\kappa_t)=E_{t-1}P_t$。
3. 故 $\|E_{t-1}\|^2-\|E_t\|^2=\|E_{t-1}\|^2-\|E_{t-1}P_t\|^2=\|E_{t-1}\nu_t\|^2=\|r_t\|^2/\kappa_t$（用 $I-P_t=\nu_t\nu_t^*$ 与 $\|\nu_t\|=1$）。
4. 望远镜求和：$\sum_{t\le N}\|r_t\|^2/\kappa_t=\|E_0\|^2-\|E_N\|^2\le\|E_0\|^2=\|W_g\|^2$。
5. 若 $\kappa_t\le\kappa_{\max}$，则 $\sum\|r_t\|^2\le\kappa_{\max}\|W_g\|^2$，且部分和单调有界 ⇒ $\sum\|r_t\|^2<\infty$ ⇒ $\|r_t\|\to0$。

**各项来源 / 符号 / 维数**：$\|r_t\|^2/\kappa_t$ 是无量纲能量（$r_t\in\mathbb R^d$，$\kappa_t$ 标量）；$\|E_t\|^2_{\mathrm{HS}}$ 是算子能量；等式无边界项（$W_0=0$ ⇒ $E_0=W_g$）；无交叉项（$P_t$ 是投影，勾股分解精确）。

### 5.5 等号条件、缺口与边界项

- **(5.3) 的等号**：$\sum_{t\le N}\|r_t\|^2/\kappa_t=\|W_0-W_g\|^2-\|W_N-W_g\|^2$ 恒等；右端 $=\|W_g\|^2$ 当且仅当 $\|W_g-W_N\|=0$，即**有限步已恢复算子**. 一般情形严格小于，缺口
  $$\Delta:=\|W_g\|^2-\sum_{t\ge1}\frac{\|r_t\|^2}{\kappa_t}=\lim_{N\to\infty}\|E_N\|_{\mathrm{HS}}^2\ \ge0.$$
  因 $\|E_N\|^2$ 单调不增且有下界，$\Delta$ 存在（**B4 的等式部分，`proved`**）。
- **初始误差项**：若在线参数不从 $0$ 起，而是 $W_{\mathrm{init}}$，则 (5.3) 变为 $\sum_{t\le N}\|r_t\|^2/\kappa_t=\|W_g-W_{\mathrm{init}}\|^2-\|W_g-W_N\|^2$，界改为 $\|W_g-W_{\mathrm{init}}\|^2$。原稿 $W_0=0$，故无此项。
- **"$\beta$" 的角色**：若核取 $e^{\beta_0}\exp(p^{\mathsf T}G q)$（$\beta_0$ 为常数前置因子），则 $\kappa$ 与 $\|W_g\|$ 同时乘 $e^{\beta_0}$ / 除 $e^{\beta_0}$，(5.4) 的右端**与 $\beta_0$ 无关**。所以预算中真正出现的是**轨道能量** $\beta=s_\tau^2$（进入 $\kappa_{\max}=e^{\beta}$），而核前置常数抵消。
- **输出缩放**：若 $y\mapsto cy$（即 $B_Q\mapsto cB_Q$），则 $\|W_g\|^2\mapsto c^2\|W_g\|^2$，(5.4) 乘 $c^2$。
- **维数**：因子 $d$ 来自 $\operatorname{tr}(I_d)$；$(1-\tau^2)^{-1}$ 来自度量条件数。
- **无遗漏的边界/交叉项**：再次核对，$W_N$ 的 HS 范数展开
  $\|W_N\|^2=\sum_{s,t}r_s^{\mathsf T}r_tK_{st}/(\kappa_s\kappa_t)$ 与 $\langle W_g,W_N\rangle=\sum_s\langle y_s,r_s\rangle/\kappa_s$ 的组合恰给出 $\sum\|r_t\|^2/\kappa_t$，没有漏项（数值 identity_gap $\le1.6\times10^{-14}$）。

### 5.6 与 `thm:budget` / Task B 的一致性

- **与 `thm:budget`**：B3 就是 `thm:budget` 在度量指数核 + 等距族上的实例；恒等式与不等式形式完全一致，只是把 $\|W_g\|^2$ 算成 $d/(1-\tau^2)$、把 $\kappa_{\max}$ 算成 $e^{s_\tau^2}$。
- **与 Task B（D3）**：Task B 的标量 AR(2)（$A_1=6/5,\ A_2=-1/5$，线性核 $\kappa_t=\|p_t\|^2$）**不在** Theorem 3 族内（$|A_2|=1/5\neq1$，defect $\approx3.05$，检查 H7）。它的预算同样是 $\sum r_t^2/\kappa_t=\|W_*\|^2-\|E_N\|^2$，$\|W_*\|^2=37/25$，缺口 $\lambda^2>0$。这与 B3 的结构相同、常数不同；**B3 不覆盖它，B 也不覆盖 B3**，二者是同一抽象定理的两个实例。
- **数值一致性**：本审查对族内 $3\times4\times3=36$ 个 $(d,\tau,\text{seed})$ 组合验证 (5.3)(5.4)，`lhs` 均 $\le d/(1-\tau^2)$，identity 偏差 $\le1.6\times10^{-14}$。

### 5.7 不能由 Theorem 3 / `thm:budget` 推出的东西

1. **算子恢复**：$\sum\|r_t\|^2<\infty$ 只给 $\|r_t\|\to0$，不给 $\|E_t\|\to0$。族内也可有 $\Delta>0$（§5.5）。
2. **速率**：B3 是能量上界，不是收敛速率；没有 $\|r_t\|\le C\rho^t$ 的结论。
3. **有限深度**：B3 是**固定点**（深度 $\to\infty$）的残差；有限层 $v_T^{(\ell)}$ 由 `prop:depth` 单独控制。
4. **任意核/任意系统**：B3 要求度量指数核与精确线性目标；换成线性核或带噪目标，$\|W_g\|^2$ 与 $\kappa$ 都变，结论不自动成立。
5. **$\tau\to\pm1$**：常数 $d/(1-\tau^2)\to\infty$，B3 退化为无效界。
6. **"几何使收敛更优"**：无证据，`unverified`。

---

## 6. 对 `cor:fixedtau`（Corollary 2）的审查

原稿（`03` L123–142）声明：固定 $d\ge1$、$0<|\tau|<1$，对每个 $Q\in O(d)$ 取 $A_2=Q,\ A_1=\tau(Q-I)$；非零初始对按 $s_\tau$ 归一化后，存在 prepared-token 注意力构造（参数只依赖 $(d,\tau)$、不依赖 $Q$），使其 $\eta=1$ 的 source-normalized 迭代满足 $\lim_T\|v_T^{(T)}-\bar x_{T+1}\|=0$。

### 6.1 可独立验证的部分

- **对角极限不需要交换极限**：在固定前缀 $T$，$\eta=1$ 时 $A=L$ 是单位下三角（$L_{tt}=1$，$t\le T$），故 $I-L$ 严格下三角、幂零，$(I-L)^T=0$；$v_T^{(T)}=v_T^*$（固定点）**精确**成立（`prop:depth`；本审查 `proof.md` §6 的 Prop 6.1）。于是
  $$\|v_T^{(T)}-\bar x_{T+1}\|=\|v_T^*-\bar y_T\|=\|r_T\|\to0$$
  由 B3/`thm:budget`。**这一步是 `proved` 的**，且不需要算子恢复。
- **表示存在**：§5.2 的 $W_g$ 使目标精确可实现，且 HS 范数有限。**`proved`**。
- **注意力构造**：`prop:attention` 给出 $q_t=(Rp_t,1)$、$k_s=(Rp_s,-\ell_s)$、$\ell_s=\log\kappa_s=s_\tau^2$（归一化后 $=1$），值分别取 $-\eta v_s^\ell$ 与 $\eta x_s$。这些 q/k 参数确实只依赖 $(R,\ell)=(d,\tau)$ 的函数，与 $Q$ 无关；而 $Q$ 只通过**数据/目标** $y_t=B_Qp_t$ 进入。**`proved`（作为 CKD 迭代的实现）**。

### 6.2 仍是 `conditional` 的部分

- 原稿**没有写出**该构造的显式误差界，也没有把"参数不依赖 $Q$"与"目标依赖 $Q$"分开（D1 的 V-16、R-17）；本审查确认附录 `app:geometry` L71–79 只到"$B_QR^{-1}$ 有限范数"，**没有构造**。
- 把"深度 $T$ 的 attention 复合"等同于"深度迭代 $T$ 层"是标准的 looped-attention 建模假设，原稿未验证字面 Transformer 语义；作为数学命题它成立，作为架构声明它 `conditional`。
- 因此 **C2 整体标 `conditional`**：结论链（固定点=深度 $T$、残差 $\to0$、表示存在）可证；"存在这样的 attention 构造"只有要点式说明。

### 6.3 一处需要收紧的原稿措辞

`03` L118–121 说欧氏自核变化"produces the incompatible scaled targets"，`G_\tau` "makes the scale constant"，读起来像"核校正是必要的"。但：
- 对**未归一化** CKD，$\kappa_t$ 为常数只是"目标可精确线性表示"的一个充分途径；而 $\kappa_t$ 只要有界，source 归一化就照样给 $\|r_t\|\to0$（例如 Task B 的有界 AR(2)，$\kappa_t$ 有界但不常数）。等距族因此**既非必要、也非唯一**的途径。
- 因此几何（等距族）是**充分**机制，不是**必要**机制；把它写成必要性会超出证明（R1 = `refuted` 作为必要性读法）。

---

## 7. 反例、退化与可强化 / 需收紧的结论

### 7.1 反例与边界（全部附检查 ID）

| # | 对象 | 现象 | 对原稿的影响 | ID |
|---|---|---|---|---|
| X1 | $d=1,\tau=1,Q=-1$：$x_{t+1}=-2x_t-x_{t-1}$ | $C$ 不可对角化（$\operatorname{rank}(C+I)=1$）；轨道 $\sim t$ 无界 | Theorem 3 代数仍成立；但"有界轨道"必须限制 $|\tau|<1$ | H3 |
| X2 | 零系统 $A_1=A_2=0$ | $C$ 幂零，$C^{\mathsf T}C=\operatorname{diag}(I,0)$ | 不在欧氏族内；$p_t\equiv0$ 时归一化无定义 | H6 |
| X3 | $d=1$ 欧氏族 | 只有 $x_{t+1}=x_{t-1}$ 与 $x_{t+1}=-x_{t-1}$ 两个系统 | "欧氏正交"极强，几乎排除所有二阶动力学 | H1, H2 |
| X4 | 族内 $A_1\propto A_2$ | 仅 $Q=\pm I$ | 两条 lag 一般**不**共线 | H5 |
| X5 | $|τ|\to1$ | $\operatorname{cond}(G_\tau)\to∞$，预算常数 $d/(1-\tau^2)\to∞$ | B3 在边界失效 | I2 |
| X6 | 单成员不变型 | $d=2$ 一般点维数 3、$Q=I$ 时 6；但整族公共维数 1 | "$G_\tau$ 唯一"只对整族成立，对单系统不成立 | J1, J2 |
| X7 | Task B AR(2) | defect $\approx3.05$，$|A_2|=0.2$ | 确实不在族内；B 与 C 不可互相替代 | H7 |
| X8 | 族内仍有 $\Delta>0$ | 恒等 $\kappa=e$、$r_t\to0$，但 $\lim\|E_N\|^2\approx0.386>0$ | 常数自核**不**保证算子恢复 | G3 |

### 7.2 可强化的结论

1. **闭式 defect（P2）**：把 Theorem 3 的证明从"逐块 + 补一行"压成两行，并同时给出"缺陷有多大"的定量形式。
2. **动力学推论（P4/P5）**：族内系统与正交矩阵相似 ⇒ 可对角化、谱在单位圆、保体积、轨道有界；$|\tau|=1$ 出现 Jordan 块与无界轨道——原稿未说，但对 $|\tau|<1$ 的"有界轨道"结论是必需的。
3. **公共不变型唯一（G7）**：$G_\tau$ 是整族唯一的（相差标量的）对称不变型，比"每个成员各自不变"强得多。
4. **预算常数显式化（B3）**：$\kappa_{\max}d/(1-\tau^2)$，且对 $Q$ 一致；原稿只给"$\kappa_t=e$，故适用"，未给常数。
5. **共线性刻画（P6）**。

### 7.3 必须收紧的结论

1. **$|\tau|<1$ 必须显式用于"有界/归一化"**；Theorem 3 的代数部分可放到 $\tau\in\mathbb R$，但几何解释与 B3 必须 $|\tau|<1$。
2. **$\tau=0$ 不应被 `cor:fixedtau` 排除**（无数学必要，属陈述不一致）。
3. **"核校正必要"** 应改为"充分机制"（§6.3）。
4. **"$G_\tau$ 是几何"** 应限定为"状态空间度量 + 整族公共不变型"，不可读成参数/数据几何（§4.4）。
5. **`cor:fixedtau` 的构造** 需补显式 q/k/value 与误差界，或降级为 `conditional`（本审查取后者）。

---

## 8. 状态与证据等级汇总

| 结论 | 状态 | 等级 | 主要依据 |
|---|---|---|---|
| Theorem 3（原陈述） | `proved` | L1 + L3（G1 补证） | §3.1；A1, A2, B1–B3, C-*, D1–D4 |
| 欧氏正交 $\iff A_1=0,A_2\in O(d)$ | `proved` | L3 | §3.2；H1, H2 |
| 闭式 defect | `proved` | L3（新） | §3.1；B1–B3 |
| 解集 $\cong O(d)$ | `proved` | L3 | §3.5；C-* |
| 可对角化 / 谱 / 保体积 | `proved` | L3（新） | §3.6；H4, I5 |
| $|\tau|=1$ 反例 | `proved` | L3（新） | §3.6；H3 |
| 共线性 $\iff Q\in\{\pm I\}$ | `proved` | L3（新） | §3.7；H5 |
| $G_\tau$ 基本性质 | `proved` | L3 | §4.2；I1, I2, I6 |
| 和差分解 / 白化 / 轨道能量 / 自核 $e^\beta$ | `proved` | L3 | §4.3；I3–I5, F-* |
| 三类度量之辨（G6） | `proved`（否定性） | L3 | §4.4 |
| 公共不变型唯一（G7） | `proved` | L3（新） | §4.5；J1, J2 |
| $B_QG^{-1}B_Q^{\mathsf T}=I/(1-\tau^2)$ | `proved` | L3 | §5.1；E-* |
| $\|W_g\|^2=d/(1-\tau^2)$ | `proved` | L3 | §5.2；E-*, G-* |
| 统一预算 B3 | `proved`（条件命题；原稿未陈述，标为**新增候选**） | L3 | §5.3；G-* |
| 缺口 $=\lim\|E_N\|^2$ | `proved`（等式）/ 正缺口单例见 G3 | L3 | §5.5；G2, G3 |
| 族内正缺口的一般判定 | `unverified` | — | 仅数值例（X8） |
| `cor:fixedtau` 构造 | `conditional` | L2 | §6.2 |
| "核校正必要"读法 | `refuted` | L3 | §6.3 |
| 速率 / 算子恢复 / "更优" | `unverified` | — | §5.7 |

**关于 novelty**：本轮**未做针对性文献核查**，因此不声明任何结果为首创。P2（闭式 defect）、P4/P5（可对角化与边界）、G7（公共不变型唯一）都是初等线性代数，可能已属经典；B3 是 `thm:budget` 的直接实例化。论文写作时应按"补证/澄清"而非"新定理"定位，除非完成文献检索。
