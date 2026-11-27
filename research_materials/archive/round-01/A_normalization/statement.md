# Task A 陈述：CKD 固定点拟合的目标、四种归一化与双头 attention 的分母匹配

> 交付物 D2（Task A，P0）。本文件给出对象、假设、量词、命题编号与状态；逐步证明见 `proof.md`，
> 数值/符号核验见 `checks.py` 与 `results.json`，边界与反例见 `limitations.md`。
> **本文件与原稿的关系**：原稿 `paper/` 是符号与假设的唯一权威；`context/CLAIM_MAP.md` 与
> `tasks/ROUND_01_FULL_SPEC.md` 中的提法一律视为**待核实的候选**，不作为已知事实使用。
> 每条命题都标注与原稿 label 的对应关系。
>
> 状态标签只使用规范允许的五种：`proved` / `conditional` / `unverified` / `refuted` / `blocked`。

---

## 0. 两个必须先分开的"unnormalized"（D1 工作表 R-01）

原稿中 "unnormalized" 有两种互不相干的含义，混用会让四格分类整体错位：

| 记号 | 含义 | 出处 | 数学对象 |
|---|---|---|---|
| **U1：未做核校正** | 列标度 $c_s=1$，拟合目标是 $\kappa_s y_s$ | `03_main_results.tex` L21（"Unnormalized CKD has $c_t=1$ and fits $h_t=\kappa_ty_t$"） | 矩阵 $A^{\mathrm{raw}}_{ts}=\mathbf 1_{s\le t}d_tK(p_t,p_s)$ |
| **U2：未做行 softmax** | 指数头不除分母（仍含 $-\ell_s$ 的 source 校正） | `appendix_core.tex` L14–19（"With unnormalized exponentials the two sums are…"） | 权重 $L_{ts}=K_{ts}/\kappa_s$ |

本文一律用符号而不用"unnormalized"一词：**核校正**指 $c_s=1/\kappa_s$（列方向），
**行归一化**指除以行和（左乘正对角矩阵）。两者正交，可叠加。原稿 `prop:attention`
的构造属于 U2（无分母）+ 已含核校正，即本文的 `source` 格，不是 `raw` 格。

---

## 1. 对象、记号与假设

### 1.1 对象

固定正整数 $T$（前缀长度）与位置 $t=1,\dots,T$。

- 特征 $\phi_t\in\mathcal H$，自核 $\kappa_t=\langle\phi_t,\phi_t\rangle$，核值
  $K_{ts}=\mathbf 1_{s\le t}K(p_t,p_s)$，其中 $K_{tt}=\kappa_t$。
- 只用到 $K$ 的**下三角块**；**不要求 $K$ 对称**。$K$ 作为 $T\times T$ 矩阵记为
  $K\in\mathbb R^{T\times T}$，并记严格下三角部分
  $\mathcal K:=K-\mathrm{diag}(\kappa_1,\dots,\kappa_T)$。
- 标度 $D=\mathrm{diag}(d_1,\dots,d_T)$、$C=\mathrm{diag}(c_1,\dots,c_T)$，$d_t,c_t>0$。
  因果权重矩阵
  $$A_{ts}=\mathbf 1_{s\le t}\,d_tK(p_t,p_s)\,c_s,\qquad A=DKC .$$
- 目标 $y\in\mathbb R^T$，其中 $y_t=x_{t+1}$。定义**移位目标向量**
  $\hat y\in\mathbb R^T$：$\hat y_s=y_s\ (s\le T-1)$，$\hat y_T$ 任意（第 $T$ 行不使用）。
  这对应 (7) 式中的 $\mathbf 1_{s<t}y_s$：**第 $t$ 行不含 $y_t$**，这是全部下标的根源。
- 深度迭代（= 原稿 (7) 式，$\ell=0,1,2,\dots$）：
  $$v^{\ell+1}=v^\ell-\eta\bigl(Av^\ell-(A-D_A)\hat y\bigr),\qquad D_A:=\mathrm{diag}(A_{11},\dots,A_{TT}).$$
  等价的分量写法即原稿 (7)：$v_t^{\ell+1}=v_t^\ell-\eta\sum_{s\le t}A_{ts}(v_s^\ell-\mathbf 1_{s<t}y_s)$。
- 固定点 $v^*$：$Av^*=(A-D_A)\hat y$。残差 $r_t:=y_t-v_t^*$，在线算子
  $W_t=\sum_{s\le t}c_sr_s\phi_s^*$，$W_0=0$。

