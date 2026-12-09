# C1.X.4 第四轮对抗复审

**PASS。** 审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。作者为 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6 与 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab，审稿人未参与推导。冻结 C1.X.4 原合同 SHA-256 为 ccf6a02f0a8f4e08680a0cddccae38588e08dc0fb299ab2804f3ea73d61e130e。原注册表 SHA-256 为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，包校验 268 项通过。

新版的两阈值均用同一单位盘、物理读出、零初值单位增益和独立单行重启。$t=1/4$ 仍为均方阈值，等价于 RMS $1/2$。由同一真实二阶矩证书，$a_3>1/2>a_4$ 及 $a_7>1/4>a_8$。原菜单、原锚点旧连续、新锚点、真实首达的四层整数分别为 $(349290431,349270773,4,4)$ 与 $(5629989288,5611171495,8,8)$。用各行真实首整数作分母，所得四列倍数分别为 $(87322607.75,87317693.25,1,1)$ 与 $(703748661,701396436.875,1,1)$。连续变化只涉及旧合法指数，全域仍使用原三锚点。更紧第二步锚点的额外 3 步和 2 步另列。

用冻结菜单证书中 $m=2$ 和最优分支的 real_offset_interval，以首整数减去真实长度区间并交换端点。两项外向区间分别为 $[0.922289,0.922290]$ 与 $[0.365062,0.365063]$。旧连续用全域驻点盒的下端和合法点见证的上端，所得取整区间包含于新版 $[0.995652,0.995683]$ 与 $[0.066905,0.067444]$。新锚点在步 4 和 8 生效，实数与整数充分长度相同，取整增量为零。

逐项从冻结 C0 追踪，几何小球界经 $A\lambda^a$ 进入 $K_\gamma$，目标中心差分经 $J\lambda^{2a/3}$ 进入目标负矩，累计时舍去 $-(K_\gamma-2)_+a_n$，随后采用 Hölder 和倒幂线性化得到充分长度，最后向上取整。新版给出了原合同要求的五项作用和已认证差额。没有把总差距分派成未认证的各上游不等式数值贡献。此次回执覆盖完整四层比较。历史 NEEDS_REVISION 回执对应早先字节，继续保留。[旧版对抗回执](third_adversarial_audit_C1.X.4.md) · [冻结菜单证书](../../inputs/round2/results/C_L3_L4/c1_certificate.json)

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
| [outputs/theory/C1_efficiency_gap.md](../theory/C1_efficiency_gap.md) | 99a289e33f6502cdfc561805b0187e26518045e97e13ba3d0dd2b14e782bd195 |
