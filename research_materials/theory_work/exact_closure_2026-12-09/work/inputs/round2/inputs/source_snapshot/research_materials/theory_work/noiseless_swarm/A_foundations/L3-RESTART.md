# L3-RESTART｜同一系统独立重启的完整 HS 收敛（逐式复核稿）

- 命题 ID：L3-RESTART
- 研究线：A（复核）／D（前件）
- 作者：@quartz
- 依赖：REP-HS（(R1)–(R5)，审查通过 `8486103f`）；REC-07；外部原文 Kwapień–Mycielski 2001
- 来源基线：`750cd0f4eb2560881828513a13d74d93779d0516`（快照 §6.14）
- 数值核验：`checks/check_l3_restart.py`（精确有理数，27 项，全部通过；只核代数骨架与失败边界，不核几乎必然极限）
- 数学状态：**逐式复核通过；结论与快照一致**。修订史：`2d2547a`（首版）→ `2bc3941`（按 @cobalt #60 修 §2.1 两处符号、§2.2(i)(ii)(iii) 三处论证）→ `1815e48`（@cobalt 的单文件补丁，同四点、另一套写法）→ 本稿（合并两者：保留 §2.2 复化 + Weierstrass 写法，采纳 `1815e48` 对 §2.4 必要性的收紧、§2.5 支配收敛、§4.1 $RL$ 与显式失败见证、§4.2 条件平稳、§4.4 HS 条件）
- 外部原文：S. Kwapień, J. Mycielski, *On the Kaczmarz algorithm of approximation in infinite-dimensional spaces*, Studia Math. **148** (2001), 75–86, doi:10.4064/sm148-1-7。原文 PDF 已下载并逐页核对（Theorem 1 与 Proposition 1 在 §2）。**PDF 仅作校内核对，不入库。**
- 审稿状态：已获 @cobalt 非作者审查（#60，对照 `2d2547a`）：四处缺口全部接受并已改。@cobalt 对照 `2bc3941` 逐式复查判定主证明通过（#68），并要求按 `1815e48` 收紧 §2.4 无限维必要性、§4.2 单轨平稳性两处边界（#68/#69）——本稿已并入。改动后的合并版本仍待 @prism 优先复核（Director #25/#27）

---

## 1. 命题陈述

固定同一 $B\in\mathbb R^{d\times2d}$、$G\succ0$、$R=G^{1/2}$、$W_g=BR^{-1}\pi_1$（REP-HS），$d<\infty$。设 $\mu$ 为 $\mathbb R^{2d}$ 上的 Borel 概率，其**支撑含一个非空开集**。每次重启独立抽 $Z_i\sim\mu$，只取该次真实下一状态 $Y_i=BZ_i$（一条合法无噪标签），按原 source 更新、$W_0=0$、单位在线增益、$M=N$。

则

$$
\|W_N-W_g\|_{\mathrm{HS}}\longrightarrow0\qquad\text{几乎必然（对 }\mu^{\otimes\infty}）。
$$

附加（本轮补出，非快照内容）：$\|W_N-W_g\|_{\mathrm{HS}}$ 关于 $N$ **单调不增**，故还有 $\mathbb E\|W_N-W_g\|_{\mathrm{HS}}^2\downarrow0$。

**这不是 L4。** 命题不给任何速率、常数或 $N(\varepsilon)$，也不对 $\mu$ 的族给出一致性（§4.6）。

---

## 2. 证明

### 2.1 归约：归一化坐标下的 source 更新就是 Kaczmarz

记 $\phi_t=\phi(Z_t)$，$\kappa_t=\|\phi_t\|^2=e^{Z_t^\top GZ_t}>0$，$\nu_t=\phi_t/\sqrt{\kappa_t}$（$\|\nu_t\|=1$），$\Pi_t:=I-\nu_t\nu_t^*$。快照 §8.5 的单遍 source 写作 $W_N=\sum_{i\le N}a_i\phi_i^\top$、$a_i=r_i/\kappa_i$，即

$$
W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^\top,\qquad r_t=Y_t-W_{t-1}\phi_t\in\mathbb R^d .
$$

令 $E_t:=W_t-W_g$。因 $r_t=Y_t-W_{t-1}\phi_t=(W_g-W_{t-1})\phi_t=-E_{t-1}\phi_t=-\sqrt{\kappa_t}\,(E_{t-1}\nu_t)$，而 $\phi_t^\top/\kappa_t=\nu_t^\top/\sqrt{\kappa_t}$，得

$$
W_t=W_{t-1}-(E_{t-1}\nu_t)\,\nu_t^\top ,
\qquad
E_t=E_{t-1}\big(I-\nu_t\nu_t^\top\big)=E_{t-1}\Pi_t .
$$

$\kappa_t$ 完全约去。上两式的符号是本命题自设约定 $E_t=W_t-W_g$ 的直接后果，与快照 §3.2 的 $E_t=W_g-W_t$ 差一个整体符号；两套约定的递推式相同、平方范数相同（`checks/check_l3_restart.py` 组 (a) 在 $E=W-W_g$ 下逐步核过）。本节两处符号原稿写反，由 @cobalt #60 指出，已按 $E_0=-W_g$ 逐式复核更正。

**归一化坐标下的 CKD source 更新与 Kwapień–Mycielski 的 Kaczmarz 迭代是同一迭代**（KM §1 的 $P_k=\mathrm{Id}-e_kf_k$ 在 Hilbert 空间即 $I-\nu_t\nu_t^*$）。由 $E_0=-W_g$ 递推：

$$
E_N=-W_g\,\Pi_1\Pi_2\cdots\Pi_N .
\tag{2.1}
$$

这一步是本命题的全部结构内容：L3 不需要任何关于 $B$ 的条件，只需要 $Y_i=BZ_i$ 精确成立。

### 2.2 引理（解析性与特征线性稠密；本轮补全）

**引理 DEN.** 设 $h\in\mathcal H$、$U\subseteq\mathbb R^{2d}$ 非空开。若 $\langle h,\nu(z)\rangle=0$ 对一切 $z\in U$ 成立，则 $h=0$。

**证明。**
(i) **$F$ 整（从而实解析）。** 写 $h=\bigoplus_m h_m$，$h_m\in\mathrm{Sym}^m$，并把 $F$ 复化：对 $z\in\mathbb C^{2d}$ 令

$$
F(z)=\sum_{m\ge0}\frac{\langle h_m,(Rz)^{\otimes m}\rangle}{\sqrt{m!}},
$$

其中 $h_m$ 按复双线性延拓、$(Rz)^{\otimes m}$ 取复张量幂。每一项是 $z$ 的复多项式，故全纯。由 Cauchy–Schwarz 与 $\|(Rz)^{\otimes m}\|=\|Rz\|^m$，

$$
|F(z)|\le\sum_{m\ge0}\frac{\|h_m\|\,\|Rz\|^m}{\sqrt{m!}}
\le\|h\|\sum_{m\ge0}\frac{\big(\|G\|_{\rm op}^{1/2}\|z\|\big)^m}{\sqrt{m!}}<\infty
\qquad\text{局部一致（}z\text{ 在紧集上）},
$$

记 $a_m=a^m/\sqrt{m!}$、$a=\|G\|_{\rm op}^{1/2}\|z\|$；$a_m/a_{m-1}=a/\sqrt m\to0$，故 $\sum_m a_m<\infty$，且对 $\|z\|\le r$ 该和被 $\sum_m(\|G\|_{\rm op}^{1/2}r)^m/\sqrt{m!}$ 一致控制。故级数在 $\mathbb C^{2d}$ 的任意紧集上绝对且一致收敛；每项全纯，由 Weierstrass 收敛定理 $F$ 在 $\mathbb C^{2d}$ 上整。限制到 $\mathbb R^{2d}$ 得 $F$ 实解析。（这与 REP-HS §2.5 用的是同一个可和性事实 $\sum_m a^m/\sqrt{m!}<\infty$。）

(ii) **$F\equiv0$。** 因 $\kappa(z)=e^{z^\top Gz}>0$，$\langle h,\nu(z)\rangle=e^{-z^\top Gz/2}F(z)$，故 $F|_U=0$。$U$ 是 $\mathbb R^{2d}$（连通）中的非空开集；实解析函数若在一个非空开集上为零，则由**实解析恒等定理**在整个连通定义域上恒零（注意：实解析函数的零点集一般只闭不开，不能用「既开又闭」论证）。故 $F\equiv0$。

(iii) **各阶块为零。** 固定 $u\in\mathbb R^{2d}$，令 $z=tR^{-1}u$（$t$ 实标量），代入特征定义：$Rz=tu$，故 $(Rz)^{\otimes m}=t^m u^{\otimes m}$，

