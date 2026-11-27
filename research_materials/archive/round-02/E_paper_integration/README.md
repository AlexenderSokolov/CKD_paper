# results/E_paper_integration — D6 (Task E)

Round 02 · 论文整合候选包。**不修改 `paper/`；不访问 GitHub/Notion。**

## 一句话

把通过 D4 独立复核的 CKD 结果整理成可插入论文的英文命题、证明、图注与 Claim–Evidence 对照表，
并把 D4 指出的定级/记号问题逐条落实；未被复核或未证明的内容不写成定理。

## 文件

| 文件 | 作用 | 规模 |
|---|---|---|
| `paper_candidates.tex` | **主交付**：英文候选命题 + 证明 + 图注 + 插入位置 + “不可写入”清单 | 20 页，可独立编译 |
| `paper_candidates.pdf` | 上述文件的编译产物（article 类，不依赖原论文类文件） | 20 页 |
| `claim_evidence_table.md` | Claim–Evidence 对照表（60 条），含 D4 落实清单 | 245 行 |
| `status_ledger.csv` | 同一份台账的机器可读版（60 行 × 15 列） | 60 行 |
| `claims.json` | 同一份台账的 JSON 版 | 60 条 |
| `claims.py` | **单一事实源**：三条台账都从这里生成 | — |
| `notation_map.md` | 统一符号表 + 旧记号→新记号映射（12 组冲突） | — |
| `related_work_comparison.md` | 定位与差异比较；novelty 全 `unverified` | — |
| `open_questions.md` | 12 个未决问题（Q-1…Q-12） | — |
| `check_claims.py` | 20 项独立检查（精确有理/符号 + 反例） | 20/20 PASS |
| `check_claims_results.json` | 上述检查的机器可读结果 | — |
| `make_figure.py` | Fig. 1 的数据与 PDF（精确有理算术） | 120 行数据 |
| `figures/fig_operator_gap_data.csv` | 图上每一个数（先出数，再画图） | 120 行 |
| `figures/fig_operator_gap.pdf` | Fig. 1 的矢量图 | — |
| `make_claim_table.py` | 由 `claims.py` 生成 `claim_evidence_table.md` | — |
| `build_paper_candidates.py` | 一键：重建台账 + 图 + 检查 + 两次 pdflatex | — |
| `Makefile` | 同上，make 版本 | — |

## 编译

```bash
# 方式一
python3 build_paper_candidates.py

# 方式二
make all

# 最小方式（只要 PDF）
pdflatex paper_candidates.tex && pdflatex paper_candidates.tex
```

依赖：`pdflatex`（TeX Live 基础 + amsmath/amsthm/mathtools/booktabs/longtable/graphicx/xcolor/hyperref）、
Python 3.12 + `sympy` + `numpy` + `matplotlib` + `mpmath`。无 `lmodern`、无 `microtype` 依赖。

## 状态分布（60 条）

| 状态 | 条数 |
|---|---|
| `proved` | 47 |
| `refuted_as_stated` | 5 |
| `refuted` | 1 |
| `conditional` | 2 |
| `unverified` | 4 |
| 定义 | 1 |

其中 **进正文的 `proved` 命题 20 条**（其余进附录/脚注），
`refuted*` 与 `unverified` 一律不写入正文。完整清单见 `status_ledger.csv`。

## 与 D4 的关系（最重要的一条）

平台把 D1/D2/D3 标为 `verified` 只说明**交付与日志一致**。本包的所有状态按 D4 的逐条复核重定：

- **S2（高）**：`Φ_CKD` 的同义反复被降级为 Remark，正文写的是“不存在固定内积下的梯度流”（Theorem 2.4）。
- **S1（高）**：`L̄` 改名、`Δ` 拆成 `Δ_ang`/`Δ_bud`、PE 定义改 PE-1…PE-6（`notation_map.md`）。
- **S3**：`B-P16` → `conditional`；定理重写时把 X1–X3 写进假设。
- **S4**：`C-P3` 拆成 `refuted_as_stated` / `proved_with_H3`。
- **S5**：PE-5 固定谱范数，并由 D5 的 T1 补上 PE-3 ⇒ PE-5。
- **S7/S8/S9/S10**：措辞与 JSON 状态字段的修正。

逐条落点见 `claim_evidence_table.md` §1。

## 三条硬约束

1. **不把 conditional/unverified 写成定理。** `paper_candidates.tex` 中每条定理都带
   `Status` 元数据块；`conditional` 条目不出现在定理环境里。
2. **不声称 novelty。** `related_work_comparison.md` 只做定位；`paper_candidates.tex` 无“first/novel”。
3. **不修改 `paper/`。** 所有原稿 label 只以 `\texttt{}` 文本形式引用，不 `\ref` 到原稿。
