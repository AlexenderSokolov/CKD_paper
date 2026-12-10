# 第八轮八份稿件的原合同覆盖审计

**按八稿各自声称的最强范围合并，原题新增闭合 0 项。原账本仍为 53/62，9 项 PARTIAL，总状态 INCOMPLETE。** 审计人 `/root/scope08`。本审计只比较合同、量词和覆盖关系，不作数学签核。稿件能否登记须另据同版非作者复核。以下把[第七轮余项](../../run07/integration/remaining.json)作为增量基线。

[注册表](../../../../plan/04_QUESTION_REGISTER.json)的文件散列、全部 62 个问题的规范化散列与[原账本](../../../CLOSURE_LEDGER.json)一致，五张任务卡与注册表逐项相符。八份清单的 80 条文件及依赖记录对应 52 个不同文件，SHA-256 全部相符。下表短码为各清单 SHA-256 前 12 位。合同依据为 [A 卡 §10](../../../../tasks/A_L1_L2_ALL_REMAINING.md)、[B 卡 §§2、6–7](../../../../tasks/B_DEPTH_ALL_REMAINING.md)及[整合卡](../../../../tasks/99_INTEGRATION.md)。

## 八份稿件分别覆盖什么

B 线各结论均固定一个真实紧致有限频 AR(2)、实际正定度量、相邻初态与真实物理输出 $y=Bz$，从零预测开始，单位增益，末槽 $T$ 已揭晓 $T-1$ 个标签。两算法分开计层。source 的坏槽结论均要求 $y$ 在轨道上非恒零，若恒零则残差恒零。对原规定幂调度 $L_T=\max(1,\lfloor cT^\beta\rfloor)$ 先固定 $c>0$ 和 $\beta$。记
\[
 \Lambda=\limsup_{T\to\infty}
 \frac{\log\lVert r_{T,\mathrm{src}}^{(L_T)}\rVert}{L_T\log(T/L_T)}
 \qquad (0<\beta<1,\ \log 0=-\infty).
\]

