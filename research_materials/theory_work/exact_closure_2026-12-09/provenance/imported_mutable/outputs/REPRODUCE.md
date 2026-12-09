# 复算入口

在 CKD_EXACT_CLOSURE_2026-12-07 包根使用 Python 3.10 或以上版本。当前检查均只用标准库。

阶段归档的第一步是 `python -B outputs/closeout/verify_handoff.py`，逐文件核对[结果清单](RESULT_MANIFEST.json)及包内路径；其后执行 `python -B scripts/verify_package.py` 和 `python -B scripts/check_completion.py`。阶段账本刻意保留 11 个开放项，完成门应报告 51 条结构验收通过、无错误、退出码 2。历史运行的精确命令、提交版脚本和日志见[运行复现](closeout/RUN_REPRODUCTION.md)；校验包本身不需要重跑这些运行。

| 命令 | 当前可核对的证据 |
| --- | --- |
| python -B scripts/verify_package.py | 冻结清单 268 项通过。 |
| python -B scripts/test_completion_gate.py | 26 个完成门槛合成样例与 4 个包样例通过。在本机沙箱无法创建标准库临时目录时，运行环境需能访问测试自己的临时目录。 |
| python -B outputs/checks/r0_exact_diagnostics.py | 真实二槽的两种范数、黄金比第一个整数的严格反例和替代常数的决定性有理比较。 |
| python -B outputs/checks/C1_true_first_hit.py --check | 重建单位盘角频二阶矩证书，核实 $a_3,a_4,a_7,a_8$ 的外向区间。 |
| python -B outputs/checks/C1_true_first_hit_real_check.py | 用真实物理行的实坐标递推复算全部 9 个有限迹区间及相邻步。 |
| python -B outputs/checks/C4_certificates.py | 重新算交替球壳正缺口的有理上界和全尾常数，核查相图及对应正文哈希。 |
| python -B scripts/check_completion.py --ledger outputs/CLOSURE_LEDGER.json | 查冻结问题、证据和两种审查的绑定。尚有开放项时，输出结构合法且退出 2。 |

实验运行版本见 [运行与源码](closeout/RUN_REPRODUCTION.md)，停止状态见 [停止回执](STOP_RECEIPTS.json)。源码和实验体不随单次诊断修正换成其他系统。当前逐题状态与实际审查证据以 [账本](CLOSURE_LEDGER.json) 为准。

## 连续包络与新锚点

- `python -B outputs/checks/check_C1_continuous.py --check` 及 `python -B outputs/checks/check_C1_continuous_independent.py` 核冻结锚点的连续首充分整数和改用更精确二步锚点的两档认证。
- `python -B outputs/checks/C2_finite_N_certificate.py` 核完整旧连续域与新锚点包络的严格实数比较。
- `python -B outputs/checks/C3_finite_N_certificate.py` 复算两个合法白化分布的有理外向常数与充分整数。该证书已通过两名非作者审查，整数对应所列保守包络。
- 第九滞后档用 `python -B outputs/checks/A3_k9_transition_certificate.py`。独立复算采用原脚本分段入口，避免整段命令超时；命令、段序与输出见 [完整分段复算](reviews/A3_k9_segmented_recompute.md)。
