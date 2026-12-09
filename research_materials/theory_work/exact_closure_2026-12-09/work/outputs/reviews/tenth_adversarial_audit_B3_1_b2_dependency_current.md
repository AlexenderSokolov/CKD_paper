# B3.1 固定层末槽公式的现行依赖复审

**PASS，覆盖冻结 B3.1 合同。** B3 主稿的已审证明及公式未改。B2 附页重新绑定为当前版本。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| B3.1 | dd685ad3a456599650e79e528cc8cadae724ae276ab8623be4ac32487b95b912 |

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。冻结 B 卡 §7.1 实际 SHA-256 为 a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/B3.md](../theory/B3.md) | a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac |
| [outputs/theory/B2.md](../theory/B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [outputs/theory/B_METRIC_ORBIT.md](../theory/B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| [outputs/theory/B_CONSERVING_MULTIFREQUENCY.md](../theory/B_CONSERVING_MULTIFREQUENCY.md) | ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c |
| [outputs/theory/B_RESONANT_HAAR_MERGE.md](../theory/B_RESONANT_HAAR_MERGE.md) | 0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2 |
| [outputs/theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md](../theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md) | bbd1bedf9a95b94144db42cfc748ecbe12c20dd28372bd69868cc5b7c9c09099 |
| [outputs/theory/B_PROPAGATION_FORCING.md](../theory/B_PROPAGATION_FORCING.md) | bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb |
| [outputs/reviews/ninth_adversarial_audit_B3_1_fixed_layer.json](../reviews/ninth_adversarial_audit_B3_1_fixed_layer.json) | 3de25cc5f740485ddd32baf202bd0187c5197b6e7b05743fa00091b94807dcea |
| [outputs/reviews/ninth_adversarial_audit_B3_1_fixed_layer.md](../reviews/ninth_adversarial_audit_B3_1_fixed_layer.md) | f4a19aea8ca54185a884eaaad66a0bac1a55b62c992b14681e7ff9d6907db6a3 |
| [outputs/reviews/ninth_adversarial_audit_B3_1_fixed_layer_current.json](../reviews/ninth_adversarial_audit_B3_1_fixed_layer_current.json) | 3a16a489f9979fe22f3f2be72cd6707c37a3d3b5e2a022af29c5020d84535051 |
| [outputs/reviews/ninth_adversarial_audit_B3_1_fixed_layer_current.md](../reviews/ninth_adversarial_audit_B3_1_fixed_layer_current.md) | 0072e5f7285de5377e0bf1431f7ed83b662744682ae0e5ad9e47367874dd8070 |
| [outputs/reviews/ninth_adversarial_audit_B2_boundaries_schedule_current.json](../reviews/ninth_adversarial_audit_B2_boundaries_schedule_current.json) | bc0d00d4da0ebbeb667afde8c1ef81111583c9454a4dcc1e4ca95cdc6653d25d |
| [outputs/reviews/ninth_adversarial_audit_B2_boundaries_schedule_current.md](../reviews/ninth_adversarial_audit_B2_boundaries_schedule_current.md) | 079a420b61089e2b11f54e93470cc0ecfe4141b47cffcdcc07ccdebfa7bf2dd0 |

新版 B2 附页把恒定分支限于所有非实旋转分量和实负一分量均未激活；纯负一的状态、核与真标签仍由一般周期闭包处理。实际因果残差递推、理想函数及 B2.3 的有限前缀误差界不变。整数调度现在单独要求精确关系格或成员判定，外向区间只用于数值；该条件影响全尾阈值的可认证性，一般固定系统的固定层 limsup 仍由其数学余量和轨道的稠密访问直接证明。实际常值和负一的分流与 B3.1 中混合直流在 $L\ge1$ 只按真实谐波、$L=0$ 按总物理标签的公式相容。纯圆的一层等号反例沿用同一个真实系统，核、标签和末槽的严格过去约定均未改。
