# T3 — 有限周期轨道上 CKD 的目标失配：可实现性判据与非消失残差边界

**日期**：2026-11-25　**轮次**：Round 04 · T3（P1）　**状态**：私有未投稿研究材料
**依赖**：T1REV 已判 P0 通过（`block_T3 = false`），本文件遵守其 C-01（L-4 等式情形）、
C-03（T1C-6 降为 `conditional`）、C-04（用更新前残差 $r_t$）三项修正；未使用 T1C-6 的
(D1)/(D2) 分离。未修改 `inputs/` 与原稿，未访问 GitHub/Notion。

---

## 0. 裁决摘要

研究对象**固定**为：有限周期轨道上的 CKD/仿射核目标失配；$h_t=\kappa_t y_t$ 在特征张成中的
可实现性；依赖 $\kappa_t$ 变异度的显式残差下界。**没有**把它改写成普通加权最小二乘问题来换取
正面结论；相反，第 6 节指出参数递推*确实*是一个行重标度的 Kaczmarz（这是限制，不是结论）。

| 编号 | 主张 | 裁决 | 位置 |
|---|---|---|---|
| **T3-1** | 有限周期：$h\in\operatorname{ran}\mathrm{Ev}_P$ 的**充要**条件 | `proved_independent` | 定理 1 |
| **T3-2** | 周期稳态残差的**精确闭式**（不假定预算恒等式） | `proved_independent` | 定理 2 |
| **T3-3** | 非消失残差的**实例级双边界**与正下界 | `proved_independent` | 定理 3 |
| **T3-4** | T2 §4(3) 的 $c(\kappa)\|B\|^2$ 正下界 | **`refuted`（显式反例）** | 定理 3′(iii)、`STOP.md` |
| **T3-5** | 不存在与实例/周期无关的一致下界 | `proved_independent` | 定理 4 |
| **T3-6** | 有限周期 vs 一般/稠密轨道的边界 | `proved_independent`（含反例） | 定理 5 |
| **T3-7** | $\kappa_t$ 在周期上为常数 $\Rightarrow$ 恒可实现、$r\equiv0$ | `proved_independent` | 推论 1.1 |
| **T3-8** | "$\kappa$ 非常数 $\Rightarrow$ 残差 $>0$" | **`refuted`** | 推论 1.2、例 A′ |

**一句话结论。** 失配**不是** $\kappa$ 变异度的函数，而是"$\kappa$ 加权矩在特征左零空间上的投影"。
失败的一个必要条件是**周期特征秩亏**（$\operatorname{rank}\Phi_P<P$）。因此：在本文的指数核
$K(p,q)=e^{p^\top Gq}$ 下，任意有限周期（点两两相异）都有 $\operatorname{rank}\Phi_P=P$，
raw CKD 的周期残差**恒为零**；原稿的 $9/7$ 与 $\pm4/5$ 失配来自**低秩**线性/仿射特征
（$3>2$、$6>3$），而**不是**来自 $\kappa$ 的变化本身。这一条同时限制 C1 的可推广性（见 §10）。

---

## 1. 设定（T3-S1 … T3-S5）

**(S1) 特征与核.** $\mathcal H$ 为实 Hilbert 空间；$\varphi:X\to\mathcal H$ 是某正定核
$K(x,x')=\langle\varphi(x),\varphi(x')\rangle$ 的特征映射。轨迹 $p_1,p_2,\dots$，
$\varphi_t:=\varphi(p_t)\in\mathcal H$，
$\kappa_t:=\langle\varphi_t,\varphi_t\rangle=K(p_t,p_t)>0$（设 $\varphi_t\ne0$）。
记 $\nu_t=\varphi_t/\sqrt{\kappa_t}$（单位向量）。

**(S2) 线性可实现目标.** $y_t=W_g\varphi_t$，$W_g:\mathcal H\to\mathbb R^d$ 有界线性算子。
这是原稿 `eq:features` 的设定；$d$ 为输出维数。

**(S3) raw CKD 的目标.** $h_t:=\kappa_t y_t\in\mathbb R^d$。原稿 `lem:target`
（$c_t=1$）给出
$$
r_t=y_t-\frac{W_{t-1}\varphi_t}{\kappa_t},\qquad
W_t=W_{t-1}+r_t\varphi_t^*,\qquad W_0=0 .
\tag{3.1}
$$
$r_t$ 是**更新前**的固定点残差（T1REV C-04：不用更新后恒等式 $W_t\varphi_t=\kappa_ty_t$，
它对一切轨道恒真，是同义反复；见 CK-11）。

