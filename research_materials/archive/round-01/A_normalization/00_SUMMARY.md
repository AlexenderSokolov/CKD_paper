# Task A 摘要（一页版）

**问题**：CKD 的深度固定点到底在拟合什么？核校正（列/源方向）与按行归一化（行/查询方向）各自改变什么？
双头 attention 的 softmax 分母何时可以合并？
**方法**：从 (7) 式出发独立推导，全部命题给出假设、量词、逐步证明与反例；数值只作交叉验证。
**结论**：固定点**不最小化任何标量目标**，它精确求解一个下三角线性系统 $K(c\odot r)=h$；
行标度（含行 softmax）**不改变固定点集合**，列标度（核校正）**改变**且差有闭式；
双头分母匹配是**充要条件**问题，失配时固定点方程在目标一侧多出一项。

---

## 1. 对象与记号

位置 $t=1..T$；$\kappa_t=\langle\phi_t,\phi_t\rangle>0$；$K_{ts}=\mathbf 1_{s\le t}K(p_t,p_s)$（只取下三角，
**不要求对称**）；$A_{ts}=\mathbf 1_{s\le t}d_tK_{ts}c_s=DKC$，$d_t,c_t>0$；$A_{tt}=d_t\kappa_tc_t$。
(7) 式的向量形式（**下标的关键**：第 $t$ 行对角项乘 $v_t$，不含 $y_t$）：

$$v^{\ell+1}=v^\ell-\eta\,(Av^\ell-A_<\hat y),\qquad A_<=A-\mathrm{diag}(A),\ \hat y_s=y_s\,(s\le T-1).$$

固定点：$Av^*=A_<\hat y$。残差 $r=y-v^*$。

## 2. 核心公式（P1，`proved`）

$$v^*(c)=y-C^{-1}K^{-1}\kappa Cy=y-r,\qquad K(c\odot r)=h,\ h_t=\kappa_tc_ty_t .$$

- `raw`（$c=1$）：$v^*=y-K^{-1}\kappa y$，拟合 $\kappa_ty_t$；
- `source`（$c=1/\kappa$）：$v^*=y-\kappa K^{-1}y$，拟合 $y_t$；
- $d_t$ **完全不出现在固定点**（只影响对角与收敛率）。
- 对应原稿 `lem:target` (11)：$v_t^*=W_{t-1}\phi_t/(\kappa_tc_t)$，
  $W_t=W_{t-1}+(h_t-W_{t-1}\phi_t)\phi_t^*/\kappa_t$。

## 3. 四格（D1–D4）与两组配对

| 格 | 矩阵 | 对角（$d=1$） | 固定点 |
|---|---|---|---|
| D1 raw | $K$ | $\kappa_t$ | $y-K^{-1}\kappa y$ |
| D2 row(raw) | $\bar K$ | $1/\sum_rK_{tr}$ | 同 D1 |
| D3 source | $L=K\kappa^{-1}$ | $1$ | $y-\kappa K^{-1}y$ |
| D4 row(source) | $\bar L$ | $1/\sum_rL_{tr}$ | 同 D3 |

**P2（`proved`）**：任意正对角 $R$，$\mathrm{FP}(RA)=\mathrm{FP}(A)$（作为集合，对每 $y$ 逐分量相等）。
故 $\mathrm{FP}(D1)=\mathrm{FP}(D2)$、$\mathrm{FP}(D3)=\mathrm{FP}(D4)$；"先归一化再校正"
$\tilde A=\bar K\kappa^{-1}=R_K L$ 与 D3 同固定点但矩阵不同。逐行步长 $\eta_t$ 也不改变固定点。

**P3（`proved`）**：列标度改变固定点，且

$$v^{src}-v^{raw}=K^{-1}\kappa y-\kappa K^{-1}y=[K^{-1},\mathrm{diag}\kappa]\,y
=\sum_{s<t}(K^{-1})_{ts}(\kappa_s-\kappa_t)y_s .$$

- 相等（对所有 $y$）$\iff[\mathrm{diag}\kappa,K^{-1}]=0$；充分条件：$\kappa$ 常数；
- $T=2$ 的**充要**条件：$K_{21}=0$ 或 $\kappa_1=\kappa_2$（精确）；
- 一般位置（$(K^{-1})_{ts}\ne0,\ t>s$）下，$\mathrm{FP}(c)=\mathrm{FP}(1)$ 对所有 $y$ $\iff c$ 常数；
- 精确吸收形式：$v^*(c)=C^{-1}\Phi(Cy)$，$\Phi(z)=(\kappa+\mathcal K)^{-1}\mathcal Kz$。

## 4. 深度行为（P4，`proved`）

