# Round 03 打包 / 冒烟测试记录（R03.1 可审计性补丁版）

> 环境：Python 3.12.13、NumPy 2.5.3、SymPy 1.14.0、mpmath 1.3.0、Linux x86_64
> （`Linux-6.6.95.bck.4-rc5-amd64-x86_64-with-glibc2.35`）。记录时间：2026-11-25。
> 所有命令都在**解压后的干净目录**执行。本文件不含归档自身的 SHA-256（避免自指），
> 最终值以包根 `CKD_R03_RESULTS.zip.sha256` 为准。

---

## 1. 输入不可变性与边界

本次为"可审计性补丁"会话，输入只有：已交付的 `CKD_R03_RESULTS.zip` 与其四份根文档，
以及 D1/D2 的四个原件（`counterexamples.py`、`counterexamples.log`、`checks.py`、`results.json`）。

- **`paper/` 与 `sources/` 在本会话工作目录内不存在**，因而**未被读取、未被写入、未被解压**。
  它们的开工/收尾 SHA-256 对比**不适用于本次会话**；Round 03 首次打包时的记录保留在
  上一版 `SMOKE_TEST.md`（`paper/` 10 文件清单 sha256 `30a873d2…4e77b6`，
  `sources/` 3 ZIP 清单 sha256 `b8ad2ffe…1d4613`），本轮**不重跑、不改写**该记录。
- **未访问 GitHub / Notion**；**未上传任何未发表材料**；未向任何外部服务发送文件内容。
- 未改 `CLAIM_STATUS_DIFF.csv`（其 SHA-256 与本轮输入件一致：`60052ee9…a05d7`）。

---

## 2. D1 / D2 原件纳入（逐字节）

| 输入件 | 字节 | SHA-256 | 包内路径 |
|---|---|---|---|
| D1 源码（原文件名 `counterexamples.log`） | 16928 | `eb0a5ea15242ed4fbeb59954534228b252ec04aad186e6a0993c343034d66030` | `results/A_proof_repairs/counterexamples.py` |
| D1 stdout（原文件名 `counterexamples.py`） | 11860 | `a0d24ce8bcf1dfd6c2ce44ea1eab14c0d894eeabf69f05704f0faa3182bc54f0` | `results/A_proof_repairs/counterexamples.log` |
| D2 源码 `checks.py` | 31066 | `20377fcfd61d5b3b6d3e120f51ec9d32f40cba14c50054c8dac5717f76c12077` | `results/B_independent_review/checks.py` |
| D2 输出 `results.json` | 11823 | `771d60a10ac6c347ba9cff9a3854b66e73b05b850b48d1c2fbd08c3848660b81` | `results/B_independent_review/results.json`（同字节副本 `results.original_D2.json`） |

**D1 的两个输入件文件名与内容互换**（名为 `.py` 的是 stdout JSON，名为 `.log` 的是源码）。
本包按**内容角色**放置，字节零改动；详见 `results/A_proof_repairs/PROVENANCE_D1.md §1`，
其中列出两个 SHA-256，按任一命名口径都可核对。
D2 两件命名与内容一致，无互换。

上一版包内的"整合者重建脚本"（A 11 项、B 17 项）已整体移入各自目录的
`superseded_reconstruction/`，**不再承担证据**。

---

## 3. 打包

```
$ python3 pack_results.py
PASS: 8 hard-gate files present
MANUAL-CHECK: results/NEXT_TASKS.md present
PASS: 76 files (<= 400), no absolute path, no '..'
PASS: testzip() is None; 76 members; manifest entries 75
PASS: CKD_R03_RESULTS.zip SHA-256 <见包根 CKD_R03_RESULTS.zip.sha256>
PASS: CKD_R03_RESULTS.zip.sha256 written
exit=0
```

归档为确定性构建（成员按路径排序、固定 `date_time=(1980,1,1,0,0,0)`、deflate level 9），
同一 zlib 下重跑得到相同 SHA-256。

---

## 4. ZIP 审计（在全新目录对**最终归档**复核）