**(S4) 有限周期 (P).** 存在整数 $P\ge1$ 使 $p_{t+P}=p_t$ 对一切 $t\ge1$ 成立
（**从头周期**；非最小周期允许）。于是 $\varphi,\kappa,y,h$ 均 $P$-周期。
记
$$
V_P:=\operatorname{span}\{\varphi_1,\dots,\varphi_P\}\subseteq\mathcal H,\qquad
r_P:=\dim V_P=\operatorname{rank}\Phi_P .
$$
$\Phi_P$ 是 $P\times n$ 的特征矩阵（第 $t$ 行为 $\varphi_t^\top$；取 $n=\dim V_P$ 的一组坐标即可，
环境维数更高时结论不变）；$G:=\Phi_P\Phi_P^\top\in\mathbb R^{P\times P}$ 是周期 Gram 阵，
$G_{st}=\langle\varphi_s,\varphi_t\rangle$，$G_{tt}=\kappa_t$。

**(S5) 评价算子.** 定义
$$
\mathrm{Ev}_P:\ \mathcal L(\mathcal H,\mathbb R^d)\longrightarrow\mathbb R^{P\times d},
\qquad W\longmapsto \bigl(W\varphi_1,\dots,W\varphi_P\bigr),
$$
即 $(\mathrm{Ev}_P W)_t=W\varphi_t$。把 $h=(h_1,\dots,h_P)$ 看作 $P\times d$ 矩阵
（第 $t$ 行为 $h_t^\top$）。记
$$
N_P:=\ker\Phi_P^\top=\{z\in\mathbb R^P:\textstyle\sum_t z_t\varphi_t=0\},
\qquad \operatorname{col}\Phi_P=(\ker\Phi_P^\top)^\perp=N_P^\perp .
$$
$N_P$ 是**特征左零空间**（系数向量的空间），$\dim N_P=P-r_P$。

> **关于任务书 " $h\in V$ " 的读法.** 字面上 $h\in\mathbb R^{P\times d}$ 而 $V_P\subset\mathcal H$，
> 类型不符，无法直接陈述。唯一与问题实质相符的良定读法是
> $$
> \boxed{\ h\in V\ \stackrel{\text{定义}}{=}\ h\in\operatorname{ran}\mathrm{Ev}_P\ }
> $$
> 即"存在一个线性 $W$ 使 $W\varphi_t=h_t$ 对所有周期位置成立"（$h$ 是线性泛函在周期点上的限制）。
> 本文件一律用 $\operatorname{ran}\mathrm{Ev}_P$ 表述；凡写 $h\in V$ 均为该定义的缩写。

---

## 2. 定理 1（可实现性判据，充要）

> **定理 1.** 在 (S1)–(S5) 下，下列命题等价：
> 1. $h\in\operatorname{ran}\mathrm{Ev}_P$（"$h\in V$"）；
> 2. $Z^\top h=0$ 对 $N_P$ 的任一基 $Z=(z^{(1)},\dots,z^{(m)})$ 成立（$Z$ 为 $P\times m$，
>    $m=P-r_P$；$Z^\top h\in\mathbb R^{m\times d}$）；
> 3. 对每个 $z\in\mathbb R^P$ 满足 $\sum_t z_t\varphi_t=0$，都有 $\sum_t z_t h_t=0\in\mathbb R^d$；
> 4. 对每个 $z\in N_P$，$\sum_t z_t\,\kappa_t\,y_t=0$；
> 5. 对任意常数 $\bar\kappa$（等价地，对某个 $\bar\kappa$），每个 $z\in N_P$ 都满足
>    $\sum_t z_t(\kappa_t-\bar\kappa)y_t=0$。
>
> 若再记 $B$ 为 $W_g|_{V_P}$ 在基 $\varphi_t$ 下的 $d\times n$ 矩阵（$y_t=B\varphi_t$），
> 并令 $Q_\kappa:=Z^\top D_\kappa\Phi_P\in\mathbb R^{m\times n}$，$D_\kappa=\operatorname{diag}(\kappa_t)$，则
> $$
> \boxed{\ h\in\operatorname{ran}\mathrm{Ev}_P\iff Q_\kappa B^\top=0\ }
> $$
> （右端是一个 $m\times d$ 的矩阵方程，$m=P-r_P$）。

**证明**见 `proof.md` §1。核心只有一句：$\operatorname{ran}\mathrm{Ev}_P=(\operatorname{col}\Phi_P)^d
=(N_P^\perp)^d$，而 $h_t=\kappa_tW_g\varphi_t$。

**为什么 4 ⇔ 5 有内容.** 因 $y_t=W_g\varphi_t$，对 $z\in N_P$ 恒有
$\sum_t z_ty_t=W_g\sum_t z_t\varphi_t=0$。故判据只依赖于 $\kappa_t$ 的**偏差**
$\kappa_t-\bar\kappa$：任何常数平移不改变可实现性。

### 推论 1.1（$\kappa$ 为常数 $\Rightarrow$ 恒可实现）

