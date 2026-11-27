# R03.1 可审计性补丁 —— 交付摘要

> 只补证据链，不改任何数学结论；`CLAIM_STATUS_DIFF.csv` 的任何状态一字未改。

## 1. 新归档

```
CKD_R03_RESULTS.zip  SHA-256 = 661d79ab868adb1c0b61f1ea699c0d8706b744781f4117eee89a620a2b13bff4
76 成员（75 文件 + results_manifest.json）；testzip() = None；无绝对路径 / 无 ".."；
pack_results.py exit 0；确定性构建（同 zlib 下重建得同一 SHA-256）。
```

## 2. 原件纳入（逐字节，字节数 + SHA-256 可核）

| 原件 | 字节 | 包内路径 |
|---|---|---|
| D1 源码 `eb0a5ea1…c54f0`（输入名 `counterexamples.log`） | 16928 | `results/A_proof_repairs/counterexamples.py` |
| D1 stdout `a0d24ce8…c54f0`（输入名 `counterexamples.py`） | 11860 | `results/A_proof_repairs/counterexamples.log` |
| D2 `checks.py` `20377fcf…2077` | 31066 | `results/B_independent_review/checks.py` |
| D2 `results.json` `771d60a1…b81` | 11823 | `results/B_independent_review/results.json`（+ 同字节 `.original_D2.json`） |

**D1 两个输入件的文件名与内容互换**（`.py` 是 stdout JSON、`.log` 是源码）。本包按**内容角色**
放置、字节零改动；`PROVENANCE_D1.md §1` 同时给出两个 SHA-256，按任一命名口径均可核对。
D2 无互换问题。

## 3. 实跑（按各自声明接口，包装脚本不改原件）

| | 命令 | exit | 断言 |
|---|---|---|---|
| A | `bash run_original_A.sh`（`cd results/A_proof_repairs; python3 -I counterexamples.py`） | **0** | **9/9 检查节**、**6/6 反例**；输出 JSON 293 标量字段 / 55 布尔字段；`rerun_json_equals_delivered_D1_stdout=True`；**stdout 与原件逐字节相同** |
| B | `bash run_original_B.sh`（`python3 -I results/B_independent_review/checks.py`） | **0** | **33/33 PASS**（B1 18 + B2 15），`n_fail=0`；与归档 `results.json` 仅 `generated_utc` 不同 |
| C | `python3 -I verify_C.py .` | **0** | PASS 56 / FAIL 0 |
| D | `bash run_all.sh` | **0** | 4 子命令全过；`outputs/` 18 文件中 16 个逐字节相同 |

D 的 2 个差异文件是 `fig1_comparison.json` / `table1_comparison.json`，**仅** `vs_archived_*`
块不同（交付版引用了包外 reference 路径）。用包内归档 CSV 补跑
（`--reference outputs/normalization.csv` / `outputs/geometry.csv`）后两块与交付版**完全相等**，
Fig.1 仍为 6 列 × 400 行 `max_abs_diff = 0.0`、`n_bitwise_equal = 400`。

关闭的旧缺口：A 的 `a1_block_variant`、`a3_family`（旧 `NOT_RECOMPUTED`，现由原件复算：
block `ΣΔ²`@N=1e3…1e6 = 0.3109/0.3986/0.4795/0.5745，单调序 0.116374 饱和；
`Δ`=1.1864/0.0671/0.0309，三条周期轨道 `V∩H₁={0}`）；`A1_recovery_separation` 的旧 `DIFF`
（重建 0.793385）消失，原件给 `0.7855170191868863`，与归档一致；B 由 17 项覆盖 → 33 项全覆盖。

## 4. 仍失败 / 未重算 / 未做（不掩饰）

1. Table 1 `Isometry` 3 格对**原稿归档值**仍 `not_reproduced`（τ=.2 归档 `4.0285e−16` 低于 6 个协议变体最小值 `4.2007e−16`）。
2. Table 1 生成脚本、逐 prompt / RNG / Q 矩阵仍**缺失**，只能声明"重建"。
3. 一般族 `B_t≥B_1` = `conditional`；`λ` 闭形式 = `unverified`；`m≥3` 角度刻画 = `not-reviewed`。
4. 文献系统检索**未做**（只读 4 篇全文 + 2 篇摘要）；E 无脚本，纯文档，**不得称已验证**。
5. A3 的 `V` 基**书面**显式枚举未做（原件走数值枚举）。

本补丁只证明"脚本可复跑、断言成立"，**未**把任何 `numeric` 证据升级为 `proved`。

## 5. 报告中被修改的段落

- 抬头引文：加 R03.1 说明（只补证据链、不改状态）。
- **§8.2** 第 4、5 行：从"数值未重建 / 未复算"改为"已用 D1 原件复算"，并写入实际数值。
- **§9.1** 目录树与**出处声明**：删除"原件未随包 / 仅整合者重建 / 11 项·17 项"旧说法，
  改为"原件已逐字节纳入并实跑"，并记录 D1 两件文件名与内容互换。
- **§9.2** 复跑命令：改为 `run_original_A.sh` / `run_original_B.sh` 及各自 exit / 断言。
- **§9.3** 打包：补 `NEXT_TASKS.md` 为人工核验、SHA 见 `SMOKE_TEST.md`。
- **§9.4**（新增）：补丁前后对照表 + 仍未重算清单。
- **NEXT_TASKS.md**：P1-7、P2-1 标 ✅ 已关闭并写实际结果；其余条目未动。
- **SMOKE_TEST.md**：全文重写（原件纳入、实跑、全新目录 smoke、仍未重算清单）。

## 6. 不变项

`CLAIM_STATUS_DIFF.csv` 字节不变（`60052ee9…a05d7`，与输入一致）；A–E 的数学结论不变；
`paper/` 与 `sources/` 在本会话工作目录内**不存在**，未被读取或写入（其开工/收尾 SHA-256
对比不适用于本会话，R03 首次记录保留未改）；未访问 GitHub / Notion，未上传任何未发表材料。
