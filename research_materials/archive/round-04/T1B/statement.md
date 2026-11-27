# T1-B — 周期轨道、预算缺口与算子恢复判据：独立陈述

> **T1REV 勘误已并入本副本**：L-4 的 $\ker(I-P_1)=\nu_1^\perp$（原证明步骤写反，结论不变）、命题 6.1 的 $\iff$ 降为 `conditional`。详见 `ERRATA.md`。

> Round 04 · T1-B · 交付目录 `results/T1B/`。
> 本文件只给**精确陈述、维数/秩表、裁决与边界**；全部推导见 `proof.md`，
> 机器检查见 `checks.py` / `checks.log`，反例见 `counterexamples.py` / `counterexamples.log`。
> 所有结论均从定义独立推导；R03 的 `A_proof_repairs/proof.md §A3` 仅作**对照**，
> 凡与其不同处均在 §8 显式标出。未修改 `inputs/`、未触碰原稿、未访问 GitHub/Notion。

---

## 0. 裁决摘要

| 编号 | 主张 | 裁决 | 成立条件 |
|---|---|---|---|
| **T1B-1** | 维数/秩：$W_g$ 在 degree-one 块上是 $\mathbb R^{2d}\to\mathbb R^d$，秩 $d$，核 $d$ 维，**非单射** | `proved_independent` | 无条件（$B_Q=[\tau(Q-I_d)\ Q]$，$Q\in O(d)$） |
| **T1B-2** | 预算恒等式 $\Delta=\|W_g\|_{\HS}^2-\sum_t\|r_t\|^2/\kappa_t$，$\Delta=0\iff W_N\to W_g$ | `proved_independent` | 无条件（只需 $y_t=W_g\phi_t$、$W_0=0$） |
| **T1B-3** | 周期轨道：$Q_N\to P_{V^\perp}$（范数，速率 $\rho^{\lfloor N/P\rfloor}$），$W_N\to W_gP_V$，$\Delta=\|W_g(I-P_V)\|_{\HS}^2$ | `proved_independent` | 轨道**从头**周期、$P$ 为最小周期、核严格正定 |
| **T1B-4** | $\Delta=0\iff \operatorname{ran}(W_g^*)\subseteq V\iff V^\perp\subseteq\ker W_g$；有限维形式 $\Delta=\operatorname{tr}\bigl(M(I_{2d}-C_V)\bigr)$ | `proved_independent`（**条件性**） | 需 $Q_N\to P_{V^\perp}$（周期充分；强收敛亦充分） |
| **T1B-5** | 定量缺口：$\Delta\ge(1-c^2)\|W_g\|_{\HS}^2$，$c=\|P_V|_{H_1}\|$；$c<1\iff V\cap H_1=\{0\}$ | `proved_independent` | 同 T1B-4；$c^2=\lambda_{\max}(C_V)$ 可由 $2d\times2d$ 压缩阵数值计算 |
| **T1B-6** | 有限相异点：$V\cap H_1=\{0\}$，$\dim V=P$ | `proved_independent` | 指数核 $e^{p^\top Gq}$、$G\succ0$、点两两相异（零点/重复点先合并） |
| **T1B-7** | 二次曲面判据：若轨道含于 $\{q=0\}$（$\deg q\le2$、$q(0)\ne0$），则 $V\cap H_1=\{0\}$；**伴随族所有轨道**满足，故 $\operatorname{ran}(W_g^*)\not\subseteq V$，且极限存在时 $\Delta>0$ | `proved_independent` | 指数核；不要求周期；$\Delta>0$ 另需 $Q_N\to P_{V^\perp}$（周期 ✔） |
| **T1B-8** | 边界：T1B-3/4 的恒等式**等价于** $Q_N\to P_{V^\perp}$；非周期轨道可失效 | `proved_independent`（必要性）+ `refuted`（无条件版本） | 见 CE-03、CE-04 |
| **T1B-9** | 一步预测一致（$r_t\to0$）与算子恢复（$\Delta=0$）严格不同 | `proved_independent` | 无条件；Kaczmarz 经典对应见 §5 |

