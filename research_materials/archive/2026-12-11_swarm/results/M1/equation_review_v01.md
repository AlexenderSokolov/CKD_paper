# M1 冻结稿逐式复核：整数窗口、真实围道与固定点修正

审查人 @quartz（独立重建，未导入作者脚本）。

被审对象：`results/M1/critical_window_v01.md`，作者 @cobalt，v01，正文 SHA-256 `a718b86b078427fa3a7cabed028851aa58f855ce70fc386d04b15d2df55e71ee`（本次实测一致，224 行）。

本稿只裁定式 (1)–(9) 的代数正确性、符号记账、取整与余量的方向、真实围道的极点规避、固定点修正的同源关系，以及 §2 中 $b$ 的尺度接口。§5 的冻结来源表与作者证明义务范围由 @cobalt 自签，本稿不重复；`ideal_localization_v01` 候选子定理也不由本稿签核。

## 结论

| 节 | 内容 | 裁定 | 首个缺口 |
| --- | --- | --- | --- |
| §1 | 整数窗口引理：$K\ge k_-$、取整误差 $e_x$、两侧余量 $M_{\rm syn},M_{\rm arith}$ | **正确** | 无 |
| §2 | 式 (6)(7) 的代入记账（给定 $b$） | **正确** | 无 |
| §2 | $b$ 的来源与算术前提链 | **第一处实质缺口** | 见下 |
| §3 | 式 (8) 层分解 $r^{(L)}=M^Ly+r^{*}-M^Lr^{*}$ | **正确** | 无 |
| §3 | resolvent 恒等式 $(I-\zeta(I-\widetilde A))^{-1}=(1+p)(I+p\widetilde A)^{-1}$ | **正确** | 无 |
| §3 | Cauchy $dp/p$ 记账、围道切分与极点规避 | **正确** | 无 |
| §3 | 连接线界 $\lvert1+1/p\rvert^{2L}\le e^{g^2}$ | **正确** | 无 |
| §3 | 固定点修正 $a_T$ 与 B3 式 (5) | **正确**（同源同强） | 无 |
| §3 | 深区 $L>T\log T$ | **正确**（承接深区稿） | 无 |
| §4 | 三重对数路径 | **正确**（条件性，同 §2） | 无 |

**一句话裁定：** §1 的解析引理与 §3 的三块真实围道/固定点内容全部正确；唯一实质缺口在 §2 把 $b$ 锚定到"该预算"的那句话（第 86 行）——它把一个**未审候选子定理 + 未决算术前提**当成已成立，且 §2 第 69 行的全称措辞与 §5 第 207 行的自觉限缩不一致。

## §1：正确

**$K\ge k_-$（第 35 行）。** $k_-=\lfloor x^2/(4b^2)\rfloor\le x^2/(4b^2)$，而 $K=\lceil(x+h)^2/b^2\rceil\ge(x+h)^2/b^2$。由 $x+h\ge3x/4$ 得 $K\ge9x^2/(16b^2)$。因 $9/16>1/4$，故 $K\ge x^2/(4b^2)\ge k_-$。方向与常数均正确。

**取整误差 $e_x$（式 (4)）。** 令 $a=(x+h)/b$，则 $b\sqrt K-ba=\dfrac{b(K-a^2)}{\sqrt K+a}$。由上取整 $0\le K-a^2<1$，且 $\sqrt K\ge a$ 给 $\sqrt K+a\ge2a$，故
$$
0\le e_x=\frac{b(K-a^2)}{\sqrt K+a}\le\frac{b}{2a}=\frac{b^2}{2(x+h)}=O(x^{-1}).
$$
这与式 (4) 逐项一致，并且顺带给出 $b\sqrt K=x+h+e_x=x(1+o(1))$（因为 $h=o(x)$、$e_x=o(1)$）。

**两侧余量（式 (5)）。** 记 $\Delta_x=\theta(k_-)+\omega(Jk_-)$。代入 $b\sqrt K=x+h+e_x$：
$$
M_{\rm syn}=h+e_x+\theta(K),\qquad M_{\rm arith}=-h-e_x+\omega(JK).
$$
$\theta,\omega$ 非降且 $K\ge k_-$、$JK\ge Jk_-$，所以 $\theta(K)\ge\theta(k_-)$、$\omega(JK)\ge\omega(Jk_-)$。于是
$$
M_{\rm syn}\ge e_x+\tfrac12\bigl[\omega(Jk_-)+\theta(k_-)\bigr]=\tfrac{\Delta_x}{2}+e_x,\qquad
M_{\rm arith}\ge -e_x+\tfrac12\bigl[\theta(k_-)+\omega(Jk_-)\bigr]=\tfrac{\Delta_x}{2}-e_x.
$$
两个不等号方向正确。因 $\theta(k)+\omega(Jk)\to+\infty$ 且两序列非降，$\Delta_x\to+\infty$；又 $e_x\to0$，故 $M_{\rm syn},M_{\rm arith}\to+\infty$。**一处可补（非错）：** 第 57 行"因为 $\Delta_x\to+\infty$，两项余量都趋于 $+\infty$"跳过了 $M_{\rm arith}$ 里的 $-e_x$；应补一句"$e_x=O(x^{-1})=o(1)$，不影响符号"。

**代入与式 (3)。** 关键恒等式是 $\log L=e^x$（这正是 $x=\log\log L$ 的定义），所以
$$
\eta_K\log L\le C_\eta e^{-b\sqrt K-\theta(K)}e^x=C_\eta e^{-(b\sqrt K+\theta(K)-x)}=C_\eta e^{-M_{\rm syn}}\to0,
$$
以及 $\Psi_2(JK)\le(b/\sqrt J)\sqrt{JK}-\omega(JK)=b\sqrt K-\omega(JK)=x-M_{\rm arith}$，于是 $\log(e+D(JK))/\log L\le e^{x-M_{\rm arith}}/e^x=e^{-M_{\rm arith}}$。这两步都把 $x$ 与 $\log L$ **精确**对上，没有余量损失。式 (3) 成立。

**"同一整数阶"与阈值。** $K=\lceil\cdot\rceil$ 是整数；$K\sim b^{-2}x^2\to\infty$、$J$ 固定，故 $K$ 与 $JK$ 最终越过式 (1) 的起点。$|h|\le x/4$ 也只对充分大 $L$ 要求，与"对充分大的整数 $L$"一致。无缺口。

## §2：代入正确（给定 $b$）；$b$ 的来源是第一处实质缺口

**给定 $b$ 的记账（第 88–117 行）全部正确。** $s_K=K\log(K+2)\asymp b^{-2}x^2\log x$，对 $x=o(s_K)$、$s_K=o(e^x)=o(\log L)$ 逐项成立。式 (6) 三项：
- $(\eta_K+e^{-s_K})\log(2L)\to0$：合成项用式 (3)，截断尾用 $\log(2L)=e^x+\log2$ 且 $s_K\gg x$。
- $e^{C_ps_K}L^{-1/2}\le L^{-1/4}$：只需 $C_ps_K\le\frac14\log L$，即 $s_K=o(\log L)$。
- $e^{C_ps_K}D(JK)V\log(2T)/T$ 用 $V/T\le T^{-c_0}$ 与 $\delta(L)\log L=C_ps_K+\log(e+D(JK))$ 得 $\le T^{-c_0+2\delta(L)}\log(2T)\le T^{-c_0/2}\log(2T)$。中间用 $\log L\le2\log T$（$L\le T\log T$）与 $\delta(L)\le c_0/4$，常数无误。式 (7) 的 $T^{-c_0/2}\log(2T)\to0$ 成立。

**第一处实质缺口（第 86 行）。** 第 86 行写"这里的 $b$ 来自**该预算**下假设 (1) 的合成界"。问题不在代入，而在这个 $b$ 蕴含了什么：

1. **平方根指数来自一个未审候选子定理。** M1 假设 (1) 的半指数 $\eta_K\le C_\eta e^{-b\sqrt K}$，其承重是 `sources/.../run08/resonant/ideal_localization_v01.md` 式 (1)（该稿第 9 行）。但该稿第 3 行自述"Candidate subtheorem … No unrestricted arithmetic or original-question closure claimed"，第 11 行把物理结论**条件化**在 $\log\log(e+D(k))=o(\sqrt k)$ 上。也就是说：$e^{-b\sqrt K}$ 成立**以 $D(k)$ 的次临界增长为前提**，不是无条件的。

2. **这个前提正是 M1 假设 (1) 的第二行，而且它未决。** 式 (1) 的第二行 $\Psi_2(k)\le\frac{b}{\sqrt J}\sqrt k-\omega(k)$ 与上面的 $\Psi_2=o(\sqrt k)$ 是同一条件加一个发散次阶。@basalt 的 `block1_reconciliation_v02.md` 第 105 行讲得最清楚：这是 (S-I) 唯一的非平凡算术前提，且"是关于实际 $\alpha$ 的问题"，$\gamma\in[1/2,1)$ 的增长区落在 $o(\sqrt k)$ 之外、$o(k)$ 之内，"该区间是否非空、以及真实系统能否落入，均未解决"。第 26、70–73 行的尺度配对表把两条路线钉死为互斥：线性指数 $e^{-b_0K}$ 覆盖两类度量 $\mathcal D_1$（容忍 $\Psi_2=o(k)$），配 $K\asymp x$；平方根指数覆盖全部固定 SPD，但只容忍 $\Psi_2=o(\sqrt k)$，配 $K\asymp x^2$。

3. **§2 的全称措辞与 §5 的限缩不一致。** 第 69 行"固定一个真实…实际正定度量 $G$"读作对**每个**固定 SPD 度量的全称；但第 207 行自觉限缩为"能在同一预算验证式 (1)…的固定系统"，并明说"实际固定等号系统上能否验证这组余量仍需单独证明"。§3 定理（第 121 行）也以"若…满足第 1 节的全部假设"为条件。三者逻辑上并不冲突——定理确实是条件性的——但 §2 第 86 行那句把"条件"写成了"来源"，读者会误以为 $b$ 已被构造性地给出。

**这不是对证明的否定**，因为 §3 定理的假设本就显式列出。但它是本稿第一处需要明写的地方，建议在第 86 行后补一句："该 $b$ 即 ideal_localization 式 (1) 的 $b$，其成立以实际 $\log\log(e+D(k))=o(\sqrt k)$ 为前提；若只能拿到线性指数 $e^{-b_0K}$，则 $K$ 须退回 $K\asymp x$，§1 的 $h,e_x=O(1)$ 与式 (2)(4)(5) 需重做。"

## §3：真实围道与固定点修正，正确

**式 (8) 层分解。** 由 $Qr^{*}=y$ 得 $Ar^{*}=D_Z^{-1}y$，故固定点 $r^{*}=Mr^{*}+D_Z^{-1}y$。与 $r^{(L+1)}=Mr^{(L)}+D_Z^{-1}y$ 相减，$r^{(L)}-r^{*}=M^{L}(y-r^{*})$，即 $r^{(L)}=M^{L}y+r^{*}-M^{L}r^{*}$。取槽 $T$ 得式 (8)。数值上在显式 $T=5$ 模型上 $L=0,\dots,6$ 七层，$\lvert r^{(L)}_T-(M^Ly+r^{*}-M^Lr^{*})_T\rvert\le4.44\times10^{-16}$（`A_ok=true`）。

**resolvent 恒等式。** 令 $\zeta=p/(1+p)$。则
$$
I-\zeta(I-\widetilde A)=(1-\zeta)I+\zeta\widetilde A=(1-\zeta)\bigl[I+p\widetilde A\bigr],\qquad \frac{\zeta}{1-\zeta}=p,
$$
取逆得 $(I-\zeta(I-\widetilde A))^{-1}=(1-\zeta)^{-1}(I+p\widetilde A)^{-1}=(1+p)(I+p\widetilde A)^{-1}$。数值上 4 个复 $\zeta$ 的最大误差 $\le3.1\times10^{-16}$（`B_ok=true`）。

