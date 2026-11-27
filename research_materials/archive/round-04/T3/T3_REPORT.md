# T3 报告 — 有限周期 CKD 的目标失配：判据、残差公式与边界

**日期** 2026-11-25 · Round 04 · P1 · 私有未投稿材料。
本文件是 `statement.md` + `proof.md` + `STOP.md` 的合并可读版（同一批定理，逐字一致）；
完整文件与可复跑脚本同目录。遵守 T1REV 的 C-01（等式情形）、C-03（不用 T1C-6 对齐）、
C-04（用更新前残差）；未改 `inputs/`、原稿，未访问 GitHub/Notion。

## 0. 裁决

| 编号 | 主张 | 裁决 |
|---|---|---|
| T3-1 | 有限周期上 $h\in\operatorname{ran}\mathrm{Ev}_P$ 的充要条件 | proved_independent |
| T3-2 | 周期稳态残差的精确闭式（不假定预算恒等式） | proved_independent |
| T3-3 | 非消失残差的实例级双边界与正下界 | proved_independent |
| T3-4 | T2 §4(3) 的 $c(\kappa)\|B\|^2$ 正下界 | **refuted（显式反例，见 §8、STOP.md）** |
| T3-5 | 不存在与实例/周期无关的一致下界 | proved_independent |
| T3-6 | 有限周期 vs 一般/稠密轨道的边界 | proved_independent（含严格反例） |
| T3-7 | $\kappa$ 在周期上为常数 $\Rightarrow$ 恒可实现、$r\equiv0$ | proved_independent |
| T3-8 | "$\kappa$ 非常数 $\Rightarrow$ 残差 $>0$" | **refuted** |

**一句话**：失配不是 $\kappa$ 变异度的函数，而是"$\kappa$ 加权矩在特征左零空间上的投影"；
失败的**必要**条件是周期特征秩亏（$\operatorname{rank}\Phi_P<P$）。故在本文指数核
$K(p,q)=e^{p^\top Gq}$ 上（相异点，$\operatorname{rank}\Phi_P=P$）有限周期**永不**失配；
原稿 $9/7$ 与 $\pm4/5$ 是低秩线性/仿射核（$P=3>2$、$P=6>3$）的现象，不是 $\kappa$ 变化的普遍后果。

## 1. 设定

$\mathcal H$ 实 Hilbert；$\varphi_t=\varphi(p_t)$，$\kappa_t=\langle\varphi_t,\varphi_t\rangle>0$，
$\nu_t=\varphi_t/\sqrt{\kappa_t}$；线性可实现目标 $y_t=W_g\varphi_t$；
raw CKD（原稿 `lem:target`，$c_t=1$）：
$$
r_t=y_t-\frac{W_{t-1}\varphi_t}{\kappa_t},\qquad W_t=W_{t-1}+r_t\varphi_t^*,\qquad W_0=0,
\qquad h_t:=\kappa_ty_t .
\tag{1.1}
$$
**有限周期 (P)**：$p_{t+P}=p_t\ \forall t\ge1$（从头周期，不要求最小）。
$V_P=\operatorname{span}\{\varphi_1,\dots,\varphi_P\}$，$r_P=\dim V_P=\operatorname{rank}\Phi_P$，
$\Phi_P$ 为 $P\times n$ 特征矩阵，$G=\Phi_P\Phi_P^\top$，$G_{tt}=\kappa_t$。
$$
N_P:=\ker\Phi_P^\top=\{z\in\mathbb R^P:\textstyle\sum_tz_t\varphi_t=0\}\ \text{（左零空间）},
\qquad \operatorname{col}\Phi_P=N_P^\perp .
$$
**评价算子** $\mathrm{Ev}_P:W\mapsto(W\varphi_1,\dots,W\varphi_P)\in\mathbb R^{P\times d}$。

> **"$h\in V$" 的读法**：$h\in\mathbb R^{P\times d}$ 与 $V_P\subset\mathcal H$ 类型不符。本报告一律取
> $$
> h\in V\ \stackrel{\rm def}{=}\ h\in\operatorname{ran}\mathrm{Ev}_P
> $$
> 即存在线性 $W$ 使 $W\varphi_t=h_t$ 对所有周期位置成立。这是唯一与问题实质相符的良定读法。