**一句话结论**：$\Delta=\|W_g(I-P_V)\|_{\HS}^2$ 与 $\Delta=0\iff\operatorname{ran}(W_g^*)\subseteq V$
在**从头周期**轨道上成立（T1B-3/4），但它们是"Kaczmarz 乘积收敛到投影"这一定理的推论，
**不是**恒等式；一旦 $Q_N\not\to P_{V^\perp}$（CE-03、CE-04），两者同时失效。
旧的"秩 $d$ ⇒ 单射 ⇒ 当且仅当 sector $\subset V$"推导被 T1B-1 与 CE-01 直接否定。

---

## 1. 设定与符号（S1–S8）

**(S1) 特征空间.** $G=G_\tau=\begin{pmatrix}I_d&\tau I_d\\ \tau I_d&I_d\end{pmatrix}\succ0$（$|\tau|<1$），$R=G^{1/2}\succ0$。
$$
\mathcal H=\bigoplus_{m\ge0}(\mathbb R^{2d})^{\otimes m},\qquad
\phi(p)=\bigoplus_{m\ge0}\frac{(Rp)^{\otimes m}}{\sqrt{m!}},\qquad
K(p,q)=\langle\phi(p),\phi(q)\rangle=e^{\,p^\top Gq}.
$$
$\mathcal H$ 是可分 Hilbert 空间（Hilbert 直和）。约定 $\langle\phi(p),\phi(q)\rangle$ 的 $m$ 次项为 $(p^\top Gq)^m/m!$，故上式成立。

**(S2) degree-one 扇区.** $H_1:=(\mathbb R^{2d})^{\otimes1}\cong\mathbb R^{2d}$，是 $\mathcal H$ 的正交直和项；
$\phi$ 的 $H_1$ 分量为 $Rp$。记 $\pi_1:\mathcal H\to H_1$ 为正交投影，$\iota_1:H_1\hookrightarrow\mathcal H$ 为嵌入。

**(S3) 真实算子.** $Q\in O(d)$，$A_1=\tau(Q-I_d)$，$A_2=Q$，$B_Q=[A_1\ A_2]\in\mathbb R^{d\times2d}$，
$$
W_g=B_QR^{-1}\pi_1:\ \mathcal H\to\mathbb R^d .
$$
即 $W_g$ 只在 $H_1$ 上非零，$W_g\phi(p)=B_Qp$，其余直和项为 $0$。

**(S4) 轨道与目标.** $p_t\in\mathbb R^{2d}$（伴随族中 $p_t=C^{t-1}p_1$，$C=\bigl[\begin{smallmatrix}A_1&A_2\\ I_d&0\end{smallmatrix}\bigr]$），
$y_t=W_g\phi(p_t)=B_Qp_t\in\mathbb R^d$，$\kappa_t=K(p_t,p_t)>0$，$\phi_t=\phi(p_t)$，$\nu_t=\phi_t/\sqrt{\kappa_t}$（单位向量）。

**(S5) 源归一化 CKD.** $W_0=0$，
$$
W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^*,\qquad r_t=y_t-W_{t-1}\phi_t\in\mathbb R^d ,
$$
其中 $\phi_t^*=\langle\phi_t,\cdot\rangle$。$W_t:\mathcal H\to\mathbb R^d$ 有限秩（秩 $\le d$）。

**(S6) 误差与乘积.** $E_t=W_g-W_t$，$P_t=I-\nu_t\nu_t^*$，$Q_N=P_1P_2\cdots P_N$（**行向量约定**：$E_N=E_0Q_N$）。

**(S7) 周期特征张成空间.**
$$
V:=\overline{\operatorname{span}}\{\phi_t:t\ge1\}\subseteq\mathcal H,\qquad P_V=\text{到 }V\text{ 的正交投影}.
$$

**(S8) 缺口.**
$$
\Delta:=\lim_{N\to\infty}\|W_g-W_N\|_{\HS}^2\ \ge 0 .
$$

**假设 (P)（从头周期）.** 存在 $P\ge1$ 使 $p_{t+P}=p_t$ 对所有 $t\ge1$ 成立，且 $P$ 最小。

---

## 2. 维数/秩表与"非单射"（T1B-1）

