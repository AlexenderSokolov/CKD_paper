# CKD 论文协作工作流（未投稿 / 私有）

## 权责与唯一可信版本

- `main` 只保存经审阅认可的论文与可复现资料，任何代理不得直接向 main 推送。
- 每轮工作使用 `research/round-NN-主题` 分支；此轮为 `research/round-01-proof-audit`。
- 数学结论状态：`proposed`（候选）→ `checked`（独立验算）→ `coauthor-approved`（数学合作者确认）→ `paper-integrated`（合入正文）。
- 实验结论要区分 `analytical_identity`、`numerically_verified`、`reproduced_from_source` 与 `model_experiment`。
- 保留原稿，报告中只允许通过精确路径、公式编号、输入数据、代码、日志引用结论。任何失败或未证明结论必须明示。

## 每轮步骤

1. 经理明确研究问题、限制、验收标准、交付路径。
2. 本地代理从指定 commit/branch 读取输入，仅在自己的任务目录编辑；不得直接改 `sections/*.tex`。
3. 代理提交完整推导、失败尝试、反例搜索、代码和测试日志；提议可放入正文的文本，但不自行宣布证明成立。
4. 第二审查者不看原作者的推理过程，从陈述独立重新核验；保留有争议点。
5. ChatGPT 审查 claim-evidence 和论文叙事，形成 Draft PR，等待数学合作者批准关键定理后合并。
6. 每轮结束更新 `docs/RESEARCH_LEDGER.md`，注明状态、结果、commit 和下一轮目标。

## 隐私约束

- 仓库必须保持 private。不要把未投稿论文、源文件、实验数据复制到原有公开实验仓库。
- 使用外部大模型 API 前，由用户检查其数据存储/训练政策，并决定哪些文件可以发送。
- 代理不可发布预印本、提交会议或创建公开仓库；不得修改分支保护、删除原数据或覆盖基线。
- 任何人名、机构信息和 PDF 元数据在匿名投稿前单独核查。

## 目录约定

- `paper/`: LaTeX 论文原稿与最终采纳的修改（先保留原稿快照）
- `research/round-01/`: 本轮候选推导和证明审计
- `experiments/`: 以后加入可复现脚本、配置与数据
- `agent_tasks/`: 每轮任务说明
- `docs/RESEARCH_LEDGER.md`: 单一研究状态表

## 交接标准

每项任务必须包含：(a) 精确命题与假设，(b) 来源/符号对照，(c) 全部证明步骤，(d) 独立数值或符号检查，(e) 失败或边界例子，(f) 论文潜在位置，(g) remaining questions。不得用“显然”“易知”跳过核心步骤。
