# R02 · Task A — 四处数学问题的修正：statement

> **文件名声明**：本目录的六个文件名 (`statement.md, proof.md, check_corrections.py,
> results.json, limitations.md, paper_candidate.tex`) 沿用 D0 工作表 §4.2 的**提议**；
> `ROUND_02_FULL_SPEC.md` 只规定了目录 `results/A_corrections/`，未逐项规定文件名。
> 本文件不修改 `paper/`，不访问 GitHub/Notion，不涉及其他模型架构。
>
> **状态词**：只用 `proved / conditional / unverified / refuted / blocked`（SPEC L9）。
> 每条同时记录 **原稿已有 (E1) / R01 自称 (E2) / R02 修正版 (E4)** 三栏（SPEC L9）。
> **"脚本全绿 ≠ 证明"**：`check_corrections.py` 只提供可复算的代数见证；证明在 `proof.md`。
> 本文件中所有 `[C-A1.x]` 记号指向 `results.json` 中同 id 的检查项。

---

## 0. 记号、共同假设与 Eq. (7) 的两种写法

固定前缀长度 $T\ge1$。$A\in\mathbb R^{T\times T}$ 为**因果矩阵**：$A_{ts}=0$ 当 $s>t$。
记

$$
D_A:=\operatorname{diag}(A_{11},\dots,A_{TT}),\qquad
B_A:=A-D_A\ (\text{严格下三角}),\qquad
\hat y\in\mathbb R^{T},\ \hat y_s=y_s\ (s\le T-1),
$$

$\hat y$ 的最后一个坐标不被使用（对应原稿 $\mathbf 1_{s<t}y_s$）。

**共同假设 (H)**：$A_{tt}>0$ 对所有 $t$（原稿 `02_framework.tex` L46–48 的 "positive
diagonal"；对 source 归一化 $A=L$ 自动成立，$L_{tt}=1$）。于是 $A$ 可逆，
$A^{-1}$ 下三角且对角为正。

原稿 Eq. (7)（`paper/sections/02_framework.tex` L34–39，label `eq:direct`）：

$$
v_t^{\ell+1}=v_t^\ell-\eta\sum_{s\le t}A_{t,s}\bigl(v_s^\ell-\mathbf 1_{s<t}y_s\bigr),
\qquad v_t^\ell\in\mathbb R^d .
\tag{7}
$$

按坐标展开即

$$
v^{\ell+1}=v^\ell-\eta\bigl(Av^\ell-B_A\hat y\bigr)
 =v^\ell-\eta\bigl(Av^\ell-(A-D_A)\hat y\bigr).
\tag{7′}
$$

$[C\text{-}A4.1]$ 用符号 4×4 因果矩阵逐坐标核对了 (7)$\Leftrightarrow$(7′)。

**贯穿全篇的一个区分**（A1 的核心）：以下四件事互不等价——

| 记号 | 说法 | 精确含义 |
|---|---|---|
| **(S1)** | 解同一个线性系统 | $v^*$ 是 $Av=b$ 的唯一解 |
| **(S2)** | 最小化残差 | $v^*$ 是某个显式标量函数 $\Phi$ 的唯一整体极小点 |
| **(S3)** | 最小化加权范数 | $v^*$ 是某个 $\tfrac12(Av-b)^\top P(Av-b)$（或 $\tfrac12(v-v^*)^\top M(v-v^*)$）的唯一极小点 |
| **(S4)** | 梯度流 | 更新向量场 $g(v)=Av-b$ **本身**是某个标量势的（负）梯度，$\dot v=-g$ 是梯度流 |

R01 A-P1 的 "不最小化任何损失" 是关于 **(S4)** 正确、关于 **(S2)/(S3)** 错误的断言。

---

## 1. A1 — 固定点与标量优化目标

### 1.1 原句（必须逐字定位）

| 出处 | 原句 |
|---|---|
| `R01-RESULTS/A_normalization/statement.md` §3 P1「含义」 | "被拟合的是**目标序列** $h_t=\kappa_tc_ty_t$，而不是单个算子 $W$：$W_t$ 随 $t$ 变化，**即使在深度固定点也不收敛为常数**。" |
| 同上 §4 表格第 4 行 | "某个标量目标的最优解重合 \| **仅退化情形**（`proved`） \| **只有 $A$ 对称（即无耦合）时才有凸目标**，而此时固定点为 $0$" |
| 同上 §5 第 1 条 | "**固定点在优化什么？** 它**不最小化任何损失**；它**精确求解**下三角系统 $K(c\odot r)=h$……" |
| `A_normalization/00_SUMMARY.md` L6 | "固定点**不最小化任何标量目标**" |
| `A_normalization/limitations.md` §1 第 2 条 | "**固定点 ≠ 最优解。** 迭代没有标量目标" |
| 审计 `INDEPENDENT_AUDIT.md` §3 F1 | 任意可逆 $Av=b$ 的唯一固定点也是 $\arg\min\tfrac12\|Av-b\|^2$；"不要把 A-P1 的真实闭式公式误判为错误" |

### 1.2 精确命题

**A1-P1（固定点 = 线性系统的解；(S1)）— `proved`**
假设 (H)。对任意 $\eta\ne0$、任意 $v^0$，Eq. (7) 的固定点集合恰为单点集
$$
\{v^*\},\qquad v^*=A^{-1}B_A\hat y=A^{-1}(A-D_A)\hat y,
$$
与 $\eta$、$v^0$ 无关。若 $A=DKC$（$D,C$ 正对角，$K_{tt}=\kappa_t$），则
$$
v^*=y-C^{-1}K^{-1}\operatorname{diag}(\kappa)\,C\,y .
$$
*量词*：$\forall T\ge1\ \forall A$ 满足 (H) $\forall \hat y\in\mathbb R^T\ \forall\eta\ne0$。
*证据*：`[C-A1.1] [C-A1.2] [C-A1.15]`。

**A1-P2（固定点是残差泛函的唯一极小点；(S2)）— `proved`**
设 $A\in\mathbb R^{T\times T}$ 实可逆，$b\in\mathbb R^T$ 任意，令
$$
\Phi(v)=\tfrac12\|Av-b\|_2^2 .
$$
则 $\Phi\in C^\infty$，$\nabla\Phi(v)=A^\top(Av-b)$，$\nabla^2\Phi\equiv A^\top A\succeq\sigma_{\min}(A)^2 I_T\succ0$，
故 $\Phi$ 强凸，有唯一整体极小点 $v^*=A^{-1}b$，且 $\Phi(v^*)=0$。
取 $b=B_A\hat y$：**CKD 固定点是标量函数**
$$
\boxed{\ \Phi_{\mathrm{CKD}}(v)=\tfrac12\|Av-B_A\hat y\|_2^2\ }
$$
的唯一整体极小点。更强的结论：对任意 $P\succ0$，$\tfrac12\|Av-b\|_P^2$ 有同一个唯一极小点；
对任意 $M\succ0$，$\tfrac12(v-v^*)^\top M(v-v^*)$ 亦然。
*量词*：$\forall T\ \forall$ 可逆 $A\ \forall b$。*证据*：`[C-A1.3]–[C-A1.6]`。

