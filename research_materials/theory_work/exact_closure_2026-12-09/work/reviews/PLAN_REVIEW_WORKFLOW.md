# 计划执行与结项机制独立审查

日期：2026-12-07。审查者：`/root/closure_workflow_review`。范围限执行、证据结构、版本绑定和结项生命周期；没有开展数学研究，没有修改计划、任务卡或外部系统。首轮只读审查后，整合者明确授权本审查者修订三份检查脚本；因此下文另行区分独立发现与本人参与的修复。

**最终审查判定：本报告发现的三类流程问题已解决，当前注册表、模板及结项顺序在本次审查范围内可放行冻结。** 第1至3节保留首轮发现，第6节记录脚本修复及独立复核，第7节记录最新合同复核。包清单待所有审查稿定稿后由整合者生成，并完成真实CLI及干净解压核验；此处没有提前声称该发布验证已执行。本文件中的合成 fixture 只测试结构检查程序，证明的研究问题数为 0。

## 1. 首轮发现（已修复）：空登记和空清单误报通过

**优先级：高。**

- `scripts/check_completion.py` 的 `evaluate()` 默认 `questions=[]`，只检查集合相等及给定哈希。在注册表和账本都没有问题时，循环不执行，返回 `evidence_structure_complete=true`。
- `scripts/verify_package.py` 只遍历清单已有条目。`files=[]` 时返回 `passed=true`。
- 一次在临时目录中的 CLI 检查复现：空注册表、哈希匹配的空账本、含该注册表的清单，使完成脚本退出码为 0，`registered_questions=0`；空清单使包校验退出码为 0，`files_checked=0`。

这不需要研究成果，也不需要伪造审稿；计划包生成遗漏就可能触发。首轮版本缺少“至少有冻结必做集合”和“必须覆盖核心交付文件”的失败关闭条件。

**最小修订：** 注册表及清单须是非空合法对象；包清单必须包含固定核心入口、注册表、任务卡、模板和检查脚本。冻结一个不可在执行阶段缩减的必做 ID 集合或注册表基线摘要，并验证账本恰好覆盖该集合。新增空注册、空清单各一个回归断言即可；无需扩大测试面。

## 2. 首轮发现（已修复）：只绑定主文件，已审依赖与审稿正文可失配

**优先级：高。**

`check_completion.py` 对 `primary_artifact` 重算哈希；对每份审稿只检查 `reviewed_artifacts[primary_path]`。其他已列在 `reviewed_artifacts` 的证明依赖、代码和证书没有逐个读回。`review_note_path` 只要求非空，没有正文哈希。审稿 JSON 由路径引用，也没有明确的最终快照绑定。

临时目录合成验证以一份主文件、一个证书和两个非作者审稿记录建立结构基线。随后依次修改证书文件和审稿正文，均保留旧审稿记录：两次 `evidence_structure_complete` 都仍为 true。

这与 `plan/02_SWARM_RUNTIME.md` §6“依赖修改使相关审查失效”和 `plan/03_REVIEW_AND_CLOSURE.md` §5“证据文件哈希、审稿对应版本”的承诺不一致。即使主证明文字不变，所引用的证书或引理变化也能使证明失去原审核基础。

**最小修订：**

1. 为每个问题明确完整且有限的证据依赖表（路径、SHA-256），将其整体纳入该问题审稿范围；逐个重算文件哈希，不能只检查映射中一个主文件。
2. 给审稿正文加入 `review_note_sha256` 并重算；最终账本或结果清单绑定审稿 JSON 的哈希。
3. 明确依赖清单含引用的已审引理与关键证书；依赖变更至少使有关问题重新进入待审状态。
4. 哈希引用形成单向关系：证明/证书 → 审稿正文与记录 → 结项账本 → 结果清单 → 外部验收回执。不要让一个文件要求包含自身最终哈希。

## 3. 首轮发现（已解决）：终验自身与停止执行者的循环依赖

**首轮优先级：高；最新合同复核及解决记录见第7节。**

`tasks/99_INTEGRATION.md` 的 I0.2 要运行覆盖所有注册条目的 `check_completion.py`；I0.3 还需停止活动、打包、干净解压核验。`plan/01_EXECUTION_PLAN.md` 任务 5 把“脚本通过”排在停止和最终打包之前。若 I0.2/I0.3 本身也属于同一注册表并要求已完成，前置检查就要求其自身和后续动作已完成。

`plan/02_SWARM_RUNTIME.md` §7 把主研究 Swarm 纳入最终停止清单，却没有明确保留执行打包和读回验证的最终负责人。若 I0.3 合同要求连 Director 一并先停，再产出归档与最终回执，则没有合法执行者完成后半段。对包含停止回执的最终稿再要求所有审稿者先停止，也需要一个明确的终验观察者。

**最小修订：** 明确两个非循环阶段：

