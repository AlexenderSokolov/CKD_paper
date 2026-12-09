# A-L2.3 冻结 σ=3 峰值与有限算术和对抗审查

**固定 $\mathcal P_*$ 的同域物理峰值 PASS。任意固定合法类的全整数相对等价 PASS。完整冻结原题 NEEDS_REVISION，保持 PARTIAL。** 新稿 §§2–4 给出一条固定 AR(2) 的平方 HS 尾沿无界整数子序列达到 $M_N^6/N$，匹配原族的全大整数上界。§6 给出每个固定类在所有充分大整数上的加权有限算术和。原组显式低包络的锐性仍待证明，A1 原根式轨道的显式点态对数阶也仍开放。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。现行账本的 A-L2.3 作者为 quartz chat_0d5643c9-f354-4eee-b085-c30986c72233、Director chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab、cobalt chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6。附稿标题下署接续作者 chat_d1ff6751-d257-4137-912a-547c93f14977，故本回执绑定四人。原题 SHA-256 为 545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5。项目工作树 HEAD 为 da55a1387b638aecd6501b41c5520513ee90014c，冻结清单 SHA-256 为 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A_L2_SHARPNESS.md](../theory/A_L2_SHARPNESS.md) | b52b5e9b41c6aa575d182622773f0230475def8ead7050829c7b458f9ca301d5 |
| [outputs/checks/A_L2_truncation_comparison.md](../checks/A_L2_truncation_comparison.md) | 153a3a0cf6640a248a56605ea83ee6c3f33f212f6dd5453f30aa8328209782e5 |
| [outputs/checks/A_L2_window_constants.md](../checks/A_L2_window_constants.md) | 6b45365d1b36c8f49389eeb428b83d29e6c13fea458624f1eca298864866c806 |
| [outputs/checks/A_L2_physical_lower_bounds.md](../checks/A_L2_physical_lower_bounds.md) | 6731020883af4334d51341f2fbcebbe54bf9b87f647bfd39a5892191889b6f52 |
| [outputs/theory/A_LOCAL_HARDY_PHYSICAL_LOWER.md](../theory/A_LOCAL_HARDY_PHYSICAL_LOWER.md) | 6dd3172c20604f59642ddf78a5fe5631e33c61805ee89c17aaf99b04c612aab1 |
| [outputs/theory/A_LOCAL_HARDY_ENDPOINT.md](../theory/A_LOCAL_HARDY_ENDPOINT.md) | 5f96ce40dfb92a4fd7ed091212b4665a0f7eb575830247c027c8866844cb5536 |
| [outputs/checks/A_L2_balanced_mass_lower_bound.md](../checks/A_L2_balanced_mass_lower_bound.md) | db192c711e5a9f4a3e7c0b47ef697ff4a87c0baf4c3dc3e594a1bca955473e0a |
| [outputs/checks/A_L2_target_weighted_cutoff.md](../checks/A_L2_target_weighted_cutoff.md) | af164fef08cba28393bd2b978d106e657ce84f72bac03aaf87ffb9e1cf1469a7 |
| [outputs/theory/A_L2_two_frequency_target_tail_remainders.md](../theory/A_L2_two_frequency_target_tail_remainders.md) | ffa9cc65a1b60aead0f7c668b1510354ae3b6a0dddf7bbc11bd14f6952051301 |
| [outputs/theory/A_L2_sigma_gt_two_arithmetic_failover.md](../theory/A_L2_sigma_gt_two_arithmetic_failover.md) | 176ccfb22e4c24362ab18a51451b52afab13ff87d707eda8a3ffa341f1cf40ff |
| [outputs/reviews/twelfth_equation_audit_A_L2_3_full_spectrum.md](../reviews/twelfth_equation_audit_A_L2_3_full_spectrum.md) | a3eb75e62d2409df12dea2d8b05a755d7ad485f6403a2f0c2838403d7f7f974f |
| [outputs/reviews/twelfth_adversarial_audit_A_L2_3_full_spectrum.md](../reviews/twelfth_adversarial_audit_A_L2_3_full_spectrum.md) | 7cfdab73d7b4b4950d83a4a1203d38305393e19e15ffdf1006e953c4123caea4 |
| [outputs/reviews/twelfth_equation_audit_A_L2_3_full_spectrum.json](../reviews/twelfth_equation_audit_A_L2_3_full_spectrum.json) | 9f13217e00e1046d5e0cb7fecda34914fa41abeb66ecb0c5de99ffc1741b2279 |
| [outputs/reviews/twelfth_adversarial_audit_A_L2_3_full_spectrum.json](../reviews/twelfth_adversarial_audit_A_L2_3_full_spectrum.json) | 3552ba57286c3e584a5d1c35c93d5f8cb5dafbd99c33715cddaa194898098008 |
| [plan/04_QUESTION_REGISTER.json](../../plan/04_QUESTION_REGISTER.json) | 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740 |
| [tasks/A_L1_L2_ALL_REMAINING.md](../../tasks/A_L1_L2_ALL_REMAINING.md) | a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72 |
| [inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) | f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a |

## §2 的全整数约束和固定频率

独立复算 $\sigma=3$ 时首三个收敛分母 $3,28,21955$。相邻整数基行列式绝对值为 1，两基误差符号交替。任意 $q_j\le m<q_{j+1}$ 的最邻近整数对，在相邻基中的第二系数为零时保留至少一份第 $j$ 项误差，第二系数非零时两系数异号，使两误差同号相加。其下界严格大于 $q_j^{-\sigma}/2\ge m^{-\sigma}/2$。$m=1,2$ 由 $\xi\in(3/10,1/3)$ 直接覆盖，负 $m$ 由对称性覆盖。

从 $\beta=1-\xi\in(2/3,7/10)$ 和 $x\in[3/10,5/12]$ 得 $\beta-x>1/4$ 且 $\beta-x<2/5<5/12$。非对角方向的整数斜率在 $[0,1]$ 上覆盖整周期，每条禁带长度为 $2\kappa_0 H^{-\sigma}$。高度 $H$ 壳内有 $8H$ 个向量，按正负配对至多 $4H$ 条禁带。故包括全部无限约束的预算严格小于 $32/343<7/60$，留下正测度闭集，且共同下界为 $2/343$。仅保留对角近共振会漏检非对角方向，此处已对无限个方向取并。对原组的二分选点，有限禁带并集可由有理外包逼近，尾长至多 $8\kappa_0/R$。父区间有正余集时，至少一个子区间有正余集。高度与精度交错搜索终能作证，闭区间收缩的极限属于原闭余集。严格禁带的边界不引入额外排除。

## §§3–4 的物理实现与峰值

逐块计算 $C_i^\top G_i C_i=G_i$。两个实际白化半径均为 1，$1-\sqrt3/2>1/8$ 且 $1+\sqrt3/2<2$，$\|BG^{-1/2}\|_{\rm HS}^2\le8\sum_i(4c_i^2+1)\le80$。因此两个输出来自同一个合法的相邻拼接 $B=[A_1\ A_2]$，并落在原 $\mathcal P_*$ 的度量、读出和初始幅域。第 $i$ 个真实标签是 $x_{n+2,i}=\sin((n+2)\theta_i)/\sin\theta_i$。按 A1 的负指数标签约定，其正频系数为 $-e^{-1}e^{-2i\theta_i}/(2i\sin\theta_i)$ 乘第 $i$ 个输出坐标向量，负频系数为共轭。两输出的四个活动质量同为 $p_*$，所以 $\|v_{e_1}\|/V\ge\sqrt{p_*}/4$，$V>0$。见证全过程保持 $\alpha,G,B$ 和初态固定。