| 对象 | 定义 | 定义域 | 陪域 | 维数 / 秩 | 核 / 值域 |
|---|---|---|---|---|---|
| $\mathcal H$ | $\bigoplus_{m\ge0}(\mathbb R^{2d})^{\otimes m}$ | — | — | $\infty$（可分） | — |
| $H_1$ | degree-1 直和项 | — | — | $2d$ | — |
| $\pi_1$ | 正交投影 | $\mathcal H$ | $H_1$ | $\operatorname{rank}=2d$ | $\ker=\bigoplus_{m\ne1}$（$\infty$ 维） |
| $R$ | $G^{1/2}$ | $\mathbb R^{2d}$ | $\mathbb R^{2d}$ | $2d$（同构） | $\ker=\{0\}$ |
| $B_Q$ | $[\tau(Q-I_d)\ \ Q]$ | $\mathbb R^{2d}$ | $\mathbb R^{d}$ | $\operatorname{rank}=d$ | $\dim\ker B_Q=d$ |
| $W_g$ | $B_QR^{-1}\pi_1$ | $\mathcal H$ | $\mathbb R^d$ | $\operatorname{rank}=d$（HS） | $\ker$ 为 $\infty$ 维 |
| $W_g|_{H_1}$ | $B_QR^{-1}$ | $\mathbb R^{2d}$ | $\mathbb R^{d}$ | $\operatorname{rank}=d$ | $\dim\ker = d$ |
| $W_g^*$ | 伴随 | $\mathbb R^d$ | $\mathcal H$ | $\operatorname{rank}=d$ | $\operatorname{ran}(W_g^*)=R^{-1}B_Q^\top\mathbb R^d\subseteq H_1$，$\dim=d$ |
| $V$（假设 (P)） | $\operatorname{span}\{\phi(p^{(i)})\}_{i=1}^P$ | — | — | $\dim V=P$（严格正定核） | — |
| $P_V$ | 正交投影 | $\mathcal H$ | $V$ | $\operatorname{rank}=P$ | $\ker=V^\perp$ |
| $W_gP_{V^\perp}$ | $=W_g(I-P_V)$ | $\mathcal H$ | $\mathbb R^d$ | $\operatorname{rank}\le d$ | — |
| $C_V$ | $\pi_1P_V\iota_1$ | $H_1$ | $H_1$ | $0\preceq C_V\preceq I$，$\lambda_{\max}=c^2$ | — |
| $M$ | $R^{-1}B_Q^\top B_QR^{-1}$ | $H_1$ | $H_1$ | $\operatorname{rank}=d$，$M\succeq0$ | $\operatorname{ran}M=\operatorname{ran}(W_g^*)$ |

**要点 1（禁止论证）.** $\operatorname{rank}B_Q=d$ 只说明 $\dim\operatorname{ran}B_Q=d$，**不**说明 $\ker B_Q=\{0\}$。
一个从 $\mathbb R^{2d}$ 到 $\mathbb R^{d}$ 的线性映射单射当且仅当 $2d\le d$，即 $d=0$；本文 $d\ge1$。
故 $W_g|_{H_1}=B_QR^{-1}$ **必然**有 $d$ 维核
$$
\ker(W_g|_{H_1})=R\ker B_Q,\qquad \dim=d .
$$
"$\operatorname{rank}W_g=d$ 所以 $W_g$ 单射"、"$B_Q$ 行满秩所以 $\tilde B^\top\tilde B\succ0$" 均为**同类错误**；
后者正是 R02 `C_budget_scale/proof.md:502` 的原句，被 CE-01 精确否定（$\tilde B^\top\tilde B$ 半正定、秩 $d<2d$）。

**要点 2（域/陪域不可混写）.** 任务书里"$W_g:\mathbb R^{2d}\to\mathbb R^d$"应读作 **degree-one 限制**
$W_g|_{H_1}$；全算子写作 $W_g:\mathcal H\to\mathbb R^d$，其定义域是 $\infty$ 维 $\mathcal H$，
所以 $W_g$ 本身也**不**单射，且 $\ker W_g\supseteq\bigoplus_{m\ne1}(\mathbb R^{2d})^{\otimes m}$。

---

## 3. 主定理

### T1B-2（预算恒等式；无条件）