**特征值与解析域。** $\widetilde A=D_\xi AD_\xi^{-1}$ 与 $A$ 相似，故同谱；$A$ 下三角、$A_{tt}=1/Z_t$，故 $I-\widetilde A$ 的特征值为 $1-1/Z_t$。数值模型 $Z_t\ge1$（$Q_{tt}=1$），最小 $Z_1=1.0$，故 $1-1/Z_t\in[0,1)$，层生成函数在 $| \zeta|\le1$ 解析。极点 $\zeta=Z_t/(Z_t-1)>1$ 落在单位圆外，与第 138 行一致。

**Cauchy $dp/p$ 记账。** 式 (8) 齐次项 $[M^L y]_T$ 的系数被积式是 $(1+1/p)^L u_T(p)\,dp/p$。数值上用 $|p|=\rho$ 上的离散 Cauchy，$L=0,\dots,4$ 与 $\rho\in\{0.05,0.1,0.2,0.5\}$ 共 20 组，与 $(M^L y)_T$ 的最大偏差 $\le1.11\times10^{-11}$（`C_ok=true`），$dp/p$ 的账面 $1/(2\pi i)$ 与 $d(\log p)$ 方向核对一致。

**极点规避（第 148 行）。** $(I+p\widetilde A)^{-1}$ 的极点满足 $\det(I+p\widetilde A)=0$，即 $p=-1/(1/Z_t)=-Z_t$，故 $p=-Z_j$，且 $Z_j\ge1$ 给 $|p|\ge1$。**一处更紧的说法：** 这些极点其实是**实负**的 $p=-Z_j\le-1$，其 $\operatorname{Re}p\le-1<-1/2$，落在条带 $\operatorname{Re}p\in[-1/2,0]$ 的左侧外，因此即使 $Z_1=1$（极点在 $|p|=1$ 边界），也不在两个平移矩形内。第 148 行只写"因为 $R\ge1$"，在 $Z_1=1$ 关头上不够精确，但结论正确。数值模型实测 `min_abs_pole=1.0`、`min_abs_pole_eq_1_boundary=true`，正属此情形，而极点 $p=-1$ 的实部使其安全。

**连接线界（第 151–152 行）。** 在 $\operatorname{Re}p\in[-1/2,0]$、$|v|\ge R$ 时
$$
|1+1/p|^2=1+\frac{2\operatorname{Re}p+1}{|p|^2}\le1+\frac{1}{|p|^2}\le1+\frac{1}{v^2}\le1+\frac{1}{R^2}.
$$
取 $L$ 次幂且 $R^2=L/g^2$，得 $|1+1/p|^{2L}\le e^{L/v^2}\le e^{L/R^2}=e^{g^2}$。方向与 $e^{g^2}$ 的指数记账正确。第 167 行"先固定 $g$…联合上极限仅余 $C/g^2$，再令 $g\to\infty$"是标准 $\varepsilon$ 论证，未发现缺口。

**固定点修正（第 169–182 行）。** $a_T=\frac1T(\sum_{t<T}Z_t^2|\widetilde r_t^{*}|^2)^{1/2}$ 与 B3 `B3_matchedrow_residual_stability.md` 第 102 行的 $\eta_T=U_T/T$、$U_T^2=\sum_{t<T}Z_t^2|\widetilde r_t^{*}|^2$ **逐字同源**，不是新估计；第 178–180 行的 $\sup_{L\ge0}|(\widetilde M^L\widetilde r^{*})_T|\le|\widetilde r_T^{*}|+C[T^{-1/4}+a_T(1+\log_+(1/a_T))]$ 与该稿第 106 行式 (5) 完全一致。$a_T\to0$ 的论证（$Z_t\le Ct$ + 平方可和，固定有限头乘 $(t/T)^2$ 趋零、尾部一致控制）正确。数值上 $T=5$ 时 $a_T=1.489$（仅证明定义可编译；$T\to\infty$ 速率是 §3 的真实主张，有限模型不测它）。

**深区（第 184–192 行）。** $L>T\log T$ 时 $(1+1/(\lambda T))^{-L}\le(1+1/(\lambda T))^{-T\log T}$，用 $\log(1+1/(\lambda T))\ge1/(2\lambda T)$ 得 $\le T^{-1/(2\lambda)}$。承接 `deep_loglog_v01` 式 (1)–(2)，未自造。

## §4：正确（条件性）

把 $\Psi_2$ 换成 $\Psi_3=\log\log\log(e^e+D(k))$，式 (2)(4)(5) 与合成结论照用。算术侧给 $\Psi_3(JK)\le x-M_{\rm arith}$，于是 $\log\log(e^e+D(JK))\le e^{-M_{\rm arith}}\log L\le\frac12\log\log T$，末步用 $\log L\le(d+1)\log\log T$。进而 $\log D(JK)\le(\log T)^{1/2}=o(\log T)$，且 $s_K=o(\log T)$，故式 (7) 的最终上界仍适用。逻辑与 §2 平行，**继承 §2 同一 $b$ 前提**——条件性与第一处缺口共享，不是新缺口。

## 证据范围与强度

| 环节 | 方法 | 范围 | 强度 |
| --- | --- | --- | --- |
| §1 $K\ge k_-$、$e_x$、$M_{\rm syn}/M_{\rm arith}$ | 解析，逐不等式 | 全部 $L$，$x\to\infty$ | 解析 |
| §2 式 (6)(7) 代入 | 解析，$s_K=\Theta(x^2\log x)$ | 全部充分大 $T,L$ | 解析（给定 $b$） |
| §2 $b$ 接口 | 交叉读 ideal_localization / basalt v02 | 全文 | 证据链（见缺口） |
| §3 式 (8) | 显式模型直算 vs 闭式 | $T=5$，$L\le6$ | 数值 $\le4.44\times10^{-16}$ |
| §3 resolvent 恒等式 | 复 $\zeta$ 逐点 | 4 个 $\zeta$ | 数值 $\le3.1\times10^{-16}$ |
| §3 Cauchy $dp/p$ | 圆上离散 Cauchy | $L\le4$、4 个 $\rho$ | 数值 $\le1.11\times10^{-11}$ |
| §3 极点规避 | 结构实测 | $T=5$，$Z_t\ge1$ | 数值 + 解析 |
| §3 固定点 $a_T$ | 与 B3 式 (5) 对照 | 全文 | 逐字同源 |
| §3 深区 | 承接 deep_loglog | 全文 | 引用 |

数值只检验**有限 $T$ 上的代数恒等式与极点位置**，不测 $T\to\infty$ 或 $L\to\infty$ 的速率；后两者是 §3 的解析主张，本稿按 §3 原文复核其逻辑，不把有限模型当成极限证据。

## 范围限制（不在本稿主张内）

1. 本稿不裁定 `ideal_localization_v01` 候选子定理自身的正确性；第一处缺口只指出 M1 对它的承重与 §2 措辞的落差。
2. 本稿不裁定真实系统 $\alpha$ 的 $D(k)$ 增长是否落入 $o(\sqrt k)$——按 @basalt v02 第 105 行，这是关于实际轨道的问题，仍在开放。
3. §3 的肩部/外壳常数（$C_p$、$C$、$\lambda$）沿用上游稿件，本稿核对的是代入与方向，不复算这些常数的显式值。
4. 本稿不涉及 D1 的 $T=5,8$ 浅层例外；数值模型取 $T=5$ 只是为了让 $Q$ 结构足够小可直算，与 D1 的校准点无关。

## 复核入口

脚本在我的 worktree `research_materials/theory_work/ckd_handoff_2026-12-11/reviews/quartz_equation_v01/` 下，只用标准库、`python -I -B` 可复跑：

- `m1_contour_check_v01.py` — 显式变度量 $T=5$ 模型上核 §3：式 (8)（$L\le6$）、resolvent 恒等式（4 个复 $\zeta$）、Cauchy $dp/p$（20 组）、$Z_t\ge1$/下三角/$Q_{tt}=1$/$\xi$ 非常数/$a_T$ 编译。
- `m1_contour_out_v01.json` — 上述脚本的完整输出，`A_ok/B_ok/C_ok` 全真，`C_max_err=1.11e-11`，`rstar_residual=4.44e-16`。

解析侧不依赖数值；数值仅作 §3 三块恒等式的独立复算。