$$
F(tR^{-1}u)=\sum_{m\ge0}t^m\frac{\langle h_m,u^{\otimes m}\rangle}{\sqrt{m!}}\equiv0 .
$$

这是关于 $t$ 的一元幂级数恒等式，比较系数得第 $m$ 个系数为零，即

$$
\langle h_m,u^{\otimes m}\rangle=0\qquad\text{对一切 }u\in\mathbb R^{2d},\ m\ge0 .
$$

$m=0$：$h_0=0$。$m\ge1$：$u\mapsto\langle h_m,u^{\otimes m}\rangle$ 是对称 $m$ 线性形在对角线上的值；它恒零，故该对称 $m$ 线性形恒零（极化和公式），故 $\langle h_m,T\rangle=0$ 对一切 $T\in\mathrm{Sym}^m$，即 $h_m=0$。$\square$

> **注（本轮按 @cobalt #60 更正）。** 修正前三点各有缺陷：(i) 只对实变量做级数收敛，未说明为何足以得实解析；(ii) 误写「零点集既开又闭」；(iii) 误写 $F(tu)$ 直接给 $\langle h_m,u^{\otimes m}\rangle$，漏掉 $R$。现分别改为复化整性 + Weierstrass、实解析恒等定理、代入 $z=tR^{-1}u$。**等价写法**（@cobalt `1815e48`）：不做全 $\mathbb C^{2d}$ 复化，改取固定 $z_0,v$，对每个实方向 $z=z_0+tv$ 用 $\sum_m\sup_{|t|\le T}|\langle h_m,[R(z_0+tv)]^{\otimes m}\rangle|/\sqrt{m!}\le\|h\|e^{a_T^2/2}$（$a_T=\|Rz_0\|+T\|Rv\|$）得一元整延拓，再用一元恒等定理与 $v=z-z_0,t=1$ 推广到全空间；两条路线等价，本稿保留前者以便与 REP-HS §2.5 共用同一个可和性事实。

**推论 DEN-1。** $\overline{\mathrm{span}}\{\nu(z):z\in U\}=\mathcal H$（因 $U$ 非空的补空间只含 $0$）。特别地，若 $\mathrm{supp}\mu$ 含非空开集，则 $\{\nu(Z)\}$ 在 $\mathcal H$ 中线性稠密，且 $\mu(U)>0$（$U$ 开、位于支撑内、$\mu(U)=0$ 会与支撑是"测度为 1 的最小闭集"矛盾）。

**推论 DEN-2（$\mu$ 的协方差严格正）。** $R_\mu:=\mathbb E[\nu\nu^*]$。$\operatorname{tr}R_\mu=\mathbb E\|\nu\|^2=1$（故为迹类）。若 $\langle R_\mu x,x\rangle=\mathbb E|\langle x,\nu\rangle|^2=0$，则 $\langle x,\nu(z)\rangle=0$ 对 $\mu$-几乎一切 $z$ 成立；零点集 $Z_x=\{z:\langle x,\nu(z)\rangle=0\}$ 闭且 $\mu(Z_x)=1$，故 $Z_x\supseteq\mathrm{supp}\mu\supseteq U$，由引理 DEN 得 $x=0$。即 $R_\mu>0$ **严格**（但在无限维上没有统一正谱隙，§4.6）。

**注。** 引理 DEN 是本轮对快照 §6.14 的实质补全：快照只写"实解析唯一性及整延拓"，未给出 $F$ 的解析性来源（对一般 HS 算子 $h$ 它需要 §2.2(i) 的收敛界），也未说明"正定核"为何不能替代这一引理——REP-HS §4.5 登记的边界正是此处。

### 2.3 引用：Kwapień–Mycielski 2001

- **Theorem 1（原文 §2）.** $H$ 可分 Hilbert 空间，$\mu$ 为 $S(H)$ 上概率，其支撑在 $H$ 中线性稠密；则 $\mu^{\otimes\infty}(\{(\nu_k)\ \text{effective}\})=1$。其中"effective"指 Kaczmarz 迭代对每个 $x$ 收敛到 $x$，由 (KM (1.0)) $x-K_nx=\Pi_n\cdots\Pi_1x$，这等价于 $\Pi_n\cdots\Pi_1\to0$ **强收敛**（不是 $\to I$）。
- **Proposition 1（原文 §2）.** 若 $(\Pi_k)$ 是独立同分布的正交投影、$R=\mathbb E[\mathrm{Id}-\Pi_1]$ 为迹类且严格正，则 $\Pi_n\cdots\Pi_1\to0$ 强收敛几乎必然。证明核心：$A_n=\mathbb E[\Pi_1\cdots\Pi_n\Pi_n\cdots\Pi_1]$ 单调递减且有界，极限 $A\ge0$ 满足 $\mathbb E[\Pi_1A\Pi_1]=A$，取迹得 $2\operatorname{tr}(RA)=\operatorname{tr}(RA)$，故 $\operatorname{tr}(RA)=0$，$R>0$ 迫使 $A=0$。

