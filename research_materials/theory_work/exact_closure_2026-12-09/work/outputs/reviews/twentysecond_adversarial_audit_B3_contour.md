# B3.6 独立对抗审查：内移轮廓与真实 matched row 末槽

**父题：`NEEDS_REVISION`，`answers_original_contract=false`。** 新稿扩大了固定混合度量实例的充分路径区间。该实例的 $L\asymp T$ 仍未由此解决，必要率、未匹配区间及 B2/B3/BP 的全域覆盖也未闭合。

**子定理：`PASS`。** 对同一个实际固定系统、同一真实标签和原 matched row 末槽，轮廓变形及能量估计成立。物理残差沿 $L\to\infty$ 且 $L=O\!\big(T(\log\log T)^{3/2}/(\log T)^2\big)$ 的联合路径趋零，包含每个固定 $0<\beta<1$ 的 $L\to\infty,\ L=O(T^\beta)$，也包含所写对数端点的任意固定常数倍。

## 归档与证据

- `reviewer_id`: `chat_023e0761-85a1-00f4-6cdf-bac40e7a7932`
- `review_role`: `adversarial_audit`
- `independence_confirmed`: `true`（独立推导，未读逐式报告）
- `covered_questions`: `B3.6` → `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`（冻结合同值）
- `reviewed_artifacts`（实测整文件 SHA-256；只核所列行）：
  - `outputs/theory/B3_nonconformal_normal_rate.md` → `c07eebc95e87df960aaabe7d7c354a274d3227d6b41693ac3fe664e91232c1f0`，第 1–95 行，与指定值一致。
  - `outputs/theory/B3_matchedrow_general_metric_forcing.md` → `9c500ed74c3003530221df244bd90d98528c7541b91af312d45d18e686750f3f`，第 19–33、70、95、97–141、166 行，核真实矩阵、理想层及强迫接口。
  - `outputs/theory/B3_fixed_nonconformal_high_frequency_compact.md` → `ad3cadb0f8bb95a7d3fd4a515d660e9808a53c7b83ca8d918d81923902f3d62a`，第 12–65 行，核固定系统、半阶源及实际强迫截断。
  - `outputs/theory/B3_matchedrow_residual_stability.md` → `004f45ef46a3caa992dd04673ce3b791a1877f1d82e09f8223b2a34a0b5e9b96`，第 19–32、100–110、154–163 行，核真实物理残差的拼接接口。
  - `plan/04_QUESTION_REGISTER.json` → `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`，登记项 `B3.3-paths`、`B3.3-universal`、`B3.6`，仅核量词与父任务范围。

## 核查

### 1. 真实强迫和解析域（新稿第 9–37、56 行）

$Z_tg_p(t)=b_p(\theta_t)$ 来自同一个 $F_p$、同一个理想 Haar 算子和原 matched row 的经验行分母。截断仍作用于 $d_GF_p$，对整个 $\Re p\ge-1/2$ 有 Fock resolvent 界 2。由 $y=\mathcal A^{1/2}u$，$|p|\|F_p\|_{\mathcal H}^2$ 被常数乘以 $\int |p|\lambda/(1+|p|\lambda)^2\,d\mu$ 控制。这个上界只依赖 $|p|$，支配收敛给出方向一致的衰减，故尾上确界 $\varepsilon(V)\to0$ 合法，无须先求加权谱尾。

实际 $\widetilde A$ 为下三角、对角 $1/Z_t>0$，其中 $Z_t\ge1$ 来自对角核为 1。其有限前缀极点 $-Z_t$、以及正收缩 $\mathcal A$ 的理想 resolvent 可能的奇点，均在 $\Re p\le-1$。在 $\Re p>-1$ 内，$F_p$ 还可用 Fock 表示作逐点解析的版本；因此实际采样和 $U_T$ 都解析，轮廓上不涉及对一般 $L^2$ 元素取点值的问题。$w^{-L}=(1+p)^L/p^L$ 额外可能的极点仅在 0。

### 2. 方向、拼接和无穷远（第 30–56 行）

真实强迫的归一化末槽生成函数为 $p(1+p)U_T(p)$。提取第 $L$ 层用 $w^{-L}\,dw/w$，而 $dw/w=dp/[p(1+p)]$，恰好消去两个因子，留下 $(2\pi i)^{-1}\int w^{-L}U_T\,dp$。没有额外的 $w^{-1}$、$p$ 或 $1+p$。在 $w=e^{i\vartheta}$ 上，$p=-\tfrac12+\tfrac i2\cot(\vartheta/2)$，原直线方向从上到下。新轮廓的方向是沿低段向下，接下方水平线向右，从左下交点经 $p=D$ 绕到左上交点，再沿上方水平线向左。这一闭曲线对 0 的绕数为 1。

等值圆内部配对的是 $|w|<r$。0 在其中，新轮廓和截断后的旧轮廓之间则在圆外，不跨 0，也不碰上上述 resolvent 的奇点。可用以 $-1/2$ 为中心、向右的有限大半圆闭合旧直线；半径取到足以包住等值圆时，两条闭曲线围住同一个极点。固定 $T,L$ 时，$\widetilde A$ 可逆，实际有限行给 $\| \Xi g_p\|=O_T(B(p))$，于是 $U_T(p)=O_T(B(p)/|p|)$。外弧上 $|w|^{-L}$ 对固定 $L$ 有界，积分为 $O_T(R^{-1/2}\mathscr W(R)^2)$（$R$ 为截断半径），趋零。该截断只用于每个 $(T,L)$ 的精确积分等式；联合极限不依赖这个 $O_T$ 的一致性。