### 1.2 假设

- **A1（严格正自核）** $\kappa_t>0$ 对所有 $t$。
- **A2（因果/下三角）** $A_{ts}=0$ 当 $s>t$，由 $\mathbf 1_{s\le t}$ 保证；因此 $A$ 下三角。
- **A3（正标度）** $d_t>0$，$c_t>0$。
- **A4（有限前缀）** $T<\infty$。
- **A5（指数核，仅在 attention 实现处需要）** $K_{2,G}(p,q)=e^{p^\top Gq}$，$G=R^\top R\succ0$，
  $\ell_s:=\log\kappa_s=p_s^\top Gp_s$。
- **A6（可实现性，仅在引用 `thm:budget` 时需要，本任务不主张）** 存在 HS 算子 $W_g$ 使 $y_t=W_g\phi_t$。

**量词约定**：命题 P1–P4、P10 的陈述形式统一为
"对任意 $T\ge1$、任意满足 A1–A4 的 $K$ 与任意 $y\in\mathbb R^T$、任意正标度 $d,c$"；
凡需要额外假设（A5、$L\ge0$、$T\ge2$ 等）都在命题内显式写出。

### 1.3 初始化与对角正性

- 初始化 $v^0$ **任意**；固定点不依赖 $v^0$（P4(a)）。
- $W_0=0$；$W_{t-1}$ 只含 $s<t$ 的项，故 $v_t^*=W_{t-1}\phi_t/(\kappa_tc_t)$ 是"用更新前的在线算子做预测"。
- 对角正性：$A_{tt}=d_t\kappa_tc_t$。A1+A3 $\Rightarrow A_{tt}>0$，这是 P1 唯一性与 P4 判据的全部来源；
  **$d_t$ 只出现在对角**，这是 P2 的机制。

---

## 2. 四格映射（定义 D1–D4）及其固定点方程

| 格 | 矩阵 | 对角（取 $d_t=1$） | 固定点方程 |
|---|---|---|---|
| **D1 `raw`** | $A^{\mathrm{raw}}=K$（$c=1$） | $\kappa_t$ | $\kappa_tv_t^*=\sum_{s<t}K_{ts}(y_s-v_s^*)$ |
| **D2 `row(raw)`** | $\bar K_{ts}=K_{ts}/\sum_{r\le t}K_{tr}$ | $1/\sum_{r\le t}K_{tr}$ | 与 D1 相同 |
| **D3 `source`** | $L_{ts}=K_{ts}/\kappa_s$（$c_s=1/\kappa_s$） | $1$ | $v_t^*=\sum_{s<t}(K_{ts}/\kappa_s)(y_s-v_s^*)$ |
| **D4 `row(source)`** | $\bar L_{ts}=L_{ts}/\sum_{r\le t}L_{tr}$ | $1/\sum_{r\le t}L_{tr}$ | 与 D3 相同 |

另有"先归一化再校正"的混合次序（任务第 1 问所列第四种，需先确认其有定义）：
$\tilde A:=\bar K\,\mathrm{diag}(1/\kappa)$，即先做 D2 再做列校正。它是良定义的，且
**与 D3 有相同固定点、但矩阵不同**（`proof.md` 推论 3.1(c)）。图式：

```
   raw  ──行归一化（左乘正对角）──▶  row(raw)        ┐ 固定点类 c=1
    │                                   │            │
 核校正（右乘对角）                核校正           │ 竖箭头改变固定点
    ▼                                   ▼            │
  source ──行归一化──────────────▶ row(source)      ┘ 固定点类 c=1/κ
```

**水平箭头恒保持固定点（P2），竖直箭头一般改变固定点（P3）。** 四格、连同混合次序，
恰好坍缩为**两个**固定点类。

---

## 3. 命题

### P1（主公式与三角方程） — `proved`

**假设** A1–A4。**结论** 固定点存在、唯一、不依赖 $v^0$ 与 $d$，且
$$v^*(c)=C^{-1}(\kappa+\mathcal K)^{-1}\mathcal KC\,y \;=\; y-C^{-1}K^{-1}\kappa Cy,$$
等价地 $v^*=y-r$，$r$ 是下三角系统
$$K\,(c\odot r)=h,\qquad h_t=\kappa_tc_ty_t$$
的唯一解；分量形式 $v_t^*=(\kappa_tc_t)^{-1}\sum_{s<t}K_{ts}c_s(y_s-v_s^*)$，
并且 $v_t^*=W_{t-1}\phi_t/(\kappa_tc_t)$、
$W_t=W_{t-1}+\dfrac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*$，$W_0=0$。

**含义** 被拟合的是**目标序列** $h_t=\kappa_tc_ty_t$，而不是单个算子 $W$：$W_t$ 随 $t$ 变化，
即使在深度固定点也不收敛为常数。`raw` 拟合 $\kappa_ty_t$，`source` 拟合 $y_t$。

**原稿对应** `lem:target`（式 (11)）的独立复推与推广（任意 $c$，含 $d_t$ 消失的显式论证）。

### P2（行标度不变性；四格的两组配对恒等式） — `proved`

**假设** A1–A4，$R=\mathrm{diag}(\rho_1,\dots,\rho_T)$ 为**任意**正对角。**结论**
$$\mathrm{FP}(RA)=\mathrm{FP}(A)\quad(\text{作为集合}),$$
且对每个 $y$ 唯一固定点逐分量相等。特别地
$$\mathrm{FP}(D1)=\mathrm{FP}(D2),\qquad \mathrm{FP}(D3)=\mathrm{FP}(D4),\qquad \mathrm{FP}(\tilde A)=\mathrm{FP}(D3).$$
逐行步长 $\eta_t$ 也可折入 $R$，故**逐行步长不改变固定点**。

**原稿对应** `02_framework.tex` L88–90 与 `03_main_results.tex` L100 的"正行标度不改变三角固定点方程"；
本命题把它加强为"任意正左对角"，并给出四格配对。

### P3（列标度敏感性；显式差与充要条件） — `proved`

