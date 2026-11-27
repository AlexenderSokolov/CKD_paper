# CKD Round 01 · 材料审读总工作表（00_WORK_MAP）

> 交付物：D1（材料审读与"已有结论—待证明问题—证据文件—依赖关系"工作表）
> 生成时间：2026-11-25
> 输入：`CKD_Round01_DeepSeek_Offline_v2.zip`（上传件 SHA-256 `637f1e41…6cfb42c`，145,093 bytes，21 个文件）
> 解压副本：`pkg/`（只读使用；`paper/`、`tasks/`、`evidence/` 未做任何修改）
> 本文件本身不做 Task A/B/C 的推导，只做可追踪的材料地图。所有"审计侧算例"均标注为非结论。

**给后续 worker 的三句话**

1. 原稿 `paper/` 是符号与假设的唯一权威；`context/CLAIM_MAP.md`、`tasks/ROUND_01_FULL_SPEC.md` 中的研究建议**不是**已证明结论（README L36 明示）。
2. 本包存在**两个不同的 AR(2) 实验对象**（原稿命题 2 的未归一化 3-周期例，与旧 Fig.12 / Task B 的源归一化例子），混用会直接导致 Task B 结论错位。见 §2 的 V-09 与 §7 的 R-06。
3. `results/` 下所有交付物的**文件名、目录名、验证脚本名**以 `tasks/ROUND_01_FULL_SPEC.md` L19 / L36 / L51 为准，不要凭经验改写。

---

## 0. 阅读路径与状态总览

| 项 | 值 |
|---|---|
| 包内文件总数 | 21（TeX/Bib 8 + CSV 2 + MD 5 + TXT 1 + JSON 2 + PNG 1 + PY 2） |
| 已完整读取 | 21 / 21（PNG 为图像读取，非文本） |
| 无法读取 | 0 |
| 包内声明但**不存在**的文件 | 7 个 `data/*.json`（见 §9.2） |
| 是否修改 `paper/` | 否。编译测试只在 `build/` 的副本中进行 |
| 哈希核验 | `python verify_inputs.py` → `PASS: 18 fixed input files verified (SHA-256).` |

建议阅读顺序（与 README L18 一致，但补上本表）：
`README_START_HERE.md → START_PROMPT.txt → context/CLAIM_MAP.md → tasks/ROUND_01_FULL_SPEC.md → paper/ckd_two_lag_revised.tex → paper/sections/*.tex（按 01→04→appendix→geometry_rows）→ paper/references.bib → paper/data/*.csv → evidence/*`。

---

## 1. 文件审读清单

状态列：`已读-全文` / `已读-图像` / `已读-机器`（CSV/JSON 逐行解析）。哈希均为实测 SHA-256 前 16 位；`✓` 表示与 `input_manifest.sha256.json` 记录一致。

### 1.1 顶层与任务文件

| # | 路径 | 状态 | 规模 | 内容作用 | 关键位置 | 版本/哈希 | 审计备注 |
|---|---|---|---|---|---|---|---|
| 1 | `README_START_HERE.md` | 已读-全文 | 36 行 / 2,868 B | 包说明、三任务优先级、资料边界 | L3 版本；L9–11 任务 A/B/C；L13 状态标签要求；L17–21 启动顺序；L25 交接格式；L33–36 资料边界 | 文内版本 `2026-11-24 · v2 · 未投稿私密稿`；`2c9ea33d…` ✓ | L33 关于"8 个 TeX/Bib + 2 个 CSV、无生成脚本"的陈述经核**属实** |
| 2 | `START_PROMPT.txt` | 已读-全文 | 9 行 / 1,464 B | 代理行为准则（离线、不改原稿、不伪造） | L5 "绝不可把提示词里的目标当作事实"；L7 先 `verify_inputs.py` 后 `pack_results.py`；L9 反例与不伪造引用/日志 | `0da05b8e…` ✓ | 与 README 一致，无冲突 |
| 3 | `context/CLAIM_MAP.md` | 已读-全文 | 27 行 / 2,341 B | label → 原稿对象 → 本轮处理方式的映射；记号约定；研究现状标签 | L3–12 label 表；L14–21 基本记号（L17 `v_t^*` vs `v_t^ℓ`；L19 source 列向/row 行向；L20 "预测正确" vs "算子恢复"；L21 `source-normalized` 定义）；L23–27 状态标签（L26 两个候选） | `8f7af311…` ✓ | **L11 措辞与原稿冲突**，见 V-07；L26 的常数包内无出处，见 V-11 |
| 4 | `tasks/ROUND_01_FULL_SPEC.md` | 已读-全文 | 66 行 / 6,126 B | **唯一权威交付规范**（目录、文件名、验收标准） | L3 每目录五件套；L5 A 依据；L7–13 A 五步；L15 "不能声称任意未经校正的双头自动实现 raw row-softmax"；L17 250 词；L19 A 产出；L21 A 验收；L23–34 B；L36 B 产出；L38 B 验收；L40–51 C；L53 C 验收；L55–66 总结交接 | `76ddcb7e…` ✓ | 与 A/B/C 各段的文件名清单有轻微表述冲突，见 V-18 |

### 1.2 论文正文（`paper/`）

| # | 路径 | 状态 | 规模 | 内容作用 | 关键位置 | 版本/哈希 | 审计备注 |
|---|---|---|---|---|---|---|---|
| 5 | `paper/ckd_two_lag_revised.tex` | 已读-全文 | 59 行 / 2,511 B | 主文件：preamble、标题、摘要、`\input` 装配、参考文献、附录切换 | L11–12 `pdfauthor`/`pdftitle`；L18–22 定理环境；L38 `\title{…}\\`；L43–47 摘要；L49–58 `\input` 顺序 | `e1ebf93a…` ✓ | 见 V-04（标题/作者元数据不一致）、V-05（多余 `\\` 致编译中断） |
| 6 | `paper/sections/01_introduction.tex` | 已读-全文 | 60 行 / 2,499 B | 问题背景、CKD、二阶提升、两类归一化、伴随几何预告 | L6–13 式(1) AR(2)；L14–19 式(2) 提升；L22–28 未归一化拟合 `κ_t x_{t+1}`；L30–35 source normalization/Kaczmarz；L37–52 式(3) `C, G_τ`；L53–58 欧氏正交强制；L59–61 族与自核不变 | `a6de017b…` ✓ | L53 "Euclidean orthogonality … forces `A_1=0`" 是 `C^TC=I` 的推论，非 `G_τ` 命题，勿混 |
| 7 | `paper/sections/02_framework.tex` | 已读-全文 | 90 行 / 3,570 B | 符号体系、核、source 矩阵 `L`、direct/lifted CKD、`thm:equivalence`、双头注意力 `prop:attention` | L3–6 `p_t,z_t,y_t`；L8–17 式(4) `φ_t,κ_t,W_g`；L19–25 式(5) 两个核；L27–32 式(6) `L`；L34–45 式(7)(8)；L46–48 唯一性断言（无证明）；L50–62 **Theorem 1**；L63–66 `ℓ_s=log κ_s`；L68–73 式(10) score；L78–86 **Proposition 1**；L88–90 `L` 与 `\bar L` 同固定点 | `98b076b4…` ✓ | Proposition 1 无 proof 环境；其证明实质在 `app:attention`（构造说明，非形式证明） |
| 8 | `paper/sections/03_main_results.tex` | 已读-全文 | 142 行 / 5,952 B | 主结果：`lem:target`、AR(2) 反例、残差预算、有限阶推论、深度收敛、伴随等距、固定 τ 实现 | L4–20 **Lemma 1**（式 11）；L21–24 `c_t=1` vs `c_t=1/κ_t`；L26–36 **Proposition 2**（式 12）；L38–43 三个输入与 `κ`；L45–74 **Theorem 2**（式 13、14）；L76–88 **Corollary 1**（式 15）；L90–101 **Proposition 3**；L103–142 §3.2；L105–116 **Theorem 3**（式 16）；L118–121 `G_{1/2}` 例；L123–142 **Corollary 2**（式 17） | `8e0a2ae9…` ✓ | 命题编号见 §1.6 的编译实测；Theorem 2 隐含可实现性假设，见 R-25 |
| 9 | `paper/sections/04_numerical_illustration.tex` | 已读-全文 | 33 行 / 1,544 B | 数值插图（对 `normalization.csv` 作图） | L3–9 文字（"Proposition 2"、"Appendix A.4"、`7.2×10^{-15}`）；L11–31 图；L19–24 三个 `\addplot` 列名；L27–29 图注 `T=400` | `87631e84…` ✓ | 硬编码交叉引用，见 V-06；"numerical precision" 实为下溢到 1e-15，见 R-18 |
| 10 | `paper/sections/appendix_core.tex` | 已读-全文 | 142 行 / 5,811 B | 附录：双头 q/k/v、AR(2) 反例证明、伴随几何证明、实验协议、实现检查表 | L3–24 `app:attention`（L4–13 q/k/v；L14–19 两项和；L20–23 分母匹配）；L26–53 `app:counterexample`（L27–32 周期数据与对角；L34–43 恒等式；L45–53 极限）；L55–79 `app:geometry`（L56–57 特征值；L58–65 式(18)；L66–69 证明；L71–79 特征映射与 `B_Q`）；L81–97 `app:experiments`；L99–139 `app:implementation`（L110–125 表；L127–139 协议） | `ea5cd0c8…` ✓ | L117 `\input{sections/geometry_rows}` 在 table 内、`\geometryrows` 在 tabular 内，结构正确 |
| 11 | `paper/sections/geometry_rows.tex` | 已读-全文 | 5 行 / 334 B | `\geometryrows` 宏：Table 1 三行数值 | L2–4 三行 `τ=0.2/0.4/0.7` | `18a92259…` ✓ | 与 `paper/data/geometry.csv` 一致（四舍五入） |
| 12 | `paper/references.bib` | 已读-全文 | 333 行 / 11,449 B | 40 条文献 | 仅 5 条被引用：`sander2024autoregressive`(L79)、`sander2025universality`(L1)、`kaczmarz1937approximate`(L119)、`haller2005kaczmarz`(L151)、`zou2026kaczmarzlinearattention`(L315) | `a8a7f363…` ✓ | 35 条未被引用；本轮**不判断文献真实性/新颖性**（任务禁止） |