> **必须同时写出的两点限定**（否则会走到另一个错误方向）：
> (i) $\Phi_{\mathrm{CKD}}$ 是**可行性**泛函（最小值 $0$），它**不是** `thm:budget` 的残差能量
> $\sum_t\|y_t-v_t^*\|^2/\kappa_t$，后者是固定点处的**一个正数**，两者数值不同。
> (ii) 这类目标**不唯一**：给定 $v^*$，任何 $M\succ0$ 都给出一个以 $v^*$ 为唯一极小点的二次型。
> 因此 "存在一个标量目标" 是平凡的；有内容的命题是 **(S4)**。

**A1-P3（欧氏内积下是梯度流 $\iff A$ 对称；(S4)）— `proved`**
令 $g(v)=Av-b$。下列三条等价：
(i) 存在 $\Phi\in C^1(\mathbb R^T)$ 使 $\nabla\Phi=g$；
(ii) $A=A^\top$；
(iii) $\oint_\gamma g\cdot \mathrm d l=0$ 对 $\mathbb R^T$ 中每条闭曲线成立。
当 (ii) 成立时 $\Phi(v)=\tfrac12v^\top Av-b^\top v$，且 $A\succeq0$ 时 $\Phi$ 凸。
*证据*：`[C-A1.7]`（对称情形）、`[C-A1.8]`（$2\times2$ 非对称情形的环路积分 $=A_{21}-A_{12}$）。
*推论*：对 $A=L$（source 归一化，$L_{tt}=1$ 且存在非零次对角元）有 $A\ne A^\top$，
故 (7) **不是** $v$-空间欧氏度量下的梯度下降。

**A1-P4（任意固定常数内积下的梯度流 $\iff A$ 可实对角化）— `proved`**
设 $M\succ0$，$\langle u,w\rangle_M=u^\top Mw$。则 $g$ 是某个 $\Phi$ 的 $M$-梯度
（即 $g=M^{-1}\nabla\Phi$，等价地 $MA$ 对称）$\iff$ $A$ 关于 $\langle\cdot,\cdot\rangle_M$ 自伴。
并且
$$
\exists M\succ0:\ MA\ \text{对称}\iff A\ \text{在}\ \mathbb R\ \text{上可对角化（谱为实且可对角化）}.
$$
对三角矩阵（谱 $=\{A_{tt}\}$ 全实）而言即 "可对角化"。特别地
$$
A=L\ \text{可对角化}\iff L=I_T ,
$$
故 **只要 $L\ne I$（即存在任何非零耦合），就不存在任何固定内积使 (7) 成为梯度流**。
*最小反例*：$T=2$，$L=\begin{pmatrix}1&0\\ \ell&1\end{pmatrix}$，$\ell\ne0$，是特征值 $1$ 的 Jordan 块；
若 $M=\begin{pmatrix}m_{11}&m_{12}\\ m_{12}&m_{22}\end{pmatrix}\succ0$ 使 $ML$ 对称，则
$(ML)_{12}-(ML)_{21}=-\ell\,m_{22}$，故 $m_{22}=0$，与 $M\succ0$ 矛盾。
*证据*：`[C-A1.9]`（无反例：不存在）、`[C-A1.10]`（正例：可对角化 $A$ 有 $M=P^{-\top}P^{-1}$）。
*限定*：$M$ 必须是**状态无关**的常数内积（问题本身的度量）。若允许 $M=M(v)$ 随状态变化，
则"是否梯度"退化为任意向量场都可写成 $g=-M(v)^{-1}\nabla\Phi$ 的平凡陈述，问题失去内容；
见 `limitations.md` §2。

**A1-P5（"自然二次型" $\tfrac12(v-\hat y)^\top A(v-\hat y)$ 不是势函数）— `proved`**
令 $\Psi(v)=\tfrac12(v-\hat y)^\top A(v-\hat y)$。则 $\nabla\Psi=\tfrac12(A+A^\top)(v-\hat y)$，
其驻点集为 $\{v:(A+A^\top)(v-\hat y)=0\}$。若 $A+A^\top$ 可逆，驻点集 $=\{\hat y\}$；
而 $v^*\ne\hat y$ 当且仅当 $D_A\hat y\ne0$。故 $\Psi$ 一般**不以 $v^*$ 为驻点**。
*最小反例*：$A=\begin{pmatrix}1&0\\1&1\end{pmatrix}$，$\hat y=(1,0)$：$v^*=(0,1)$，$\Psi$ 的驻点是 $(1,0)$。
*证据*：`[C-A1.11] [C-A1.12]`。
（这条**支持** R01 §4 表格第 2 行对**这一个** $\Psi$ 的否定，但**不支持**由它推出
"不存在任何标量目标"。）

**A1-P6（无单调欧氏能量；非正规性）— `proved`**
$V(v)=\|v-v^*\|_2^2$ 沿 (7) 满足 $V(v^{\ell+1})=\|(I-\eta A)(v^\ell-v^*)\|_2^2$，故
$V$ 对所有 $v$ 严格下降 $\iff\|I-\eta A\|_2<1$，这**严格强于**收敛判据
$\rho(I-\eta A)=\max_t|1-\eta A_{tt}|<1$。
*最小反例*：$A=\begin{pmatrix}1&0\\2&1\end{pmatrix}$，$\eta=1$：$I-A$ 幂零（$\rho=0$，两步收敛），
但 $\|I-A\|_2=2$，一步把误差放大一倍。
*证据*：`[C-A1.13] [C-A1.14]`。
*注*：$\rho<1$ 时总能解离散 Lyapunov 方程得 $P\succ0$ 使 $V_P(v)=(v-v^*)^\top P(v-v^*)$ 下降，
所以"存在某个二次 Lyapunov 函数"总是真的；它与 (S4) 不是一回事。

### 1.3 对 R01 三句强措辞的判定

