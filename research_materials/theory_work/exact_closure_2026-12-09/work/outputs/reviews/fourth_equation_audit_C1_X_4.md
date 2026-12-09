# C1.X.4 修订版逐式复审

**PASS。** 同阈值四层倍数、原菜单和连续包络的取整外向量，以及五项松弛对应的作用式，均已补齐。旧版待修回执保留作为版本记录。审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`，未参与作者稿或证书推导。作者为 `chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6` 和 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`。

原合同 C1.X.4 SHA-256 `ccf6a02f0a8f4e08680a0cddccae38588e08dc0fb299ab2804f3ea73d61e130e`。注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`，冻结包再次核验 268 项通过。[原合同](../../plan/04_QUESTION_REGISTER.json) · [旧版回执](third_equation_audit_C1_X_4.md)

| 均方阈值 | 旧菜单 / 真首达 | 旧连续 / 真首达 | C2 / 真首达 | 真首达 / 自身 |
| --- | ---: | ---: | ---: | ---: |
| $1/2$ | 87,322,607.75 | 87,317,693.25 | 1 | 1 |
| $1/4$ | 703,748,661 | 701,396,436.875 | 1 | 1 |

旧有限菜单以原证书内同阈值各分支的 $m+\mathrm{offset}$ 作精确有理区间比较。获选分支 $m=2$，分别用指数 $5/18$ 和 $2/7$，实数长度包围的上端均严格小于其余分支的下端。若最优实数长度 $F\in[L,U]$，取整增量必在 $[N-U,N-L]$。原菜单得 $[0.922289,0.922290]$ 和 $[0.365062,0.365063]$；全域旧连续用驻点区间下端与合法中点长度上端，得 $[0.995652,0.995683]$ 和 $[0.066905,0.067444]$。各显示端点均向外。C2 阶梯锚点在 $4,8$ 生效，实数保证本身是整数，取整增量为 0。相邻步的真实外向区间仍严格分离两个阈值。此处用同一单位盘、旧三锚点及同一完整均方定义，两种充分保证与真实首达的样本数口径一致。[旧菜单证书](../../inputs/round2/results/C_L3_L4/c1_certificate.json) · [旧独立整数核验](../../inputs/round2/results/checks/c1_independent_certificate_check.json)

C0 的小球交体积下界给 $\|S_\lambda\nu(w)\|^2\le A\lambda^a$。物理一次目标通过中心差分及余项得 $\|S_\lambda g_e\|^2\le J\lambda^{2a/3}$。负矩以统一的 $K_\gamma$ 累计，先出现 $(K_\gamma-2)_+(a_0-a_n)$，再丢去非正的 $-(K_\gamma-2)_+a_n$。谱 Hölder 与 $(1-u)^{-1/\gamma}\ge1+u/\gamma$ 给标量倒幂增长，再反解实数长度和分别向上取整。文中逐式定位了这五处，受控比较给菜单、旧锚点精度与新增真实锚点的分项差额。前四步各自贡献的独立数值份额仍无证书，稿件明确保留这一范围。注册表勘误仍绑定历史真实证书原字节。[C0 既有推导](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)

| 实际审查证据 | SHA-256 |
| --- | --- |
| [outputs/theory/C1_actual_error.md](../../outputs/theory/C1_actual_error.md) | 9c9b6a8945c02262a8168e1fc06c43bdd2374e5c450e13c40b0cc1f2d344931d |
| [outputs/theory/C1_continuous_envelope.md](../../outputs/theory/C1_continuous_envelope.md) | 3445fba62b7c823bcd731bf18fed3b539c307d02bc22783e71c0e80ccc421573 |
| [outputs/theory/C1_true_error_bounds.md](../../outputs/theory/C1_true_error_bounds.md) | cff0462c3625854da29c96f3100cfb42de12858798b1c6020af17b948e5cf7bd |
| [outputs/theory/C2_constants_finite_N.md](../../outputs/theory/C2_constants_finite_N.md) | 7fcabe752d5a506bc040c14934463344305d185ca70302f7220b8964a1fc9884 |
| [outputs/checks/C1_continuous_certificate.json](../../outputs/checks/C1_continuous_certificate.json) | 29b7370d01aa6377507eabfb3e4099a8f90c7e0c866824f9930a3f4b5a4b4b83 |
| [outputs/checks/C1_register_binding_correction.json](../../outputs/checks/C1_register_binding_correction.json) | 0fd9beb560e83809714de842a1e70bebbad94bdd82bfbee1761e5e257181b6a5 |
| [outputs/checks/C1_true_first_hit.json](../../outputs/checks/C1_true_first_hit.json) | 6973e2c6317f430f5b087593a05a7f0c7b11996e802a6df49ea0159e396eebdf |
| [outputs/checks/C1_true_first_hit.py](../../outputs/checks/C1_true_first_hit.py) | f74ff35b86f5ca9d38864b0519b8368c439949b34c3befb9e77f23c874ad39b6 |
| [outputs/checks/C1_true_first_hit_real_check.py](../../outputs/checks/C1_true_first_hit_real_check.py) | f7e337190a65aca2983071a391a150ac7c09159b15dd2058de4afb8ba03c2e75 |
| [outputs/checks/check_C1_continuous.py](../../outputs/checks/check_C1_continuous.py) | 5bee32eabcff535a1051786e9fec90c9e346235ca46b62bc9b6d3d3e4db79cc2 |
| [outputs/checks/check_C1_continuous_independent.py](../../outputs/checks/check_C1_continuous_independent.py) | e96dd16176a2307a2f6fed954e1f8fd216f3db427ec855f6b559b73ad776a48e |
| [outputs/checks/C2_finite_N_certificate.json](../../outputs/checks/C2_finite_N_certificate.json) | 9f2ead134ebe4d1d6bddf97b3b3abec84ce0ae4f409bbad6b0f58c9a048e31ac |
| [outputs/checks/C2_finite_N_certificate.py](../../outputs/checks/C2_finite_N_certificate.py) | e7f014a908d27312fbf144bb673c6736ad6df3377f9fccdf53e9454fbd7a400a |
| [outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md](../../outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | 32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb |
| [outputs/reviews/first_equation_audit_C1_X_4.json](../../outputs/reviews/first_equation_audit_C1_X_4.json) | b1ce2e0cf24e07bc56c7747b526ca14d519a76e7b401576c3d7d680b6cc96cae |
| [outputs/reviews/first_adversarial_audit_C1.X.4.json](../../outputs/reviews/first_adversarial_audit_C1.X.4.json) | 75b79a89bb8581ea7e8315df4a7ac80cfb2c9f6d5dcf62b22c90004e3c115248 |
| [outputs/theory/C1_efficiency_gap.md](../../outputs/theory/C1_efficiency_gap.md) | 99a289e33f6502cdfc561805b0187e26518045e97e13ba3d0dd2b14e782bd195 |
| [outputs/reviews/third_equation_audit_C1_X_4.md](../../outputs/reviews/third_equation_audit_C1_X_4.md) | f0bc0b5ac970ce658571efb6d1ef0e471f8b2334a8898da108a2dbf87f7fc4ec |