沿用 (S1)–(S8)。对每个 $N$，$E_N=W_gQ_N$、$W_N=W_g(I-Q_N)$，且
$$
\|W_g-W_N\|_{\HS}^2=\|W_g\|_{\HS}^2-\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t},
\qquad
\Delta=\|W_g\|_{\HS}^2-\sum_{t\ge1}\frac{\|r_t\|^2}{\kappa_t}\ \ge0,
$$
$$
\Delta=0\iff W_N\to W_g\ (\HS)\iff \sum_{t\ge1}\frac{\|r_t\|^2}{\kappa_t}=\|W_g\|_{\HS}^2 .
$$
特别地 $\|r_t\|/\sqrt{\kappa_t}\to0$；若 $\sup_t\kappa_t<\infty$ 则 $r_t\to0$。

**状态**：`proved_independent`（不依赖周期、不依赖有限维、不依赖 $V$）。

### T1B-3（周期投影极限与缺口公式）

在假设 (P) 下（$P$ 最小，$p^{(1)},\dots,p^{(P)}$ 相异）：

1. $\dim V=P$，且 $V$ 与 $V^\perp$ 都在每个 $P_t$ 下不变；
2. 令 $R_0=P_1\cdots P_P$（按时间顺序），则 $R_0=I$ 于 $V^\perp$、$\rho:=\|R_0|_V\|<1$（$P$ 个因子，故 $\rho\le1$；等号会逼出 $0\ne v\perp V$）；
3. 对一切 $N=kP+r$（$0\le r<P$）：
$$
\bigl\|Q_N-P_{V^\perp}\bigr\|\le \rho^{\,k}=\rho^{\lfloor N/P\rfloor};
$$
4. 从而 $W_N\to W_gP_V$ 于 $\HS$，且
$$
\boxed{\ \Delta=\|W_g(I-P_V)\|_{\HS}^2=\|W_g\|_{\HS}^2-\|W_gP_V\|_{\HS}^2\ }
$$
（交叉项为零：$\operatorname{tr}(P_VW_g^*W_gP_{V^\perp})=0$）。

**状态**：`proved_independent`。速率 $\rho$ 是我方新增的定量部分（R03 只证收敛）。

### T1B-4（恢复判据与有限维压缩形式）

在 T1B-3 的同一假设下（更一般地，只需 $Q_N\to P_{V^\perp}$ 于算子范数）：

$$
\boxed{\ \Delta=0\iff \operatorname{ran}(W_g^*)\subseteq V\iff V^\perp\subseteq\ker W_g\ }
$$
等价的有限维形式：令 $C_V=\pi_1P_V\iota_1\in\mathbb R^{2d\times2d}$，$M=R^{-1}B_Q^\top B_QR^{-1}\succeq0$，则
$$
\Delta=\operatorname{tr}\!\bigl(M(I_{2d}-C_V)\bigr),\qquad
\Delta=0\iff (I_{2d}-C_V)M=0 .
$$
**注意**：*充分*方向 $H_1\subseteq V\Rightarrow\Delta=0$ 成立，但**远非必要**：
必要且充分的是 $d$ 维条件 $\operatorname{ran}(W_g^*)\subseteq V$（$\dim\operatorname{ran}W_g^*=d$），
而非 $2d$ 维的 $H_1\subseteq V$。

**状态**：`proved_independent`（**条件性**：前提是 $Q_N\to P_{V^\perp}$；周期充分）。
**无条件版本**（不加极限假设的"$\Delta=0\iff\operatorname{ran}W_g^*\subseteq V$"）为 **`refuted`**，见 CE-04。

### T1B-5（定量缺口，新增）

在 T1B-4 的条件下，记 $c:=\|P_V|_{H_1}\|=\lambda_{\max}(C_V)^{1/2}\in[0,1]$。则 $I_{2d}-C_V\succeq(1-c^2)I_{2d}$，故
$$
\boxed{\ \Delta\ \ge\ (1-c^2)\,\|W_g\|_{\HS}^2\ }
$$
且
$$
c<1\iff V\cap H_1=\{0\}.
$$
**状态**：`proved_independent`（新增；R03 只给出 $\Delta>0$，无常数）。
数值上界**可达**：3-周期与稠密两例中 $C_V=c^2I_{2d}$，故等号成立（见 `checks.py` CK-07）。

### T1B-6（有限相异点：$V\cap H_1=\{0\}$）

