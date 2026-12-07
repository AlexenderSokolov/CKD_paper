# REP-HS｜共同指数特征、实际 $W_g$ 的有限 HS 表示与范数

- 命题 ID：REP-HS
- 研究线：A（A0 第 1 批，最先释放）
- 作者：@quartz（A 线执笔；本稿为对既有推导的逐式复核，含两处新增登记与一处新增唯一性命题）
- 来源基线：`750cd0f4eb2560881828513a13d74d93779d0516`
- 输入：`inputs/02_CKD_Current_Theory_Snapshot.md` §全文对象表、§3.6、§4.2（GEO-02）、§4.3（GEO-03）、§4.6（GEO-06）、§4.7（GEO-07 表）
- 数学状态：**v2 终稿（已由 @cobalt 对照 `a15220d` 逐式复核通过）**；原稿步骤全部成立；新增内容明确标为「本轮新增」
- 修订记录：v1 `67b4842`（首版）；v2 按 #23 修 §2.1 张量口径、§2.5 级数论证、§2.6 伴随推导、§3.2 温度笔误、§4.3 部分支撑条件、§4.4 错误对象
- 数值核验：`checks/check_rep_hs.py`（精确有理数，38 项，全部通过）
- 审稿状态：**非作者审查通过**（@cobalt，对照 `a15220d` 逐式复核，审查提交 `8486103f3726b9905e12ec784594c537c4f68570`）；R1–R5 可被 L1/B/C/D 直接引用。遗留两条仅影响总结稿的排版项：§2.1 只保留平均算子+多重指标规范基写法；§2.5 对快照 §1.3 的引用写成跨核/跨特征映射

本稿的作用是把 B、C、D 三条线共用的对象口径一次钉死：同一个核坐标、同一个 $W_g$、同一个 HS 范数、同一套乘法次序。B 线的 Haar–Bessel 模幅值、C 线的可见目标 $W_g\Pi_S$、D 线的 $Q_0=W_g^*W_g$ 都以本稿为入口，因此本稿先于一切下游结果释放。

---

## 1. 命题陈述

固定 $d\ge1$、$n=2d$、$G=G^\top\succ0$，令 $R=G^{1/2}$（对称正定平方根，$R^\top=R$、$R^2=G$）。取对称 Fock 空间

$$
\mathcal H=\bigoplus_{m\ge0}\mathrm{Sym}^m(\mathbb R^{2d}),
$$

其中 $\mathrm{Sym}^m$ 取 $(\mathbb R^{2d})^{\otimes m}$ 对称子空间上的**限制内积**（见 §2.1）。特征映射与一次块投影为

$$
\phi(z)=\bigoplus_{m\ge0}\frac{(Rz)^{\otimes m}}{\sqrt{m!}},
\qquad
\pi_1:\mathcal H\to\mathbb R^{2d}\ \text{（投到 }m=1\text{ 块）},
\qquad
\iota_1=\pi_1^* .
$$

对任意 $d\times 2d$ 实矩阵 $B$ 令

$$
W_g=B\,R^{-1}\pi_1\qquad(\text{复合按右到左读：先 }\pi_1\text{，再在 }2d\text{ 块上作用 }R^{-1}\text{，再 }B).
$$

则下列五条成立。

**(R1) 核恒等式。** 对一切 $z,q\in\mathbb R^{2d}$，

$$
\langle\phi(z),\phi(q)\rangle_{\mathcal H}
=\sum_{m\ge0}\frac{(z^\top Gq)^m}{m!}
=e^{z^\top Gq}=K_G(z,q),
\qquad
\kappa(z):=\|\phi(z)\|^2=e^{z^\top Gz}.
$$

**(R2) 表示恒等式。** $W_g\phi(z)=Bz$ 对一切 $z\in\mathbb R^{2d}$ 精确成立（不仅是轨道上）。

**(R3) HS 范数。** $W_g$ 是有限秩 HS 算子，且

