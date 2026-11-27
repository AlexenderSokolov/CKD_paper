# W1 · Sander & Peyré (ICLR 2025) — 全文证据笔记

## 0. 题录与阅读深度

- Michael E. Sander, Gabriel Peyré, *Towards Understanding the Universality of Transformers for Next-Token Prediction*, **ICLR 2025**.
- arXiv:2410.03011**v2**（2025-03-02），DOI `10.48550/arXiv.2410.03011`。PDF 页眉印有 "Published as a conference paper at ICLR 2025"，共 20 页（正文 10 页 + 附录）。
- **阅读深度：全文**（正文 pp.1–10 与附录 A.1–A.9、附录 B 的定理陈述；正文逐段读，附录只读定理编号与证明思路，未逐行核验长证明）。本笔记的页码 = PDF 印刷页。
- 说明：Worker Kit 的 `cite` 副本只有摘要（`copy: pending`，`parse_document` 两次 300 s 超时），所以本笔记依据的是 arXiv 出版版 PDF 直接读取；引文核对路径是"出版方 PDF + 页码"，不是 Kit 存储副本。

## 1. 精确假设（原文位置）

**Assumption 1（p.4）**：序列 $x_1\in S^{d-1}$（单位球面），$x_{t+1}=f(x_t)$，$f\in\mathcal H$（向量值 RKHS），$f(x)=W\varphi(x)$，$\|W\|_{\mathcal H}<\infty$。

**Assumption 2（p.4）** 三个实例：
1. $k=k_{id}=\langle x,y\rangle$，$f(x)=Wx$，$W\in O(d)$；
2. $k=k_{exp}=e^{\langle x,y\rangle}$，$f(x)=\Omega x$，$\Omega\in O(d)$；
3. $k=k_{exp}$，$(x_t)$ 周期，$x_t\in S^{d-1}$。

**关键假设句（p.4，逐字）**："Note that for these specific kernel choices, because $\|x_t\|=1$, one has $k(x_t,x_t)=k(x_1,x_1)$ for all $t$. This follows because $k(x_t,x_t)$ depends only on $\|x_t\|=\|x_1\|$."

→ **自核沿轨道恒定**。这是本文全部"目标失配"问题的前置条件被删掉的位置。

**高阶递推（p.4，逐字）**："Note that although we focus on first-order recursions here, higher-order recursions can be considered by embedding tokens in a higher-dimensional space." 随后给出 $y_t=(x_t,\dots,x_{t-\tau})$ 的构造。→ **状态 lifting 已被点名，但只是一句"can be considered"，不是定理，也没有分析 lifting 后自核是否仍恒定。**

## 2. 与本稿四项主张直接相关的定理

### 2.1 自核归一化（对 C1）
**Proposition 2（p.7）**：对式 (7) 的因果核下降，存在 $\eta^\star$ 与 $u^\star_t$，使 $0<\eta<\eta^\star$ 时 $u^n_t\to u^\star_t$ 指数快。具体地：
- $A_{t,s}=k(x_t,x_s)$ 时 $\eta^\star=1/k(x_1,x_1)$；且 $\eta=1/k(x_1,x_1)$ 时 $u^n_t=u^\star_t$ 只要 $n\ge t$；
- 行归一化 $A_{t,s}=k(x_t,x_s)/\sum_\tau k(x_t,x_\tau)$ 时 $\eta^\star=2$。

→ **"按自核归一化步长"本身是前作已有**（$1/\kappa$ 出现在 $\eta^\star$ 里）。C1 不能把"归一化"当贡献。

### 2.2 固定点残差与 $\mu_t$（对 C1，最接近的先验）
**Proposition 3（p.7）**：设 $(\mu_t)$ 是唯一满足
$$\sum_{s=1}^t \mu_s k(x_s,x_t)=x_{t+1},\quad \forall t\ge1$$
的序列，则 $x_{t+1}-u^\star_t=k(x_1,x_1)\,\mu_t$。

→ 这里已经出现"固定点残差 = **常数** × 系数"的结构；常数恰是 $k(x_1,x_1)$。因为在单位范数下 $\kappa_t\equiv\kappa$，**标度问题在 P1 内部不可见**。C1 的 Lemma（$h_t=\kappa_tc_ty_t$）是把它写成一般的 $\kappa_t$。

### 2.3 算子误差递推（对 C3）
**Proposition 4（p.8）**：对所有 $t\ge1$，$W_t-W=-WP_1P_2\cdots P_t$，其中 $P_t=I-\nu_t\nu_t^\ast$，$\nu_t=\varphi(x_t)/\|\varphi(x_t)\|_{\mathcal H}$（式 (10)，p.7）。