## 2. 定理 1（可实现性判据）

**定理 1.** $h\in\operatorname{ran}\mathrm{Ev}_P$ $\iff$ 对每个 $z\in\mathbb R^P$ 满足 $\sum_tz_t\varphi_t=0$
都有 $\sum_tz_t\kappa_ty_t=0$ $\iff$ $Q_\kappa B^\top=0$，其中
$Q_\kappa=Z^\top D_\kappa\Phi_P\in\mathbb R^{m\times n}$（$Z$ 为 $N_P$ 的基，$m=P-r_P$，
$D_\kappa=\operatorname{diag}(\kappa_t)$，$B$ 为 $W_g|_{V_P}$ 的 $d\times n$ 矩阵）。

*证明.* $\mathrm{Ev}_P(W)=\Phi_PW^\top$，故 $\operatorname{ran}\mathrm{Ev}_P=(\operatorname{col}\Phi_P)^d=(N_P^\perp)^d$；
$h$ 的每一列属于 $N_P^\perp$ $\iff$ $Z^\top h=0$。代入 $h_t=\kappa_ty_t$，
$(Z^\top h)_{bt}=\sum_iZ_{i,b}\kappa_i\sum_jB_{t,j}\varphi_{i,j}=(Q_\kappa B^\top)_{bt}$。$\square$

**推论 1.1**（$\kappa$ 常数）：$Q_\kappa=\kappa Z^\top\Phi_P=0$，故恒可实现、$r\equiv0$（$W=\kappa W_g$）。
**推论 1.2**（满秩）：$G\succ0\Rightarrow\varphi_t$ 线性无关 $\Rightarrow N_P=\{0\}\Rightarrow$
对**任意** $h$ 有 $h\in\operatorname{ran}\mathrm{Ev}_P$。严格正定核 + 相异点即属此列；
特别地本文指数核在任何有限周期上都有 $r\equiv0$。
**推论 1.3**（失败的必要条件）：$h\notin\operatorname{ran}\mathrm{Ev}_P\Rightarrow\operatorname{rank}\Phi_P<P$；
对 AR(2) 线性特征 $\varphi_t=p_t\in\mathbb R^{2d}$ 必须 $P>2d$。
注意因 $\sum_tz_ty_t=W_g\sum_tz_t\varphi_t=0$，判据只依赖 $\kappa_t$ 的**偏差** $\kappa_t-\bar\kappa$。

## 3. 定理 2（周期稳态与精确残差）

记 $D=\operatorname{diag}(\kappa_t)$，$L_{ts}=G_{st}\ (s<t)$、$L_{ts}=0\ (s\ge t)$，
$P_t=I-\nu_t\nu_t^*$，$A=P_1\cdots P_P$。

**引理 2.1（C-01 修正版）** $A=I$ 于 $V_P^\perp$、$A(V_P)\subseteq V_P$、$\rho=\|A|_{V_P}\|<1$。
*证明.* $\|P_kz\|^2=\|z\|^2-|\langle z,\nu_k\rangle|^2$，等号 $\iff z\perp\nu_k$
（**不是** $z\parallel\nu_k$；$\ker(I-P_k)=\nu_k^\perp$，T1-B L-4 原文写反）。
设 $\|v\|=1,v\in V_P,\|Av\|=1$。令 $z_0=v,z_k=P_kz_{k-1}$；压缩链全取等，故
$z_k=v$ 且 $v\perp\nu_k\ \forall k$；$v\in\operatorname{span}\{\nu_k\}$ 迫使 $v=0$，矛盾。$\square$

**引理 2.2** $M_N:=Z^\top(D+L)Z$ 可逆。*证明.* 若 $M_N\rho=0$，$r=Z\rho\ne0$，则
$(D+L)r\perp N_P$，故 $u=-(D+L)r\in(\operatorname{col}\Phi_P)^d$，取 $W_0$ 使 $W_0\varphi_t=u_t$；
$(r,W_0)$ 满足零目标的稳态方程，且 $\sum r_t\varphi_t=0$，故 $W_0$ 是 $W\mapsto WA$ 的不动点；
由引理 2.1 其行属于 $V_P^\perp$，故 $u=0$、$(D+L)r=0$、$r=0$，矛盾。$\square$