$D\ge8V$ 保证水平交点存在，且左交点实部与 $-1/2$ 的差为 $O((1+V^2)/D)$。连接线位于圆外，$V\le|p|\le CV$；长弧的实部最小在两端，利用圆方程得 $V\le |p|\le D$。低段 $|w|=1$；连接线与长弧均有 $|w|^{-L}\le(1+1/D)^L\le e$。三段完整拼接，没有留下仍在无穷直线上的高频尾。

### 3. 实际末槽分母与长弧能量（第 58–91 行）

对单位 $f_t$ 的方向设 $a_t=1-d_t$、$b_t=d_t\xi_t b_p(\theta_t)$。$\lvert a_t z+b_t\rvert^2-\lvert z\rvert^2\le |b_t|^2/(1-|a_t|^2)$ 来自配平方；正交分量不变。这给出稿中比值 $|p|^2/(|p|^2+2Z_t\Re p)$。连接线上 $|p|^2\ge V^2\ge2Z_t$，比值至多 2。长弧上 $2\Re p=\tau|p|^2-1$，比值可写成 $1/(1+\tau Z_t-Z_t/|p|^2)$，其分母至少为 $\tfrac12+\tau Z_t$。由 $Z_t\asymp t$、$\tau\asymp1/D$，每步耗散后的源代价至多 $C/(1+t/D)$ 倍的 $B(p)^2$。积分比较 $\sum_{t\le T}(1+t/D)^{-1}\le D\log(1+T/D)$ 给出第 75 行的平方根增益。

真实末槽仍除以 $Z_T+p$；全新轮廓上 $|Z_T+p|\ge Z_T-1/2\ge Z_T/2\gtrsim T$。由 $p=w/(1-w)$，全等值圆上 $|p|^{-1/2}|dp|=r^{1/2}|1-re^{i\theta}|^{-3/2}d\theta$，其积分为 $O(\sqrt D)$，也上界实际长弧。乘上能量因子、$\varepsilon(V)\mathscr W(D)^2$、$T^{-1}$ 和有界层系数幂，得到新稿 (3)；分子中的直接 $B(p)$ 项可吸收，因为 $D\log(1+T/D)\ge c$。

两连接线用 $\sqrt T B(p)$、长度 $O(T/D)$ 及 $B(p)\lesssim T^{-1/4}\mathscr W(V)^2$，确给 $O(T^{1/4}\mathscr W(V)^2/D)$。低段保持旧直线和原分母：将已有低频界中的 $(1+|v|)^{1-s}\max(1,(T/(1+v^2))^{3/4})$ 除以 $cT$，在 $\sqrt T$ 处分开积分，两段均为 $O(T^{-s/2})$（$0<s<1/2$）。此处使用已有低频齐次乘积界；轮廓改变不需要在连接线或长弧继续使用它。

### 4. 联合路径、端点与父题范围（第 93–95 行）

令 $u=\log T$、$b=\log\log T$。在所报端点，$x=D/T\le Cb^{3/2}/u^2$，因为 $D$ 的 $\sqrt T$ 下限低于该尺度。$x\sqrt{\log(1+1/x)}$ 随 $x$ 增，所以在端点上界代入后为 $O(b^2/u^2)$；再乘 $\mathscr W(D)^2\le C(u/b)^2$，系数有界。这证明固定常数倍的端点也能用 $\varepsilon(K_0\sqrt T)\to0$ 收敛。给定任一端点常数，估计对该路径上限内的层系数一致；$L\to\infty$ 用于理想层点值衰减，无须交换先取 $T$ 还是先取 $L$ 的极限。

实际归一化残差是 $\widetilde r^*+\widetilde M^L\widetilde y-\widetilde M^L\widetilde r^*$。旧稳定性界给 $\widetilde r_T^*$ 和末项对全深度的消失；新稿估计中项与 $\Xi Jh_L$ 的真实差。理想层在固定相位空间上一致趋零，可沿用已有点值衰减；同样也可用 $h_L=P(I-P^*P)^La_y$ 的一致 Fock 阶乘尾和 $\|h_L\|_{\mathcal H}\to0$ 逐盒推出。乘回一致有界的 $\xi_T^{-1}$，即得真实物理末槽残差趋零。

当 $L\asymp T$ 时，(4) 的末项上界变为 $C\varepsilon(V)\mathscr W(T)^2$，仅知 $\varepsilon(V)\to0$ 不够；这是未证区间，未得到失败或必要性的结论。固定实例的充分区不替代 `B3.3-paths` 在冻结全域的路径分类，不替代 `B3.3-universal` 的任意联合路径判定，也不替代 B3.6 所要求的 B2/B3/BP 全域覆盖与充分、必要率配对。新路线绕开法向投影条件，未给出该条件的衰减率。
