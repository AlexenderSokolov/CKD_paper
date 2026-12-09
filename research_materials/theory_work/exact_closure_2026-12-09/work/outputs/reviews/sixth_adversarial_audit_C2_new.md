# C2.2、C2.3-old、C2.3-finite、C2.3-limit 对抗审查

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| C2.2 | 63bed07ad0a860cde6adcd8535356c46c309328c6518afce6b8a66c9123bc1d0 |
| C2.3-old | 9aa7f3df87ec27881dfe37e1ee0beb189ae519177c3090de2e3d318d9a149c76 |
| C2.3-finite | e08a071c860d48fdb05e97ae8db4ffc4c1b329e4215cc7337427dd840be4bc40 |
| C2.3-limit | 883f977da7af808fdfbd08a8def27bb30350808d92e7b77571fd5650fcc58212 |

**四题均 PASS。** 作者 chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6，审稿人未参与推导。核对的全域为每个固定真实 AR(2)、实际 $G\succ0$ 和每个 $R_0>0$ 的均匀白化球，以及原独立单行重启。下文各率均是实际二阶过程的充分上界。

## C2.2 全阶、全谱段及正负矩

对 $f(s)=\nu(se)$，使用原归一化高斯 Gram。双变量各求 $m$ 阶导再同点代入，真实 Fock 范数平方为 $(-1)^m\partial^{2m}_u e^{-u^2/2}|_{u=0}=(2m-1)!!$。导数存在来自已审 Hilbert 值整延拓，在实线使用完整核内积。Taylor 积分余项对正负节点均界住，$m=2k+1$，权重消掉其余 $0$ 至 $2k$ 阶。节点可达直至 $kt=R_0$，不需要 C2.1 较粗复圆尾的 $kt\le1/2$ 约束。

样本量级 $\sqrt A\,L_k\lambda^{a/2}/t$ 与余项 $V_k t^{2k}$ 的最优无约束根为 $\theta_k\lambda^{q_k}$，目标范数指数为 $2kq_k$，平方后才是 $b_k=4kq_k$。导数乘 $t^2$ 是严格增函数，保证截到 $h_k$ 合法。两分段在切换点一致；$\lambda=1$ 时 $S_1=I$，所给 $J_k\ge1$。$\lambda=0$ 的零投影来自无零特征向量。用合法 $s_k\lambda^{q_k}$ 直接给全谱段常数，保持物理一次行的尺度。

对 $\min(1,M\lambda^\beta)$ 在 $M^{-1/\beta}$ 分开积分，重算得到 $\beta M^{\gamma/\beta}/(\beta-\gamma)$。只有 $0<\gamma<\beta$ 才在此证明中可积，谱测度在零点无质量。样本条件是 $\gamma<a$，目标条件是 $\gamma<b_k$，真实各行各自用相同单位方向估计，乘各物理行平方范数后再取迹。

更新后的误差伴随左乘当前正交投影。下一样本独立才有 $Q_{n+1}=\mathbb E[P_wQ_nP_w]$。正迹类的范数由 $a_0$ 支配。截断负幂与协方差交换，$Q_n$ 无需与协方差交换。展开投影的两个交叉项、以正 $Q_n$ 配对、最后单调收敛，保留原二阶矩。Hölder 和倒幂递推得真实均方全 $N$ 上界。$a_0=0$、$N=0$、$t\ge a_0$ 和 RMS 平方换算均核对。

## 三类端点

- **C2.3-old PASS。** 同一 $R_0,B,G$ 下取二阶差分，$b_2-2a/3=2a/15$ 与 $a-2a/3=a/3$ 同时严格正。代入得 $K=3A^{2/3}$、$I=6J_2^{5/6}$。没有用发散的旧证明常数。
- **C2.3-finite PASS。** 每个有限 $k\ge2$ 固定，再在同域取阶数 $k+1$。$b_{k+1}-b_k=2a/[(2k+1)(2k+3)]$，并且 $a-b_k=a/(2k+1)$。独立重算倍率 $b_{k+1}/(b_{k+1}-b_k)=(k+1)(2k+1)$ 及对应幂。故全部有限阶端点均有纯幂充分上界。
- **C2.3-limit PASS。** 对同一实际均匀白化球在 C3 取 $\mathsf L=R_0 I_p,\eta=\eta_0=1,s_-=s_+=R_0$。抽样分布、读出 $W_g$ 和标签保持一致。C3 的两个负矩来自 $\lambda m^q$，固定 $\gamma<1$ 就有全尾积分和有限常数。$0<a\le1/2$，所以可直接取 $\gamma=a$，也可在同一模型取 $\gamma'=(1+a)/2>a$，从而 $a_N=o((1+N)^{-a})$。这不是对 $k$ 作极限，中间没有使用未证明的阶数一致常数。

三个结论不要求端点对数修正即可给所报充分界。匹配真实误差下界、实际最优指数及紧性仍由 C2.6 的独立合同验收。[C3 多项式谱尾的独立对抗复核](fifth_adversarial_audit_C3.md)

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/C2_spectral_tail.md](../theory/C2_spectral_tail.md) | 5431f0ae5c6ea20ac5de24d934e374f7cd2edef36cd8a8d300f6f212ae9ecba5 |
| [outputs/theory/C2.md](../theory/C2.md) | 09fb39d0b0465e0bb2883548fcfb336411478d75d3f5b02b80a21f383f6411ed |
| [outputs/theory/C2_endpoints.md](../theory/C2_endpoints.md) | 525b246ace0339813d34a5d1df6ece735160ebb3a7dd151002f0f21891f358ad |
| [outputs/theory/C2_differences.md](../theory/C2_differences.md) | 19ae16ce9310c0bff5a2eec4da0d42b271c336309c20126aba18b5c85badfc01 |
| [outputs/checks/check_C2_weights_and_remainders.py](../checks/check_C2_weights_and_remainders.py) | ff27ba4cff6d0d58976a0c64560daff47c7efb1c07662494adb89424753bcd2c |
| [outputs/checks/C2_weights_and_remainders.json](../checks/C2_weights_and_remainders.json) | bba463166bf6fd27b026e2f70cf50de3aeed515bb6eaccd98962425c08d34233 |
| [outputs/theory/C3_spectral_conditions.md](../theory/C3_spectral_conditions.md) | d39616f4e8a359b3837b8b6c9ed9ccdc016a36ecd099415ee034fe90662670f9 |
| [outputs/theory/C3.md](../theory/C3.md) | b96e2ed03b986c872513b894eb8373f9dc2b0e9fa26744cfbfb9ab9572c21842 |
| [outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | 32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb |
