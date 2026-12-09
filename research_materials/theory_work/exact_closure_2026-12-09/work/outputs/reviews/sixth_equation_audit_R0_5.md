# R0.5 本机运行基线与自动检查复审

**PASS。** 预启动、启动、首次信号检查与后续周期检查分别有实际证据。审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。作者为 Director `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`，本人未参与证据整理或主组配置。原问题 R0.5 SHA-256 `599a89ef2d9d92119aac3d56346708a438290e2efb5bfaba975bd1de0c5f8a45`。当前工作树 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，实测注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`，包清单 SHA-256 `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d`，268 个冻结项通过。[冻结任务卡](../../tasks/00_REPAIRS_AND_BASELINE.md) · [注册表](../../plan/04_QUESTION_REGISTER.json)

| 稳定证据 | SHA-256 |
| --- | --- |
| [outputs/baseline/RUNTIME_BASELINE.md](../../outputs/baseline/RUNTIME_BASELINE.md) | 16a88cf85a668f5326726c8228915ae697ae6af4d35f29407d50c1cd9d238a56 |
| [outputs/baseline/INITIAL_RUNTIME_CONFIGURATION.json](../../outputs/baseline/INITIAL_RUNTIME_CONFIGURATION.json) | f3997a349319cf4d1aaea236819d369d8f1fce14964f93704c0be976c0c1fd76 |
| [outputs/baseline/INITIAL_RUNTIME_CONFIGURATION_CORRECTION.json](../../outputs/baseline/INITIAL_RUNTIME_CONFIGURATION_CORRECTION.json) | 9f3e29eff9c19d102275d07306b8472deec6fe9df972e3aaff1eb8cec164f0a6 |
| [outputs/baseline/STARTED_RUNTIME_CONFIGURATION.json](../../outputs/baseline/STARTED_RUNTIME_CONFIGURATION.json) | bfae3592022fc600b650b1d4e135af3dc2db7a3df135bbe36e2d56135ed23876 |
| [outputs/baseline/FIRST_DIRECTOR_CHECKIN.json](../../outputs/baseline/FIRST_DIRECTOR_CHECKIN.json) | 80f630cf15f741bdf11b1d6c3a778308307bf85910888be59c6f0542bd65fab0 |

## 项目、初始快照和实际启动

本机安装版本实读为 0.2.32。项目 ID `87fcd4f6-1200-4f7d-bfed-c6e59eae9c5f` 的项目名为 CKD_paper，基线分支是 `research/ckd-noiseless-prep-20261206`。未设置项目专用计算覆盖，解析生效目标为 `local`，本机计算自定义指令内容为空。已启动组对该目标登记为 `local_job`，两个登记并发位，三席均为 Codex GPT-6.2 Sol（high）。原生运行库只读查询的组 ID 为 `swarm_e18c4e43-23d8-483a-ade5-2e7885e31680`，companion 会话与启动快照相同，开始时刻为 2026-12-08 04:59:42.432 UTC。启动记录的 `ends_at` 为空，实际配置键中不存在用户总时间、模型费、计算费上限，自动登记作业和自动分配 run 审阅均启用。供应商会话与平台自身约束仍适用。

预启动记录中的注册表值为漏写 `ac` 的 62 位摘要。独立勘误件所列原始值及快照 SHA 均与预启动字节相同，权威替换值与实际冻结注册表一致。启动记录尚无自动检查时刻，默认间隔是 60 分钟，它与首次实际记录所用的提前信号触发含义不同。

## 两次自动检查与活动状态

在本机运行库以只读 URI 和只查询连接读取限定组行及 companion 的两条定向检查记录。首次组行 `last_checkin_at` 为 05:39:12.027 UTC，实际检查回合于 05:39:12.062 UTC 创建（消息 `msg_d847b63e-8949-4fa9-a080-7e3680003a38`）。消息明确由结构化信号或跟进触发，列出信号编号 193、208、209、210、212、214，启动后 39 分钟，触发时 62 帖、10 项完成、0 项排队、0/2 运行，均与历史首次回执吻合。首次回执的下一待检查时刻 05:46:22.713 UTC 属该时点读回。

第二条原生入口明确是周期检查，实际回合于 05:59:13.891 UTC 创建（消息 `msg_d9179f1c-3e8a-456a-bc5d-e86e9f35a99d`），列出 99 帖、18 项完成、0 项排队、0/2 运行。当前组行读回的 `last_checkin_at` 为 05:59:13.854 UTC，`checkin_paused=0`，下一待检查为 06:04:30.927 UTC。此最新字段指向第二次，首次由历史回执和独立回合保全。当前回合在 06:06 UTC 仍为运行状态。同期另一次原生看板成员读回为 3 名成员 working、0/2 在跑、0 排队及 19 完成，属变动状态。旧启动记录、首次运行和本次运行分别使用各自的观测时刻。

实际读过的续跑文件 `outputs/RUN_STATE.json` 在 06:04:06.493 UTC 报 `SWARM_RUNNING_MONITOR_VERIFIED`、整体 `INCOMPLETE`、最新检查时刻 05:59:13.854 UTC、18 项完成及正确的首次回执哈希。其嵌套初始化标记 `first_checkin_actual_readback_pending=true` 仍保留较早的待确认值，不能作为当前读回。该字段差异不影响原生两次已触发记录。此活动文件只用于当时一致性比对，不列入稳定证据表。

## 上一轮停止范围

冻结旧停止回执列出上一轮备用审稿会话 `chat_4fe37f46-d7a4-407a-a048-e3aee9b032cd`。该会话的实际状态为 idle，最后的完成回合 `msg_2b321ff8` 是 C0/C1 四处订正复核。上一轮 Director `chat_32d55d4a-0afa-4af5-afd3-c6061bc803c7` 当前 idle、末回合 interrupted，对应旧组的数据库状态为 stopped。其 ID 不在当前组的三席及 companion 名单。旧终态与本启动的处置边界证据一致，无须对历史会话实施当前组的停止操作。[旧停止回执](../../inputs/round2/results/checks/swarm_stop_receipt.json) · [旧运行日志](../../inputs/round2/results/RUN_LOG.md)