设核为 (S1) 的指数核，$G\succ0$，轨道只取有限个**相异**点 $p^{(1)},\dots,p^{(P)}$（含零点；重复点先合并）。则
$$
\dim V=P,\qquad V\cap H_1=\{0\}.
$$
证明用"有限指数和不能等于仿射函数"（`proof.md` 引理 L-5）。若允许零点 $p^{(i)}=0$，指数和的 $\lambda_i$ 含一个 $0$，
论证须按 `proof.md` 的"零指数"分支处理；结论不变。**重复点**若不合并在先，$K$ 奇异、$\dim V<P$，但 $V$ 本身不变。

**状态**：`proved_independent`（R03 定理 A3-3 的独立重证，补足零点/重复点分支）。

### T1B-7（二次曲面判据；覆盖伴随族全部轨道）

设核为 (S1)，且轨道点集 $P=\{p_t\}$ 含于某多项式 $q$（$\deg q\le2$）的零集 $\{q=0\}$，其中 $q(0)\ne0$。则 $V\cap H_1=\{0\}$。

**推论（伴随族）.** $C^\top G C=G$ 且 $p_1\ne0$ 时 $p_t^\top Gp_t\equiv p_1^\top Gp_1=:c\ne0$，取 $q(p)=p^\top Gp-c$（$q(0)=-c\ne0$），得
$$
V\cap H_1=\{0\}\quad\text{对**每一个**伴随轨道（周期或稠密）}.
$$
于是 $\operatorname{ran}(W_g^*)\subseteq H_1$、$\operatorname{ran}(W_g^*)\ne\{0\}$，故
$$
\operatorname{ran}(W_g^*)\not\subseteq V,\qquad H_1\not\subseteq V,
$$
并且在极限定理适用时（周期或等分布）$\Delta\ge(1-c^2)\|W_g\|^2>0$：
**伴随族的任何轨道都不恢复算子**——即使 $r_t\to0$。

**状态**：`proved_independent`（把 R03 的周期结论推广到全部伴随轨道；$p_1=0$ 时 $V=\operatorname{span}\{1\}$，结论平凡成立）。

### T1B-8（边界：恒等式何时失效）

$$
\Delta=\lim_N\|W_gQ_N\|_{\HS}^2,\qquad
\|W_g(I-P_V)\|_{\HS}^2=\|W_gP_{V^\perp}\|_{\HS}^2 .
$$
两者相等的**充分条件**是 $W_gQ_N\to W_gP_{V^\perp}$（$\HS$）。逆命题（"仅当"）在本包中为 **`conditional`**：
命题 6.1 只比较范数，"各项范数收敛且极限范数相等"不能推出 $Q_N^*w_k$ 的**向量**收敛；
还需补上弱收敛 $Q_N^*w_k\rightharpoonup P_{V^\perp}w_k$（弱收敛 + 范数收敛 ⇒ 强收敛）。
本包未给这一行论证，也未构造出反例。故正文只可写充分方向，或把 $\iff$ 降为 $\impliedby$。（T1REV S-06）
周期（定理 3.1，范数收敛）与等分布旋转（强收敛，且反向序列同样等分布）给出该收敛；**一般轨道不给**。

- **CE-03（本文核、非周期）**：$p_t=(1,2^{-t})$，$W_g$ 取 $p_1$ 坐标泛函。$V$ 为 $\infty$ 维真子空间，
  $\|W_g(I-P_V)\|^2=1-1/e=0.6321206$，而 $r_t\to0$、实际 $\Delta=0.7071718$。**恒等式失效。**
- **CE-04（有限维）**：$\mathcal H=\mathbb R^2$，方向角增量 $2^{-(t+1)}$ 平方可和。$V=\mathbb R^2$、$P_V=I$，
  故 $\|W_g(I-P_V)\|=0$；实际 $\Delta=\prod_{t\ge1}\cos^2(2^{-(t+1)})=0.9193954$。
  **判据 $\Delta=0\iff\operatorname{ran}W_g^*\subseteq V$ 的无条件版本失效。**

**状态**：充分方向 `proved_independent`；"仅当"方向 `conditional`（缺弱收敛论证，T1REV S-06）；无条件版本 `refuted`。

### T1B-9（一步预测一致 ≠ 算子恢复）