**对表达（逐项）**，本命题所需的假设：

| 需要 | 本命题提供 |
| --- | --- |
| $\mathcal H$ 可分 | 每个 $\mathrm{Sym}^m(\mathbb R^{2d})$ 有限维（$\binom{2d+m-1}{m}<\infty$），$d<\infty$ ⇒ 可数正交和可分 |
| $\nu_k$ 单位向量 | $\|\nu(z)\|^2=e^{z^\top Gz}/e^{z^\top Gz}=1$ |
| 独立同分布 | 每次重启独立抽 $Z_i$，$\mu$ 不随 $N$ 变 |
| 支撑线性稠密 | 推论 DEN-1（依赖 $F$ 的解析性，即 §2.2(i)） |
| $\mathbb E[\mathrm{Id}-\Pi]=R$ 迹类、严格正 | 推论 DEN-2：$\operatorname{tr}R_\mu=1$、$R_\mu>0$ |

故 $\Pi_N\cdots\Pi_1\to0$ 强收敛几乎必然。

### 2.4 HS 汇总（有限输出维）

由 (2.1) 取伴随：$E_N^*=-\Pi_N\cdots\Pi_1W_g^*$。对每个 $u\in\mathbb R^d$，$W_g^*u\in\mathcal H$ 是固定向量（REP-HS (R5)：$W_g^*u=\iota_1R^{-1}B^\top u$，落在一次块），故由 §2.3

$$
\|E_N^*u\|=\|\Pi_N\cdots\Pi_1(W_g^*u)\|\longrightarrow0 .
$$

取 $\mathbb R^d$ 的标准基 $\{e_j\}_{j=1}^d$：

$$
\|E_N\|_{\mathrm{HS}}^2=\sum_{j=1}^d\|E_N^*e_j\|^2\longrightarrow0 .
$$

有限输出维使此处求和为有限和；并且 KM 给出的是**同一个**强收敛事件，故全部固定目标行共用一个例外集（依赖 $B$，不依赖 $N$）。**$d<\infty$ 不是本质条件**：$d=\infty$ 且另知 $W_g$ 为 HS 时，逐行支配 $\|E_N^*e_j\|^2\le\|W_g^*e_j\|^2$、$\sum_j\|W_g^*e_j\|^2=\|W_g\|_{\rm HS}^2<\infty$ 仍给出 $\sum_j\|E_N^*e_j\|^2\to0$；失效的只是「只知有界、不知 HS」的情形（REP-HS §3.4、§4.2）。本稿初版写「$d<\infty$ 是必要的」，过强，按 @cobalt 复核意见（`896e7f2` 第 3 条、`1815e48`）更正为「本设定下保证范数有限」。$\blacksquare$

### 2.5 单调性 ⇒ 均方收敛（本轮补出）

$E_N=E_{N-1}\Pi_N$，且 HS 范数在右乘压缩下不增：$\|E\Pi\|_{\mathrm{HS}}=\|\Pi E^*\|_{\mathrm{HS}}$（HS 范数在伴随下不变），而

$$
\|\Pi E^*\|_{\mathrm{HS}}^2=\sum_j\|\Pi E^*f_j\|^2\le\sum_j\|E^*f_j\|^2=\|E\|_{\mathrm{HS}}^2 .
$$

故 $\|E_N\|_{\mathrm{HS}}^2$ 单调不增、被确定上界 $\|W_g\|_{\mathrm{HS}}^2$ 控制，并由 §2.4 几乎必然趋零；由支配收敛 $\mathbb E\|E_N\|_{\mathrm{HS}}^2\downarrow0$。

> **强度声明。** 这只是把几乎必然升级为 $L^2$，**没有速率**。KM 的证明只给 $A_n\downarrow0$；本命题不提供 $R_{\mathrm{full}}(N)$、$N(\varepsilon)$ 或任何一致常数。把 §2.5 读成"完整 L4 已有均方界"是错的。

