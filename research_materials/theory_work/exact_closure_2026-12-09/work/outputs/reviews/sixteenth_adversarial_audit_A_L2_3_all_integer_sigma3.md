# A-L2.3 原冻结 σ=3 族全整数匹配对抗审查

**原 $\mathcal P_*$ 全整数族最坏率 PASS。** 对每个充分大的指定整数 $N$，同一冻结参数组中的可见平方 HS 误差上确界满足 $\mathcal R_{\mathcal P_*}(N)\asymp M_N^6/N$。新稿填补此前该组全整数低侧缺口。冻结 A-L2.3 父题仍为 NEEDS_REVISION，保持 PARTIAL，待确定 A1 原根式轨道的显式点态对数阶，以及其他适用冻结组的显式匹配范围。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。新稿作者 Director chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。沿用的作者链包括 quartz chat_0d5643c9-f354-4eee-b085-c30986c72233、cobalt chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6 和前轮算术附稿作者 chat_d1ff6751-d257-4137-912a-547c93f14977。原题 SHA-256 为 545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5。项目工作树 HEAD 为 da55a1387b638aecd6501b41c5520513ee90014c，冻结包清单 SHA-256 为 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d。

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
| [outputs/theory/A_L2_frozen_sigma3_all_integer_envelope.md](../theory/A_L2_frozen_sigma3_all_integer_envelope.md) | 0c4a5bfad0de04d1f44d5cd702f53d7e979f7e7d545cee31903939fdcc6d7098 |
| [outputs/reviews/fifteenth_adversarial_audit_A_L2_3_frozen_sigma3.json](../reviews/fifteenth_adversarial_audit_A_L2_3_frozen_sigma3.json) | 3055f3c738c51921a3b0da7f0592e6f5c0804af631e7c86bad2a43fccdb8baa0 |
| [outputs/reviews/twelfth_equation_audit_A_L2_3_full_spectrum.md](../reviews/twelfth_equation_audit_A_L2_3_full_spectrum.md) | a3eb75e62d2409df12dea2d8b05a755d7ad485f6403a2f0c2838403d7f7f974f |
| [outputs/reviews/twelfth_adversarial_audit_A_L2_3_full_spectrum.md](../reviews/twelfth_adversarial_audit_A_L2_3_full_spectrum.md) | 7cfdab73d7b4b4950d83a4a1203d38305393e19e15ffdf1006e953c4123caea4 |
| [outputs/reviews/twelfth_equation_audit_A_L2_3_full_spectrum.json](../reviews/twelfth_equation_audit_A_L2_3_full_spectrum.json) | 9f13217e00e1046d5e0cb7fecda34914fa41abeb66ecb0c5de99ffc1741b2279 |
| [outputs/reviews/twelfth_adversarial_audit_A_L2_3_full_spectrum.json](../reviews/twelfth_adversarial_audit_A_L2_3_full_spectrum.json) | 3552ba57286c3e584a5d1c35c93d5f8cb5dafbd99c33715cddaa194898098008 |
| [plan/04_QUESTION_REGISTER.json](../../plan/04_QUESTION_REGISTER.json) | 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740 |
| [tasks/A_L1_L2_ALL_REMAINING.md](../../tasks/A_L1_L2_ALL_REMAINING.md) | a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72 |
| [inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) | f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a |

## 指定整数与全格算术

$B_q=q^6(q-1)!q!$ 严格递增，故以整数比较取得 $B_{q_0}\le N<B_{q_0+1}$。比值精确等于 $(1+1/q)^6q(q+1)$，由此和 Stirling 界得 $q_0\sim M_N/2$。先取常部分商 3 的分母 $m$ 跨过 $q_0^{1/3}$，则 $m\in[q_0^{1/3},4q_0^{1/3})$。下一步按模 $m$ 向下选 $q$，确保 $q_0-m<q\le q_0$，且 $q+m\le 2m^3$。紧随 $q$ 的部分商为 $q^2$，故 $q'=q^3+m$，并有 $q'+q\le2q^3$。独立整数检查覆盖 $q_0=125,10^3,10^6,10^9,10^{18}$ 的区间、相邻两次修改后的分母界和严格近共振界。一般性来自上述递推不等式。

全部普通步骤仍满足 $s'+s\le5s$。两次修改也满足 $s'+s\le2s^3$，故相邻收敛分数的整数基和误差交替符号给每个 $u\ge3$ 的 $\|u\xi_N\|>u^{-3}/2$。$u=1,2$ 由 $\xi_N\in(3/10,1/3)$ 单核，负整数由对称性覆盖。选择的对角共振满足 $q^{-3}/2<\|q\xi_N\|<q^{-3}$。非对角禁带在 $[0,1]$ 上各长 $4\kappa H^{-3}$，每高度壳按正负配对至多 $4H$ 条，全部禁带测度严格小于 $32/343<7/60$。因此使用的是完整全格约束，并保留共同下界 $2\kappa$。$\alpha_2=\beta-x$ 落在 $(1/4,2/5)$，$\alpha_1=x\in[3/10,5/12]$，二者都处在物理角域。有限禁带有可外包的端点，以 $16\kappa/J$ 控制尾带后可认证正余量。二分保留余量和闭集极限使所选角度在全部禁止带之外。

