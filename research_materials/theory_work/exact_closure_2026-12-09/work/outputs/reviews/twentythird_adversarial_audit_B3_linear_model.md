# B3.6 独立对抗审查：线性深度的实际分段与标量模型

**父题：`NEEDS_REVISION`，`answers_original_contract=false`。** 固定混合度量系统在 $L\asymp T$ 时，尚未控制实际长弧上 $|p|>T/\mathscr W(T)^4$ 的带符号末槽积分。标量模型不能判定原系统在这个区间收敛还是失败。

**子定理：`PASS`。** 真实低段、连接段和长弧的 $|p|\le T/\mathscr W(T)^4$ 部分均趋零。抽象模型使用一个固定有限源谱测度和原系统的末槽分母，满足稿中列出的标量包络；其完整带符号层系数在 $L_n\asymp T_n$ 上确有严格正下极限。该反例只排除从这些标量约束推出线性深度收敛。

## 归档与证据

- `reviewer_id`: `chat_023e0761-85a1-00f4-6cdf-bac40e7a7932`
- `review_role`: `adversarial_audit`
- `independence_confirmed`: `true`（独立推导，未读逐式报告）
- `covered_questions`: `B3.6` → `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`（冻结登记值）
- `reviewed_artifacts`（实测整文件 SHA-256，仅核下列行）：
  - `outputs/theory/B3_nonconformal_linear_depth.md` → `f0ecfe2218a83c797f72af4ec6d0c9c5a735a04834830625e7141dd0d8f9816c`，第 1–84 行，与指定值一致。
  - `outputs/theory/B3_nonconformal_normal_rate.md` → `c07eebc95e87df960aaabe7d7c354a274d3227d6b41693ac3fe664e91232c1f0`，第 32–89 行，核原轮廓、弧长与末槽界。
  - `outputs/theory/B3_matchedrow_general_metric_forcing.md` → `9c500ed74c3003530221df244bd90d98528c7541b91af312d45d18e686750f3f`，第 99–120 行，核实际分母、层系数和有序因果接口。

## 核查

### 1. 真实低段和低模长弧（新稿第 5–33 行）

线性深度使 $D=L\asymp T$；因此 $D\log(1+T/D)\asymp T$，且实际末槽的 $|Z_T+p|\gtrsim T$。由原能量与直接分子项得到 $|U_T(p)|\lesssim T^{-1/2}B(p)$，圆上 $|w|^{-L}\le e$。这一步仍使用真实 $U_T$ 及真实 $B$。

在 $w=re^{i\theta}$ 上，$|p|=r/|1-re^{i\theta}|$。若 $R_0\le cD$ 且 $c$ 充分小，则 $|p|\le R_0$ 给 $|\theta|\gtrsim R_0^{-1}$；用 $|p|^{-1/2}|dp|=r^{1/2}|1-re^{i\theta}|^{-3/2}d\theta$ 积分，得 $O(\sqrt{R_0})$。对于 $R_0>cD$，全圆的 $O(\sqrt D)$ 同样给所需界。取 $R_0=T/\mathscr W(T)^4$，充分大时 $V\ll R_0\ll D$。于是实际低模长部分至多
$$
C\varepsilon(V)\mathscr W(R_0)^2\sqrt{R_0/T}
\le C\varepsilon(V)\longrightarrow0 .
$$
直线低段和连接段的原估计不要求 $L=o(T)$，在这里仍分别为 $O(T^{-s/2})$ 和 $O(T^{1/4}\mathscr W(V)^2/D)$。因此剩余确实只有所报长弧部分。取 $\theta=x/L$ 给出 $p/L\to (1-ix)^{-1}$、$w^{-L}\to e^{1-ix}$，在有界 $x$ 区间一致；它说明这个尺度上系数相位没有越来越快的振荡，本身还不够证明任何正下极限。

### 2. 固定有限谱与实际分母（第 35–60 行）