$v^\ell-v^*=(I-\eta A)^\ell(v^0-v^*)$；$A$ 三角 $\Rightarrow$ $\mathrm{spec}=\{1-\eta A_{tt}\}$，
对一切 $v^0$ 收敛 $\iff\max_t|1-\eta A_{tt}|<1$（谱半径即该值）。
$I-\eta A$ 幂零 $\iff\eta A_{tt}=1\ \forall t$，此时 $\ell\ge T$ 精确；$v^0=0$ 时 $\ell\ge T-1$ 已够。
$A=L$：$L_{tt}=1$，$\eta=1$ 幂零；一般 $\eta\in(0,2)$。
$A=\bar L$：$\bar L_{tt}=1/\sum_rL_{tr}\in(0,1]$（$L\ge0$ 时），$0<\eta<2$ 收敛但**不幂零**。

**P5（`proved` + 反例，修正原稿 L100–101）**：$L$ 有负元素时 $\bar A_{tt}$ 可 $\le0$ 或 $>1$。
反例：$p_1=(1,-1)$、$p_2=(-2,1)$、线性核 → $\kappa=(2,5)$、$K_{21}=-3$、行和 $2$、
$\bar K_{22}=5/2$、$\rho(I-\bar K)=3/2$，$\eta=1$ 时 $v_2^{\ell+1}=-\tfrac32v_2^\ell-\tfrac32y_1$ 发散，
**而固定点不变**。$p_2=(-1,1)$ 则行和为 $0$，行归一化未定义。原稿"positive diagonal at most one"
只在 $L\ge0$（指数核）下成立。

## 5. 双头分母匹配（P6–P8，`proved`）

设 (H1) 键平移协变 $u^+_{t,s+1}=u^-_{t,s}$；(H2) 头 $+$ 的 $s=1$ 槽分数 $b_t$、值 $0$；(H3) 温度 $\tau_\pm$。
$Z^-_t=\sum_{s\le t}e^{u^-_{ts}/\tau_-}$，$Z^+_t=e^{b_t/\tau_+}+\sum_{s<t}e^{u^-_{ts}/\tau_+}$。则（$T\ge2$，分数开集）

$$Z^-_t=Z^+_t\ \forall t\iff\tau_+=\tau_-\ \text{且}\ b_t=u^-_{t,t}\ \forall t .$$