| 稿件与原题 | 新增覆盖 | 结论边界 |
|---|---|---|
| [crossing](../crossing/last_crossing_v01.md) · [清单](../crossing/manifest.json) `3b36f4b5f3b6` · B3.3-paths、B3.4、B3.6 | 任意算术、每个指定初相和分量，$1/2<\beta<1$ 有 $\Lambda=1$，新增 $(1/2,2/3]$。对整个 $0<\beta<1$，若 $\Lambda<1$ 则每个标量入口都满足文中式 (2) 的指数小量界。 | 只要一个投影违反该界便可推出 $\Lambda=1$。满足该界本身推不出成功。$\beta=1/2$ 未由无条件结论覆盖。 |
| [source](../source/clustered_plateaus_v01.md) · [清单](../source/manifest.json) `29c2649e7ca7` · 同上三题 | 连续秩 $r$ 下，任意算术、每个初相和分量只要 $0<\beta<\beta_r=[1+(r+1)(r+2)/2]^{-1}$，就有 $(1-2\beta)/(1-\beta)\le\Lambda\le1$。若某固定 $\delta>0$ 使正文式 (3) 在无界整数尺度成立，范围扩至满足该条件的 $0<\beta<1/2$。 | 正下界已排除最终满足任意固定有限容差。最大上极限、逐槽发散、跨调度共用坏槽均未由此推出。秩一仍保留[旧稀疏除数法](../../Bsource_completion/sparse_divisors_v01.md)的 $\beta<1/3$ 失败判定。 |
| [tail](../tail/finite_depth_v01.md) · [清单](../tail/manifest.json) `d6758acdd473` · B3.4、B3.6 | 非恒定轨道、非零输出，任意算术。对 $\varepsilon_T>0$、$\lvert\log\varepsilon_T\rvert=o(T)$、$\lVert r_T^*\rVert=o(\varepsilon_T)$，含每个固定正容差，式 (2) 把同前缀 source 全尾最小深度 $n_T$ 定到加法 $O(1)$，并给出 $n_T/T\to c_*$。 | 两个相邻层的最大求解误差与全尾求解误差同阶，转到物理残差须计入 $r_T^*$。式 (5) 的奇偶阶对数修正限固定正容差且压力和导数偏差均有界，包括次指数逆除数域。未判逐槽首达或单个临界层。 |
| [joint](../joint/finite_drive_v01.md) · [清单](../joint/manifest.json) `997afb73698a` · B3.3-universal、B3.3-paths、BP.2 | 任意实际度量有式 (6)、(9) 的有序传播估计。分离椭圆类及稿内特殊双圆耦合类有 $\eta_K\le Ce^{-bK}$，适用下列 $p=1$ 检验。 | 分离椭圆要求各活动平面互相正交且与活动符号方向正交。耦合双圆限 §1 的块结构、满二维环面及静态正交条件。式 (9) 定量控制移轴中段，其余项用联合趋零。 |
| [frame](../frame/complex_orbit_v01.md) · [清单](../frame/manifest.json) `26ac4245bfe3` · 同上三题 | 合并重频后，活动旋转为满乘积闭包，可有独立符号及静态分量，实际度量任意混合。$\eta_K\le Ce^{-b\sqrt K}$，接 joint §§2–3 得 $p=1/2$ 检验。 | 此证明单独不含一般共振子环面。 |
| [resonant](../resonant/ideal_localization_v01.md) · [清单](../resonant/manifest.json) `a7b52639605e` · 同上三题 | $\eta_K\le Ce^{-b\sqrt K}$ 扩至任意实际度量和全部频率关系，含有限因子。接 joint §§1–3 得 $p=1/2$ 检验。 | 应用范围已包含 frame。两特殊度量类仍用较强的 $p=1$ 检验。消去几何限制后仍有算术充分条件。 |
| [spectral](../spectral/log_envelope_v01.md) · [清单](../spectral/manifest.json) `5556d5bdc777` · B3.6 | [固定立方系统](../../Bspectral_edge/physical_spectral_edge_v01.md)的 matched row 原对数调度，第一物理坐标绝对误差及双输出欧氏误差的窗口最大值都有全窗口上界和子列下界。第一坐标的逆谱矩发散从三阶扩至每个大于二的阶数。 | 上界依赖 frame 的有限合成估计。下界独立于 frame，只保证无界子列的窗口最大值，不能推到每个窗口或每个槽。 |
| [arithmetic](../arithmetic/critical_primitive_v01.md) · [清单](../arithmetic/manifest.json) `f2e1ace9dc9e` · A-L2.3 | $\sigma=2$，可实现频率内域中有稿内半径 $2^{1-m}$ 的闭正方形，$m\ge4$ 为整数，$0<\kappa\le 2^{-6(52+4m)-34}$。任意合法半径区间含单点，所有充分大整数 $N$ 均有 $\sup D_N^2/V^2\asymp\sup D_N^2\asymp M_N^4/N$，$M_N=\log N/\log\log N$，比值限 $V>0$。 | 先冻结参数组，再对每个 $N$ 选合法系统。式 (15) 完整分类施加算术条件前的独立双频可实现性，每种可行几何都有某个这样的正方形。未分类较大指定 $\kappa$ 下的非空性与最坏率。 |

## 合并后仍需判定的量词

**A-L2.3** 的 A-FAMILY 仍缺 $\sigma=2$ 在上述及原有充分域外的非空参数组，以及 $\sigma>2$ 在[内域严格见证条件](../../run07/arithmetic/primitive_shell_v01.md)和其他旧域之外的情形，含极值常数及可能只在边界实现者。A-ENDPOINT 与 A-VALLEY 均固定 $\alpha=(\sqrt2-1,2-\sqrt3)$ 及原物理轨道，须判定 $\inf_{0\ne h\in\mathbb Z^2}\lVert h\rVert_\infty^2\lVert h\cdot\alpha\rVert_{\mathbb T}$ 是否为正，并确定 $\liminf_N\log(ND_N^2/V^2)/\log M_N\in[3/2,2]$ 的准确值。

