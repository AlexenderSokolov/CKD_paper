# A-L2.3 物理两频上、下界独立对抗审查

**NEEDS_REVISION，限于完整最优率合同。通过正文和下界附页已给出的量级，A-L2.3 保持 PARTIAL。**

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A-L2.3 | 545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5 |

作者为 chat_0d5643c9-f354-4eee-b085-c30986c72233。原题为冻结 A 卡 §10。实读任务卡 SHA-256 a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72、A1 SHA-256 f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a、单频 Hardy 基线 SHA-256 475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A_L2_SHARPNESS.md](../theory/A_L2_SHARPNESS.md) | b52b5e9b41c6aa575d182622773f0230475def8ead7050829c7b458f9ca301d5 |
| [outputs/checks/A_L2_truncation_comparison.md](../checks/A_L2_truncation_comparison.md) | 153a3a0cf6640a248a56605ea83ee6c3f33f212f6dd5453f30aa8328209782e5 |
| [outputs/checks/A_L2_window_constants.md](../checks/A_L2_window_constants.md) | 6b45365d1b36c8f49389eeb428b83d29e6c13fea458624f1eca298864866c806 |
| [outputs/checks/A_L2_physical_lower_bounds.md](../checks/A_L2_physical_lower_bounds.md) | 6731020883af4334d51341f2fbcebbe54bf9b87f647bfd39a5892191889b6f52 |
| [outputs/checks/A2_factorial_inversion.md](../checks/A2_factorial_inversion.md) | b815194cfd18fdb11a4a2733001d06ae71b3c7d6bf85b80473da074b43fbfbc6 |
| [outputs/reviews/seventh_adversarial_audit_A_L2.json](../reviews/seventh_adversarial_audit_A_L2.json) | 4eb2c0c1d03220f5f93f01ffc02efc8ee141d8fc28a16d2ae0a974556ddbe796 |

## 同一指标的已核量级

以下量级均指可见**平方** HS，固定轨道为 $D_N^2$，固定参数族为 $D_N^2/V^2$ 的上确界。HS 范数取平方根后，幂次相应减半。

| 对象 | 旧上界 | 新上界 | 已证下界 | 未匹配部分 |
| --- | --- | --- | --- | --- |
| 真实两频、固定有效算术常数 | $O_\eta(N^{-1/2+\eta})$ | $O_{\mathcal P}(V^2N^{-1}\log N(\log N/\log\log N)^{4\sigma+1})$ | A1 的指定固定实例，在全部充分大 $N$ 上为 $cN^{-1}\exp[-C(\log\log N)^3]$ | 纯 $1/N$ 的界和对数修正 |
| 同一指定 A1 轨道的无界子序列 | 同上 | 同上，$\sigma=3$ | $c/[N(\log N)^7]$ | 该较强下界的尺度覆盖与对数差 |
| 正文冻结的非空 $\mathcal P$，$\kappa=7^{-3}$、$\sigma=3$ | $O_{\mathcal P,\eta}(N^{-1/2+\eta})$ | $O_{\mathcal P}(N^{-1}\log N(\log N/\log\log N)^{13})$ | 取同一 A1 实例并除以其固定 $V^2>0$，得到全大 $N$ 下界，也保留更强的子序列下界 | 同族对数阶与纯 $1/N$ |

两边夹出指定固定轨道与该固定参数族的对数斜率 $-1$。对平方 HS，所有严格小于 1 的幂次由上界给出，大于 1 的幂次由全大 $N$ 下界排除，因此幂指数的上确界是 1。纯 $O(1/N)$ 是否成立仍开放。

## 上界审查

从真实两圆谱导出统一目标支撑最小质量 $p_{\rm sup}$，并重做 $H^2/V^2\le 5/p_{\rm sup}$。盒角质量有两个阶乘、盒外单轴质量只有一个阶乘。总阶数层有 $4j$ 个原子，控制最小保留质量只需一个阶乘，尾可用二项式求和。两种显式选阶包络均保留 $\eta>0$，对数取整、窗口和指数余量各有各自的生效条件。

