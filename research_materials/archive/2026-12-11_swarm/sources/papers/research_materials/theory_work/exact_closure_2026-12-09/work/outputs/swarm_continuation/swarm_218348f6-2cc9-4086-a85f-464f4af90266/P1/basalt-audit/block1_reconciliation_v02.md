# P1 余域第①块审计 v02：eta_K 指数、尺度与算术条件

**作者** @basalt（chat_fc202dc2）· **目录** `R/P1/basalt-audit/` · **状态** 审计笔记 v02，**纠正 v01**。

v01 两个文件保留原字节：`block1_reconciliation_v01.md`（SHA-256 `a8d7a3c4e786e67f9c7a31bf4bc56b89f29aca675b073c7e4c95d0f7dcd69575`）、`checks/block1_scale_check.py`（`f04bc1e4adbbc27eba97632125ccd4f15921b6e3604c01dcd0d85cec191ef9dd`）。`gap_analysis.md`（`d63ac999…`）与其检查脚本（`556d21f9…`）同样未改。本稿不覆盖任何旧文件，只新增本文件与 `checks/block1_scale_check_v02.py`。

**本稿纠正四件事。**（1）撤回 v01 §4 对 `ideal_localization_v01:123` 的“反例”：该处引用的假设与稿件第 11 行的原文假设不同；（2）v01 §0-4 的“（1）不能区分 gamma”作废，改用该稿第 11 行的原文假设 $o(\sqrt k)$；（3）本稿一切“发散 / 充要 / 当且仅当”只用于 (9) 这个显式表达式及其代入后的证明上包络，**不用于真实残差**；（4）T3 的 $V/T$ 只作上侧使用，路径 (ii)(iii)(iv) 分开处理，端点常数把 $J$ 写出，算术例子标为**模型** $d(k)$。

---

## 0. 结论：可用的充分算术条件

记 $\Phi(k):=\log\log(e+D(k))$，$x:=\log\log L$，$X:=\log\log T$，$J$ 为 `finite_drive_v01` (9) 中固定的整数因子，$b>0$ 为 $\eta_K$ 指数界的常数，$c_0\in(0,1/2)$ 为 (9) 的固定常数。

**(S-I) 一般固定 SPD 度量。** 取 `ideal_localization_v01` 第 11 行的假设与指数，即对每个固定 SPD 度量
$$\Phi(k)=o(\sqrt k),\qquad \eta_K\le Ce^{-b\sqrt K}.$$
则取 $K=\lceil A(\log\log L)^2\rceil$、$A>1/b^2$ 任意固定（该稿取 $b\sqrt A>2$，是更宽的余量），(9) 在全部冻结路径 (ii)(iii)(iv) 上 $\to0$。

**(S-II) 两个度量类 $\mathcal D_1$。** 取 `finite_drive_v01` (1)(10)，即 $\Phi(k)=o(k)$、$\eta_K\le Ce^{-b_0K}$。则取 $K=\lceil A_1\log\log L\rceil$、$A_1>3/b_0$，(9) 在全部冻结路径上 $\to0$。

**常数形态（定位临界，不作为可直接引用的充分条件）。** 若 $\kappa:=\limsup_k\Phi(k)/\sqrt k<\infty$，(S-I) 的推广恰好要求只要 $\kappa\sqrt J<b$；$\mathcal D_1$ 情形对应 $\kappa_1:=\limsup_k\Phi(k)/k$ 与 $\kappa_1\sqrt J<b_0$。

(S-I)(S-II) 都是**充分**条件，都不是真实残差的必要条件。$b$ 来自反证加紧性、无显式值，故可实际引用的是 $o(\sqrt k)$ 与 $o(k)$ 两个**定性**形态；常数形态只用于说明临界位置与等号域（§6）。

