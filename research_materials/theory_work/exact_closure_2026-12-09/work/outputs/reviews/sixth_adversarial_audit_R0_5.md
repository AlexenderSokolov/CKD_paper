# R0.5 独立对抗复核：初始快照与自动检查实读

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| R0.5 | 599a89ef2d9d92119aac3d56346708a438290e2efb5bfaba975bd1de0c5f8a45 |

**PASS。** 作者 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab，审稿人未参与快照或运行工作。安装版本为 0.2.32。独立读取本机项目和计算配置，确认当前项目为 CKD_paper、实际有效默认后端为 local、项目无后端覆盖，计算自定义说明为空。冻结题和清单均重新校验。初始快照的注册表字段漏了两个字符，更正件以该快照实际 SHA 绑定原值、实测注册表和正确 64 位值。原快照保留字节。

初始用户配置中的时间、token、模型费和计算费上限无值。卡片是未启动快照。实际启动所用组 swarm_e18c4e43-23d8-483a-ade5-2e7885e31680 的持久化配置为 local_job、并发 2、自动登记和自动审阅开启。实际配置字段没有用户预算上限，ends_at 为空，启动后的实读与稳定启动回执一致。供应商、模型和平台自身限制仍适用。

在 2026-12-08 06:07:53 UTC 以只读方式查本机运行库，启动时间为 04:59:42.432 UTC，协调器未暂停、标配检查间隔为 60 分钟。首次回执中的 05:39:12.027 UTC 对应实际 Director check-in (signal)，输入消息 msg_d847b63e-8949-4fa9-a080-7e3680003a38，回合 turn_f8f32f4e-1e41-4427-ad56-af0fa1102efe 已完成。第二次实际 Director check-in (scheduled) 为 05:59:13.854 UTC，输入消息 msg_d9179f1c-3e8a-456a-bc5d-e86e9f35a99d，回合 turn_d966ff5c-e5d0-470a-883f-69461081a21b 在读回时仍执行。此时 last_checkin_at 记录的是第二次，首次稳定回执保留了较早时间。原生看板和成员实读确认真实组三名成员在工作，读回当时显示 0/2 运行、0 排队、19 个已完成。回执里首次通知的 10 个已完成和较后第一次读取的 13 个是不同观测时点。

活状态的 latest_readback 与数据库的第二次时间一致。其 monitoring.first_checkin_actual_readback_pending 仍留早期 true 值，首次回执和两条实际通知已证实首次检查发生。该旧布尔值宜随下次活状态更新对齐。读回时 next_checkin_at 为 06:04:30.927 UTC，第二回合仍在工作，不能据已到的时间戳宣称第三次已经执行。机器绑定只保存稳定证据，不以活状态的哈希作为通过条件。

旧 C0/C1 备用会话 chat_4fe37f46-d7a4-407a-a048-e3aee9b032cd 实读 idle、末轮完成，实际内容为四处订正复核。旧 Director chat_32d55d4a-0afa-4af5-afd3-c6061bc803c7 实读 idle、末轮被中断，其历史组为 stopped。备用会话在现组名册中的成员条数为零。该历史范围核验和现次组的可处置范围一致。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/baseline/RUNTIME_BASELINE.md](../baseline/RUNTIME_BASELINE.md) | 16a88cf85a668f5326726c8228915ae697ae6af4d35f29407d50c1cd9d238a56 |
| [outputs/baseline/INITIAL_RUNTIME_CONFIGURATION.json](../baseline/INITIAL_RUNTIME_CONFIGURATION.json) | f3997a349319cf4d1aaea236819d369d8f1fce14964f93704c0be976c0c1fd76 |
| [outputs/baseline/INITIAL_RUNTIME_CONFIGURATION_CORRECTION.json](../baseline/INITIAL_RUNTIME_CONFIGURATION_CORRECTION.json) | 9f3e29eff9c19d102275d07306b8472deec6fe9df972e3aaff1eb8cec164f0a6 |
| [outputs/baseline/STARTED_RUNTIME_CONFIGURATION.json](../baseline/STARTED_RUNTIME_CONFIGURATION.json) | bfae3592022fc600b650b1d4e135af3dc2db7a3df135bbe36e2d56135ed23876 |
| [outputs/baseline/FIRST_DIRECTOR_CHECKIN.json](../baseline/FIRST_DIRECTOR_CHECKIN.json) | 80f630cf15f741bdf11b1d6c3a778308307bf85910888be59c6f0542bd65fab0 |
