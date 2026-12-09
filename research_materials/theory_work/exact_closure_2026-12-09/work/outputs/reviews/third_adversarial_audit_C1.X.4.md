# C1.X.4 对抗审查：真实首达、四层数量与松弛说明

独立审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。冻结校验 268 项通过。清单 SHA-256 为 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d，注册表 SHA-256 为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740。

| 冻结问题 | 原合同 SHA-256 |
| --- | --- |
| C1.X.4 | ccf6a02f0a8f4e08680a0cddccae38588e08dc0fb299ab2804f3ea73d61e130e |

数学作者为 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6 与 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。审稿人未参与上述推导。

**真实首达与四层数量 PASS。完整交付 NEEDS_REVISION。** 首个缺项是四层稿没有报告原合同要求的同阈值倍数或数量级。另需明确取整及旧推导各处松弛对结果的作用。已认证的四层整数与 C2.4 的实数改进适用域相同，首达结论有效。

相邻真实证书给 $a_3>1/2>a_4$ 与 $a_7>1/4>a_8$，两套程序重跑通过。各公式使用同一单位盘、真实 $Bz=-x_{t-1}$、实际 $G=I_2$、原零初值单位增益及 i.i.d.。$t=1/4$ 对应 RMS 阈值 $1/2$。原有限菜单数字的冻结有理幂核验覆盖 56 支。旧连续的两原整数由全域检查确认，两项新充分整数来自实际锚点并由逐路径单调性证成。表中各项均由实际证据支持。

| 均方阈值 | 旧有限菜单 | 原锚点旧连续 | 新 C2 充分 | 真实首达 | 菜单 / 真实 | 旧连续 / 真实 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $1/2$ | 349290431 | 349270773 | 4 | 4 | 87322607.75 | 87317693.25 |
| $1/4$ | 5629989288 | 5611171495 | 8 | 8 | 703748661 | 701396436.875 |

上述倍数由整数直接相除，新 C2 与真实之比均为 1。冻结锚点旧连续取整增加的实数长度分别在 $[0.995652,0.995683]$ 和 $[0.066905,0.067444]$，从全局最低实数长度的外向端点作差得到。真实锚点的实数长度本来就是整数 4 和 8。

稿中已量化连续化与更紧第 2 步锚点的差。冻结 C0 的各松弛可逐项定位。几何小球界的 $A$ 进入 $K_\gamma$。一次目标中心差分的 $J$ 进入 $B_{0,\gamma}$。负矩累计把 $B_{0,\gamma}a_0+(K_\gamma-2)_+(a_0-a_n)$ 放宽为常数 $b_\gamma$。Hölder 与倒幂线性化再把它转为标量充分长度，最后才向上取整。近阈值真实短步证书绕过前四类估计得到 4、8。本合同要求说明来源和认证差额，现有证据支持以上逐项定位及取整区间。单独归给各上游不等式的样本数减少尚无同口径分解。最小修订是把认证倍数、取整区间与来源对应补进四层主稿，再重绑该稿。证据字节和注册表错字的更正见 [连续与 C2 回执](third_adversarial_audit.md)。

## 实际受审版本

| 路径 | SHA-256 |
| --- | --- |
| [outputs/theory/C1_actual_error.md](../theory/C1_actual_error.md) | 9c9b6a8945c02262a8168e1fc06c43bdd2374e5c450e13c40b0cc1f2d344931d |
| [outputs/theory/C1_continuous_envelope.md](../theory/C1_continuous_envelope.md) | 3445fba62b7c823bcd731bf18fed3b539c307d02bc22783e71c0e80ccc421573 |
| [outputs/theory/C1_true_error_bounds.md](../theory/C1_true_error_bounds.md) | cff0462c3625854da29c96f3100cfb42de12858798b1c6020af17b948e5cf7bd |
| [outputs/theory/C2_constants_finite_N.md](../theory/C2_constants_finite_N.md) | 7fcabe752d5a506bc040c14934463344305d185ca70302f7220b8964a1fc9884 |
| [outputs/checks/C1_continuous_certificate.json](../checks/C1_continuous_certificate.json) | 29b7370d01aa6377507eabfb3e4099a8f90c7e0c866824f9930a3f4b5a4b4b83 |
| [outputs/checks/C1_register_binding_correction.json](../checks/C1_register_binding_correction.json) | 0fd9beb560e83809714de842a1e70bebbad94bdd82bfbee1761e5e257181b6a5 |
| [outputs/checks/C1_true_first_hit.json](../checks/C1_true_first_hit.json) | 6973e2c6317f430f5b087593a05a7f0c7b11996e802a6df49ea0159e396eebdf |
| [outputs/checks/C1_true_first_hit.py](../checks/C1_true_first_hit.py) | f74ff35b86f5ca9d38864b0519b8368c439949b34c3befb9e77f23c874ad39b6 |
| [outputs/checks/C1_true_first_hit_real_check.py](../checks/C1_true_first_hit_real_check.py) | f7e337190a65aca2983071a391a150ac7c09159b15dd2058de4afb8ba03c2e75 |
| [outputs/checks/check_C1_continuous.py](../checks/check_C1_continuous.py) | 5bee32eabcff535a1051786e9fec90c9e346235ca46b62bc9b6d3d3e4db79cc2 |
| [outputs/checks/check_C1_continuous_independent.py](../checks/check_C1_continuous_independent.py) | e96dd16176a2307a2f6fed954e1f8fd216f3db427ec855f6b559b73ad776a48e |
| [outputs/checks/C2_finite_N_certificate.json](../checks/C2_finite_N_certificate.json) | 9f2ead134ebe4d1d6bddf97b3b3abec84ce0ae4f409bbad6b0f58c9a048e31ac |
| [outputs/checks/C2_finite_N_certificate.py](../checks/C2_finite_N_certificate.py) | e7f014a908d27312fbf144bb673c6736ad6df3377f9fccdf53e9454fbd7a400a |
| [outputs/theory/C1_efficiency_gap.md](../theory/C1_efficiency_gap.md) | ef8c1d2ab078caf8874c82fa96e7cc21f9e3a5969cd646b0a1f2870964e12dad |