若 $\kappa_t\equiv\kappa$ 于一个周期上，则对任意 $y_t=W_g\varphi_t$ 有 $h\in\operatorname{ran}\mathrm{Ev}_P$，
事实上 $W=\kappa W_g$ 即可。于是 raw CKD 的周期残差 $r\equiv0$。

*证明.* $z\in N_P\Rightarrow\sum z_t\kappa_ty_t=\kappa\,W_g\sum z_t\varphi_t=0$。$\square$

### 推论 1.2（满秩 $\Rightarrow$ 恒可实现；严格正定核的后果）

若 $\varphi_1,\dots,\varphi_P$ 线性无关（$N_P=\{0\}$，$r_P=P$），则对**任意** $h\in\mathbb R^{P\times d}$
都有 $h\in\operatorname{ran}\mathrm{Ev}_P$，故 raw CKD 的 $r\equiv0$。特别地，若 $K$ 严格正定且
$p_1,\dots,p_P$ 两两相异，则 Gram 阵 $G\succ0$，故 $\varphi_t$ 线性无关，于是 $r\equiv0$。

*证明.* $G\succ0$：若 $\sum c_t\varphi_t=0$，则 $0=\langle\varphi_s,\sum c_t\varphi_t\rangle=(Gc)_s$
对一切 $s$，故 $c=0$。满秩时 $\operatorname{col}\Phi_P=\mathbb R^P$，$\mathrm{Ev}_P$ 满射。$\square$

> **推论 1.2 的直接后果（对原稿 C1 的硬限制）.** 原稿的理论核是
> $K(p,q)=e^{p^\top Gq}$，它在相异点上严格正定。故在**任何**有限周期（点两两相异）上，
> raw CKD 的缩放目标 $h_t=\kappa_ty_t$ **总是**线性可实现，周期残差**恒为零**——即使
> $\kappa_t=e^{p_t^\top Gp_t}$ 变化极大。原稿的 $9/7$（齐次线性核）与 $\pm4/5$（仿射核）
> 是**低秩特征**下的失配：$P=3>2=\operatorname{rank}\Phi_P$ 与 $P=6>3=\operatorname{rank}\Phi_P$。

### 推论 1.3（失败的必要条件：秩亏）

若 $h\notin\operatorname{ran}\mathrm{Ev}_P$，则 $N_P\ne\{0\}$，即 $r_P<P$：周期特征线性相关。
对 AR(2) 的线性特征 $\varphi_t=p_t=(x_t,x_{t-1})\in\mathbb R^{2d}$，必须 $P>2d$。
因此"$\kappa$ 非常数"既不是充分条件（推论 1.1 的反面：例 A′），也不是必要条件
（例 A：$\kappa$ 非常数且失败，但原因是 $P>2d$）。

---

## 3. 定理 2（周期稳态与精确残差）

记 $D=\operatorname{diag}(\kappa_1,\dots,\kappa_P)$，$L$ 为严格下三角阵
$$
L_{ts}=\langle\varphi_s,\varphi_t\rangle=G_{st}\quad(s<t),\qquad L_{ts}=0\quad(s\ge t).
\tag{3.2}
$$
$M:=D+L$（下三角，对角 $\kappa_t>0$，故可逆）。$P_t:=I-\nu_t\nu_t^*$。

> **定理 2.** 设 (P) 成立、$\kappa_t>0$，且 $A:=P_1P_2\cdots P_P$ 在 $V_P$ 上严格压缩
> （$V_P$ 有限维时自动成立；见引理 2.1）。则
> 1. 周期映射 $T(W)=WA+C$ 在"模 $V_P^\perp$"意义下有唯一不动点 $W_*$；从任意 $W_0$ 出发，
>    $W_{kP}\to W_*+W_0|_{V_P^\perp}$，$V_P$ 分量以速率 $\rho^k=\|A|_{V_P}\|^k$ 几何收敛。
> 2. 稳态残差 $r=(r_1,\dots,r_P)$（逐输出列）满足
>    $$
>    r\in N_P^d,\qquad (D+L)\,r=h-u,\quad u\in(\operatorname{col}\Phi_P)^d=\operatorname{ran}\mathrm{Ev}_P .
>    \tag{3.3}
>    $$
> 3. 取 $Z$ 为 $N_P$ 的**正交**基（$P\times m$），$M_N:=Z^\top(D+L)Z$（$m\times m$，可逆），则
>    $$
>    \boxed{\ r=Z\,M_N^{-1}Z^\top h\ }\qquad
>    \|r\|_F^2=\|M_N^{-1}Z^\top h\|_F^2,\qquad
>    \frac1P\sum_{t=1}^P\|r_t\|^2=\frac{\|r\|_F^2}{P},
>    \tag{3.4}
>    $$
>    以及 $\dfrac1P\sum_t\|r_t\|^2/\kappa_t=\dfrac1P\operatorname{tr}(r^\top D^{-1}r)$。
> 4. $r=0\iff h\in\operatorname{ran}\mathrm{Ev}_P$（与定理 1 一致，且独立于 $W_0$）。
> 5. $r$ 与初始 $W_0$ 无关（也与 $W_0$ 的 $V_P^\perp$ 分量无关）。