阈值法在有限盒内以 $p_k>u_N$ 或 $p_k<2u_N$ 的严格测试决定归属，任一比较先成功均满足质量合同。核心支撑由 $2u_N\le p_{\rm sup}$ 担保。对一行，中央至多 $2J_0-1$ 项可删，外围从首个低于阈值的点分两边按几何尾和控制。即使实际外向测试保留了首个低于 $2u_N$ 的点，这个全后缀上界依然涵盖所有被删点。重算行和与盒外后，$\tau\le 2A_Lu_N$。在窗的首、末相位上分别调用 Hilbert 界，各端系数的平方和不变，两端各有因子 $1/2$。故非对角误差至多 $d_N^{-1}\sum|a_k|^2$，$m\ge2/d_N$ 时可保住一半对角。核对了 [Montgomery–Vaughan 原文 §2 Lemma 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)。

代入 $m\le 3/d_N$、$C_u\ge144\kappa_0^{-2}$，有限窗范数指数至少为 $n$。无限尾经平方后系数为 $2(5/p_{\rm sup})(4d_N^{-2})(2A_Lu_N)=80A_Lu_N/(p_{\rm sup}d_N^2)$。于是正文 (3) 同时保留窗、尾与目标支撑，$A_L=O(L)$ 给额外一次 $L$。小 $N$ 用 1 截断归一平方误差。最终取整使用整数比较，容差搜索只给充分整数。

## 下界审查

物理 source 第一输出为 $e^{-1}\sin((n+2)\theta_1)/\sin\theta_1$。首项 $2e^{-1}\cos\theta_1$ 和二阶递推重建作者分子，零点 $2\cos\theta_1$ 的模严格大于 1，整个盘内有统一正下界。背景分母的小盒对每个候选排除半径 $\epsilon_0\sqrt{p_k}$ 的弧。手算被排候选比例至多 $1/8+392/4096=113/512<1/4$。盒外剔除自身后，完整算术分离给 $J^3$ 乘阶乘尾，$L=\lfloor\log J\rfloor$ 使其趋零。两目标极点在小盒内，故沿所选径线物理分子也有统一上界。

在两半径 $1-\mu_j$ 和 $1-\gamma\mu_j$，自身原子项分别为 1 和 $1/\gamma$。背景上界控制第一处分母的模，背景正实部控制第二处分母的模下界，由此得到固定的径向差。按 dyadic 块重算低阶项。平方 HS 上界的对数总指数至多 14，开方后是 7。每块 $[2^a,2^{a+1})$ 对 $\sum_{n<N}n|d_{n,1}|$ 的贡献至多 $C2^a(1+a)^7$，故前缀径向差至多 $C\mu_jN(\log(e+N))^7$。取 $N(j)=\lfloor c_0/(\mu_j[\log(e/\mu_j)]^7)\rfloor$ 后，剩余差由真实 Hardy 尾承担。因 $1-\rho^2\ge\gamma\mu_j$，两次 Cauchy–Schwarz 给 $D_{N(j)}^2\ge(c_*^2\gamma/16)\mu_j$。

阶乘相邻比使每个 $J$ 后 $O((\log J)^2)$ 个候选内可找到一条合格径线，而 $\log N(J)\asymp J\log J$。用满足 $N(J-1)<N\le N(J)\le N(j)$ 的首个 $J$，相邻质量比给 $\log[N(j)/N]=O((\log J)^3)$。递推误差的单调性从较晚的 $N(j)$ 给当前 $N$ 下界，于是结论覆盖全部充分大整数。固定 $G$ 的边界由 $1-\sqrt3/2>1/8$、$1+\sqrt3/2<2$ 保证，且物理读出平方 HS 范数至多 $8(2+8)=80$。该同一轨道属于同一个已冻结算术类，无需随 $N$ 调参数。

**首个未闭合估计。** 当前低阶径向差上界在 $N\mu_j$ 取固定正值时随对数增长，还无法从固定径向差推出纯 $1/N$ 端点。即使这一低阶差得到改进，单轴原子的阶乘质量跳跃仍需更密的覆盖，才能从好序列推出相同的全 $N$ 对数级别。正文与附页当前证明确定代数幂次，匹配对数因子仍开放。