| 检查 | 结果 |
|---|---|
| `ZipFile.testzip()` | **None** |
| 成员数 | **76**（75 个交付文件 + `results_manifest.json`） |
| 绝对路径成员 | 无 |
| `..` 路径穿越 | 无 |
| `results_manifest.json` 条目 | 75，逐文件 sha256 |
| 清单与实际内容 sha256 不符 | **0** |
| 文件数 ≤ 400 | 是（76） |
| 8 个硬门禁文件在归档内 | 齐全（见 §5） |

`pack_results.py` 内部的 8 个硬门禁：

```
results/ROUND_03_REPORT.md
results/CLAIM_STATUS_DIFF.csv
results/A_proof_repairs/statement.md
results/A_proof_repairs/proof.md
results/B_independent_review/review_matrix.csv
results/B_independent_review/independent_proofs.md
results/C_story_and_claims/central_idea.md
results/C_story_and_claims/claim_gate.csv
```

**人工核验（不在脚本门禁内）**：`results/NEXT_TASKS.md` 存在 ✓（脚本只打印
`MANUAL-CHECK: ... present`，不据此判定 PASS/FAIL）。

---

## 5. 原件实跑（本轮核心）

两个原件都**无命令行参数**，接口由各自 docstring 规定。包装脚本在包根，仅切换工作目录／
快照输出，**不改原件一个字节**。

### 5.1 D1 —— `bash run_original_A.sh`

```
cwd:  results/A_proof_repairs
cmd:  python3 -I counterexamples.py
exit_code = 0
```

| 断言口径 | 数值 |
|---|---|
| 检查节（`main()` 依次调用） | **9 / 9** 全部产出 |
| 六项反例 | **6 / 6** 重跑成功（`A1_PE2`、`A1_recovery_separation`、`A1_block_variant`、`A2`、`A3_abstract`、`A3_family`） |
| 输出 JSON 标量证据字段 | 293 |
| 输出 JSON 布尔判定字段 | 55（true 51 / false 4；4 个 `false` 是 `degree_one_contained_in_V` 与三条 `H1_in_V`，**正是反例要成立**的断言） |
| `rerun_json_equals_delivered_D1_stdout` | **True** |
| 本次 stdout 与原件的字节关系 | **逐字节相同**（两者 SHA-256 均为 `a0d24ce8…c54f0`） |
| 失败项 | **0** |

`original_run.log` = 本次完整 stdout；`counterexamples_out.json` = 本次写出的结果
（SHA-256 `826b4319…e711c79`）。

### 5.2 D2 —— `bash run_original_B.sh`

```
cwd:  <包根>
cmd:  python3 -I results/B_independent_review/checks.py
exit_code = 0
```

| 断言口径 | 数值 |
|---|---|
| 检查项 | **33 / 33 PASS**（`B1-01…B1-18` 共 18，`B2-01…B2-14` 含 `B2-04a/04b` 共 15） |
| `n_fail` | 0 |
| 脚本自报 `exit_code` 字段 | 0 |
| 与归档 `results.json` 的差异 | 仅 `generated_utc`（`05:22:25Z` → 本次运行时刻） |
| 失败项 | **0** |
| 运行时长 | ≈ 21.5 s |

因原件把 `results.json` 写在脚本同目录，包装脚本先快照 `results.original_D2.json`，
跑完把新输出另存 `results.rerun.json`，再把交付字节还原到 `results.json`。
`original_run.log` 为本次完整 stdout（含 33 条 `[PASS]` 行）。

---

## 6. 全新目录解压重跑（无 `paper/`）

```
$ unzip -q CKD_R03_RESULTS.zip -d /tmp/smoke   # 干净空目录
$ find /tmp/smoke -type f | wc -l
76
```

