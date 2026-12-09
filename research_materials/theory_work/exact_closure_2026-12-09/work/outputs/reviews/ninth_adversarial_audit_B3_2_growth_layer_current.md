# B3.2 固定系统对数深度下界修订复审

**PASS，覆盖 B3.2 冻结合同。** 新版明确增长层比较的物理直流系数为零。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| B3.2 | f315a7e47d942d6a695a0d4f36790910dbed31e7ca9458390f4a3b27b69951b0 |

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。实读冻结 B 卡 §7.2，任务卡 SHA-256 为 a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6。新旧正文逐行比较，B3.2 只改首段适用条件，式 (4)–(7) 及严格区间比较保持。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/B3.md](../theory/B3.md) | a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac |
| [outputs/theory/B2.md](../theory/B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [outputs/theory/B_METRIC_ORBIT.md](../theory/B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| [outputs/theory/B_CONSERVING_MULTIFREQUENCY.md](../theory/B_CONSERVING_MULTIFREQUENCY.md) | ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c |
| [outputs/theory/B_RESONANT_HAAR_MERGE.md](../theory/B_RESONANT_HAAR_MERGE.md) | 0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2 |
| [outputs/theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md](../theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md) | f74e8b69e278affc53b7fb931b9deebb32c3da35ad8c7a187ef416fd61247496 |
| [outputs/theory/B_PROPAGATION_FORCING.md](../theory/B_PROPAGATION_FORCING.md) | bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb |
| [outputs/reviews/ninth_adversarial_audit_B3_2_growth_layer.json](../reviews/ninth_adversarial_audit_B3_2_growth_layer.json) | 0ae0f0398c378c6132c2d0b974b63e7c0a998a6689ab82f6874c357d8375c1ea |
| [outputs/reviews/ninth_adversarial_audit_B3_2_growth_layer.md](../reviews/ninth_adversarial_audit_B3_2_growth_layer.md) | 9601beee85f0ee8dbe5bac2f4d01a7aa2a91533f8998e497b48d7610c6e529e6 |

固定见证 $x_t=bR_{2\pi t\alpha}e_1$ 的实际 $y_t=x_{t+1}$ 没有直流。故 $q^L y_T$ 仍是实际理想项，历史逐式核验的 $F/t$ 强迫、有序传播和标签计数可继续使用。再次有理复算同一系统的旧充分区间上端小于 $23/50$，新有序估计在 $s=3,c=93/200$ 给 $\delta>1/200$。在整数路径 $L(T)=\max(1,\lfloor c\log T\rfloor)$ 上，取整起点后 $R/q^{L(T)}\to0$，实际物理误差与 $bq^{L(T)}$ 的比趋于 1。临界和其他联合路径仍各按其冻结原题。