| # | R01 原句 | R02 判定 | 依据 |
|---|---|---|---|
| A1-R1 | "固定点不最小化任何（标量）损失/目标" | **`refuted`** | A1-P2：$\Phi_{\mathrm{CKD}}$ 强凸、唯一极小点即 $v^*$ |
| A1-R2 | "只有 $A$ 对称（即无耦合）时才有凸目标" | **`refuted`** | A1-P2 对**任意**可逆 $A$ 成立；$A^\top A\succ0$ 与 $A$ 是否对称无关 |
| A1-R3 | "某个标量目标的最优解与固定点重合仅发生在退化情形" | **`refuted`** | A1-P2：对每个可逆 $A$，整族 $\Phi_P$（$P\succ0$）都以 $v^*$ 为唯一极小点 |
| A1-R4 | "更新方向 $-(Av-b)$ 不是与 $v^*$ 对应的极小化泛函的梯度" | **`proved`（保留）** | A1-P3/P4：$\Phi_{\mathrm{CKD}}$ 的梯度是 $A^\top(Av-b)$，不是 $Av-b$；$A=L\ne I$ 时任何固定内积都不行 |
| A1-R5 | "$W_t$ 即使在深度固定点也不收敛为常数" | **`unverified`（歧义）** | 两种读法：见下 |

**A1-R5 的两种读法**（R02 不替 R01 选读法，只把两种都写清）：

- 读法 (a)："$W_t$ 逐 $t$ 变化，不是常数序列" —— **平凡真**：$W_t-W_{t-1}=c_tr_t\phi_t^*$（$c=1$ 时），
  只要 $r_t\ne0$ 就变。但它**推不出** "没有标量目标"，与 A1-P2 无冲突。
- 读法 (b)："$W_t$ 没有极限" —— **无证据**。`thm:budget` 的证明只给
  $\|W_g-W_t\|_{\mathrm{HS}}$ 单调下降并收敛；$W_t$ 是否作为算子收敛是另一个问题（见 `limitations.md` §3）。
  无论哪种，都**不能**用来支持 A1-R1。

### 1.4 A1 的一句话结论（可直接进正文）

> CKD 的固定点是**因果线性系统** $Av=(A-D_A)\hat y$ 的唯一解，因此也是强凸可行性泛函
> $\tfrac12\|Av-(A-D_A)\hat y\|^2$ 的唯一极小点；但 Eq. (7) 的**更新方向**是这个泛函梯度
> $A^\top(Av-B_A\hat y)$ 的**不同**对象——只有当 $A$ 对称时 $Av-B_A\hat y$ 才是梯度，
> 而当 $A=L\ne I$ 时**不存在任何固定内积**使之成为梯度流。
> 所以正确的二分不是 "最小化/不最小化"，而是 "**有无变分刻画**" 与 "**算法是不是该刻画的梯度下降**"。

---

## 2. A2 — Theorem 3 在 $\tau=0$ 的边界

### 2.1 原句

| 出处 | 原句 |
|---|---|
| 原稿 `03_main_results.tex` L105–114（`thm:geometry`） | "Fix $\tau\in(-1,1)$ … Then $C^\top G_\tau C=G_\tau\iff A_2\in O(d),\ A_1=\tau(A_2-I_d)$." |
| 原稿 L115–116 | "The family has nonzero coefficients on both lags when $\tau\ne0$ and $A_2\ne I_d$." |
| 原稿 `cor:fixedtau` L123–124 | "Fix $d\ge1$ and $0<|\tau|<1$ …" |
| R01 C `statement.md` P6（L251） | "在族内（$A_2=Q\in O(d)$，$A_1=\tau(Q-I)$），$A_1=cA_2$（某 $c\in\mathbb R$）$\iff Q\in\{I,-I\}$。"（状态 `proved`） |
| R01 C `proof.md` Prop 3.9（L140–145） | 证明中写 "若 $c=\tau$ 则 $0=\tau I$ 矛盾（$\tau\ne0$）" —— **把 $\tau\ne0$ 当作显然**，未列入假设 |
| R01 C `check_blocks.py` H5（L556–579） | `for tau in (0.3, -0.6)`；`Q=±I` 的显式用例取 `tau=0.3`。**从未采样 $\tau=0$** |
| 审计 F2 | $\tau=0$ 时 $A_1=\tau(Q-I)=0$，任意 $Q$ 都 "零倍共线"；取 $Q=[[0,-1],[1,0]]$ 即反例；"原稿 Theorem 3 不受影响" |

### 2.2 精确命题

记 $C=\begin{pmatrix}A_1&A_2\\ I_d&0\end{pmatrix}$，$G_\tau=\begin{pmatrix}I_d&\tau I_d\\ \tau I_d&I_d\end{pmatrix}$。

**A2-P1（Theorem 3 在 $\tau=0$ 成立，且对一切实 $\tau$ 成立）— `proved`**
$$
C^\top G_\tau C=G_\tau\iff A_2\in O(d)\ \text{且}\ A_1=\tau(A_2-I_d),
\qquad \forall\tau\in\mathbb R,\ \forall d\ge1 .
$$
特别地 $\tau=0$ 时 $G_0=I_{2d}$，等价式退化为
$$
C^\top C=I_{2d}\iff A_1=0\ \text{且}\ A_2\in O(d),
$$
**无任何例外**。证明只用到分块相乘与 $A_2$ 可逆（$A_2^\top A_2=I$ 给出）；
$\tau\in(-1,1)$ 这个区间限制只服务于 $G_\tau\succ0$（$|\tau|<1$ 时），与等价式无关。
*证据*：`[C-A2.1]`（分块式符号化）、`[C-A2.2] [C-A2.3]`（$\tau=0$ 时 $A_1^\top A_1=0\Rightarrow A_1=0$）、
`[C-A2.4]`。

**A2-P2（R01 C-P6 按原文在 $\tau=0$ 为假）— `refuted`**
取 $d=2$、$\tau=0$、$Q=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$（旋转 $\pi/2$），$A_2=Q$、$A_1=0$。则
$Q^\top Q=I_2$、$Q\ne\pm I_2$、$C^\top G_0C=G_0$，而 $A_1=0\cdot A_2$。
故 "允许零倍数" 的读法下，满足 $A_1=cA_2$ 的 $Q$ 是**整个** $O(d)$，不是 $\{I,-I\}$。
*证据*：`[C-A2.4] [C-A2.5] [C-A2.6]`。