**B3.3-paths 的 S-POWER-FIXED** 先扣除[第七轮相位定理](../../run07/phase/common_exception_v01.md)及旧等距、有限闭包、非零 Perron 均值、弱度量、稀疏除数和振荡等已判域。对余下指定相位与分量，失败与否尚需处理 $\beta_r\le\beta\le1/2$ 中未获间隙检验或其他判定的情形，含两个端点。若至少一个入口违反 crossing 式 (2)，也已判定失败。仅有正下界的域仍可能缺匹配指数。原正对数调度已判，$\beta=1$ 沿用既有压力分类和临界测试。

**B3.3-universal 与 B3.3-paths 的 matched row 部分。** 用 joint §1 合并角色后的最短词长及逆除数最大值 $D(k)$。表中两种 $p$ 各给两项充分条件。

- $\log\log(e+D(k))=o(k^p)$ 时，对每个固定系统、每个 $\varepsilon>0$，存在一个门槛使所有超过门槛的整数 $T,L$ 均达标。由此全部有限指数逆除数增长率在任意实际度量、任意闭包上均已包含。
- $\log\log\log(e^e+D(k))=o(k^p)$ 时，所有发散且 $L=O((\log T)^d)$ 的路径成功，$d>0$ 固定。原正对数斜率全部在内。

M-ALL 仍需在这些检验、[旧截断判据](../../run07/joint/truncated_discrepancy_v01.md)及其他已知正域之外证明每个固定系统的一致尾，或给同一个固定合法系统和明确的无界违例路径。M-PATHS 还须分别对未覆盖系统的原取整对数及幂路径（含 $\beta=1$）判定，检验外或临界等号不能自动判失败。source 全联合全称已有固定反例。可选的协方差、夹层、切向驱动及因子化路线不另加合同义务。

**BP.2、B3.4、B3.6。** BP-DUHAMEL 仍缺未覆盖增长域的同轨道真实有序强迫差比较及宣称紧性所需的物理下界。NECESSITY-GROWTH 区分给定层、首次达标层和此后全达标的最小层。保留[固定前缀分类](../../Bpropagation_run06/fixed_prefix_depth_classification_v01.md)和 [matched row 固定正容差首达预算](../../Bdepth_firsthit/physical_first_hit_v02.md)的非等号结论与等号夹界。扣除 tail 已匹配范围后，两算法仍须在各自未覆盖的增长前缀、同系统、同物理目标、同精度与路径上配对充分和必要深度，保留固定点底噪及相消。

**B3.6 的 Q-FINE-RATE。** 限定 spectral 的固定立方系统与 matched row。对每个固定 $c>0$，令 $E_c(T)$ 为第一坐标绝对残差或双输出欧氏残差在 $\lceil T/2\rceil\le t\le T$、$L(t)=\max(1,\lfloor c\log t\rfloor)$ 下的最大值，$H_T=\log\log T/\log\log\log T$。存在 $b_0>0$ 使所有充分大整数 $T$ 满足
\[
 E_c(T)\le C_c(\log T)^{-1/2}e^{-b_0\sqrt{H_T}}.
\]
对每个 $a>\tfrac12\log(9/2)$ 有 $\limsup_T(\log T)e^{aH_T}E_c(T)=\infty$，故任何纯对数幂指数大于 1 的全窗口上界都不成立。$\liminf_T[-\log E_c(T)]/\log\log T$ 目前缩至 $[1/2,1]$，仍缺准确指数及同量词的双边包络。Q-EDGE 的 $q_*=1$ 保持不变。对第一物理坐标，任意 $\epsilon>0$ 有 $y\notin\operatorname{ran} A^{1+\epsilon}$，$y\in\operatorname{ran}A$ 与否仍未定。这个端点不另立合同义务。

**I0.1–I0.3** 仍须待六个数学父题闭合后完成七卷全量终审、最终冻结内容实际同步、活动停止或合法交接、干净复算、归档及包外回执。阶段性结果不能代替终验。
