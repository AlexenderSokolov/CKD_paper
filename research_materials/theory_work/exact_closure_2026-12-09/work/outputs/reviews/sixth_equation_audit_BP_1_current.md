# BP.1 一般 G 独立逐式审查

**BP.1 — PASS。** 补稿给出一般实际度量的固定系统常数、全尾外向包围，以及固定系统分别达到 $K_*=3$ 和 $K_*>3$ 的见证。首缺口无。原问题 SHA-256 为 `5328a50615fa6d61da95a3025c29edb3b0c5f4db544d6b4f7dc052525f713847`，注册表 SHA-256 为 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。审稿人为 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色为 `equation_audit`。原稿作者为 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`，补稿另有作者 `chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa`。审稿人未参与上述推导。

## 受审字节

- [B_PROPAGATION_CONSTANT.md](../theory/B_PROPAGATION_CONSTANT.md)，SHA-256 `f3dfce36005690b64b17dd6524e0619a164dbd9191c6efd12e79634b6f8969db`
- [B_PROPAGATION_CONSTANT_general_G.md](../theory/B_PROPAGATION_CONSTANT_general_G.md)，SHA-256 `c07a8e646d575756a314695254520c0de56201f5538e8dcb9ea1048b66b10598`
- [BP_Kstar_witnesses.json](../checks/BP_Kstar_witnesses.json)，SHA-256 `3618eb9f3417e2d7270d0ad87126a962bd80d591ca77d8deb73faefd5f6e638f`
- [B2.md](../theory/B2.md)，SHA-256 `9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c`
- [B_METRIC_ORBIT.md](../theory/B_METRIC_ORBIT.md)，SHA-256 `d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880`

## 因果归一化与算子范数

实际源自权重在来源列，$q_{ts}=e^{x_t^TGx_s-x_s^TGx_s}$，所以 $q_{tt}=1$，而 $D_t=\sum_{s\le t}q_{ts}>0$。用 $U_s=G^{1/2}x_s$、$M=\sup\|U_s\|$ 得 $q_{ts}\ge e^{-2M^2}=q_{\min}$。每行系数为 $q_{ts}/D_t$ 与对角减项，绝对行和乘源槽尺度给出
$$
R_t=1-2/D_t+\frac{\sqrt t}{D_t}\sum_{s\le t}\frac{q_{ts}}{\sqrt s}.
$$
有限窗口最大行可让所有源槽沿同一单位向量按系数符号对齐，从而实现加权块范数。取所有窗口的上确界给出固定系统的一步最优常数。达到该上确界的槽方向由行绝对值构造，实际层的误差路径仍由各自递推决定。

## 共振中心与无限尾

把实查询角固定，源角在宽度 $\rho$ 的复条带上延拓成有限三角多项式，指数保留双线性形式，Cauchy 移线给 $|\widehat q_h|\le Q_\rho e^{-\rho |h|_1}$。对频率盒外并集逐坐标求双边几何和，得到统一的 $\tau_P$。Haar 积分逐字符保留 $h\cdot\alpha\in\mathbb Z$ 的项及起始相位，中心化消掉这些项，包括发生共振的负频。其余频率的有限几何和由 $1/|\sin(\pi h\cdot\alpha)|$ 控制，有限盒内乘系数相加得 $B_P$。统一的查询界允许最终代入实际 $t$ 槽查询角。

令 $S_t=\sum_{s\le t}s^{-1/2}$，写 $D_t=t\mu+E_t$、$\sum_{s\le t}q_{ts}/\sqrt s=\mu S_t+F_t$。带权求和分部的权重差与终端权重总和为 1，故 $|E_t|\le B_P+t\tau_P$、$|F_t|\le B_P+S_t\tau_P$。在带权和里减去 $(S_t/t)D_t$，余差为 $F_t-(S_t/t)E_t$。乘 $\sqrt t/D_t$ 后，两部分合计至多 $3B_P/(q_{\min}\sqrt t)+4\tau_P/q_{\min}$。另有 $0\le2-S_t/\sqrt t\le 2/\sqrt t$ 及 $2/D_t\le 2/(tq_{\min})$。取固定 $P$ 后令 $t\to\infty$，再令 $P\to\infty$，可得 $R_t\to3$。给定误差时先用 $P$ 压低傅里叶尾，再用时间截断 $T$ 控制余项。有限前缀用外向区间 $[L,U]$ 包住最大行，和无限尾拼成 $[\max(3,L),\max(3+\varepsilon,U)]$。算法使用证据给定的精确共振判别与有限非共振分母外向界。

## 两个固定物理系统

- 对 $G=\operatorname{diag}(\log2,\log4)$ 及实际四周期 $(0,1),(-1,0),(0,-1),(1,0)$，相同相位差的核值可不同。按整数幂直接复算奇行核周期为 $(1,1/2,1/16,1/2)$、均值 $33/64$，前三项中心前缀为 $(31,30,1)/64$。偶行为 $(1,1/4,1/4,1/4)$、均值 $7/16$，前三项为 $(9,6,3)/16$。核周期按因果行序排列，源槽反读后的前缀为 $P(t)-P(t-j)$，其中 $P$ 是周期延拓的中心前缀。实际奇、偶 $t$ 分别给 $0\le P(t)\le d$（$d$ 为该行均值）。因此加权中心项至多 $P(t)$，分母至少 $td$。代入 $S_t\le 2\sqrt t-1$ 得 $R_t\le3-2/D_t-(1-P(t)/d)/\sqrt t<3$。结合极限得 $K_*=3$。
- 圆轨道近共振系统在第 36 行采用同一因果归一化，滞后 35 项给正余量，其余非对角项合计按证书上界控制。重算原证书有理下界 $1793741/514125>3$，故这个固定系统 $K_*>3$。
