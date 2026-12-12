# CKD 过程噪声续研：联合风险界

**状态：J0–J5 已完成。数学、后处理实现、数值口径及图示通过非作者 SCOPED PASS。** 原 P0–P6 成果和证明保持原字节；本目录提供更紧的有限时域期望风险保证。

## 阅读顺序

| 文件 | 内容 |
| --- | --- |
| 04_INTEGRATION.md | 独立可读的进度、定义、主结果与接续边界 |
| 01_EXPONENTIAL_POTENTIAL.md | 联合势函数、矩阵闭式、标量界与完整证明 |
| 02_GEOMETRY_SPECIALIZATION.md | 二步共享几何、合法 MGF 代理、四点噪声及基线 |
| 03_RESULTS.md | 冻结参数对照、图 3、严格族统一比较 |
| reviews/J1_J2_independent_review.md | 非作者逐项审阅及最终 9 文件哈希 |
| CLAIMS.csv、LEDGER.md | 命题状态和实际执行记录 |

当前 Notion 入口：

- [当前研究进度](https://app.notion.com/p/434b41f6f15281c8897cea6703ae3d5f)
- [新结果、图 3 与解析保证](https://app.notion.com/p/434b41f6f1528162a67ff72e489cb8e9)
- [联合风险完整证明](https://app.notion.com/p/434b41f6f15281a291afeb10267eccdc)
- [共享几何完整证明](https://app.notion.com/p/434b41f6f1528119b3a5cbc794b612ad)
- [上一轮两张图与完整复现包](https://app.notion.com/p/434b41f6f1528188af8be5d2ad5bdda7)

## 复算

在本目录运行，已保存的结果不被覆盖：

```bash
python -m unittest discover -s tests -v
python scripts/joint_bounds.py --dps 80 --output results/recheck_80.csv
python scripts/joint_bounds.py --dps 120 --output results/recheck_120.csv
python scripts/make_bound_figure.py
```

本轮实际环境：Python 3.12.16、mpmath 1.3.0、NumPy 2.3.5、Matplotlib 3.10.8。数值脚本先核对上一级冻结配置和统计摘要哈希，只进行确定后处理；没有新轨迹、训练或参数挑选。图脚本读取已审查 `bounds_120.csv`，不读取重新采样的结果。

核验覆盖 9 个原有 H/b 设置。80/120 位求值在写出的 45 有效位上完全一致；它们是高精度评估，不是向外舍入的区间证书。关键严格比较另有完整解析有理证明。

## 范围与后续

主模型为单条自然受扰二阶轨迹、原共享几何、指数核和 source 单位增益。新结果控制平均预测风险；完整算子恢复和末槽速率保留各自的条件。下一批优先研究目标相关的末槽投影传播。普通 Transformer 追加训练、核替换和特殊周期专题保持停止状态。

源研究分支：`research/finite-noise-physical-risk-20261212`。该研究分支只在本地完成记录；用户指定的 CKD Notion 已同步成果。原库公开状态下未发布未发表研究内容。
