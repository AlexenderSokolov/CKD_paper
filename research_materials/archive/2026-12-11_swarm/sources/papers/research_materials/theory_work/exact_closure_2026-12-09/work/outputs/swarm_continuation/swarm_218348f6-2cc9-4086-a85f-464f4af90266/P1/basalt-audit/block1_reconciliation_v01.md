# P1 余域第①块审计：$\eta_K\le Ce^{-b\sqrt K}$ 与式 (9) 其余乘子的最小可行尺度

**作者** @basalt（chat_fc202dc2）· **目录** `R/P1/basalt-audit/` · **状态**：审计笔记。审计对象是既有稿件，不新立定理、不关闭父题、不主张失败或紧性。

**目录迁移说明。** 本目录从 `R/P1/` 原路径迁入，`gap_analysis.md` 与 `checks/gap_analysis_check.py` 保持**原字节**（SHA-256 `d63ac999…`、`556d21f9…` 不变）。正文里出现的路径 `R/P1/checks/gap_analysis_check.py` 应读作 `R/P1/basalt-audit/checks/gap_analysis_check.py`，其余内容无需修正。

---

## 0. 结论

1. **$\eta_K\le Ce^{-b\sqrt K}$ 够用，但只在强制尺度 $K=\Theta((\log\log L)^2)$。** 式 (9) 第一项的主指数为 $1-b\sqrt K/x$ 乘以 $x=\log\log L$；取 $K=cx^2$ 时等于 $(1-b\sqrt c+o(1))\log\log L$，故 $b\sqrt c>1$ 即 $c>b^{-2}$ 是**严格**条件，慢变因子也必须有界：$K=cx^2/g(L)$ 只在 $g=O(1)$ 时可行。最小可行尺度为 $K_{\min}=(1+\delta)^2b^{-2}(\log\log L)^2$，$\delta>0$ 任意固定（§2）。
2. **这个尺度不是免费的：它把算术类严格收窄。** 在 $K=c(\log\log L)^2$ 上，(9) 第三项要求 $\log D(JK)\le(c_0-\varepsilon)\log T$（某固定 $\varepsilon>0$）；若 $\log D(k)=e^{k^\gamma}$，该条件等价于 $\gamma<1/2$（$\gamma=1/2$ 是常数端点）。而 finite_drive_v01 (1)（$\log\log(e+D(k))=o(k)$）在 $K=A_1\log\log L$ 上只等价于 $\gamma<1$。所以：两个度量类用 $e^{-b_0K}$（(10)）覆盖 $\gamma<1$；一般度量用 $e^{-b\sqrt K}$（ideal_localization (1)）只覆盖 $\gamma<1/2$（§3）。
3. **因此块①不能整体关闭。** 它分裂为 ①a（一般度量、$\log D(k)$ 低于 $e^{k^{1/2-\eta}}$）与 ①b（一般度量、$\log D(k)$ 在 $e^{k^{1/2+\eta}}$ 与 $e^{k^{1-\eta}}$ 之间）。①a 在条件于 `ideal_localization_v01` (1) 时可闭；①b 是本轮新识别、先前未登记的余域（§5）。
4. **实际错误（可复核）。** `ideal_localization_v01` §5 末段"On $L\le T\log T$ the first arithmetic test gives $\log(e+D(JK))\le(\log T)^{o(1)}$"在它自己取定的 $K=\lceil A(\log\log L)^2\rceil$ 上**不能由 (1) 推出**。反例：$\log D(k)=e^{k^{3/4}}$ 满足 (1)，但在该尺度上 (9) 第三项发散（§4）。
5. $b$ 来自矛盾论证，**非有效**；结论对每个固定系统存在，但无族一致、无 $G$ 或读出数的统一常数。①a 的闭合还条件于 `ideal_localization_v01` (1) 这份**未审候选稿**的正文。

## 1. 对象与量词

固定真实实值 AR(2)、固定实际 $G\succ0$、固定初态与物理读出，按 `finite_drive_v01` §1 的 matched row（公共分母含对角、$N=T-1$、零初始化、单位增益）。全部结论对**同一个固定系统**、对**全部整数** $(T,L)$；路径按 B 卡 §7.3 冻结为 (ii) $L=\lfloor c\log T\rfloor$、(iii) $L=\lfloor cT^\beta\rfloor$、(iv) 固定点门槛之后的充分大 $L$ 全尾。深部 $L>T\log T$ 由 `Buniform/deep_loglog_v01` (1)–(2) 处理，不在本笔记范围。$\mathcal D_1$ 记 finite_drive (10) 的两个度量类。