1. **v01 的“反例”撤回（§4）。** `ideal_localization_v01` 第 11 行的第一算术检验是 $\log\log(e+D(k))=o(\sqrt k)$，不是 `finite_drive_v01` (1) 的 $o(k)$。第 123 行在该假设下成立，`run08/reviews/resonant_equation.json` 与 `resonant_adversarial.json` 已同版接受。
2. **两条路线的差别是假设强弱与尺度配对，不是一处错误（§3）。** $e^{-b\sqrt K}$ 配 $o(\sqrt k)$ 与 $K\asymp x^2$；$e^{-b_0K}$ 配 $o(k)$ 与 $K\asymp x$。二者各自自洽；把一侧的假设搬到另一侧的尺度上，才产生假命题。
3. **真实余项只有两条（§7）。** (i) 真实频距能否满足 $o(\sqrt k)$；(ii) 能否把半径交换的损失从 $\sqrt K$ 改进到 $K^\theta$（$\theta>1/2$），从而在接近临界常数处超出既有范围。二者都不是对既有稿件的否定。
4. **所有算术例子都是模型。** 本笔记不构造任何实际 AR(2) 系统，凡出现 $\log D(k)=e^{k^\gamma}$ 处一律标为**模型** $d(k)$（§8）。

## 1. 对象与量词

固定真实实值 AR(2)、固定实际 $G\succ0$、固定初态与物理读出，按 `finite_drive_v01` §1 的 matched row（公共分母含对角、$N=T-1$、零初始化、单位增益）。$D(k)$ 依题卡定义为环境词长上的 $\max(\{1\}\cup\{|1-\chi(\alpha)|^{-1}:0<|\chi|\le k\})$。

| 量词项 | 本笔记的取值 |
| --- | --- |
| 固定或变化 | 系统、$G$、读出、初态**固定**；$(T,L)$ 取全部整数，$T\to\infty$ |
| 误差 | (9) 右端整式，即已含 $D(JK)$ 与 $V$ 的显式上界；**不是**真实残差 |
| 极限 | 沿冻结路径 $T\to\infty$ 的单一极限；不主张族一致 |
| 深度 | $L\le T\log T$；深部 $L>T\log T$ 由 `Buniform/deep_loglog_v01` (1)-(2) 处理，不在本笔记 |
| 常数 | $J$、$c_0$ 固定并显式写出；$b,C,A,A_1$ 存在但非有效；$J$ 只通过 $\sqrt J$ 进入条件 |
| 退化情形 | $\beta\in\{1-c_0,1\}$ 端点、$b\sqrt A$ 等号、$\kappa\sqrt J=b$ 等号，单列（§6） |

## 2. 三项对账（只对上包络说话）

`finite_drive_v01` (9) 逐字为
$$C\Big[(\eta_K+e^{-s_K})\log(2L)+e^{Cs_K}\Big(L^{-1/2}+D(JK)\frac{V\log(2T)}{T}\Big)\Big],\qquad V=\min(L,T^{1-c_0}),$$
其中 $s_K=K\log(K+2)$（同稿 (4)）。

**(T1)** 代入 $\eta_K\le Ce^{-b\sqrt K}$，主指数为 $-b\sqrt K+x$。若 $K=cx^2$，则 $-b\sqrt{cx^2}+x=(1-b\sqrt c)x$（恒等，$x\ge0$）。故 T1 这一项的上包络 $\to0$ 当 $b\sqrt c>1$、不趋于 $0$ 当 $b\sqrt c<1$、指数恒为零当 $b\sqrt c=1$。**这三个分支说的是 (9) 的上包络，不是真实残差**；$b\sqrt c<1$ 时只能说 (9) 失去信息，不能说残差发散。

最小可行尺度：对固定 $\delta>0$，$K_{\min}=((1+\delta)b^{-1}x)^2$ 给出指数 $-\delta x$。慢变因子 $K=cx^2/g$ 只在 $g=O(1)$ 时可行；$g\to\infty$ 时系数 $\to1$。

**(T2)** $e^{Cs_K}L^{-1/2}$ 在 $K\asymp x^2$ 上 $Cs_K=o(\log L)$，故 $\to0$ **无条件**。

**(T3)** 由 $V/T\le T^{-c_0}$ 与 $e^{Cs_K}=T^{o(1)}$，
$$\log(\text{T3})\le \log D(JK)-(c_0-o(1))\log T.$$
这是**上侧**不等式。它给出 T3 上包络 $\to0$ 的充分条件 $\Phi(JK)\le(1-\varepsilon)X$（某固定 $\varepsilon>0$），并在 $\Phi(JK)\ge(1+\varepsilon)X$ 时说明上包络不趋于 $0$。**两种情况下都不对真实第三项下结论**；这正是 v01 §2 用 (2.3) 推“发散”必须撤回的地方。注意算术条件必须在 $k=JK\asymp x^2$ 上成立，不是在 $k\asymp x$ 上成立。