**证明**见 `proof.md` §2（引理 2.1 的等式情形按 T1REV C-01 修正）。
式 (3.3) 是 raw CKD 的稳态线性关系——注意它**不是**预算恒等式
$\Delta=\|W_g\|^2-\sum\|r_t\|^2/\kappa_t$（后者对 raw 不成立，见 §6）。

### 引理 2.1（一个周期是严格压缩；修正版）

$A=P_1\cdots P_P$ 满足 $A=I$ 于 $V_P^\perp$，$\rho:=\|A|_{V_P}\|<1$。

*证明.*（修正 T1-B L-4 的错误步骤）设 $v\in V_P$，$\|v\|=1$，$\|Av\|=1$。令 $z_0=v$，
$z_k=P_kz_{k-1}$。每步是压缩，故 $\|z_P\|\le\cdots\le\|z_0\|=1$ 且全部取等。
等号 $\|P_kz_{k-1}\|=\|z_{k-1}\|$ 等价于 $z_{k-1}\perp\nu_k$（因
$\|P_kz\|^2=\|z\|^2-|\langle z,\nu_k\rangle|^2$）；这正是修正后的等式情形
（T1-B 原文误写 $\ker(I-P_1)=\operatorname{span}\{\nu_1\}$，实为 $\nu_1^\perp$）。
于是 $z_0=v\perp\nu_1$，$z_1=P_1v=v$；归纳得 $z_k=v$ 且 $v\perp\nu_k$ 对一切 $k$。
因 $v\in V_P=\operatorname{span}\{\nu_k\}$，故 $v=0$，矛盾。这与 Haller–Szwarc 2005 p.124
的经典论证同构。$\square$

### 引理 2.2（$M_N$ 可逆）

$M_N=Z^\top(D+L)Z$ 可逆。

*证明.* 反设 $M_N\rho=0$，$0\ne\rho\in\mathbb R^m$，$r=Z\rho\ne0$。则
$z^\top(D+L)r=0$ 对一切 $z\in N_P$，即 $u:=-(D+L)r\perp N_P$，故 $u\in\operatorname{col}\Phi_P^d$，
存在 $W_0$ 使 $W_0\varphi_t=u_t$。于是 $r,W_0$ 满足 $h=0$ 的稳态方程 (3.3)，且
$\sum_tr_t\varphi_t=\Phi_P^\top r=0$（因 $r\in N_P$）。故 $W_0$ 是零目标周期映射
$W\mapsto WA$ 的不动点，$W_0A=W_0$；由引理 2.1，$W_0$ 的行落在 $V_P^\perp$，故
$u_t=W_0\varphi_t=0$，于是 $(D+L)r=0$，而 $D+L$ 可逆，$r=0$，矛盾。$\square$

---

## 4. 定理 3（非消失残差的实例级双边界）

记 $\operatorname{dist}_F(h,\operatorname{ran}\mathrm{Ev}_P):=\|P_{N}^\top h\|_F$
（$P_N$ 为到 $N_P^d$ 的正交投影；等于 $h$ 到 $\operatorname{ran}\mathrm{Ev}_P$ 的 Frobenius 距离）。
$\sigma_{\min},\sigma_{\max}$ 为 $M_N$ 的最小/最大奇异值。

> **定理 3.** 在定理 2 的假设下，
> $$
> \frac{\operatorname{dist}_F(h,\operatorname{ran}\mathrm{Ev}_P)}{\sigma_{\max}(M_N)}
> \ \le\ \|r\|_F\ \le\
> \frac{\operatorname{dist}_F(h,\operatorname{ran}\mathrm{Ev}_P)}{\sigma_{\min}(M_N)} .
> \tag{4.1}
> $$
> 从而
> $$
> \max_{1\le t\le P}\|r_t\|_2\ \ge\ \frac{\|r\|_F}{\sqrt P}\ \ge\
> \frac{\operatorname{dist}_F(h,\operatorname{ran}\mathrm{Ev}_P)}{\sqrt P\,\sigma_{\max}(M_N)}
> \ >0\quad\Longleftrightarrow\quad h\notin\operatorname{ran}\mathrm{Ev}_P .
> \tag{4.2}
> $$
> 常数只依赖周期 Gram 阵 $G$（即 $\Phi_P$），不依赖 $W_g$ 的其它信息。