### 1.3 数据

| # | 路径 | 状态 | 规模 | 内容作用 | 关键位置 | 版本/哈希 | 审计备注 |
|---|---|---|---|---|---|---|---|
| 13 | `paper/data/normalization.csv` | 已读-机器 | 401 行（表头 + 400 数据）/ 38,086 B | 原稿 Fig.1 三条曲线数据 | 列：`t, raw_residual, source_residual, metric_residual, raw_abs_plot, source_abs_plot, metric_abs_plot`；`t=1..400` | `16aae90b…` ✓ | **可精确复现**（400 步 FP64 重建：raw/source 逐位相同，metric 最大差 8.9e-16，见 §8.1），但包内无生成脚本；`metric` 列需猜测为白化坐标下的规则，见 V-15 |
| 14 | `paper/data/geometry.csv` | 已读-机器 | 4 行（表头 + 3）/ 415 B | 原稿 Table 1 数据 | 列：`tau,isometry_defect,energy_defect,projection_error,head_error,depth_error`；3 行 | `a17e656f…` ✓ | 只有 3 个**聚合最大值**；文本称"16 prompts per τ"，逐 prompt 数据与种子输出**未提供**，见 V-13 |

### 1.4 历史实验证据（`evidence/`）

| # | 路径 | 状态 | 规模 | 内容作用 | 关键位置 | 版本/哈希 | 审计备注 |
|---|---|---|---|---|---|---|---|
| 15 | `evidence/fig12_residual_operator_summary.json` | 已读-机器 | 60 行 / 1,997 B | 旧 Fig.12 的两个案例汇总（非本轮论文） | L2–10 acceptance；L11–46 cases（L12–28 `degenerate_coverage`，L29–45 `persistent_coverage`）；L47–50 config（`T=400, block_size=6`）；L51–57 定义 | schema `ar2.residual-operator-diagnostic.v1`；`3e2a8044…` ✓ | 未记录递推式、初值、`W_*`、算法伪码 → 复现需反推，见 V-08 / V-10 |
| 16 | `evidence/fig12_original_old.png` | 已读-图像 | 2123×804 RGBA / 117,135 B | 旧 Fig.12 三联图 | (a) 累计预算 `B_t`；(b) observed-subspace 误差 `E_t`；(c) `1-‖Π_t‖₂` | PNG 元数据：Matplotlib 3.10.0，dpi 300；`bff384d0…` ✓ | 只有图，无原始序列；图中数值与 #15 一致（2.000/1.243；0.000/0.487；1.000/0.092） |
| 17 | `evidence/old_claim_evidence_index.md` | 已读-全文 | 77 行 / 7,734 B | 旧项目"主张—证据"索引（R1-1…R2-11） | L5–9 A/B/C 证据等级定义；L13–21 第一轮；L25–37 第二轮；L41–63 优先级；L67–77 "排雷"句式 | `28606770…` ✓ | **大部分条目属于另一个项目**（三分量 Product CKD / KRR / benchmark），与本稿无关；仅 R1-2（L16）与 Fig.12 直接相关，见 R-22 |

### 1.5 工具与模板

| # | 路径 | 状态 | 规模 | 内容作用 | 关键位置 | 版本/哈希 | 审计备注 |
|---|---|---|---|---|---|---|---|
| 18 | `input_manifest.sha256.json` | 已读-机器 | 23 行 / 2,049 B | 18 个文件的哈希清单 | L2 `created_utc`；L3 `source_zip_sha256`；L4–22 文件表 | `8edf29a7…` | `source_zip_sha256=e89ee07b…` **与实际 zip 不符**，见 V-01；未收录 3 个文件，见 V-02 |
| 19 | `verify_inputs.py` | 已读-全文 | 13 行 / 553 B | 校验 18 个固定输入 | L4–10 逐文件 SHA-256；L11–13 通过/失败 | `6bd0141f…` | 运行结果 `PASS` |
| 20 | `pack_results.py` | 已读-全文 | 15 行 / 903 B | 打包 `results/` → `CKD_R01_RESULTS.zip` | L5 要求 `results/ROUND_01_REPORT.md` 存在；L8–9 文件数上限 400；L10–13 生成 `results_manifest.json`；L14 `testzip` 断言 | `f2cdd98e…` | 输出在**包根目录**，不在 `results/` 内 |
| 21 | `templates/ROUND_01_REPORT_TEMPLATE.md` | 已读-全文 | 37 行 / 864 B | 交接报告骨架 | L3–7 输入审计；L9–14 状态表；L16–31 A/B/C 详表；L33–37 候选段落/冲突/问题 | `98525b3f…` ✓ | 与 spec L57–64 的结构一致，可并用 |

### 1.6 编译实测（只在 `build/` 副本，未动 `paper/`）

| 操作 | 结果 |
|---|---|
| 原样 `pdflatex` | **失败**：`! LaTeX Error: There's no line here to end.`（`paper/ckd_two_lag_revised.tex` L38 的 `\title{…}\\`），`no output PDF file produced`。**这是唯一阻断编译的错误** |
| 仅去掉该 `\\` | 通过；只有 `LaTeX Warning: No \author given.`（标题页无作者），无 error |
| 去掉 `\\` + 补 `\author{…}`（仅为排版完整） | 通过；`pdflatex → bibtex → pdflatex ×2` 得到 **7 页 PDF**，0 error，0 undefined citation，无 overfull 警告 |
| 渲染后的编号体系 | Theorem 1 = `thm:equivalence`；Lemma 1 = `lem:target`；Theorem 2 = `thm:budget`；Theorem 3 = `thm:geometry`；Proposition 1 = `prop:attention`；Proposition 2 = `prop:counterexample`；Proposition 3 = `prop:depth`；Corollary 1 = `cor:porder`；Corollary 2 = `cor:fixedtau` |

> 该编号与 `04_numerical_illustration.tex` L3 的 "Proposition~2"、`ROUND_01_FULL_SPEC.md` L38 的 "Theorem 2" 一致。**若后续在正文插入新命题，这些硬编码引用会错位**（V-06）。

---

## 2. 版本、完整性与矛盾审计（逐条）

> 先给结论：包内**没有重名文件**（21 个路径互不相同），也没有同一路径的两个版本；下面的问题集中在"同一数据的多处副本"、"说明与正文不一致"、"历史数据缺元信息"三类。

| ID | 类型 | 位置 | 事实 | 影响 / 处理建议 |
|---|---|---|---|---|
| **V-01** | 版本冲突 | `input_manifest.sha256.json` L3 vs 实际 zip | manifest 记 `source_zip_sha256 = e89ee07bc40dde83684963a0e956e1d05034cde2fedfd24ecdeaab935623b0ab`；上传件实测 `637f1e415d5a3dd09a52860b987fbceeda2884b1f47409a5e90f9d9636cfb42c` | 容器不同、内容相同：18 个被收录文件逐一匹配。判定为**重新打包**（非内容篡改）。报告中应写"内容哈希全通过，容器哈希不匹配" |
| **V-02** | 覆盖缺口 | manifest L4–22 | 未收录 `verify_inputs.py`、`pack_results.py`、`input_manifest.sha256.json` 自身 | 三个文件无哈希保护；打包/校验脚本可被替换而不被发现。worker 应自行记录其哈希（见 §1.5） |
| **V-03** | 打包痕迹 | zip 内 mtime | `paper/**` 全部为 `2026-11-24 15:44:26`；其余为 `15:49:08` | 与"论文源码以原始字节保存、其余后加"的叙述一致；也解释了 V-01 |
| **V-04** | 元数据不一致 | 主文件 L11–12 vs L38 | `pdftitle = "Causal Kernel Descent for Two-Lag Prediction: Residual Convergence and Companion Geometry"`，`\title = "Causal Kernel Descent for Finite-Order Linear Recurrences"`；`pdfauthor` 列三人，但正文**无 `\author`** | 实测：去掉 L38 的 `\\` 后仍可编译，仅 `LaTeX Warning: No \author given.`，标题页无作者（PDF 元数据里却有）。属"元数据/正文不一致"，不是编译错误。**不要据此改 paper/**，只在 `paper_candidate.md` 提建议 |
| **V-05** | 编译阻断 | 主文件 L38 | `\title{…}}\\` 末尾多余 `\\` | 原样不可编译（已验证）。README L34 已预告；修法：仅在**工作副本**删除。任何候选段落都不得回写 `paper/` |
| **V-06** | 交叉引用脆弱 | `04…tex` L3, L9；`appendix_core.tex` L9 附近 | 硬编码 "Proposition~2"、"Appendix~A.4" | 插入/删除命题即错位。候选段落应改用 `\ref{}` |
| **V-07** | 说明互相矛盾 | `CLAIM_MAP.md` L11 vs `02…tex` L88–90、`03…tex` L100 | CLAIM_MAP 写 `prop:depth` "`A=L` 和 row-softmax 保证**不同**"；原稿两处明写 `L` 与 `\bar L` **有相同固定点** | 疑为笔误（"保证不同"或指"两者的深度收敛论证不同"）。**以原稿为准**：同固定点，`0<η<2` 均收敛。A worker 需在 `statement.md` 里明确写"同固定点" |
| **V-08** | 路径/命名不符 | `old_claim_evidence_index.md` L16 vs 包内文件 | 索引引用 `data/residual_operator_summary.json`；包内实际为 `evidence/fig12_residual_operator_summary.json`（且无 `data/` 目录） | 同一对象的**改名迁移**；引用旧索引时必须换算路径 |
| **V-09** | 对象混淆（最重要） | `03…tex` L26–36 vs `ROUND_01_FULL_SPEC.md` L25–34 | **两个不同实验**：(i) 原稿命题 2：`x_{t+1}=-x_t-x_{t-1}`、`x_0=1,x_1=2`、**未归一化**线性核，残差 → `9/7`；(ii) Task B / 旧 Fig.12：`x_{t+1}=(6/5)x_t-(1/5)x_{t-1}`、`x_0=3/10,x_1=1`、**源归一化**，残差 → 0 而算子误差 → 0.487 | Task B 的对象是 (ii)，不是 (i)。README L9 说"将旧 Fig.12 的'残差趋零但算子不恢复'升级为命题"，与 (i) 的"残差 9/7 不趋零"是**互补的两个现象**。任何把 `9/7` 写进 Task B 主结论的段落都是错的 |
| **V-10** | 历史数据不可完整复现 | `fig12_…json` | 未记录：递推系数、初值、`W_*`、更新顺序、`updates=399` 与 `T=400` 的索引约定、"block" 的定义（`block_size=6`） | 已通过反推确认 (ii) 的配置可 16 位精确复现（§8.2）；`persistent_coverage` 的递推只能猜（§8.3）。**Task B 不得引用未复现的字段** |
| **V-11** | 常数无出处 | `CLAIM_MAP.md` L26；`ROUND_01_FULL_SPEC.md` L31 | `364/(545√2)` 在包内**只出现这两处**，无推导、无脚本、无数据文件 | 属"本轮候选"，不是历史事实，更不是原稿结论。B worker 必须独立证明或给出反例（spec L31 已如此要求） |
| **V-12** | 索引约定 | `fig12_…json` L27, L44 | `updates = 399` 而 `T = 400` | 可能是"400 个预测位置、399 次更新"（首个位置仅初始化），也可能是 `t=0..399`。B 的"对所有 `t≥1`"必须先固定 t 的起点，否则下界命题的量化域含糊 |
| **V-13** | 数据粒度不足 | `geometry.csv` vs `appendix_core.tex` L112–114、L127–131 | 表格称"16 prompts per τ"，CSV 只有 3 行聚合最大值；无逐 prompt 值、无 RNG 中间态 | 只能支持"报告的最大偏差"这一陈述；不能重算方差/失败率。C worker 若需统计，必须按 spec L49 自行重建 |
| **V-14** | 生成链缺失 | 全包 | 无任何生成 `normalization.csv` / `geometry.csv` / Fig.12 JSON/PNG 的脚本（README L33 明示） | 所有数值只能"重写脚本再比对"，不能"重跑原脚本"。报告中不得写"复现原实验流程"，只能写"按文本描述重建并比对" |
| **V-15** | 规则欠定义 | `appendix_core.tex` L92–93；`normalization.csv` `metric_*` 列 | "metric control applies the latter rule to `Rp_t` with `R^TR=G_{1/2}`" —— `R` 未给出具体矩阵，`G_{1/2}` 的平方根不唯一 | 按白化坐标（对 `Rp_t` 做未归一化 Kaczmarz）重建可 1e-15 匹配（§8.1）；但若按其它读法（如直接在原坐标用 `G` 计内积）结果不同。B/A worker 引用该列时须声明所采用的读法 |
| **V-16** | 结论强于证明 | `03…tex` L123–142 | Corollary 2 断言"存在 prepared-token 注意力构造，其参数只依赖 `(d,τ)` 不依赖 `Q`"，但附录 `app:geometry` L71–79 只给出特征映射与 `B_Q` 的有限范数，**没有给出该构造及其误差界** | 属"要点式论证"，不是完整证明。C worker 应把它当**待补证明的断言**（spec L46 也要求"形式化"） |
| **V-17** | 假设隐含 | `03…tex` L45–47 | Theorem 2 只假设 `W_g` HS，但恒等式需要 `y_t = W_g φ_t`（目标可实现）与 `κ_t>0` | 原稿未明写。B 的线性 AR(2) 满足（`W_*=(6/5,-1/5)`、`κ_t>0`），但引用定理时必须补全假设，见 R-25 |
| **V-18** | 规范表述冲突 | `ROUND_01_FULL_SPEC.md` L3 vs L19/L36/L51 | L3 要求"每个工作目录都交付 statement/proof/checks.py 或 verify_*.py/results.json/limitations.md"；各任务段落又给出不同脚本名（A `checks.py`；B `verify_exact.py`+`verify_numeric.py`；C `check_blocks.py`） | **以各任务段落为准**（更具体）。即 A 用 `checks.py`，B 用两个 verify，C 用 `check_blocks.py`；五件套其余相同 |
| **V-19** | 命名空间混淆 | `old_claim_evidence_index.md` L5–9 | 旧索引的 A/B/C 是"identity / reviewed empirical / descriptive systems"证据等级 | 与本任务的"原稿结论 / 本轮候选 / 历史数据"三层级**同名不同义**。见 R-21 |
| **V-20** | 版本单一 | 全包 | 无第二版正文、无 diff、无 git 记录；仅 README 标 `v2` | 无法做"版本间差异审计"；若发现原稿内部矛盾，只能就地记录，不能回溯修改历史 |
| **V-21** | 同数据多副本 | `geometry.csv` ↔ `geometry_rows.tex`；`normalization.csv` 的 `*_residual` ↔ `*_abs_plot` | Table 1 的 3 行数值在 CSV 与 TeX 宏中各存一份（仅四舍五入差异）；Fig.1 的每列残差又存了绝对值副本 | 修改任一处必须同步另一处；报告数值时须说明取自哪一份。`*_abs_plot` 中的 `1e-15` 是**绘图底**，不是测量值 |

---

## 3. 三种证据层级（显式分栏）

> 规则：**L1 可以写"原稿已证"；L2 只能写"候选/待证"；L3 只能写"历史有限实验的观测"。三层强度依次递减，禁止互相升格。**
> 判定标准：L1 = `paper/` 内有定理/命题/引理环境**且**给出证明或明确论证；L2 = 只出现在 `tasks/`、`context/` 或作为"候选/若成立"出现；L3 = 只存在于 `evidence/` 的一次性数值产物。

### 3.1 L1 原稿已有结论（可引用为"原稿定理 X"）

| 编号 | 环境 | 陈述（压缩） | 定位 | 证明位置与强度 | 依赖 |
|---|---|---|---|---|---|
| L1-01 | Theorem 1 | 相同权重/步长/深度、`v_t^0=Π_xu_t^0` 时，direct 与 lifted CKD 逐层相等：`v_t^ℓ=Π_xu_t^ℓ` | `02…tex` L50–62，式(9) | 同处 L59–62，**完整**（一行归纳） | 式(7)(8) |
| L1-02 | Proposition 1 | 在 exact prepared tokens 上，两个 unnormalized 指数头（score 式(10)）实现一步 CKD 且 `A=L`；行 softmax 下，shifted 头加一个零分数零值边界源可匹配两分母，实现 `\bar L` | `02…tex` L78–86 | **无 proof 环境**；实质论证在 `app:attention`（L3–24），为**构造说明**（给出 q/k/v 与两项和），未形式化验证 | 式(6)(10)；`h̃_{t,t}=0` |
| L1-03 | Lemma 1 | `A_{t,s}=1_{s≤t}d_tK_2(p_t,p_s)c_s`，`d_t,c_t>0` 时固定点满足 `v_t^*=W_{t-1}φ_t/(κ_tc_t)`、`h_t=κ_tc_ty_t`、`W_t=W_{t-1}+(h_t-W_{t-1}φ_t)φ_t^*/κ_t` | `03…tex` L4–20，式(11) | 同处 L16–20，**完整**（三角方程 + 相减） | `κ_t>0`；固定点存在唯一（见 L1-07） |
| L1-04 | Proposition 2 | `x_0=1,x_1=2,x_{t+1}=-x_t-x_{t-1}`，未归一化线性核、`η=1/13`：每个固定前缀深度迭代收敛，且 `4r_{3m+2}+10r_{3m+3}=18`、`r_t→9/7` | `03…tex` L26–36，式(12) | 正文无 proof；`app:counterexample` L26–53 给出：对角 `8/13,0,3/13` → 谱半径<1；`a+b+c=0` → 恒等式；`‖P_3P_2P_1‖≤4/√65<1` → 仿射压缩 → 周期稳态 `14ρ=18` | 式(11)；三个输入 `(2,1),(-3,2),(1,-3)`、`κ=5,13,10` |
| L1-05 | Theorem 2 | `W_g` HS 时，`A=L` 的固定点满足对任意 `N`：`Σ_{t≤N}‖y_t-v_t^*‖²/κ_t = ‖W_g‖²_HS - ‖W_g-W_N‖²_HS ≤ ‖W_g‖²_HS`；若 `κ_t≤κ_max` 则 `Σ‖y_t-v_t^*‖² ≤ κ_max‖W_g‖²` 且 `‖y_t-v_t^*‖→0` | `03…tex` L45–74，式(13)(14) | 同处 L63–74，**完整**（`E_t=E_{t-1}P_t`，望远镜求和） | 式(11) with `c=1/κ`；隐式 `y_t=W_gφ_t`（V-17） |
| L1-06 | Corollary 1 | `x_{t+1}=Σ_{j≤p}A_jx_{t-j+1}`，`sup‖ζ_t‖≤R`，核 `K=1+ζ^Tξ`，source-normalized：`Σ‖y_t-v_t^*‖² ≤ (1+R²)Σ‖A_j‖²_F` | `03…tex` L76–88，式(15) | L87–88 一句归约，**要点式**（仿射特征 `(1,ζ)`、表示矩阵 `(0,B)`、`κ≤1+R²`） | L1-05 |
| L1-07 | Proposition 3 | 前缀长 `T`，`A` 下三角正对角，`max_t \|1-ηA_tt\| < 1` → 深度迭代收敛到唯一固定点；`A=L` 时 `0<η<2` 足够，`η=1` 时 `n≥T` 层即达固定点 | `03…tex` L90–101 | L96–101，**要点式**（误差 `(I-ηA)^n`；`η=1` 时严格下三角幂零） | 矩阵 `A` 正对角 |
| L1-08 | Theorem 3 | `C^TG_τC=G_τ ⇔ A_2∈O(d), A_1=τ(A_2-I_d)`，`τ∈(-1,1)` | `03…tex` L105–116，式(16) | `app:geometry` L55–69，**完整**（式(18) 分块 + 两向代入） | `G_τ=[[I,τI],[τI,I]]` |
| L1-09 | Corollary 2 | 固定 `d, 0<\|τ\|<1`，`A_2=Q∈O(d)`、`A_1=τ(Q-I)`，按 `s_τ` 归一化后，存在参数只依赖 `(d,τ)` 的 prepared-token 注意力构造，`η=1` 时 `‖v_T^{(T)}-\bar x_{T+1}‖→0` | `03…tex` L123–142，式(17) | L137–142 一句拼接（`G_τ`-单位 → 自核 `e` → 有限范数表示 → L1-05/01/07），**要点式，且构造本身未给出**（V-16） | L1-08, L1-05, L1-02, L1-07 |
| L1-10 | （正文断言，无环境） | "`L` 与 `\bar L` 有相同固定点，因为正的行缩放不改变三角固定点方程" | `02…tex` L88–90；`03…tex` L100 | 无证明；一句话理由 | L1-03 的三角结构 |

> **L1 内部强度排序（B/A worker 必读）**：完整证明 = L1-01, L1-03, L1-05, L1-08；要点式论证 = L1-06, L1-07, L1-09；构造说明 = L1-02；无证明断言 = L1-10。**只有前四个可以直接写"原稿已证明"**；其余引用时应写"原稿声明（证明为要点式）"。

### 3.2 L2 本轮候选命题（**均未证明，禁止写成结论**）

| 编号 | 候选陈述 | 出处 | 对应子问题 | 当前状态 |
|---|---|---|---|---|
| L2-01 | 四格（raw / row(raw) / source / row(source)）在同一核、特征、输入、深度初始化下的两组固定点配对恒等式；并给出 `2×2` 或 `3×3` 有限深度不相等例 | spec L12 | A-2 | 候选（原稿只覆盖 `L` 与 `\bar L` 两格） |
| L2-02 | 两头 softmax 分母匹配的**充要条件**；未校正时 BOS 常数分数不能匹配变化的 self score | spec L13；`app:attention` L20–23 只给充分方向 | A-3 | 候选（原稿只给"因为 `h̃_{t,t}=0` 所以相等"） |
| L2-03 | 核含非正元素（如 `p^Tq`）时不能称 softmax；实现对象是核矩阵而非指数分数 | spec L14 | A-4 | 候选 |
| L2-04 | `x_t=1.175-0.875·(1/5)^t` 的显式解、有界非零、前两个 pair 满秩 | spec L29 | B-1 | 候选（简单但须独立写） |
| L2-05 | `E_t=W_*-W_t` 的矩阵积形式；`r_t→0`；归一化能量账本 | spec L30 | B-2 | 候选 |
| L2-06 | `‖E_t‖₂ ≥ 364/(545√2) > 0` 对所有 `t≥1` | spec L31；CLAIM_MAP L26 | B-3 | **候选，无出处**（V-11） |
| L2-07 | 冻结最终估计后回查最早 pair 的预测误差；是否存在同系统不同初值方向上的错误预测 | spec L33 | B-4 | 候选 |
| L2-08 | 推广到 `x_t=c-bρ^t`（`c>b>0,0<ρ<1`）的最小可证范围 | spec L34 | B-5 | 候选，允许 `conditional` |
| L2-09 | `C^TC=I_d` 的充要条件为 `A_1=0, A_2∈O(d)`；困难来自额外几何假设而非 state lifting | spec L44 | C-1 | 候选（`⇒` 方向是两行代数，但须完整写） |
| L2-10 | `B_QG_τ^{-1}B_Q^T = I/(1-τ²)` | spec L47；CLAIM_MAP L26 | C-4 | 候选 |
| L2-11 | 由此得到的"整族统一误差预算"（含 `β`、初始能量 `s`、输出缩放、维度） | spec L47 | C-4 | 候选；`β`、`s` 在原稿中**无定义** |
| L2-12 | 指数核自核沿轨道变为常数 `e^β`；`R=G_τ^{1/2}` 白化与轨道能量守恒 | spec L46；原稿 `app:geometry` L71–79 只给 `e` | C-3 | 候选（`β` 记号与 `e` 的关系未定） |

### 3.3 L3 历史实验数据（**只能写"某次有限运行的观测"**）

| 编号 | 数据 | 内容 | 能支持的最强陈述 | 不能支持 |
|---|---|---|---|---|
| L3-01 | `fig12_…json` `degenerate_coverage` | `updates=399`、`final_residual=0.0`、`final_operator_error=0.48714882446493774`、`final_cumulative_budget=1.2426860228224292`、`theoretical_budget=1.48`、`observed_subspace_rank=2`、`final_block_min_eigenvalue=0.0`、`projection_product_coverage=0.0918` | "在该次 400 位置的源归一化运行中，末端残差为 0 而算子误差为 0.4871" | 任何"定理已证/已反驳"；任何"对所有初值"；任何"该常数即下界" |
| L3-02 | `fig12_…json` `persistent_coverage` | `final_residual=0.0`、`final_operator_error=0.0`、`final_operator_estimate=[1.0,-1.0]`、`final_cumulative_budget=2.0`、`final_block_min_eigenvalue=2.209` | "另一次运行中残差与算子误差同为 0"（对照组） | 同上；且递推式未记录（§8.3 反推） |
| L3-03 | `fig12_original_old.png` | 三面板曲线；末端标注 2.000/1.243、0.000/0.487、1.000/0.092 | 视觉一致性（与 L3-01/02 相符） | 曲线形状的定量读数（"不要从图里读数字"） |
| L3-04 | `old_claim_evidence_index.md` R1-2（L16） | "residual budget 有限不保证 operator recovery"；等级 A/B；"两条预注册确定性轨迹" | 该主张的**定性方向**在旧项目中被接受 | "full infinite-dimensional theorem is experimentally proved/refuted"（该索引 L16 自己列为禁止扩大） |
| L3-05 | `paper/data/normalization.csv` | 400 行三条残差序列 | 原稿 Fig.1 的**绘制数据**（属原稿数值插图，不是历史包） | 精确"零"（下溢，见 R-18）；任何 Task B 结论 |
| L3-06 | `paper/data/geometry.csv` | 3 行 × 5 列最大偏差 | 原稿 Table 1 的**汇总值** | 逐 prompt 复算、方差、失败率 |

> **层级纪律**：L3-01 的 `0.4871488…` 与 L2-06 的 `364/(545√2)=0.4722694…` 关系是"观测值 ≥ 候选常数"，**不构成候选的证明**，也不构成"候选是紧的"的证据（§8.4）。

---

## 4. 主工作表：已有结论 — 待证明问题 — 证据与文件 — 依赖关系

### 4.1 已有结论（L1）及其下游用途

| 已有结论 | 精确编号 | 证据文件 | 被谁使用 | 备注 |
|---|---|---|---|---|
| direct = lifted | Thm 1 (`thm:equivalence`) | `02…tex` L50–62 | A（背景，不重复主张）、C（`cor:fixedtau` 的 lifting 合法性） | CLAIM_MAP L5 明示"作为背景，不重复主张为本轮新成果" |
| 固定点隐含目标 | Lemma 1 (`lem:target`) | `03…tex` L4–20 | A-1（独立复推）、A-2（四格）、B-2（能量账本）、C-4 | 整轮的地基；`c_t=1` → raw，`c_t=1/κ` → source（原稿 L21–22 明写） |
| 双头实现 | Prop 1 (`prop:attention`) + `app:attention` | `02…tex` L78–86；`appendix_core.tex` L3–24 | A-3、C-2/C-4（`cor:fixedtau` 依赖它"实现更新"） | 只覆盖 `L` 与 `\bar L` **两格**；无 proof 环境 |
| AR(2) 反例 | Prop 2 (`prop:counterexample`) | `03…tex` L26–36；`appendix_core.tex` L26–53 | B（**对照**，不是 B 的对象）、04 图 | `9/7` 属**未归一化**现象；不可移植到不同核（CLAIM_MAP L8） |
| 残差预算 | Thm 2 (`thm:budget`) | `03…tex` L45–74 | B-2（解释为何仍成立）、C-1/C-4、C-2 | 只给"残差→0"，**不给**算子恢复（CLAIM_MAP L20、L27） |
| 有限阶预算 | Cor 1 (`cor:porder`) | `03…tex` L76–88 | 背景；与 B/C 的"仿射核 vs 齐次核"区分（CLAIM_MAP L10） | `K=1+ζ^Tξ` 是仿射核，不是 `p^Tq` |
| 深度收敛 | Prop 3 (`prop:depth`) | `03…tex` L90–101 | A（固定点 ≠ 有限层结果）、C-2 | 固定前缀、`A` 下三角正对角 |
| 伴随等距 | Thm 3 (`thm:geometry`) | `03…tex` L105–116；`appendix_core.tex` L55–69 | C-1/C-2/C-3 | 纯代数，可独立复核 |
| 固定 τ 实现 | Cor 2 (`cor:fixedtau`) | `03…tex` L123–142 | C-2/C-4/C-5 | 构造未给出（V-16） |
| `L` 与 `\bar L` 同固定点 | （无环境断言） | `02…tex` L88–90；`03…tex` L100 | A-2（row(source) 与 source 同固定点） | 需 A worker 给出一行证明（正行缩放） |

### 4.2 待证明问题（L2）→ 任务子项 → 证据 → 依赖

| 问题 | Task/子项 | 精确陈述（须证明的形态） | 依赖的 L1 | 可用 L3 | 交付文件 |
|---|---|---|---|---|---|
| Q-A1 | A-1 | 从 `A_{t,s}=1_{s≤t}d_tK(p_t,p_s)c_s`、`d_t,c_t>0` 出发，写出长度 `T` 前缀的完整三角方程，导出式(11) 的 `v_t^*,h_t,W_t`；标明下标范围、`W_0=0`、对角正性 `κ_tc_td_t>0` | L1-03（仅作对照，须独立推） | — | `A_normalization/proof.md` |
| Q-A2 | A-2 | 四格矩阵 `A∈{raw,row(raw),source,row(source)}` 的固定点配对恒等式（两组）；`2×2`/`3×3` 有限深度反例（解析求解，非模拟打印） | L1-03, L1-10 | — | `A_normalization/checks.py` + `results.json` |
| Q-A3 | A-3 | 两头 score/value/mask/BOS 的完整清单；softmax 分母匹配的充要条件；未校正时 BOS 常数分数 vs 变化的 `κ_t` 的失配 | L1-02 | — | `A_normalization/proof.md` §3 |
| Q-A4 | A-4 | 核有负元素时"softmax"称谓不成立；实现对象是 `exp(score)` 而非 `K(p,q)`；对 `p^Tq` 给出具体负值例 | L1-02, L1-04（`A` 非对角可负） | — | `A_normalization/limitations.md` |
| Q-A5 | A-5 | ≤250 词英文段落，标 `candidate only` | Q-A1…A4 | — | `A_normalization/paper_candidate.md` |
| Q-B1 | B-1 | `x_t=1.175-0.875·(1/5)^t`；有界 `0.3≤x_t<1.175`；恒非零；`p_1=(1,3/10)`、`p_2=(57/50,1)` 线性无关（`det≠0`） | 无（初等） | L3-01（仅对照） | `B_operator_gap/verify_exact.py` |
| Q-B2 | B-2 | `E_t=W_*-W_t=E_0∏(I-p_sp_s^T/‖p_s‖²)`；`r_t=E_{t-1}p_t`；`Σ_{t≤N}r_t²/‖p_t‖²=‖E_0‖²-‖E_N‖²`；`r_t→0` | L1-03 (c=1/κ), L1-05 | L3-01 的 1.2427/1.48 | `proof.md`；`verify_numeric.py` |
| Q-B3 | B-3 | `‖E_t‖₂ ≥ 364/(545√2)` 对所有 `t≥1`；若常数/时序有误，给修正命题与最小反例 | Q-B2 | L3-01 的 0.4871（仅作 sanity） | `proof.md` §3；`results.json` |
| Q-B4 | B-4 | 冻结 `W_T` 后回查 `t=1,2` 的预测误差；构造/排除"同系统不同初值方向上的错误预测" | Q-B2 | — | `proof.md` §4 |
| Q-B5 | B-5 | `x_t=c-bρ^t` 的最小可证范围（可能 `conditional`） | Q-B1, Q-B2 | — | `limitations.md` |
| Q-B6 | B-6 | 解释 Thm 2 为何仍成立（`κ_t` 有界：`κ_t→2·1.175²≈2.76`）；标注该 AR(2) **不在** Thm 3 族内（`\|A_2\|=1/5≠1`） | L1-05, L1-08 | — | `statement.md` §范围 |
| Q-C1 | C-1 | `C^TC=I_{2d} ⇔ A_1=0, A_2∈O(d)`，含完整分块与维数 | L1-08（对照） | — | `C_shared_geometry/proof.md` §1 |
| Q-C2 | C-2 | `C^TG_τC=G_τ ⇔ A_2=Q∈O(d), A_1=τ(Q-I)`；固定 `(τ,d)`、`Q` 可变；初始状态范围；`τ→±1` 的退化 | L1-08 | — | `proof.md` §2 |
| Q-C3 | C-3 | `G_τ` 的和差能量分解；`R=G_τ^{1/2}` 白化；轨道能量守恒；自核常数（原稿 `e`，候选 `e^β`） | L1-08, `app:geometry` L71–79 | — | `proof.md` §3 |
| Q-C4 | C-4 | `B_QG_τ^{-1}B_Q^T=I/(1-τ²)`；据此用 HS 表示得整族上界，列全 `β/s/输出缩放/维度` 限制 | Q-C3, L1-05 | — | `proof.md` §4 |
| Q-C5 | C-5 | 与经典正交 Kaczmarz / 坐标变换的差别（不宣称新最优率） | Q-C4 | — | `paper_candidate.md` |
| Q-C6 | C-6 | `d∈{1,2,4}`、`τ∈{-0.7,0,0.4,0.7}` 的矩阵构造与残差记录（sanity only） | Q-C1…C4 | — | `check_blocks.py` + `results.json` |

### 4.3 依赖关系（执行顺序）

```
                         ┌──────────────────────────────┐
   (输入核验) verify_inputs.py ──► 18/18 PASS
                         └──────────────┬───────────────┘
                                        ▼
  L1-03 Lemma 1 ──┬──► Q-A1 ──► Q-A2 ──► Q-A3 ──► Q-A4 ──► Q-A5
                  │              ▲
  L1-02 Prop 1 ───┘              │ (A-3 需要 A-2 的 L 与 \bar L)
  L1-07 Prop 3 ──────────────────┘

  L1-03/L1-05 ──► Q-B2 ──► Q-B3 ──► Q-B4
                    │
                    ├──► Q-B1（轨迹，先行）
                    └──► Q-B5（推广，可 conditional）

  L1-08 Thm 3 ──► Q-C1 ──► Q-C2 ──► Q-C3 ──► Q-C4 ──► Q-C5
                                                │
  L1-05 Thm 2 ─────────────────────────────────┘
  L1-02 Prop 1 + L1-07 Prop 3 ──►（C-2 的实现性论证）
  Q-C6 依赖 Q-C1…C4（仅 sanity）

  A/B/C 全部 ──► ROUND_01_REPORT.md ──► pack_results.py ──► CKD_R01_RESULTS.zip
