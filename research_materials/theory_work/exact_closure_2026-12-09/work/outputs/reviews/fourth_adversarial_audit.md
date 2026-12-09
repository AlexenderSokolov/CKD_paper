# 第四轮独立对抗审查：A2.1、B2.1、B2.3、C2.1

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。已验证冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、问题注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，268 个冻结文件通过。

| 原问题 | 冻结合同 SHA-256 |
| --- | --- |
| A2.1 | 7062f1ed3fd2d0d560fa58ca131964d51a793198010d309815a420af46bac4f8 |
| B2.1 | 442454049da3411624566dc7ba5633c04d5a6733897f306fd8b35db9ef66b771 |
| B2.3 | 5c717cad57c3deeda703465de156841a9abd4ede8c14f3c45ccc609e591f9822 |
| C2.1 | 621be170ed7d6a8671786e964095dcefe8918cfe9c228bfc0c6ec61aa6b7d0cc |

**A2.1、B2.1、B2.3、C2.1 均 PASS。** A2.1 作者为 chat_0d5643c9-f354-4eee-b085-c30986c72233。B2.1/B2.3 作者为 chat_571d1e08-03b9-45c8-b927-e8bd49a2360d。C2.1 作者为 chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6。审稿人未参与上述推导。[C1.X.4 新版独立回执](fourth_adversarial_audit_C1.X.4.md) · [BP.1 范围回执](fourth_adversarial_audit_BP.1.md)

## A2.1 单频物理目标、阶乘选阶和整数证书

固定实际守恒 $G$，相邻拼接、物理一次读出及原单轨单遍更新都与冻结稿一致。静态分量只给归一化标签的直流系数，正负频互为共轭。最小频距来自 $1\le j\le2K$，保留 $K\ge1$ 已含全部目标支撑。有限测度除以 $P_K$，窗口收缩用有限谱模型，完整残差用 Hardy 尾与盘内乘子比较。实核的投影乘序与全 $N$ 可见初能量界保持原物理误差。这一审核同时绑定实际注册主稿，A2.1 的证明在独立附稿，既有 A2.2 判定按原版本沿用。[冻结单频基线](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md)

对角 Bessel 权重下界保留首项，上界将比值 $j!/(j+\ell)!$ 用 1 控制。相邻阶乘比递减，最小保留权重的下界用 $\min(1,b_K)$。尾从 $K+1$ 起，双侧几何尾给 $4e^{-2s+s^2}b_{K+1}$。对全部 $n\ge n_0$，两个关于 $n^p/2^{n-1}$ 的比较一旦成立便持续成立。$L=2\lceil2n/h\rceil$ 可直接由二进制长度和整数取整计算。用 $a=L/2$、$a\ge s^2 2^{h/2}$ 及 $L!\ge a^a$ 得 $b_L\le2^{-n}\le1/N<u_N$。$K_0$ 的质量不低于阈值，$K_0$ 以后严格下降，故法定 $K_0\le K<L$、$b_K\ge u_N>b_{K+1}$ 同时成立。阈值等号留在保留侧。$\log\log N$ 只在生效点之后使用。

由 $m_K\le3/\delta_K$ 和显式 $N\ge 6\varkappa_0^{-1}(2L)^\sigma$ 得 $N\ge2m_K$。用 $c_m\le2m^2$、$P_K\le1$、$\lfloor N/m_K\rfloor\ge N/(2m_K)$，窗口指数至少为 $Np_{*,K}/(16m_K^2)\ge n\ge\log N$。尾项保留另一阶质量，$\rho_K\ge4\delta_K$，两项相加平方后给 $4\sigma$ 的频距及窗损失。全 $N<N_0$ 用 $V^2$，故得到所注册的固定参数平方 HS 改进率。未声称对趋零半径或丢番图常数统一。

任意正容差的有理包络将实指数用整数 $J$ 作认证上包围。逐块内形式非增，块尾样本充分式在起算块后单调趋零。先排除整块，再对最后一块作精确二分。块边界即使上跳也不会使先前块内有通过点。独立用分数检查 $2^{77}$ 和 $2^{78}$ 的两侧，并令 $P=4G_b78^5=289274653025616091152384$。相邻整数的多项式比较值为 $256$、$255-P<0$。因此 289274653025616091152385 是该包络的首充分整数，实际误差可更早达标。

## B2.1 真实伴随、角色和因果两头

守恒的是 $G_0$，实际 $G$ 用于核与读出。每个活动非实等型空间由该轨道的 $u_j,J_ju_j$ 给二维平面，即使全系统特征值重数更高。$+1$ 保持常值，$-1$ 为二阶实角色，零幅删除。角色平均和有限几何和区分 $h\in\Lambda$ 及其补集，角色分离点及 Haar 全支撑把经验极限升级为轨道闭包。频率系数用真实 $Bz$，负一只计一次，归一化标签的因子从 A1 转回原单位时恢复。对伴随特征向量 $(a,b)$，$Bz=\lambda a$ 且 $a=\lambda b$，核实活动复模式的物理来源。

源项分母是来源列自核，$Q_{tt}=1$。两算法真实预测头包含旧预测对角，标签头当前槽不读真标签。首槽全层的残差为 $y_1$，前缀末槽仅有 $T-1$ 条历史真标签。共同不动点不抹去有限层差异。独立实例从 $(1,0)$ 在 $x_{t+1}=-x_{t-1}$ 作四步，标签依次为 $(0,-1,0,1)$。实际 $G=\operatorname{diag}(2,1)$ 下按严格过去来源到下一查询，连续一步指数为 $-2,-1,-2,-1$。若按首相位做查询、下一相位做来源，则顺序反过来。两种方向都显示同一位移的实际核取不同值，正文中相邻对的方向宜明写。此例用于检查因果列自核和非卷积的真物理接口，完整覆盖来自一般相位证明。