**假设** A1–A4。**结论** 对正对角 $C,C'$，
$$v^*(C')-v^*(C)=\bigl[C'^{-1}K^{-1}\kappa C'-C^{-1}K^{-1}\kappa C\bigr]y .$$
`raw` 与 `source` 的**显式差**为
$$v^{\mathrm{src}}-v^{\mathrm{raw}}=K^{-1}\kappa y-\kappa K^{-1}y=[K^{-1},\mathrm{diag}\,\kappa]\,y
=\sum_{s<t}(K^{-1})_{ts}(\kappa_s-\kappa_t)\,y_s .$$
因此
(i) $v^{\mathrm{src}}=v^{\mathrm{raw}}$ 对所有 $y$ $\iff$ $[\mathrm{diag}\,\kappa,\,K^{-1}]=0$；
(ii) 充分条件：$\kappa$ 为常数；
(iii) $T=2$ 时**充要**条件：$K_{21}=0$ 或 $\kappa_1=\kappa_2$（精确，非近似）；
(iv) 若 $(K^{-1})_{ts}\ne0$ 对所有 $t>s$（一般位置），则 $\mathrm{FP}(c)=\mathrm{FP}(1)$ 对所有 $y$
$\iff$ $c$ 为常数。

**含义** 核校正**改变**固定点，改变量精确等于"自核差 × 逆核耦合"的加权和；
它既不是纯粹的收敛速度问题，也不是可吸收的标度——除非 $\kappa$ 沿轨迹恒定（正是 `cor:fixedtau` 的机制）。

### P4（深度迭代 = Richardson；精确收敛判据；nilpotency） — `proved`

**假设** A1–A4。**结论**
(a) $v^\ell-v^*=(I-\eta A)^\ell(v^0-v^*)$；
(b) $A$ 下三角 $\Rightarrow$ $\mathrm{spec}(I-\eta A)=\{1-\eta A_{tt}\}_t$（含重数），故对**所有** $v^0$ 收敛
$\iff\max_t|1-\eta A_{tt}|<1$，且谱半径恰为该最大值（收敛是几何的，可带多项式前因子）；
(c) $I-\eta A$ 幂零 $\iff$ $\eta A_{tt}=1$ 对所有 $t$；此时 $(I-\eta A)^T=0$，$\ell\ge T$ 即达固定点；
若 $v^0=0$ 则 $\ell\ge T-1$ 即达（因 $v_1^*=0$）；
(d) $A=L$ 时 $L_{tt}=1$，故 $\eta=1$ 幂零；一般 $\eta$ 的充要条件是 $0<\eta<2$；
(e) $A=\bar L$ 时 $\bar L_{tt}=1/\sum_{r\le t}L_{tr}$；若 $L\ge0$ 则 $\bar L_{tt}\in(0,1]$，
$0<\eta<2$ 足够，但**不幂零**（除非该行无过去项），故**没有**"$T$ 层精确"结论。

**原稿对应** `prop:depth`（式后 L96–101）。本命题补全了 (b) 的精确性、(c) 的幂零条件、
(e) 与 "$A=L$ 的 $T$ 层终止" 的**区别**——这正是 D1 工作表 V-07 所指的"不同"。

### P5（行归一化对角性的适用范围修正） — `proved`（并附反例）

**假设** A1–A4。**结论**
(a) $\bar A_{tt}=A_{tt}/\sum_{r\le t}A_{tr}$；若 $A\ge0$ 则 $\bar A_{tt}\in(0,1]$；指数核下 $L$ 在因果块上严格为正，故 $\bar L_{tt}\in(0,1]$。
(b) 若 $A$ 有负元素，$\bar A_{tt}$ 可 $\le0$ 或 $>1$：此时
$\rho(I-\eta\bar A)=\max_t|1-\eta\bar A_{tt}|$ 在 $\eta=1$ 时可 $>1$，**深度迭代发散而固定点不变**。
(c) 若某行 $\sum_rA_{tr}=0$，行归一化**未定义**（0/0）。

**反例（精确）** $p_1=(1,-1)$，$p_2=(-2,1)$，线性核：$\kappa=(2,5)$，$K_{21}=-3$，行和 $2$，
$\bar K_{22}=5/2$，$\rho(I-\bar K)=3/2>1$，$\eta=1$ 时 $v_2^{\ell+1}=-1.5\,v_2^\ell-1.5\,y_1$ 几何发散。
取 $p_2=(-1,1)$ 则行和 $=0$，$\bar K$ 未定义。

**原稿对应** `03_main_results.tex` L100–101 的 "positive diagonal at most one; its depth convergence
also holds for $0<\eta<2$"。该句在 $L\ge0$（指数核）下正确；在 `prop:counterexample` 所用的**线性核**下
**不成立**（`refuted` 的是该句的无限定读法，不是固定点结论）。

### P6（双头分母匹配的充要条件） — `proved`

**结构假设**
(H1) 键平移协变：$k^+_{s+1}=k^-_s$（故 $u^+_{t,s+1}=u^-_{t,s}$，$s=1,\dots,T-1$）；
(H2) 头 $+$ 在 $s=1$ 有 BOS 槽：分数 $b_t=\langle q^+_t,\beta\rangle$、值 $0$；头 $-$ 无 BOS；
(H3) 温度 $\tau_\pm>0$。
记 $Z^-_t=\sum_{s\le t}e^{u^-_{t,s}/\tau_-}$，$Z^+_t=e^{b_t/\tau_+}+\sum_{s=1}^{t-1}e^{u^-_{t,s}/\tau_+}$。

**结论（$T\ge2$）** 对所有处于开集的分数阵列，
$$Z^-_t=Z^+_t\ \ \forall t\iff \tau_+=\tau_- \text{ 且 } b_t=u^-_{t,t}\ \ \forall t.$$
原稿构造满足：$\tau_+=\tau_-$，$b_t=0$，$u^-_{t,t}=\tilde h_{t,t}=p_t^\top Gp_t-\ell_t=0$，故**精确匹配**。

**推论（未校正时不可能匹配）** 若分数不含 $-\ell_s$，则第 $t$ 行自分数是
$u^-_{t,t}=p_t^\top Gp_t=\log\kappa_t$（注意：**是 $\log\kappa_t$，不是 $\kappa_t$**），随 $t$ 变。
单个常数 BOS 分数 $b$ 只能在 $\log\kappa_t\equiv b$ 时匹配；否则第 $t$ 行的失配量为
$e^{u^-_{t,t}/\tau}-e^{b/\tau}=\kappa_t^{1/\tau}-e^{b/\tau}$（$\tau=1$ 时为 $\kappa_t-e^{b}$）。**因此不能声称任意未经校正的双头自动实现 raw row-softmax**（spec 第 15 行）。

**推论（必须分别保留的情形）** 若头 $+$ 的键带一个相对常数偏置 $\beta$（即 $u^+_{ts}=u^-_{t,s-1}+\beta$），
则匹配还需 $\beta=0$；若两头用不同 $G$（$G_+\ne G_-$）则分数不同、分母一般不等。
即：**同一 $G$、同一温度、相对偏置为零、BOS 分数等于自分数**，四者缺一不可。

### P7（失配的后果：固定点方程多出的项） — `proved`

**假设** 同 P6，但允许 $\rho_t:=Z^-_t/Z^+_t\ne1$。**结论** 两头实现
$$v^{\text{new}}=v-\eta\,(Z^-)^{-1}Wv+\eta\,(Z^+)^{-1}W_<\hat y,\qquad W_{ts}=e^{u^-_{ts}/\tau},$$
其固定点解
$$Wv^*=R\,\mathcal W\hat y,\quad R=\mathrm{diag}(\rho_t),\qquad
v^*_{\text{mis}}=W^{-1}R\,\mathcal W\hat y=v^*_{\text{match}}+W^{-1}(R-I)\mathcal W\hat y .$$
逐分量多出项为 $(\rho_t-1)\sum_{s<t}W_{ts}y_s$（只加在**目标**一侧）。
无影响 $\iff(R-I)\mathcal W=0$ $\iff$ 每行 $\rho_t=1$ 或该行无过去项。
**常数但错误的 $\rho\ne1$ 会把固定点整体缩放 $\rho$ 倍**，不是零操作——因为只有目标一侧被缩放，
P2 的行不变性在此**不适用**。

### P8（温度极限：精确 vs 一阶） — `proved`（在 $\sup|u|,\ |b|<\infty$ 下）

**结论** $Z^-_t-Z^+_t=e^{u^-_{tt}/\tau}-e^{b/\tau}$，故
$$\rho_t=1+\frac{u^-_{tt}-b}{\tau\,t}+O\bigl((M/\tau)^2\bigr)\quad(\tau\to\infty),$$
即高温下失配以 $1/\tau$ 一阶消失（**近似**结论，任何有限 $\tau$ 下固定点仍不同）；
$\tau\to0$ 时，记 $M_t=\max_{s\le t}u_{ts}$、$M'_t=\max_{s<t}u_{ts}$（$M_t\ge M'_t$），则
$$\rho_t\to\exp\!\ \Bigl(\tfrac{M_t-\max(b,M'_t)}{\tau}\Bigr)(1+o(1))\in\{0,1,\infty\}.$$
极限为 $1$ 当且仅当 $M_t=\max(b,M'_t)$：既包括精确匹配 $b=u_{tt}$，也包括"某个过去源同时主导两个分母"
的**遮蔽**情形——此时失配仍存在，只是被低温掩盖。**唯一使失配对每个 $\tau$ 都为零的是精确匹配。**

### P9（指数头实现的是"指数分数"，不是核矩阵；两个独立障碍） — `proved`

**结论**
(i) 任何指数头实现的权重是 $W_{ts}=e^{u_{ts}}>0$。若某 $s<t$ 有 $K_{ts}<0$，则**不存在**实分数
使权重与 $K$（或 $\bar K$）成正比。`prop:counterexample` 的 $a^\top b=-4$ 即此情形。
(ii) 可实现性判据：$K_{ts}>0$ 且 $\log K_{ts}=a_t+\beta_s+\langle\tilde q_t,\tilde k_s\rangle$（因果块上）。
(iii) `source` 分数**恰**满足该形式：$\log L_{ts}=p_t^\top Gp_s-\log\kappa_s$（$a_t=0$，$\beta_s=-\log\kappa_s$）。
故核校正不是"为了可实现"，而是**为了把对角分数变成 0**，从而让 P6 的分母匹配成立。
(iv) 线性核 $K=p^\top Gq$：$d\ge2$ 时 $\log(p_t^\top Gp_s)$ 不可加分离（交叉差分非零），
故无指数头能实现 $K$ 或 $\bar K$；$d=1$ 且 $p_tp_s>0$ 时 $\log(p_tp_s)=\log p_t+\log p_s$ 可分离，
`row(raw)` **可以**用对数特征实现。
(v) raw/row(raw) 的 attention 实现有**两个独立障碍**：(O1) 权重是 $e^u$ 而非 $K$；
(O2) BOS 与自分数不匹配（P6）。
(vi) **但 O2 有第二条出路**：把 $\log\kappa_t=p_t^\top Gp_t$（token 级标量，属 spec 允许的预处理特征）
作为查询的一个分量、BOS 键取单位权，则 BOS 分数 $=\log\kappa_t=u^-_{tt}$，由 P6 精确匹配
（等价地，BOS 权重 $e^{b}=e^{u_{tt}}=\kappa_t$）。故在**指数核**下，
raw 与 row(raw) 的矩阵**本身是可实现的**（`checks.py` 的 P9 用显式构造验证：
raw 分数 + softmax $=$ row$(K)$，误差 $<10^{-12}$）；不可实现的是**线性核**（O1）。
因此核校正不可替代的作用**不是**"让矩阵可实现"，而是"让固定点拟合 $y_t$ 而不是 $\kappa_ty_t$"。
这一点必须写清楚，否则会把 `prop:attention` 的构造限制误读成"raw 在原理上不可实现"。

**原稿对应** `prop:attention`、`app:attention`、式 (10)（$\tilde h_{t,s}=p_t^\top Gp_s-\ell_s$）。
`prop:attention` 只覆盖 D3/D4 两格（R-02）；本文说明 D1/D2 的障碍对**线性核**是 O1（原理性），
对**指数核**只是 O2（构造性，可用增广 BOS 解决）。

### P10（退化核与边界情形） — `proved`

(a) **零核** $K\equiv0$：$\kappa_t=0$ 违反 A1；更新成为恒等映射，**每个** $v$ 都是固定点，
目标永不被拟合。更强：若只有 $\kappa_{t_0}=0$ 而同行有非零非对角元，则第 $t_0$ 行
**不含** $v_{t_0}$（$A_{t_0t_0}=0$），该行变成对其它坐标的约束，一般无解，且 $v_{t_0}$ 冻结在初值。
(b) **秩一核** $K=uu^\top$：`raw` 的 $v_t^*=u_{t-1}y_{t-1}/u_t$，残差 $r_t=(u_ty_t-u_{t-1}y_{t-1})/u_t$，
故 $r_t=0\ (t\ge2)\iff u_ty_t$ 为常数；`source` 的 $v_t^*=u_ty_{t-1}/u_{t-1}$，
$r_t=0\iff y_t/u_t$ 为常数。两种归一化都把固定点退化为**一阶（lag-1）预测器**。
(c) **重复特征值/重复对角**：三角阵的谱就是对角，重复值不破坏 P4(b) 的判据；
但等号 $\eta A_{tt}=2$ 给出特征值 $-1$，迭代不收敛（$\rho=1$ 但不收敛）——严格不等式不可放宽。
(d) **非方阵**：$A$ 恒为 $T\times T$；不出现非方阵。$W:\mathcal H\to\mathbb R^d$ 非方但与此无关。
(e) **行和为负/零**：见 P5。
(f) **$\kappa_t\le0$**：对 PSD 核只能 $\kappa_t=0$（即 $\phi_t=0$），归入 (a)。

---

## 4. 对原稿"$L$ 与 $\bar L$ 有相同固定点"的确切解读

原稿两处（`02_framework.tex` L88–90、`03_main_results.tex` L100）的句子是**对的但欠限定**。
按四种可能的读法逐一判定：

| 读法 | 判定 | 依据 |
|---|---|---|
| **固定点集合相同** | **真**（`proved`，P2） | 任意正左对角不改变 $Av=(A-D_A)\hat y$ 的解集 |
| **目标函数相同** | **无对象/假**（`proved`） | 迭代是线性 Richardson，矩阵 $A$ 下三角非对称，一般**不存在**标量势 $\Phi$ 使 $\dot v=-\nabla\Phi$；若强行取 $\Phi_A(v)=\tfrac12(v-\hat y)^\top A(v-\hat y)$，其驻点满足 $(A+A^\top)(v-\hat y)=0$，与 $\ker A$ 的解集不同（$T=3$ 反例见 `limitations.md` §3） |
| **梯度相同** | **假**（`proved`） | 两族的"梯度"分别为 $A^\top(v-\hat y)$ 与 $\bar A^\top(v-\hat y)$，只差左乘正对角，方向不同；且二者都不是任何固定势的梯度 |
| **某个标量目标的最优解重合** | **仅退化情形**（`proved`） | 只有 $A$ 对称（即无耦合）时才有凸目标，而此时固定点为 $0$，与有耦合情形不同类 |

**正确表述**（建议原稿改写）："$\bar L=RA$ 是 $A$ 的左乘正对角缩放，故
$L$ 与 $\bar L$ 的**固定点集合相同**；但两者的深度迭代矩阵 $I-\eta L$ 与 $I-\eta\bar L$ 不同，
有限层输出不同，且都不对应任何标量目标的梯度下降。真正的目标变化发生在**列**方向：
`raw` 拟合 $\kappa_ty_t$，`source` 拟合 $y_t$，二者固定点相差 $[\mathrm{diag}\,\kappa,K^{-1}]y$。"

---

## 5. 四种情形的一句话答案（对应任务四个核心问题）

1. **固定点在优化什么？** 它不最小化任何损失；它**精确求解**下三角系统 $K(c\odot r)=h$，
   $h_t=\kappa_tc_ty_t$，即逐位置求解"用更新前算子预测当前目标"的插值问题。
   四个映射的固定点：D1=D2 $=y-K^{-1}\kappa y$；D3=D4 $=y-\kappa K^{-1}y$；
   两者相差 $[\mathrm{diag}\,\kappa,K^{-1}]y$，当且仅当 $\kappa$ 恒定（或 $T=2$ 且 $K_{21}=0$）时相等。
2. **核校正项的作用？** 它改变固定点（P3，精确差），也改变对角从而改变步长/收敛率（P4）；
   在"目标重标度 + 输出重标度"的对角变量替换下可**精确吸收**（P1 的 $C^{-1}\Phi(Cy)$ 形式），
   但它同时把可拟合目标从 $\kappa_ty_t$ 变为 $y_t$——这正是 `prop:counterexample` 与 `thm:budget` 的分野。
3. **双头分母何时可合并？** 充要条件：同温度、键平移协变且无相对常数偏置、BOS 分数等于自分数（P6）。
   不匹配时固定点方程在目标一侧多出 $(\rho_t-1)\sum_{s<t}W_{ts}y_s$（P7），
   高温下以 $1/\tau$ 一阶消失（P8），低温下被放大。
4. **退化与反例**：P5（有符号核的行归一化发散）、P9（负核不可实现）、P10（零核/秩一核/$\eta A_{tt}=2$）。

---

## 6. 证据等级与状态汇总

证据等级定义：**L1 = 原稿已证**；**L2 = 原稿声明但证明为要点式/构造说明**；
**L3 = 本文独立证明**（可作为原稿的补证）；**L4 = 本文候选，需文献确认**。

| 命题 | 状态 | 等级 | 原稿对应 | 证明位置 |
|---|---|---|---|---|
| P1 | `proved` | L3（推广 `lem:target`） | `lem:target` 式 (11) | `proof.md` §2 |
| P2 | `proved` | L3（`02` L88–90 的一句话的加强） | `02` L88–90；`03` L100 | `proof.md` §3 |
| P3 | `proved` | L3（新：显式差与充要条件） | 隐含于 `lem:target` L21–24 | `proof.md` §4 |
| P4 | `proved` | L3（`prop:depth` 的精确化） | `prop:depth` L90–101 | `proof.md` §5 |
| P5 | `proved` + 反例 | L3（**修正** `03` L100 的适用范围） | `03` L100–101 | `proof.md` §6 |
| P6 | `proved` | L3（`app:attention` 的充要化） | `prop:attention`；`app` L20–23 | `proof.md` §7 |
| P7 | `proved` | L3（新：失配的显式多出项） | 无（`app` 只给匹配方向） | `proof.md` §8 |
| P8 | `proved`（有界分数） | L3 | 无 | `proof.md` §9 |
| P9 | `proved` | L3（实现对象与两障碍） | `prop:attention` 的适用范围 | `proof.md` §10 |
| P10 | `proved` | L3 | 无 | `proof.md` §11 |

**关于 novelty**：P1/P2/P4 的内容属于数值线性代数中的经典事实
（三角系统的前代、左预条件不改变解、Richardson 迭代的谱判据），本文只做**改写与精确化**，
不作新结果声明。P3/P5/P6/P7/P9 的**组合形式**（四格分类、精确差公式、分母匹配充要条件与失配项）
在本文范围内未见对应表述，标注为 **L4 候选、需文献确认**；相关方向（Kaczmarz 型键范数归一化步长、
softmax 分母造成的 sink）已有工作，见 `limitations.md` §6 的文献核查记录与 `cit_` 引用。

**未主张的内容**：本文不主张 `thm:budget` 的误差界、不主张算子恢复、不主张 `cor:fixedtau` 的构造
（均属 Task B/C 或原稿要点式论证），也不对 $T\to\infty$ 的极限交换作任何断言（见 `limitations.md` §5）。