- **一步预测一致**指 $r_t=y_t-W_{t-1}\phi_t\to0$，它只约束 $W_{t-1}$ 在**单个方向** $\phi_t$ 上的作用；
  由 T1B-2 它**无条件**成立（$\kappa$ 有界时）。
- **算子恢复**指 $W_N\to W_g$（$\HS$），即 $\Delta=0$，它要求 $W_\infty$ 在整个 $\mathcal H$（等价地，
  在 $\operatorname{ran}W_g^*$ 上）与 $W_g$ 一致。
- 二者由 T1B-2 的恒等式精确连接：$\Delta=\|W_g\|^2-\sum_t\|r_t\|^2/\kappa_t$；
  $\Delta>0$ 表示 $W_g$ 有一部分能量沿轨迹方向**永不被激励**，而 $r_t\to0$ 完全允许这一点（CE-03：$y_t\equiv1$ 恒定，
  $r_t\to0$，但 $\|W_g-W_\infty\|=0.841$）。
- **经典对应**：本节的 $W_N$ 恰是逐行 Kaczmarz 迭代，方向 $\nu_t=\phi_t/\sqrt{\kappa_t}$；
  "残差范数极限 $=\|P_{V^\perp}W_g\|^2$"即经典 Kaczmarz 有效性定理（Kaczmarz 1937；
  Kwapień–Mycielski 2001；Haller–Szwarc 2005）。**归属**：恒等式层面的结论属
  `prior_work_overlap`（经典投影/Kaczmarz 理论），本轮的增量在 T1B-5 的定量常数、T1B-6/7 的核相关
  $V\cap H_1$ 分析、以及 T1B-8 的反例边界。
  ⚠ 本轮检索服务不可用，上述三条文献**未独立核验**，标 `unverified`（见 `limitations.md` §4）。

---

## 4. "仅对有限周期成立"清单

| 结论 | 有限周期 | 一般/稠密轨道 |
|---|---|---|
| $\dim V=P$、$V$ 有限维 | ✔ | ✘（$V$ 通常 $\infty$ 维，CE-03；稠密伴随轨道亦 $\infty$ 维） |
| $V\cap H_1=\{0\}$（指数核） | ✔（T1B-6） | ✔ 若二次曲面判据适用（T1B-7，含全部伴随轨道）；✘ 对线性/多项式核；✘ 若轨道点集"代数稠密"使 $V=\mathcal H$ |
| $Q_N\to P_{V^\perp}$ 于**范数**、速率 $\rho^{\lfloor N/P\rfloor}$ | ✔（T1B-3） | ✘ 一般不成立；等分布时只能期望**强**收敛 |
| $\Delta=\|W_g(I-P_V)\|^2$ | ✔ | 条件性：需 $Q_N\to P_{V^\perp}$（强）；CE-03/CE-04 失效 |
| $\Delta=0\iff\operatorname{ran}W_g^*\subseteq V$ | ✔（条件性成立） | 无条件版本 ✘（CE-04） |
| 伴随族 $\Delta>0$ | ✔ | ✔ 极限存在时（周期 ✔；等分布为数值 + 论证草案，见 T1B-7） |
| $r_t\to0$、预算恒等式 | ✔ | ✔（无条件，T1B-2） |

**注（"最终周期"）.** 若只假设 $p_{t+P}=p_t$ 对 $t\ge t_0$，则 $Q_N\to P_{W^\perp}$，其中
$W=\operatorname{span}\{\phi_t:t\ge t_0\}$ 是**尾部**张成，而非 $V$；此时
$\Delta=\|W_g(I-P_W)\|^2\ne\|W_g(I-P_V)\|^2$ 一般成立。
伴随族中 $C$ 可逆（$C^\top GC=G$，$\det G\ne0$），故"最终周期"经 $C^{-1}$ 回溯即为"从头周期"，
两种表述在族内等价——这也是 (P) 可以写"从头"而不损失一般性的原因。

---

## 5. 反例一览（详见 `counterexamples.py` / `counterexamples.log`）

