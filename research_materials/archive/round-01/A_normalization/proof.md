# Task A 证明

> 对应 `statement.md` 的 P1–P10。所有证明从定义出发；引用的原稿公式按 label 标注
> （`eq:direct` = (7)，`eq:source` = (6)，`lem:target` = (11)，`prop:depth` 等）。
> 数值验证只出现在 §12，且明确不承担证明责任。

---

## 0. 记号与两个初等引理

沿用 `statement.md` §1 的记号。写 $K\in\mathbb R^{T\times T}$ 为下三角矩阵，
$K_{tt}=\kappa_t>0$，$\mathcal K:=K-\mathrm{diag}(\kappa)$ 为严格下三角部分，
$\hat y_s=y_s\ (s\le T-1)$，$\hat y_T=0$，$A_<=A-D_A$ 为 $A$ 去掉对角。

**式 (7) 的向量形式。** 对每个 $t$，$(A_<\hat y)_t=\sum_{s<t}A_{ts}y_s$，因为 $A_<$ 的第 $t$ 行
支集在 $s<t$，而 $\hat y_s=y_s$ 对所有 $s\le T-1$ 成立。故 (7) 恰为

$$v^{\ell+1}=v^\ell-\eta\,(Av^\ell-A_<\hat y). \tag{0.1}$$

这一步是全部下标问题的根源：**第 $t$ 行的对角项乘的是 $v_t$，不是 $v_t-y_t$**。若误写成
$A(v-\hat y)$，会得到"固定点 $=y-\dots$ 中缺一项"的错误结论（D1 工作表 §8 的复算脚本若这样写，
会与本文件差一个 $A_{tt}y_t$）。

**引理 0.1（三角可解性）。** 若 $M$ 下三角且对角元非零，则 $M$ 可逆，且 $Mx=b$ 由前代唯一求解。
*证明*：标准的 Gauss 消元；归纳即可。$\square$

**引理 0.2（左缩放不变）。** 设 $M$ 下三角、$D_M=\mathrm{diag}(M)$，$R$ 为可逆对角。
则 $Mv=(M-D_M)\hat y\iff RMv=(RM-RD_M)\hat y$，且 $(RM)-\mathrm{diag}(RM)=R(M-D_M)$。
*证明*：$\mathrm{diag}(RM)=R D_M$，两边左乘 $R$ 是双射。$\square$

---

## 1. 预备：$d_t$ 只在对角出现

$A_{tt}=d_t\kappa_tc_t$。对第 $t$ 行除以 $d_t$ 不改变方程的解集（$d_t>0$），并消去所有
非对角元中的 $d$：行 $t$ 变为

$$\kappa_tc_tv_t^*+\sum_{s<t}K_{ts}c_sv_s^*=\sum_{s<t}K_{ts}c_sy_s
\iff \kappa_tc_tv_t^*=\sum_{s<t}K_{ts}c_s\,(y_s-v_s^*). \tag{1.1}$$

这就是 `lem:target` 证明中的第一式（"divided by $d_t$"）。**$d_t$ 从此不再出现**，
只影响 $A_{tt}$ 与深度迭代的对角（P4）。

---

## 2. P1：主公式与三角方程

**定理 P1.** 设 A1–A4。则对任意 $y$，系统 (1.1) 有唯一解，且

$$v^*(c)=C^{-1}(\kappa+\mathcal K)^{-1}\mathcal KCy=y-C^{-1}K^{-1}\kappa Cy. \tag{2.1}$$

令 $r=y-v^*$，则

$$r=C^{-1}K^{-1}\kappa Cy,\qquad K(c\odot r)=h,\quad h_t=\kappa_tc_ty_t. \tag{2.2}$$

**证明.**
*第一步（化为 $w$ 的方程）。* 令 $w:=Cv^*$（即 $w_t=c_tv_t^*$）。由 (1.1)，

$$\kappa_tw_t=\sum_{s<t}K_{ts}c_s(y_s-v_s^*)=\sum_{s<t}K_{ts}\bigl(c_sy_s-w_s\bigr).$$

写成矩阵：$(\mathrm{diag}\kappa+\mathcal K)w=\mathcal KC y$。

*第二步（识别 $\mathrm{diag}\kappa+\mathcal K=K$）。* $K$ 下三角、对角 $\kappa$、严格下三角部分 $\mathcal K$，
故逐元素相等。于是 $Kw=\mathcal KCy$，由引理 0.1（$K$ 对角 $\kappa_t>0$）得
$w=K^{-1}\mathcal KCy$，即 $v^*=C^{-1}K^{-1}\mathcal KCy$。

*第三步（化简）。* $\mathcal K=K-\mathrm{diag}\kappa$，故
$K^{-1}\mathcal KC=I-K^{-1}\mathrm{diag}(\kappa)\,C$，于是
$$v^*=C^{-1}\bigl(I-K^{-1}\kappa C\bigr)y=y-C^{-1}K^{-1}\kappa Cy,$$
即 (2.1)。唯一性由引理 0.1；对 $d$ 的无关性由 §1；对 $v^0$ 的无关性由 P4(a)。

