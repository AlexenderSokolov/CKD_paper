# CKD 二阶动力系统阶段交接

本包封存 2026-12-11 这一轮的原始材料、证明、独立审阅和有限实验。先查 [停止回执](platform/STOP_RECEIPT.json) 与 [研究成果总表](results/RESEARCH_PROGRESS.md)，再按需查 [原研究背景](01_RESEARCH_BACKGROUND.md) 和 [来源指引](05_SOURCE_GUIDE.md)。04_START_PROMPT.txt 是历史启动说明。恢复研究须以用户新的指示为准。

## 本轮已证范围

| 方向 | 可引用的结论与边界 |
|---|---|
| D1 | [统一大根估计](results/D1/cobalt_large_root_v01/proof_v01.md)及[独立回执](results/D1/large_root_independent_review_v01.md)覆盖固定 $q=1/2$ 真实 source 的奇分支 $L\ge13, n\ge L3^L/2$，包括唯一实根、显式余项和整数间隙。[零点与容差定理](results/D1/director_zero_and_tolerance_endpoint_v01.md)及[独立回执](results/D1/zero_and_tolerance_endpoint_independent_review_v01.md)覆盖固定协议的全整数零点及所述首次／持续达标范围，包括小容差上端点。 |
| M1 | [共同预算窗口](results/M1/critical_window_v03.md)和[真实临界等号系统](results/M1/director_actual_critical_system_v01.md)已审。后一构造在固定系统、同一组已证预算常数与有利余量下给出真实 matched-row 联合尾。无有利余量的情形开放。 |
| S1 | 两相下界与秩一常数型指定初相结论已审，另有固定有限因子推广。适用范围见成果总表。更一般算术、闭包和相位边界须另证。 |
| Q1 | 指定阶的有限证书、同一最小源的距离率到 Haar 与真实半窗的条件归约、两扇区的显式分解及原 Gram 判据均按回执范围采用。全大预算正幂率和二阶逆谱端点开放。 |
| P1、A1、A2 | 已审范围、勘误和未决的真实参数域均列于成果总表。A1 的逐整数低谷下界仍留有精确指数；A2 的算术归约未判定端点正性。 |

研究协议保持真实无噪 AR(2)、实际指数核、物理读出、每前缀零初始化与严格过去的 $T-1$ 条标签。区分 source 和 matched row，以及首次达标和全尾达标。有限证书、数学推导及其独立审阅的适用域分别登记。Q1 几何密度的 $\psi$ 轴奇块采用[已核勘误](results/Q1/director_psi_odd_scope_review_v01.md)。

## 接续时的三个具体命题

1. 在 Q1 原四块的真实 $x=1$ 上，沿共同无界且相邻比有界的奇阶序列，构造带权总变差至多 $e^{An}$、实际 Gram 误差至多 $e^{-\delta n}$ 的四块试验矩，$\delta>0$。可用已审有限凸对偶式和约 $n/\log n$ 阶的跨阶判据。原第 31、63 阶连续缩放计划未运行。
2. 在 M1 的同一白化几何和真实传播接口中，构造满足 $d_2\sqrt J=b$ 而有利余量从 $k^{1/4}$ 降到有界的真实步长，判断过渡区物理残差。须在同一对象上处理中心、肩部和固定点补项。
3. 对 S1 秩一但非常数型的有限型无理转角，判断实际非零入口能否保持切向圆盘上的阶乘余项。先比较低阶源卷积的小除数损失与原物理回接所需预算。

## 复算与版本

- [运行索引](runs/INDEX.json)绑定平台终态、提交、原日志和 SHA-256。取消的记录保留终态标签。
- [本轮 Git 索引](git/INDEX.json)记录基线、三位成员的保存点、原运行和未启动草案。增量 bundle 以该基线为先决提交，已在只浅取该基线的独立裸仓库中复验恢复。
- [第 63 阶随档重放](results/Q1/quartz_n63_attenuation_freeze_v01/replay.py)是标准库有限证据校验，从同目录读取两份冻结日志。
- [未入正式稿的材料索引](pending_worktree/INDEX.json)区分成员暂存诊断与已审稿。已认领而未交回的逐式回执保持待审。
- 解压后可以用标准库执行 [验包脚本](verify_package.py)，把最终 ZIP 路径作为参数。它核对全部成员 SHA-256 和停止回执的结构。验证范围以具体回执和输出为准。
