# A-L2.1/.2 独立对抗审查

**PASS，覆盖 A-L2.1 和 A-L2.2 的完整冻结合同。**

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A-L2.1 | b664908aedef9af81ba9d2a111d9b70ffa6cc3caabfba2b7ec79b29be465c3e5 |
| A-L2.2 | 89e41bb90183ccd9509bc87d8f24f80613952a2390a36eb31001c78792e158e0 |

A-L2.1 作者为 chat_0d5643c9-f354-4eee-b085-c30986c72233 与 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。A-L2.2 作者为前者。冻结 A 卡 §8–9 的实际任务卡 SHA-256 为 a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72。逐式回执已按其证据映射逐项核对实际字节。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A_L2_ARITHMETIC.md](../theory/A_L2_ARITHMETIC.md) | 919dee1c66f60ec06426691d5e96cddcde662054f839bb4de0e83d6b8a471314 |
| [outputs/checks/A_L2_arithmetic_examples.md](../checks/A_L2_arithmetic_examples.md) | 3b51f0de01d7dd360cfa48f6071e498bbe3ab5d3f6ed2c813a2ab5a6bd28cec6 |
| [outputs/checks/A_L2_effective_search_contract.md](../checks/A_L2_effective_search_contract.md) | 87ff173720d47e5e5c8e423d70b79e8b0002fc7b2e783f008b26f40cde2de3aa |
| [outputs/theory/A_L2_RESONANCE.md](../theory/A_L2_RESONANCE.md) | 58cb3451f1a096152dad582b30ca869aa0091e976d0ff0a931584620ea6e6e76 |
| [outputs/checks/A_L2_merged_spectrum.md](../checks/A_L2_merged_spectrum.md) | 49421e804c7880a0f4ecec94dbff455248b2a0c394063c286156038c79c60e10 |
| [outputs/checks/A_L2_relation_lattice.md](../checks/A_L2_relation_lattice.md) | ba83801397b7cf216403da8acb214bb50b683223f64afa41be2184ea85b1c686 |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
| [outputs/baseline/SMALL_DIVISOR_ERRATUM.md](../baseline/SMALL_DIVISOR_ERRATUM.md) | 4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb |
| [outputs/reviews/first_equation_audit.json](../reviews/first_equation_audit.json) | 1b4cc9b28960ad326adb1f76dd0c5246d6de34a584599ca2ee1300144d6c5ddd |
| [outputs/reviews/first_adversarial_audit.json](../reviews/first_adversarial_audit.json) | 7f58969912e9fefe4ac3d42acf9b1b76a0e48f318890fdaea3fdaa0a628e11c2 |
| [outputs/reviews/sixth_equation_audit_A_L2.json](../reviews/sixth_equation_audit_A_L2.json) | 688afd915665012b0c967e8fcfeb095d4ea53555578630b2da588b7294f8f522 |
| [outputs/reviews/sixth_equation_audit_A_L2.md](../reviews/sixth_equation_audit_A_L2.md) | 3fe0310a844272f409052ea43bae6073b586bdeda0b16b45dfd7dbd694f1e330 |

## A-L2.1 有限频距、选定尺度及有效搜索

从实际守恒轨道、白化后正交旋转和物理标签重算 Gram 及目标。常值白化分量在归一化核中约去，仍经物理读出给零频目标。复化保持平方 HS 范数。伴随误差按标签时间访问 $e_0,\ldots,e_{N-1}$，故 Hardy 尾从第 $N$ 项开始。对保留全部目标原子的有限模型，删去的完整谱质量 $\tau$ 给误差 $\|F_\Lambda\|_\infty\sqrt{\tau}$，数值因子来自同一个原模型的等距。几何和给窗的 $Mp_*/(2P)$ 初始配对平方下界。以同窗实际修正的平方和 $E$ 作比较，$\sum_{j=1}^M(1+\sqrt{j-1})^2 E\le2M^2E$，故范数因子至多 $\exp(-p_-/(8M))$。单原子、短窗和 $N=0$ 均有界。

同一固定两频 $\alpha=(\sqrt2-1,\beta)$ 上，好尺度 $K_n=q_n/4$ 的整数范数下界为 $1/(4q_n^3)$。手核前缀分子的互素性和范数分解。非零首坐标时整数范数至少为 1，另一共轭因子小于 $4q_n|u|$，前缀误差至多 $q_n/q_{n+1}$。 用首个 $q=100$ 的 $101^2-1$ 个差向量重算前缀间距有理下界。坏尺度 $K'_n=q_n/2$ 恰纳入差向量 $(0,q_n)$，盒外原子 $(K'_n+1,0)$ 以 Bessel 首项提供质量下界。因此全盒的频距乘尾质量判据失败，沿好尺度却成立。全程为同一实际 $G=I_8$、同一核与同一物理标签轨道。

对于无共同算术常数的另一物理族，固定输出、半径与 $G$，每个成员仍有同一多项式指数。固定前缀能量连续，非共振首输出圈初能量由原谱计算。它与首频为零所得初能量的差严格为正，因为 $e^{-2}I_1(2)<1$。先给 $N$ 再选族成员得到共同趋零包络的反例。每个固定成员仍有定性恢复。

有效搜索先用已认证的关系格分组，并用原格代表的正质量控制分母。零分子可照算，避免对任意可计算实数作等零判定。对每个有限 $N$，以初能量上界减累计真实更新能量下界。把有限前缀与区间精度交错搜索，任一固定 $N_*$ 的严格达标最终会被找到。单调性把达标延伸到后续整数。该规则返回充分标签数。

## A-L2.2 合并、取消与实际周期

只有 $k-l\in\mathcal L$ 才合并。正质量的无限和可按类重排。完整类质量由有限原盒求和与整个盒外尾包围，物理向量先有限求和再除质量。秩一采用未饱和的 $qu$ 和整数补基，$q$ 个角色先正交消去交叉项，时间步长 $q$ 保留自由频率 $q\omega$。在实际两原子扭结例，$(-1,1)$ 的相位为半周，$(-2,2)$ 才是关系。两扭结的总质量取两个 Laurent 级数的乘积，差质量取第二因子替换为 $z\mapsto-z$ 的乘积。后者为常数 1，故 $j=0$ 的两扭结质量严格不同。奇时间差归一化 Gram 等于 $e^{-4}$，偶时间差还含自由频率。

同频将两个正频目标向量相加，反频交换第二圆的正负频向量后相加。两圆在读出前作实际系统的正交共轭，差输出块严格消去，和输出块保留。手核单位圆旋转在反射下的共轭以及相邻拼接保持，故这两种取消都发生在真实 AR(2) 物理标签中。取消不删除谱质量。全物理读出在非零伴随特征空间上单射。零幅度先降维，零角并入常值，全目标为零给 $V=0$。

两有理频率例中 $4k_1+3k_2\bmod12$ 命中全部 12 类，实际相邻状态同时复位的最小周期为 12。对任意起点，完整周期的非对角项由几何和为零。另在 $\mathbb Z[X]/(X^4-X^2+1)$ 中复核了 12 类和任意起点的 Fourier 相消。加上每类完整质量给 $q p_*$ 加权 Gram 下界。整周期与不足一周期的收缩因子均覆盖全 $N$。