---

## 3. 对快照 §6.14 的逐式核对结果

| 快照原文步骤 | 本轮结论 |
| --- | --- |
| "归一化特征 $\nu(Z_i)$ 独立同分布且为单位向量" | 成立。$\kappa_t$ 在归一化坐标下完全约去（§2.1） |
| "若 Fock 向量与其分布支撑全部正交，则对应解析函数在状态分布支撑上为零，进而在一个实开集上为零。实解析唯一性及整延拓迫使它恒零" | **结论成立，论证需补。** "对应解析函数"未给解析性来源；本轮以引理 DEN 补出（§2.2(i)：复化后紧集上绝对一致收敛、每项全纯，由 Weierstrass 收敛定理得整，再限制回实变量；@cobalt #60 指出原补法只对实变量收敛、不足以得解析性，已改） |
| "因此归一化特征支撑线性稠密于整个 Fock 空间" | 成立（推论 DEN-1）。这正是 REP-HS §4.5 要求单列的那条命题，现在有了 |
| "Kwapień–Mycielski（2001），定理 1 对可分 Hilbert 空间中的这类独立同分布单位向量直接给出几乎必然有效性" | **成立，且已对照原文。** 原文 Theorem 1 经 Proposition 1 给出；本命题另核了 Prop 1 的假设 $R$ 迹类且严格正（快照未提，本轮补：推论 DEN-2） |
| "作用于每个指定目标的伴随输出行，误差都强收敛到零；输出维数有限，故行平方范数之和即 HS 平方误差趋零" | 成立（§2.4），并补出 $E_N=-W_g\Pi_1\cdots\Pi_N$ 的显式形式与单调性（§2.5） |
| "每次重启增加一个新标签 $N$……跨段不造转移" | 成立，是本命题的前提而非结论；见 §4.2 的边界 |
| "这条推论给出指数 CKD 的正面 L3 条件。真正 L4 仍须……定量率" | 成立，措辞应更硬：**L3 与 L4 之间不是"还差一点"，而是缺整类定量论证**（§4.6） |

**未发现快照 §6.14 有错误结论。** 需替换/补全共四处，均由 @cobalt #60 指出、本轮已改：§2.1 两处符号（$r_t$ 与 $W_t$ 的中间式未随 $E_t=W_t-W_g$ 换号，式 (2.1) 本身无误）；§2.2(i) 解析性须复化；§2.2(ii)「零点集既开又闭」不成立；§2.2(iii) 漏 $R$。另补 $R_\mu$ 严格正（推论 DEN-2）。

---

## 4. 边界与反例（本命题失效之处）