**A2-P3（修正后的 P6，可用于正文）— `proved`**
设 $\tau\ne0$（不需要 $|\tau|<1$），$d\ge1$，$Q\in O(d)$，$A_2=Q$，$A_1=\tau(Q-I_d)$。则
$$
\exists c\in\mathbb R:\ A_1=cA_2\iff Q\in\{I_d,-I_d\},
$$
且对应的 $c$ 唯一：$Q=I_d\Rightarrow c=0$；$Q=-I_d\Rightarrow c=2\tau$。
**$\tau\ne0$ 是本质的**：$c=\tau$ 会强制 $\tau=0$。
*证据*：`[C-A2.7]`（精确有理 $Q$ 的穷举：$I,-I,\text{rot}_{90},\text{reflection},\text{Pythagorean rotation}$）、
`[C-A2.8]`（符号化：非对角方程恰为 $(\tau-c)Q_{12}=0$ 与 $(\tau-c)Q_{21}=0$）。

**A2-P4（$\tau=0$ 的二义性：不是"多一个例外"，而是谓词失去内容）— `proved`**
$\tau=0$ 时 $A_1\equiv0$。于是
- 读法 **(Z)**（$\propto$ 允许零倍数，$c\in\mathbb R$）：满足者 = $O(d)$，谓词**恒真**；
- 读法 **(N)**（共线 = 存在 $c\ne0$）：满足者 = $\varnothing$（因 $cA_2$ 必可逆、$A_1=0$），谓词**恒假**。
两种读法下，P6 的结论 $\{I,-I\}$ 都不对。因此正确写法是把 $\tau\ne0$ 写进假设，
而不是在 $\tau=0$ 上补一条特例。
*证据*：`[C-A2.6]`（唯一解 $c=0$，无非零解）。

**A2-P5（$\tau\to0$：哪些连续、哪些跳变）— `proved`**
设 $\mathcal S(\tau)=\{(A_1,A_2):C^\top G_\tau C=G_\tau\}$。
1. **等距方程本身连续**：$\tau\mapsto C^\top G_\tau C-G_\tau$ 是 $\tau$ 的多项式，
   $\mathcal S(\tau)\to\mathcal S(0)$ 在 Hausdorff 距离下成立，且对每个固定 $Q$ 有
   $\|A_1(\tau)\|_F=|\tau|\,\|Q-I\|_F\le2\sqrt d\,|\tau|\to0$。
   解集维数也不跳：$\dim\mathcal S(\tau)=d(d-1)/2$ 对 $\tau=0$ 同样成立。
2. **共线谓词跳变**：对 $Q\notin\{I,-I\}$，$\tau\ne0$ 时恒假，$\tau=0$ 时按读法 (Z) 恒真。
   对 $Q=-I$，倍数 $c=2\tau\to0$：表示参数跳变（极限存在但不连续地等于 $\tau=0$ 的值）。
3. **一步映射退化（结构性跳变）**：$\tau=0$ 时 $x_{t+1}=Qx_{t-1}$，故轨道按时间奇偶**解耦**：
   $$
   p_{t+2}=(Q\oplus Q)\,p_t .
   $$
   $\tau\ne0$ 时没有这个恒等式。因此**动力学结论不能连续延拓到 $\tau=0$**。
4. **Cor 2 的原料连续**：$R=G_\tau^{1/2}\to I_{2d}$，$s_\tau^2=p_1^\top G_\tau p_1\to\|p_1\|^2$，
   $\kappa\equiv e$ 不变，预算常数 $d/(1-\tau^2)\to d$。故 $\tau=0$ 在代数上无障碍。
*证据*：`[C-A2.10]`（等距恒等式对 $\tau=10^{-1},10^{-2},10^{-6}$ 精确成立且 $\|A_1\|\to0$）、
`[C-A2.11]`（$c=2\tau\to0$）、`[C-A2.12]`（奇偶解耦，整数精确）、`[C-A2.13]`（$\tau\ne0$ 无解耦）。

**A2-P6（原稿/Cor 2 的陈述层修正建议）— `proved`（代数部分）**
1. `thm:geometry` **无需修改**（A2-P1），且可在正文注明 "the equivalence is algebraic and
   holds for every real $\tau$; the interval $|\tau|<1$ only ensures $G_\tau\succ0$"。
2. `cor:fixedtau` 的 $0<|\tau|<1$ **不必要地**排除了 $\tau=0$：A2-P5(4) 显示所有原料在 $\tau=0$ 有定义
   且连续。是否真正闭合 exact-token 构造属 Task B 的对象，本文只主张"$\tau=0$ 无代数障碍"。
3. 若要保留 $0<|\tau|$，应**明确写出**理由（例如避免 $A_1$ 参数化失去单射性），
   而不是让 Theorem 3 的定义域与 Corollary 2 的定义域静默不一致（D1 的 R-13 / V-11）。
4. Thm 3 之后那句 "nonzero coefficients on both lags when $\tau\ne0$…" 本身**正确**，
   但需注意它在 $\tau=0$ 时失效（$A_1\equiv0$）——这句话已经是条件句，故不必改，只需不误用。

**A2-P7（旧 H5 为何未检出）— `proved`（代码事实）**
1. `check_blocks.py` 的 H5 只采样 $\tau\in\{0.3,-0.6\}$，显式 $Q=\pm I$ 用例取 $\tau=0.3$；**从未取 $\tau=0$**。
2. 即使在 $\tau=0$ 采样，该检查用最小二乘拟合 $c=\langle A_1,A_2\rangle/\|A_2\|^2$ 后判
   $\|A_1-cA_2\|<10^{-9}$；$\tau=0$ 时 $A_1=0$ 使该量恒为 $0$，会把"零倍共线"判为 `found`，
   于是 `ok = (found == 0)` 失败——即**检查会报错，但报的是"命题为假"，而不是"$\tau=0$ 未覆盖"**。
   我们在 `[C-A2.9]` 精确重算：$\tau=0$ 时 $5/5$ 个 $Q$ 都被判为共线。
3. 结论：这是**测试覆盖缺口**，不是数值误差。修正办法是把 $\tau=0$ 作为**独立用例**，
   断言"读法 (Z) 下共线"与"读法 (N) 下不共线"，并把 $\tau\ne0$ 的断言分开。

---

## 3. A3 — 持续激励（PE）的准确定义

### 3.1 原句

| 出处 | 原句 |
|---|---|
| R01 B `statement.md` P7（L239–250） | "协方差意义下的持续激励（甚至 $\lambda_{\min}(\sum u_tu_t^\top/T)\ge0.27$）**不能**推出算子恢复"；"即**经典的持续激励条件（协方差正定、特征值有正下界）成立，算子仍不恢复**" |
| R01 B `proof.md` §8.1 | 用 $\varphi_t=\log t+0.3$ 的轨道证明平均协方差有正下界 |
| 审计 F3 | 全前缀平均有正定极限，但固定窗口 $L=20$ 的窗口 Gram 最小特征值 $\to0$，**不满足**对所有起点一致下界的 PE 定义；应撤回无条件的"经典 PE 也不够" |
| 原稿 | **没有** PE 定义；`thm:budget` 只给 $\sum\|r_t\|^2/\kappa_t\le\|W_g\|^2$ 与 $\|r_t\|\to0$（`03_main_results.tex` L45–61） |