全整数共同频距排除原子重合，五个物理支撑角有统一正分离。令 $k=a+h$。原谱点至 $\zeta_a$ 的弦距与 $t=\|h\cdot\alpha\|$ 同阶，外零点位移 $O(p_k)=o(t)$。当 $t$ 小时，固定物理项 $a=e_1$ 的模 $\gtrsim V/t$，其他四项总模 $O(V)$，故真实分子无法在所选近共振点消去这项。用 $N_h=\lceil1/\delta_k\rceil$ 得 $N_h\delta_k\in[1,2]$，$(1+\delta_k)^{-N_h}\ge e^{-2}$。真实尾的完整谱单项下界给 $N_hD_{N_h}^2/V^2\gtrsim t^{-2}$。对角向量使 $t\asymp q_j^{-3}$，阶乘质量使 $M_{N_h}\asymp q_j$，由此匹配 $M_N^6/N$。这个见证选取 $N$ 随径向尺度变化。它给同一冻结族的上包络与可达峰值，不给指定 $N$ 上的同级下界。

## §§5–6 的类上确界与逐整数权重

$\Psi_{\mathcal P}$ 在同一固定组的实际可行频率像取下确界，仅纳入具有实际 $V>0$ 的成员。无须预设频率像闭或下确界取得，也无须假设 $\Psi_{\mathcal P}$ 倍增。有限盒的非共振频距给尺度上界所需间隔，近下确界成员可以随尺度改变。对每个合法成员，五个物理质量有共同正下界，故总能选择一个 $\|v_a\|\gtrsim_{\mathcal P}V$ 的实际支撑。由此核准 (6)–(8) 的截断尺度常数放缩、累积峰值以及 $2\sigma$ 幂次判据。这些结果不把一个固定物理轨道的近共振性质推给所有成员。

有限和式 (9) 中 $b_k$ 的余切符号由 $(1-e^{it})^{-1}=(1+i\cot(t/2))/2$ 给出。$U_k$ 是实际向量分子的和，所以任意合法 $G$ 和物理读出产生的相消都被保留。在 $\mathcal J_N$ 中，$K\ge M_N/8$，$\delta_k/\rho_k=1+O(e^{-cK\log(K+1)})$。低径向区 $N\delta_k\le16\log N$ 上，替换对数指数的误差一致为 $o(1)$。高径向区有 $N\rho_k>8\log N$，代用权重至多 $CN^{-5}$，平方贡献和为 $o(N^{-2})$。谱外余量由同一已审全谱估计控制。在权重平方根下，分子差的范数至多 $CV M_N^{2\sigma+1}N^{-4/5-1/2}$，严格小于全整数基准尾范数 $cV N^{-1/2}M_N^{-\sigma-5/2}$ 的量级。比较只用加权三角不等式，允许个别 $U_k=0$。共同参数界保证相对误差对全部 $V>0$ 成员一致，因而可传到同一物理类的上确界。有限表示无需搜索外盘零点。式 (10) 的族上确界仍为数学上确界，当前证明未给任意实参数组的有限停机求极值算法。

## 冻结原题的余项

| 范围 | 旧上界 | 新上界 | 点态下界 | 同族下界 | 未匹配差距 | 最优性 |
| --- | --- | --- | --- | --- | --- | --- |
| 原 $\mathcal P_*$，$\sigma=3$ | A1 的 $O_\eta(N^{-1/2+\eta})$ | $M_N^6/N$；逐整数有式 (10) | 新固定合法轨道有同阶峰值子序列 | 同一轨道见证同族的正峰值上极限，即 $0<\limsup N\mathcal R_{\mathcal P_*}(N)/M_N^6<\infty$ | 原族锐的全整数低包络；原根式轨道的显式点态对数阶 | 峰值上包络匹配 |
| 任意固定含合法 $V>0$ 成员的类 | 同阶统一版 | 式 (6)、(10) | 每条固定非零目标均有式 (10) 的逐整数等价 | 式 (7) 的累积峰值与式 (10) 的逐整数等价 | 将低侧谱和化成显式锐尺度 | 算术表征匹配，显式锐低阶开放 |

首个未闭合估计在 §7。对于指定的大整数 $N$，尚需对同一冻结族同时控制近共振分子的归一化大小和径向时间窗，并给与实际全整数低包络匹配的界。已有全整数正下界和相对等价，锐性尚缺。合格结论不依赖原问题降格或换参数域。

