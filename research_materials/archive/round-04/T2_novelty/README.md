# T2 · 目录索引

Round 04 · T2：C1/C2/C3/BND 的先行工作严格比较与优先权裁决。日期 2026-11-25。

| 文件 | 内容 | 先读哪个 |
|---|---|---|
| `PRIORITY_VERDICT.md` | **主文件**：裁决（收紧为 1+1）+ 四项各自的六问 + 规范特别任务四问 + 唯一候选命题 | ① |
| `PRIOR_ART_MATRIX.csv` | 15 行 × 14 列；每行 =（work, claim），含 DOI/arXiv、页数、定理编号、假设、原结论、标签、读取深度、差异、拒稿句 | ② |
| `bibliography.bib` | 9 条题录 + 1 条本稿占位；每条带读取深度注记 | ③ |
| `limitations.md` | 检索范围、未读条目、引文核对路径、页码口径、会改变结论的因素 | ④ |
| `notes/W0_internal_R01_R03.md` | 内部 R01–R03 的 E/novelty 材料使用记录；本轮对其三处收紧 | ⑤ |
| `notes/W1_sander_peyre_2025.md` | Sander & Peyré ICLR 2025 全文笔记（pp.1–10 + 附录） | |
| `notes/W2_sander_2024.md` | Sander et al. ICML 2024 全文笔记 | |
| `notes/W3_haller_szwarc_2005.md` | Haller & Szwarc 2005 全文笔记（pp.123–132） | |
| `notes/W4_kwapien_mycielski_2001.md` | Kwapień & Mycielski 2001 全文笔记（pp.75–86）+ 2006 勘误 | |
| `notes/W5_zou_2026.md` | Zou, Ren & Liu 2026 全文笔记 | |
| `notes/W6_tisseur_meerbergen_2001.md` | Tisseur & Meerbergen 2001（伴随矩阵不变几何）全文笔记 | |
| `notes/W7_not_reviewed.md` | 未获全文的 4 条：Kaczmarz 1937 / Censor et al. 1983 / Gohberg et al. 2005 / Azizov–Iokhvidov 1971 | |
| `build_matrix.py` | 生成 `PRIOR_ART_MATRIX.csv` 的脚本（矩阵唯一数据源；`python -I build_matrix.py` 可复现） | |

## 一句话结果

四项中没有一项是独立的新定理：C1 = 删掉 Kaczmarz 单位回归量假设后的后果（`direct_corollary`），C2 = 经典 $G$-正交伴随矩阵 + P1 的构造（`direct_corollary`/`known`），C3 = Haller–Szwarc Thm 1/2 取 $x=W_g$（`known`），BND = 严格下三角的幂零性（`direct_corollary`）。

**建议：不保留 3+1；收紧为「1 条独立机制（C1，含 C2 的几何引理）+ 1 条不计优先权的边界（C3）」——独立定理 0 条、候选定理 1 条（`PRIORITY_VERDICT.md` §4，未证），正文 claim 2 条**；唯一有希望提升 novelty 的方向是周期轨道上的**目标失配定理**（`PRIORITY_VERDICT.md` §4，候选、未证）。

## 合规

未修改 `inputs/` 或原稿；未访问 GitHub/Notion；公共检索只用通用技术术语；未把未公开正文放入任何外部服务。