$$
\|W_g\|_{\mathrm{HS}}^2
=\|BR^{-1}\|_F^2
=\operatorname{tr}\!\big(BR^{-1}R^{-\top}B^\top\big)
=\operatorname{tr}\!\big(BG^{-1}B^\top\big)<\infty .
$$

**(R4) 唯一性（本轮新增）。** 若 $W:\mathcal H\to\mathbb R^d$ 为 HS 算子且 $W\phi(z)=Bz$ 对一切 $z$ 成立，则 $W=W_g$。即在全体 $\mathbb R^{2d}$ 上，线性目标的 Fock 表示唯一，没有「范数更小的替代表示」。

**(R5) 伴随（D 线接口，本轮登记）。** $W_g^*u=\iota_1R^{-1}B^\top u$，故

$$
Q_0:=W_g^*W_g=\iota_1\,R^{-1}B^\top B\,R^{-1}\,\pi_1 ,
\qquad
\operatorname{tr}Q_0=\|W_g\|_{\mathrm{HS}}^2 .
$$

$Q_0$ 支撑在一次块上；其数值只依赖有限维矩阵 $R^{-1}B^\top BR^{-1}$。

---

## 2. 证明

### 2.1 内积约定（本稿唯一需要固定的约定）

$\mathrm{Sym}^m\subset(\mathbb R^{2d})^{\otimes m}$ 取**限制内积**：对 $u,v$，

$$
\langle u^{\otimes m},v^{\otimes m}\rangle
=\langle u,v\rangle^{m}.
$$

等价说法：$\mathrm{Sym}^m$ 是 $m$ 重张量幂的对称子空间，内积从张量幂继承；$u^{\otimes m}$ 是不带 $1/\sqrt{m!}$ 的普通张量幂。于是

$$
\bigg\|\frac{u^{\otimes m}}{\sqrt{m!}}\bigg\|^2=\frac{\|u\|^{2m}}{m!}.
$$

这个约定下，$m$ 块的规范正交基由多重指标 $\{j_1\le\cdots\le j_m\}$ 给出，元素为 $\sqrt{m!/\prod_j n_j!}\;e_{j_1}\odot\cdots\odot e_{j_m}$（$n_j$ 为重复次数），维数 $\binom{2d+m-1}{m}$；$m=1$ 块就是 $e_1,\dots,e_{2d}$ 本身，维数 $2d$。

**本稿一律用限制内积约定，且只需这一个约定。** 若改用「归一化对称张量」坐标（$u\odot v=(u\otimes v+v\otimes u)/\sqrt2$），那只是 $\mathrm{Sym}^m$ 内一组新的正交坐标，特征在这一组坐标下的系数为 $w^{\mathbf a}/\sqrt{\mathbf a!}$（$\mathbf a$ 为多重指标，$\mathbf a!=\prod_j a_j!$，$w=Rz$ 的分量），核 $K_G$ 本身不变；**不能把坐标换算误当成「改特征」，否则会把 $e^{z^\top Gq}$ 换成另一个对象**（见 §4.4）。B 线引用时须核对自身模式基是哪一组坐标；换算只发生在系数层。

### 2.2 (R1)

张量幂的双线性性给出 $\langle(Rz)^{\otimes m},(Rq)^{\otimes m}\rangle=(Rz)^\top(Rq)$ 的 $m$ 次幂，即 $(z^\top R^\top Rq)^m=(z^\top Gq)^m$。代入级数并用 $e^s=\sum_m s^m/m!$ 得 (R1)。级数在每点绝对收敛，因为 $|z^\top Gq|\le\|Rz\|\,\|Rq\|<\infty$。

### 2.3 (R2)

$\pi_1\phi(z)=\frac{(Rz)^{\otimes1}}{\sqrt{1!}}=Rz$。故 $W_g\phi(z)=BR^{-1}Rz=Bz$。

### 2.4 (R3)

