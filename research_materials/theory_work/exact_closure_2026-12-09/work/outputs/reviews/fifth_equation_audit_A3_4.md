# A3.4 扩张纯特征线逐式复核

**充要判据、非空见证和显式失败区通过。完整可判定零集仍需修订。** 回执为 NEEDS_REVISION，首缺是 $(17/10,9/5)$ 上 $u_\infty$ 的根数或逐根隔离。现证书只给两端异号与连续性，足以证明该区有共同成功参数。它还不足以判定所有由级数定义的零点。其余扩张段需覆盖所有衔接式共同零点，并核实各并列点是否有 $\mathcal B=0$，以及此时 $\mathcal L$ 的零性。若仅要求“由可认证核级数定义的明确零集”，两个等价式本身已经给出；本次整题判定按要求同时检验完整可判定性。

审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。作者为 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5` 与提出最大链路线的 Director `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`。本人未参与两个推导。原问题 A3.4 SHA-256 `a9ca7293f60cf9ba1bac5a67a7188e75d2ae9fb68311e4875fe1dea3f51818f0`。注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`，冻结包复算 268 项通过。[注册表](../../plan/04_QUESTION_REGISTER.json) · [A 卡 `6](../../tasks/A_L1_L2_ALL_REMAINING.md)

| 受审证据 | SHA-256 |
| --- | --- |
| [outputs/theory/A3.md](../../outputs/theory/A3.md) | 5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588 |
| [outputs/theory/A3_growth.md](../../outputs/theory/A3_growth.md) | fdc87ec0b9cbeb64ade7645900e5d9f085c9263bfa3b82fc3a460b17fcdca6d0 |
| [outputs/checks/A3_expanding_raw.md](../../outputs/checks/A3_expanding_raw.md) | e709a051a4aaca11c224a20466a667e932d28a827ba3de406a9cf3ecf0972fbc |
| [outputs/theory/A3_decay_and_boundary.md](../../outputs/theory/A3_decay_and_boundary.md) | cbd48a053e76fbd2e558f7e3185f867793a93ab2f91c91b6f7c3b740702e0af1 |

## 物理因果递推与反向衔接

固定 $G=(2\log2/5)I_2$、$A_1=1+\lambda,A_2=-\lambda,Z_1=(\lambda,1)$。实际 $z_t=q_t(\lambda,1)$、$q_t=\lambda^{t-1}$、$y_t=Bz_t=\lambda^{t+1}$。原单位递推将 $K_{ts}/\kappa_s$ 乘过去真实标签残差。把 $q_{t-j}=q_t\lambda^{-j}$、$y_{t-j}/y_t=\lambda^{-j}$ 代入，即得论文 (1) 的 $F_j=\lambda^{-j}(1-\lambda^{-j})$。这直接用原单位误差，标签归一化预算与 A4 的可见 HS 缺口均不进入判定。

$F_{j+1}-F_j$ 分解为正因子乘 $\lambda^{-j}+\lambda^{-j-1}-1$，后者严格下降，首次非正对应 $\lambda^{j+1}\ge\lambda+1$，因而最大 $j=k$，仅在等号并列 $k,k+1$。相邻非最大值给正间隙 $\delta$，且 $\delta<F_k$。各并列点的方程 $\lambda^{k+1}=\lambda+1$ 各有唯一正扩张根，按 $k$ 下降至 1。对每个固定 $\lambda>1$，$k$ 有限，非并列的权比至多 $\lambda^{k-j}\epsilon_{s+k}$，其中 $\epsilon_t=e^{-a\delta q_t^2}$。在 $t=s+k$ 除最大系数，实际 $\rho_s=r_s/y_s$ 正好位于等式左侧。并列的第二项对应较早一个槽 $s-1$，权比正好 $\lambda^{-1}$，符号为减。其余行系数连同 $w_{s,0}$ 之和至多 $\lambda^{k+1}\epsilon_{s+k}/(\lambda-1)$。因此文中选择 $m$ 后映射 $\Phi$ 于有界尾的线性部分 $T$ 范数至多 $(1+\tau/\lambda)/2<1$。常数项只含有限真前缀与固定强迫，给出有限的 $\|c\|_\infty$。Neumann 级数在最大范数下绝对收敛，误差不超过 $\gamma^{H+1}\|c\|_\infty/(1-\gamma)$；任一有限阶坐标只需有限次递推。

有界真尾一定等于 $\Phi$ 的唯一不动点。反向，拼接序列在 $t<m$ 按原前缀成立，在 $t\ge m+k$ 按回代成立，只有中间 $k$ 行尚待 $\mathcal B_t=0$。这些行成立时，原因果三角系统的向前唯一性给拼接序列即真实解。由此得到有界相对尾当且仅当全部衔接式为零。这个结论在更换满足收缩测试的 $m$ 时保持同一个集合。

## 并列尾、最大链及真实成功见证

非最大项余量满足 $|\eta_s|\le C(1+P)\epsilon_{s+k}$。若无并列，$y_s$ 的几何增长被 $\epsilon_{s+k}$ 压过，两个尺度都趋零。若有并列，$y_s/y_{s-1}=\lambda$，所以乘 $(-1)^s y_s$ 后得到逐步相加的关系。常数项是 $(-1)^{m-1}y_{m-1}\rho_{m-1}$，变化量是 $(-1)^s y_s\eta_s$。其绝对值由可和的 $y_s\epsilon_{s+k}$ 控制，相邻比最终小于 $1/2$，给 $r_s=(-1)^s\mathcal L+O(y_{s+1}\epsilon_{s+k+1})$。相对误差仍趋零，绝对误差趋零恰好要求 $\mathcal L=0$。未通过衔接的实际 $\rho$ 无界，绝对、相对均不可能趋零。

最大链用 $S_t=a(q_t^2-1)/(\lambda+1)$ 计权，指数差精确分解为 $a(q_t-q_s)(q_t-\lambda q_s)/(\lambda+1)$。相邻项为零，较长跳步的最小值在 $s=t-2$，等于 $a\lambda(\lambda-1)^2q_{t-2}^2$。把所有长跳相加得到 $H_t$，归一化增量用 $f_t+H_t M_{t-1}$。两列相邻比最终均小于 $1/2$，且紧参数区间有一致可和支配，故 $u_\infty$ 存在且连续。$\lambda\ge199/100$ 时 $\sum_{t\ge3}f_t/u_1<1/25$、$\sum H_t\le8/49$、$M_\infty/u_1\le1274/1025$，严格余量 $161/1025$ 对两种误差均给发散。$r_2=0$ 对应 $a=\log\lambda/(\lambda-1)$，左右严格异向且两端异号，只存在一个此类参数，推导没有除以 $r_2$。

当 $k=1$，实际序列和拼接序列在 $t<m$ 相等，从 $m+1$ 起差满足齐次三角系统。选尾使 $\sum_{t>m} H_t\le1/4$，归一化后 $\sup_{t\ge m}|v_t|\le(4/3)|v_m|$、$|v_\infty-v_m|\le|v_m|/3$。拼接序列在最大链尺度趋零，所以 $u_\infty=v_\infty$，零性等价于唯一缺失行 $v_m=0$。此步也在 $k=1$ 的并列点成立，绝对零性仍须另核 $\mathcal L$。

包根执行附件内第一个 Python 有理区间段，实际得到 $u_5(17/10)\in(-0.19,-0.17)$、$u_5(9/5)\in(0.30,0.32)$。在这一段 $k=1$ 且无并列，统一界为 $\sum_{t\ge6} f_t\le2^{-24}$、$\sum_{t\ge6}H_t\le1/8192$、$M_t<5$，故端点尾修正均小于 $1/1000$。连续性与严格异号给真实非空见证，任何落在此开区间的 $u_\infty$ 零点都同时达成两个指标。《扩张正文》也如实指出，级数的有理包围能有限排除非零而不能单靠该过程认证等号。首个剩余闭合任务可从上述已有根括区间证明一次根隔离，并明确其余区间及并列点的覆盖方式。
