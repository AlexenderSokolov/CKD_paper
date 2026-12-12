# 可见参照与末次物理证书

日期：2026-12-12。继续同一有限时域过程噪声、原 source 与共享指数核问题。

先读 [完整进度与统一结论](06_INTEGRATION.md)，再按需要阅读以下文件。

| 文件 | 内容 |
| --- | --- |
| [01_CAUSAL_REPRESENTATION.md](01_CAUSAL_REPRESENTATION.md) | 过去窗口参照、末段独立性、核平移、精确低维表示障碍 |
| [02_VISIBLE_FAMILY_ANCHOR.md](02_VISIBLE_FAMILY_ANCHOR.md) | 可见拟合参照、单一事件转移、显式二次代价与证明用覆盖细化 |
| [03_PHYSICAL_CONFIDENCE.md](03_PHYSICAL_CONFIDENCE.md) | 原 CKD 输出的可见物理误差区间 |
| [04_VALIDATION_PROTOCOL.md](04_VALIDATION_PROTOCOL.md) | 运行前固定方法和信息边界 |
| [05_RESULTS.md](05_RESULTS.md) | 原面板全部结果、两张图、正/负发现与复现命令 |
| [CLAIMS.csv](CLAIMS.csv) | 命题、适用条件、数值状态和开放问题 |
| [reviews/independent_review.md](reviews/independent_review.md) | 非作者独立复核范围 |
| [reviews/review_manifest.json](reviews/review_manifest.json) | 最终受审科学版本哈希 |

原始诊断含 384 条已封存轨迹、1,152 个前缀及 2,304 个候选/窗口参照，未新增随机样本、训练或参数扫描。窗口和直接物理区间在部分设置下收紧；拟合参照的基本转移式未收紧。多个随机方法分别按各自固定 H、95% 事件报告，不免费取最小值。

数学为精确实数证明；代码是 float64 公式求值。当前数值独立复算与正式接收状态以审阅及匹配哈希为准。旧批次原字节保持；本目录新增研究不替换原 CKD 预测器。
