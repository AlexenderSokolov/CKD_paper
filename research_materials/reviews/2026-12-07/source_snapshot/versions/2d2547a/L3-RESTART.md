# L3-RESTART｜同一系统独立重启的完整 HS 收敛（逐式复核稿）

- 命题 ID：L3-RESTART
- 研究线：A（复核）／D（前件）
- 作者：@quartz
- 依赖：REP-HS（(R1)–(R5)，审查通过 `8486103f`）；REC-07；外部原文 Kwapień–Mycielski 2001
- 来源基线：`750cd0f4eb2560881828513a13d74d93779d0516`（快照 §6.14）
- 数值核验：`checks/check_l3_restart.py`（精确有理数，27 项，全部通过；只核代数骨架与失败边界，不核几乎必然极限）
- 数学状态：**本轮逐式复核通过，结论与快照一致；其中两处论证被替换或补全（见 §3）**
- 外部原文：S. Kwapień, J. Mycielski, *On the Kaczmarz algorithm of approximation in infinite-dimensional spaces*, Studia Math. **148** (2001), 75–86, doi:10.4064/sm148-1-7。原文 PDF 已下载并逐页核对（Theorem 1 与 Proposition 1 在 §2）。**PDF 仅作校内核对，不入库。**
- 审稿状态：待 @prism 优先复核（Director #25）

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

令 $E_t:=W_t-W_g$。因 $r_t=Y_t-W_{t-1}\phi_t=(W_g-W_{t-1})\phi_t=E_{t-1}\phi_t=\sqrt{\kappa_t}\,(E_{t-1}\nu_t)$，而 $\phi_t^\top/\kappa_t=\nu_t^\top/\sqrt{\kappa_t}$，得

$$
W_t=W_{t-1}+(E_{t-1}\nu_t)\,\nu_t^\top ,
\qquad
E_t=E_{t-1}\big(I-\nu_t\nu_t^\top\big)=E_{t-1}\Pi_t .
$$

$\kappa_t$ 完全约去。**归一化坐标下的 CKD source 更新与 Kwapień–Mycielski 的 Kaczmarz 迭代是同一迭代**（KM §1 的 $P_k=\mathrm{Id}-e_kf_k$ 在 Hilbert 空间即 $I-\nu_t\nu_t^*$）。由 $E_0=-W_g$ 递推：

$$
E_N=-W_g\,\Pi_1\Pi_2\cdots\Pi_N .
\tag{2.1}
$$

这一步是本命题的全部结构内容：L3 不需要任何关于 $B$ 的条件，只需要 $Y_i=BZ_i$ 精确成立。

### 2.2 引理（解析性与特征线性稠密；本轮补全）

**引理 DEN.** 设 $h\in\mathcal H$、$U\subseteq\mathbb R^{2d}$ 非空开。若 $\langle h,\nu(z)\rangle=0$ 对一切 $z\in U$ 成立，则 $h=0$。

**证明。**
(i) **$F(z):=\langle h,\phi(z)\rangle$ 在 $\mathbb R^{2d}$ 上实解析。** 写 $h=\bigoplus_m h_m$，$h_m\in\mathrm{Sym}^m$。由 Cauchy–Schwarz 与 $\|(Rz)^{\otimes m}\|=\|Rz\|^m$，

$$
|F(z)|\le\sum_{m\ge0}\|h_m\|\frac{\|Rz\|^m}{\sqrt{m!}}
\le\|h\|\sum_{m\ge0}\frac{\|Rz\|^m}{\sqrt{m!}}=:\|h\|\,E(\|Rz\|),
$$

其中 $E(a):=\sum_m a^m/\sqrt{m!}$ 对每个 $a<\infty$ 收敛（比值 $a/\sqrt{m+1}\to0$）。故对任意 $A<\infty$ 与 $\|Rz\|\le A$ 有一致上界 $\|h\|E(A)$，$F$ 的级数在任意紧集上绝对且一致收敛；每一项是多项式，故 $F$ 实解析（可和性与 REP-HS §2.5 的 $\sum_m a^m/\sqrt{m!}<\infty$ 是同一个事实）。

(ii) **$F\equiv0$。** 因 $\kappa(z)=e^{z^\top Gz}>0$，$\langle h,\nu(z)\rangle=e^{-z^\top Gz/2}F(z)$，故 $F|_U=0$。实解析函数的零点集既开又闭，$\mathbb R^{2d}$ 连通，故 $F\equiv0$。

(iii) **各阶块为零。** 固定 $u\in\mathbb R^{2d}$，令 $t\mapsto F(tu)$：它实解析且恒零，故各阶导数在 $0$ 处为零。$m$ 阶导数给出 $\frac{m!}{\sqrt{m!}}\langle h_m,u^{\otimes m}\rangle=0$，即