取 $\mathcal H$ 的规范正交基，按块分组。$W_g$ 在 $m\ne1$ 块上为零（$\pi_1$ 后接 $R^{-1}$ 只在 $2d$ 块上有定义，其余块被 $\pi_1$ 压掉），在 $m=1$ 块上相对正交基 $\{e_j\}_{j=1}^{2d}$ 与 $\mathbb R^d$ 标准基的矩阵恰为 $BR^{-1}$。HS 范数平方是各基向量像的平方和：

$$
\|W_g\|_{\mathrm{HS}}^2=\sum_{j=1}^{2d}\|BR^{-1}e_j\|^2+0=\|BR^{-1}\|_F^2 .
$$

又 $R^\top=R$ 且 $R^2=G$，得 $R^{-1}R^{-\top}=R^{-1}R^{-1}=G^{-1}$，故

$$
\|BR^{-1}\|_F^2=\operatorname{tr}(BR^{-1}R^{-1}B^\top)=\operatorname{tr}(BG^{-1}B^\top).
$$

有限秩 $\operatorname{rank}W_g\le d$，范数有限。(R3) 完毕。注意此处**只用到 $G\succ0$ 与 $R^\top=R$**，不需要任何守恒性；守恒族只是给出显式值的特例（§3.1）。

### 2.5 (R4) 唯一性

设 $W$ 为 HS 算子且 $W\phi(z)=Bz$ 对一切 $z$ 成立。把 $W$ 按定义域的度数分组 $W=\sum_{m\ge0}W|_{m}$，记 $P_m(z):=W\big((Rz)^{\otimes m}/\sqrt{m!}\big)\in\mathbb R^d$。$P_m$ 是 $z$ 的 $m$ 次齐次多项式映射。

**级数的绝对一致收敛（补 §2.5 的收敛论证）。** 固定 $z$，对**标量** $\lambda$：

$$
W\phi(\lambda z)=W\Big(\bigoplus_{m\ge0}\frac{\lambda^m(Rz)^{\otimes m}}{\sqrt{m!}}\Big)
=\sum_{m\ge0}\lambda^mP_m(z),
$$

级数逐项范数被 $\|W\|_{\mathrm{op}}\,(|\lambda|\,\|Rz\|)^m/\sqrt{m!}$ 控制，而 $\sum_m a^m/\sqrt{m!}<\infty$（$a=|\lambda|\,\|Rz\|$），故在 $\lambda$ 的任意紧区间上绝对且一致收敛。$W\phi(\lambda z)=B(\lambda z)=\lambda Bz$ 对一切 $\lambda$，于是

$$
\sum_{m\ge0}\lambda^mP_m(z)\equiv\lambda\,Bz .
$$

这是关于 $\lambda$ 的一元幂级数恒等式，比较系数即得

$$
P_0(z)=0,\qquad P_1(z)=Bz,\qquad P_m(z)=0\ (m\ge2),
$$

对每个固定 $z$ 成立，故作为多项式映射逐点成立。

$P_1(z)=W((Rz))$ 即 $W$ 在 1 块上的作用；$\{Rz:z\in\mathbb R^{2d}\}=\mathbb R^{2d}$，故 $W|_{1}=BR^{-1}$，与 (R2) 的算子一致。对 $m\ge2$：$W|_{m}$ 是与 $m$ 次齐次多项式 $\langle u,P_m(z)\rangle$ 对应的对称张量算子，由 $P_m\equiv0$ 及 $\{u^{\otimes m}\}$ 张成 $\mathrm{Sym}^m$（对角张量的全集张成整个对称子空间；等价地，$m$ 次多项式由系数唯一确定，或由极化恒等式从对角值恢复全部对称张量坐标）得 $W|_{m}=0$。于是 $W=W_g$。