原稿构造：$\tau$ 同、$b_t=0$、$u^-_{tt}=p_t^\top Gp_t-\ell_t=0$ → 精确匹配（把 `app:attention` 的
"因为 $\tilde h_{tt}=0$" 从充分升级为充要）。
未校正（去掉 $-\ell_s$）时自分数 $=p_t^\top Gp_t=\log\kappa_t$（**不是** $\kappa_t$，这是最容易写错的单位），单个常数 $b$
仅在 $\log\kappa_t\equiv b$ 时匹配，否则失配 $e^{u_{tt}/\tau}-e^{b/\tau}=\kappa_t^{1/\tau}-e^{b/\tau}$。
**P7**：失配时固定点解 $Wv^*=R\mathcal W\hat y$，$R=\mathrm{diag}(Z^-_t/Z^+_t)$，故多出
$W^{-1}(R-I)\mathcal W\hat y$，逐分量 $(\rho_t-1)\sum_{s<t}W_{ts}y_s$（只加在目标一侧）；
常数但错误的 $\rho$ 会把固定点缩放 $\rho$ 倍（P2 的行不变性**不适用**）。
**P8**：$\rho_t=1+(u_{tt}-b)/(\tau t)+O(\tau^{-2})$（高温一阶消失，但任何有限 $\tau$ 仍不同）；
$\tau\to0$ 时 $\rho_t\to e^{(M_t-\max(b,M'_t))/\tau}$，可为 $0,1,\infty$——极限为 1 也可能只是
"某过去源主导两分母"的**遮蔽**，不等于匹配。

## 6. 实现对象（P9，`proved`）

指数头权重恒为 $e^{u}>0$；可实现判据：$\log K_{ts}=a_t+\beta_s+\langle\tilde q_t,\tilde k_s\rangle$（充要，构造见 proof §10）。
`source` 分数恰满足（$\log L_{ts}=p_t^\top Gp_s-\log\kappa_s$）。
**线性核**（$d\ge2$，$\log(p^\top q)$ 不可加分离）任何指数头都无法实现 → `prop:counterexample`/`thm:budget`/Fig.1
不是 attention 实验。
raw/row(raw) 的两个障碍：(O1) 权重是 $e^u$ 而非 $K$；(O2) BOS 与自分数不匹配。
但 (O2) 可用**增广 BOS** 解决（查询加一维 $\log\kappa_t$、BOS 键取单位权，则 $b_t=\log\kappa_t=u_{tt}$），
故指数核下 raw 的**矩阵可实现**（`checks.py` P9 验证 raw 分数 + softmax = row$(K)$，误差 $<10^{-12}$）。
**所以核校正不可替代的作用不是"可实现性"，而是"让固定点拟合 $y_t$ 而非 $\kappa_ty_t$"。**

## 7. 退化（P10，`proved`）

零核：更新为恒等，每个 $v$ 都是固定点；$\kappa_{t_0}=0$ 时第 $t_0$ 行不含 $v_{t_0}$，成为约束（一般无解）。
秩一核 $K=uu^\top$：`raw` $v_t^*=u_{t-1}y_{t-1}/u_t$、`source` $v_t^*=u_ty_{t-1}/u_{t-1}$，都退化为 lag-1 预测器
（零残差 $\iff u_ty_t$ 常数 / $y_t/u_t$ 常数）。重复特征值不影响谱判据；$\eta A_{tt}=2$ 时特征值 $-1$，不收敛。
非方阵不出现；行和 $\le0$ 见 P5。

## 8. 对"$L$ 与 $\bar L$ 同固定点"的四分解读

| 读法 | 判定 |
|---|---|
| 固定点**集合**相同 | **真**（P2） |
| **目标函数**相同 | **假/无对象**：$A$ 非对称，不存在标量势；$\Phi_A$ 的驻点是 $(A+A^\top)(v-\hat y)=0$，与 $\ker A$ 不同 |
| **梯度**相同 | **假**：分别为 $A^\top(v-\hat y)$ 与 $\bar A^\top(v-\hat y)$，只差左乘正对角，方向不同 |
| 某标量目标最优解重合 | **仅退化**：$A$ 对称时才有凸目标，而此时无耦合、固定点为 0 |

正确表述：**同一固定点集合、不同有限层行为、都无梯度结构**；真正的目标变化在**列**方向
（$\kappa_ty_t\to y_t$，差 $[\mathrm{diag}\kappa,K^{-1}]y$）。

## 9. 证据等级与文件

- P1/P2/P4 = 经典（三角前代、左预条件、Richardson 谱判据）的改写与精确化；P3/P5/P6/P7/P9 的组合形式
  = **候选，需文献确认**（未做系统检索；相关方向见 `limitations.md` §6，Kaczmarz 键范数步长已有工作）。
- 文件：`statement.md`（对象/假设/量词/命题）、`proof.md`（逐步证明）、
  `checks.py`（75 条断言，`python3 -I checks.py`，seed 20261125）、`results.json`（环境/命令/断言/精确有理数）、
  `run.log`（完整 stdout）、`limitations.md`（反例 C1–C11、失败尝试、未解决问题 Q1–Q6、改稿建议 S1–S5）、
  `paper_candidate.md`（228 词英文，candidate only）、`../ROUND_01_REPORT.md`（交接）。
- 未修改 `paper/`。B/C 未执行。

---

## 10. 证明要点（完整版见 `proof.md`，此处给可复核的关键步骤）

**P1.** 固定点方程 $Av^*=A_<\hat y$ 的第 $t$ 行除以 $d_t$：
$\kappa_tc_tv_t^*=\sum_{s<t}K_{ts}c_s(y_s-v_s^*)$。令 $w=Cv^*$，则
$(\mathrm{diag}\kappa+\mathcal K)w=\mathcal KC y$；因 $\mathrm{diag}\kappa+\mathcal K=K$（下三角、对角 $\kappa$、
严格下三角 $\mathcal K$），故 $w=K^{-1}\mathcal KCy$，$v^*=C^{-1}(I-K^{-1}\kappa C)y=y-C^{-1}K^{-1}\kappa Cy$。
唯一性：$K$ 下三角且对角 $>0$（引理 0.1）。$d$ 在第一步被消去。
残差：在 (1.1) 两边加 $\kappa_tc_tr_t$ 并用 $v_t^*+r_t=y_t$ 得 $\sum_{s\le t}K_{ts}c_sr_s=\kappa_tc_ty_t$。
$W$ 递归：$\kappa_tc_tv_t^*=\langle\phi_t,W_{t-1}\rangle$ 给出 $c_tr_t=(h_t-W_{t-1}\phi_t)/\kappa_t$。

**P2.** $RAv=(RA-\mathrm{diag}(RA))\hat y\iff R[Av-(A-D_A)\hat y]=0\iff Av=(A-D_A)\hat y$。
只用 $R$ 可逆；行和可负（P5），只要 $\ne0$。四格与混合次序按 $R$ 的具体形式代入。

**P3.** 由 P1 逐项相减；$(K^{-1}\kappa)_{ts}-(\kappa K^{-1})_{ts}=(K^{-1})_{ts}(\kappa_s-\kappa_t)$。
$T=2$：$K^{-1}_{21}=-K_{21}/(\kappa_1\kappa_2)$，差只有第 2 分量 $-K_{21}(\kappa_1-\kappa_2)y_1/(\kappa_1\kappa_2)$。
一般位置：$[C,K^{-1}\kappa]=0$ 的 $(t,s)$ 元为 $(c_t-c_s)(K^{-1})_{ts}\kappa_s$。

**P4.** $v^{\ell+1}-v^*=(I-\eta A)(v^\ell-v^*)$；三角阵谱即对角；谱半径 $<1$ 是线性迭代对一切初值收敛的充要条件。
$I-\eta A$ 下三角，幂零 $\iff$ 对角全零 $\iff\eta A_{tt}=1$；$(I-\eta A)^{T-1}$ 唯一可能非零元为
$(T-1,0)$，它作用在 $v^0-v^*$ 上只取第 1 分量，而 $v^*_1=0$，故 $v^0=0$ 时 $T-1$ 层足够。
$L_{tt}=\kappa_t/\kappa_t=1$；$\bar L_{tt}=1/\sum_rL_{tr}$。

**P5.** $A\ge0$ 时分母 $\ge A_{tt}$，故 $\bar A_{tt}\le1$；有符号时无此界。反例的算术：
$\bar K=\begin{pmatrix}1&0\\-3/2&5/2\end{pmatrix}$，$I-\bar K$ 的第 2 行 $=(3/2,-3/2)$，特征值 $-3/2$。

**P6.** (⇐) 代入。(⇒) 固定 $t\ge2$、$r<t$，只让 $u=u^-_{t,r}$ 变动：
$e^{u/\tau_-}-e^{u/\tau_+}=\text{const}$ 在区间上成立，求导得 $\tau_-^{-1}e^{u/\tau_-}=\tau_+^{-1}e^{u/\tau_+}$，
取对数后对区间内所有 $u$ 成立 $\Rightarrow 1/\tau_-=1/\tau_+$；再比较常数得 $b_t=u^-_{tt}$。
$T=1$ 时无此自由度，温度可不同。

**P7.** 一层为 $v-\eta(Z^-)^{-1}Wv+\eta(Z^+)^{-1}\mathcal W\hat y$；令其等于 $v$，乘 $Z^-$ 得
$Wv^*=R\mathcal W\hat y$。与匹配情形相减即得多出项。$R$ 常数时 $v^*=\rho v^*_{match}$。

**P8.** $e^{u/\tau}=1+u/\tau+O((u/\tau)^2)$，两分母分别为 $t+\frac1\tau\sum_{s\le t}u_{ts}$ 与
$t+\frac1\tau(b+\sum_{s<t}u_{ts})$，比值展开即 (9.1)。

**P9.** 取对数把"可实现"化为"$\log K$ 属于 加性行项 + 列项 + 有限秩双线性"；构造用
$q_t=(\tilde q_t,a_t,1)$、$k_s=(\tilde k_s,1,\beta_s)$。交叉差分是必要条件的可检验形式。

**P10.** 秩一核：$v_t^*=S_{t-1}/u_t$ 且 $S_t=u_ty_t$，故 $v_t^*=u_{t-1}y_{t-1}/u_t$。

## 11. 关键反例数值（精确，均来自 `results.json` 的 `exact_results`）

- 2×2 四格（$K=\begin{pmatrix}1&0\\1&2\end{pmatrix}$，$y=(1,0)$）：FP $=(0,\tfrac12),(0,\tfrac12),(0,1),(0,1)$；
  深度 1：`raw` $(0,1)$ vs `row(raw)` $(0,\tfrac12)$；深度 2：`raw` $(0,\tfrac12)$（幂零）vs
  `row(raw)` $(0,\tfrac34)$。
- 3×3（$L=\begin{pmatrix}1&0&0\\2&1&0\\-1&\tfrac34&1\end{pmatrix}$，$y=(1,\tfrac12,2)$）：
  FP $=(0,2,-\tfrac{17}{8})$；$L$ 的深度 1/2/3 $=(0,2,-\tfrac58)\to$ FP $\to$ FP；
  `row(L)` 的深度 $=(0,\tfrac23,-\tfrac56)\to(0,\tfrac{10}{9},-\tfrac{11}{9})\to(0,\tfrac{38}{27},-\tfrac{83}{54})$，
  行和 $(1,3,\tfrac34)$、对角 $(1,\tfrac13,\tfrac43)$。
- 有符号核发散：$\bar K_{22}=5/2$，$\rho=3/2$，$v_2^{\ell+1}=-\tfrac32v_2^\ell-\tfrac32y_1$。

## 12. 复现

```bash
python3 -I results/A_normalization/checks.py         # → 75/75 PASS，写 results.json
```
环境：Python 3.12.13、NumPy 2.5.3、seed 20261125、约 0.04 s。`run.log` 是完整 stdout。
断言与命题的对应表见 `proof.md` §12；浮点只作交叉验证，$2\times2/3\times3$ 用 `Fraction` 精确前代。