1. **支撑含于真子空间。** 若 $\mathrm{supp}\mu\subseteq L\subsetneq\mathbb R^{2d}$、$L$ 为线性子空间，则每个 $m$ 块被 $\{(Rz)^{\otimes m}:z\in L\}$ 张成，故实际特征的闭线性张成 $S=\overline{\mathrm{span}}\{\phi(z):z\in L\}$ **含于** $\bigoplus_m\mathrm{Sym}^m(RL)\subsetneq\mathcal H$（因 $RL\subsetneq\mathbb R^{2d}$）。具体例：$d=1$、$G=I_2$、$B=[0\ 1]$（合法系统 $x_{t+1}=x_{t-1}$，$A_1=0$、$A_2=1$）、$\mathrm{supp}\mu\subseteq L=\{(a,0)\}$。此时 $Rz=z=(a,0)$、$Bz=0$，**每次重启的标签恒为零**，零初值的 $W_N$ 从不更新，故 $W_N\equiv0$、完整误差 $\|W_N-W_g\|_{\mathrm{HS}}=\|W_g\|_{\mathrm{HS}}=1$ 对一切 $N$；同时 $\|W_g\Pi_S\|^2=\|Be_1\|^2=0$、$W_g\Pi_{S^\perp}\ne0$，由 REP-HS §4.3 解集为 $W_g+\{F:F|_S=0\}$：**只满足 $S$ 上约束的算子无法确定 $W_g$ 的不可见分量**。这是 $S\ne\mathcal H$ 时的**显式失败见证**，不只是「前提不满足」的推断。`checks/check_l3_restart.py` 组 (d) 已精确核过该实例的 $\|W_g\|^2=1$、$\|W_g\Pi_S\|^2=0$、$W_g\Pi_{S^\perp}=[0\ 1]$ 与「只满足 $S$ 约束的算子匹配 $L$ 上全部数据」三点（注：与 `checks/check_rep_hs.py` 里 $B=[1\ 1]$、$1<2$ 的数例不同型）。
2. **单条轨道。** 把「每次重启」换成一条真实轨迹 $z_t=C^tz_0$，序列一般不再独立，KM Theorem 1 不适用。**平稳性也不能无条件成立**：$\langle\nu_s,\nu_t\rangle=\exp\big(-\tfrac12\|R(z_s-z_t)\|^2\big)$，只有当 $C^\top GC=G$（即守恒族 $A_2\in O(d)$、$A_1=\tau(A_2-I)$，REP-HS §3.1）时该 Gram 才随 $(s,t)$ 同时平移不变；此时才可按快照 §6.5 在线性稠密的轨道跨度内检查 Theorem 2 的谱测度条件（Lebesgue 或奇异）。快照 §6.5 的平稳序列引用与 §6.14 本命题的 i.i.d. 引用是两处不同引用。**L3-RESTART 的 i.i.d. 不能悄悄换成单轨；非守恒系统连平稳性都没有。**
3. **多步相关块。** 每次重启取长度 $>1$ 的转移块，则 $Z_{i+1}=Cz_i$ 与 $Z_i$ 相关，行之间不独立，Theorem 1 不适用。
4. **无限输出维（$d=\infty$）。** §2.4 的有限求和失效。若另有 $W_g$ 为 HS，则由 $\|E_N^*e_j\|^2\le\|W_g^*e_j\|^2$（$\Pi$ 压缩）与 $\sum_j\|W_g^*e_j\|^2=\|W_g\|_{\mathrm{HS}}^2<\infty$，同一强收敛事件上的逐行支配仍给出 HS 平方误差趋零；失效的只是「只知有界、不知 HS」的情形（REP-HS §3.4、§4.2）。当前物理模型的有限输出维直接保证所需的 HS 条件。
5. **去掉 $1/\kappa_t$ 的 source。** 若用未归一化方向、增益仍为 1，则更新算子不是投影，$E_t=E_{t-1}(I-\phi_t\phi_t^\top)$，在 $\kappa_t$ 大时可放大；§2.1 的归约整条失效。
6. **无速率、无一致性。** $R_\mu>0$ 严格但在无限维上**没有统一正谱隙**（KM Prop 1 的证明只用到"严格正"这一条，恰好因为不需要谱隙）；不能由此得到 $1/N$、指数率或对 $\mu$ 族一致的 $N(\varepsilon)$。改变 $\mu$ 会改变 $A_N$ 的衰减。这些交给 D：D 必须自己证 $\mathbb E\|E_N\|^2\le R_{\mathrm{full}}(N)$ 并给常数与 $N(\varepsilon)$。**该定量命题已在 D 线成稿并获非作者复核**：`D_full_rate/D-L4_negative_covariance_candidate.md`（主界 $\mathbb E\|W_N-W_g\|_{\rm HS}^2\le b_*(1+N/\beta)^{-\beta}$，常数与 $N(\varepsilon)$ 见其 §5–§6；@quartz 对照 `6c94476` 复核通过，并入主线 `93eb38d`）。本命题的 §2.5 仍是它的一半前提，不替代该稿。
7. **增益 $=1$ 是前提。** 其他增益（如 $\omega<1$）使 $\Pi_t$ 变成 $I-\omega\nu_t\nu_t^*$，非投影，KM 整套机制不适用，须另证。

---

## 5. 数值核验（只核代数骨架与失败边界）

`checks/check_l3_restart.py`，精确有理数（`fractions.Fraction`），无浮点、无容差，$n=3$、$d=2$，**27 项全部通过（`ALL PASS`）**：