- 研究/规范预验收：检查所有数学和修复项已闭合，整合项可以仍在进行；输出不得叫全任务完成。
- 最终交付：保留具名 finalizer，停止全部辅助研究/审稿/计算活动并读回；冻结结果文件和账本；生成清单、归档并在干净目录验证；最后只读检查全部合同。终验回执放在被验证归档之外，避免自哈希。

Director 如果就是 finalizer，其当前交付上下文应明确标为 `FINALIZING`，最后的自然返回或移交由调用方确认；不得在仍执行时写成 `STOPPED`。若确须取得 Director 的实际停止回执，则交给独立外层执行者完成归档和确认。最终检查不能以其自己的成功回执作为预先存在的被哈希输入。

## 4. 已审范围与验证记录

已逐份阅读：`plan/00_SCOPE_AND_SUCCESS.md`、`plan/01_EXECUTION_PLAN.md`、`plan/02_SWARM_RUNTIME.md`、`plan/03_REVIEW_AND_CLOSURE.md`、`tasks/00_REPAIRS_AND_BASELINE.md`、`tasks/99_INTEGRATION.md`、`scripts/check_completion.py`、`scripts/test_completion_gate.py`、`scripts/verify_package.py`。

上述合成检查全部位于 `tempfile.TemporaryDirectory()`，结束后删除，未污染真实结果目录。现有作者/审稿 ID 的排除和两个不同审稿角色检查在设计上是有用的结构条件；它们不能自动证明实际参与独立性，仍须由真实会话与贡献记录支撑。该限制不应被扩大成“脚本证明了数学真伪”。

首轮审查所见脚本 SHA-256：

| 文件 | SHA-256 |
| --- | --- |
| `scripts/check_completion.py` | `bd097d9fcb141441a7e04aec96189e808c11910b260354e78a8582f4cb94d173` |
| `scripts/test_completion_gate.py` | `c53d175187eaf15ab5502abf6ab3ab6eba2e26eeb6b75672982945e089a71fba` |
| `scripts/verify_package.py` | `ff7a08313013eb77a2e935cb7968fed3b36d5110e7085206b5a1debbcf5ae7b8` |

## 5. 补审边界

已按第7节补审 `plan/04_QUESTION_REGISTER.json`、`templates/` 和启动入口/提示，仅核对本报告指出的风险及实际可结项性，没有重新审查数学内容。最终包清单在本审查稿冻结后生成，其发布验证由整合者执行。


## 6. 已实施的局部修复（本人参与，不冒称独立复核）

整合者随后明确授权只修改 `scripts/check_completion.py`、`scripts/verify_package.py`、`scripts/test_completion_gate.py`，本次遵守该边界。

### 证据 schema

- 每个闭合问题新增 `required_artifacts: {path: sha256}`；必须非空，含 `primary_artifact` 的相同路径与哈希。
- `review_records` 改为对象数组 `[{"path": "outputs/reviews/...json", "sha256": "..."}]`。审稿 JSON 读取前先重算该哈希。
- 审稿 JSON 新增 `review_note_sha256`，正文须非空且哈希匹配。
- 每份用于通过的审稿须覆盖本问题全部 `required_artifacts`；对 `reviewed_artifacts` 中每一个文件均重算哈希，包括超出最小必需集合的附加引理/证书。
- 两个不同非作者和 `equation_audit` / `adversarial_audit` 两种角色要求保留；作者列表和相关容器类型显式校验，错误类型不会因字符串转换、空真值或不可散列数据而通过或崩溃。
- 注册问题须非空，每项有唯一非空字符串 ID、非空 `contract` 和非空合法 `allowed_outcomes`。问题总数不硬编码，账本必须恰好覆盖冻结注册集合。
- `verify_package.py` 检查20个固定核心路径，拒绝空清单、重复路径、核心文件缺失或为空、尺寸/哈希变化。`check_completion.py` 的 CLI 先验证完整冻结包，再验证注册表与账本。
- 结构完成返回0；证据未闭合返回2；数据类型/格式错误返回3，并输出 JSON。新增 `schema_valid` 只描述可解析结构，不能解释为证明正确。

### 局部验证

运行 `python -B scripts/test_completion_gate.py`：`synthetic_gate_tests_passed=26`、`synthetic_package_tests_passed=4`、`research_questions_proved=0`。测试均在临时目录，包含原有未完成状态拒绝，以及已发现的空登记、依赖变更、审稿正文/记录变更、覆盖遗漏、类型错误及核心清单遗漏。CLI类型异常例检查了退出码3及无未处理异常。

修复后脚本 SHA-256：

| 文件 | SHA-256 |
| --- | --- |
| `scripts/check_completion.py` | `366164a4cf5a1c265545dd5656b66b747387d7522105769712c9b161ae69ebae` |
| `scripts/verify_package.py` | `d6e663c570fdf4373ead94c7a9f32eb27d728b08b2f0fa04ebbaec60a9b0ef81` |
| `scripts/test_completion_gate.py` | `8d05b5fb54d32f69589a1f69437fd0c354254c36617c2958790fa130292ce65f` |