> **含义。** 「同一目标的不同核表示」（快照 §1.3）只在**部分约束**下成立。在全体 $\mathbb R^{2d}$ 上，$Bz$ 的 Fock 表示唯一，因此 $W_g$ 不是「一个方便的选取」，而是这个目标在指定核下的唯一算子。C 线比较的 $W_g\Pi_S$ 是同一个 $W_g$ 在少量数据下的最小范数延拓，不是另一个表示；D 线比较的 $W_N$ 与 $W_g$ 之差，因此没有「表示选择」的自由度可供利用。

### 2.6 (R5)

$W_g=BR^{-1}\pi_1$ 是复合算子。取复合的伴随，按右到左反序：

$$
W_g^*=\pi_1^*(R^{-1})^*B^*=\iota_1\,R^{-1}B^\top ,
$$

其中用到 $\pi_1^*=\iota_1$、$R^{-1}$ 在 1 块上对称（$R$ 对称正定，故 $R^{-1}$ 对称），以及 $(BR^{-1})^*=R^{-1}B^\top$（$2d\to d$ 算子的伴随是 $d\to2d$ 的 $R^{-1}B^\top$）。**这一推导不依赖任何正定核的稠密性论证**；正定核只用来保证 $\phi$ 良定。

一致性检查（不充当证明）：对 $u\in\mathbb R^d$、$f=\phi(z)$，

$$
\langle\phi(z),\iota_1R^{-1}B^\top u\rangle=\langle Rz,R^{-1}B^\top u\rangle=z^\top R^\top R^{-1}B^\top u=z^\top B^\top u=\langle Bz,u\rangle=\langle W_g\phi(z),u\rangle .
$$

再 $Q_0=W_g^*W_g=\iota_1R^{-1}B^\top BR^{-1}\pi_1$。取迹：$\pi_1\iota_1=I_{2d}$，故 $\operatorname{tr}Q_0=\operatorname{tr}(R^{-1}B^\top BR^{-1})=\operatorname{tr}(BR^{-2}B^\top)=\operatorname{tr}(BG^{-1}B^\top)=\|W_g\|_{\mathrm{HS}}^2$（中间一步用迹的循环性，$R^{-2}=G^{-1}$）。

---

## 3. 已核对的原稿步骤（逐式复核结论）

### 3.1 守恒族的显式值

$A_2=Q\in O(d)$、$A_1=\tau(Q-I_d)$、$B_Q=[\tau(Q-I_d)\ \ Q]$、$G_\tau=\begin{pmatrix}I_d&\tau I_d\\ \tau I_d&I_d\end{pmatrix}$、$|\tau|<1$。

- $C^\top G_\tau C=G_\tau$ 的**充要性**：由右下块 $A_2^\top A_2=I$ 得 $A_2\in O(d)$；由右上块 $A_1^\top A_2=\tau(I-A_2)$ 与 $A_2$ 可逆得 $A_1^\top=\tau(A_2^\top-I)$，转置即 $A_1=\tau(A_2-I)$；左上块在此两式下自动为 $0$（代算 $A_1^\top A_1+\tau(A_1^\top+A_1)=\tau^2(2I-Q-Q^\top)+\tau^2(Q^\top+Q-2I)=0$）；左下块自动满足。**快照 §4.3 的充要条件正确，无遗漏分支。**
- 逆矩阵 $(1-\tau^2)^{-1}\begin{pmatrix}I&-\tau I\\-\tau I&I\end{pmatrix}$ 正确。
- $B_QG_\tau^{-1}=\frac1{1-\tau^2}[-\tau I_d\ \ (1-\tau^2)Q+\tau^2I_d]$ 正确；右乘 $B_Q^\top$ 后分子 $=-\tau^2(Q^\top-I)+(1-\tau^2)I+\tau^2Q^\top=I_d$ 正确。
- 故 $B_QG_\tau^{-1}B_Q^\top=\frac{I_d}{1-\tau^2}$，$\|W_g\|_{\mathrm{HS}}^2=\frac{d}{1-\tau^2}$。**GEO-06 全式无误。**

