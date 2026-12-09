# 第二十三轮逐式审查｜B3.6 线性深度的长弧截断与标量模型

**局部结果：PASS。冻结父题 B3.6：NEEDS_REVISION，仍开放。** 对真实固定系统，线性深度下可去掉原直线低段、连接段和长弧上 $|p|\le T/\mathscr W(T)^4$ 的部分。抽象模型保留同一个有限半阶源谱、真实末槽分母及稿中标量包络，完整有符号层系数仍有严格正的下极限。这个下界适用于标量模型；真实 matched row 在 $L\asymp T$ 时是否收敛仍未知。

- 审查者：`chat_4f401078-aa05-0943-1e7f-350f4a9fecae`；角色：`equation_audit`。受审稿未列作者；本人在接收已冻结稿件后独立核算，未参与稿件推导。
- [受审稿](../theory/B3_nonconformal_linear_depth.md) SHA-256：`f0ecfe2218a83c797f72af4ec6d0c9c5a735a04834830625e7141dd0d8f9816c`。依赖核对到[内移轮廓稿](../theory/B3_nonconformal_normal_rate.md)第 32–95 行及[一般度量强迫稿](../theory/B3_matchedrow_general_metric_forcing.md)第 99–121 行。
- [冻结 B3.6](../../plan/04_QUESTION_REGISTER.json#L907) 条目 SHA-256：`692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`。条目要求在同一冻结系统域、算法、路径与精度量词下配对充分和必要结果，并完成 B2/B3/BP 父覆盖。

## 独立逐式核对

### (1)–(3)：真实低模长弧段与中央尺度（第 7–33 行）

固定 $L\asymp T$ 的比较常数，则充分大时 $D=L$，$D\log(1+T/D)\asymp T$。实际末槽公式的分母满足 $|Z_T+p|\ge Z_T-1/2\gtrsim T$，历史源能量至多 $CB(p)\sqrt{D\log(1+T/D)}$，直接分子项为 $O(B(p))$，故长弧上 $|U_T|\le CT^{-1/2}B(p)$。实际层系数权满足 $|w^{-L}|\le e$。

写 $w=re^{i\theta}$、$r=D/(D+1)$，则 $|1-re^{i\theta}|^2=(1-r)^2+2r(1-\cos\theta)\asymp(D+1)^{-2}+\theta^2$（$|\theta|\le\pi$），并且

$$
|p|=\frac{r}{|1-re^{i\theta}|},\qquad
|p|^{-1/2}|dp|=r^{1/2}|1-re^{i\theta}|^{-3/2}d\theta.
$$

若 $R_0\le cD$、$c$ 足够小，$|p|\le R_0$ 蕴含 $|\theta|\gtrsim R_0^{-1}$，积分上界为 $C\int_{c'/R_0}^{\pi}\theta^{-3/2}d\theta\le C\sqrt{R_0}$，空积分域取零。若 $R_0>cD$，全圆积分 $O(\sqrt D)$ 也为 $O(\sqrt{R_0})$。于是式 (1) 成立。长弧上 $|p|\ge V$，代入实际包络并对 $\mathscr W$ 用单调性，得到式 (2)。$R_0=T/\mathscr W(T)^4$ 最终落在 $[V,D]$ 且 $\mathscr W(R_0)\le\mathscr W(T)$，因此该段上界为 $C\varepsilon(V)\to0$。旧直线低段和连接段使用内移轮廓稿已分开的两项，同样趋零。

中央尺度 $\theta=x/L$ 上，$1-re^{ix/L}=(1-ix)/L+O(L^{-2})$，余项在任意固定紧 $x$ 区间一致，且 $r^{-L}e^{-ix}\to e^{1-ix}$。故式 (3) 成立：这一尺度的层权有固定的相位轮廓，单凭 $L$ 增大不能在该尺度上得到更强的振荡估计。

### 固定有限源谱与实际末槽分母（第 37–60 行）

$T_n=2^{2^n}$，真实 $z_n=Z_{T_n}\asymp T_n$。删去有限初项后，$\lambda_n=z_n^{-1}\in(0,1)$，且 $\mathscr W(z_n)\asymp 2^n/n$，故 $u=(\mathscr W(z_n)^{-2})_n\in\ell^2$。取固定对角算子 $\mathcal S=\operatorname{diag}(\lambda_n)$、$y_\nu=\mathcal S^{1/2}u$；式 (4) 之前的 $F_\nu$ 正是 $(I+p\mathcal S)^{-1}y_\nu$。测试指标 $n$ 选择已固定的谱原子，谱测度 $\nu$ 不随前缀重新选择。由 $|1+p\lambda|\gtrsim1+|p|\lambda$ 和有限测度下的支配收敛，$|p|\|F_\nu(p)\|^2\to0$ 对 $\Re p\ge-1/2$ 上的方向一致。

$b_n=z_n^{1/2}p/(z_n+p)^2$，故 $\sqrt{z_n}b_n/(z_n+p)=z_np/(z_n+p)^3$，两者唯一可能极点 $-z_n$ 在旧直线左侧。直接与同一 $F_\nu$ 的第 $n$ 分量比较，得到

$$
\frac{|b_n(p)|}{|(F_\nu(p))_n|}
=\mathscr W(z_n)^2\frac{|p|}{|z_n+p|}
\le C\mathscr W(z_n)^2\min(1,|p|/z_n).
$$

若 $|p|\ge z_n$，用 $\mathscr W$ 的单调性。若 $e^e\le |p|\le z_n$，令 $s=z_n/|p|$；$\log\log |p|/\log\log z_n\le1$ 给 $\mathscr W(z_n)/\mathscr W(|p|)\le1+\log s$，而 $s^{-1}(1+\log s)^2$ 有界。于是稿中包络成立，且同一 $\varepsilon(V)$ 可用于所有 $n$。式 (4) 保留实际分母 $z_n+p$；其分子倍率 $\sqrt{z_n}$ 在 $D=L\asymp T_n$ 时与 $\sqrt{D\log(1+T_n/D)}$ 同阶，满足所声明的标量能量上界（相差固定常数）。它没有实现逐槽能量递推。

### (5)：完整有符号系数及严格正下极限（第 62–72 行）

$p=w/(1-w)$ 给 $z_n+p=z_n[1-(1-z_n^{-1})w]/(1-w)$。于是 $p(1+p)\mathcal U_n$ 精确化为 $z_n^{-2}w^2[1-(1-z_n^{-1})w]^{-3}$。这在闭单位盘附近解析，$w=1$ 可去，唯一可能极点 $w=(1-z_n^{-1})^{-1}>1$。按 Cauchy 公式和 $dw/w=dp/[p(1+p)]$，其系数就是以同一方向计算的 $\frac1{2\pi i}\int w^{-L}\mathcal U_n\,dp$，未对被积函数取模。在 $p$ 平面上 $\mathcal U_n=O_n(|p|^{-2})$，故固定 $n,L$ 的右侧闭合外弧积分消失，内移并分段不改变系数。二项式级数提取 $w^{L-2}$ 给 $\binom{L}{2}(1-z_n^{-1})^{L-2}$；式 (5) 的 $z_n^{-2}$ 与指数均正确。

写 $x_n=L_n/z_n$；对任一 $L_n\asymp T_n$，$x_n$ 最终位于某个固定 $[a,b]\subset(0,\infty)$。$z_n^{-2}\binom{L_n}{2}=\tfrac12 x_n^2+O(z_n^{-1})$，同时 $(L_n-2)\log(1-z_n^{-1})=-x_n+O(z_n^{-1})$，误差对该区间一致。因此完整有符号系数为 $\tfrac12 x_n^2e^{-x_n}+O(z_n^{-1})$，下极限至少 $\min_{x\in[a,b]}\tfrac12 x^2e^{-x}>0$。在模型的旧直线低段与连接线，$|p|\lesssim\sqrt{T_n}$，由 $|\mathcal U_n|\lesssim |p|/T_n^2$、段长 $O(\sqrt{T_n})$、$|w^{-L_n}|\le e$，积分为 $O(T_n^{-1})$。模型长弧的低模长部分也满足 (1)–(2)，故剩余长弧的有符号积分与该正实系数仅差 $o(1)$；准确地说，其实部及模长均有严格正下极限。

### 有序因果项与结论边界（第 74–84 行）

由 $H_t=B_tH_{t-1}+d_t f_t\,\xi_t b_p(\theta_t)$ 及 $H_0=0$ 逐次展开，注入于槽 $t$ 的向量依次受 $B_{t+1},\ldots,B_{T-1}$ 作用，故积从左到右为 $B_{T-1}\cdots B_{t+1}$，$t=T-1$ 时为空积。取第二变量线性的 $\langle f_T,H_{T-1}\rangle$，标量 $d_t\xi_t b_p(\theta_t)$ 不共轭；这与依赖稿中使用第一变量线性时的 $\langle H_{T-1},f_T\rangle$ 表示同一实际读出。

**B3-LINEAR-01（父题未闭合）：** 反例否定的是从有限半阶源谱、所示谱包络及标量能量/分母界出发，即使保留解析性和完整层权相位，也足以推出线性深度收敛的推论。$\nu$ 并非真实系统的源谱；$b_n$ 和 $\mathcal U_n$ 也没有实现真实强迫与逐槽有序历史项的耦合。式 (5) 因而不给实际 Duhamel 或物理末槽任何正下界。真实剩余长弧的有符号估计、固定实例的线性深度及冻结 B3.6 全域的充分与必要结果配对仍未解决。
