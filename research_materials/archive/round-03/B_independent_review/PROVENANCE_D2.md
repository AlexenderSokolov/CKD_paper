# B 目录 —— D2 原件出处与实跑记录（33 项全部重跑）

> 本文件只记录**出处与复跑**，不改写原件内容、不改变任何审稿结论。
> 记录时间：2026-11-25。环境：Python 3.12.13 / NumPy 2.5.3 / SymPy 1.14.0 / mpmath 1.3.0。

## 1. 纳入的原件（byte-identical）

| 输入 art_ id | 文件名 | 本包内路径 | 字节 | SHA-256 |
|---|---|---|---|---|
| `art_01M88JHYEQHPTFP398MHCTXRDB` | `checks.py` | `results/B_independent_review/checks.py` | 31066 | `20377fcfd61d5b3b6d3e120f51ec9d32f40cba14c50054c8dac5717f76c12077` |
| `art_01M88JHZ6E05XSBKPXV0979Q1Z` | `results.json` | `results/B_independent_review/results.original_D2.json`（另有一份**同字节**保留在 `results.json`） | 11823 | `771d60a10ac6c347ba9cff9a3854b66e73b05b850b48d1c2fbd08c3848660b81` |

D2 两个输入件的**文件名与内容一致**（`checks.py` 是源码、`results.json` 是输出），无互换问题。

## 2. 实际接口与实跑

原件接口（源码 docstring 原文）：

```
Run:  python -I checks.py
Exit code: 0 iff every check passes.  The exit code is written into results.json.
```

即：**无命令行参数**；输出路径由 `__file__` 推导，`results.json` 写在**脚本同目录**
（`results/B_independent_review/results.json`）；`sys.exit(0/1)` 由断言结果决定。

因为实跑会覆盖 `results.json`，`run_original_B.sh`（包根）按以下顺序执行，**不改任何原件**：

1. 若 `results.original_D2.json` 不存在，先把交付的 `results.json` 快照为它；
2. 在包根执行 `python3 -I results/B_independent_review/checks.py`（真实接口），stdout 存入
   `original_run.log`；
3. 把本次写出的 `results.json` 另存为 `results.rerun.json`，再把交付字节**还原**到 `results.json`；
4. 比较 `results.rerun.json` 与 `results.original_D2.json`（忽略 `generated_utc`）。

## 3. 本次实跑结果

```
checks=33  passed=33  failed=0  script_exit_code=0
by_part=B1:18, B2:15
```

- **33/33 全 PASS，exit code = 0**，与交付 `results.json` 的 `n_checks=33 / n_pass=33 / n_fail=0`
  完全一致。
- 重跑结果与交付 `results.json` **除 `generated_utc` 外完全相同**
  （`rerun_equals_delivered_except_generated_utc=True`）；`generated_utc`
  交付 `2026-11-25T05:22:25Z` → 本次 `2026-11-25T06:24:46Z`。
- 33 项 id（逐项见 `original_run.log`）：
  `B1-01…B1-18`（18 项）、`B2-01…B2-14`（含 `B2-04a`/`B2-04b`，15 项）。
- 运行时约 21.5 秒（`B2-11` 的 4756 组窗口压力测试占主要时间）。

**与旧版的关键差异**：上一版包里只有 **17 项**被整合者重建复算（且其 id 命名与原件不同，
如 `B2-lemma2.2`、`B2-eq0.1`、`B2-PE5=>PE3`，无法与原件 `B2-01…B2-14` 一一对应），
其余各项只有归档值。本次用 **D2 原件**重跑，33 项**全部**由脚本自身重算并断言，
不再有"以归档 `results.json` 为准"的残余项；旧 `checks_out.json`（17 项）一并留档于
`superseded_reconstruction/`。

## 4. 证据分级提醒（不改变结论）

`checks.py` 自带 `evidence` 字段，逐项标注 `exact`（有理/符号精确）、`numeric`（仅浮点）、
`theorem+numeric`（已证 + 数值例示）。**`numeric` 项不得当证明用**——本次重跑只证明
"脚本可复跑、断言成立"，不把任何 `numeric` 项升级为 `proved`。B 的结论状态仍以
`review_matrix.csv` 与 `ROUND_03_REPORT.md` §4 为准。

## 5. 与旧版"重建脚本"的关系

上一版 `checks.py`/`checks.log`/`checks_out.json`（17 项）已整体移入
`superseded_reconstruction/` 留档，**不再是本目录的证据路径**。