**(9) 的尺度结论（条件性）。** 在 $K\ge K_{\min}$ 且 $\Phi(JK)\le(1-\varepsilon)X$ 时 (9) $\to0$。两条件能否同时满足取决于 $\Phi$ 在 $x^2$ 尺度上的增长，见 §3。

## 3. 两条路线：假设与尺度必须配对

设**模型** $\log d(k)=e^{k^\gamma}$，$0<\gamma<1$，于是 $\Phi(k)\asymp k^\gamma$。判别量统一是 $\Phi(JK)$ 与 $X$ 的比较。

- **$e^{-b_0K}$ 路线（(10)，$\mathcal D_1$）**：$K=A_1x$，$\Phi=A_1^\gamma x^\gamma$ 对 $x$ 比较，全部 $\gamma<1$ 覆盖。假设侧 $\Phi=o(k)$ 与 $\gamma<1$ 等价。
- **$e^{-b\sqrt K}$ 路线（(1)，一般度量）**：$K=cx^2$，$\Phi=c^\gamma x^{2\gamma}$ 对 $x$ 比较，只有 $\gamma<1/2$ 覆盖。假设侧 $\Phi=o(\sqrt k)$ 恰好也与 $\gamma<1/2$ 等价。

**这不是两条路线谁对谁错，而是同一个判别量的两种幂次配对**：$K\asymp x^{1/p}$、假设 $\Phi=o(k^p)$、指数 $e^{-bK^\theta}$，只需 $\theta=p$。$(p,\theta)=(1,1)$ 与 $(1/2,1/2)$ 是两个自洽实例。混配对会得到假命题，例如用 $\Phi=o(k)$（即 $p=1$）配 $K\asymp x^2$：$\Phi(JK)\asymp x^2\gg x$，算术条件必然失效。v01 §4 的反例正是这样造出来的。

| 度量覆盖 | 可用指数 | 强制尺度 $K$ | 覆盖的 $\log D$ 增长 |
| --- | --- | --- | --- |
| 仅 $\mathcal D_1$（(10)） | $e^{-b_0K}$ | $\Theta(\log\log L)$ | $e^{k^{1-\eta}}$ |
| 全部固定 SPD $G$（(1)） | $e^{-b\sqrt K}$ | $\Theta((\log\log L)^2)$ | $e^{k^{1/2-\eta}}$ |

## 4. 撤回：`ideal_localization_v01:123` 的应用是正确的

该稿第 11 行逐字给出第一算术检验
$$\log\log(e+D(k))=o(\sqrt k)\qquad\text{(每个固定 SPD 度量)},$$
`frame/complex_orbit_v01` 第 15 行同述。第 123 行取 $K=\lceil A(\log\log L)^2\rceil$、$b\sqrt A>2$。推导：由 $o(\sqrt k)$，对任意 $\varepsilon_x\to0$ 有 $\Phi(JK)\le\varepsilon_x\sqrt{JA}\,x$；路径 (iii) 上 $x/X\to1$、路径 (ii) 上 $x/X\to0$，故 $\Phi(JK)=o(X)$，即 $\log D(JK)\le(\log T)^{o(1)}$，与第 123 行下一句逐字一致。**在该假设下该应用成立。**

v01 §4 的“反例”取模型 $\log d(k)=e^{k^{3/4}}$，其 $\Phi(k)=k^{3/4}=\omega(\sqrt k)$，**不满足**该稿第 11 行的假设，只满足 `finite_drive_v01` (1) 的 $o(k)$。因此它不是对第 123 行的反驳，**撤回**。v01 §0-4 与 §4 的“$\gamma\in(1/2,1)$ 时 (1) 成立而该句为假”中，“该句为假”的判断一并撤回；“两条路线假设不同”这一事实保留，改写为 §3 的配对陈述。

连带撤回的还有 v01 §2 的“**当且仅当**”（改为 §2 的上包络分支陈述）、§0-3 的 ①b“发散”定性（改为 §7 的“上包络失去信息”）。