```

**硬依赖（缺一不可）**
1. `Q-A1 → Q-A2 → Q-A3`：四格必须先有固定点公式，双头才有对象可比。
2. `Q-B1 → Q-B2 → Q-B3`：没有显式轨迹与 `E_t` 乘积，下界无从谈起。
3. `Q-C2 → Q-C3 → Q-C4`：没有等距族与白化，`B_Q` 恒等式与族预算无法陈述。
4. `Q-C4` 与 `Q-C2` 都依赖 `L1-05`（Thm 2）才能从"代数恒等式"升到"误差预算"。
5. `ROUND_01_REPORT.md` 必须在 A/B/C 之后；`pack_results.py` 必须在报告存在后（否则 L5 直接退出）。

**软依赖 / 可并行**
- A 与 B 完全独立（不同核、不同归一化、不同现象）。
- C-1 是纯代数，可与 A/B 并行；C-4 要等 C-2/C-3。
- C 未完成**不阻碍** A/B 交接（spec L53）。

---

## 5. `results/` 目标目录树（按 `ROUND_01_FULL_SPEC` 实际约定）

```
<包根>/                                   ← 与 paper/ tasks/ evidence/ 同级（pack_results.py L4 假定）
├── paper/  tasks/  evidence/  context/  templates/  inputs…   （只读，不得改）
├── verify_inputs.py                       （只读）
├── pack_results.py                        （只读；输出 CKD_R01_RESULTS.zip 到包根）
├── results/
│   ├── 00_WORK_MAP.md                     ← 本文件（D1 交付，spec 未定义，由本轮任务追加）
│   ├── 00_SOURCE_AUDIT.csv                ← 机器可读文件清单（同上）
│   ├── 00_audit_checks.py                 ← 本文件的数值核对脚本（只读输入，不写 pkg/）
│   ├── 00_audit_checks.json               ← 上一脚本的输出快照（§8 的机器可读版）
│   │
│   ├── A_normalization/                   ← Task A（P0）
│   │   ├── statement.md                   问题、假设、精确陈述、与原稿 label 的对应
│   │   ├── proof.md                       逐步推导（Q-A1…A4）
│   │   ├── checks.py                      FP64 数值检查，含断言与输入输出
│   │   ├── results.json                   矩阵/残差/断言结果
│   │   ├── limitations.md                 未证部分、失败尝试、边界
│   │   └── paper_candidate.md             ≤250 词英文草稿，首行标 `candidate only`
│   │
│   ├── B_operator_gap/                    ← Task B（P0）
│   │   ├── statement.md                   两个 AR(2) 对象的区分 + 本任务对象
│   │   ├── proof.md                       Q-B1…B6
│   │   ├── verify_exact.py                有理数/符号路径（Fraction 或 sympy）
│   │   ├── verify_numeric.py              FP64 路径 + 断言（与 exact 交叉）
│   │   ├── results.json                   两条路径的数值、常数核验、`updates=399` 对照
│   │   ├── limitations.md                 `conditional` 部分与卡点
│   │   └── paper_candidate.md             `candidate only`
│   │
│   ├── C_shared_geometry/                 ← Task C（P1）
│   │   ├── statement.md
│   │   ├── proof.md                       Q-C1…C5，逐式给维度与转置方向
│   │   ├── check_blocks.py                `d∈{1,2,4}`、`τ∈{-0.7,0,0.4,0.7}` 的矩阵 sanity
│   │   ├── results.json                   残差数值与失败案例
│   │   ├── limitations.md
│   │   └── paper_candidate.md             `candidate only`
│   │
│   └── ROUND_01_REPORT.md                 ← 总交接（结构见 spec L57–64 / template）
└── CKD_R01_RESULTS.zip                    ← pack_results.py 生成（不在 results/ 内）
```

### 5.1 命名与内容要求（逐条来自 spec）

| 任务 | 必备文件 | 命名硬约束 | 验证脚本职责 | 验收要点 |
|---|---|---|---|---|
| A | `statement.md, proof.md, checks.py, results.json, limitations.md, paper_candidate.md` | 目录名 `A_normalization`（spec L19） | `checks.py`：来源矩阵、row 权重、双头所得矩阵**三者相互对应**；FP64 带输入输出与断言（L21） | 每个 claim 可追溯到原稿 label 或独立证明；四格用解析求解而非打印模拟值（L12） |
| B | `statement.md, proof.md, verify_exact.py, verify_numeric.py, results.json, limitations.md, paper_candidate.md` | 目录名 `B_operator_gap`（L36）；**两个** verify 脚本 | `verify_exact.py` = 有理/符号；`verify_numeric.py` = FP64；两路独立（L32） | 无穷时间结论不得依赖有限绘图（L38）；解释 Thm 2 仍成立；标注该 AR(2) 不在 Thm 3 族内 |
| C | `statement.md, proof.md, check_blocks.py, results.json, limitations.md, paper_candidate.md` | 目录名 `C_shared_geometry`（L51） | `check_blocks.py`：分块乘法的维度/转置核对 + 随机种子算例 | 每式给完整维度与转置方向；算例只是 sanity（L53） |
| 总 | `ROUND_01_REPORT.md` | 位于 `results/` 根（pack_results.py L5 硬检查） | — | 六节结构：输入核验 / A/B/C 状态 / 正式命题假设与命令 / 反例与缺口 / 论文位置建议 / 给合作者的 1–5 问题 |
| 打包 | `CKD_R01_RESULTS.zip` | 包根目录 | `pack_results.py`：≤400 文件、写 `results_manifest.json`、`testzip` 断言 | 打包前须先跑 `verify_inputs.py`（START_PROMPT L7） |

### 5.2 状态标签（只允许这五个，spec L60）

`proved` / `conditional` / `refuted` / `unverified` / `blocked`。
**注意**："代数检查通过（assert 全绿）" ≠ `proved`。报告必须分栏写（spec L61）。

### 5.3 相互依赖顺序（交付层面）

```
00_WORK_MAP → A_normalization → B_operator_gap → C_shared_geometry
                                     ↓
                            ROUND_01_REPORT.md
                                     ↓
                              pack_results.py
