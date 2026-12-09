# B3.6｜固定实际双频系统线性深度：独立对抗审查

- reviewer_id：`chat_6171e70e-f1bc-5437-c87c-bfbeaac43710`
- review_role：`adversarial_audit`
- 对应冻结问题：`B3.6`，SHA-256 `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`（与[冻结账本模板](../../templates/CLOSURE_LEDGER.json#L637)一致）。
- 受审产物：[B3_nonconformal_weak_source_rate.md](../theory/B3_nonconformal_weak_source_rate.md)，实算 SHA-256 `b36000277e702308df7d9a3a7cbc9de275ac11b30db4685393e1bca72ea94e5e`，下称作者稿。
- 作者参与排除：[运行记录](../RUN_STATE.json#L635)登记 B3.6 子稿作者为 `chat_11f4cc12-f664-19c6-df31-417ed645eee3`。本人未参与该结论的推导或写作，独立审阅该冻结版本及列明的依赖接口；未读取另一份审稿，未运行计算作业。
- **判定：`PASS`，限于这条充分性匹配行。B3.6 冻结原合同仍为部分覆盖。**

## 审查对象与量词

原题见[注册表第 908–915 行](../../plan/04_QUESTION_REGISTER.json#L908)：须在冻结域内按系统、算法、目标和路径量词匹配充分与必要结果。此次只核[固定实例](../theory/B3_fixed_nonconformal_high_frequency_compact.md#L12)：立方数双频、实际对角块 $2I_2$ 与交叉块 $\frac12 I_2+\frac14\operatorname{diag}(1,-1)$、固定真实相邻状态及物理标签 $y_t=x_{t+1}$。算法为 matched row，原分母、严格历史标签头、零预测初值和单位增益均保留。取**任意预先固定** $0<m\le M<\infty$；对整数 $mT\le L\le MT$，真实物理残差末槽趋零，常数可依赖此上下比值和固定实例。两分量可分别处理。审查不要求 $L/T$ 有极限。

## 对抗核对

**1. 算子域与两阶乘序（作者稿第 14–54 行）。** 在固定实对称 Fock 空间的复化 $\mathcal F$ 上工作，采用第二变量线性的内积；$P:\mathcal F\to L^2(d\xi^2\,dm)$ 有界，$S=P^*P=\int P_\theta/d(\theta)\,dm$ 是正收缩。后一个等号由 $\langle\Phi_\theta,x\rangle/d(\theta)$ 的二次型乘回详细平衡权直接得到。令 $\mathcal C$ 为实结构的共轭，则 $\langle\mathcal C\Phi_z,x\rangle$ 关于复相位 $z$ 解析，故 $\xi_z^2\Phi_z\langle\mathcal C\Phi_z,\cdot\rangle$ 给出 $P_\theta$ 的算子范数解析延拓；直接用 $\langle\Phi_z,\cdot\rangle$ 则会错误地引入反解析性。阶乘尾保证 $\Phi_z$ 在固定小条带有界，$d$ 连续紧致且在实环面严格为正，缩条带后 $d^{-1}$ 有界。所有积分、分母及近恒等共轭均在有界算子层面使用，无未定义的谱逆或共同稠密域问题。$a_*$ 由已构造的有限范数半阶源和有界极分解因子给出；无需把 $\mathcal A^{-1/2}$ 施加到一般向量。

用实际小除数把算子值 Fourier 系数除以 $e^{ik\cdot\alpha}-1$，指数尾在缩条带后仍按算子范数可和。逐阶检查得
$$
BX_+-XK
 =q(A_+-A-J+S)
 +q^2(C_+-C-JA_++J_2+AS-H_2)+O(h^3).
$$
恰为两条共轭方程；尤其 $JA_+$ 与 $AS$ 的次序不可交换。实际伴随使用 $q=\bar p/T$。长弧的 $\tau\gtrsim T^{-1}$ 与 $R\ge T/W^4$ 给 $\tau R^2\gtrsim T/W^8\to\infty$，故两侧圆弧上均有 $\Re q\ge0$。冻结步的 $\omega\ge c h^2$；从 $\omega X_+^*P_\theta X_+\succeq c h^2 X_+^*P_\theta X_+$ 取下界后，再用 $X_+^*P_\theta X_+=P_\theta+O(h)$。这个顺序不需要误设 $\omega=O(h^2)$（靠近正实方向可以大于该尺度）。平移不变性消去 $\int X_+^*X_+$ 与 $M$ 的差，$\int P_\theta\succeq(\inf d)S$，有界乘积的平方余项为 $O(h^3)$。因此 (8)–(9) 的符号、误差阶和全空间 $e^{Cnh^3}$ 幂界均成立。

**2. 谱低端、核与 Riesz 投影（第 58–76 行）。** 四维对称 Fock 阶数截断的秩为 $\binom{n+4}{4}$，其补空间上的 $\|P(I-\Pi_{\le n})\|$ 受特征阶乘尾控制。对 $S$ 用极小极大原理，$n\asymp\log(1/\delta)$ 即可使 $\delta$ 以上含重数的谱点数量为 $O((1+\log(1/\delta))^4)$。删去各点与区间端点的 $c\delta^2$ 邻域，删去的总长小于 $\delta$；区间外的谱点也由端点裕度处理。谱阈不必固定，后续估计只需逐个 $h$ 选取，无须对阈值作可测性选择。

对任一单位低谱向量 $x$，包括可能的核分量，$\|Px\|\le\sqrt{2\delta}$。截断的是 $dPx=\langle\Phi_\theta,x\rangle$；截断项的 $L^2(m)$ 范数是原函数的至多 $C\|Px\|_{\mathcal H}$，再用角色数平方根 $O(1+n)$ 得点值界。$j$ 阶特征的角色支撑在 $|k|_1\le j$；故低阶不贡献尾，且高阶每项的 Fourier 截断在点值至多额外消耗角色计数的多项式因子，仍由阶乘尾吸收。得到 $C((1+n)\sqrt\delta+\delta)\le C\delta^{1/4}$。特别地，核向量的 $Px$ 连续且几乎处处为零，所以与所有真实 $f_\theta$ 正交。这里没有把任意低谱单位向量的范数误作小量，也未要求低谱端有统一正间隙。

Riesz 矩形仅左边接近 $\operatorname{spec}S$，其余三边一致远离 $[0,1]$；$h/g=O(h^{7/8})$，预解恒等式给 $\|E'-E\|\le Ch/g^2=O(h^{3/4})$。即便 $E'$ 不正交，其像仍 $K$-不变；$x=E'x$ 给 $\|(I-E)x\|\le \|E'-E\|\|x\|$，因而 $\langle x,Sx\rangle\ge c\delta\|x\|^2$。由于 $h/\delta\to0$，(9) 的误差可被高谱耗散吸收。对实际初值，$\|(I-E')X_{\theta_T}^{-1}f_T\|\le C(\delta^{1/4}+h^{3/4}+h)$。上述两个方向都不需要扰动算子正规，亦不需要给 $a_*$ 本身加低谱幂律。

**3. 真实顺序、冻结误差与 $T$ 依赖（第 81–91 行）。** 真实反推是 $v_t=B_t(p)^*v_{t+1}$，故 $v_{T-N}=B_{T-N}^*\cdots B_{T-1}^* f_T$，右端最早作用到初值的是槽 $T-1$。共轭使用相邻的 $X_{\theta_t}^{-1}$ 与 $X_{\theta_{t+1}}$，连续乘积中间因子精确消去；相位和实际投影不冻结。只用 $Z_t=t d(\theta_t)+O(1)$ 替换慢因子为 $T$，得到误差 $O(h(N+1)/T)$，因两复分母的模均 $\gtrsim T$。真实每步是收缩（在整个相关长弧上也可用 $\Re p\ge-1/2$、$|p|^2\ge2Z_t$ 核对），故换项中的真实前缀积范数一致有界。另一侧的 $K$ 幂由 $Nh^3=O(h^{15/16}\log(1/h))$ 一致控制。

在下端 $h=W^{-4}$ 仍有 $N=O(W^{33/4}(1+\log W))=o(T)$。统一地，$hN(N+1)/T$ 与 $N/T$ 均为 $T^{-1}$ 乘有限对数幂，相对 $h^{1/64}\ge W^{-1/16}$ 是 $o(1)$；$Nh^3\le C h^{1/64}$。选固定 $A_0$ 后，高谱因子 $e^{-cNh^2\delta}$ 至多 $C h^{1/64}$，低谱由全空间幂界传播；再压小固定 $\kappa_0$ 可同时满足全部小量条件。回乘并换回真实乘积给 $\|v_{T-N}\|\le C h^{1/64}$；更早槽由收缩传递，最后 $N$ 槽至多贡献 $N/T$。因此 (7) 在整段 $[W^{-4},\kappa_0]$ 上一致。若将推论延至 $h\asymp T^{-1/2}$，当前 $N$ 的选择已无法保证 $N<T/2$；作者稿并未在此范围使用它。

**4. 真实同槽消去、壳求和与物理末槽（第 95–103 行及依赖）。** 在第二变量线性的约定下，$\langle\Delta v_t,b\rangle=d_t\langle v_{t+1},P_tb\rangle$，$\langle v_t,P_tb\rangle=(1-d_t)\langle v_{t+1},P_tb\rangle$；伴随算子里的 $\overline{d_t}$ 因位于内积第一槽恢复成 $d_t$，所以比值是 $Z_t/p$，保留了 [二进稿 (1)–(3)](../theory/B3_nonconformal_transition_dyadic.md#L26) 所需的 $a+pSa=a_*$。若此处改用 $\bar p$，一般复方向的 Haar 项不会消去。此处取绝对值时，消去已经在实际同槽和内完成。

恢复实际分母 $|Z_T+p|\gtrsim T$ 后，半径 $R\asymp r_0$ 的壳长为 $O(r_0)$。伴随均值项每壳给 $C(r_0/T)^{1/64}$。末槽点值给 $C((1+\log T)/\sqrt{r_0}+T^{-2})$，行和与行平均误差给 $O(T^{-1/2})$；因 $r_0\gtrsim T/W^4$，即使乘 $O(\log W)$ 仍趋零。前缀端点与末槽直接项给 $C(r_0/T)\eta(\sqrt T/W)+C/T$；$\sum r_0/T=O(\kappa)$，故只要 $\eta\to0$。固定 $0<\kappa\le\kappa_0$，先取 $T\to\infty$：内段上极限 $\le C\kappa^{1/64}$，外段由二进稿 (A) 对固定 $\kappa$ 为 $o(1)$，其中前一常数不依赖 $\kappa$。再令 $\kappa\downarrow0$。最后用[低弧](../theory/B3_nonconformal_linear_depth.md#L5)和[直线低段、连接段](../theory/B3_nonconformal_normal_rate.md#L85)的既有界补齐真实 Duhamel 层系数。

这还可接回实际物理末槽。写 $\Xi=\operatorname{diag}(\xi_t)$、$h_L=(I-\mathcal A)^Ly$、$J$ 为采样、$D_{T,L}$ 为变形积分得到的归一化 Duhamel 系数。[实际层 resolvent (8)](../theory/B3_matchedrow_general_metric_forcing.md#L105) 与[严格历史固定点分解 (1)](../theory/B3_matchedrow_residual_stability.md#L21) 给
$$
 \xi_T r_T^{(L)}
   = [\widetilde r^*-\widetilde M^L\widetilde r^*]_T
      +\xi_T h_L(\theta_T)+D_{T,L}.
$$
第一项由实际 $\widetilde r_T^*\to0$ 及真实固定点传播的[一致界 (5)](../theory/B3_matchedrow_residual_stability.md#L91)趋零。理想项也有直接点值验证：$Pa_*=y$，$a_*\perp\ker S$，且 $h_L=P(I-S)^L a_*$。谱定理给 $(I-S)^L a_*\to0$ 于 Fock 范数；$P$ 的实际特征点值映射到 $C(\mathbb T^2)$ 有界，故这一项对相位一致趋零。$\xi_T^{-1}$ 一致有界，结论回到原单位物理残差。

## 发现与最终范围

未发现阻断此固定系统线性深度充分性行的缺口。建议采用时显式附上末槽三项恒等式，并写明先固定 $m,M$ 再取极限。$1/64$ 是**伴随均值的 $h$ 幂**，不是物理残差的 $T$ 幂；定性 $\eta\to0$ 仍用于其他项，未证明 $\eta(\sqrt T/W)\log W\to0$。已有标量反例只否定丢弃真实因果配对后的包络路线；不能充当同系统、同算法、同目标的必要深度下界。此次不据此给出最优率、全冻结域或任意联合路径的分类，`answers_original_contract=false`。
