# 材料与来源

[研究入口](../README.md) · [结论版本](../reference/versions-and-open-questions.md) · [完整路径表](source_manifest.csv)

## 当前成果

理论按七个科学问题维护，实验和实例各有一份整合稿。完整推导在对应阅读稿中展开；原始来源由下方模块索引连接。

| 主题 | 完整来源 |
|---|---|
| 目标与归一化 | [normalization-r01](modules/normalization-r01.md) · [normalization-r02](modules/normalization-r02.md) |
| 周期相容性与失配 | [periodic-compatibility-r04](modules/periodic-compatibility-r04.md) |
| 预测预算与共享几何 | [shared-geometry-r01](modules/shared-geometry-r01.md) · [prediction-budgets-r02](modules/prediction-budgets-r02.md) |
| Attention与深度 | [attention-realization-r02](modules/attention-realization-r02.md) · [proof-repairs-r03](modules/proof-repairs-r03.md) |
| 预测与算子恢复 | [operator-counterexample-r01](modules/operator-counterexample-r01.md) · [operator-depth-r04](modules/operator-depth-r04.md) · [rkhs-recovery-r04](modules/rkhs-recovery-r04.md) |
| 持续激励与独立复核 | [persistent-excitation-r04](modules/persistent-excitation-r04.md) · [persistent-excitation-r02](modules/persistent-excitation-r02.md) · [independent-reviews](modules/independent-reviews.md) |
| 实验与文献 | [experiments-r03](modules/experiments-r03.md) · [literature-r04](modules/literature-r04.md) |

## 四轮原包

原包各保存一份，展开文件按内容摘要去重。每条原始路径都能在逐轮索引中找到保存位置。

| 轮次 | 原包文件数 | 路径索引 | 原包 |
|---|---|---|---|
| round-01 | 62 | [逐文件索引](rounds/round-01.md) | [ZIP](../archive/packages/CKD_R01_RESULTS_v2.zip) |
| round-02 | 74 | [逐文件索引](rounds/round-02.md) | [ZIP](../archive/packages/CKD_R02_RESULTS.zip) |
| round-03 | 81 | [逐文件索引](rounds/round-03.md) | [ZIP](../archive/packages/CKD_R03_RESULTS_as_uploaded.zip) |
| round-04 | 84 | [逐文件索引](rounds/round-04.md) | [ZIP](../archive/packages/CKD_R04_RESULTS_v2_as_uploaded.zip) |

## 分支来源

| 分支 | 冻结提交 | 文件位置数 |
|---|---|---|
| `docs/ckd-four-round-synthesis-20261125` | [c5b9c86673](https://github.com/AlexenderSokolov/CKD_paper/tree/c5b9c866739e0f87698d0b5a185da3bef3f767db) | 19 |
| `docs/original-and-rounds-map-20261126` | [99719a8d68](https://github.com/AlexenderSokolov/CKD_paper/tree/99719a8d683071e61e94ffdeec8a39aa5cdae4c4) | 23 |
| `main` | [8d0414a544](https://github.com/AlexenderSokolov/CKD_paper/tree/8d0414a544d90751ce9dbe70d647232ca51b187c) | 17 |
| `maintenance/latex-preflight-20261125` | [5c9ffaa8da](https://github.com/AlexenderSokolov/CKD_paper/tree/5c9ffaa8da169185f08b91ed565c5866bd5534ff) | 16 |
| `research/round-01-proof-audit` | [92e3896ac2](https://github.com/AlexenderSokolov/CKD_paper/tree/92e3896ac2864c2d2520ff431ca3d1c7d691df0d) | 15 |
| `research/round-01-review-and-round-02` | [0c120098aa](https://github.com/AlexenderSokolov/CKD_paper/tree/0c120098aa57cda3a8ab680ff283400f4b6bf7d4) | 19 |
| `research/round-02-review-round-03` | [f9b50f6e5d](https://github.com/AlexenderSokolov/CKD_paper/tree/f9b50f6e5df907bf12464acc7280722304efcc3c) | 23 |
| `research/round-03-review-round-04` | [d658f57372](https://github.com/AlexenderSokolov/CKD_paper/tree/d658f573729898c1babee7391dcff9f5dd554cea) | 35 |
| `research/round-04-scientific-audit` | [ffa002bc84](https://github.com/AlexenderSokolov/CKD_paper/tree/ffa002bc843b2b69de609da060483c0996adb3a9) | 37 |

## 去重与版本

完全相同的文件只保存一份；来源清单将各轮、各分支及旧整理包的路径指向这一份原件。内容有修订的版本分别保存。当前阅读稿融合这些版本的成果，版本变化集中在结论版本页。

本目录还保存了润色前的 Notion 阅读稿，包含用户已作的拆段和标题修改。相关来源编号为 `notion-reading-v1`。

清单共 **926 条来源记录**，对应 **353 个独特来源文件**；其中 **573 条重复记录**共用原件。四轮原包内共 301 个文件，全量整理包的 403 个文件也全部有对应记录。

## 恢复一轮原始目录

从仓库根目录执行：

```bash
python research_materials/tools/restore_sources.py package-round-03 /tmp/ckd-round-03
```

这会按原包路径恢复该轮文件，保留脚本所需的相对目录。可用的轮次编号为 `package-round-01` 至 `package-round-04`；`full-theory-bundle` 可恢复之前的全量整理包。

完整性核对：

```bash
python research_materials/tools/verify_materials.py
```

清单同时记录 SHA-256、Git blob、字节数和来源路径，便于后续增加材料时继续检查。
