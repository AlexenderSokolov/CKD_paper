# 打包记录（CKD_R04_RESULTS.zip）

**日期**：2026-11-25 · **打包脚本**：`pack_results.py`（未修改；从离线包原样复制到构建根）
**构建根**：一个只含 `pack_results.py` 与 `results/` 的干净目录；**未**在 `inputs/` 或 `paper/` 内写入任何文件。

## 1. 打包命令与脚本行为

```
python3 pack_results.py
PASS 73 files, zip CKD_R04_RESULTS.zip sha256 16338b05cb9ef73fe6e20542053997958209eeab10c18408e40b02179da122b0
```

`pack_results.py` 只**强制**四个文件存在：`ROUND_04_REPORT.md`、`CLAIM_DECISION.csv`、`SIGNOFF_PACKET.md`、`OPEN_QUESTIONS.md`；随后把 `results/` 下**所有**文件收进 zip（固定时间戳 1980-01-01、deflate level 9），并写 `results_manifest.json`，最后断言 `testzip() is None`、成员数 = 文件数 + 1、且每个成员的 SHA-256 与 manifest 一致。

## 2. 统计

| 项 | 值 |
|---|---|
| 构建 A（本文件尚未加入时的 payload） | 73 个文件；zip 74 个成员（含 manifest）；591,833 bytes；SHA-256 `16338b05cb9ef73fe6e20542053997958209eeab10c18408e40b02179da122b0` |
| 参考构建（写入本行时的构建） | 74 个文件；zip 75 个成员；594,859 bytes；SHA-256 `5a828afbe9ec7b795bd5dcd0c6855348423310fb682ea3b7a424877d7c54c2ee` |
| 最终构建（本文件定稿后重跑） | 74 个文件；75 个成员；size 与 SHA-256 见包根 `CKD_R04_RESULTS.zip.sha256`（由脚本生成，未嵌入 zip，以免自指） |
| 未压缩总量（构建 A） | 1,008,271 bytes |
| 压缩方式 | DEFLATED, level 9, 固定时间戳（可复现） |

> 自指说明：`PACKAGING.md` 本身在 zip 内，因此"含本文件的 zip"的哈希无法写进本文件而保持不变。构建 A 的完整数值已在此记录；最终构建的权威哈希在 `CKD_R04_RESULTS.zip.sha256` 与交付说明中。

## 3. 人工核验（脚本只强制四个文件，故逐项另核）

| 交付 | 是否在 zip 内 | 核验方式 |
|---|---|---|
| `results/ROUND_04_REPORT.md` | 是 | 4 页（10.5pt 渲染），≤5 页；含 T1-A/B/C、T2、T3、CLAIM_DECISION、失败项 |
| `results/CLAIM_DECISION.csv` | 是 | 39 行；列含 `status/assumptions/prior_art/signoff_needed/evidence_path`；用 `csv.DictReader` 解析无错 |
| `results/SIGNOFF_PACKET.md` | 是 | 恰好 4 条 proposition（S1–S4），每条含假设、陈述、完整证明、证据、原稿位置、文献风险、待判问题 |
| `results/OPEN_QUESTIONS.md` | 是 | Blocking 5 条、High 5 条、Medium 6 条 + 失败尝试 |
| `results/paper_candidate.tex` | **是（人工确认）** | `pdflatex` 两次 exit 0，7 页，0 error；abstract + §1–§9；无 "first/novel"；不含 T1C-6 与 P6 作为定理 |
| `results/paper_candidate.pdf` | 是 | 编译产物，供快速核对 |
| `results/T2_novelty/PRIOR_ART_MATRIX.csv` | **是（人工确认）** | 15 行 × 14 列；C-02 引文已改；W4 页码 p.75/p.77 |
| `results/T2_novelty/PRIORITY_VERDICT.md` | **是（人工确认）** | "独立定理 0 条 + 1 条候选"；p.8 引文已改 |
| `results/T2_novelty/` 其余 | 是 | bibliography、limitations、README、build_matrix.py、notes/W0–W7、CORRECTIONS.md |
| `results/T1A|T1B|T1C/` | 是 | statement/proof/results/limitations/signoff + checks 或 counterexamples + ERRATA |
| `results/T1REV/` | 是 | review_matrix(46)、P0_VERDICT、independent_review、citation_spotcheck、checks.py/log |
| `results/T3/` | 是 | report/statement/proof/STOP/limitations/signoff + checks/counterexamples/logs |
| `results/T4_EXECUTIVE_SUMMARY.md` | 是 | 三栏（可签字/需修/不能声称），1 页（9.5pt 渲染） |
| `results/CORRECTIONS_FROM_T1REV.md` | 是 | C-01…C-04、S-01…S-06 的落地位置 |
| `results/RERUN_LOG.txt` | 是 | 6 个脚本 + pdflatex 的退出码 |

## 4. 成员清单核对

zip 共 75 个成员 = 74 个 `results/` 文件 + 1 个 `results_manifest.json`。`results/` 的 74 个文件按目录分布：

| 目录 | 文件数 | 内容 |
|---|---|---|
| `results/`（根） | 11 | REPORT、CLAIM_DECISION、SIGNOFF_PACKET、OPEN_QUESTIONS、paper_candidate.tex/.pdf/.compile.log、T4_EXECUTIVE_SUMMARY、CORRECTIONS_FROM_T1REV、RERUN_LOG、PACKAGING |
| `results/T1A/` | 8 | statement/proof/results/checks(.py/.log)/limitations/signoff/summary |
| `results/T1B/` | 8 | statement/proof/results/counterexamples(.py/.log)/limitations/signoff/ERRATA |
| `results/T1C/` | 8 | 同上结构 |
| `results/T1REV/` | 8 | matrix/verdict/review/spotcheck/checks(.py/.log/.rerun)/limitations |
| `results/T2_novelty/` | 15 | verdict/matrix/bib/limitations/README/build_matrix/CORRECTIONS + notes/W0–W7（8） |
| `results/T3/` | 16 | report/statement/proof/STOP/limitations/signoff/results/checks(.py/.log/.rerun)/counterexamples(.py/.log/.json/.rerun)/run_all/README |
| **合计** | **74** | 与 zip 的 75 个成员（+manifest）一致 |

## 5. 复跑与一致性

- `python3 -I` 复跑：T1A 74/74、T1B 5/5、T1C 13/13、T1REV 28/28、T3 14/14 与 13/13，全部 exit 0（见 `RERUN_LOG.txt` 与各 `*.rerun.log`）。
- `paper_candidate.tex`：`pdflatex`×2，0 error，7 页（正文预算 8 页）。
- `T2_novelty/PRIOR_ART_MATRIX.csv` 由 `build_matrix.py` 重新生成后与包内 CSV 逐字段一致（15 行）。
- 未修改 `inputs/`、`paper/`；未访问 GitHub/Notion。

## 6. 已知缺口（如实记录）

1. T1-B 与 T1-C 的原始 `checks.py` **未随本轮 artifact 提供**；包内只有其 `counterexamples.py` 与第二审/T3 的独立 `checks.py`。对应结论的机器证据见 `T3/checks.py`（CK 系列覆盖同类恒等式）与 `T1REV/checks.py`。
2. T1-B 命题 6.1 的弱收敛论证未补（只改标签）。
3. 优先权（投影积、Censor–Eggermont–Gordon 1983、Gohberg 2005）未冻结。
