# B3.5 固定物理族与退化范围独立对抗审查

**PASS，仅限受审局部稿给出的几个族结论。** 固定共同算术常数的紧族最坏阶、两类小几何能量退化、source 固定点下界和跨角的一层理想比较失效均成立。保持正几何能量且去掉共同算术常数的全族最优深度率仍开放。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| B3.5 | f734fa316f2c3a4af5ba746beabeabb97c2249e38b2585dfc17f54153de65494 |

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。冻结 B 卡 §7.5 实读 SHA-256 为 a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6。原题要求分别核对固定族最坏前缀和同一系统的无界坏前缀。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/B_PHYSICAL_FAMILY_WORST_CASE.md](../theory/B_PHYSICAL_FAMILY_WORST_CASE.md) | f683601d88c06d588add9c1895844d1f21a674e5478de8a66b933b92fd8687e0 |
| [outputs/theory/B3.md](../theory/B3.md) | 656887b497ec096907262a9ab4058ee625be4544db163a9345881a4ace00f0e3 |
| [outputs/theory/B2.md](../theory/B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [outputs/theory/B_CONSERVING_MULTIFREQUENCY.md](../theory/B_CONSERVING_MULTIFREQUENCY.md) | ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c |
| [outputs/theory/B_RESONANT_HAAR_MERGE.md](../theory/B_RESONANT_HAAR_MERGE.md) | 0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2 |
| [outputs/theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md](../theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md) | f74e8b69e278affc53b7fb931b9deebb32c3da35ad8c7a187ef416fd61247496 |
| [outputs/reviews/ninth_adversarial_audit_B3_2_growth_layer.json](../reviews/ninth_adversarial_audit_B3_2_growth_layer.json) | 0ae0f0398c378c6132c2d0b974b63e7c0a998a6689ab82f6874c357d8375c1ea |

## 固定紧族和同一成员的最坏阶

共同小除数条件只取闭的有限或无限交。$j=1$ 使 $\alpha\ge\kappa$，$j=2$ 使 $1-2\alpha\ge\kappa 2^{-\sigma}$，所以在原开区间表示下实际频率集仍紧，且含指定根式频率。与 $[x_-,x_+]$ 的乘积为同一紧族。每个成员内固定真实 $A_2,B,G_x,z_1$，标签常模 $b$。实际几何能量 $x=2b^2\cdot x/(2b^2)$，故没有把标签幅度和白化幅度偷换。

由圆周指数权的导数，$(I_1/I_0)'$ 恰是 $\cos$ 的严格正方差，$q(x)$ 严格下降。对统一强迫上界的复核使用 $x\le x_+$、$\lambda_j\le1$、物理系数和为 $b$，以及同一小除数常数与双边带权 Bessel 尾。B3.2 的有序式适用于这里的纯单频无直流圆。统一除以 $q_*^L$ 后，余量为 $O(T^{-\delta_*})$，而所有成员的理想项不超过 $bq_*^L$。取同一个成员 $(x_-,\sqrt2-1)$ 得理想项等于该上界，反三角不等式给同一起点后的全部 $T$ 的下侧。于是族最坏阶和同一成员的坏前缀都有证据。固定的深度路径可含 $L=0$，短对数区间由严格的 $\delta_*>0$ 规定。B3.1 中混合静态的范围问题不进入此处。

## 两类幅度退化和跨角边界

固定真标签幅度 $b>0$，令实际 $G_x$ 趋零时，物理误差仍在原单位。统一余量的条件改用 $1-e^{2x_+}/s-c\log(1+s)>0$。对每个固定有限 $L$，$q(x)^L$ 在 $x\downarrow0$ 时趋 1，因此上确界夹到 $b+O(T^{-\delta})$。可选的 $x_T=\min(x_+,1/T)$ 给 $L(T)x_T=O(\log T/T)$；所证 $\delta<1$，这项低于允许余量。对任一固定 $\varepsilon\in(0,b)$，必要的最终深度随 $x\downarrow0$ 至少按 $2\log(b/\varepsilon)/x$ 增长。

固定实际 $G=I_4$，允许真幅度 $0\le b\le b_+$，取 $b_+>0$。令 $u=b\sqrt L$，则 $L\log q(2u^2/L)\to-u^2$ 对有界 $u$ 一致。因为 $(1-q(2b^2))/b^2$ 在 $b=0$ 有正延拓，并在其余固定紧区间为正，尾部由 $u e^{-c_1u^2}$ 一致控制。故在 $L(T)\to\infty$ 的短对数区间，$\sqrt L$ 乘最坏真实绝对误差的极限为 $\max_{u\ge0}u e^{-u^2}=1/\sqrt{2e}$，传播余量是低阶。$b=0$ 的单独成员标签和误差恒零，全零族也由此处理。

对保持 $b>0$ 的实际度量族及任意固定 $T\ge2$，$q_G$ 的自核归一化因真实白化能量趋零而给 $Q_x\to Q_0$。$Q_0$ 是对角及下三角全 1 的矩阵，逆为同槽减前一槽。对首槽无历史的实际协议，固定点末槽趋向 $y_T-y_{T-1}$，真实模恰是 $2b|\sin(\pi\alpha)|$。有限三角逆连续，故每个 $T$ 都可在严格正定成员中取到固定的正下界，排除这一度量族的共同 source 全尾达标阈值。整个构造的坏成员可以随 $T$ 变，固定成员的定性收敛与此并存。

跨角一层例保持 $x,b,G_x$，用 $\alpha_T=\sqrt2/(128T^2)$ 并按同角重新确定 $A_{2,T},B_T,z_1$。每个成员都无理，第一差的间距已趋零，故无共同正小除数常数。严格历史标签头给实际一层误差至多 $be^{2x}/T+2\pi b T\alpha_T=o(1)$，而对应 Haar 理想模为同一正数 $bq(x)$。由此得到一层实际与理想比较的正偏差下界。实际误差在这些成员上趋零，这个见证只反驳该比较的族统一性。去掉共同算术常数后，保持正幅的跨频率族是否存在更深层实际坏误差，以及其最优尺度，仍须独立证明。