**定理 2.** 设 (P)、$\kappa_t>0$。则
(1) 周期映射 $T(W)=WA+C$ 模 $V_P^\perp$ 有唯一不动点 $W_*$，$W_{kP}\to W_*+W_0|_{V_P^\perp}$，速率 $\rho^k$；
(2) 稳态残差满足 $r\in N_P^d$、$(D+L)r=h-u$，$u\in\operatorname{ran}\mathrm{Ev}_P$；
(3) 取 $Z$ 正交，$r=ZM_N^{-1}Z^\top h$，$\|r\|_F^2=\|M_N^{-1}Z^\top h\|_F^2$，
$\frac1P\sum_t\|r_t\|^2/\kappa_t=\frac1P\operatorname{tr}(r^\top D^{-1}r)$；
(4) $r=0\iff h\in\operatorname{ran}\mathrm{Ev}_P$；(5) $r$ 与 $W_0$ 无关。

*证明.* (1) 由 (1.1)，$W_t=W_{t-1}P_t+y_t\varphi_t^*$；迭代一个周期得 (2.2)
$W_P=W_0P_1\cdots P_P+\sum_ty_t\varphi_t^*P_{t+1}\cdots P_P=W_0A+C$。$C$ 的每行是
$(P_P\cdots P_{t+1}\varphi_t)^*\in V_P^*$，$T$ 保持"行属于 $V_P$"的空间并在其上 $\rho$-压缩。
(2) $W_P=W_0\Rightarrow\sum_tr_t\varphi_t^*=0$；又 $W_{t-1}\varphi_t=W_0\varphi_t+\sum_{s<t}G_{st}r_s$，
代入 $\kappa_tr_t=h_t-W_{t-1}\varphi_t$ 得 (2)。
(3) 左乘 $Z^\top$（$Z^\top u=0$），$r=Z\rho$，$M_N\rho=Z^\top h$。
(4) $r=0\iff Z^\top h=0$；反向：插值算子 $W_h$ 满足 $W_h=W_hP_t+y_t\varphi_t^*$，
是 $T$ 的不动点，由唯一性 $W_*=W_h|_{V_P}$，故 $r_t=y_t-h_t/\kappa_t=0$。
(5) $u_t=W_0\varphi_t$ 只看 $W_0|_V$，而 $W_*$ 与初值无关。$\square$

**注（步长）**：常数 $\eta\in(0,2)$ 时因子 $I-\eta\nu\nu^*$ 仍压缩且等号 $\iff z\perp\nu$，
判据不变；精确残差由 $(D+L_\eta)r=h-u$ 给出，$(L_\eta)_{ts}=G_{st}\eta_s$、$r\in N_\eta$。
已在 $\eta=1/2,3/4,3/2$ 与精确不动点逐位核对（CK-02）。

## 4. 定理 3（下界）

令 $\operatorname{dist}_F(h,\operatorname{ran}\mathrm{Ev}_P)=\|P_N^\top h\|_F$，
$\sigma_{\min},\sigma_{\max}$ 为 $M_N$ 的奇异值。则
$$
\frac{\operatorname{dist}_F}{\sigma_{\max}(M_N)}\le\|r\|_F\le\frac{\operatorname{dist}_F}{\sigma_{\min}(M_N)},
\qquad
\max_t\|r_t\|_2\ge\frac{\|r\|_F}{\sqrt P}\ge\frac{\operatorname{dist}_F}{\sqrt P\,\sigma_{\max}(M_N)}>0
\iff h\notin\operatorname{ran}\mathrm{Ev}_P .
$$
*证明.* $r=ZM_N^{-1}Z^\top h$，$Z$ 正交，$\|Zx\|_F=\|x\|_F$，$\operatorname{dist}_F=\|Z^\top h\|_F$；用奇异值不等式。$\square$