*第四步（残差系统）。* 在 (1.1) 两边加 $\kappa_tc_tr_t$，并注意 $v_t^*+r_t=y_t$：
$$\kappa_tc_ty_t=\kappa_tc_t(v_t^*+r_t)=\sum_{s\le t}K_{ts}c_sr_s=h_t,$$
即 $K(c\odot r)=h$，而 $r=y-v^*$ 给出 (2.2) 的第一式（与第三步一致）。

*第五步（$W$ 递归，对应 (11)）。* 因 $\kappa_tc_tv_t^*=\sum_{s<t}K_{ts}c_sr_s=\langle\phi_t,\sum_{s<t}c_sr_s\phi_s\rangle=W_{t-1}\phi_t$，
故 $c_tr_t=(h_t-W_{t-1}\phi_t)/\kappa_t$，即
$W_t=W_{t-1}+\frac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*$，$W_t=\sum_{s\le t}c_sr_s\phi_s^*$，$W_0=0$。$\square$

**与原稿的对应.** (2.1)/(2.2) 与 `lem:target` 的 (11) 一致（取 $c=1$ 得
$v^*=y-K^{-1}\kappa y$、$W_t=W_{t-1}+( \kappa_ty_t-W_{t-1}\phi_t)\phi_t^*/\kappa_t$；
取 $c=1/\kappa$ 得 $v^*=y-\kappa K^{-1}y$、$W_t=W_{t-1}+r_t\phi_t^*/\kappa_t$）。
本文额外给出 (a) 任意 $c$ 的闭式；(b) "$d_t$ 不出现在固定点"的显式理由；
(c) 残差系统 $K(c\odot r)=h$ 的整体形式（原稿只有分量形式）。

**推论 2.1.** 固定点关于前缀一致：$v_t^*$ 只依赖 $K$ 的第 $1..t$ 行与 $y_{1..t-1}$，
故把前缀从 $T$ 扩到 $T+1$ 不改变前 $T$ 个坐标。$\square$

---

## 3. P2：行标度不变性与四格配对

**定理 P2.** 设 A1–A4，$R=\mathrm{diag}(\rho_t)$，$\rho_t>0$。则
$\mathrm{FP}(RA)=\mathrm{FP}(A)$，且唯一固定点逐分量相等。

**证明.** $(RA)v=((RA)-\mathrm{diag}(RA))\hat y\iff R\bigl[Av-(A-D_A)\hat y\bigr]=0
\iff Av=(A-D_A)\hat y$，用了引理 0.2 与 $R$ 可逆。$\square$

**注 3.0（可逆性即可）.** 证明只用了"$R$ 可逆"，未用正性。因此当 D2/D4 的行和为**负**时
（有符号核，见 P5），只要行和 $
e0$，固定点仍与未归一化时相同——改变的是深度迭代的稳定性，
不是解。行和 $=0$ 时 $ar A$ 未定义（P5(c)）。

**推论 3.1（四格配对）.**
(a) $\bar K=R_KK$（$R_K$ 为行和倒数）$\Rightarrow\mathrm{FP}(\text{D2})=\mathrm{FP}(\text{D1})$；
(b) $\bar L=R_LL$ $\Rightarrow\mathrm{FP}(\text{D4})=\mathrm{FP}(\text{D3})$；
(c) 混合次序 $\tilde A=\bar K\,\mathrm{diag}(1/\kappa)=R_K\bigl(K\,\mathrm{diag}(1/\kappa)\bigr)=R_KL$
$\Rightarrow\mathrm{FP}(\tilde A)=\mathrm{FP}(\text{D3})$，但 $\tilde A\ne\bar L$ 一般成立
（两者的行和不同），故"矩阵不同、固定点相同"。
(d) 逐行步长 $\eta_t$ 等价于 $R=\mathrm{diag}(\eta_t/\eta)$，同样不影响固定点。
$\square$

**注 3.2.** 本定理对 $K$ 无任何符号要求；即使 $A$ 有负元素、$R$ 由未定义的行和给出，
只要 $R$ 存在且正，结论成立。P5 讨论 $R$ 不存在或 $\bar A_{tt}\notin(0,1]$ 的后果。

---

## 4. P3：列标度敏感性与显式差

**定理 P3.** 设 A1–A4，$C,C'$ 正对角。则

