# CKD 论文研究协作规范（未投稿、私有）

## 分工与权限

- **研究负责人（用户）**：确定方向、审查建议、将离线任务包交给本地 Agent、取回结果。
- **ChatGPT（研究经理/复核者）**：管理私有 GitHub、发布离线包、复核证明和数值结果、维护论文、准备待合作者确认的 PR。
- **DeepSeek 本地 Agent（执行者）**：只接收完整离线 ZIP；**无须、也不应访问 GitHub/Notion**。写入 `results/`，打包返回用户，不改本轮原稿。
- **数学合作者**：审定主要理论结果及其在论文中的表述。

## 研究状态与合入门槛

`proposed → checked → coauthor-approved → paper-integrated`

- `proposed`：来自 Agent 的候选命题/证明，不能以此作为论文已证明结论。
- `checked`：由 ChatGPT 独立重算及检查条件，但仍可能需要合作者判断学术新颖性。
- `coauthor-approved`：数学合作者认可定理形式、假设及证明。
- `paper-integrated`：通过单独 PR 或可逆提交进入稿件。
- 负结果与 blocked 状态同等重要，保留完整反例和失败尝试。

## 每轮操作（无 GitHub Agent 权限）

1. ChatGPT 形成任务说明：研究对象、优先级、必要材料、精确公式、交付路径、测试与审查标准。
2. ChatGPT 制作离线 ZIP，包含原稿来源快照、相关旧证据、哈希核验脚本和结果打包脚本。用户下载并交给 DeepSeek。
3. Agent 在本地 `results/` 写出 proof、独立验证代码、日志、论文候选片段；运行 `verify_inputs.py` 与 `pack_results.py`。
4. 用户将结果 ZIP 上传 ChatGPT。ChatGPT 做原稿术语检查、证明独立复核与证据验收，避免拿旧 Product CKD 当作新稿的 source-normalized 结果。
5. ChatGPT 将**审查过的研究材料**提交到 `research/round-NN/`，必要时将可采纳文本以 PR 方式送入论文。数学合作者确认重大数学 claim 后合入 main。
6. 更新 `docs/RESEARCH_LEDGER.md` 和下一轮离线任务包。

## 原稿与复现纪律

- `main` 保留经审阅的版本。原始 10 文件以独立导入提交及 `paper/SOURCE_IMPORT_MANIFEST.json` 追溯。
- 编译修复、图表/实验更新、定理新增各有单独的可审阅提交，严禁直接覆盖原始源或 CSV。
- 检查输出应包括精确命题、全部假设、完整证明、符号或数值检验、复现命令、未解决问题、建议论文位置。
- 禁止虚构训练效果、隐藏失败结果、伪造引用；失败任务应报告失败原因与最小反例。

## 保密和匿名

仓库必须保持 private。不要向公开实验仓库复制源码或未发表结果。使用外部 DeepSeek 服务前，用户应检查其数据保留与训练政策。匿名投稿前重新检查作者信息和 PDF 元数据。