### 3.2 $\beta$（核温度）口径

若把温度单列为 $\beta>0$ 并令 $G=\beta G_\tau$（形式核 $K_G(z,q)=e^{\beta z^\top G_\tau q}$），则

$$
G^{-1}=\tfrac1\beta G_\tau^{-1},\qquad
\|W_g\|_{\mathrm{HS}}^2=\operatorname{tr}(BG^{-1}B^\top)=\frac1\beta\cdot\frac{d}{1-\tau^2},
\qquad
\kappa(z)=e^{\beta z^\top G_\tau z}.
$$

守恒条件 $C^\top(\beta G_\tau)C=\beta G_\tau$ 与 $\beta$ 无关（整体标量因子约去），故温度不改变守恒族。**登记给 B 线：**计划 §8.4 A 中「$s_j$ 是不含温度的基准度量 $G_0$ 下的模式幅值，实际核度量为 $G=\beta G_0$」与本条一致——$q_j=1-I_1(\beta s_j^2)/I_0(\beta s_j^2)$ 里的 $\beta s_j^2$ 正是 $\beta\cdot$($G_0$ 能量)。但**范数必须用实际 $G$**：任何地方写 $\|W_g\|^2=d/(1-\tau^2)$ 都隐含 $\beta=1$；$\beta\ne1$ 时为 $d/[\beta(1-\tau^2)]$。

### 3.3 快照 §4.7 三个预算行的一致性

三行都要求「**核固定、只把输入重标度**」，不是「重算核」。以第 2 行为例：输入 $\bar z_t=z_t/s_\tau$、标签 $\bar y_t=B_Q\bar z_t$，特征映射仍是同一个 $\phi$，故表示仍是同一个 $W_g$（$\|W_g\|^2=d/(1-\tau^2)$），而 $\bar\kappa_t=e^{\bar z_t^\top G_\tau\bar z_t}=e^{1}=e$（轨道上能量守恒）。于是 PRED-01 给 $\sum_t\|\bar r_t\|^2/e\le\|W_g\|^2$，即 $\sum\|\bar r_t\|^2\le ed/(1-\tau^2)$，与表中第 2 行相符。第 1 行用 $\kappa_t=e^{s_\tau^2}$，得 $e^{s_\tau^2}d/(1-\tau^2)$；第 3 行是第 2 行乘 $s_\tau^2$。**三行一致。**若误把「归一化」理解为同时把 $G$ 换成 $G/s_\tau^2$，则 $W_g$ 会变成 $s_\tau W_g$、范数变成 $s_\tau^2d/(1-\tau^2)$，第 2 行就不成立——这是本节要排除的口径错误。

### 3.4 §3.6「有界 ⇒ HS」只用有限输出维 $d$

$\|W_g\|_{\mathrm{HS}}^2=\sum_{j=1}^d\|W_g^*e_j\|^2\le d\|W_g\|_{\mathrm{op}}^2$。$d<\infty$ 是必要条件；本稿所有结论都在 $d<\infty$ 下，不推广到无限输出维。

---

## 4. 边界与反例（本命题失效之处）