**定理 3′（$\kappa$ 变异度）.** (i) 上界：
$\operatorname{dist}_F\le\|\kappa-\bar\kappa\|_\infty\|\Phi_P\|_2\|B\|_F
\le\|\kappa-\bar\kappa\|_\infty\sqrt{\sum_t\kappa_t}\|B\|_F$（因 $Q_\kappa=Z^\top(D-\bar\kappa I)\Phi_P$），
故 $\kappa\to$ 常数时残差 $\to0$。
(ii) 修正下界：令 $\sigma_{\min}^+(Q_\kappa)$ 为最小非零奇异值，
$\delta_B=\|P_{\operatorname{row}(Q_\kappa)}B^\top\|_F/\|B\|_F$，则
$\|r\|_F\ge\sigma_{\min}^+(Q_\kappa)\delta_B\|B\|_F/\sigma_{\max}(M_N)$；$\delta_B=0\iff B\in\ker Q_\kappa$。
(iii) T2 §4(3) 的 $c(\kappa)\|B\|^2$ 正下界为假，见 §8。

## 5. 定理 4（不存在一致下界）

**定理 4.** 不存在 $c>0$ 使一切 $h\notin\operatorname{ran}\mathrm{Ev}_P$ 的实例都满足
$\sup_t\|r_t\|\ge c\|h\|_\infty$（从而也没有 $c\|B\|$ 型或只依赖周期的下界）。

*证明（精确有理族）.* $P=3$，$b\in\mathbb Q\cap(0,1)$，
$\varphi_1=(1,0),\varphi_2=(-1/2,b),\varphi_3=-\varphi_1-\varphi_2$，$B=(1,0)$，
$y=(1,-\tfrac12,-\tfrac12)$。则 $\kappa=(1,\tfrac14+b^2,\tfrac14+b^2)$，
$N_P=\operatorname{span}\{(1,1,1)\}$，$z=(1,1,1)$，
$$
z^\top h=\tfrac34-b^2,\qquad
z^\top(D+L)z=\tfrac12\textstyle\sum_t\kappa_t=\tfrac34+b^2,\qquad
r_t=\frac{\tfrac34-b^2}{\tfrac34+b^2},\qquad \|h\|_\infty=1 .
$$
令 $b^2\to3/4$（$b^2\ne3/4$），则 $\sup_t|r_t|\to0$ 而 $\|h\|_\infty=1$，任何 $c>0$ 被违反。$\square$
（数值：$b=13/15,97/112,1351/1560$ 给出 $r=-1/1351,-1/18817,-1/3650401$。）

## 6. 定理 5（有限周期 vs 一般轨道）

(a) 有限周期：稳态残差是 $P$-周期的，故 $r_t\to0\iff r_t\equiv0\iff h\in\operatorname{ran}\mathrm{Ev}_P$。
(b) 一般轨道：等价失效。取 $\varphi_1=2v,\ \varphi_t=v\ (t\ge2)$，$v=(1,0)$，$y_1=2,y_t=1$，
则 $y_t=W_g\varphi_t$（$W_g=(1,0)$），$h_1=8,h_t=1$；单个 $W$ 需 $Wv=1\Rightarrow W(2v)=2\ne8$，
故 $h\notin\operatorname{ran}\mathrm{Ev}_\infty$；而精确迭代 $r_1=2,r_2=-3,r_t=0\ (t\ge3)$，即 $r_t\to0$。
(c) 数值例：$\varphi_t=(1,1,2^{-t})$，$y=1$，$\kappa_t=2+4^{-t}$；$h_t=2+4^{-t}$ 不可实现
（线性函数不能等于二次 $2+s^2$），而 $|r_t|$ 在 $t=10,20,30,40$ 为
$2.40\cdot10^{-4},2.36\cdot10^{-7},2.30\cdot10^{-10},2.25\cdot10^{-13}$（仅数值）。
(d) 稠密/等分布轨道：$V$ 取闭张成，与有限周期判据不是同一对象；算子恢复用 T1-B 的 $\Delta$ 判据。

## 7. 两个例子在同一仿射核 $K(p,q)=1+p^\top q$ 下（$T$=周期）