*证明.* 由 (3.4)，$r=ZM_N^{-1}Z^\top h$，$Z$ 正交列，$\|Zx\|_F=\|x\|_F$；
$\operatorname{dist}_F=\|Z^\top h\|_F$。再用奇异值不等式。$\square$

**数值验证.** `checks.py` CK-07：
$9/7$ 线性核 $2.2269\le2.2269\le2.2269$；$\pm4/5$ 仿射核 $1.3189\le1.9596\le1.9596$
（上界取到）。CK-01 在 300 个精确有理实例上验证 $h\in\operatorname{ran}\mathrm{Ev}_P\iff r=0$（即 (4.2) 右端的 "$\Leftrightarrow$"）。

---

## 5. 定理 3′（$\kappa$ 变异度：上界与**修正后的**下界）

**(i) 上界（对 $\kappa$ 变异度线性）.** 对任意常数 $\bar\kappa$，
$$
\operatorname{dist}_F(h,\operatorname{ran}\mathrm{Ev}_P)
\ \le\ \|\kappa-\bar\kappa\|_\infty\,\|\Phi_P\|_2\,\|B\|_F
\ \le\ \|\kappa-\bar\kappa\|_\infty\sqrt{\textstyle\sum_t\kappa_t}\,\|B\|_F ,
\tag{5.1}
$$
故 $\|r\|_F\le\|\kappa-\bar\kappa\|_\infty\sqrt{\sum_t\kappa_t}\,\|B\|_F/\sigma_{\min}(M_N)$。
于是 $\kappa\to$ 常数时残差 $\to0$，与推论 1.1 一致。

*证明.* $Z^\top h=Z^\top D_\kappa\Phi_PB^\top=Q_\kappa B^\top$，且 $Q_\kappa=Z^\top(D_\kappa-\bar\kappa I)\Phi_P$
（用 $Z^\top\Phi_P=0$）；取算子范数并用 $\|Z\|_2=1$、$\|\Phi_P\|_2^2=\lambda_{\max}(G)\le\operatorname{tr}G$。$\square$

**(ii) 修正后的下界（依赖 $B$ 的方向）.** 令 $\sigma_{\min}^+(Q_\kappa)$ 为 $Q_\kappa$ 的最小**非零**奇异值，
$$
\delta_B:=\frac{\|P_{\operatorname{row}(Q_\kappa)}B^\top\|_F}{\|B^\top\|_F}\in[0,1].
$$
则
$$
\operatorname{dist}_F\ \ge\ \sigma_{\min}^+(Q_\kappa)\,\delta_B\,\|B\|_F,
\qquad
\|r\|_F\ \ge\ \frac{\sigma_{\min}^+(Q_\kappa)\,\delta_B\,\|B\|_F}{\sigma_{\max}(M_N)} .
\tag{5.2}
$$
$\delta_B=0\iff B\in\ker Q_\kappa$，此时确实 $r=0$。

**(iii) 被推翻的候选（T2 §4(3)）.** T2 提出
$$
\frac1P\sum_t\frac{\|r_t\|^2}{\kappa_t}\ \ge\ c(\kappa)\,\|B\|_{\mathrm{op}}^2,
\qquad c(\kappa)>0\ \text{只依赖}\ \max\kappa/\min\kappa\ \text{与 Gram 条件数}.
\tag{5.3}
$$
**这条作为"正下界"是假的**，反例见 §8 例 A′（仿射核 $9/7$：$P=3$，$\kappa=(6,14,11)$ 非常数，
$B=(0,1,-1)\ne0$，$\operatorname{rank}\Phi_P=3$，$r\equiv0$）。此时 (5.3) 的左端为 $0$、右端为
$c(\kappa)\cdot2>0$，对任何 $c>0$ 都矛盾。量词被推翻的确切位置见 `STOP.md`。
正确的替代是 (5.2)：下界依赖 $B$ 在 $\operatorname{row}(Q_\kappa)$ 上的投影，而不是 $\|B\|$ 本身。

---

## 6. 与 Kaczmarz/加权最小二乘的关系（诚实定位）

raw CKD 的**参数递推**可写成
$$
W_t=W_{t-1}\Bigl(I-\frac{\varphi_t\varphi_t^*}{\kappa_t}\Bigr)+y_t\varphi_t^*
=W_{t-1}-\frac{(W_{t-1}\varphi_t-h_t)\varphi_t^*}{\kappa_t},
$$
即它正是对**线性组 $W\varphi_t=h_t$**（可能不相容）做步长 $1/\kappa_t$ 的 Kaczmarz，每一步是到
仿射超平面 $\{W:W\varphi_t=h_t\}$ 的**正交投影**。因此：
- 定理 1 的"$h\in\operatorname{ran}\mathrm{Ev}_P$"就是该线性组的**相容性判据**（经典线性代数）；
- 定理 2 的稳态残差是**周期循环投影**在不相容情况下的极限（角度加权的"广义残差"），
  $D+L$ 中的 $L$ 就是访问顺序带来的角度耦合；