| 编号 | 内容 | 否定对象 | 精确/数值 |
|---|---|---|---|
| **CE-01** | $\mathcal H=\mathbb R^2$、$W_g=(1,0)$、$V=\operatorname{span}(e_1)$：$\Delta=0$ 而 $H_1\not\subseteq V$；$d=2$ 版本 $\mathbb R^4$ 同理 | "$\Delta=0\Rightarrow H_1\subseteq V$"；"$\tilde B^\top\tilde B\succ0$" | **精确有理数**（`Fraction`） |
| **CE-02** | 伴随族 3-周期（$\tau=1/2,Q=-1$）：$\Delta=\frac43-\frac{2}{e-e^{-1/2}}=0.3862521>0$，$V\cap H_1=\{0\}$ | 旧判据"$\Delta=0\iff$ sector$\subseteq V$"（两边恒假 ⇒ 空洞） | 50 位高精度，与模拟恒等式一致 |
| **CE-03** | 指数核非周期轨道 $p_t=(1,2^{-t})$：$V\varsubsetneq\mathcal H$，$\|W_g(I-P_V)\|^2=1-1/e$，实际 $\Delta=0.7071718$ | $\Delta=\|W_g(I-P_V)\|^2$ 的无条件版本 | 截断基（$M=14,16$ 稳定到 $10^{-10}$）+ $r_t\to0$ |
| **CE-04** | $\mathcal H=\mathbb R^2$、方向角增量 $\delta_t=2^{-(t+1)}$：$V=\mathbb R^2$，$P_V=I$，实际 $\Delta=\prod_{t\ge1}\cos^2\delta_t=0.9193954$ | $\Delta=0\iff\operatorname{ran}W_g^*\subseteq V$ 的无条件版本；"$\dim V<\infty$ 足够" | 精确乘积公式 + 15 位模拟 |
| **CE-05** | 零点 $p_t\equiv0$（$V=\operatorname{span}\{1\}$）；序列 $(q_1,q_2,q_2)$：周期 3 但只有 2 个相异点，$\dim V=2$ | 把"周期长度"当 $\dim V$；未合并重复点时的"$a_i$ 两两相异"论证 | 精确 |

CE-02 的"边界紧"含义：$C_V=c^2I$、$c^2=0.7103$，故 T1B-5 的下界**取等号**；
同族的 2-周期与 $\tau=0.2$ 例子中 $C_V$ 非标量，下界严格（$0.1795<0.3688$），说明常数不是虚设。

---

## 6. 与原稿 / R02 / R03 的对应

| 本文件 | 原稿 / 前轮 | 关系 |
|---|---|---|
| T1B-2 | 原稿 `thm:budget`（`03_main_results.tex:45–62`，eq. (48–53)）；R02 §7.1 | 独立重证；记号 $E_t=W_gQ_N$ 为新增的显式形式 |
| T1B-3 | 原稿/候选 `prop:r02-gap` 的周期段；R02 `proof.md §8.2`；R03 引理 A3-1(ii) | 结论一致；**新增速率 $\rho^{\lfloor N/P\rfloor}$** 与 $R_0$ 的严格压缩证明 |
| T1B-4 | R03 命题 A3-2 | 结论一致；**新增**压缩形式 $\Delta=\operatorname{tr}(M(I-C_V))$ 与"条件性"的精确定位 |
| T1B-1 | R03 §A3.2(a) 与 A3-2 末段 | 结论一致；**新增**指出 R02 `proof.md:502` 的 $\tilde B^\top\tilde B\succ0$ 为同一错误（R03 未点出） |
| T1B-6 | R03 定理 A3-3 | 结论一致；**新增**零点/重复点分支 |
| T1B-7 | R03 推论 A3-4（仅周期） | **推广**到全部伴随轨道（周期或稠密） |
| T1B-5 | 无 | **新增** |
| T1B-8 | R02 §8.4 只提"$\dim V<\infty$ 不够" | **加强**：给出充分必要条件 $Q_N\to P_{V^\perp}$，并在**本文核**内给出 CE-03 |

---

## 7. 未解决的问题（须数学合作者确认）

见 `signoff_questions.md`。要点：(i) 恒等式与判据应写成何种条件形式才可入正文；
(ii) T1B-5 的常数是否已有经典版本；(iii) 稠密伴随轨道的等分布论证是否可升格为定理；
(iv) Kaczmarz 三条文献的精确页码与定理编号（本轮未核验）。