### 3.2 四个定义（量词必须逐字读）

设 $u_t\in\mathbb R^m\setminus\{0\}$，$S_T:=\sum_{t=1}^T u_tu_t^\top$，$m\ge1$。

**D1（前缀满秩）**：$\exists T\ge1$ 使 $\lambda_{\min}(S_T)>0$。*时间范围*：某个有限前缀。*量词*：$\exists T$。

**D2（渐近协方差 PE）**：
$$
\liminf_{T\to\infty}\lambda_{\min}\!\left(\tfrac1T S_T\right)>0
\iff \exists\mu>0\ \exists T_0\ \forall T\ge T_0:\ S_T\succeq \mu T I .
$$
*时间范围*：全体前缀的**平均**（Cesàro 意义）。允许任意长的低激励段，只要被其它段补偿。

**D3（一致滑动窗口 PE，SPEC L31 的形式）**：
$$
\exists L\ge1\ \exists\mu>0\ \forall t\ge1:\ \sum_{s=t}^{t+L-1}u_su_s^\top\succeq\mu I .
$$
*时间范围*：**每个**长度 $L$ 的窗口，无平均、无 "$t$ 充分大"。这是 $\forall t$ 的一致条件。

**D4（角度平方和，R01-B 的 T4 判据；$m=2$、$\|u_t\|=1$）**：
写 $u_t=(\cos\theta_t,\sin\theta_t)$，$\Delta_s=\theta_{s+1}-\theta_s$（取展开角），条件为
$$
\sum_{s\ge1}\Delta_s^2=\infty .
$$
（作为恢复判据时另需 $\sup_s|\Delta_s|\le\pi/2-\delta$，$\delta>0$；若角度跨过 $\pi$，
用模 $\pi$ 的角差 $\tilde\Delta_s\in[-\pi/2,\pi/2]$，见 `limitations.md` §4.2。）
*时间范围*：整条尾部的**和**。

**D5（块压缩，供对照）**：$\exists L,\gamma\in(0,1]$ 使 $\|P_{t+L-1}\cdots P_t\|\le1-\gamma$ 对所有 $t$，
$P_t=I-u_tu_t^\top$。这是**乘积范数**条件，不是 Gram 下界（与 D3 的关系见 A3-T9 / A3-T11）。

### 3.3 相互关系（含反例）

**A3-T1（D3 $\Rightarrow$ D2）— `proved`**
若 D3 以 $(L,\mu)$ 成立，则对不相交窗口求和得 $S_T\succeq\mu\lfloor T/L\rfloor I$，故
$\lambda_{\min}(S_T/T)\ge\frac{\mu}{L}(1-\frac{L}{T})\to\frac{\mu}{L}>0$。
*证据*：`[C-A3.1] [C-A3.2]`。

**A3-T2（D2 $\not\Rightarrow$ D3）— `proved`（解析）**
取 $u_t=(\cos\varphi_t,\sin\varphi_t)$，$\varphi_t=\log t+0.3$。则
1. **D2 成立**：$z_T:=\sum_{t\le T}t^{2i}$ 满足 $S_T=\frac T2I+\frac12\begin{pmatrix}\Re z_T&\Im z_T\\ \Im z_T&-\Re z_T\end{pmatrix}$，
   后者的特征值为 $\pm\frac12|z_T|$，故 $\lambda_{\min}(S_T/T)=\frac12-\frac{|z_T|}{2T}$。
   Euler–Maclaurin 给 $|z_T|/T\to1/\sqrt5$，而初等和–积分不等式给**显式**界
   $$
   |z_T|\le \frac{T+1}{\sqrt5}+1+2\log T ,
   $$
   于是 $\liminf_T\lambda_{\min}(S_T/T)=\frac12-\frac1{2\sqrt5}=0.276393\ldots>0$。
2. **D3 失败（对每个固定 $L$）**：第 $t$ 个窗口的角度落在宽 $w_t=\log\frac{t+L-1}{t}\le\frac{L-1}{t}$ 的弧内。
   落在半宽 $h$ 弧内的 $L$ 个单位向量满足 $\lambda_{\min}(\sum u_su_s^\top)\le L\sin^2h$，故
   $\lambda_{\min}(S_{t,L})\le L\sin^2(w_t/2)\to0$。于是**任何**固定 $L$ 都没有一致正下界。
*证据*：`[C-A3.3]`（$\lambda_{\min}$ 稳定在 $0.2764$）、`[C-A3.4]`（显式界的数值核验）、
`[C-A3.5]`（$L=20$ 窗口 $\lambda_{\min}:0.0556\to6.6\times10^{-8}$）。

**A3-T3（D3 $\Rightarrow$ D4，$m=2$，$\|u_s\|=1$）— `proved`**
设 D3 以 $(L,\mu)$ 成立，$h_0=\arcsin\sqrt{\mu/L}$。对任一窗口，
$\lambda_{\min}\ge\mu$ 迫使该窗口的角度**不能**落在半宽 $<h_0$ 的弧内（否则用弧的法向 $w^\perp$ 得
$w^{\perp\top}Sw^\perp\le L\sin^2h<\mu$）。故每个窗口的角度跨幅 $\ge2h_0$；
跨幅 $\le$ 窗口内变差 $\sum_{s=t}^{t+L-2}|\Delta_s|$。对不相交窗口求和：
$$
\sum_{s\le T}|\Delta_s|\ \ge\ 2h_0\Bigl\lfloor\frac TL\Bigr\rfloor ,
$$
再由 Cauchy–Schwarz $\sum_{s\le T}\Delta_s^2\ge\frac1T(\sum_{s\le T}|\Delta_s|)^2\ge\frac{4h_0^2}{T}\lfloor T/L\rfloor^2\to\infty$。
*证据*：`[C-A3.9]`（弧内界）、`[C-A3.10]`（周期轨道的 $\sum\Delta^2$ 线性增长）。

**A3-T4（D4 $\not\Rightarrow$ D2）— `proved`**
构造：把时间分成块 $k=1,2,\dots$，第 $k$ 块长 $2(1+k)$，前半取 $\theta=0$、后半取 $\theta=\delta_k:=k^{-1/2}$。
则
1. $\sum_s\Delta_s^2=2\sum_k\delta_k^2=2\sum_k\frac1k=\infty$（D4）；
2. 时间在两种方向间各占约一半，而所有偏离量 $\delta_k\to0$，故
   $S_T/T\to u_0u_0^\top$（秩一），$\lambda_{\min}(S_T/T)\to0$（D2 失败）；
