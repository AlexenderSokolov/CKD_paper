# B2.5 与 B2.6 现版边界及整数调度复审

**PASS，覆盖 B2.5 和 B2.6 的冻结合同。** 本回执绑定稳定主入口与新版定量附页。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| B2.5 | 4cee8fcfc4bc22a282263256fe0e20ec12156a6b306df1ada37b027c945dfb75 |
| B2.6 | d76e3bfaadea711ba70436572cf285faedc8de5210e6ba70e2d203346b328b39 |

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。冻结 B 卡 §5.5–5.6 实际 SHA-256 为 a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6。上一轮独立对抗回执漏检了无非实旋转平面时仍可能存在活动负一分量的边界。现版按实际状态恒定的条件重审。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md](../theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md) | bbd1bedf9a95b94144db42cfc748ecbe12c20dd28372bd69868cc5b7c9c09099 |
| [outputs/theory/B2.md](../theory/B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [outputs/theory/B_METRIC_ORBIT.md](../theory/B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| [outputs/theory/B_CONSERVING_MULTIFREQUENCY.md](../theory/B_CONSERVING_MULTIFREQUENCY.md) | ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c |
| [outputs/theory/B_RESONANT_HAAR_MERGE.md](../theory/B_RESONANT_HAAR_MERGE.md) | 0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2 |
| [outputs/reviews/seventh_adversarial_audit_B2_multi_2_2.json](../reviews/seventh_adversarial_audit_B2_multi_2_2.json) | c82a75bf961e1fa2bc0fad33c53a78bcead08051bf7a272ce780ce98e75330c3 |
| [outputs/reviews/seventh_adversarial_audit_B2_multi_2_4.json](../reviews/seventh_adversarial_audit_B2_multi_2_4.json) | 8ef8009942d7108ba93dadb1c37a279f0acda78abe19c7822f2ae2f958d18944 |
| [outputs/reviews/ninth_adversarial_audit_B2_boundaries_schedule.json](../reviews/ninth_adversarial_audit_B2_boundaries_schedule.json) | dbc41fd496fcd37b9e9095187d087054123170207adfee8f6cd2fcda94d718f8 |
| [outputs/reviews/ninth_adversarial_audit_B2_boundaries_schedule.md](../reviews/ninth_adversarial_audit_B2_boundaries_schedule.md) | 1f86900d67aad43fa02f49f3ecca595d30ba5f2c998011f67c71930ebedd4a51 |
| [outputs/reviews/ninth_equation_audit_B2_boundaries_5.json](../reviews/ninth_equation_audit_B2_boundaries_5.json) | 8b29e58ca4ea5cf970cca78f4a9913e4448a14efe3d848789d2722ed2de16008 |
| [outputs/reviews/ninth_equation_audit_B2_boundaries_5.md](../reviews/ninth_equation_audit_B2_boundaries_5.md) | b7a600f87fa4e78fa079447819f1ddd68c24bad618ebf92fd564e97e89f82a5b |
| [outputs/baseline/PROPAGATION_NORM_ERRATUM.md](../baseline/PROPAGATION_NORM_ERRATUM.md) | dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957 |
| [outputs/baseline/SMALL_DIVISOR_ERRATUM.md](../baseline/SMALL_DIVISOR_ERRATUM.md) | 4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb |
| [outputs/reviews/ninth_equation_audit_B2_boundaries_6.json](../reviews/ninth_equation_audit_B2_boundaries_6.json) | c4245b5cbc2ce4cdada7f2de1fad53695afba6f048556b9990f4e9a70b101d1a |
| [outputs/reviews/ninth_equation_audit_B2_boundaries_6.md](../reviews/ninth_equation_audit_B2_boundaries_6.md) | f45f3be9e8517156641f7e00a4071e68177d6f647356189d72126e5464ac788e |

## B2.5 恒定状态和纯负一

固定实际保守轨道时，所有非实旋转分量与 $c_-$ 同时为零，等价于实际状态恒定。此时两点来源核恒为 1，上一轮已复算的 source 二项式残差及 matched-row Cesàro 公式适用。在纯负一例，$Z_1=(1,-1)$、$Z_2=(-1,1)$，实际 $A_1=0,A_2=1$ 给 $y_1=-1,y_2=1$。实际 $G=I_2$ 使核指数为 $-2-2=-4$。一层零初始化的严格历史标签头分别给 source 预测 $-e^{-4}$ 和 matched row 预测 $-e^{-4}/(1+e^{-4})$，故两真实残差恰为 $1+e^{-4}$ 与 $1+e^{-4}/(1+e^{-4})$。把实际 $G$ 换成 $(\log 2)I_2/4$ 独立用有理数复算同边界，得到 $3/2$ 与 $4/3$。两相位 Haar 的符号乘子在原度量下是 $\tanh 2$。符号分支不再进入静态公式。

重核了新表中物理读出相消、零幅删相位和混合角色合并的入口。后续两变量界保留实际 $G$ 及同一物理 $B$。非卷积时，原标签某一角色为零仍允许后层经双变量核出现该角色。近共振的核平均非统一证据与原单位物理残差仍各在相应量词内。

## B2.6 精确关系输入与可计算整数

现版单独要求精确关系格、成员判定接口或可精确生成关系格的符号表示。首先判定 $h\in\Lambda$，只对有限盒中已知非平凡的角色用外向区间取得严格正的小除数下界。正下界最终可认证，而仅给收缩数值区间时无法用同一理由判定精确共振。解析尾预算两次几何筛选，固定深度后的有限项以 $T^{-1/2}$ 控制，因此 matched row 保持每个 $T\ge T_0$ 的物理末槽误差阈值。等号可通过保守上端和严格裕量处理。

原 source 的精度和有限前缀公平枚举也能终止。实际固定点尾残差趋零，任取严格达标的一个前缀，足够精度会在某个有限轮次认证它。该规则给一个可选末槽及 $L=T-1$，全晚前缀的有效阈值仍属 BP.3。附页 §3 已逐项列出冻结承诺域、实际子定理和尚未覆盖的断言。主入口 B2.md 含物理对象和因果核，定量附页与依赖都列入本回执绑定。