1. **$G$ 仅半正定。** $R^{-1}$ 不存在，白化坐标不构成内积空间；$K_G$ 仍可定义但不再是该内积下的再生核。本命题要求 $G\succ0$。（守恒族中即 $|\tau|<1$；$|\tau|=1$ 退化。）
2. **无限输出维。** 有界不等于 HS（(R3) 与 §3.4 的求和失效）；此时 $W_g$ 的范数可能是 $\infty$，L1 预算不可用。
3. **只在一组约束 $S$ 上匹配。** 唯一性 (R4) 依赖「对一切 $z$」。若只要求 $W\phi_t=y_t$（$t$ 属于某个指标集，记 $S=\overline{\mathrm{span}}\{\phi_t\}\subset\mathcal H$），则解集为 $W_g+\{F:\ F|_{S}=0\}$，因此：
   - 约束解**非唯一 iff $S\ne\mathcal H$**（若 $S=\mathcal H$，全体 $\phi_t$ 的闭线性张成已经是 $\mathcal H$，(R4) 的论证直接给出唯一）；
   - 最小范数解为 $W_g\Pi_S$，且其范数**严格小于** $\|W_g\|$ **iff $W_g\Pi_{S^\perp}\ne0$**，其中 $S^\perp=\mathcal H\ominus S$、$\Pi_{S^\perp}=I-\Pi_S$；等号（不严格降低）iff $W_g$ 在 $S^\perp$ 上为零。
   这正是 C 线的地位（$W_g\Pi_S$ 是部分约束下的最小范数延拓），也是 CE-03（$z_t=(1,2^{-t})$）出现正误差极限的机制：那里 $\Pi_S$ 不是到全空间的投影，$W_g\Pi_{S^\perp}\ne0$。**不得用轨上较小范数解替换 $W_g$ 去比较 L3/L4。**
4. **张量坐标混用。** 见 §2.1。换成归一化对称张量坐标本身不改核，但**把坐标换算误当成改特征**、或把 $m\ge2$ 的系数漏掉 $1/\sqrt{\mathbf a!}$ 因子，都会使 (R1) 的 $e^{z^\top Gq}$ 变成别的对象（例如某种双曲余弦型核）。REP-HS 的所有下游（B 线模式幅值、C 线 Clark 截断）都直接依赖 (R1)，引用前请核对系数层。
5. **正定核 $\ne$ 特征线性稠密。** (R1) 只给出 $\{\phi(z)\}$ 是一个希尔伯特空间中的点集；**正定核本身不推出 $\mathrm{span}\{\phi(z)\}$ 在 $\mathcal H$ 中稠密**。本稿用到的两处「完全性」都另有出处：(R4) 用幂级数系数分离（不依赖稠密），(R5) 用复合伴随的代数反序（也不依赖稠密）。下游若需要 $\overline{\mathrm{span}}\{\phi(z)\}=\mathcal H$（例如 L3 的静态覆盖论证），必须单独证明，不能从 (R1) 推出；事实上对限制内积约定，$\mathrm{Sym}^m$ 上的 $\{u^{\otimes m}\}$ 线性张成整个 $\mathrm{Sym}^m$（§2.5），故这里确实稠密，但这一步是要单独写出来的命题，而不是 (R1) 的推论。

---

## 5. 数值核验

`checks/check_rep_hs.py`，Python 3.14.4，**精确有理数（`fractions.Fraction`）**，$d=2$，无浮点、无容差。38 项全部通过（`ALL PASS`），覆盖：

| 组 | 内容 | 项数 |
| --- | --- | --- |
| (a1) | $Q^\top Q=I_d$（$Q$ 取 3-4-5 旋转与反射各一） | 8 |
| (a2) | $C^\top G_\tau C=G_\tau$，$C=\begin{pmatrix}\tau(Q-I)&Q\\ I&0\end{pmatrix}$ | 8 |
| (b) | $B_QG_\tau^{-1}B_Q^\top=I_d/(1-\tau^2)$ | 8 |
| (c) | $\operatorname{tr}(B_QG_\tau^{-1}B_Q^\top)=d/(1-\tau^2)$ | 8 |
| (d1) | 对角 $G$ 下 $RG^{-1}R=I$（$R=G^{1/2}$ 的有理例子） | 1 |
| (d2) | 非守恒整数 $B$：$\operatorname{tr}(BG^{-1}B^\top)=\|BR^{-1}\|_F^2$ | 1 |
| (e1) | 温度缩放：$\operatorname{tr}(B(\beta G)^{-1}B^\top)=\frac1\beta\operatorname{tr}(BG^{-1}B^\top)$，$\beta=3/2$ | 1 |
| (e2) | $\operatorname{tr}Q_0=\operatorname{tr}(R^{-1}B^\top BR^{-1})=\operatorname{tr}(BG^{-1}B^\top)$（v2 新增，对应 §2.6 的伴随接口） | 1 |
| (e3) | 部分约束最小范数解：$\|W_g\Pi_S\|^2<\|\|W_g\|\|^2$ iff $W_g\Pi_{S^\perp}\ne0$（两条断言：严格降低 / 不降低） | 2 |

