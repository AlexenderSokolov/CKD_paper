# 2026-12-09 仓库接续材料导入说明

## 导入目的与范围

用户要求把现有完整成果直接整理到 GitHub，以便在线 agent 克隆接手，并于本次对话明确同意使用现有公开的 `AlexenderSokolov/CKD_paper`。仓库访问范围保持原状。

源材料为已保存的 `CKD_Online_Continuation_2026-12-09.zip`，10,620,753 字节，SHA-256：

```text
465b87fead2dc1016be4b69310a899d9237c8f6f8a667c05af4275c338ee7255
```

本次将包内 **1,015 个文件、16,729,377 字节**按相同相对路径导入：

```text
research_materials/theory_work/exact_closure_2026-12-09/
```

其中 `work/` 的 969 个文件来自用户本地中断时的完整回传。其余为跨平台接手说明、证据索引、原件状态副本和核验工具。原包内的文件集合与字节保持不变，新导航放在包外。

## 新增的阅读入口

| 文件 | 用途 |
|---|---|
| [根 START_HERE](../START_HERE.md) | 读取顺序、当前状态、克隆和核验命令 |
| [课题总览](CKD_Project_Overview_2026-12-09.md) | 第一性原理下的课题、模型、数据、四层目标、深度问题和实验联系 |
| [完整仓库导航](CKD_Repository_Guide_2026-12-09.md) | 原论文、历史回传、T/N 工作、训练与冻结实验、外评及最新理论的逐项索引 |
| [GitHub 启动提示词](CKD_GitHub_Start_Prompt_2026-12-09.md) | 新 agent 无旧聊天上下文时直接执行的指令 |
| [根 AGENTS](../AGENTS.md) | 当前工作根、状态、证据和版本纪律 |

README、工作规范和顶层研究账本增加当前入口；修改前版本分别保存在 `docs/history/`。原论文、训练代码、权重、旧证明、审稿和原题状态均未被这次整理改写。论文历史中的非数学维护以各提交和构建记录为准。

## 当前研究状态

仍为 **51/62 个原题结构通过，8 个数学题与 3 个最终整合题未闭合**。导入与导航准备没有启动新数学研究，也没有将 I0.2 的最终规范同步改成已完成。阶段材料归档与最终数学交付分别记录。

最终验证记录位于 [仓库核验记录](../research_materials/provenance/exact_closure_20261209/REPO_VALIDATION.json)。逐文件来源、SHA-256、Git blob 和远程既有内容匹配见 [导入清单](../research_materials/provenance/exact_closure_20261209/PUBLISH_INVENTORY.json)。源 ZIP 的包外交付回执保存在 [来源回执](../research_materials/provenance/exact_closure_20261209/SOURCE_DELIVERY_RECEIPT.json)。

## 字节与核验方式

236 个继承文本含原始 CRLF。仓库根的 `.gitattributes` 对接续证据目录指定 `-text`，保留这些文件的实际字节。Git 对相同内容自动复用 blob；较大的原始 DOCX 已有相同内容，不需要再上传 ZIP 或将文件改成 LFS 指针。

从仓库根进入接续目录运行：

```bash
cd research_materials/theory_work/exact_closure_2026-12-09
python3 -B tools/verify_handoff.py --phase intake
```

原始导入状态的预期退出码是 2，且 `integrity_valid=true`、51 项结构通过、11 项待办、无错误。退出 1 才表示本核验发生完整性或证据结构错误。工作进展后使用 `--phase resume`。原件、合同和独立审查的检查能力均保持原样。

恢复旧训练大文件的命令与仍缺原件单独列在完整导航和历史复现说明中。当前精确理论的核验只需本次接续目录和 Python 标准库，不依赖重跑旧训练。

最终远程提交由 Git 历史给出，最终发布指针也会写入 [Notion 接续页](https://app.notion.com/p/431b41f6f15281658890d79fc5cca788)。将提交号写进它自身会产生循环，本文件因此不预填自身提交号。