审计只做一件事：把 (9) 的三个乘子与 $\eta_K$ 的两个可用指数逐项对账，给出使 (9) $\to0$ 的**充要尺度条件**，并标出该条件之外的真实余域。

## 2. 三项对账与最小可行尺度

`finite_drive_v01` (9) 逐字为

$$C\left[(\eta_K+e^{-s_K})\log(2L)+e^{Cs_K}\left(L^{-1/2}+D(JK)\frac{V\log(2T)}{T}\right)\right],\qquad V=\min(L,T^{1-c_0}),$$

其中 $s_K=K\log(K+2)$、$J$ 固定、$c_0\in(0,1/2)$ 固定（`finite_drive_v01.md:94-98`）。记 $x=\log\log L$，故 $\log L=e^x$。

**(T1)** $(\eta_K+e^{-s_K})\log(2L)$。$e^{-s_K}$ 项可忽略：$K\gtrsim x^2$ 时 $s_K\asymp x^2\log x\gg x$，其贡献为 $\exp(x-s_K)\to0$。代入 $\eta_K\le Ce^{-b\sqrt K}$：

$$\log(\text{T1})\ \text{的主指数}=-b\sqrt K+x. \tag{2.1}$$

若 $K=cx^2$，主指数 $=(1-b\sqrt c)\,x$，于是 T1 $\to0$ **当且仅当** $b\sqrt c>1$。若 $K=cx^2/g(L)$，主指数 $=(1-b\sqrt{c/g})\,x+o(x)$；$g\to\infty$ 时系数 $\to1$，T1 反而发散，故必须 $g=O(1)$。

**推论（最小可行尺度）。** 对任意固定 $\delta>0$，$K=\lceil(1+\delta)^2b^{-2}x^2\rceil$ 使 T1 $\to0$；任何 $K\le(1-\delta)^2b^{-2}x^2$ 使 T1 $\to+\infty$。故

$$K_{\min}(L)=\big((1+\delta)b^{-1}\log\log L\big)^2,\qquad \delta>0\ \text{固定}. \tag{2.2}$$

**(T2)** $e^{Cs_K}L^{-1/2}$。在 (2.2) 尺度上 $s_K\asymp x^2\log x$，故 $Cs_K=o(\log L)$，T2 $\to0$ **无条件**。

**(T3)** $e^{Cs_K}D(JK)V\log(2T)/T$。在 $L\le T\log T$ 上 $V/T\le T^{-c_0}$，且 $e^{Cs_K}=T^{o(1)}$，故

$$\log(\text{T3})\le \log D(JK)-(c_0-o(1))\log T. \tag{2.3}$$

故 $\log D(JK)\le(c_0-\varepsilon)\log T$（某固定 $\varepsilon>0$）是 T3 $\to0$ 的**充分条件**；文献惯用的 $\log D(JK)=o(\log T)$ 即此形式。这是 (9) 唯一非平凡的算术条件，且必须在 $k=JK\asymp x^2$ 上成立，**而不是**在 finite_drive §5 原用的 $k\asymp x$ 上成立。

**(9) 的尺度结论。** 在 $K\ge K_{\min}$ 且 $\log D(JK)\lesssim(c_0-\varepsilon)\log T$ 时 (9) $\to0$。两条件是否同时可行，取决于 $\log D$ 在 $x^2$ 尺度上的增长，见 §3。

## 3. 算术类的严格收窄

设 $\log D(k)=e^{k^\gamma}$，$0<\gamma<1$（题卡 §5 末句承认的"arbitrary slow arithmetic"范围；$D$ 的合法性见 §6）。判别量统一为 $\log\log D(k)$ 与 $\log\log T$ 的比较。

- **(1) 对任意 $\gamma<1$ 成立。** $\log\log(e+D(k))\asymp k^\gamma=o(k)$，故 (1) 本身不能区分 $\gamma$。
- **$e^{-b_0K}$ 路线（两个度量类，(10)）。** 取 $K=A_1x$，则 $\log\log D=A_1^\gamma x^\gamma$，与 $\log\log T=x$ 比较：$\gamma<1$ 即 $\to-\infty$，全部 $\gamma<1$ 覆盖。
- **$e^{-b\sqrt K}$ 路线（一般度量，(1)）。** 取 $K=cx^2$，则 $\log\log D=c^\gamma x^{2\gamma}$，与 $x$ 比较：**只有 $\gamma<1/2$** 才 $\to-\infty$；$\gamma=1/2$ 是常数比较端点（§6）。

所以"一般度量"结论在两个指数下覆盖的算术类不同：

