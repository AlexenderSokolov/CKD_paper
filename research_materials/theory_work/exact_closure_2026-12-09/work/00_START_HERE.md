# CKD 全剩余精确理论：启动入口

编制日期：2026-12-07（北京时间）。本包用于一次启动后的持续研究、独立复核与完整交付。新研究尚未执行，初始化账本全部为 NOT_STARTED。

## 1. 使用方式

将整个 ZIP 解压到一个可持久化的本地项目工作区，保持文件结构。把根目录的 START_SWARM_PROMPT.md 全文交给实际 Swarm 主控；不必再手工拆成多轮提示。主控自己完成派工、续做、审稿、补证、整合和归档。

输入包已经含上一轮完整结果、原始理论快照和独立审计。Notion 是可阅读入口，离线包是本次冻结执行合同；不要求执行端为了开始工作重新寻找历史聊天。

## 2. 必须先读

1. plan/00_SCOPE_AND_SUCCESS.md：物理对象、精确协议、范围和完成标准。
2. plan/01_EXECUTION_PLAN.md：依赖、阶段与明确产出。
3. plan/02_SWARM_RUNTIME.md：实际配置、无限用户预算、内部继续与停止回执。
4. plan/03_REVIEW_AND_CLOSURE.md：原问题闭合、独立审稿、证据和版本。
5. plan/04_QUESTION_REGISTER.json：冻结的逐项验收合同。
6. tasks/00_REPAIRS_AND_BASELINE.md，然后各自负责的 A/B/C 任务卡。
7. tasks/99_INTEGRATION.md：最终规范文本与交接。

全任务范围是 A2、A3、A4、B2、B3、C2、C3、C4 加审计点名的 L2 算术/紧性、真实传播、C1 连续优化/真实样本数和 R0/I0。任务优先级只用于调度，不能把任何注册问题留作未经授权的新“下一轮”。

## 3. 启动检查和初始化

在解压包根目录使用 Python 3.10 或以上版本；所附三份检查脚本仅用标准库。

```bash
python -B scripts/verify_package.py
python -B scripts/test_completion_gate.py
```

第一条应返回 passed=true；第二条只是检查“完成门槛是否会把未完成误判为完成”的合成测试，不是数学研究验证。

若 outputs/CLOSURE_LEDGER.json 尚不存在，将 templates/CLOSURE_LEDGER.json 复制过去。若已存在，核对原问题哈希后继续原账本，不能覆盖已有进展。跨平台初始化示例：

```bash
python -c "from pathlib import Path; import shutil; p=Path('outputs/CLOSURE_LEDGER.json'); p.parent.mkdir(exist_ok=True); print('resume existing ledger' if p.exists() else shutil.copyfile('templates/CLOSURE_LEDGER.json',p))"
python -B scripts/check_completion.py --ledger outputs/CLOSURE_LEDGER.json
```

第一次完成检查应返回退出码 2，列出全部 NOT_STARTED；这是预期结果。只有实际研究、独立审查、整合与回执全部完成后才应退出 0。退出码 3 表示缺文件、格式或冻结合同错误，须先修正问题来源。

## 4. 文件和状态

- inputs/、plan/、tasks/、templates/、scripts/ 以及本启动文件由 PACKAGE_MANIFEST.json 冻结；执行端不改其字节。
- outputs/ 是新研究、认证、审稿、账本和运行交接的唯一写入根。
- reviews/ 记录的是本计划的编制审查，不是下一轮研究成果的数学审稿。新成果审稿写 outputs/reviews/。
- 不删除旧错误原稿；规范稿写入正确式并指向勘误。
- 计划哈希和检查脚本只能验证证据结构。实际数学正确性必须由两个不同的非作者对确切版本审查。

## 5. 终态

COMPLETE 要同时满足全部注册问题有同域答案、证明/证书审查通过、规范稿一致、授权的项目同步完成、所有研究活动有停止或合法交接回执。

PARTIAL、BLOCKED、UNRESOLVED 触发本轮内部继续，不是成功状态。平台强制暂停时保存 outputs/RESUME.md 并用合法机制继续；真正不能推进则如实记录 INCOMPLETE 和精确未解处。时间与费用不设人为上限不等于数学结论可以预先保证。