→ 与 Haller–Szwarc 式 (1)（p.123）**同型**；也与本稿 $E_t=E_{t-1}P_t$ 同型。

### 2.4 "预测收敛 ⇏ 算子收敛"的定性句（对 C3）
**Theorem 3 的证明段（p.8）／p.7 的定性提示。** 本笔记旧版曾以引号引一句 "this does not necessarily imply the strong convergence of $W_t-W\cdots$ to $0$"，该引文经 T1REV `citation_spotcheck.md` 复核后**撤回**（不能按逐字引用）。按 C-02 改用可核实的表述：P1 p.8 说 "without further assumptions, there is no guarantee that $(W_t-W)\varphi(x)$ converges to $0$ for arbitrary $x$"（只否定对任意 $x$ 的逐点收敛）；P1 p.7 把 $W_t\to W$ 称为 "a stronger result"（比预测收敛更强）。

→ **定性分离在 P1 已经明写**。注意其上下文：这是 $k_{exp}$ 线性情形的证明梗概，且定理本身给的是 $(W_t^\ast-W^\ast)x\to0$（逐向量弱收敛），不是 HS 范数收敛。所以 C3 的现象在 P1 是"承认但不作为定理"。

### 2.5 深度（对 BND）
**Theorem 1 末句（p.5）**："for any of the instances above, when $N=id$ or $N=exp$, we have $M_n(x_{1:t})=M(x_{1:t})$ as long as $n\ge t$."
**Proposition 2（p.7）**：$\eta=1/k(x_1,x_1)$ 时 $u^n_t=u^\star_t$ 只要 $n\ge t$。

→ "深度至少等于上下文长度即精确"是 P1 的**正面定理**。BND 的否定式是它的镜像，不是新现象。

### 2.6 实现（对 C2）
**Theorem 1（p.5）**：存在 attention-only、**一层、两头**、因果 Transformer $T$，权重显式给出（$W_Q^{(1)}=W_K^{(1)}=[0_{d\times d+1},I_d,0]$ 等），使 $M_n(x_{1:t})$ 关于 $n$ 指数收敛，且 $\lim_t(M(x_{1:t})-x_{t+1})=0$。
**Proposition 5（p.9）** 与 **Appendix A.8（pp.17–18）**：两个头分别承担 $\sum_s A_{t,s}u_s$ 与 $\sum_s A_{t,s}x_{s+1}$ 两项——这正是本稿"双头 CKD"的同一分工。
**增广 token（p.4）**：$e^0_t=(x_{t-1},0,x_t,1,x_t,0_d)$。

→ **C2 的实现层（两头、每层一步、$n\ge t$ 精确、权重固定）全部是前作已有。**

## 3. 覆盖 / 不覆盖

| 本稿主张 | P1 覆盖 | 位置 | 不覆盖 |
|---|---|---|---|
| C1 目标失配 | 只覆盖"归一化机制" | Prop 2、Prop 3（p.7） | $\kappa_t$ 变化导致目标被缩放；$\|x_t\|=1$ 假设把问题排除 |
| C2 二阶共享几何 | 覆盖实现层 | Thm 1（p.5）、Prop 5（p.9）、A.8（pp.17–18）、p.4 lifting 句 | 无 $G_\tau$、无 companion、无 $\tau$ 族 |
| C3 预测≠恢复 | 覆盖定性 | Prop 4（p.8）+ p.8 句子 | 无显式 $\lambda$、无充要判据、无周期推论 |
| BND 深度边界 | 覆盖正面版本 | Thm 1 末句（p.5） | 无否定式、无误差公式 |

## 4. 对本稿标签的约束

- C1 的**机制**：`known`/`direct_corollary`。C1 唯一可能的增量是"把单位范数假设去掉后会发生什么"，而 P1 恰好用该假设把问题删掉——所以 C1 的落点必须是**假设的删除与后果**，不是归一化本身。
- C2 的实现：`known`。几何一半见 W6 笔记。
- C3 的定性：`known`。定量部分见 W3/W4 笔记（能量恒等式）。
- BND 的现象：`known`（正面形式）。

## 5. 审稿人最可能引用的三句

1. "This is Proposition 2 of Sander & Peyré (2025)."
2. "Their Assumption 2 already assumes $k(x_t,x_t)$ constant; the paper's difficulty is assumed away."
3. "$M_n=M$ for $n\ge t$ is Theorem 1; 'no fixed depth' is its contrapositive."