**例 A′（$9/7$ 轨道，$x_{t+1}=-x_t-x_{t-1}$，$(x_0,x_1)=(1,2)$，$T=3$）**：
$p_t=(2,1),(-3,2),(1,-3)$；$\kappa_t=(6,14,11)$（非常数）；$y_t=(-3,1,2)$；
$h_t=(-18,14,22)$；$V=\mathbb R^3$，$\operatorname{rank}\Phi_P=3$，$N_P=\{0\}$；
$r_t=(0,0,0)$；稳态算子 $W_*=(6,-8,-8)\ne W_g=(0,1,-1)$。**失配消失**。

**例 B（$\pm4/5$ 轨道，$x_{t+1}=x_t-x_{t-1}$，$(x_0,x_1)=(2,1)$，$T=6$）**：
$p_t=(1,2),(-1,1),(-2,-1),(-1,-2),(1,-1),(2,1)$；$\kappa_t=(6,3,6,6,3,6)$；
$y_t=(-1,-2,-1,1,2,1)$；$h_t=(-6,-6,-6,6,6,6)$；$V=\mathbb R^3$，$\operatorname{rank}\Phi_P=3<6$，
$\dim N_P=3$；$r_t=(-4/5,4/5,-4/5,4/5,-4/5,4/5)$；$\operatorname{dist}_F=2\sqrt6$，$\|r\|_F=4\sqrt6/5$；
$W_*=(2/5,64/15,-44/15)$。**失配存在且精确交替**。

**对照（原稿核）**：A（齐次线性 $p^\top q$，$T=3$，$\kappa=(5,13,10)$，rank 2）$r=9/7$；
B′（齐次线性，$T=6$，$\kappa=(5,2,5,5,2,5)$，rank 2）$r=\mp1$。
A→A′ 只加截距，$\kappa$ 从 $(5,13,10)$ 变 $(6,14,11)$，残差从 $9/7$ 变 $0$：
$9/7$ 是"秩 2"而非"$\kappa$ 变化"的后果；B 在仿射核下仍失败，因 $P=6>3$ 仍秩亏。

**原稿 Fig.2 的两种修复**：source 归一化把目标改回 $y_t$（恒可实现，$r\to0$）；
$G_{1/2}$ 度量沿 $9/7$ 轨道使 $\kappa_t=p_t^\top G_{1/2}p_t\equiv7$（常数），由推论 1.1 亦恒可实现（CK-14 精确核对 $\kappa\equiv7$、插值 $W=(-7,-7)$）。

## 8. 被推翻的候选（T2 §4(3)）与 STOP

**命题 $(P_3)$**：$\exists c>0$（只依赖 $\max\kappa/\min\kappa$ 与 $\operatorname{cond}G$），
$\forall$ 实例，(1/P)$\sum_t\|r_t\|^2/\kappa_t\ge c\|B\|_{\rm op}^2$。

**反例（例 A′）**：$P=3$，$\kappa=(6,14,11)$ 非常数，$B=(0,1,-1)\ne0$，
$\operatorname{rank}\Phi_P=3$，$r\equiv0$，故左端 $=0$、右端 $=2c>0$；
$\max\kappa/\min\kappa=7/3$，$G$ 特征值 $3,7,21$，$\operatorname{cond}G=7$（有限、温和）。
故对每个 $c>0$ 都矛盾：被推翻的是**全称量词**（一个实例否定一切 $c$）。
该分支按任务要求停止（`STOP.md`）；可用的替代是 §4 的 $\operatorname{dist}$ 界与定理 3′(ii)。
**没有被推翻**：定理 1 判据、定理 2 公式、定理 3 界、定理 3′(i)(ii)、定理 4、定理 5。

## 9. 检查与文件（全部可复跑：`bash run_all.sh`）

- `counterexamples.py/.log/.json`：CE-01…CE-07，精确有理数（`Fraction`）。
- `checks.py` / `checks.log`：CK-01…CK-14，**14/14 PASS**（300 个精确实例；闭式=精确不动点；
  60 周期收敛；指数核 $P=3,5$；双边界；顺序；$W_0$；$\eta$；$\kappa$ 上界；精确恒等式）。
- `results.json`：机器可读（逐例 $T,\kappa,y,h,V,r,W_*,\operatorname{cond}G$）。
- 未发现失败项；限制见 `limitations.md`，待裁定问题见 `signoff_questions.md`。