3. 同理 D3 也失败（长驻留窗口内 $\lambda_{\min}=0$）。
*证据*：`[C-A3.8]`（数值：$\sum\Delta^2$ 的对数式增长、$\lambda_{\min}\sim1/(2K)\to0$、$\prod|\cos\Delta|\to0$）。
*含义*：**算子恢复并不蕴含协方差 PE**。因此 "PE $\Rightarrow$ 恢复" 与 "恢复 $\Rightarrow$ PE" 两个方向都要单独说。

**A3-T5（D2 $\not\Rightarrow$ D4）— `proved`**
同一个 $\log t$ 轨道：$\Delta_s=\log(1+1/s)$，$\sum_s\Delta_s^2\le\sum_s s^{-2}=\pi^2/6<\infty$。
*证据*：`[C-A3.3]`（D2 成立）与 `[C-A3.5]`（角度增量可和）。

**A3-T6（D1 严格弱于 D2、D3）— `proved`**
$u_1=e_1,u_2=e_2$，$u_t=e_1\ (t\ge3)$：D1 以 $T=2$ 成立；$\lambda_{\min}(S_T/T)\to0$（D2 失败）；
任何窗口 $t\ge3$ 的 Gram 秩一（D3 失败）。

**A3-T7（D2 对置换不变；D3、D4 不然）— `proved`**
$S_T$ 是普通求和，故 $(u_t)$ 的任意置换不改变 $S_T$（从而不改变 D1、D2）。
D3 依赖**窗口**、D4 依赖**相邻角差**，都不是置换不变的。
*最小成对反例*（同一多重集、不同次序）：$N$ 个角 $0$ 与 $N$ 个角 $\varepsilon$。
- 次序 A（先全 $0$ 后全 $\varepsilon$）：$\sum\Delta^2=\varepsilon^2$；
- 次序 B（交替）：$\sum\Delta^2=(2N-1)\varepsilon^2$。
两者 $S_{2N}$ **完全相同**，故 D1/D2 相同；但恢复行为不同（次序 B 中 $\prod|\cos\Delta|\to0$，A 中不）。
*证据*：`[C-A3.6]`（符号化 $\varepsilon,N$）、`[C-A3.7]`（置换保持 $S_T$）。
*推论*：**任何仅依赖多重集/协方差的（置换不变的）条件都不可能单独推出算子恢复**，
因为恢复是路径性质。这条给出了 "协方差 PE 不足" 的**结构性**理由，弱于（但独立于）A3-T2 的具体反例。

**A3-T8（D4 $\not\Rightarrow$ D3）— `proved`**：由 A3-T4 的构造（D4 成立、D3 失败）；也由
D3$\Rightarrow$D2 与 T4 的 D2 失败直接得到。

**A3-T9（"角度覆盖" 与 D3）— `proved`（一个方向）**
定义 **D6（一致角度覆盖）**：$\exists L,h>0$ 使每个长度 $L$ 窗口的角度跨幅 $\ge2h$。
A3-T3 证明 **D3 $\Rightarrow$ D6**（$h=h_0=\arcsin\sqrt{\mu/L}$）。
反向（D6 $\Rightarrow$ D3 或 D5）需要额外的紧性/常数论证，**属于 Task D 的对象**，
本文不主张；标 **`unverified`**。

### 3.4 "PE 不足以推出算子恢复" 的**确切**版本

**A3-T10（`refuted`，精确陈述）**
设 $m=2$、$\|u_t\|=1$、$E_t=E_0P_1\cdots P_t$、$E_0\ne0$。则
$$
\text{D2}\ \not\Rightarrow\ \|E_t\|_2\to0 .
$$
**证明**：$\log t$ 轨道满足 D2（A3-T2），而由引理 3.1（余弦乘积公式）
$\|E_t\|=\|E_1\|\prod_{s<t}|\cos\Delta_s|$，其中 $\sum\Delta_s^2\le\pi^2/6<\infty$ 且 $|\Delta_s|\le\log2<\pi/2$，
故 $\prod|\cos\Delta_s|\ge e^{-C\sum\Delta_s^2}>0$，极限严格为正。
*证据*：`[C-A3.3] [C-A3.5]`。

**A3-T11（D3 $\Rightarrow$ 恢复；`proved`（$m=2$）/ `unverified`（$m>2$））**
$m=2$、$\|u_s\|=1$ 时，$\lambda_{\min}(S_{t,L})\ge\mu$ 迫使窗口内**直线方向**（$\theta\bmod\pi$）的跨幅
$\ge2h_0$（$\sin h_0=\sqrt{\mu/L}$，仍由引理 3.0 的测试函数论证）。于是窗口内
$\sum_s\tilde\Delta_s^2\ge(2h_0)^2/(L-1)$（$\tilde\Delta_s$ 为模 $\pi$ 的角差，窗口的 $L$ 个点含 $L-1$ 个增量，Cauchy–Schwarz），
再由引理 3.1 与 $-\log\cos x\ge x^2/2$（$|x|<\pi/2$）得
$$
\frac{\|E_{t+L-1}\|}{\|E_t\|}=\prod_{s=t}^{t+L-2}|\cos\Delta_s|\;\le\;\exp\Bigl(-\tfrac12\textstyle\sum_s\tilde\Delta_s^2\Bigr)
\;\le\;e^{-2h_0^2/(L-1)}=:q<1 .
$$
故 $\|E_{1+k(L-1)}\|\le q^k\|E_1\|\to0$，且是几何速率。
注意这条路**不经过 D4**，也不需要"角度增量不超过 $\pi/2-\delta$"的额外假设。
$m>2$ 的一般版本（窗口 Gram 下界 $\Rightarrow$ 投影积统一压缩）是 **Task D** 的对象，本文标 `unverified`。
*证据*：`[C-A3.11]`（周期轨道上 $q_{\rm bound}=0.839<1$，实际窗口乘积 $0.0884$）。

**A3-T12（PE 是数据轨道的性质，不是算法的性质）— `proved`（平凡但必须写出）**
D1–D6 全部只涉及 $(u_t)$，即 $p_t/\|p_t\|$ 的**方向序列**；它们对 $y_t$、$W_*$、更新规则一无所知。
恢复定理需要**另外**三条假设：
(a) 精确可实现性 $y_t=W_*p_t$（无噪声）；
(b) 固定增益投影结构 $P_t=I-u_tu_t^\top$（不是 RLS 的递减增益）；
(c) $\kappa_t=\|p_t\|^2$ 有正下界与上界。
缺 (a) 时，即使 D3 完美成立也不能"恢复"：$y_t=W_*p_t+e_t$ 时 $E_t$ 的极限含 $e$ 的累积项。
缺 (b) 时，D2 对 RLS 型估计器足够、对定步长投影不够——这正是 A3-T10 的机制。
**因此，"PE 定义" 与 "恢复定理的条件" 必须分开陈述；把 (a)(b)(c) 混进 "PE" 会让命题无法判定。**

