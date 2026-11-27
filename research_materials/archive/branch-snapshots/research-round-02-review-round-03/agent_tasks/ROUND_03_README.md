# CKD Round 03 — DeepSeek 离线理论审计与最小证据闭环

**目标**：对 Round 02 结果进行科学验收，集中修复已发现的错误，而不是追求更多命题数量。论文未投稿；任何源材料请勿对外公开。

## 此包内容

- `tasks/ROUND_03_FULL_SPEC.md`：本轮唯一规范任务说明（优先级 A/B/C 为 P0，D/E 为 P1）。
- `context/INDEPENDENT_AUDIT.md`：ChatGPT 本轮独立分析与五项具体证伪/修补意见。
- `checks/independent_counterchecks.py/.json`：可独立复算的四组反例/诊断（不是证明的替代品）。
- `sources/CKD_R02_RESULTS.zip`：上一轮完整研究结果（候选英文论文、60 条 claim 台账、验证脚本）。
- `sources/CKD_R01_RESULTS_v2.zip`：第一轮原始 B 任务证明等。
- `sources/CKD_Round01_Input_v2.zip`：原始论文 LaTeX、CSV、旧 Fig.12 证据和任务材料。
- `context/PRIOR_WORK_ANCHORS.md`：已有文献的公开链接（核对新颖性用；不能据此断言未发表论文内容）。
- `verify_inputs.py` + `input_manifest.sha256.json`：独立输入 SHA-256 校验。
- `pack_results.py`：检查核心产物并打包结果为 `CKD_R03_RESULTS.zip`。

## 本地操作

1. 解压 ZIP，进入含本文件的 `CKD_R03_Offline_Handoff/` 目录。
2. 运行 `python verify_inputs.py`，确认全部固定输入文件的 SHA-256 匹配。
3. 将 `START_PROMPT.txt` 内容交给本地 DeepSeek Agent。Agent 依次完成 A、B、C，再处理 D、E。
4. 全部新增文件写入 `results/`，不得覆盖 `sources/` 中任何旧证明。
5. 完成后在根目录运行 `python pack_results.py`，得到 `CKD_R03_RESULTS.zip` 和 `.sha256`；只需把 ZIP 回传 ChatGPT。

**Agent 不需要 GitHub/Notion 权限。** ChatGPT 将负责把审查通过的材料存入私有仓库、处理 LaTeX 及协调数学合作者审核。

## 科研与隐私规范

- 结果要区分全称证明、有限验证、反例和未解决问题；不能因为上一轮脚本全绿而直接宣称可靠或新颖。
- 保持“9/7 raw linear AR(2)”与“0.487... source-normalized AR(2)”为两个不同对象。
- 只允许从公开文献的官方来源查先行工作，不能将未发表稿件、旧实验、内部证明上传到其他公开服务或公共仓库。
- 如果 DeepSeek 使用远程 API，用户需确认数据留存与训练设置，离线包本身不保证远端隐私。