- 但**预测残差** $r_t=y_t-W_{t-1}\varphi_t/\kappa_t=(h_t-W_{t-1}\varphi_t)/\kappa_t$ 不是标准
  Kaczmarz 残差（后者是 $h_t-W_{t-1}\varphi_t=\kappa_tr_t$，差一个 $\kappa_t$ 因子），
  且 raw 的误差递推 $E_t=W_g-W_t$ **不是** $E_{t-1}P_t$（T2 §2.1④ 与 T1REV §4 已指出）。
  故本文件的结论**不是**把对象换成加权最小二乘；相反，§6 说明它在参数层与 Kaczmarz 同构，
  这构成 novelty 的限制（见 `limitations.md` §3）。

---

## 7. 定理 4（不存在与实例/周期无关的一致下界）

> **定理 4.** 不存在常数 $c>0$，使得对一切满足 $h\notin\operatorname{ran}\mathrm{Ev}_P$ 的实例都有
> $$
> \sup_{t}\|r_t\|\ \ge\ c\,\|h\|_\infty .
> \tag{7.1}
> $$
> 从而也没有 $c\|B\|$ 型、或"只依赖 $P$"的一致下界。

*证明（显式有理族）.* 取 $P=3$，$b\in\mathbb Q$，$0<b<1$，
$$
\varphi_1=(1,0),\quad \varphi_2=(-1/2,b),\quad \varphi_3=(-1/2,-b)=-\varphi_1-\varphi_2,
\quad B=(1,0),
$$
$y_t=B\varphi_t=(1,-1/2,-1/2)$，$d=1$。则 $\kappa=(1,\tfrac14+b^2,\tfrac14+b^2)$，
$N_P=\operatorname{span}\{(1,1,1)\}$，$r_P=2$，且
$$
z^\top h=\sum_t\kappa_ty_t=1-\Bigl(\tfrac14+b^2\Bigr)=\tfrac34-b^2,
\qquad
z^\top(D+L)z=\tfrac34+b^2,
$$
故（$z=(1,1,1)$，$\|z\|^2=3$）
$$
r_t=\frac{\tfrac34-b^2}{\tfrac34+b^2}\quad(t=1,2,3),
\qquad
\|h\|_\infty=\max_t\kappa_t|y_t|=1 .
$$
令 $b^2\to3/4$（$b^2\ne3/4$；如 $b=13/15,\,97/112,\,1351/1560$），则 $\sup_t|r_t|\to0$ 而 $\|h\|_\infty\equiv1$。
故任何 $c>0$ 都被最终违反。$\square$

**数值验证.** `counterexamples.py` CE-06：
$b=13/15$ 时 $r=-1/1351$；$b=97/112$ 时 $r=-1/18817$；$b=1351/1560$ 时 $r=-1/3650401$，
全部为精确有理数，且与闭式 $\frac{3/4-b^2}{3/4+b^2}$ 逐位一致。

**解读.** "非消失"是**逐实例**的性质，其量级恰由
$\operatorname{dist}_F(h,\operatorname{ran}\mathrm{Ev}_P)$ 决定（定理 3），
不能被 $\|h\|$、$\|B\|$、$\kappa$ 的相对幅度或周期长度一致控制。

---

## 8. 两个例子在同一仿射核下的检验（任务第 4 项）

统一取**仿射核** $K(p,q)=1+p^\top q$，特征 $\varphi(p)=(1,p)\in\mathbb R^3$，
raw CKD (3.1)。两个轨道都满足 $y_t=B\varphi_t$（$d=1$），故属于 (S2)。
（下表用 $T$ 记周期，$T=P$。）

### 例 A′：$9/7$ 轨道（$x_{t+1}=-x_t-x_{t-1}$，$(x_0,x_1)=(1,2)$，周期 $T=3$）

| 量 | 值 |
|---|---|
| $p_t$ | $(2,1),\ (-3,2),\ (1,-3)$ |
| $\kappa_t=1+\|p_t\|^2$ | $6,\ 14,\ 11$ |
| $y_t=x_{t+1}$ | $-3,\ 1,\ 2$ |
| $h_t=\kappa_ty_t$ | $-18,\ 14,\ 22$ |
| $V=\operatorname{span}\{\varphi_t\}$ | $\mathbb R^3$（$\operatorname{rank}\Phi_P=3$） |
| $N_P$ | $\{0\}$ |
| $r_t$ | $(0,0,0)$ |
| 稳态算子 $W_*$ | $(6,-8,-8)$；而 $W_g=(0,1,-1)$ |
| 结论 | $h\in\operatorname{ran}\mathrm{Ev}_P$，失配**消失** |