```
A、B 可并行；C 可延后（不阻碍交接）；报告必须最后写；打包最后。

---

## 6. 统一符号表

> "首次出现"精确到文件:行。"冲突"列只记录**记号层面**的碰撞与歧义，不含数学对错判断。

| # | 对象 | 原稿记号 | 含义 / 定义 | 首次出现 | 冲突与注意 |
|---|---|---|---|---|---|
| 1 | 位置 | `t`, `s`, `r`, `N`, `T` | 时间下标；`N` 为预算求和上限；`T` 为前缀长度/预测位置数 | `02…tex`:3 | `T` 同时是"前缀长度"（`prop:depth`）与"数值实验 400 步"（`04…tex`:28）；`t` 在旧 JSON 是"update index"（0/1 起点未定，V-12） |
| 2 | 状态与初值 | `x_t∈R^d`, `x_0,x_1` | 观测到的前两个状态 | `02…tex`:3；`01…tex`:11 | Task B 的 `x_0=3/10,x_1=1` 与 Prop 2 的 `x_0=1,x_1=2` 是**不同对象** |
| 3 | pair state | `p_t=(x_t,x_{t-1})∈R^{2d}` | 二阶输入对 | `02…tex`:3；`01…tex`:22 | 旧 JSON 的 `pair_feature` 同名同义（L53） |
| 4 | lifted state | `z_t=(x_t,x_{t-1})`, `z_{t+1}=F(z_t)` | 提升后的一阶状态；原稿明写 `z_t=p_t` | `01…tex`:16；`02…tex`:4 | `z_t` 与 `p_t` 是**同一对象的不同视角**；`thm:equivalence` 用 `Π_xz_{s+1}=y_s` |
| 5 | target | `y_t=x_{t+1}` | 下一步真值 | `02…tex`:5 | — |
| 6 | 核与特征 | `K_2`, `φ_2`, `φ_t=φ_2(p_t)` | `R^{2d}` 上 PSD 核及其特征映射 | `02…tex`:8–13 | 下标 `2` 表"二阶"，与数字 2 无关 |
| 7 | 自核 | `κ_t=K_2(p_t,p_t)>0` | 对角核值 | `02…tex`:11 | 严格正性是假设；线性核下 `κ_t=‖p_t‖²` |
| 8 | 真值算子 | `W_g`, `g(p)=W_gφ_2(p)` | HS 算子；有限维即矩阵 | `02…tex`:12–17 | **Task B 用 `W_*`**，原稿无 `W_*`；两者不可混写。旧 JSON 用 `W_*`（`operator_estimate`） |
| 9 | 两个核 | `K_2(p,q)=p^Tq`；`K_{2,G}(p,q)=exp(p^TGq)`, `G≻0` | 欧氏线性核；度量指数核 | `02…tex`:19–25 | `G`（一般 PD）与 `G_τ`（特定块阵）**同字母不同对象**；且 `G` 与"梯度"无关 |
| 10 | source 矩阵 | `L_{t,s}=1_{s≤t}K_2(p_t,p_s)/κ_s`, `L_{tt}=1` | **列**（source）方向校正 | `02…tex`:27–32 | `L` 与 `\bar L` 仅差行归一化；`L` 也用作"损失"的常见记号，此处无关 |
| 11 | 行归一化 | `\bar L_{t,s}=L_{t,s}/Σ_{r≤t}L_{t,r}` | **行**（query）方向校正 | `02…tex`:82–83 | 只在 prop:attention 内定义一次；Task A 的四格需把它与 `row(raw)` 区分 |
| 12 | 一般权重 | `A_{t,s}=1_{s≤t}d_tK_2(p_t,p_s)c_s`, `d_t,c_t>0` | 同时含行/列缩放的因果矩阵 | `02…tex`:34；`03…tex`:5 | **`d_t` 与维度 `d` 冲突**；**`c_t` 与 Task B 的常数 `c`（`x_t=c-bρ^t`）冲突**；`d_t` 不出现在固定点公式（只影响 `A_{tt}` 与深度收敛） |
| 13 | 步长 | `η>0` | 深度迭代步长 | `02…tex`:34 | Prop 2 用 `η=1/13`；`cor:fixedtau` 用 `η=1`；数值构造检查用 `η=0.25` |
| 14 | 深度 | `ℓ`, `n` | 层指标；`n≥T` 层达固定点 | `02…tex`:37；`03…tex`:94 | `ℓ` 与 `L`（矩阵）形近，排版易混 |
| 15 | 迭代量 | `v_t^ℓ∈R^d`, `u_t^ℓ∈R^{2d}` | direct / lifted 的第 `ℓ` 层预测 | `02…tex`:36,42 | CLAIM_MAP L17 明确：`v_t^*`（固定点）≠ `v_t^ℓ`（有限层），**不得混用** |
| 16 | 固定点 | `v_t^*` | 前缀固定点预测 | `03…tex`:10 | 与 `v_t^ℓ`、`v_t^{(T)}`（深度 T 的迭代）三者不同 |
| 17 | 投影 | `Π_x:R^{2d}→R^d` | 取第一块 | `02…tex`:50 | 旧 JSON 的 `P_M2` 是**另一回事**（观测子空间投影），包内无定义 |
| 18 | 残差 | `r_t=y_t-v_t^*` | 固定点预测残差 | `03…tex`:6 | 旧 JSON 的 `residual` 定义为 `x_{t+1}-W_{t-1}p_t`（同一含义，不同写法）；附录 A.2 又用 `ρ_i=r_{3m+i}`，`ρ` 与 Task B-5 的 `ρ`（几何衰减率）**冲突** |
| 19 | 隐含目标 | `h_t=κ_tc_ty_t` | 实际被拟合的目标 | `03…tex`:10 | `c=1`→`κ_ty_t`（raw）；`c=1/κ`→`y_t`（source）。**这是"四格"的源头** |
| 20 | 分数 | `h̃_{t,s}=p_t^TGp_s-ℓ_s` | source 校正后的 log-score；`h̃_{t,t}=0` | `02…tex`:69–72 | `h̃` 与 `h_t` 形近义远（score vs target）；`ℓ_s=logκ_s` 与层指标 `ℓ` **同字符冲突**（`02…tex`:65） |
| 21 | 在线参数 | `W_t=Σ_{s≤t}c_sr_sφ_s^*`, `W_0=0` | 累积外积；行向量作用 `W_tφ` | `03…tex`:6 | `W_t`（在线）与 `W_g`（真值）、`W_N`（截断）三者同族；`W_*` 仅出现在任务文本 |
| 22 | 误差 | `E_t=W_g-W_t` | 算子误差 | `03…tex`:65（证明内） | 旧 JSON 的 `E_t` 是 "observed-subspace error `‖(W_t-W_*)P_M2‖₂`"，**不同量**；且只在证明中出现，未在正文定义 |
| 23 | 归一化特征 | `ν_t=φ_t/√κ_t`, `P_t=I-ν_tν_t^*` | 单位化特征与投影 | `03…tex`:65–66 | `P_t` 与附录 A.2 的 `P_i=I-p_ip_i^T/κ_i` 同型；但与旧 JSON 的 `P_M2` 不同 |
| 24 | 余项常数 | `κ_max` | 自核上界 | `03…tex`:55 | `cor:porder` 中用 `1+R²` 代替 |
| 25 | 有限阶 | `p`, `ζ_t=(x_t,…,x_{t-p+1})`, `B`, `R` | 阶数、堆叠状态、系数、状态上界 | `03…tex`:77–78 | `p` 与 `p_t`（pair）、`R` 与 `R=G_τ^{1/2}`、`B` 与 `B_Q` **三组冲突** |
| 26 | 度量参数 | `τ` | 块度量的相关系数，`τ∈(-1,1)` | `01…tex`:46–50 | `cor:fixedtau` 收紧为 `0<\|τ\|<1`（排除 `τ=0`），与 Thm 3 的定义域**不一致**（R-13） |
| 27 | 伴随矩阵 | `C=[[A_1,A_2],[I_d,0]]` | 二阶伴随 | `01…tex`:39–43 | `A_1,A_2` 与注意力矩阵 `A` **同字母**；`C` 与"常数 `c`"形近 |
| 28 | 共享度量 | `G_τ=[[I_d,τI_d],[τI_d,I_d]]`，`R=G_τ^{1/2}` | 块度量与其平方根 | `01…tex`:45–50；`app…`:72 | `R` 与 Cor 1 的半径 `R` **冲突**；`R` 的平方根不唯一（V-15 同源问题） |
| 29 | 度量指数特征 | `φ_G(p)=⊕_{m≥0}(Rp)^{⊗m}/√{m!}` | 使 `K_{2,G}(p,q)=e^{p^TGq}` 的特征映射 | `app…`:73–76 | 一次块为 `Rp`；原稿未显式写 `β`（spec 的 `e^β` 无对应，R-16） |
| 30 | 目标矩阵 | `B_Q=[τ(Q-I_d), Q]` (即 `[A_1,A_2]`) | 在 `Rp` 块上的表示 `B_QR^{-1}` | `app…`:77–79 | `B_Q` 的行/列方向：`d×2d`；不得写成 `B_Q^T` |
| 31 | 正交家族 | `Q∈O(d)`, `A_2=Q`, `A_1=τ(Q-I_d)` | 固定 `τ` 的族 | `03…tex`:110–111 | `Q` 可变而注意力参数不变 —— 这是 `cor:fixedtau` 的核心断言（V-16） |
| 32 | 归一化尺度 | `s_τ=(z_1^TG_τz_1)^{1/2}`, `\bar x_t=x_t/s_τ` | 初始能量归一化 | `03…tex`:126–127 | `s_τ` 与求和指标 `s`、spec C-4 的"初始能量 `s`"**三处冲突** |
| 33 | 旧数据量 | `B_t`, `E_t`, `Π_t`, `P_M2` | 累计预算、子空间误差、投影积、观测子空间投影 | `fig12_…json`:51–57 | 全为历史包记号，**原稿无定义**；引用时必须显式声明"旧包记号" |
| 34 | 候选常数 | `364/(545√2)` | 候选正下界 | `SPEC`:31；`CLAIM_MAP`:26 | 无出处；数值 `0.4722694…` |
| 35 | 候选能量 | `β`, `s` | spec C-4 的指数核参数与初始能量 | `SPEC`:47 | **原稿完全未定义**；不得直接写进论文段落 |

**最容易出错的四组**（建议 worker 在 `statement.md` 开头就固定记号）：
1. `unnormalized` 二义：① `c_t=1`（不校正核来源，拟合 `κ_ty_t`）；② "unnormalized exponential head"（不做 softmax 行归一，但 score 已含 `-ℓ_s` 的 source 校正，`app…`:14–19）。二者不是一回事（R-01）。
2. `d_t` vs `d`；`c_t` vs 常数 `c`。
3. `E_t`（`W_g-W_t`）vs 旧 JSON 的 `E_t`（子空间误差）。
4. `R`（`G_τ^{1/2}`）vs `R`（状态上界）；`B`（递推系数）vs `B_Q`。

---

## 7. 风险与待确认清单

> 严重度：★★★ = 会使结论错位/不成立；★★ = 会使证明不完整或不可复现；★ = 表述/工程问题。
> "谁来查" 指 A/B/C/全部。

| ID | 严重度 | 风险 | 位置 | 谁来查 | 具体检查动作 |
|---|---|---|---|---|---|
| R-01 | ★★★ | "unnormalized" 两义混用，导致四格分类整体错位 | `03…tex`:21–22 vs `app…`:14–19；`02…tex`:78–80 | A | 在 `statement.md` 第一段给两个定义并各配一个符号，全文只用符号 |
| R-02 | ★★★ | 误以为 `prop:attention` 已实现四格；实际只覆盖 `source` 与 `row(source)` 两格，`raw`/`row(raw)` 无原稿构造 | `02…tex`:78–86 | A | 明确写"原稿未覆盖"；raw 格需自建或给出不可实现的反例 |
| R-03 | ★★★ | row-softmax 分母匹配**依赖** `h̃_{t,t}=0`；未校正时对角分数 `κ_t` 随 `t` 变，BOS 常数 0 无法匹配 | `app…`:20–23；spec L13 | A | 显式算出未校正时的两个分母 `Σ_{s≤t}e^{p_t^Tp_s}` 与 `1+Σ_{s<t}e^{p_t^Tp_s}`，给出差值 `e^{κ_t}-1` |
| R-04 | ★★ | 线性核非对角元可负 ⇒ `exp(score)` 不是 PSD 核的 softmax；"注意力权重"可出现负值 | `03…tex`:28；`app…`:4–13 | A | 给出 `p_t^Tp_s<0` 的具体下标（Prop 2 序列中 `a^Tb=-4`）并说明实现对象 |
| R-05 | ★★ | Lemma 1 的 `d_t,c_t>0` 只保证对角正；固定点存在唯一还需 `A` 下三角（由 `1_{s≤t}` 保证），但原稿未在同一定理内陈述 | `03…tex`:5；`02…tex`:46–48 | A | 写出"下三角 + 正对角 ⇒ `I-A` 可逆"的一行论证，并指出 `d_t` 只影响 `A_{tt}` |
| R-06 | ★★★ | **Task B 对象 ≠ Prop 2 对象**：源归一化（残差→0）vs 未归一化（残差→9/7） | V-09 | B | `statement.md` 首段并列两个对象，明确"本任务处理 (ii)"；全文不得出现 `9/7` 作为 B 的结论 |
| R-07 | ★★★ | `364/(545√2)` 无出处；"对所有 `t≥1`"的 `t` 起点与 `updates=399` 未对齐 | `SPEC`:31；V-11/V-12 | B | 先固定索引约定（`t=1` 对应第一次更新前还是后），再陈述量化域；给出常数推导或反例 |
| R-08 | ★★ | 旧 JSON 缺递推/初值/`W_*`，`persistent_coverage` 无法唯一反推 | V-10；§8.3 | B | 只把 `degenerate_coverage` 当对照（已 16 位复现）；`persistent` 不引用或注明"递推未知" |
| R-09 | ★★★ | "历史可辨识"（`span` 满秩）≠ "单遍算法恢复"（`W_t→W_*`） | CLAIM_MAP L27；spec L29 | B | 在 `proof.md` 分开陈述两条命题；用 `E_t` 的不动点说明差距 |
| R-10 | ★★ | 误以为 `r_t→0` 与 `‖E_t‖≥c>0` 矛盾（进而怀疑 Thm 2） | `03…tex`:45–74 | B | 显式写出 `r_t=E_{t-1}p_t`：`r_t→0` 只说明 `E_t` 在 `p_t` 方向上的分量趋零；`E_t` 在正交方向的分量不受约束 |
| R-11 | ★★ | "冻结最终估计后回查最早 pair"的时点/对象未定义（用 `W_T` 还是 `W_{T-1}`；`T=400` 还是 `∞`） | spec L33 | B | 两个时点都给，并说明差异；若出现错误预测，给出最小反例 |
| R-12 | ★★ | `x_t=c-bρ^t` 的推广：`c=1.175,b=0.875,ρ=0.2` 恰是 B 的特例；一般参数下 `p_t` 方向收敛速率变化，下界常数**未必保持** | spec L34 | B | 先给特例映射，再给一般化的可证范围；不能证明就标 `conditional` |
| R-13 | ★★ | Thm 3 允许 `τ=0`，`cor:fixedtau` 排除 `τ=0`；`τ→±1` 时 `G_τ` 退化（特征值 `1±τ→0`） | `03…tex`:106 vs 125；`app…`:56 | C | 分三段陈述：`τ=0`、`0<\|τ\|<1`、`τ→±1` 的极限行为 |
| R-14 | ★★ | `B_QG_τ^{-1}B_Q^T` 展开易漏项：`B_QG_τ^{-1}=1/(1-τ²)[-τI,(1-τ²)Q+τ²I]`，漏掉 `τ²I` 会得到错误结论 | spec L47 | C | 逐项写维度与转置；用 `d=1,Q=-1,τ=1/2` 做数值对照 |
| R-15 | ★★ | `cor:fixedtau` 的"参数不依赖 `Q`"只有断言，附录无构造/误差界 | V-16 | C | 要么补构造，要么把 Cor 2 降级为 `conditional` |
| R-16 | ★★ | `e^β` 与 `e` 记号冲突；`β` 原稿未定义 | `app…`:79 vs spec L46 | C | 定义 `β=p^TGp`（或明确所指），并说明归一化后 `β=1` 使自核 `=e` |
| R-17 | ★★ | `Q` 可变但 `A_1=τ(Q-I)` 随 `Q` 变；"共享"指注意力参数共享，不是目标矩阵共享 | `03…tex`:128–130 | C | 明确区分"构造参数"与"被拟合的目标" |
| R-18 | ★ | `source_residual` 自 `t=43` 起、`metric_residual` 自 `t=53` 起在 CSV 中**恰为 0.0**（此前按几何速率衰减：`t=30` 时 source 约 6e-10、metric 约 1.9e-9），实为浮点饱和/下溢，不等于精确零 | `normalization.csv`；`04…tex`:6–7 | A/B | 报告时写"≤1e-15（浮点精度）"，不写"exact zero" |
| R-19 | ★ | 论文 Table 1 只覆盖 `τ∈{0.2,0.4,0.7}`、`d=4`；spec 要求 `d∈{1,2,4}`、`τ∈{-0.7,0,0.4,0.7}` | `app…`:127–131 vs spec L49 | C | 按 **spec** 构造；论文数值只作参照，且需说明网格不同 |
| R-20 | ★★★ | 任何候选段落回写 `paper/` 都会污染唯一权威源 | 全局 | 全部 | 只写 `results/*/paper_candidate.md`；改稿建议以 diff 文本给出 |
| R-21 | ★★ | 旧索引的 A/B/C 证据等级与本任务三层级同名不同义 | V-19 | 全部 | 引用旧索引时写"旧索引等级 A（identity）"，不写"L1" |
| R-22 | ★★ | 旧索引 R1-1…R2-11 大多属另一项目（三分量 Product CKD / KRR / benchmark），与本稿无关 | `old_claim_evidence_index.md`:13–37 | 全部 | 只允许引用 R1-2；其余不得作为本稿证据 |
| R-23 | ★ | manifest 只覆盖 18 个文件；脚本未哈希；容器哈希不符 | V-01/V-02 | 全部 | 报告"输入核验"节写明 18/18 通过 + 3 个未覆盖 + 容器哈希差异 |
| R-24 | ★ | 正文硬编码 "Proposition 2"/"Appendix A.4" | V-06 | 全部 | 候选段落一律用 `\ref{}` |
| R-25 | ★★ | Thm 2 隐含 `y_t=W_gφ_t`（可实现性）与 `κ_t>0`，原稿未明写 | V-17 | B/C | 引用时补全假设；B 中验证 `W_*` 确实实现该轨迹 |
| R-26 | ★ | Prop 1 的 "two unnormalized exponential heads" 若不看 `ℓ_s` 会误解为 raw | R-01 | A/C | 同 R-01 |
| R-27 | ★ | 附录 A.2 的 `‖P_2P_1‖=4/√65` 看起来像"余弦"而非算子范数，易被误判为错误 | `app…`:49 | B | **已核**：`‖P_2P_1‖₂=0.496138938…=4/√65` 正确（限制在 `range(P_1)=a^⊥` 上取范数）。不要"修正"它 |

---

## 8. 审计侧数值核对（**非结论**，仅为可复现性证据）

> 全部由 `results/00_audit_checks.py` 复算（运行：`python -I results/00_audit_checks.py pkg`，0.1 s，stdout 为 JSON）；只读，不写回。**这些数字不是 Task A/B/C 的证明，也不得写入任何 `proved` 条目。**

### 8.1 `paper/data/normalization.csv` 可精确重建

按 `app…`:86–93 的三条规则（raw：`v^*=Wp/‖p‖²`, `W+=rp^T`；source：`v^*=Wp`, `W+=rp^T/‖p‖²`；metric：对 `Rp` 用 raw 规则，`R^TR=G_{1/2}`）重建 400 步（FP64）：

| 列 | max abs diff vs CSV |
|---|---|
| `raw_residual` | 0.0 |
| `source_residual` | 0.0 |
| `metric_residual` | 8.88e-16 |

另有有理数精确校验（前 24 步）：`r_1=-3`、`r_2=1/13`、`r_3=23/13`，与 FP64 最大差 6.7e-16（raw）/ 1.1e-15（source）——排除"浮点巧合"。

结论：数据与文本描述**自洽**；但 `R` 的具体取法未写明（V-15），需按白化读法才能匹配。

### 8.2 旧 Fig.12 `degenerate_coverage` 可 16 位复现

以 `x_{t+1}=(6/5)x_t-(1/5)x_{t-1}`、`x_0=3/10`、`x_1=1`、`W_0=0`、源归一化、400 位置重算：

| 量 | 复算 | JSON |
|---|---|---|
| `final_cumulative_budget` | `1.2426860228224292` | `1.2426860228224292` |
| `final_operator_error` | `0.4871488244649379` | `0.48714882446493774` |
| `final_operator_estimate`（`W_T`） | `[0.8555337627737873, 0.1444662372262127]` | `[0.8555337627737873, 0.1444662372262127]` |
| `final_residual` | `0.0` | `0.0` |
| `theoretical_budget` | `1.48`（`=1.44+0.04`） | `1.4799999999999993` |

另有有理数精确校验（前 24 步）：能量账本 `‖E_{t-1}‖²-‖E_t‖²=r_t²/‖p_t‖²` 的残差**恰为 0**（Fraction，非浮点）。

⇒ 旧 Fig.12 的退化案例**就是** Task B 的设定；其 `W_*=(6/5,-1/5)`、`‖W_*‖²=1.48`。`W_T` 的 16 位逐位一致是最强的复现证据。

### 8.3 旧 Fig.12 `persistent_coverage` 的递推只能反推

`final_operator_estimate=[1,-1]`、`theoretical_budget=2.0`、`final_block_min_eigenvalue=2.209`、`projection_product_norm=1.3e-176` 与 `x_{t+1}=x_t-x_{t-1}`（所试 3 组非零初值）在 400 步后完全一致（`W→(1,-1)`、预算 `2.0`、误差 `0`）。但 **JSON 未记录递推与初值**，属"猜测性一致"，不得当作已复现（V-10）。

### 8.4 候选常数 vs 历史观测

在 §8.2 的轨迹上逐 `t` 计算 `‖E_t‖₂`（`E_t=W_*-W_t`）：`t=1` 为 0.5364，`t=2` 为 0.487863，`t=4` 为 0.487150，`t≥12` 起在双精度内不再变化（脚本 argmin 为 `t=12`，值 `0.4871488244649379`，与末端值相同）。
`364/(545√2)=0.4722694832145014`。

⇒ 若候选成立，它是**非紧**下界；若不成立，旧数据也不会立即暴露（观测最小值高于候选常数）。**两种情形都与该数据相容**，故该数据对候选既非证明也非否证（L3 层级纪律）。

### 8.5 原稿内部数值核对

| 检查 | 结果 |
|---|---|
| `4r_{3m+2}+10r_{3m+3}=18`（CSV 前 400 项） | 最大偏差 `7.11e-15`（原稿称 `7.2e-15`，一致） |
| `raw_residual→9/7`（`t≥100`） | 最大偏差 `1.11e-15` |
| `‖P_2P_1‖₂`（`a=(2,1),b=(-3,2)`） | `0.496138938356834` = `4/√65` ✓（R-27：不是错误） |
| `‖P_3P_2P_1‖₂` | `0.39163 < 1` ✓（压缩成立） |
| `G_{1/2}` 自核在三周期上 | 三个 pair 均为 `7` ✓（`03…tex`:118–121） |
| `cor:porder` 的 `(0,B)` 表示 | `‖W_g‖²=Σ‖A_j‖²_F`，`κ≤1+R²` ✓（量纲一致） |

### 8.6 编译状态

见 §1.6：原样失败（1 处 error，来自 L38 的多余 `\\`）；仅删该 `\\` 即可编译，补 `\author` 后 7 页、0 error。**未修改 `paper/`**。

---

## 9. 未读取、缺失与包内不存在

### 9.1 读取状态

- 21 个文件**全部读取**；其中 `fig12_original_old.png` 为图像读取（无对应原始序列），其余为文本/结构化读取。
- 没有"打不开/编码错误/截断"的文件。

### 9.2 包内声明或被引用但**不存在**的文件

| 缺失对象 | 引用位置 | 影响 |
|---|---|---|
| `data/residual_operator_summary.json` | `old_claim_evidence_index.md`:16 | 实际以 `evidence/fig12_residual_operator_summary.json` 存在（改名）；若按旧索引路径查找会失败 |
| `data/public_manifest.json` | 同上 :15, :20, :21 | 旧项目清单缺失 → R1-1/R1-6/R1-7 无法核验 |
| `data/benchmark_summary.json` | 同上 :17–19 | R1-3…R1-5 无法核验（且与本稿无关） |
| `data/extension_analysis_v1.json` | 同上 :27, :31, :34 | R2-1…R2-9 无法核验 |
| `data/corrected_benchmark_v3.json` | 同上 :30 | R2-4 无法核验 |
| `data/initialization_learnability_v1.json` | 同上 :33 | R2-7 无法核验 |
| `data/efficiency_frontier_v1.json` | 同上 :36–37 | R2-10/R2-11 无法核验 |
| 旧 Fig.13–17 | 同上 | 仅有 Fig.12 的 PNG/JSON；其余图全部缺失 |
| 任何数据生成脚本 | README L33 | 所有 CSV/JSON/PNG 均不可"原脚本重跑"（V-14） |
| `364/(545√2)` 的推导/脚本 | 仅 `SPEC`:31、`CLAIM_MAP`:26 | 候选常数无出处（V-11） |
| `geometry.csv` 的逐 prompt 原始输出 | `app…`:112–114 | 无法复算方差/失败率（V-13） |
| 旧论文/旧版正文 | — | 无法做版本 diff（V-20） |

### 9.3 信息在包内**确实不存在**（不是遗漏，是无法获得）

1. 定理 3 的"原始证明"之外的材料（如同行评审意见、历史版本）——包内只有当前稿。
2. `cor:fixedtau` 中"参数不依赖 `Q`"的显式注意力构造与误差界（V-16）。
3. 旧实验中 `persistent_coverage` 的递推式与初值（§8.3）。
4. `β` 的定义与"整族统一预算"的候选形式（spec L47 只给目标，未给公式）。
5. 任何 `proved/refuted` 的既有结论——本轮开始前，A/B/C 的状态全部是"未做"。

---

## 10. 使用本表的最短路径（给 A/B/C worker）

- **A worker**：先读 §3.1 的 L1-02/L1-03/L1-10，再读 §7 的 R-01…R-05，然后按 §4.2 的 Q-A1…A5 顺序做。开工第一件事：在 `statement.md` 顶部固定"unnormalized"的两个含义（R-01）。
- **B worker**：先读 §2 的 V-09/V-10/V-11/V-12，再读 §8.2–8.4，然后按 Q-B1…B6。开工第一件事：在 `statement.md` 顶部并列两个 AR(2) 对象，声明只处理源归一化那个（R-06）。
- **C worker**：先读 §3.1 的 L1-08/L1-09，再读 §7 的 R-13…R-17，然后按 Q-C1…C6。开工第一件事：写清 `G_τ` 的定义域分段（`τ=0` / `0<\|τ\|<1` / `τ→±1`）。
- **报告作者**：直接用 §4.1/§4.2 的表作为 `ROUND_01_REPORT.md` 的骨架；状态标签只能用 §5.2 的五个。