## B2.3 非卷积实际度量下的全 $T,L$

由 $q(\theta,\theta)=1$，允许的查询行因子若使核成为相位差函数，则在整条对角必须为同一常数。反对称对数差正好是 $E(\theta)-E(\varphi)$。若只依赖位移，对查询相位作 Haar 平均得零，故能量恒定。再取同时旋转 $\alpha$ 的对称核保持，用 $z(H)$ 双线性生成实际子空间 $V$，得到 $C^\top G C-G$ 的形式在 $V\times V$ 上为零。反向用稠密旋转子群延拓到所有同时平移。条件只要求该轨道张成上的等距，可允许全空间的 $G$ 不守恒。

以 $e^{-E(\theta)}d(\theta)/Z_\pi$ 作密度，分母精确抵消，详细平衡的核为 $e^{-E(\theta)-E(\varphi)}K/Z_\pi$。$q_{\min}>0$ 和有界实际白化轨道给两个测度的范数换算。$JJ^*$ 相对 $\pi$ 的核有 $d(\theta)d(\varphi)$ 两个分母，代回密度确与 Haar 商一致。Jensen 给收缩，因子分解给正性。多项式限制分离相位且除以严格正的 $d$，检验零空间的稠密性论证成立。实际物理行通过 $\partial_{a_j}\Phi(w(\varphi))$ 积分得 $Jh_j=y_j$，其中 $a_j=G^{-1/2}B^\top e_j$。$I-J^*J$ 收缩，故解析条带界对全部层一致，无需假设各归一化 Fourier 模式独立。

限制到闭包后按 $\mathbb Z^m/\Lambda$ 聚合，Haar 积分确实留下 $[k]=[-v]$。两变量复条带边界都有严格正分母裕量，完整 Fourier 尾由指数可和性界住。对每个非恒定角色使用 $\min(1,c_h/t)$ 并加确定的盒外尾，不需要统一丢番图条件。前缀商误差通过分子和分母各一次，真正残差仍有 $D_Ay$ 对角强迫。末槽取 $t=T$ 前先用加权块范数与几何层和，$\sqrt{t/T}\min(1,c_h/t)\le\min(1,\sqrt{c_h/T})$ 由 $t$ 和 $c_h$ 的大小关系直接成立。最终界对所有 $T,L$ 给原单位物理残差，并允许一条固定系统的联合充分路径。BP.2 的真实带符号强迫传播仍是独立任务。

## C2.1 固定权重与归一化特征的无限尾

除节点 0 外，用全有号节点的普通 Lagrange 基在零点取导数，可以独立复现给定 $c_{k,j}$。负节点反对称，零节点基为偶函数，所以零权重。次数至多 $2k$ 的插值给出全部要求的消矩。再从 $x^{2k+1}$ 减去所有带号节点的节点多项式，可复核首个保留矩 $(-1)^{k+1}(k!)^2$。实际另用分数核 $k=2,9,12,17$，作者检查器覆盖 $k=2$ 至 8 的 84 个矩。有限检查与全 $k$ 插值证明各有作用。

真实归一化在实轴包含 $e^{-x^2/2}$，复延拓使用 $e^{-z^2/2}$。正交齐次分块给 $\|F_e(z)\|^2=e^{2(\operatorname{Im}z)^2}$，故在复圆上可用 $e^{\rho^2}$ 控制奇部。以有界线性泛函取 Cauchy 系数界，再对全部奇数余项求几何级数。$|jt|\le\min(R_0,1/2)$ 时，$\rho=1$ 的尾常数满足 $(4/3)e<4$。和式除以 $t$ 后余项为 $4M_k t^{2k}$，节点可取合法半径等号。$L_k\le2H_k$、$M_k\le k^{2k+1}L_k$ 给显式阶数依赖，$p,R_0$ 不进入常数。零行直接成立，非零物理行乘实读出范数。父谱尾、端点和紧性继续独立审查。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A2.md](../theory/A2.md) | a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20 |
| [outputs/theory/A2_single_frequency_upper.md](../theory/A2_single_frequency_upper.md) | c788d2d900bc4a61fca1e8691c0c01ce027707469fde88a17693bf3610ea6da6 |
| [outputs/checks/A2_factorial_inversion.md](../checks/A2_factorial_inversion.md) | b815194cfd18fdb11a4a2733001d06ae71b3c7d6bf85b80473da074b43fbfbc6 |
| [outputs/checks/A2_integer_certificate.md](../checks/A2_integer_certificate.md) | b919b136c18824e11309431ca932ab81340ec3da1b25e86bb7be31da501c7674 |
| [outputs/theory/B2.md](../theory/B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [outputs/theory/B_METRIC_ORBIT.md](../theory/B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| [outputs/theory/C2_differences.md](../theory/C2_differences.md) | 19ae16ce9310c0bff5a2eec4da0d42b271c336309c20126aba18b5c85badfc01 |
| [outputs/checks/check_C2_weights_and_remainders.py](../checks/check_C2_weights_and_remainders.py) | ff27ba4cff6d0d58976a0c64560daff47c7efb1c07662494adb89424753bcd2c |
| [outputs/checks/C2_weights_and_remainders.json](../checks/C2_weights_and_remainders.json) | bba463166bf6fd27b026e2f70cf50de3aeed515bb6eaccd98962425c08d34233 |
| [outputs/baseline/PROPAGATION_NORM_ERRATUM.md](../baseline/PROPAGATION_NORM_ERRATUM.md) | dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957 |
| [outputs/baseline/SMALL_DIVISOR_ERRATUM.md](../baseline/SMALL_DIVISOR_ERRATUM.md) | 4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
| [outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | 32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb |
