# 有限时域过程噪声：当前研究入口

日期：2026-12-12。研究对象固定为自然连续二阶轨迹、共享度量 G、实际指数核、指定物理目标和原 source 更新。每个 H 次预测只使用严格过去的 H−1 个标签。主合同为有界鞅差过程创新。

## 已完成成果

| 批次 | 主要结果 | 完整入口 |
| --- | --- | --- |
| P0–P6 | 状态/核尺度、含噪 source 精确能量、物理风险、有限层与计算精度接口、冻结核验 | [首轮整合](06_INTEGRATION.md) |
| continuation_01 | 联合指数势与事前期望风险、二阶两步注入几何、整族参数保证、旧数据后处理 | [联合风险整合](continuation_01/04_INTEGRATION.md) |
| continuation_02 | 末次标签权重、反向投影能量、可见物理/几何证书、平均与末次风险的族内反例、原数据核验 | [末次预测整合](continuation_02/04_INTEGRATION.md) |
| continuation_03 | 可见概率证书、固定 H 二次依赖修正、非零均值例子、原面板正/负诊断与独立复核 | [最新进度与完整证明入口](continuation_03/05_INTEGRATION.md) |

P0–P6 与 continuation_01–03 的相应证明、固定数据核验及独立审阅已经完成。原始文件字节保持不变。图表、代码、配置、冻结数据、失败记录和文件哈希保留在各批次目录。

固定四点创新示例 d=2、τ=1/2、H=128、b=1/20、初始 G 能量为 1 时，对所有 Q∈O(2) 已有解析保证 E A_128 < 0.16 < 1/3 ≤ 零预测期望风险。该结论针对前缀平均干净平方预测误差，具体条件与证明见 continuation_01。

## 当前接续问题

依赖权重下的概率接口已经完成，见 [最新非作者复核](continuation_03/reviews/independent_review.md)。当前下一步是从原共享族和 source 因果结构给出有用的可预见权重表示条件，量化表示残差与置信复杂度。原可见五维特征此次基本未缩紧；给定同系统无噪参照时部分界改善，附加信息合同已单列。原系统、核、目标、算法与有限时域范围保持。

## 阅读与复现

1. [研究范围与统一对象](00_SCOPE.md)。
2. [首轮完整整合](06_INTEGRATION.md)、[命题台账](CLAIMS.csv)。
3. [联合风险完整整合](continuation_01/04_INTEGRATION.md)、[独立复核](continuation_01/reviews/J1_J2_independent_review.md)。
4. [固定核验与复现说明](05_VALIDATION_RESULTS.md)、[联合风险数值说明](continuation_01/03_RESULTS.md)。
5. [末次预测完整批次](continuation_02/README.md)及[结果与本轮图表](continuation_02/03_RESULTS.md)。
6. [状态依赖概率完整批次](continuation_03/README.md)、[固定数据诊断与图表](continuation_03/04_RESULTS.md)、[当前 Notion 进度](https://app.notion.com/p/434b41f6f1528184a19dca2ecda2f58c)。
7. [Notion 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f)。

符号、证明状态、可见信息和数值口径均以具体命题的条件为准。自然轨迹的预测、可见恢复、完整恢复与计算层数分别计量。
