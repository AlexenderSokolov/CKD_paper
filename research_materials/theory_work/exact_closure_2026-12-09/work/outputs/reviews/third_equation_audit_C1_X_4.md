# C1.X.4 第三批逐式审查：四层比较与覆盖范围

审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。作者为 `chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6` 与 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`。审稿人未参与推导。原问题 C1.X.4 SHA-256 `ccf6a02f0a8f4e08680a0cddccae38588e08dc0fb299ab2804f3ea73d61e130e`，见[冻结合同](../../plan/04_QUESTION_REGISTER.json)及[C 卡 `5](../../tasks/C_L3_L4_ALL_REMAINING.md)。

**四层整数、真实首达及新旧保证比较 PASS。完整 C1.X.4 回执 NEEDS_REVISION。** 受审效率正文已给绝对差额和同条件四层比较，首缺是冻结合同明示的同阈值倍数或数量级差未在定稿中列出。旧界的来源段落亦漏单列取整。下面独立复算具体比值并定位五项不等式，供作者完善证据范围。本判定仅针对定稿覆盖，四层整数无数学缺口。

| 实际受审路径 | SHA-256 |
| --- | --- |
| [outputs/theory/C1_actual_error.md](../../outputs/theory/C1_actual_error.md) | `9c9b6a8945c02262a8168e1fc06c43bdd2374e5c450e13c40b0cc1f2d344931d` |
| [outputs/theory/C1_continuous_envelope.md](../../outputs/theory/C1_continuous_envelope.md) | `3445fba62b7c823bcd731bf18fed3b539c307d02bc22783e71c0e80ccc421573` |
| [outputs/theory/C1_efficiency_gap.md](../../outputs/theory/C1_efficiency_gap.md) | `ef8c1d2ab078caf8874c82fa96e7cc21f9e3a5969cd646b0a1f2870964e12dad` |
| [outputs/theory/C1_true_error_bounds.md](../../outputs/theory/C1_true_error_bounds.md) | `cff0462c3625854da29c96f3100cfb42de12858798b1c6020af17b948e5cf7bd` |
| [outputs/theory/C2_constants_finite_N.md](../../outputs/theory/C2_constants_finite_N.md) | `7fcabe752d5a506bc040c14934463344305d185ca70302f7220b8964a1fc9884` |
| [outputs/checks/C1_continuous_certificate.json](../../outputs/checks/C1_continuous_certificate.json) | `29b7370d01aa6377507eabfb3e4099a8f90c7e0c866824f9930a3f4b5a4b4b83` |
| [outputs/checks/C1_register_binding_correction.json](../../outputs/checks/C1_register_binding_correction.json) | `0fd9beb560e83809714de842a1e70bebbad94bdd82bfbee1761e5e257181b6a5` |
| [outputs/checks/C1_true_first_hit.json](../../outputs/checks/C1_true_first_hit.json) | `6973e2c6317f430f5b087593a05a7f0c7b11996e802a6df49ea0159e396eebdf` |
| [outputs/checks/C1_true_first_hit.py](../../outputs/checks/C1_true_first_hit.py) | `f74ff35b86f5ca9d38864b0519b8368c439949b34c3befb9e77f23c874ad39b6` |
| [outputs/checks/C1_true_first_hit_real_check.py](../../outputs/checks/C1_true_first_hit_real_check.py) | `f7e337190a65aca2983071a391a150ac7c09159b15dd2058de4afb8ba03c2e75` |
| [outputs/checks/check_C1_continuous.py](../../outputs/checks/check_C1_continuous.py) | `5bee32eabcff535a1051786e9fec90c9e346235ca46b62bc9b6d3d3e4db79cc2` |
| [outputs/checks/check_C1_continuous_independent.py](../../outputs/checks/check_C1_continuous_independent.py) | `e96dd16176a2307a2f6fed954e1f8fd216f3db427ec855f6b559b73ad776a48e` |
| [outputs/checks/C2_finite_N_certificate.json](../../outputs/checks/C2_finite_N_certificate.json) | `9f2ead134ebe4d1d6bddf97b3b3abec84ce0ae4f409bbad6b0f58c9a048e31ac` |
| [outputs/checks/C2_finite_N_certificate.py](../../outputs/checks/C2_finite_N_certificate.py) | `e7f014a908d27312fbf144bb673c6736ad6df3377f9fccdf53e9454fbd7a400a` |
| [outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md](../../outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | `32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb` |
| [outputs/reviews/first_equation_audit_C1_X_4.json](../../outputs/reviews/first_equation_audit_C1_X_4.json) | `b1ce2e0cf24e07bc56c7747b526ca14d519a76e7b401576c3d7d680b6cc96cae` |
| [outputs/reviews/first_adversarial_audit_C1.X.4.json](../../outputs/reviews/first_adversarial_audit_C1.X.4.json) | `75b79a89bb8581ea7e8315df4a7ac80cfb2c9f6d5dcf62b22c90004e3c115248` |

同一白化单位盘、实际 $B=[0,-1]$ 和 $G=I_2$、零初值单位增益 source，每个样本都是一次独立重启、一个真实标签和一次更新。阈值按均方计。对实际误差，由正交投影收缩 $a_n$ 非增。两套已独立审过的有限矩实现都逼近真实二阶转移 $\mathcal T(Q)=\mathbb E[P_w Q P_w]$，截断低阶回流和尾能量均已包住，故 $a_3>1/2>a_4$、$a_7>1/4>a_8$ 的外向证书排除全部更早整数。更早的逐式回执只审核这部分。当前同一历史证书的注册表元数据拼写已由新勘误按原证书 SHA 和实际注册表更正，首次通过的数学证据版本仍可追溯。

冻结有限菜单的 56 个分支以独立有理幂校验给 349,290,431 和 5,629,989,288，认证汇总所绑定旧证书 SHA-256 为 `dd496dab8c660aa9daf328967a753ec060055c56db994d9070da667636385e3b`。旧连续包络对固定旧锚点全域认证给 349,270,773 和 5,611,171,495，新 C2 全域实数上界比较使充分长度和充分整数均降至 4 和 8。[旧整数核验](../../inputs/round2/results/checks/c1_independent_certificate_check.json) · [本批旧连续及 C2 审查](third_equation_audit.md)

| 均方阈值 | 旧菜单 | 旧连续 | 新 C2 | 真首达 | 旧菜单 / 真首达 | 旧连续 / 真首达 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $1/2$ | 349,290,431 | 349,270,773 | 4 | 4 | $349290431/4$ | $349270773/4$ |
| $1/4$ | 5,629,989,288 | 5,611,171,495 | 8 | 8 | $703748661$ | $5611171495/8$ |

逐阈值，连续化节省 19,658、18,817,793，单独更新旧第 2 步锚点再节省 3、2，保持旧锚点基准并使用新 C2 分别节省 349,270,769、5,611,171,487。新 C2 与真实首达之比均为 1。对原公式的解析最小实长度取上整，增加量介于 $[0,1)$，新 C2 的两个实数交点本身为整数。几何小球控制样本低谱系数 $A$，中心差分及余项给物理目标低谱常数 $J$。负矩累计把 $B_{0,\gamma}a_0+(K_\gamma-2)_+(a_0-a_n)$ 放宽为 $b_\gamma$。标量阶段接 Hölder 与倒幂 Bernoulli 不等式。最后才按每支阈值长度取整。这些位置可从冻结 C0 的式 (4)–(7) 逐一定位。四层表仅能把省去这组界于短步处的松弛作为整体比较，各不等式的独立数值份额没有分离证据。[旧 C0 `3](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)