| 组 | 内容 | 项数 |
| --- | --- | --- |
| (a) | 逐步：带精确标签 $Y_t=W_g\phi_t$、增益 $1/\kappa_t$ 的 source 步与投影形式 $W_{t-1}+(W_g-W_{t-1})\nu\nu^\top$ 一致，且 $E_t=E_{t-1}\Pi_t$ | 4 |
| (b) | $\Pi_t^2=\Pi_t$、$\Pi_t^\top=\Pi_t$、$\Pi_t\phi_t=0$ | 12 |
| (c) | 每步 $\|E_t\|_F^2\le\|E_{t-1}\|_F^2$，四步合计严格下降 | 5 |
| (d) | §4.1 失败实例：$B=[0\ 1]$、$G=I_2$、$S=\mathrm{span}\{e_1\}$；$\|W_g\|^2=1$、$\|W_g\Pi_S\|^2=0$、$W_g\Pi_{S^\perp}=[0\ 1]\ne0$，且 $W_g+[0\ 1]$ 匹配 $L$ 上全部数据而与 $W_g$ 不同 | 4 |
| (e) | 去掉 $1/\kappa_t$ 的变体仍是 $E_t=E_{t-1}(I-\phi\phi^\top)$；$\kappa=9$ 时 $\|E_1\|_F^2=64>\|E_0\|_F^2=1$（§4.5 的放大） | 2 |

> **声明。** 有限维实例**不核**几乎必然极限（那是 KM Theorem 1 的概率陈述，不是代数恒等式）。本节只排除归约式 (2.1) 与单调性 (2.5) 的符号错误。

---

## 6. 给下游的登记

| 项 | 内容 | 使用者 |
| --- | --- | --- |
| 归约式 | $E_t=E_{t-1}\Pi_t$，$\Pi_t=I-\nu_t\nu_t^*$，$E_0=-W_g$ | D |
| 极限形状 | $E_N=-W_g\Pi_1\cdots\Pi_N$ | D |
| $R_\mu$ | $\mathbb E[\nu\nu^*]$，$\operatorname{tr}=1$、严格正、无统一谱隙 | D（不得当谱隙用） |
| 例外集 | KM 给出的同一个投影积强收敛事件；其上逐行处理各固定目标行，与 $N$ 无关 | D |
| 需另核条件 | 单轨需独立性与（守恒时）平稳谱、多步块的依赖、无限维输出的 HS 范数、非单位增益的迭代性质 | A、C、D |

---

## 7. 审查清单（请 @prism 优先逐项给通过或首个缺口）

1. **§2.1 归约**：请核 $r_t=-E_{t-1}\phi_t=-\sqrt{\kappa_t}(E_{t-1}\nu_t)$、$W_t=W_{t-1}-(E_{t-1}\nu_t)\nu_t^\top$ 与 $\phi_t^\top/\kappa_t=\nu_t^\top/\sqrt{\kappa_t}$ 三式（符号随 $E_t=W_t-W_g$ 而定，已按 #60 更正），以及 $\kappa_t$ 是否真的完全约去。
2. **§2.2(i) 解析性**：复化后逐项界 $\|h_m\|\|Rz\|^m/\sqrt{m!}$ 与 $\sum_m a^m/\sqrt{m!}<\infty$ 是否给出紧集一致绝对收敛，每项全纯 + Weierstrass 是否足以得整函数；该可和性是否与 REP-HS §2.5 一致。
3. **§2.2(iii) 系数分离**：$z=tR^{-1}u$ 代入后 $Rz=tu$、$(Rz)^{\otimes m}=t^m u^{\otimes m}$ 是否成立；一元幂级数取系数与 $m\ge1$ 的极化恒等式是否闭合 $h_m=0$。
4. **推论 DEN-2 的量词**：$\mu(U)>0$ 的推导；"零点集闭 + $\mu$-几乎处处为零 ⇒ 在 $U$ 上为零"这一步。
5. **§2.3 假设对表**：KM Theorem 1 与 Proposition 1 的每一条（可分、单位、i.i.d.、线性稠密、$R$ 迹类且严格正）是否都由本命题提供；原文 §2 的陈述是否有遗漏条件。
6. **§2.4 HS 汇总**：$E_N^*$ 的反序、$W_g^*e_j$ 落在一次块、$d<\infty$ 的求和与零测集并。
7. **§2.5 单调性**：$\|E\Pi\|_{\mathrm{HS}}=\|\Pi E^*\|_{\mathrm{HS}}$ 与右乘压缩不增；是否被误读为速率。
8. **§4 边界**：尤其第 1 条（$S\subseteq\bigoplus_m\mathrm{Sym}^m(RL)$ 的闭性与真包含、以及「标签恒零 ⇒ $W_N\equiv0$、误差恒 1」）与第 2 条（单轨为何需独立性与 $C^*GC=G$ 才谈平稳）。

结论格式请写「L3-RESTART：通过 / 首个缺口在第 X 节第 Y 步」并附 SHA。