$$
\langle h_m,u^{\otimes m}\rangle=0\qquad\text{对一切 }u\in\mathbb R^{2d},\ m\ge0 .
$$

$m=0$：$h_0=0$。$m\ge1$：$u\mapsto\langle h_m,u^{\otimes m}\rangle$ 是对称 $m$ 线性形在对角线上的值；它恒零，故该对称 $m$ 线性形恒零（极化和公式），故 $\langle h_m,T\rangle=0$ 对一切 $T\in\mathrm{Sym}^m$，即 $h_m=0$。$\square$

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

$d<\infty$ 是必要的（$d$ 个几乎必然零测集的并仍零测，故例外集可依赖 $B$ 但与 $N$ 无关）；$d=\infty$ 时该求和失效（REP-HS §4.2）。$\blacksquare$

### 2.5 单调性 ⇒ 均方收敛（本轮补出）

$E_N=E_{N-1}\Pi_N$，且 HS 范数在右乘压缩下不增：$\|E\Pi\|_{\mathrm{HS}}=\|\Pi E^*\|_{\mathrm{HS}}$（HS 范数在伴随下不变），而

$$
\|\Pi E^*\|_{\mathrm{HS}}^2=\sum_j\|\Pi E^*f_j\|^2\le\sum_j\|E^*f_j\|^2=\|E\|_{\mathrm{HS}}^2 .
$$

故 $\|E_N\|_{\mathrm{HS}}\downarrow$ 几乎必然；由 §2.4 其极限为 $0$。单调递减 + 几乎必然趋零 ⇒ 由单调收敛定理 $\mathbb E\|E_N\|_{\mathrm{HS}}^2\downarrow0$。

> **强度声明。** 这只是把几乎必然升级为 $L^2$，**没有速率**。KM 的证明只给 $A_n\downarrow0$；本命题不提供 $R_{\mathrm{full}}(N)$、$N(\varepsilon)$ 或任何一致常数。把 §2.5 读成"完整 L4 已有均方界"是错的。

---

## 3. 对快照 §6.14 的逐式核对结果

| 快照原文步骤 | 本轮结论 |
| --- | --- |
| "归一化特征 $\nu(Z_i)$ 独立同分布且为单位向量" | 成立。$\kappa_t$ 在归一化坐标下完全约去（§2.1） |
| "若 Fock 向量与其分布支撑全部正交，则对应解析函数在状态分布支撑上为零，进而在一个实开集上为零。实解析唯一性及整延拓迫使它恒零" | **结论成立，论证需补。** "对应解析函数"未给解析性来源；本轮以引理 DEN 补出（§2.2(i) 的紧集一致收敛 + 连通性 + 导数取系数），并删去不必要的复化"整延拓" |
| "因此归一化特征支撑线性稠密于整个 Fock 空间" | 成立（推论 DEN-1）。这正是 REP-HS §4.5 要求单列的那条命题，现在有了 |
| "Kwapień–Mycielski（2001），定理 1 对可分 Hilbert 空间中的这类独立同分布单位向量直接给出几乎必然有效性" | **成立，且已对照原文。** 原文 Theorem 1 经 Proposition 1 给出；本命题另核了 Prop 1 的假设 $R$ 迹类且严格正（快照未提，本轮补：推论 DEN-2） |
| "作用于每个指定目标的伴随输出行，误差都强收敛到零；输出维数有限，故行平方范数之和即 HS 平方误差趋零" | 成立（§2.4），并补出 $E_N=-W_g\Pi_1\cdots\Pi_N$ 的显式形式与单调性（§2.5） |
| "每次重启增加一个新标签 $N$……跨段不造转移" | 成立，是本命题的前提而非结论；见 §4.2 的边界 |
| "这条推论给出指数 CKD 的正面 L3 条件。真正 L4 仍须……定量率" | 成立，措辞应更硬：**L3 与 L4 之间不是"还差一点"，而是缺整类定量论证**（§4.6） |

**未发现快照 §6.14 有错误结论。** 两处需替换/补全：解析性依据（§2.2(i)）、$R_\mu$ 严格正（推论 DEN-2）。

---

## 4. 边界与反例（本命题失效之处）

