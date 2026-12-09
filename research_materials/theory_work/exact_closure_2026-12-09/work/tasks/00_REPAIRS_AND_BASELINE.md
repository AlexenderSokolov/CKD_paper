# R0｜本轮起始修订与可信基线

## 必做修订表

| ID | 问题 | 动作和决定性验证 | 交付 |
| --- | --- | --- | --- |
| R0.1 | 加权最大范数误标成谱范数 | 改用变换后绝对行和最大值。T=2、a=A21>0 时两范数分别 (1+√2)a 与 √3a，回归检查必须分开。大 T 幂迭代不再称求最大奇异值或真 star 范数 | outputs/baseline/PROPAGATION_NORM_ERRATUM.md 与修正脚本 |
| R0.2 | 黄金比 κ=1/√5 不满足所有 j | 记录 j=1 严格反例；改成有完整二次代数范数证明的 κ=1/3,σ≥1 或另一个经证明常数 | outputs/baseline/SMALL_DIVISOR_ERRATUM.md |
| R0.3 | L1 平方可和/绝对可和与相对量词 | 残差序列平方可和；相对极限沿全部非零标签指标。补旧 §1、§9 索引和目标相关投影强收敛的极限算子 | outputs/baseline/L1_CANONICAL_ERRATUM.md |
| R0.4 | 审稿与状态文本不同步 | 生成干净正确论据表；保留原错误回执作历史。正文入口链接最终受审版本；历史 checked/pending 整合状态逐项解释 | outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md |
| R0.5 | 新轮不能沿用旧预算/停线规则 | 实际读取无限用户预算配置、活动清单、输入哈希；旧备用会话如仍存在，核实它是否属于本轮可处置范围并记录处理 | outputs/baseline/RUNTIME_BASELINE.md、不可变初始配置快照及 outputs/RUN_STATE.json |

## 步骤

- [ ] 读取 inputs/audit_round2/A_review.md、B_review.md、C_review.md 和上轮六份正文。
- [ ] 在 outputs/baseline/ 新建修正版，不改 inputs/。
- [ ] 为 R0.1、R0.2 建立最小精确反例与正确公式检查；不跑昂贵大矩阵来证明已由二槽决定的错误。
- [ ] 核查 R0.3 的两个摘要位置以及正确极限量词。
- [ ] 核查 C0/C1 跨模型回执的全部 Director 订正；正确公式写入干净表。
- [ ] 逐一绑定新稿、来源和独立审稿哈希；修订过的辅助文件不再沿用旧审稿状态。
- [ ] 更新下游可调用接口清单，已证数学基线继续使用，未证强化仍是候选。

本任务没有必要重新计算全部旧实验。针对改变的对象做决定性核验，避免用重复运行替代修订。

