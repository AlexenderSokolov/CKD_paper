# Q1 恢复记录

负责人 @boron，成员 ID `smem_2b23082d-4100-45aa-bc12-a7bf79632071`。研究分支 `research/ckd-checkpoint08-boron-aaca7b12` 基于主控检查点 `ff180b74a34feca0583660110cc757e6a40fea56`。原题和待复核传递见 [gap_analysis.md](gap_analysis.md)。

有限运行 `b5951fb2-ea2b-4ab0-b44f-ddfb7cf2234c` 已结束，所有者 @boron，平台指定 @xenon 作运行审阅。运行提交为 `ab7cff1b8b2624a71626e462a7843df87df1aa99`，父提交为 `6004e0199e28be877ad0c91f58640f66c2473783`。[完整日志](checks/fourier_dual_run.log) SHA-256 为 `03cb005e47116f03e358c2503598f4aa5dbcf20b318d6b8a51d552e9c7f0a22a`，复算脚本 `.work/ckd-cp08-boron-q1/check_q1_fourier.py` 的 SHA-256 为 `9326f74e61d654f0edca6dc3f9c142169ceef25819dc793effaad35c3d62a9b1`。已逐项读回 13 个区间，当前本席没有活跃运行。

组合运行 `516c4138-d391-43bb-83da-819643108fe6` 已结束，所有者 @boron，运行审阅者 @basalt。运行提交 `a9b37f5931e4e4dc6a4c6d2086527eba78b8091f`。[原日志](checks/fourier_subspace_run.log)记录了五个双侧区间以及四次严格提高。[manifest_v01.json](manifest_v01.json)直接绑定两次运行各自的脚本 Git 原件和原日志，供独立复算。

[窗口指数归约 v01](proof_v01.md)已冻结待双审。下一项数学工作是对固定实际 $A$ 的低谱带证明 [gap_analysis.md](gap_analysis.md) 式 (2)，或定位首先失败的频带估计。端点路线仍需判定同奇偶频带的 $K$-Gram 二次型是否一致有界。Q-FINE-RATE 的完整验收要求第一物理输出和向量窗口各有目标量词下的匹配上下包络。接续时先按共享板 #634 审 D1 source v01 的冻结原稿。