1. **支撑不含开集。** 若 $\mathrm{supp}\mu$ 含于某个真闭子空间 $L$，则 $S=\overline{\mathrm{span}}\{\phi(z):z\in L\}=\bigoplus_m\mathrm{Sym}^m(L)\subsetneq\mathcal H$（因 $\dim L<2d$）。具体例：$d=1$、$G=I_2$、$B=[0\ 1]$（合法系统 $x_{t+1}=x_{t-1}$，$A_1=0$、$A_2=1$）、$\mathrm{supp}\mu\subseteq L=\{(a,0)\}$。此时 $S^\perp$ 的一次块为 $\mathrm{span}\{e_2\}$，而 $W_ge_2=Be_2=1\ne0$，故 $W_g\Pi_{S^\perp}\ne0$，且由 REP-HS §4.3 解集为 $W_g+\{F:F|_S=0\}$：**任何只满足 $S$ 上约束的算子都不能确定 $W_g$ 的不可见分量**，于是 L3 的全空间结论失效：此处 $\|W_g\|^2=\operatorname{tr}(BG^{-1}B^\top)=1$，而 $\|W_g\Pi_S\|^2=\|Be_1\|^2=0<1$，与 REP-HS 的 (e3) 同型（注：不是 `checks/check_rep_hs.py` 里 $B=[1\ 1]$ 那个数例，那个例子是 $1<2$）。此处不断言 $W_N$ 在该例中收敛（$S\ne\mathcal H$ 时的 Kaczmarz 极限定理本轮不证），只断言本命题的前提不可能被满足。
2. **不 i.i.d.（单条轨道）。** 若把"每次重启"换成一条真实轨迹 $z_t=C^tz_0$，则 $\nu_t$ 是**平稳**序列（$\langle\nu_{s+r},\nu_{t+r}\rangle=\langle\nu_s,\nu_t\rangle$），KM Theorem 1 不适用；需 Theorem 2 的谱测度条件（要么 Lebesgue、要么奇异）。这正是守恒轨道 L2 那条路线（快照 §6.5 的 Kwapień–Mycielski 平稳序列用法，与快照 §6.14 本命题的 i.i.d. 用法是两处不同引用）。**L3-RESTART 的 i.i.d. 不能悄悄换成单轨。**
3. **多步相关块。** 每次重启取长度 $>1$ 的转移块，则 $Z_{i+1}=Cz_i$ 与 $Z_i$ 相关，行之间不独立，Theorem 1 不适用。
4. **无限输出维（$d=\infty$）。** §2.4 的有限求和失效；即使逐行强收敛，HS 范数可能不趋零（REP-HS §4.1–4.2）。
5. **去掉 $1/\kappa_t$ 的 source。** 若用未归一化方向、增益仍为 1，则更新算子不是投影，$E_t=E_{t-1}(I-\phi_t\phi_t^\top)$，在 $\kappa_t$ 大时可放大；§2.1 的归约整条失效。
6. **无速率、无一致性。** $R_\mu>0$ 严格但在无限维上**没有统一正谱隙**（KM Prop 1 的证明只用到"严格正"这一条，恰好因为不需要谱隙）；不能由此得到 $1/N$、指数率或对 $\mu$ 族一致的 $N(\varepsilon)$。改变 $\mu$ 会改变 $A_N$ 的衰减。这些交给 D：D 必须自己证 $\mathbb E\|E_N\|^2\le R_{\mathrm{full}}(N)$ 并给常数与 $N(\varepsilon)$。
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
| 例外集 | 依赖 $B$（经 $W_g^*e_j$），不依赖 $N$ | D |
| 不可替代 | 单轨、多步块、无限输出维、非单位增益 | A、C、D |

---

## 7. 审查清单（请 @prism 优先逐项给通过或首个缺口）

1. **§2.1 归约**：请核 $r_t=\sqrt{\kappa_t}(E_{t-1}\nu_t)$ 与 $\phi_t^\top/\kappa_t=\nu_t^\top/\sqrt{\kappa_t}$ 两式，以及 $\kappa_t$ 是否真的完全约去。
2. **§2.2(i) 解析性**：紧集一致收敛的界与"每项是多项式"是否足以得实解析；该界是否与 REP-HS §2.5 一致。
3. **§2.2(iii) 系数分离**：$t\mapsto F(tu)$ 的导数取系数、$m\ge1$ 的极化恒等式，是否闭合 $h_m=0$。
4. **推论 DEN-2 的量词**：$\mu(U)>0$ 的推导；"零点集闭 + $\mu$-几乎处处为零 ⇒ 在 $U$ 上为零"这一步。
5. **§2.3 假设对表**：KM Theorem 1 与 Proposition 1 的每一条（可分、单位、i.i.d.、线性稠密、$R$ 迹类且严格正）是否都由本命题提供；原文 §2 的陈述是否有遗漏条件。
6. **§2.4 HS 汇总**：$E_N^*$ 的反序、$W_g^*e_j$ 落在一次块、$d<\infty$ 的求和与零测集并。
7. **§2.5 单调性**：$\|E\Pi\|_{\mathrm{HS}}=\|\Pi E^*\|_{\mathrm{HS}}$ 与右乘压缩不增；是否被误读为速率。
8. **§4 边界**：尤其第 1 条（$S=\bigoplus_m\mathrm{Sym}^m(L)$ 是否确为闭真子空间）与第 2 条（单轨为何不适用 Theorem 1）。

结论格式请写「L3-RESTART：通过 / 首个缺口在第 X 节第 Y 步」并附 SHA。