| 脚本 | 命令 | exit | 断言 |
|---|---|---|---|
| A 原件 | `bash run_original_A.sh` | **0** | 9 节 / 6 反例；stdout 与原件逐字节相同 |
| B 原件 | `bash run_original_B.sh` | **0** | 33/33 PASS |
| C | `python3 -I verify_C.py .`（cwd=`results/C_story_and_claims`） | **0** | `PASS 56  FAIL 0` |
| D-all | `bash run_all.sh`（cwd=`results/D_experiments`） | **0** | 4 条子命令全 exit 0 |

**D 输出与交付的逐字节比较**（解压目录重跑后，对照 `results_manifest.json`）：
`outputs/` 18 个文件中 **16 个逐字节相同**，包括
`fig1_reproduced.csv`（`0b993703…1eed`）、`table1_reproduced.csv`、
`table1_per_prompt.csv`、`table1_ensemble.csv`、`geometry.csv`、`a5_exact_check.csv` 等。

**2 个不同者及原因**（如实记录，非失败）：

| 文件 | 差异 | 原因 |
|---|---|---|
| `outputs/fig1_comparison.json` | 仅 `vs_archived_csv` 块 | 交付版用 `--reference <包外路径>/reference/normalization.csv` 生成；默认路径在包内不存在，故本次运行为 `null` |
| `outputs/table1_comparison.json` | 仅 `vs_archived_geometry_csv` 块的 `reference` 路径字符串 | 同上（`geometry.csv` 的引用路径不同） |

补跑验证：用**包内**归档 CSV 作参照即可完全补齐这两个块——

```
$ python3 -I reproduce_fig1.py --outdir /tmp/refcheck --reference outputs/normalization.csv --no-plot
exit 0；vs_archived_csv.columns 与交付版**完全相等**；
6 列 × 400 行全部 max_abs_diff = 0.0、n_bitwise_equal = 400（Fig.1 逐位复现成立）

$ python3 -I reproduce_table1.py --outdir /tmp/refcheck1 --ensemble --reference outputs/geometry.csv
exit 0；aggregate 与交付版**完全相等**；vs_archived 块除 reference 路径串外**完全相等**
```

即：D 的结论（Fig.1 逐位、Table 1 仅重建）在干净目录下复跑后**不变**。

---

## 7. 仍未重算 / 仍失败（诚实清单）

本轮补丁**关闭**了 A 的 `a1_block_variant`、`a3_family`（旧 `NOT_RECOMPUTED`）与
`A1_recovery_separation` 的旧 `DIFF`，以及 B 的 33 项覆盖缺口。**仍未解决**的：

| # | 条目 | 状态 | 说明 |
|---|---|---|---|
| 1 | Table 1 `Isometry` 3 格对**原稿归档值** | **not_reproduced** | 重建值与归档值相对差 1.7%–13.6%；τ=.2 归档值 `4.0285e−16` 低于 6 个协议变体最小值 `4.2007e−16`。**本轮不改变此判定** |
| 2 | Table 1 生成脚本 | **缺失** | 源包内无 `geometry.csv` 生成器；只有重建 |
| 3 | Table 1 逐 prompt / RNG / Q 矩阵 | **缺失** | 只有 3 行聚合值 |
| 4 | 一般族 `B_t≥B_1` | **conditional** | 仍为数值，未证 |
| 5 | `λ` 的闭形式 | **unverified** | PSLQ 负结果 |
| 6 | `m≥3` 角度刻画 | **not-reviewed** | 本轮范围外 |
| 7 | 文献系统检索 | **未做** | 只读 4 篇全文 + 2 篇摘要 |
| 8 | `checks/independent_counterchecks.py` 的 `/mnt/data` 硬编码 | 遗留，未修 | 属 R02 交付，不改 `sources/` |
| 9 | E（novelty）无脚本 | 无 | 纯文档交付；不得称为"已验证" |
| 10 | A3 伴随族 `V` 基的**书面**显式枚举 | 未做 | 原件走数值枚举；解析枚举仍待写进附录 |

**证据分级不变**：本补丁只证明"脚本可复跑、断言成立"，**不把任何 `numeric` 证据升级为
`proved`**，`CLAIM_STATUS_DIFF.csv` 的任何状态一字未改。