## 5. 路径分族与端点常数 $J$

冻结路径（B 卡 §7.3 / `provenance/detailed_scope_audit.md`）：(ii) $L_T=\max(1,\lfloor c\log T\rfloor)$；(iii) $L_T=\max(1,\lfloor cT^\beta\rfloor)$，$c>0$、$0<\beta\le1$；(iv) 固定点门槛之后的充分大 $L$ 全尾。

- **(iii) 幂路径**：$\log L=\beta\log T+o(1)$，故 $x=\log\log L=X+\log\beta+o(1)$，$x/X\to1$。$K\asymp X^2$，$\sqrt{JK}=\sqrt{J}x(1+o(1))$。
- **(ii) 对数路径**：$\log L=\log\log T+O(1)$，故 $x=\log X+O(1)$，$x/X\to0$。$K\asymp(\log X)^2$，同一条算术条件在这里远为宽松。**两条路径的 $\log\log L/\log\log T$ 比值不同，必须分开陈述**：v01 用单一 $x$ 代替 $X$ 只在 (iii) 上成立。
- **(iv) 全尾**：固定门槛之后 $L\to\infty$ 沿全部整数，包含上述两类的并；结论按 (ii)(iii) 取并。

**$J$ 的位置。** $J$ 固定，进入 (9) 只有两处：采样尺度 $D(JK)$ 与 $\sqrt{JK}=\sqrt J\sqrt K$。故端点常数一律带 $\sqrt J$：$\kappa\sqrt J<b$、$\kappa_1\sqrt J<b_0$。本笔记**不主张**对 $J$ 一致；改变采样率即改变 $J$，属另一问题。

## 6. 临界常数与更快的逼近

**(临界常数。)** 在 $K=cx^2$ 上，(S-I) 推广形式要求同时
$$b\sqrt c>1\quad\text{与}\quad \kappa\sqrt{Jc}<1,$$
二者相容的充要条件是 $\kappa\sqrt J<b$（$c$ 的开窗为 $(b^{-2},\ 1/(\kappa^2J))$）。等号 $\kappa\sqrt J=b$ 时窗口退化为空集，无解。这与 @quartz 在 M1 卡的 $d_2\sqrt J<b$ 同形。稿件取的 $b\sqrt A>2$ 是 $A$ 上的双倍余量：它要求 $4/b^2<1/(\kappa^2J)$，即 $\kappa\sqrt J<b/2$。在 $o(\sqrt k)$ 假设下 $\kappa=0$，双倍余量不额外消耗；只有越过该假设、用真实常数时才需要分辨 $b$ 与 $b/2$（§7-ii）。

**(更快的逼近。)** 若能把 $\eta_K$ 的指数改成 $e^{-bK^\theta}$，$\theta>1/2$，则在 $K=c\,x^{1/\theta}$ 上主指数为 $(1-bc^\theta)x$，算术侧覆盖 $\Phi=O(k^p)$ 的全部 $p<\theta$。$\theta=1$ 即 $\mathcal D_1$ 的 $e^{-b_0K}$。所以“超出既有范围”的定量意思是：把 $p$ 的覆盖上限从 $1/2$ 抬到 $\theta$。来源见 `ideal_localization_v01` 的半径—预算交换：综合误差 $e^{-cK}$ 只在 $|z|\le\delta\sqrt K$ 上成立，转到固定半径时退化为 $e^{-b_R\sqrt K}$（该稿 `:112` 的 claim、`:117` 的证明）。

## 7. 真实余项

1. **真实频距是否满足 $o(\sqrt k)$。** 这是 (S-I) 唯一的非平凡算术前提，且是**关于实际 $\alpha$ 的问题，不是关于稿件的**。Liouville 型构造给出 $\Phi(k)\asymp k^\gamma$，$\gamma$ 可逼近 $1$；$\gamma\in[1/2,1)$ 落在 $o(\sqrt k)$ 之外、$o(k)$ 之内。故对这类 $\alpha$，(S-I) 不适用而 (S-II) 只在度量属 $\mathcal D_1$ 时适用。该区间是否非空、以及真实系统能否落入，均未解决。
2. **接近临界常数。** $\kappa\sqrt J<b$ 严格时，(S-I) 的推广仍给出 (9) $\to0$（上包络意义）；$\kappa\sqrt J=b$ 时窗口为空。能否把紧性、或把 $b$ 变成有效常数，未解决。
3. **更快逼近 $\theta>1/2$。** 若成立，则 $p\in[1/2,\theta)$ 的算术类一并进入覆盖，同时解决 1 与 2 的一部分。这是最有价值的一条，因为它把“算术假设”换成“分析改进”。
4. **不在本笔记**：深部 $L>T\log T$（`Buniform/deep_loglog_v01`）、以及 (9) 之外的积分段。