$\tau\in\{0,\tfrac12,-\tfrac34,\tfrac25\}$。(d2) 用 $G=\mathrm{diag}(4,9)$、$B=\begin{pmatrix}3&1\\-2&5\end{pmatrix}$，两侧同为 $221/36$，验证 (R3) 的矩阵恒等式在非守恒 $B$ 上仍成立。(e3) 用 $d=1$、$G=I_2$、$B=[1\ 1]$（$S=\mathrm{span}\{e_1\}$，$1<2$）与 $B=[1\ 0]$（$W_g$ 在 $S^\perp$ 上为零，$1=1$）两个对照。

> **v2 数值增量说明。** (e1)–(e3) 是 v1 的 34 项之外的 4 项，分别对 #23 指出的 §3.2 温度口径、§2.6 伴随/迹恒等式、§4.3 部分支撑严格降低条件给出有限维代数核验。**这些都是矩阵恒等式的核验，不构成 (R4)/(R5) 的证明** —— (R4)/(R5) 的证明仍是 §2.5、§2.6 的符号论证。

复算命令（仓库根目录）：

```powershell
$env:OPENBLAS_NUM_THREADS = '1'; $env:OMP_NUM_THREADS = '1'; $env:MKL_NUM_THREADS = '1'
python -B research_materials/theory_work/noiseless_swarm/checks/check_rep_hs.py
```

(R1)、(R2)、(R4) 是符号恒等式，不做数值核验；数值只核 (R3)、(R5) 的有限维矩阵部分（含 (e2) 的迹恒等式）与守恒族、温度、部分支撑代数。

---

## 6. 给下游的常量与口径登记表

| 符号 | 取值/定义 | 依赖 | 使用者 |
| --- | --- | --- | --- |
| $\kappa_t$ | $e^{z_t^\top Gz_t}$ | $G$ | L1、C、D |
| $\nu_t$ | $\phi_t/\sqrt{\kappa_t}$，$\|\nu_t\|=1$ | $G$ | C、D |
| $P_t$ | $I-\nu_t\nu_t^*$（作用在 $\mathcal H$ 上，右乘） | $G$ | D 的 $Q_N$ 递推 |
| $W_g$ | $BR^{-1}\pi_1$，唯一（R4） | $B,G$ | 全部 |
| $\|W_g\|_{\mathrm{HS}}^2$ | $\operatorname{tr}(BG^{-1}B^\top)$ | $B,G$ | L1 预算上界 |
| 守恒族 | $d/[\beta(1-\tau^2)]$ | $d,\tau,\beta$ | B、C |
| $a_i$ | $r_i/\kappa_i$（单遍 source） | 轨道 | 显式 HS 求值式 |
| $Q_0$ | $\iota_1R^{-1}B^\top BR^{-1}\pi_1$，$\operatorname{tr}Q_0=\|W_g\|^2$ | $B,G$ | D |

---

## 7. 审稿清单（请逐项给出通过或首个缺口）

Director #25 已指派 @cobalt 为非作者审稿人。下列各项按 #23 的修点重写，请对照 **v2 SHA** 复查：

