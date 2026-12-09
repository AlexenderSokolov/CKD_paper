# R0.5 本机运行能力与读回

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。[本机初始配置快照](INITIAL_RUNTIME_CONFIGURATION.json) 固化主运行未启动阶段的一次读回，后续活动见 [运行状态](../RUN_STATE.json)。

安装版本为 0.2.32。真实项目计算目标为本机 local，构建配置无自定义覆盖。卡片把本机目标解析为 local_job，登记作业并发 2，时间、模型费、计算费均显示无上限。自动登记 run 和自动 run 审阅已开启，数学审阅按两个实际非作者另派。主 Swarm 的运行预算、下一次 Director 检查和实际 roster 要在应用界面 Start swarm 后另行读回。源代码表明启动时从实际配置计算 ends_at，且原生 Director 按持久化 check-in 安排唤醒。官方实现入口见 [Research Swarms](https://github.com/alphaXiv/OpenResearch/pull/1286) 与 [本机版本的协调器源码](https://github.com/alphaXiv/OpenResearch/blob/v0.2.32/src/local/swarm.rs)。

前期三条短任务使用应用自己的独立工作树委派和完成事件订阅。A、C 已落盘作者初稿。B 的 DeepSeek 服务返回 503，无对应研究稿，已把同一子题接续给 6.2-sol。GLM 候选在配置回读中解析成其他模型，最终卡片使用已实跑的三席 6.2-sol。传入用户无预算上限与模型供应商的实际会话配额并行记录，平台应用边界按运行时证据更新。

上一轮主 Swarm 经实时读回为 stopped，三成员空闲，各零登记作业。另一个历史备用审稿会话在旧包仅有结束通知，当时缺独立终态回执。本轮目前没有对该旧活动执行停止。旧流程证据见 [旧运行日志](../../inputs/round2/results/RUN_LOG.md) 与 [旧停止回执](../../inputs/round2/results/checks/swarm_stop_receipt.json)。

## 实际启动读回

实际组用三席 GPT-6.2 Sol（Codex）、本机 local_job 和两个登记计算槽。启动记录的 companion_session_id 与当前会话一致。协调器开启，默认检查间隔为 60 分钟，结构化看板信号可提前唤醒。实跑记录的 ends_at 为空，实际配置无用户总时间、模型费或计算费上限字段。平台模型上下文长度、供应商配额及会话控制仍适用。[实际启动回执](STARTED_RUNTIME_CONFIGURATION.json)

## 首次自动检查

本会话实收结构化自动检查，触发消息报告启动后 39 分钟。只读活动记录从启动后的 last_checkin_at 为空变为 2026-12-08T05:39:12.027000+00:00，协调器未暂停，读回时下一检查时间为 2026-12-08T05:46:22.713000+00:00。触发时看板有 62 帖、已完成 10 项本机作业。此回合同时读取了新增看板、三个成员工作状态和独立委派会话。较晚一次读回显示 13 项完成、两个计算槽均空闲、三名成员仍在研究。[首轮自动检查回执](FIRST_DIRECTOR_CHECKIN.json)

旧包中的 C0/C1 备用审稿指派对应上一轮候选会话 chat_4fe37f46-d7a4-407a-a048-e3aee9b032cd，现已读回 idle，最后一轮是四处订正复核。其 ID 属旧组，当前注册和停止范围限本启动活动。运行中的变动状态由 [续跑账本](../RUN_STATE.json) 保存。