### 3.5 A3 的一句话结论

> 三个（四个）"PE" 互不等价：D3 $\Rightarrow$ D2 且 D3 $\Rightarrow$ D4，但 D2 $\not\Rightarrow$ D3、
> D2 $\not\Rightarrow$ D4、D4 $\not\Rightarrow$ D2。因此 "协方差 PE 不足" 只在 D2 这一层成立
> （`refuted` 的是 "D2 $\Rightarrow$ 恢复"），不能升级为 "经典 PE 不足"；
> 而 D2 不足的**结构性**原因是它置换不变、恢复是路径性质（A3-T7）。

---

## 4. A4 — Eq. (7) 的对角排除

### 4.1 原句

| 出处 | 原句 |
|---|---|
| 原稿 `02_framework.tex` L34–39 | $v_t^{\ell+1}=v_t^\ell-\eta\sum_{s\le t}A_{t,s}(v_s^\ell-\mathbf 1_{s<t}y_s)$ |
| R01 C `proof.md` §6 Prop 6.1（L310–317） | "本审查独立：$v^{\ell+1}=v^\ell-L(v^\ell-\hat y)$，固定点 $Lv^*=L\hat y$，相减" |
| R01 C `statement.md` §6.1（L410–412） | 同上，并据此断言 $\|v_T^{(T)}-\bar y_T\|=\|r_T\|$ |
| R01 A `statement.md` §1.1（L45–47） | **正确**：$v^{\ell+1}=v^\ell-\eta(Av^\ell-(A-D_A)\hat y)$，并注明 "$D_A:=\operatorname{diag}(A)$" |
| 审计 F5 | 原稿 Eq. (7) 的准确矩阵形式为 $v^{\ell+1}=v^\ell-Lv^\ell+(L-\operatorname{diag}L)\hat y$；C 少了对角排除项 |

**核实结论**：**原稿 Eq. (7) 没有遗漏**——指标 $\mathbf 1_{s<t}$ 正是对角排除。
"遗漏" 发生在 R01-C 把 (7) **矩阵化**的那一步。任务描述中 "审计 F5 指出 Eq. (7) 少
$(L-\operatorname{diag}L)\hat y$ 项" 应精确化为："**C 的矩阵形式**少了该项；原稿的坐标形式本身正确。"

### 4.2 精确命题

**A4-P1（Eq. (7) = (7′)，无遗漏）— `proved`**
对任意因果 $A$、任意 $v,y$，(7) 的坐标和恒等于 $Av-B_A\hat y=Av-(A-D_A)\hat y$。
*证据*：`[C-A4.1]`（符号 4×4）、`[C-A4.4]`（审计所写形式与 (7) 一步映射的符号恒等）。

**A4-P2（C 的形式是另一个映射）— `refuted`（作为对 (7) 的矩阵化）**
$$
\text{(7)}\ \text{的映射}=v-\eta(Av-B_A\hat y),\qquad
\text{C 的映射}=v-L(v-\hat y).
$$
两者相等 $\iff B_A=A$ $\iff D_A=0$（`[C-A4.9]`）。对 $A=L$（$L_{tt}=1$）二者不同。
*最小 2×2 反例*：$T=2$、$L=\begin{pmatrix}1&0\\1&1\end{pmatrix}$、$\hat y=(1,0)$、$v^0=0$：
$$
\text{(7)}:\ v^{(1)}=(0,1),\qquad \text{C}:\ v^{(1)}=(1,1).
$$
*证据*：`[C-A4.2] [C-A4.3]`。

**A4-P3（固定点不同：$v^*$ vs $\hat y$）— `proved`**
- (7) 的固定点：$Av^*=B_A\hat y$，即 $v^*=A^{-1}B_A\hat y$；对 $A=L=I+B$ 得 $v^*=(I+B)^{-1}B\hat y$。
- C 的固定点：$L(v^{**}-\hat y)=0\Rightarrow v^{**}=\hat y$（$L$ 可逆）。
二者相等 $\iff B\hat y=0$（一般 $\ne$）。故 C 的形式把"拟合目标序列"偷换成了"复制目标"。
*证据*：`[C-A4.2]`。

**A4-P4（修正后的误差递推与深度终止）— `proved`**
设 (H)，$\eta>0$，$v^*$ 为 (7) 的固定点，$e^\ell=v^\ell-v^*$。则
$$
e^{\ell+1}=(I-\eta A)e^\ell,\qquad e^\ell=(I-\eta A)^\ell e^0 .
$$
若 $A$ 三角，$\operatorname{spec}(I-\eta A)=\{1-\eta A_{tt}\}$，故对所有 $v^0$ 收敛 $\iff\max_t|1-\eta A_{tt}|<1$。
$I-\eta A$ 幂零 $\iff\eta A_{tt}=1\ \forall t$。取 $A=L$、$\eta=1$：$I-L=-B$ 严格下三角，故
$$
(I-L)^T=0,\qquad v^{(\ell)}=v^*\ \ (\ell\ge T),
$$
且当 $v^0=0$ 时 $\ell\ge T-1$ 即达（因 $v^*_1=0$，而 $B$ 每作用一次把支撑下移一格）。
*证据*：`[C-A4.5] [C-A4.6] [C-A4.8]`。

**A4-P5（遗漏项的影响：极限变了，收敛率/层数没变）— `proved`**
两个映射的误差矩阵**相同**（都是 $I-\eta A$，只是中心不同：$v^*$ 与 $\hat y$）。因此
- 收敛判据、收敛速率、$T$ 层精确终止**完全不变**；
- **极限不同**：$\hat y$ 而非 $v^*$；
- 关键恒等式 $\|v_T^{(T)}-\bar y_T\|=\|r_T\|$ **只在正确映射下成立**；在 C 的映射下左边恒为 $0$
  （$v^{(T)}=\hat y$），右边 $\|r_T\|\ne0$，恒等式变成 "$0=\|r_T\|$"，即**空洞地"成立"**。
  这正是为什么 C 的证明"看起来闭合"却证错了对象。
*证据*：`[C-A4.7] [C-A4.10]`。