$z_n=Z_{T_n}\asymp T_n$，故 $\log z_n\asymp 2^n$、$\log\log z_n\asymp n$，从而 $\sum_n\mathscr W(z_n)^{-4}<\infty$。去掉有限初项后的序列定义一个固定的对角正收缩及单个 $\ell^2$ 源 $u$，没有为每个 $n$ 改换谱测度。其第 $n$ 个 resolvent 分量模为 $\sqrt{z_n}\mathscr W(z_n)^{-2}/|z_n+p|$。对照 (4) 得到精确比例
$$
\frac{|b_n(p)|}{|(F_\nu(p))_n|}
=\mathscr W(z_n)^2\,\frac{|p|}{|z_n+p|}.
$$
在 $\Re p\ge-1/2$，$|z_n+p|\gtrsim z_n+|p|$。若 $e^e\le |p|<z_n$，设 $s=z_n/|p|$，则 $\mathscr W(z_n)/\mathscr W(|p|)\le1+\log s$，且 $s^{-1}(1+\log s)^2$ 一致有界；若 $|p|\ge z_n$，直接用单调性。因此 $B_*(p)=\sup_n|b_n(p)|$ 也服从同一个抽象谱包络。$\sqrt{|p|}\|F_\nu(p)\|_2\to0$ 由有限谱质量支配收敛得出，右半平面内方向一致。

模型 $\mathcal U_n=\sqrt{z_n}b_n/(z_n+p)$ 保留实际末槽分母，但其分子由模型指定。线性深度下 $\sqrt{z_n}\asymp \sqrt{D\log(1+T_n/D)}$，故不存在靠违反长弧能量尺度获得的正下界。模型也满足 $|p|=O(\sqrt{T_n})$ 时 $\mathcal U_n=O(|p|/T_n^2)$；直线低段的系数积分为 $O(T_n^{-1})$，连接线也消失。长弧低模长部分用与实际项相同的截断估计，因其有统一的标量包络，也趋零。

### 3. 完整带符号层系数和严格正下极限（第 62–72 行）

对每个固定 $n$，模型的极点 $-z_n$ 在变形域外；$\mathcal U_n(p)=O_n(|p|^{-2})$，右侧闭合大弧积分消失。因此可直接用实际同样的带方向轮廓计算系数。代入 $p=w/(1-w)$，含 Jacobian 的生成函数为
$$
p(1+p)\mathcal U_n(p)=z_n^{-2}w^2[1-(1-z_n^{-1})w]^{-3}.
$$
在 $L\ge2$ 时，二项级数的对应项为 $z_n^{-2}\binom L2(1-z_n^{-1})^{L-2}$；没有遗漏移位或层系数相位。令 $c_n=L_n/z_n$。线性深度使 $c_n\in[a,b]\subset(0,\infty)$；用 $\log(1-z_n^{-1})=-z_n^{-1}+O(z_n^{-2})$，系数在整个区间内一致等于 $\tfrac12c_n^2e^{-c_n}+O(z_n^{-1})$，故下极限至少为 $\tfrac12 a^2 e^{-b}>0$。这里无需 $Z_T/T$ 有极限。减去所有已消失的段，剩余弧的带符号积分也保有同样的正下极限（取实部，亦推出模的下界）。

### 4. 反例的适用范围（第 74–84 行）

反例使用的是实际分母和一个**另造的**固定源谱。它没有实现同一个实际 $b_p(\theta_t)$ 驱动下的有序因果响应。由真实 (9) 从 $H_0=0$ 展开，源加在第 $t$ 步后，经历 $B_{t+1}$ 到 $B_{T-1}$，矩阵作用次序为 $B_{T-1}\cdots B_{t+1}$。改用第二变量线性时，真实读出是 $\langle f_T,H_{T-1}\rangle$，源系数可从第二变量不带共轭地提出。故所列有序读出式正确，模型没有给出这笔配对的实际下界。

稿中「全谱或局部谱支撑权」的排除范围应限于 §2 明确实现的标量包络、能量与解析约束。反例排除了依赖这些信息及轮廓相位的一般推论；它不排除加入真实谱的定量局部分布、真实共同强迫或有序读出的额外估计，也不给出原物理系统、线性路径或任何父题全称的反例。
