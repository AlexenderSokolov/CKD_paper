# CKD Round 04 — 离线理论签字包 / Novelty Gate

**日期**：2026-11-25 · **保密**：未投稿论文，拟投 ICML 2027。  
**身份**：DeepSeek 数学执行 Agent；ChatGPT 管理 GitHub、实验和论文整合，数学合作者审定关键定理。

## 使用方法
1. 在本目录运行 `python verify_inputs.py`；必须全部 PASS，否则停止并报告文件缺失。
2. 阅读 `context/ROUND_03_MANAGER_AUDIT.md` 和 `tasks/ROUND_04_FULL_SPEC.md`。
3. 阅读 `inputs/author_source_unchanged.zip` 内原始 LaTeX 与 Round 03 的报告/证明。Round 01/02 ZIP 供溯源和对照。
4. 将 `START_PROMPT.txt` 完整交给 Agent，优先完成 **T1（数学独立签字审查）和 T2（novelty 决策）**。
5. 写入 `results/`：`ROUND_04_REPORT.md`、`CLAIM_DECISION.csv`、命题/证明/脚本/日志和严格的未解决清单。然后运行 `python pack_results.py` 生成 `CKD_R04_RESULTS.zip`，交用户上传 ChatGPT。

**禁止**：访问或修改 GitHub/Notion、公开论文、发布论文或 source，直接改 `inputs/`，以脚本 PASS 代替全称证明，向公共搜索服务粘贴私有未公开段落。公共文献查询只能使用通用技术术语和公开题录。

## 来源说明
本次上传的 Round 03 包外层 SHA-256 为 `5c472f07dcf5de1f0247435829f90301c9d6b61f0373d1a24f85fbb243ad508e`。自评中的 `661d...` 指另一个内部再打包版本；**不要以该值核验本次输入**。本次上传包内部 75 文件 manifest 完整，另有外层重复报告。

此轮不是继续堆砌命题。只有 proof + novelty 明确的材料才可能写入 ICML 主文。