三项余项均不主张失败区、紧性或下界。

## 8. 模型 $d(k)$ 的标注与未做的事

- **模型，不是系统。** 全文出现的 $\log d(k)=e^{k^\gamma}$（含 v01 §4 的 $\gamma=3/4$）都是**模型算术**：没有任何实际 AR(2) 系统被构造。要把它变成实际例子，需要 Liouville 型 $\alpha$ 的显式构造，并验证 $D(k)$ 的指数增长——这属 §7-1 的下一动作，本笔记未做。
- **$b$ 非有效。** (1) 的证明是反证加紧性；$b,C$ 无显式值，$K_{\min}$ 里的 $b^{-1}$ 只是记号。
- **$s_K$ 定义一致。** 本笔记用 `finite_drive_v01` (4) 的 $s_K=K\log(K+2)$；`ideal_localization_v01` 引用同一 $s_K$ 与同一预算 $e^{A_0s_K}$。
- **依赖。** (S-I) 完全依赖 `ideal_localization_v01` 第 11 行的候选子定理；本笔记不代替其审稿。父题状态不变，本笔记不关闭任何父题。

## 9. 有限检查

`checks/block1_scale_check_v02.py`（纯标准库，`python -I`）核验本节代数恒等式与网格形态，`PASS: 1072`。它不证明任何渐近语句，也不认证 §7 的余项：

1. (9.1) T1 恒等式 $-b\sqrt{cx^2}+x=(1-b\sqrt c)x$ 及系数；
2. (9.2) 上包络的两个分支与等号；$K_{\min}$ 系数恰为 $-\delta$；
3. (9.3) 慢变因子 $1-b\sqrt{c/g}$，$g\to\infty$ 时系数 $\to1$；
4. (9.4) 临界常数：存在 $c$ 使 $b\sqrt c>1$ 且 $\kappa\sqrt{Jc}<1$ 当且仅当 $\kappa\sqrt J<b$；等号窗口为空（含网格见证搜索）；
5. (9.5) 路径比：$x_{\mathrm{iii}}/X\to1$（$x=X+\log\beta$），$x_{\mathrm{ii}}/X\to0$（$x=\log X$）；
6. (9.6) 统一判据 $\Phi(JK)/x=\kappa J^p b^{-2p}x^{2p-1}$，以**对数斜率恒等式**（斜率 $=2p-1$）判定 $p\lessgtr1/2$，$p=1/2$ 时恒等于 $\kappa\sqrt J/b$；
7. (9.7) 三重对数的适用范围：幂路径上 $\sqrt{JK}/X$ 有界，多对数路径上 $\to0$；
8. (9.8) $\theta>1/2$：$-bK^\theta+x=(1-bc^\theta)x$（$K=cx^{1/\theta}$），覆盖 $p<\theta$；
9. (9.9) **撤回证书**：模型 $\log\log d(k)=k^{3/4}$ 满足 $o(k)$ 但违反 $o(\sqrt k)$，故不是 `:123` 的反例；对照模型 $\log\log d(k)=k^{1/2-\eta}$ 满足 $o(\sqrt k)$，对数斜率恰为 $-\eta$；
10. (9.10) $V/T\le T^{-c_0}$ 只作上界；$\beta>1-c_0$ 时 $V$ 被封顶为 $T^{1-c_0}$、$V/T=T^{-c_0}$；对数路径仍在 $L\le T\log T$ 内。

版式约定：v02 用 `R/P1/basalt-audit/` 作为正文路径写法，实际文件位于本运行目录的 `P1/basalt-audit/` 下，与 v01 的迁移说明一致；v01 正文中的 `checks/` 相对路径同样按此读。
