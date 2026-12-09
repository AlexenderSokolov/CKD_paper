# C1.X.4 独立对抗审查

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。真实首达数学作者为 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6，审稿人未参与该结果推导。注册表 C1.X.4 原问题 SHA-256 为 ccf6a02f0a8f4e08680a0cddccae38588e08dc0fb299ab2804f3ea73d61e130e，按原始注册项重算并与冻结模板核对。共同的清单、主入口、截断与积分审查见[首轮回执](first_adversarial_audit.md)。

**真实首达子目标 PASS。** 对原单位盘、真实标签 $Y=-x_{-1}$ 的同一 i.i.d. 重启过程，以 $a_N=\mathbb E\|E_N\|_{\rm HS}^2$ 为指标，重算得到以下向外区间。

| 阈值 $t$ | $N_{\rm true}$ | $a_{N-1}$ | $a_N$ |
| --- | ---: | --- | --- |
| 均方 $1/2$ | 4 | $[0.585737166048,0.585737166049]$ | $[0.483846180484,0.483846180485]$ |
| 均方 $1/4$（RMS $1/2$）| 8 | $[0.287849897054,0.287849897055]$ | $[0.247272149034,0.247272149036]$ |

四组严格有理比较分别为 $a_3>1/2>a_4$ 和 $a_7>1/4>a_8$。投影收缩使 $a_N$ 非增，排除所有更早整数。主程序重建证书逐字节一致，实坐标程序以单独的积分和 $4n\cdot10^{-7}$ 截尾界同样分离。每个 $N$ 同时计标签、独立重启和更新。

**完整合同 NEEDS_REVISION，保持 PARTIAL。** 本次审查的是首达子目标。原合同还要求四层效率对照。实际稿已有同目标同阈值的旧有限菜单 349,290,431 与 5,629,989,288，其与首达的倍数为 87,322,607.75 和 703,748,661。首个未认证的式子是旧连续包络在其冻结合法域与原校准起点下的 $N_{\rm old,cont}(1/2)$。需同时证成在候选整数有合法指数达标，且在前一整数整个合法连续域均未达标。此后还需 $1/4$ 的同域证书、两阈值的新 C2 充分整数以及有依据的松弛归因。新登记的[注册入口](../theory/C1_efficiency_gap.md)已读回，两个外向区间、首达整数、旧有限菜单值和开放范围均与局部证据一致。

## 受审产物

| 实际受审路径 | SHA-256 |
| --- | --- |
| [outputs/theory/C1_true_error_bounds.md](../theory/C1_true_error_bounds.md) | cff0462c3625854da29c96f3100cfb42de12858798b1c6020af17b948e5cf7bd |
| [outputs/theory/C1_actual_error.md](../theory/C1_actual_error.md) | 9c9b6a8945c02262a8168e1fc06c43bdd2374e5c450e13c40b0cc1f2d344931d |
| [outputs/checks/C1_true_first_hit.py](../checks/C1_true_first_hit.py) | f74ff35b86f5ca9d38864b0519b8368c439949b34c3befb9e77f23c874ad39b6 |
| [outputs/checks/C1_true_first_hit.json](../checks/C1_true_first_hit.json) | 6973e2c6317f430f5b087593a05a7f0c7b11996e802a6df49ea0159e396eebdf |
| [outputs/checks/C1_true_first_hit_real_check.py](../checks/C1_true_first_hit_real_check.py) | f7e337190a65aca2983071a391a150ac7c09159b15dd2058de4afb8ba03c2e75 |
| [outputs/theory/C1_efficiency_gap.md](../theory/C1_efficiency_gap.md) | 9c94c7ac1454cb2ce1dfb3f39cb97571bb2b946aed7ac880ab2b5fdf9bdbda78 |