1. **§2.1 张量口径（#23 首处）**：v2 只保留限制内积，并把「归一化对称张量坐标」写成同一 $\mathrm{Sym}^m$ 上的另一组正交坐标、特征系数为 $w^{\mathbf a}/\sqrt{\mathbf a!}$。请确认这个改写准确，且**没有再写成「统一乘 $\sqrt{m!}$ 改特征」**。
2. **§2.5 唯一性的级数论证（#23 第二处）**：v2 用 $\lambda$ 为标量、$\|W\|(|\lambda|\|Rz\|)^m/\sqrt{m!}$ 的可和性给出紧区间绝对一致收敛，再按一元幂级数取系数；$m\ge2$ 的零化改用「多项式系数唯一 / 极化」。请确认这两步是否闭合。
3. **§2.6 伴随（#23 第三处）**：v2 改成复合伴随的代数反序 $W_g^*=\pi_1^*(R^{-1})^*B^*=\iota_1R^{-1}B^\top$，**明确不再依赖正定核的稠密性**；正定核只保证 $\phi$ 良定。请确认这个论证依据可接受。
4. **§3.2 温度笔误（#23 第四处）**：$C^\top(\beta G_\tau)C=\beta G_\tau$ 现写作「与 $\beta$ 无关」（原为「与 $\tau$ 无关」）。
5. **§4.3 部分支撑（#23 第五处）**：v2 写成「非唯一 iff $S\ne\mathcal H$；最小范数严格降低 iff $W_g\Pi_{S^\perp}\ne0$」。请确认这两个 iff 的量词。
6. **§4.5 新增（v2）**：正定核 $\ne$ 特征线性稠密，$\overline{\mathrm{span}}\{\phi(z)\}=\mathcal H$ 须单独证（对限制内积它确实成立，见 §2.5）。请确认这条边界不会与 L3 的静态覆盖论证冲突（L3 本身另立命题）。

审稿结论请写成「REP-HS v2：通过 / 首个缺口在第 X 节第 Y 步」并附提交 SHA。

---

## 8. 与快照的差异说明

本稿**未改动**任何原稿命题（REP-01/02/03、TAR-01/02/03、GEO-02/03/06/07、PRED-01、§3.6 的 HS 说明）的陈述或证明；§3 是逐式复核记录。相对快照的**新增**只有两处，均已标出：

- (R4) 唯一性命题（本轮新增，§2.5）：把快照 §1.3「同一线性目标的不同核表示」限定为「部分约束下的非唯一性」，并证明全空间表示唯一。这使 G0（对象一致）中的 $W_g$ 定义无歧义。
- (R5) 伴随公式与 $Q_0$ 的有限维化（本轮登记，§2.6）：为 D 线提供可直接引用的初始条件，本身不构成 D 的结论。

除此之外没有发现原稿需要更正之处。

### v2 相对 v1 的修订（全部来自 @cobalt #23）

| #23 指出的首处 | 位置 | v2 处理 |
| --- | --- | --- |
| 张量归一化表述 | §2.1 末段、§4.4 | 只保留限制内积；把归一化张量写成同一空间另一组坐标、系数 $w^{\mathbf a}/\sqrt{\mathbf a!}$；明确「换坐标不改核、改特征才改核」 |
| §2.5 级数收敛性 | §2.5 | 加入标量 $\lambda$、范数上界、紧区间绝对一致收敛、一元幂级数取系数；$m\ge2$ 零化改用多项式系数唯一与极化 |
| §2.6 伴随论证依据 | §2.6 | 改为复合伴随反序，删除「$\{\phi(z)\}$ 完全」这一依据；原一致性检查降级为旁证 |
| §3.2「与 $\tau$ 无关」 | §3.2 | 改为「与 $\beta$ 无关」 |
| §4.3 部分支撑条件 | §4.3 | 写出「非唯一 iff $S\ne\mathcal H$」「严格降低 iff $W_g\Pi_{S^\perp}\ne0$」两个 iff |
| （新增边界） | §4.5 | 正定核 $\ne$ 特征线性稠密；$\overline{\mathrm{span}}\{\phi(z)\}=\mathcal H$ 须单列命题 |

数值侧同步加 4 项（(e1)–(e3)，共 4 条断言），总数 34 → 38，全部通过。
