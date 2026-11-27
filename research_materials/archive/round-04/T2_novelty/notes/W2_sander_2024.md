# W2 · Sander, Giryes, Suzuki, Blondel & Peyré (ICML 2024) — 全文证据笔记

## 0. 题录与阅读深度

- Michaël E. Sander, Raja Giryes, Taiji Suzuki, Mathieu Blondel, Gabriel Peyré, *How do Transformers Perform In-Context Autoregressive Learning?*, **ICML 2024**, PMLR 235:43235–43254.
- arXiv:2402.05787**v2**（2024-06-05），DOI `10.48550/arXiv.2402.05787`。
- **阅读深度：全文**（arXiv v2 PDF 共 20 页；正文 pp.1–9 全读，附录 A 只读定理索引）。**页码 = arXiv v2 的 PDF 页**；PMLR 235 的印刷页 43235–43254 未逐页比对（该映射来自 R03 的记录，本轮未独立核验，标 `unverified`）。
- 说明：Kit `cite` 副本只有摘要，本笔记依据 arXiv 出版版 PDF。

## 1. 设定（原文位置）

- **式 (1)–(2)（p.3）**：$s_{t+1}=Ws_t$，$s_1=\mathbf 1_d$；$W$ 均匀取自**交换**正交族 $C_O\subset O(d)$（或酉族 $C_U$）。
- **模型（p.3）**：一层线性多头注意力，$A^h_{t,t'}=P_{t,t'}\langle W_Q^h e_t,W_K^h e_{t'}\rangle$，可训练位置编码 $P$。
- **Assumption 1（p.4）**：$W$ 在族内交换，故可同时对角化；酉情形 $C_U=\{\mathrm{diag}(\lambda_1,\dots,\lambda_d),|\lambda_i|=1\}$，正交情形 $C_O=\{(\lambda_1,\bar\lambda_1,\dots,\lambda_\delta,\bar\lambda_\delta),|\lambda_i|=1\}$，$d=2\delta$。
- **增广 token（p.3）**：§4 用 $e_t:=(0,s_t,s_{t-1})$。→ **配对/滞后 token 提升在前作里已是既有做法。**
- **Definition 1（p.4）**：in-context AR 学习 = 先由 $\Gamma$ 估 $W$（或 $W$ 的幂），再用 $\psi$ 预测。

## 2. 关键定理

**Proposition 1（p.4）**：存在 $\theta_0$ 使 $\Gamma_{\theta_0}$ 是内层最小二乘 $L(W,e_{1:T})=\tfrac12\sum_{t=1}^{T-1}\|s_{t+1}-Ws_t\|^2$ 的一步梯度下降（引用 von Oswald et al.）。

**Proposition 2（p.4）**：$C=C_U$、Assumption 1–2 下，损失最小点满足 $a_1^\ast+a_4^\ast=a_2^\ast=b_2^\ast=0$、$a_3^\ast b_1^\ast=\dots$，最优 in-context 映射是一步梯度下降。

**Proposition 3（p.5）**：Assumption 1、3 下，任何零损失 $\theta^\ast$ 满足
$$P^\ast_{T-1,t}=0\ (t\ne T),\quad P^\ast_{T-1,T}(B^{\ast\top}A^\ast)_{ii}=1,\quad (B^{\ast\top}A^\ast)_{ij}=0\ (i\ne j).$$
因此 $H\ge d$。原文："The equality $(B^\top A)_{ij}=0$ for $i\ne j$ corresponds to an orthogonality property between heads."

**Proposition 6（p.6）**：正交情形（$d=2\delta$），$\ell(\theta^\ast)=0$ 的 $\theta^\ast$ 满足 $p^\ast_t=0\ (t<T-1)$、$p^\ast_T C^\ast_{i,i}=1$ 等；$H=\delta$ 个头足够；$\Gamma_{\theta^\ast}(e_{1:T})=\lambda^2$，$\psi_{\Gamma}(e_{1:T})=\lambda^2\odot e_{T-1}=\lambda^T$。核心恒等式（p.6，逐字）：
$$2\cos\theta\,R_\theta-I_2=R_{2\theta}.$$

## 3. 与本稿 C2 的关系

**已被覆盖的组件（三项）**
1. 多头/头间正交结构（Prop 3，p.5；Prop 6，p.6）；
2. 正交 $Q$ 族（$C_O$，p.4）与配对 token $e_t=(0,s_t,s_{t-1})$（p.3）；
3. 二阶关系本身：$2\cos\theta R_\theta-I_2=R_{2\theta}$ 就是"两步旋转 = 一次加倍角"，与本稿 companion 的 $A_1=\tau(A_2-I)$（$d=1$ 时 $A_2=-1$，$A_1=-2\tau$，即旋转角 $\theta$ 满足 $\cos\theta=-\tau$）**同源**。

**没有被覆盖的**
- P2 的结果是**训练损失最小点**的刻画，不是显式构造；
- P2 的族要求**交换**（Assumption 1），本稿的 $Q$ 族是任意 $Q\in O(d)$（不交换），代价是限制在子族 $A_1=\tau(A_2-I)$；
- P2 没有 $G_\tau$ 度量，也没有"同一组权重服务整个族"的陈述（它的最优解依赖 $d$ 个头与训练）。

## 4. 精确差异（供 C2 的"数学假设与结论差别"一问）

| | P2 | 本稿 C2 |
|---|---|---|
| 动力学 | $s_{t+1}=Ws_t$，$W$ 在**交换**正交族 | $x_{t+1}=\tau(Q-I)x_t+Qx_{t-1}$，$Q\in O(d)$ **任意** |
| 结论类型 | 训练最优解的结构（什么映射被实现） | 显式构造 + 逐层权重与 $Q$ 无关 |
| 几何 | 无不变度量；欧氏内积 | $G_\tau=\begin{psmallmatrix}I&\tau I\\\tau I&I\end{psmallmatrix}$，$C^\top G_\tau C=G_\tau$ |
| 深度 | 单层 | 每个 $T$ 一个 $T$ 层网络族 |
| 共同点 | 正交族、配对提升、二倍角恒等式 | 同左 |

## 5. 对本稿标签的约束

- C2 若以"两头构造 / 权重不依赖 $Q$ / 配对提升"为卖点 → **known**（P2 与 W1 各覆盖一部分）。
- C2 唯一没被 P2/W1 覆盖的是"$G_\tau$ 度量使二阶 pair 的注意力核对 $Q$ 不变"。但这一条是经典等距群的初等推论（见 W6 笔记），所以标签应为 `direct_corollary`，不是 `potential_increment`。
- $d=1$ 时 P2 的 $2\cos\theta R_\theta-I_2=R_{2\theta}$ 与本稿 $A_1=\tau(A_2-I)$ 的对应关系，是审稿人最容易提出的"这是同一个东西"的论据，必须在正文里主动处理（否则会被判为换记号）。

## 6. 可能被审稿人直接引用的句子

1. "The pair-token lift $e_t=(0,s_t,s_{t-1})$ is already used in Sander et al. (2024), §4."
2. "$2\cos\theta R_\theta-I_2=R_{2\theta}$ is the same second-order relation."
3. "Orthogonality between heads and the orthogonal context family are Propositions 3 and 6."