**A4-P6（C 的形式在何种读法下正确）— `proved`**
C 的形式 $v-L(v-\hat y)$ 正确，当且仅当 $\operatorname{diag}(L)=0$（即 $A$ 严格下三角、不含自项）。
在 source 归一化下 $L_{tt}=1$，故该读法**不适用**。
另一条"救活"C 的读法：若把被拟合对象重新定义为 $y$ 本身并把 $r_T$ 重新定义为 $y_T-v_T^{(T)}$，
则该式自洽——但它证明的是"复制输入"，与 `cor:fixedtau` 要证的 $\lim\|v_T^{(T)}-\bar x_{T+1}\|=0$ 不是同一命题。
*证据*：`[C-A4.9]`。

### 4.3 修正后的 C 命题（可直接替换 C 的 Prop 6.1）

> **Proposition 6.1′.** 固定前缀 $T$，$A=L$（$L_{t,s}=\mathbf 1_{s\le t}K(p_t,p_s)/\kappa_s$，$L_{tt}=1$），$\eta=1$，
> $\hat y$ 为移位目标向量。则 (7) 的迭代满足 $v^{(\ell)}=v^*+(I-L)^\ell(v^0-v^*)$；$I-L$ 严格下三角，
> 故 $(I-L)^T=0$，$v^{(T)}=v^*$；且
> $$\|v_T^{(T)}-\bar y_T\|=\|v_T^*-\bar y_T\|=\|r_T\| .$$
> **证明**见 `proof.md` §4.4。

---

## 5. 汇总：状态与论文位置（与 `results.json` 的 `status_table` 一致）

| ID | 对象 | 状态 | 论文位置 |
|---|---|---|---|
| A1-P1 | 固定点 = 因果线性系统的唯一解 | `proved` | 附录（支撑 `lem:target`） |
| A1-P2 | 固定点 = 强凸可行性泛函的唯一极小点 | `proved` | **正文**（2–3 句） |
| A1-P3 | 欧氏梯度流 $\iff A=A^\top$ | `proved` | **正文** Remark |
| A1-P4 | 任意固定内积下梯度流 $\iff A$ 可对角化；$L\ne I$ 时不可能 | `proved` | 附录 |
| A1-P5 | $\tfrac12(v-\hat y)^\top A(v-\hat y)$ 不是势函数 | `proved` | 附录脚注 |
| A1-P6 | 无单调欧氏能量（非正规性） | `proved` | 附录 Remark |
| A1-R1/R2/R3 | "不最小化任何损失 / 只有对称才有凸目标 / 只在退化情形重合" | `refuted` | **须删除或改写** |
| A1-R4 | 更新方向不是该泛函的梯度 | `proved` | 保留（正文） |
| A1-R5 | "$W_t$ 不收敛为常数" | `unverified`（歧义） | 不进正文；交 E 用正确版本 |
| A2-P1 | Theorem 3 在 $\tau=0$（及一切实 $\tau$）成立 | `proved` | 正文可加一句 |
| A2-P2 | C-P6 在 $\tau=0$ 为假 | `refuted` | 须改 |
| A2-P3 | 修正 P6（$\tau\ne0$，$c\in\{0,2\tau\}$） | `proved` | **正文** |
| A2-P4 | $\tau=0$ 的二义性（读法 Z / N） | `proved` | **正文**一句话 |
| A2-P5 | $\tau\to0$ 的连续与跳变清单 | `proved` | 附录 Remark |
| A2-P6 | `cor:fixedtau` 排除 $\tau=0$ 无必要 | `proved`（代数部分） | 陈述层修正 |
| A2-P7 | 旧 H5 未覆盖 $\tau=0$ | `proved`（代码事实） | 报告 |
| A3-D1–D6 | 四个（六个）PE 定义 | 定义 | **正文** PE 小节 |
| A3-T1 | D3 $\Rightarrow$ D2 | `proved` | **正文** |
| A3-T2 | D2 $\not\Rightarrow$ D3（$\log t$，解析） | `proved` | **正文** 反例 |
| A3-T3 | D3 $\Rightarrow$ D4（角度跨幅引理） | `proved` | 附录 |
| A3-T4 | D4 $\not\Rightarrow$ D2（稀疏回归轨道） | `proved` | 附录反例 |
| A3-T5 | D2 $\not\Rightarrow$ D4（$\log t$） | `proved` | 正文 |
| A3-T6 | D1 严格弱 | `proved` | 正文 |
| A3-T7 | 置换不变条件不能推出恢复（次序反例） | `proved` | **正文** Remark |
| A3-T8 | D4 $\not\Rightarrow$ D3 | `proved` | 附录 |
| A3-T9 | D3 $\Rightarrow$ 角度覆盖；反向属 Task D | `proved` / `unverified` | 正文一句 |
| A3-T10 | "D2 $\Rightarrow$ 恢复" 为假（定陈述） | `refuted` | **正文** 精确定义的否定 |
| A3-T11 | D3 $\Rightarrow$ 恢复（$m=2$）；$m>2$ 归 Task D | `proved` / `unverified` | 附录 |
| A3-T12 | PE 是轨道性质，恢复定理另需 (a)(b)(c) | `proved` | 正文 |
| A4-P1 | Eq. (7) 正确、无遗漏 | `proved` | 无需改原稿 |
| A4-P2 | C 的映射是另一个映射 | `refuted` | 须改 C 的证明 |
| A4-P3 | 两个固定点不同（$v^*$ vs $\hat y$） | `proved` | 附录 |
| A4-P4 | 修正后的误差递推与 $T$ 层终止 | `proved` | **Cor 2 的附录证明** |
| A4-P5 | 遗漏项改变极限、不改变层数 | `proved` | 报告 + 附录 |
| A4-P6 | C 的形式仅在 $\operatorname{diag}(A)=0$ 时正确 | `proved` | 脚注 |

---

## 6. 交给数学合作者的问题（不在本任务内解决）

1. **A1**：$W_t$ 作为算子是否收敛（A1-R5 读法 (b)）——`thm:budget` 只给范数单调收敛。
   若要写"$W_t$ 不收敛"，需要一个 $\|E_t\|$ 收敛但 $E_t$ 不收敛的显式例子；本文未构造。
2. **A2**：$\tau\to0$ 时 $Q\mapsto(A_1,A_2)$ 失去单射性，是否影响 Task B 中"参数不依赖 $Q$"的表述。
3. **A3**：D6（角度覆盖）$\Rightarrow$ D3/D5 的反向常数（Task D）；$m>2$ 的一般窗口 $\Rightarrow$ 压缩。
4. **A4**：无（结论封闭）。只需确认是否接受把 C 的 Prop 6.1 替换为 6.1′。