$$v^*(C')-v^*(C)=\Bigl[C^{-1}K^{-1}\kappa C-C'^{-1}K^{-1}\kappa C'\Bigr]y. \tag{4.1}$$

特别地

$$v^{\mathrm{src}}-v^{\mathrm{raw}}=K^{-1}\kappa y-\kappa K^{-1}y=[K^{-1},\mathrm{diag}\kappa]\,y
=\sum_{s<t}(K^{-1})_{ts}(\kappa_s-\kappa_t)\,y_s. \tag{4.2}$$

**证明.** (4.1) 由 (2.1) 逐项相减。对 (4.2)：取 $C=I$、$C'=\kappa^{-1}$，
$v^{\mathrm{raw}}=y-K^{-1}\kappa y$，$v^{\mathrm{src}}=y-\kappa K^{-1}y$。差值
$=K^{-1}\kappa y-\kappa K^{-1}y$。逐元素：
$(K^{-1}\kappa)_{ts}=(K^{-1})_{ts}\kappa_s$，$(\kappa K^{-1})_{ts}=\kappa_t(K^{-1})_{ts}$，
差为 $(K^{-1})_{ts}(\kappa_s-\kappa_t)$；$K^{-1}$ 下三角使 $s>t$ 的项为零。$\square$

**推论 4.1（充要条件）.**
(i) $v^{\mathrm{src}}=v^{\mathrm{raw}}$ 对所有 $y$ $\iff[\mathrm{diag}\kappa,K^{-1}]=0$；
(ii) $\kappa$ 为常数 $\Rightarrow$ 交换，故固定点相同（充分非必要）；
(iii) $T=2$：$K^{-1}=\frac{1}{\kappa_1\kappa_2}\begin{pmatrix}\kappa_2&0\\-K_{21}&\kappa_1\end{pmatrix}$，
故 (4.2) 只有第 2 分量为 $-K_{21}(\kappa_1-\kappa_2)y_1/(\kappa_1\kappa_2)$，
对一切 $y_1$ 为零 $\iff K_{21}=0$ 或 $\kappa_1=\kappa_2$（充要）；
(iv) 若 $(K^{-1})_{ts}\ne0$ 对所有 $t>s$，则对任意正对角 $C$，
$\mathrm{FP}(C)=\mathrm{FP}(I)$ 对所有 $y$ $\iff C$ 为标量（即 $c$ 为常数）。
*证明*：(i)(ii)(iii) 直接由 (4.2)。(iv)：由 (2.1)，$\mathrm{FP}(C)=\mathrm{FP}(I)$ 对所有 $y$
$\iff C^{-1}K^{-1}\kappa C=K^{-1}\kappa\iff[C,K^{-1}\kappa]=0$；其 $(t,s)$ 元为
$(c_t-c_s)(K^{-1})_{ts}\kappa_s$，在 $(K^{-1})_{ts}\ne0$、$\kappa_s>0$ 时为 $0$ 当且仅当 $c_t=c_s$。$\square$

**注 4.2（不要把巧合当恒等）.** (iii) 说明 $T=2$ 时即使 $\kappa_1\ne\kappa_2$，只要 $K_{21}=0$
（两个位置无耦合）两格也相同；这时"数值上相等"来自**无耦合**而非"归一化等价"。
反过来，$K_{21}\ne0$、$\kappa_1\ne\kappa_2$ 时差恒不为零，但可能在**某一个** $y$ 上恰为零
（当 $y_1=0$ 或 $y\perp$ 该差向量）。因此任何"两格相等"的经验观察都必须同时报告 $K_{21}$、$\kappa$ 与 $y$。

**注 4.3（可吸收性的精确含义）.** (2.1) 可写成 $v^*(c)=C^{-1}\Phi(Cy)$，其中
$\Phi(z)=(\kappa+\mathcal K)^{-1}\mathcal Kz$ 是 `raw` 的固定点映射。故列标度**精确地**等价于
"目标乘 $c$、输出除 $c$"的对角变量替换——它不丢失信息，但把可拟合目标从 $y$ 换成 $Cy$。
这正是"核校正可吸收"与"核校正改变固定点"两句话可以同时为真的原因。

---

## 5. P4：深度迭代的结构

**定理 P4.** 设 A1–A4，$\eta>0$。

(a) **仿射结构.** $v^\ell-v^*=(I-\eta A)^\ell(v^0-v^*)$。
*证明*：把 (0.1) 在 $v^*$ 处线性化：$v^{\ell+1}-v^*=(I-\eta A)(v^\ell-v^*)$。$\square$

(b) **精确收敛判据.** $A$ 下三角 $\Rightarrow$ $\mathrm{spec}(I-\eta A)=\{1-\eta A_{tt}\}_{t=1}^T$（含重数）。
故对**所有** $v^0$ 有 $v^\ell\to v^*$ $\iff\max_t|1-\eta A_{tt}|<1$；谱半径恰为该最大值，
收敛是几何的（$\|(I-\eta A)^\ell\|\le p(\ell)\rho^\ell$，$p$ 为次数 $\le T-1$ 的多项式）。
*证明*：三角阵的特征值即对角元；谱半径 $<1$ 是线性迭代对一切初值收敛的充要条件（Jordan 标准形）。$\square$

(c) **幂零判据.** $I-\eta A$ 幂零 $\iff\eta A_{tt}=1$ 对所有 $t$；此时 $(I-\eta A)^T=0$，
故 $\ell\ge T$ 时 $v^\ell=v^*$ 精确成立。若 $v^0=0$，则 $\ell\ge T-1$ 已足够。
*证明*：$I-\eta A$ 下三角，对角为 $1-\eta A_{tt}$；下三角阵幂零 $\iff$ 对角全零。
$(I-\eta A)^{T-1}$ 只有一个可能非零元 $(T-1,0)$，其值 $\prod_{t}(-A_{t,t-1}\eta)$；
它作用在 $v^0-v^*$ 上只取第 1 个分量，而 $v_1^*=0$、$v^0_1=0$。$\square$

(d) $A=L$：$L_{tt}=\kappa_t/\kappa_t=1$，故 $\eta=1$ 幂零；一般 $\eta$ 的充要条件为 $|1-\eta|<1$，即 $0<\eta<2$。
与 `prop:depth` 的 "$A=L$，$0<\eta<2$，$\eta=1$ 时 $n\ge T$ 层" 一致（并补上 $v^0=0$ 时为 $T-1$ 层）。

(e) $A=\bar L$：$\bar L_{tt}=1/\sum_{r\le t}L_{tr}$。若 $L\ge0$ 则行和 $\ge L_{tt}=1$，故 $\bar L_{tt}\in(0,1]$；
$0<\eta<2$ 足够。但 $\bar L_{tt}=1$ 当且仅当该行无过去质量，故一般**不幂零**，
"$T$ 层精确"**不**从 $L$ 传递到 $\bar L$。$\square$

**注 5.1（与 P2 的分工）.** P2 说两者的解相同；P4 说两者的迭代矩阵不同。
把两句合起来才是完整图像：**同一固定点，不同有限层行为**。

---

## 6. P5：行归一化对角性的适用范围（含反例）

**命题 P5.** 设 A1–A4。
(a) $\bar A_{tt}=A_{tt}/\sum_{r\le t}A_{tr}$；若 $A\ge0$，则 $\bar A_{tt}\in(0,1]$。
(b) 若 $A$ 有负元素，$\bar A_{tt}$ 可 $\le0$ 或 $>1$；此时 $\rho(I-\eta\bar A)=\max_t|1-\eta\bar A_{tt}|$
在 $\eta=1$ 时可 $>1$，深度迭代发散而固定点不变。
(c) 若某行 $\sum_rA_{tr}=0$，$\bar A$ 未定义。

**证明.** (a) 分母含 $A_{tt}$ 且其余项非负，故分母 $\ge A_{tt}>0$，得 $\bar A_{tt}\le1$；正性显然。
(b)(c) 见反例。

**反例 6.1（精确，线性核）。** $d=2$，$p_1=(1,-1)$，$p_2=(-2,1)$，$K(p,q)=p^\top q$。
则 $\kappa_1=2$、$\kappa_2=5$、$K_{21}=-3$。第 2 行和 $=2>0$，故

$$\bar K=\begin{pmatrix}1&0\\-3/2&5/2\end{pmatrix},\qquad \bar K_{22}=5/2,\qquad
\rho(I-\bar K)=|1-5/2|=3/2>1 .$$

深度迭代（$v_1\equiv0$）为 $v_2^{\ell+1}=v_2^\ell-\bigl[-\tfrac32(0-y_1)+\tfrac52v_2^\ell\bigr]
=-\tfrac32v_2^\ell-\tfrac32y_1$，比值 $-3/2$，几何发散；而固定点 $v_2^*=-\tfrac35y_1$
（与 `raw` 相同，P2）依然存在。取 $p_2=(-1,1)$ 则 $K_{21}=-2$、$\kappa_2=2$、行和 $=0$，
$\bar K$ 未定义。

**与原稿的关系.** `03_main_results.tex` L100–101 的句子要求 $\bar A_{tt}\in(0,1]$，
该前提在指数核（$L>0$）下自动满足，在 `prop:counterexample` 的线性核下**不**自动满足。
因此该句应加限定："当 $L\ge0$ 时"；否则需补 $\bar L_{tt}>0$ 的假设。
`refuted` 的只是无限定读法，P2 的固定点结论不受影响。

---

## 7. P6：双头分母匹配的充要条件

**设定.** 两头各自的 softmax 分母
$$Z^-_t=\sum_{s\le t}e^{u^-_{t,s}/\tau_-},\qquad
Z^+_t=e^{b_t/\tau_+}+\sum_{s=1}^{t-1}e^{u^-_{t,s}/\tau_+},$$
其中用到 (H1) 键平移协变 $u^+_{t,s+1}=u^-_{t,s}$（故头 $+$ 在位置 $s$ 的分数就是头 $-$ 在 $s-1$ 的分数），
(H2) 头 $+$ 的 $s=1$ 槽（BOS）分数 $b_t$、值 $0$，(H3) 温度 $\tau_\pm>0$。

**定理 P6（$T\ge2$）.** 设分数阵列在一个开集上变动。则
$$Z^-_t=Z^+_t\ \forall t\iff \tau_+=\tau_-\ \text{且}\ b_t=u^-_{t,t}\ \forall t.$$

**证明.**
(⇐) 若 $\tau_+=\tau_-=\tau$ 且 $b_t=u^-_{tt}$，则
$Z^+_t=e^{u_{tt}/\tau}+\sum_{s<t}e^{u_{ts}/\tau}=Z^-_t$。

(⇒) 固定 $t\ge2$ 与 $r<t$，只让 $u:=u^-_{t,r}$ 在区间 $I$ 内变动，其余分数固定。则
$$Z^-_t=e^{u/\tau_-}+A,\qquad Z^+_t=e^{u/\tau_+}+B,$$
$A,B$ 与 $u$ 无关。等式 $Z^-=Z^+$ 在 $I$ 上成立给出
$e^{u/\tau_-}-e^{u/\tau_+}=B-A$ 为常数。对 $u$ 求导：
$\tau_-^{-1}e^{u/\tau_-}=\tau_+^{-1}e^{u/\tau_+}$ 在 $I$ 上成立；再取对数得
$u(1/\tau_--1/\tau_+)=\log(\tau_-/\tau_+)$ 对区间内所有 $u$ 成立，故 $1/\tau_-=1/\tau_+$，
即 $\tau_-=\tau_+$。代回得 $e^{u_{tt}/\tau}=e^{b_t/\tau}$，即 $b_t=u^-_{tt}$。$\square$

**注 7.1.** $T=1$ 时没有可变的过去分数，匹配只要求 $e^{u_{11}/\tau_-}=e^{b_1/\tau_+}$，
温度可以不同；故定理限定 $T\ge2$。若分数阵列不在一开集上（例如全部固定），必要条件失效——这正是
"数值巧合"必须排除的情形。

**推论 7.2（原稿构造精确匹配）.** 取 $q_t=(Rp_t,1)$，$k^-_s=(Rp_s,-\ell_s)$，$k^+_s=(Rp_{s-1},-\ell_{s-1})$，
BOS 键 $(0,0)$。则 $u^-_{ts}=p_t^\top Gp_s-\ell_s$，
$u^-_{tt}=p_t^\top Gp_t-\ell_t=0$（因 $\ell_t=\log\kappa_t=\log e^{p_t^\top Gp_t}=p_t^\top Gp_t$），
$b_t=\langle q_t,(0,0)\rangle=0$，同一 softmax 温度。由 P6，$Z^-_t=Z^+_t$ 精确成立。
这给出 `prop:attention` 第二句与 `app:attention` L20–23 的完整理由，并把"因为 $\tilde h_{t,t}=0$"
从充分条件升级为必要条件。

**推论 7.3（未校正时不匹配）.** 若分数不含 $-\ell_s$，则第 $t$ 行自分数是
$u^-_{tt}=p_t^\top Gp_t=\log\kappa_t$（**不是** $\kappa_t$；$\kappa_t=e^{p_t^\top Gp_t}$）。由 P6，
常数 BOS 分数 $b$ 匹配 $\iff\log\kappa_t\equiv b$。否则第 $t$ 行失配
$$Z^-_t-Z^+_t=e^{\log\kappa_t/\tau}-e^{b/\tau}=\kappa_t^{1/\tau}-e^{b/\tau}\ne0
\quad(\tau=1:\ \kappa_t-e^{b}).$$
故"任意未经校正的双头自动实现 raw row-softmax"是**假**的（`refuted`）。

**推论 7.4（哪些常数必须分别保留）.** 若头 $+$ 的键带相对常数偏置 $\beta$（$u^+_{t,s+1}=u^-_{t,s}+\beta$），
则 $Z^+_t=e^{b/\tau}+e^{\beta/\tau}\sum_{s<t}e^{u_{ts}/\tau}$；与 $Z^-$ 相减得
$e^{u_{tt}/\tau}-e^{b/\tau}+(1-e^{\beta/\tau})\sum_{s<t}e^{u_{ts}/\tau}$，
对开集上的分数为零 $\iff\beta=0$ 且 $b=u_{tt}$。若两头用不同 $G_\pm$，则 $u^+_{t,s+1}\ne u^-_{t,s}$，
(H1) 失效，匹配一般不可能。**结论：同一 $G$、同一温度、零相对偏置、BOS 分数等于自分数，四者缺一不可。**

---

## 8. P7：失配的后果

**设定.** 头 $-$ 的权重 $W_{ts}/Z^-_t$、值 $-\eta v_s$；头 $+$ 的权重 $W_{ts}/Z^+_t$（$s<t$）、值 $\eta y_s$；
其中 $W_{ts}=e^{u^-_{ts}/\tau}$。一层实现
$$v^{\text{new}}=v-\eta\,(Z^-)^{-1}Wv+\eta\,(Z^+)^{-1}\mathcal W\hat y,\qquad \mathcal W=W-D_W. \tag{8.1}$$

**定理 P7.** 若 (8.1) 收敛，其固定点满足
$$Wv^*=R\,\mathcal W\hat y,\qquad R=\mathrm{diag}(\rho_t),\ \rho_t=Z^-_t/Z^+_t, \tag{8.2}$$
因此
$$v^*_{\text{mis}}=W^{-1}R\,\mathcal W\hat y=v^*_{\text{match}}+W^{-1}(R-I)\mathcal W\hat y. \tag{8.3}$$
逐分量多出项为 $(\rho_t-1)\sum_{s<t}W_{ts}y_s$。失配无影响的充要条件是 $(R-I)\mathcal W=0$。

**证明.** 令 (8.1) 左端等于 $v$：$(Z^-)^{-1}Wv=(Z^+)^{-1}\mathcal W\hat y$，两边乘 $Z^-$ 得 (8.2)。相减得 (8.3)。
$(R-I)\mathcal W=0$ 逐行即 $(\rho_t-1)\mathcal W_{t,\cdot}=0$。$\square$

**注 8.1（为什么不能靠"行缩放不变"救）.** 若把 (8.2) 看成 $Wv=\rho\,\mathcal W\hat y$ 且 $\rho$ 为常数，
它**不是** $Wv=\mathcal W\hat y$ 的左乘缩放（左边没有乘 $\rho$）。P2 的机制要求同一个因子同时作用在
$v$ 与目标项上；失配只作用在目标项，故固定点被缩放 $\rho$ 倍（常数情形）或逐行扰动（一般情形）。
这是"行缩放不改变固定点"这一直觉最容易失效的地方。

---

## 9. P8：温度极限

**定理 P8.** 设 $\sup_{t,s}|u^-_{ts}|\le M$、$|b|\le M$，$\tau\ge1$。则对每个 $t$，
$$\rho_t=1+\frac{u^-_{tt}-b}{\tau\,t}+O\!\left(\frac{M^2}{\tau^2}\right),\qquad \tau\to\infty. \tag{9.1}$$
故 $\rho_t\to1$ 一致成立。$\tau\to0$ 时，令 $M_t=\max_{s\le t}u_{ts}$、$M'_t=\max_{s<t}u_{ts}$，则
$Z^-_t=e^{M_t/\tau}(1+o(1))$、$Z^+_t=e^{\max(b,M'_t)/\tau}(1+o(1))$，故
$$\rho_t=e^{(M_t-\max(b,M'_t))/\tau}(1+o(1))\in\{0,1,\infty\}.$$
极限为 $1$ 需要 $M_t=\max(b,M'_t)$：这包含 $b=u_{tt}$，也包含"某个过去源同时主导两个分母"的遮蔽情形。
遮蔽不改变 P6：失配依然存在，只是在该温度下不可见。

**证明.** 逐项展开 $e^{u/\tau}=1+u/\tau+O(u^2/\tau^2)$：
$$Z^-_t=t+\frac{1}{\tau}\sum_{s\le t}u_{ts}+O(tM^2/\tau^2),\qquad
Z^+_t=t+\frac{1}{\tau}\Bigl(b+\sum_{s<t}u_{ts}\Bigr)+O(tM^2/\tau^2).$$
用 $\frac{1+x}{1+y}=1+(x-y)+O(y^2)$，其中 $x-y=\frac{1}{\tau}(u_{tt}-b)$，得 (9.1)。
$\tau\to0$ 的断言由各项按 $e^{u/\tau}$ 的主指数比较得到。$\square$

**注 9.1.** (9.1) 是**近似**结论：对每个有限 $\tau$，只要 $b\ne u_{tt}$，$Z^-\ne Z^+$ 精确成立，
固定点仍不同（P6 的充要条件在任意温度下都是 $b=u_{tt}$）。因此
"高温下失配消失"只能作为一阶陈述，不能替代 P6。
另注意：若 $b=u_{tt}=0$（原稿构造），则 $\rho_t\equiv1$ 对**所有** $\tau$ 成立——
这不是"高温效应"，而是精确匹配，数值上 $\tau$ 扫描会看到平凡的全 1，不能用来支持"匹配是近似的"。

---

## 10. P9：指数头实现的对象

**定理 P9.**
(i) 任何指数头的权重为 $W_{ts}=e^{u_{ts}}>0$。若某 $s<t$ 有 $K_{ts}<0$，则不存在实分数使
$W_{ts}=\lambda_tK_{ts}$（$\lambda_t>0$）。
(ii) 权重矩阵可实现 $\iff$ 存在特征使 $\log K_{ts}=a_t+\beta_s+\langle\tilde q_t,\tilde k_s\rangle$（因果块上）。
(iii) `source` 分数满足 (ii)：$\log L_{ts}=p_t^\top Gp_s-\log\kappa_s$。
(iv) 线性核 $d\ge2$ 一般不满足 (ii)；$d=1$ 且 $p_tp_s>0$ 时满足。
(v) raw/row(raw) 的 attention 实现有两个独立障碍 (O1)(O2)。

**证明.**
(i) 指数为正；$K_{ts}<0$ 时比值不可能为正。`prop:counterexample` 中 $a=(2,1)$、$b=(-3,2)$，
$a^\top b=-4<0$。
(ii) 必要性：若 $u_{ts}=\langle q_t,k_s\rangle$ 由有限维特征给出，取对数即
$\log K_{ts}=\langle q_t,k_s\rangle$，属于"有限秩双线性型"；把 $q_t$ 的最后两个坐标取
$(a_t,1)$、$k_s$ 的对应坐标取 $(1,\beta_s)$，即得 $a_t+\beta_s+\langle\tilde q_t,\tilde k_s\rangle$ 的形式。
充分性：给定该分解，取 $q_t=(\tilde q_t,a_t,1)$、$k_s=(\tilde k_s,1,\beta_s)$，则
$\langle q_t,k_s\rangle=\langle\tilde q_t,\tilde k_s\rangle+a_t+\beta_s=\log K_{ts}$，
故 $W_{ts}=e^{\langle q_t,k_s\rangle}=K_{ts}$。**判据因此是充要的**（在遗忘/平移协变的结构假设下）。
(iii) 由 A5，$\log K_{ts}=p_t^\top Gp_s$、$\log\kappa_s=p_s^\top Gp_s$，故
$\log L_{ts}=p_t^\top Gp_s-\log\kappa_s$，即 $a_t=0$、$\beta_s=-\log\kappa_s$、$\tilde q_t=Rp_t$、$\tilde k_s=Rp_s$。
(iv) 若 (ii) 成立，则对任意 $t,t',s,s'$ 有交叉差分
$\Delta:=\log K_{ts}+\log K_{t's'}-\log K_{ts'}-\log K_{t's}=0$。
$d=2$、一般 $p$ 时 $\Delta\ne0$（`checks.py` 的 P9 用显式数值给出 $\Delta\approx$ 非零）；
$d=1$、$p_tp_s>0$ 时 $\log(p_tp_s)=\log p_t+\log p_s$，$\Delta=0$。
(v) (O1) 权重是 $e^u$ 而非 $K$（(i)(ii)）；(O2) BOS 与自分数匹配要求 $b_t=u_{tt}$（P6）。

(vi) **O2 的可解性。** 对线性分数族 $\langle q_t,k_s\rangle$，常数 BOS 键只能给常数 $b$，
不能等于变化的 $\log\kappa_t$；但若允许把标量 $\log\kappa_t=p_t^\top Gp_t$ 作为查询的一个预处理分量
（spec 允许 token 级预处理特征），并取 BOS 键为该分量上的单位向量，则
$b_t=\log\kappa_t=u^-_{tt}$，由 P6 精确匹配。此时
$Z^-_t=\sum_{s\le t}e^{p_t^\top Gp_s}=e^{\log\kappa_t}+\sum_{s<t}e^{p_t^\top Gp_s}
=\kappa_t+\sum_{s<t}e^{p_t^\top Gp_s}=Z^+_t$，
且 softmax 权重 $=K_{ts}/\sum_rK_{tr}=$ row$(K)$。故**指数核下 raw/row(raw) 的矩阵是可实现的**
（`checks.py` P9 验证误差 $<10^{-12}$）；`prop:attention` 的常数 BOS 构造只是没有用这个自由度。

结论：对指数核，(O1) 按构造为空、(O2) 可用增广 BOS 解决，故 raw 与 source 的差别**不在可实现性，
而在被拟合的目标**（$\kappa_ty_t$ vs $y_t$，P1/P3）。对线性核，(O1) 是原理性障碍（P9(i)(ii)），
任何指数头都无法实现该 CKD。$\square$

**注 10.1（对原稿实验的适用范围）.** `prop:counterexample`、`thm:budget`、Fig. 1 用的是
**线性核** $p^\top q$（可出现负值），因此它们**不是** attention 的实现对象；反过来，
`prop:attention` 的双头只实现指数核的 `source`/`row(source)`。两者不可互相引用为"同一实验"。

---

## 11. P10：退化与边界

(a) **零核.** $K\equiv0\Rightarrow A=0\Rightarrow v^{\ell+1}=v^\ell$，每个 $v$ 都是固定点，
且 $\kappa_t=0$ 违反 A1、$\ell_t=\log0=-\infty$。若仅 $\kappa_{t_0}=0$ 而第 $t_0$ 行有非零非对角元，
则 $A_{t_0t_0}=0$，$v_{t_0}^{\ell+1}=v_{t_0}^\ell-\eta\sum_{s<t_0}A_{t_0s}(v_s-\hat y_s)$
**不含 $v_{t_0}$**：该行变成对其它坐标的约束，一般不可满足（无固定点），且 $v_{t_0}$ 冻结在初值。
(b) **秩一核** $K=uu^\top$（$u_t\ne0$）。由 (1.1)（$c=1$）：
$\kappa_tv_t^*=u_t\sum_{s<t}u_s(y_s-v_s^*)$，即 $v_t^*=S_{t-1}/u_t$，$S_t:=\sum_{s\le t}u_s(y_s-v_s^*)$。
而 $S_t=S_{t-1}+u_t(y_t-S_{t-1}/u_t)=u_ty_t$，故 $S_{t-1}=u_{t-1}y_{t-1}$，
$$v_t^*=\frac{u_{t-1}y_{t-1}}{u_t},\qquad r_t=\frac{u_ty_t-u_{t-1}y_{t-1}}{u_t}.$$
故 $r_t=0\ (t\ge2)\iff u_ty_t$ 为常数。`source`（$c=1/\kappa$）同理得 $v_t^*=u_ty_{t-1}/u_{t-1}$，
$r_t=0\iff y_t/u_t$ 为常数。两种归一化都把固定点压成 lag-1 预测器：秩一核下二阶信息无法被拟合。
(c) **重复特征值.** $A$ 三角 $\Rightarrow$ 谱 = 对角（含重数）；重复不改变 P4(b) 的判据。
但等号 $\eta A_{tt}=2$ 给出特征值 $-1$，$\rho=1$，迭代不收敛（$v^\ell$ 不趋于 $v^*$）；
故 $|1-\eta A_{tt}|<1$ 的严格性不可放宽。
(d) **非方阵.** $A$ 恒为 $T\times T$；无非方阵情形。$W_g$ 的 $d\times\infty$ 形状只影响 `thm:budget`，与本任务无关。
(e) **行和 $\le0$.** 见 P5。
(f) **$\kappa_t<0$.** PSD 核不可能；非 PSD 的"核"已越出 A1，本任务不讨论。$\square$

---

## 12. 数值核验与证明的对应

`checks.py` 全部断言通过（73/73，见 `results.json`），但**数值只用于验证代数恒等式**。
对应关系：

| 命题 | 检查函数 | 检查内容 |
|---|---|---|
| P1 | `check_P1` | 主公式 vs 前代 vs 直接解；$K(c\odot r)=h$；$d$ 无关 |
| P2 | `check_P2` | 5 组随机正对角 × 3 种 $c$ 的固定点不变；四格配对；混合次序 |
| P3 | `check_P3` | 两个闭式；交换子恒等式；$\kappa$ 常数；$T=2$ 充要条件三例 |
| P4 | `check_P4` | 幂零 $\Leftrightarrow A_{tt}=1$；$\rho=\max|1-\bar A_{tt}|$；$\eta A_{tt}=2$ 不收敛；$T-1$ 层 |
| P5 | `check_P5` | 指数核下 $\bar L_{tt}\in(0,1]$；有符号核 $\bar K_{22}=5/2$、$\rho=3/2$、发散；行和为 0 |
| P6 | `check_P6` | $e^{\tilde h}=L$；$Z^-=Z^+$；未校正时 $e^{\kappa_t}-1$ 失配；单 $b$ 不可匹配 |
| P7 | `check_P7` | 失配迭代的固定点 $=W^{-1}R\mathcal W\hat y$；多出项恒等式；$\rho\ne1$ |
| P8 | `check_P8` | $\tau\to\infty$ 时 $\rho\to1$；一阶系数 $(\kappa_t-b)/(\tau t)$；$\tau\to0$ 退化 |
| P9 | `check_P9` | 线性核负元素；$e^K\ne K$；交叉差分（$d=2$ 非零、$d=1$ 为零）；增广 BOS 实现 raw（误差 $<10^{-12}$） |
| P10 | `check_P10` | 零核恒等；秩一核两个闭式；$u_ty_t$ 常数的零残差 |
| EX | `check_exact_examples` | $2\times2$ 四格与 $3\times3$ 深度的**有理数精确**解（`Fraction`） |

**关于"独立求解而非打印模拟值"**（spec L12）：`check_exact_examples` 用 `Fraction` 做前代，
给出 $2\times2$ 四格 $(0,1/2),(0,1/2),(0,1),(0,1)$ 与 $3\times3$ 的
$\mathrm{FP}=(0,2,-17/8)$、$L$ 的深度 1/2/3 输出 $(0,2,-5/8)\to(0,2,-17/8)\to(0,2,-17/8)$、
$\mathrm{row}(L)$ 的 $(0,2/3,-5/6)\to(0,10/9,-11/9)\to(0,38/27,-83/54)$。
这些是精确有理数，不是浮点打印；浮点路径只在 P1–P10 的随机实例上作交叉验证。