这些变更没有消除人工证明审查的职责，也不能自动发现作者故意遗漏的数学依赖。审稿须确认 `required_artifacts` 的实际完备性，并使用真实会话/贡献记录判断独立性。

只读独立复核者 `/root/closure_workflow_review/gate_patch_check` 已完成三脚本复查，未发现阻止这次修补合入的缺陷，所审脚本哈希与上表一致。其额外1个最小初始化 fixture 在无成果文件、空作者/证据/审稿列表且 `NOT_STARTED` 时，返回 `schema_valid=true`、1个 pending、无 errors；没有把合法初始化误判为格式错误。该独立检查也只验证流程结构，研究证明数为0。

最终冻结清单必须在三脚本及本编制审查稿定稿之后生成。真实注册表、模板与清单生成后仍需核验初始化 CLI 的预期退出码2。


## 7. 最终合同与模板复核：已解决

重新从磁盘读取最新入口、启动提示、I0任务卡、注册表原文/摘录和模板，没有沿用旧缓存。当前注册表 SHA-256 为 `31407a9b711d067fbd7c795bd6da7453db47c17ff2625b04a2e0611df9df4ead`。

### 原发现的最终处置

| 发现 | 处置 | 复核结果 |
| --- | --- | --- |
| 空注册/空清单误通过 | 拒绝空注册及清单；固定20核心路径；唯一问题ID与精确账本集合 | 已解决；合成回归及独立代码复核通过 |
| 只哈希主文件，忽略依赖及审稿正文 | 每题完整 `required_artifacts`、全部受审文件重算、审稿JSON及正文双层哈希 | 已解决；证据变更和遗漏用例均被拒绝 |
| I0.2要求尚未完成的I0先全绿 | I0.2只作中途诊断；最终全量检查验证已存在的证据，不依赖本次成功输出 | 已解决 |
| 先停审稿者/Director，再要求其审稿和归档 | 常规活动停止后明确保留具名finalizer与两位终验非作者；终验结束另读回，最后归还控制或由外层终止 | 已解决 |
| 审后生成含新数学内容的报告 | `FINAL_REPORT.md`全部数学内容在第1步冻结，I0.1绑定该版本；末步只生成清单与归档 | 已解决 |
| 账本、最终清单、ZIP互相散列 | I0证据禁止反向绑定包含账本的最终清单/ZIP/最终回执；最终状态和包哈希放包外 `DELIVERY_RECEIPT.json` | 已解决 |

冻结的 `STOP_RECEIPTS.json` 如实列出已结束活动以及仍在终验的三个具名角色，不预先声称它们已停止；终验后的状态写包外回执，不倒改被审正文。I0.3在账本中核验的是活动结束/合法交接及可打包载荷；向用户宣称 COMPLETE 还必须另满足最终包读回和实际结束/交接。此分层避免结构检查成功被误解为最终发布已经完成。

### 真实初始化账本核对

对当前真实注册表与 `templates/CLOSURE_LEDGER.json` 直接调用 `evaluate`，未创建成果文件：

```json
{
  "evidence_structure_complete": false,
  "schema_valid": true,
  "registered_questions": 62,
  "pending": 62,
  "accepted": 0,
  "errors": []
}
```

全部62条注册项中的 `task_card_sha256` 均与磁盘当前任务卡一致；账本的问题哈希和注册表总哈希一致。审稿模板仍为 `PENDING`、独立性和完整合同确认均为 false，没有将模板预填成已通过审稿。登记问题、人工审查与数学结果保持区分。

### 本次最终读回的版本

| 文件 | SHA-256 |
| --- | --- |
| `00_START_HERE.md` | `7b295d5818a1e55afc9a47b45224e95bf74bd4920c516337c6dae83b9ff21499` |
| `START_SWARM_PROMPT.md` | `820cebd709c7ae53827c7ae1ea5806267434a304a1a0c31eb6e8917172c6bdaa` |
| `tasks/99_INTEGRATION.md` | `a449e837254c4812161b82776b19b2e7e30eda81139ddde42d9896aae04ca82b` |
| `plan/04_QUESTION_REGISTER.json` | `31407a9b711d067fbd7c795bd6da7453db47c17ff2625b04a2e0611df9df4ead` |
| `templates/CLOSURE_LEDGER.json` | `8b61c588ccd9201f8c8403fd684634c775c72bb15fe15a3341277798d3b4b528` |
| `templates/REVIEW_RECORD.json` | `28db672195af2adb418e6db63c101b73f7df272552956481e6fd98d018fc79ae` |

交接给整合者的最后机械验证为：生成包含当前审查稿的 `PACKAGE_MANIFEST.json` 后，运行包校验，确认真实初始化CLI退出码2且62题待开始，再检查最终ZIP干净解压后的相同结果。此处不为尚未生成的清单宣称通过，也不制造数学成果。总计已运行26个合成完成门槛用例、4个合成包清单用例，独立复核者另做1个初始化fixture；真实62题仍全部未开始，研究证明数始终为0。
