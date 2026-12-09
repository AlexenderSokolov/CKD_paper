# A-L2.4 固定有限多频物理谱与 B2 接口对抗审查

**PASS，覆盖 A-L2.4 冻结合同。** 任意固定有限活动频数的实际谱、商角色、全 $N$ 包络和有效充分整数成立。向 B2 交付的参数已按物理标签单位换回。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A-L2.4 | 660267368e1b5c6a7d2c2944fb7052fb4927cdd9ef924155b068161fa5b62147 |

作者为 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6。冻结 A 卡 §11 实际 SHA-256 为 a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72。冻结 Hardy 接口 SHA-256 为 475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2，冻结 A1 SHA-256 为 f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a。逐式回执与当前实际字节一致。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A_L2_MULTIFREQUENCY.md](../theory/A_L2_MULTIFREQUENCY.md) | 09569bcbd411e02f63b76c7d1271a9cf73096bf330a1ce8c1037d8201b393f6f |
| [outputs/checks/A_to_B2_interface.md](../checks/A_to_B2_interface.md) | 563966b98c73649e51a4325cb6df61e9f55dd5ea12f38cbdb7be5bab0f594851 |
| [outputs/theory/A_L2_ARITHMETIC.md](../theory/A_L2_ARITHMETIC.md) | 919dee1c66f60ec06426691d5e96cddcde662054f839bb4de0e83d6b8a471314 |
| [outputs/theory/A_L2_RESONANCE.md](../theory/A_L2_RESONANCE.md) | 58cb3451f1a096152dad582b30ca869aa0091e976d0ff0a931584620ea6e6e76 |
| [outputs/theory/A_L2_SHARPNESS.md](../theory/A_L2_SHARPNESS.md) | b52b5e9b41c6aa575d182622773f0230475def8ead7050829c7b458f9ca301d5 |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
| [outputs/theory/B2.md](../theory/B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [outputs/theory/B_CONSERVING_MULTIFREQUENCY.md](../theory/B_CONSERVING_MULTIFREQUENCY.md) | ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c |
| [outputs/theory/B_RESONANT_HAAR_MERGE.md](../theory/B_RESONANT_HAAR_MERGE.md) | 0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2 |
| [outputs/reviews/ninth_equation_audit_A_interfaces_multifrequency.json](../reviews/ninth_equation_audit_A_interfaces_multifrequency.json) | f4cbaefac0799f79f5c40bbeb53c3234d95fdb148c439cd04e80f1bcc9375950 |
| [outputs/reviews/ninth_equation_audit_A_interfaces_multifrequency.md](../reviews/ninth_equation_audit_A_interfaces_multifrequency.md) | bda119d2e1da6243853bbea229cf9bd5274e04fe55c1c81bb758c496ae1527ed |

从真实守恒伴随矩阵在轨道张成上的白化等距起步，核对正交旋转、可选静态和实负一。静态只在归一化 Gram 的指数差约去。实际读出仍给 $e^{-R^2/2}Dc$ 的零频标签。负一的两个半系数在同一阶二角色中相加，守恒 Gram 中仍保留其实际振幅。归一 Gram 的 Laurent 乘积绝对收敛，总质量为 1。精确关系格按完整类合并正质量及有限向量和，非饱和格的扭结保留。实标签由两侧共轭谱恢复，复化保持 HS 误差。对单一真实原子，Cesàro 几何平均由 1 支配并在 $L^2(\mu)$ 中逼近其指示，所以 Gram 等距满射。用全部实际归一标签的配对确定唯一目标谱像。按真正标签访问的伴随投影修改误差，Hardy 尾从第 $N$ 项开始。

有限比较须保留完整物理支撑，只对互异角色用频距。真谱与有限谱的归一 Cauchy 差给 $H_f(1+d^{-1})\sqrt{\tau_+}$。采用保留最小质量、保留总质量的正认证下界，有限模型首范数为 $V/\sqrt P$。独立重算三角权 Fourier 和。$b$ 个点的方窗自卷积除以 $b$ 后权重均不超过 1，对角为 $b$，非对角由 $1/(4b\|v\|^2)$ 控制。对同一原子，两个半圆按序排位的距离至少为 $jd$，故所有非对角项的绝对行和至多 $1/(bd^2)$。因 $bd\ge2$，剩余对角至少 $3b/4\ge M/4$。以有理系数精确核对阶四根的卷积窗口及其正交性。真实投影的窗损失 $\Delta$ 给静态配对平方和至多 $2M^2\Delta$，所以整窗的范数因子 $e^{-p_-/(16M)}$ 成立，欠一窗按收缩处理。整周期直接给更强的 $e^{-p_-/(4q)}$，适用于任意起点。

阈值法枚举原盒的商类像，比较完整类质量而非盒内的部分质量。两严格比较中至少一个可终止。盒外纯类总质量小于 $1/N$。被删除的任一原格点质量小于 $2u_N$，即便该类还含有盒外格点。逐行在尾部从首个低于阈值的点开始作几何和，两个尾加中央项给每行 $2(2J_0+3)u_N$。前 $m-1$ 个坐标越界的并集质量可被 $8(m-1)u_N$ 界住，因为相应坐标尾已在完整原盒尾内。故保留商角色的完整尾满足 $2A_Lu_N$。用 $u_N=32M^2 n/N$，$N\ge2M$ 给有限模型指数至少为 $n$，$2u_N\le p_{\rm tar}$ 保住全部目标类。主式对数因子来自 $u_N$ 的 $M^2$、盘内乘子的 $d^{-2}$，及 $O(L^{m-1})$ 行数。生效前直接用 $V$。固定 $m$ 及共享振幅上、下界和算术常数可使包络统一，若要原单位全族率还需共同的初始可见范数上界。

有关系判定时，完整类质量可由原盒成员和统一盒外尾外向逼近，正代表给正下界，不须查询任意实向量系数的精确零值。在固定有效实例，真实有限前缀能量可用实际归一 Gram 和标签反复细化。有关联的精确周期或有效频距时也可直接反解充分整数；只具关系接口和可认证物理参数时，正容差可依真实 Hardy 尾收敛用交错搜索保证终止。

三个回退中，实际单圆相邻态给白化平方半径 2，冻结 A1 两标量块各给半径 1，周期 $(1/3,1/4)$ 的原格类是 $4k_1+3k_2\bmod12$。精确复算这些周期代表覆盖全部 12 类。混合 $(\omega,\omega+1/2)$ 的 $\mathbb Z(-2,2)$ 关系确实保留两元扭结，奇偶卷积给不同的两种零自由指标质量，不能在核内并掉。B2 取正指数原单位时须将 A 的类索引取反并乘 $e^{R^2/2}$。实际守恒 source 核是 $e^{-X}k$，$k$ 的商类系数为 $e^X\bar p_\gamma$；因果行另按实际分母归一。A 仅认证单轨实际可见 HS；B2 的末槽深度界保留其自己的因果递推。