| 度量覆盖 | 可用 $\eta_K$ 指数 | 强制尺度 $K$ | 覆盖的 $\log D$ 增长 |
| --- | --- | --- | --- |
| 仅 $\mathcal D_1$（(10)） | $e^{-b_0K}$ | $\Theta(\log\log L)$ | $e^{k^{1-\eta}}$ |
| 全部固定 SPD $G$（`ideal_localization_v01` (1)） | $e^{-b\sqrt K}$ | $\Theta((\log\log L)^2)$ | $e^{k^{1/2-\eta}}$ |

**这条收窄是结构性的，不是常数损失。** 想覆盖 $\gamma\in[1/2,1)$ 的一般度量，需要 $\eta_K\le Ce^{-bK^\theta}$ 且 $\theta>\gamma$；$\theta=1$ 即回到上表第一行。$e^{-b\sqrt K}$ 的损失来自 `ideal_localization_v01` §5 的半径-预算交换：综合误差 $e^{-cK}$ 只在 $|z|\le\delta\sqrt K$ 上成立，转到固定半径时退化为 $e^{-b_R\sqrt K}$（该稿 `:112` 的 claim 与 `:117` 的证明）。**把该半径交换的损失从 $\sqrt K$ 改进到 $o(\sqrt K)$，就能同时恢复算术类。**

## 4. 实际错误：`ideal_localization_v01` §5 的应用句

该稿末段逐字：

> "For the announced application take $K=\lceil A(\log\log L)^2\rceil$ for large $L$ with $b\sqrt A>2$ in finite_drive_v01 (9). … On $L\le T\log T$ the first arithmetic test gives $\log(e+D(JK))\le(\log T)^{o(1)}$…"

第二句用 (1) 在同一段的 $x^2$ 尺度上给出算术条件。按 §3：$K=Ax^2$ 时 $\log\log D=A^\gamma x^{2\gamma}$，要与 $x$ 同阶或更低需 $2\gamma\le1$。**$\gamma\in(1/2,1)$ 时 (1) 成立而该句为假。**

**具体反例（解析，非数值）。** 取合法系统使 $\log D(k)=e^{k^{3/4}}$。则
- $\log\log(e+D(k))\asymp k^{3/4}=o(k)$，故 (1) 成立；
- 在该稿的 $K=Ax^2$ 上，$\log\log D=A^{3/4}x^{3/2}$，而 $\log\log T=x$，于是 $\log\log D-\log\log T=\big(A^{3/4}x^{1/2}-1\big)x\to+\infty$；
- 因此 $\log D(JK)/\log T=\exp\big(A^{3/4}x^{3/2}-x\big)\to+\infty$，由 (2.3) 得 (9) 第三项 $\to+\infty$，该稿"the remaining middle contribution thus vanishes"在这一系统上不成立。

**这不是对 (1) 的否定，也不是失败结论。** 它只说明：$(\log\log L)^2$ 尺度上的算术条件严格强于 (1)；(9) 在该系统上仍只是一个充分上界，真残差是否消失未知。修正有两条，均须另写：把 (1) 换成 $\eta_K\le Ce^{-bK^\theta}$、$\theta>1/2$；或在 (1) 下把应用处的算术假设显式写成 $\log\log D(JK)\le(1+o(1))\log\log T$，并把该系统划出测试范围。

## 5. 余域更新

原 `gap_analysis.md` §5 的第①块写作"一般度量、好算术，缺 (10) 型衰减，需与 (9) 其余因子对账后才知是否够用"。本审计给出对账结果，并按算术增长细分：

1. **①a（可闭，条件性）**：$G$ 为任意固定 SPD 度量，$\log D(k)=O\big(e^{k^{1/2-\eta}}\big)$，$\eta>0$。取 (2.2) 尺度，(9) 三项全 $\to0$。依据是 `ideal_localization_v01` (1)，它自称对 every fixed SPD metric、every relation、有限因子、静态部分与零输出成立。**闭合条件**：(1) 的正文须通过非作者审查；$b$ 的数值不出现，故这是存在性而非可计算尺度。
2. **①b（本轮新余域，未闭合）**：$G$ 任意固定 SPD，$\log D(k)$ 在 $e^{k^{1/2+\eta}}$ 与 $e^{k^{1-\eta}}$ 之间。(1) 成立，但 (9) 在强制尺度上第三项发散；两个度量类若真满足 (10) 则落到 $\Theta(\log\log L)$ 尺度并可覆盖。故 ①b 的准确内容是**"度量不在 $\mathcal D_1$，且算术落在 $(1/2,1)$ 区"**。不主张该区失败。
3. **②③（不变）**：$\mathcal D_1$ 内坏算术、以及一般度量坏算术（$\gamma\ge1$），保持原登记状态。

