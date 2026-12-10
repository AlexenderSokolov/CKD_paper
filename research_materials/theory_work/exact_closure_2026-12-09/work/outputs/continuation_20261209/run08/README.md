# CKD 第八轮研究检查点

[中文总报告](../../../../../../../docs/CKD_Research_Progress_2026-12-10_Run08.md) · [第七轮](../run07/README.md) · [原题范围审计](integration/scope_audit.md) · [逐项余项](integration/remaining.json) · [记号更正](integration/erratum.md)

**53/62 个原题通过。** 八份子结果各有两名不同非作者 AI 审阅者的同版复核。证明按作者送审时的版本固定，接受范围及签核以[验收记录](integration/accepted_results.json)与所列审稿原文为准。原始时间和算术条件请按各稿 §1 使用。

| 证明 | 已审范围 | 逐式复核 | 对抗复核 |
|---|---|---|---|
| [tail](tail/finite_depth_v01.md) | source 同一前缀全尾深度的有界定位与对数修正 | [逐式](reviews/tail_equation.md) | [对抗](reviews/tail_adversarial.md) |
| [crossing](crossing/last_crossing_v01.md) | source 在 1/2 < β < 1 的全部指定初相上达到最高上极限 | [逐式](reviews/crossing_equation.md) | [对抗](reviews/crossing_adversarial.md) |
| [source](source/clustered_plateaus_v01.md) | 低幂次全初相正下界与分维数阈值 | [逐式](reviews/source_equation.md) | [对抗](reviews/source_adversarial.md) |
| [joint](joint/finite_drive_v01.md) | matched row 有序传播中段比较与两类几何的加强结果 | [逐式](reviews/joint_equation.md) | [对抗](reviews/joint_adversarial.md) |
| [frame](frame/complex_orbit_v01.md) | 满环面任意正定混合的复轨道延拓 | [逐式](reviews/frame_equation.md) | [对抗](reviews/frame_adversarial.md) |
| [resonant](resonant/ideal_localization_v01.md) | 保留频率关系和重数的一般度量近似 | [逐式](reviews/resonant_equation.md) | [对抗](reviews/resonant_adversarial.md) |
| [spectral](spectral/log_envelope_v01.md) | 固定立方系统对数窗口误差包络与逆谱矩发散 | [逐式](reviews/spectral_equation.md) | [对抗](reviews/spectral_adversarial.md) |
| [arithmetic](arithmetic/critical_primitive_v01.md) | σ = 2 的固定半径族最坏率与几何分类 | [逐式](reviews/arithmetic_equation.md) | [对抗](reviews/arithmetic_adversarial.md) |

## 本轮适用边界

同一前缀全尾深度、指定调度的单层误差、首次达标层数分开判断。全部 source 失败结果以真实输出非恒零为前提。matched row 的一般几何结论仍有算术充分条件。固定立方系统的谱下界沿子列取得。A 线的族最坏率允许逐 N 选择见证。剩余工作见上方范围审计。

## 独立复算

从接续包根目录执行。第一项应返回 2，表示原题尚有待办且完整性检查有效。余项预期为 0。

```bash
python3 -B tools/verify_handoff.py --phase resume
python3 -B work/outputs/continuation_20261209/integration/verify_checkpoint05.py
python3 -B work/outputs/continuation_20261209/integration/verify_checkpoint06.py
python3 -B work/outputs/continuation_20261209/run07/integration/verify_checkpoint07.py
python3 -B work/outputs/continuation_20261209/run08/integration/verify_checkpoint08.py
```

最后一条检查题目、清单、证明、依赖和复核记录的绑定关系，复算越过调度的组合式、两个周期系统的暂态、Hermite 多项式和旧谱稿的相关复管无零点证书。有限检查和哈希检查的用途限于复现与一致性。数学细节请查上表的证明与复核。