## 原族内的质量调节

$A_1=\operatorname{diag}(2c_i)$、$A_2=-I$ 和实际相邻伴随块直接满足 $C_i^\top G_i C_i=G_i$。角域给 $G_i$ 的特征值位于 $[1-\sqrt3/2,1+\sqrt3/2]\subset[1/8,2]$，并给 $\|BG^{-1/2}\|_{\rm HS}^2\le8\sum_i(4c_i^2+1)\le64$。初值 $(r,r)$ 及前一状态为零，故实际白化半径都是 $r=\sqrt{2s}\in[1,\sqrt3]\subset[1/2,2]$，且无静态分量。只在原冻结许可内选择成员。

在固定此次角度后，$d=|\zeta_k-\zeta_{-e_1}|\asymp q^{-3}$ 与半径无关。Bessel 首项夹逼给 $Np_k(s)/q^6\asymp(N/B_q)s^{2q-1}$，常数在闭 $s$ 区间统一。由 $q_0-q=O(q_0^{1/3})$ 和相邻比，$\log(N/B_q)=O(q_0^{1/3}\log q_0)=o(q)$。因此 $s=1/2$ 和 $3/2$ 分别把该比值送到 0 与无穷。连续性给开目标区间 $(1/2,2)$ 中的取值，且其原像含有理点。对大 $q$，首项因子 $e^{-4s}s^{2q-1}$ 严格递增，两个剩余正级数因子非减。用正级数尾界交错检查有理候选，可认证严格落在开区间并终止。该选择不要求判定是否恰等于目标端点，亦不要求精确求外盘零点。

## 真谱零点、分子和时间窗

在 $J=\lfloor\log q\rfloor$ 的小盒内，除 $-e_1$ 外的弦距可从该物理支撑处的全格下界扣除 $d$，给 $c(1+\|l\|_\infty)^{-3}$。小盒背景的三阶加权质量和统一有界。大盒中其余项用 $O(q^3)$ 的逆弦距乘 $J$ 外阶乘尾，得到 $o(1)$。所以 $b_k=p_{-e_1}/(1-\zeta_k\bar\zeta_{-e_1})+O(1)$，$|b_k|\asymp d^{-1}$ 且实部有统一正下界。完整外盘零点的误差项 $O(p_k^2q^6)$ 小于中心位移的量级 $p_kd$，已双审的径向公式给 $\delta_k\asymp p_kd^2$。由选中的 $s_N$ 得 $0<c_1\le N\delta_k\le C_1$，因此确实在预先指定的 $N$ 上捕获了谱权重。

实际第 $i$ 个标签是 $r\sin((n+2)\theta_i)/\sin\theta_i$，归一化因子 $e^{-2s}$ 由两条白化半径的总平方 $4s$ 得出。四个活动物理质量在等半径实现中相同且统一正。$\sin\theta_i\in[1/2,1]$，故 $\|v_{-e_1}\|/V$ 有共同正下界。两个实际输出均由同一个 $B$ 给出。$z_k$ 到指定物理支撑的距离与 $d$ 同阶，其余实际支撑由共同算术条件保持固定正分离。因此主项模至少为 $cV/d$，其余分子模之和仅为 $O(V)$。从真实非负谱和保留该项，再用 $(1+\delta_k)^{-N}\ge e^{-C_1}$，得到 $D_N^2/V^2\gtrsim q^6/N\asymp M_N^6/N$。上界沿用原族已双审的整体界。谱项和物理分子对应同一实际成员及同一个给定整数 $N$。

## 冻结验收范围

| 对象 | 旧上界 | 新上界 | 点态下界 | 同组族下界 | 未匹配差距 | 最优性 |
| --- | --- | --- | --- | --- | --- | --- |
| 原 $\mathcal P_*$ | A1 的 $O_\eta(N^{-1/2+\eta})$ | $O(M_N^6/N)$ | 前轮固定成员给同阶峰值子序列 | 全部充分大整数 $\gtrsim M_N^6/N$ | 固定轨道显式对数阶分别审查 | 族最坏率的全整数阶已匹配 |
| 指定固定轨道及其他合法参数组 | A1 基线 | 已审全谱及有限算术和 | 已证真实峰值与全谱下界 | 依各组共同算术约束 | 原根式固定轨道显式对数阶及其他组显式匹配范围 | 以各自实际证明为限 |

原 $\mathcal P_*$ 的两侧全整数估计已齐。族上确界下侧允许角度和半径随 $N$ 选择，每次运行的系统均保持固定。完整 §10 的首个仍开放项是固定原根式轨道的显式点态对数阶，当前一般类的相对谱表示仍保留。