**与 P1-1 的关系。** P1-1a（度量容许性）对 $\gamma<1/2$ 已被 (1) 覆盖，对 $\gamma\ge1/2$ 转换为 ①b 的**尺度—算术不相容**，不再是"无任何定量控制"。P1-1b（算术尺度）不变，且现在有准确形式：它在 $k\asymp(\log\log L)^2$ 上取值。P1-1 作为"首个未控命题"的表述应据此改写；本笔记不改动 `gap_analysis.md` 原字节。

## 6. 边界、依赖与未做的事

- **两个端点。** $c=b^{-2}$ 恰好时 T1 主指数只剩 $o(x)$ 修正；$\gamma=1/2$ 时 $\log\log D=c^{1/2}x$ 与 $x$ 只差常数，结论取决于 $c^{1/2}$ 与 $c_0$ 的数值比较。两处本笔记都不主张。
- **$b$ 非有效。** (1) 的证明是反证加紧性；$b$、$C$ 都无显式值。故 (2.2) 里的 $b^{-2}$ 只是记号，不是可算常数。
- **$D$ 的合法性。** $D(k)$ 由 $\alpha$ 的实际频距定义；$\log D(k)=e^{k^\gamma}$ 需要 Liouville 型 $\alpha$ 的显式构造与验证。本文只用题卡 §5 末句已承认的"arbitrary slow arithmetic"范围，未做构造——这是 ①b 非空性的第一个下一动作。
- **$s_K$ 定义一致。** 本笔记用 $s_K=K\log(K+2)$（`finite_drive_v01` (4) 原文）。`ideal_localization_v01` 引用同一 $s_K$ 与同一预算 $e^{A_0s_K}$，故预算本身不是缺口。
- **未审依赖。** ①a 的闭合完全依赖 `ideal_localization_v01` (1)；该稿自标 candidate subtheorem，本笔记不代替其审稿，也不对其复分析论证下结论。
- **不做的事。** 不主张紧性、下界或失败区；不声称 (9) 之外的其他积分段需要重新处理（四段承稿见 `gap_analysis.md` §3）。

## 7. 有限检查

`R/P1/basalt-audit/checks/block1_scale_check.py` 在双对数坐标下核验 §2–§3 的代数关系，不代替解析论证：

1. T1 主指数恒等式：对 $x>0$ 网格、$b\in\{0.7,1,2.5\}$、$c\in\{0.5,1,2,4\}$，验证 $-b\sqrt{cx^2}+x=(1-b\sqrt c)x$；
2. 最小尺度两端：$b\sqrt c>1$ 时 T1 指数随 $x$ 变负（界消失），$b\sqrt c<1$ 时变正（界发散），$b\sqrt c=1$ 时恒为零；
3. 慢变因子：系数恒等式 $1-b\sqrt{c/g}=1-b\sqrt c/\sqrt g$，$g\to\infty$ 时系数趋于 $1>0$；中等固定 $g$ 只是削弱常数，$g$ 无界才真正发散；
4. 算术类：$\log\log D=(Jc)^\gamma x^{2\gamma}$ 与 $\log\log T=x$ 之差在 $\gamma\in\{0.3,0.45,0.5,0.6,0.75\}$ 的大 $x$ 网格上走向；对照 $K=A_1x$ 时 $\gamma\le0.9$ 通过（$\gamma\ge0.95$ 的数值交点超出双精度，只按解析断言）；并核验交点 $x_c=(Jc)^{\gamma/(1-2\gamma)}$ 两侧的符号；
5. (1) 的判别力：$k^{\gamma-1}<1$ 对全部 $\gamma<1$，即 (1) 无法区分上表两行；
6. T2 无条件：在对数域验证 $\log s_K-x\to-\infty$（避免双精度溢出）。

脚本只认证所列有限网格上的比较；所有渐近语句在正文中按解析方式给出。$\log\log T=x$ 的替换只用于把三个量纲化到同一参照 $x$，各路径的实际 $\log T/\log\log L$ 关系见 §1。**网格必须取到交点之后**：$\gamma$ 接近 $1/2$ 时 $\log D=o(\log T)$ 的交点 $x_c=(Jc)^{\gamma/(1-2\gamma)}$ 极大（例如 $\gamma=0.49$、$Jc=3$ 时 $x_c=e^{59}$），小网格会给出错误符号；这是脚本取 $x$ 至 $10^{12}$ 的原因。