> 这正是 T2 §4(3) 的反例：$\kappa$ 非常数、$B\ne0$，残差却严格为 $0$。
> 并且 $W_*\ne W_g$：预测在周期点上完全正确（$r=0$），但**学到的算子不是真算子**——
> C3 的"预测一致 $\ne$ 算子恢复"在同一个对象上重现（见 §10）。

### 例 B：$\pm4/5$ 轨道（$x_{t+1}=x_t-x_{t-1}$，$(x_0,x_1)=(2,1)$，周期 $T=6$）

| 量 | 值 |
|---|---|
| $p_t$ | $(1,2),(-1,1),(-2,-1),(-1,-2),(1,-1),(2,1)$ |
| $\kappa_t=1+\|p_t\|^2$ | $6,3,6,6,3,6$ |
| $y_t=x_{t+1}$ | $-1,-2,-1,1,2,1$ |
| $h_t=\kappa_ty_t$ | $-6,-6,-6,6,6,6$ |
| $V$ | $\mathbb R^3$（$\operatorname{rank}\Phi_P=3<6$） |
| $N_P$ | $\dim=3$ |
| $r_t$ | $-\tfrac45,+\tfrac45,-\tfrac45,+\tfrac45,-\tfrac45,+\tfrac45$ |
| $\operatorname{dist}_F$ | $2\sqrt6\approx4.8990$ |
| $\|r\|_F$ | $4\sqrt6/5\approx1.9596$ |
| 稳态算子 $W_*$ | $(2/5,\ 64/15,\ -44/15)$；$W_g=(0,1,-1)$ |
| 结论 | $h\notin\operatorname{ran}\mathrm{Ev}_P$，失配**存在**且精确交替 |

### 对照：两个原稿核（不是同一核，仅作溯源）

| 例 | 核 | $T$ | $\kappa_t$ | $\operatorname{rank}\Phi$ | $r_t$ |
|---|---|---|---|---|---|
| A $9/7$ | 齐次线性 $p^\top q$ | 3 | $5,13,10$ | 2 | $9/7,9/7,9/7$ |
| A′ $9/7$ | 仿射 $1+p^\top q$ | 3 | $6,14,11$ | 3 | $0,0,0$ |
| B $\pm4/5$ | 仿射 $1+p^\top q$ | 6 | $6,3,6,6,3,6$ | 3 | $(-4/5,+4/5)$ 交替 |
| B′ $\pm4/5$ | 齐次线性 $p^\top q$ | 6 | $5,2,5,5,2,5$ | 2 | $(-1,+1)$ 交替 |

**读法.** A 与 A′ 只差一个截距项，$\kappa$ 从 $(5,13,10)$ 变为 $(6,14,11)$，残差从 $9/7$ 变为 $0$。
所以 $9/7$ 不是"$\kappa$ 变化"的普遍后果，而是"齐次线性特征在 $P=3$ 个点上秩只有 2"的后果。
B 在仿射核下仍失败，因为 $P=6>3=\operatorname{rank}\Phi_P$——秩亏仍在。

---

## 9. 秩、周期顺序、步长/对角、稳态唯一性

1. **矩阵秩.** $\operatorname{rank}\Phi_P=\dim V_P=$ 周期上相异特征张成的维数（一般小于 $P$）；
   $\dim N_P=P-\operatorname{rank}\Phi_P$。$h$ 可实现 $\iff$ $h$ 在 $\operatorname{col}\Phi_P$ 的各列中；
   失败**必须** $\operatorname{rank}\Phi_P<P$（推论 1.3）。重复点/零点先合并
   （CK-06：直线上 8 个位置秩为 1）。
2. **周期顺序.** $N_P$、$\operatorname{rank}\Phi_P$ 与可实现性**与顺序无关**；但残差 $r$ 与
   $M_N$ 的奇异值通过严格下三角 $L$ 依赖访问顺序。循环平移起始相位 $s$ 步后，
   $r$ 的**多重集不变**（CK-08 在 $\pm4/5$ 的全部 5 个平移上验证），$\|r\|$ 不变。
3. **步长/对角.** 对常数步长 $\eta\in(0,2)$，更新
   $W_t=W_{t-1}+\eta r_t\varphi_t^*$ 是对 $\{W:W\varphi_t=h_t\}$ 的**松弛**投影
   （$\eta=1$ 时才正交）；乘积因子 $I-\eta\nu_t\nu_t^*$ 仍是压缩，且
   $\|(I-\eta\nu\nu^*)z\|=\|z\|\iff z\perp\nu$（$0<\eta<2$），故引理 2.1 的论证原样成立，
   定理 1/2(4) 的"零/非零"判据不变（CK-10：$\eta=1/2,3/4,3/2$ 均在两个例子上保持）。
   精确残差改由 $(D+L_\eta)r=h-u$ 给出，其中
   $$
   D=\operatorname{diag}(\kappa_t),\qquad (L_\eta)_{ts}=G_{st}\,\eta_s\ (s<t),
   \qquad r\in N_\eta:=\{r:\textstyle\sum_t\eta_tr_t\varphi_t=0\},
   $$
   且 $r=Z_\eta(Z_\eta^\top(D+L_\eta)Z_\eta)^{-1}Z_\eta^\top h$。**数值**因此依赖 $\eta$
   （本文件定理 2 固定 $\eta=1$，即原稿的 raw 规则）；该 $\eta$-闭式已在
   $\eta=1/2,3/4,3/2$ 上与周期映射的精确不动点逐位核对（CK-02）。
4. **稳态唯一性.** 周期映射在 $V_P$ 上严格压缩（引理 2.1），故稳态**唯一**（模 $V_P^\perp$，
   而 $V_P^\perp$ 分量永不被读出）。$r$ 与 $W_0$ 无关（CK-09：从 $W_0=(7,-3,5)$ 出发，
   120 步后与 $W_0=0$ 的 $r$ 差 $5.6\times10^{-14}$）。
5. **非最小周期.** 结论对任意周期 $P$（不要求最小）成立；若只"最终周期"，则 $V$ 换成尾部
   张成，判据针对尾部（见定理 5）。

---

## 10. 与 C1 / C3 的关系（诚实评估）

- **对 C1.** 判据把"目标失配"从例子升级为一个**可证伪的充要条件**：失配 $\iff$
  $Q_\kappa B^\top\ne0$。但两个限制必须写进正文：
  (a) 在本文指数核上，有限周期（相异点）**恒可实现**（$r\equiv0$），故 C1 的现象在理论核上
  **不出现**；它只在线性/仿射等低秩核上出现。
  (b) 参数递推本身是行重标度的 Kaczmarz（§6），定理 1 的判据是经典相容性判据。
  因此本文件不支持把 C1 写成"lifted CKD 的一般目标失配定理"；它支持的是
  "**低秩特征下**的失配判据 + 精确残差公式 + 边界"。
- **对原稿 Fig. 2 的两种修复.** 推论 1.1 给出统一解释：
  (i) **source 归一化**把目标改回 $y_t$，而 $y_t=W_g\varphi_t$ 恒可实现，故 $r\to0$（平凡）；
  (ii) **$G_{1/2}$ 度量**沿 $9/7$ 轨道（$A_1=A_2=-1,\tau=1/2$）使
  $\kappa_t=p_t^\top G_{1/2}p_t\equiv7$ 为**常数**，由推论 1.1，$h=7y$ 恒可实现，故 $r\to0$。
  即"两种修复"都归约为"使 raw 的缩放目标可实现"；CK-14 用精确有理数核对了
  $\kappa_t\equiv7$ 与插值算子 $W=(-7,-7)$。
- **对 C3.** 例 A′ 在**同一个对象**上给出干净的"预测一致但算子不恢复"：
  $r\equiv0$ 而 $W_*=(6,-8,-8)\ne W_g=(0,1,-1)$。这与 T1-B 的 $\Delta$ 判据互补
  （那里是 $r_t\to0$ 而 $\Delta>0$；这里是有限周期上 $r\equiv0$ 而 $W_*\ne W_g$）。
- **对 T2 的 1+1 收缩.** 本文件不增加独立定理数：定理 1/2 的核心是经典线性代数与循环投影；
  真正的新增内容是 (i) 在 CKD 对象上的精确定位，(ii) 定理 4 的"不存在一致下界"，
  (iii) 定理 3′ 对 T2 §4(3) 的**否定**。按 T2 的标签体系，C1 至多升为
  `conditional_extension`（依赖低秩特征），不构成 `potential_increment` 的独立定理。

---

## 11. 文件与复跑

| 文件 | 内容 |
|---|---|
| `statement.md` | 本文件：定义、定理陈述、例子表、边界 |
| `proof.md` | 全部证明（引理 2.1/2.2、定理 1–5） |
| `STOP.md` | 被推翻的 T2 §4(3) 及其精确量词与反例（该分支停止） |
| `counterexamples.py` / `.log` / `.json` | CE-01…CE-07，全部精确有理数 |
| `checks.py` / `checks.log` | CK-01…CK-14，14/14 PASS |
| `results.json` | 由 `checks.py` 生成的机器可读结果（含逐例 $T,\kappa,y,h,V,r$） |
| `limitations.md` | 证明/数值/未证的界线与不可推广处 |
| `signoff_questions.md` | 需数学合作者裁定的问题 |

复跑：`python -I counterexamples.py && python -I checks.py`（仅依赖标准库与 numpy；
不需要网络）。
