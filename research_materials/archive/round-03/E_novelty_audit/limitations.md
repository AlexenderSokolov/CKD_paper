# E · 检索与审计的边界（limitations）

> Round 03 · P1 · Task E。配套：`related_work_matrix.md`、`priority_notes.md`、`bibliography.bib`。
> 本文件的作用是让读者能判断"这份 novelty 定位能支持到哪一步"。

---

## 0. 一句话边界

**这不是系统综述，也不是优先权排查。** 它是对规范点名的 4 篇先行工作的一次**定向全文审计**（4 篇全文 + 2 篇摘要级线索），用于回答"本文三条 claim 与一条 boundary 中，哪些落点已被这 4 篇覆盖"。任何"文献中没有人做过 X"的判断都**超出**本轮证据范围。

---

## 1. 检索与阅读的时间、工具、范围

| 项 | 记录 |
|---|---|
| 检索日期 | 2026-11-25（单日，未做跨日复核） |
| 检索工具 | Worker Kit `search`（聚合 OpenAlex / arXiv / Europe PMC）；Crossref REST API；出版方页面（PMLR、IMPAN）；arXiv PDF 直链 |
| 数据库 | OpenAlex、arXiv、Crossref（题录核验）、Europe PMC（**当次持续超时/503，实际无结果**） |
| 未使用的库 | Web of Science、Scopus、Google Scholar、Semantic Scholar 网页版、DBLP、**CNKI/万方（中文文献完全未检索）**、MathSciNet、zbMATH |
| 引文追踪 | **未做**（既未前向也未后向追引；P3 的两条关键转引文献因此仍未核验） |
| 全文获取 | 4 篇均取得出版方或 arXiv 的 PDF（20 / 20 / 10 / 20 页），逐页读取 |
| 阅读深度 | 4 篇：正文 + 附录（P2、P4 的附录为通读而非逐行推导）；2 篇：仅摘要 |

**Europe PMC 的失败须记录**：本轮 4 次 `search` 调用中，Europe PMC 分支 3 次 `timeout`、1 次 `503`。由于本任务的对象是数学/机器学习文献，Europe PMC 本就不是主库，故未重试；但"生物医学侧是否有同型结果"这一问在本轮**完全空白**。

---

## 2. 实际执行过的检索式

> 以下为原文照录（含返回条数），便于复算。**返回条数是"命中"，不是"相关"**；除 4 篇指定工作外，其余命中均未逐篇阅读。

| # | 检索式 | 源 | 返回 | 处置 |
|---|---|---|---|---|
| S1 | `Towards Understanding the Universality of Transformers for Next-Token Prediction Sander Peyré` | OpenAlex + arXiv | 12 | 命中 P1（arXiv:2410.03011, ICLR 2025）；其余为 NTP 相关但不相关 |
| S2 | `How do Transformers Perform In-Context Autoregressive Learning` | OpenAlex + arXiv | 12 | 命中 P2（arXiv:2402.05787, ICML 2024） |
| S3 | `Kaczmarz algorithm in Hilbert space Haller Szwarc` | OpenAlex + arXiv | 12 | **未直接命中 P3 原文**；命中 Szwarc 2005 的紧框架短文（arXiv:math/0509236）与后续工作 |
| S4 | `Kaczmarz Linear Attention` | OpenAlex + arXiv | 12 | 命中 P4（arXiv:2605.08587）；另命中 3 篇 2026 年 delta-rule 线性注意力工作（未读） |
| S5 | `Haller Szwarc Kaczmarz algorithm Hilbert space Studia Mathematica 169 2005 10.4064` | OpenAlex + arXiv | 12 | 仍未命中原文；**改由 Crossref 题录检索取得** |
| C1 | Crossref `query.bibliographic=Kaczmarz algorithm in Hilbert space Haller Szwarc` | Crossref | 5 | 取得 `10.4064/sm169-2-2`，Studia Math. 169, 123–132, 2005 → 据此取 IMPAN 官方 PDF |
| W1 | `persistent excitation parameter convergence prediction error system identification consistency` | OpenAlex + arXiv | 12 | 仅用作"检索缺口"证据；**未逐篇读**，其中 1 篇（Oveissi & Goel 2026）因摘要直接相关而登记 |
| W2 | `G-orthogonal companion matrix indefinite metric isometry quadratic eigenvalue problem` | OpenAlex + arXiv | 12 | **无相关命中**（返回 Krein 空间博士论文、惯性定理等泛结果）；说明该检索式设计不佳，不能据此判断"无先行工作" |
| W3 | `linear attention delta rule Kaczmarz projection causal kernel descent transformer in-context` | OpenAlex + arXiv | 12 | 命中 Wang/Shi/Fox 2025（test-time regression）等；未读全文 |

**检索式的已知缺陷**
1. 只用关键词/题名，**没有用被引/施引网络**，因此会漏掉"标题不含 Kaczmarz"的同型工作。
2. W2 的检索式把三个概念叠在一起，OpenAlex 的相关度排序被泛数学结果淹没；**"无相关命中"不是"无先行工作"**。
3. 没有作者检索（如 `--author Sander` 的全部作品），因此 P1/P2 的后续版本与同组工作未系统覆盖。
4. 中文文献零覆盖。

---

## 3. 题录与标识的核验路径

| 条目 | 标识 | 核验方式 | 状态 |
|---|---|---|---|
| P1 | arXiv:2410.03011；DOI `10.48550/arxiv.2410.03011` | OpenAlex/arXiv 检索返回；PDF 首页 `arXiv:2410.03011v2 [stat.ML] 2 Mar 2025` | 已核验 |
| P2 | arXiv:2402.05787；PMLR 235:43235–43254 | 检索返回 + PMLR 页面 `citation_firstpage/lastpage` 元数据 | 已核验（页码来自 PMLR 元数据，非 PDF 排版） |
| P3 | DOI `10.4064/sm169-2-2`；Studia Math. 169(2):123–132 | Crossref `query.bibliographic` 返回；PDF 页眉 `STUDIA MATHEMATICA 169 (2) (2005)`、页脚 123–132 | 已核验 |
| P4 | arXiv:2605.08587；DOI `10.48550/arxiv.2605.08587` | 检索返回；PDF 首页 `arXiv:2605.08587v1 [cs.LG] 9 May 2026` | 已核验（预印本，非同行评议终稿） |
| Oveissi & Goel | arXiv:2610.12353 | 检索返回；**DOI 未取得，留空** | 题录已核验，内容仅摘要 |
| Wang/Shi/Fox | arXiv:2501.12352；DOI `10.48550/arxiv.2501.12352` | 检索返回 | 题录已核验，内容仅摘要 |
| Kaczmarz 1937 | 无 DOI | **未独立核验**，转引自 P3 参考文献 [1] | 未核验（见 §3.1，**不入** `.bib`） |
| Kwapień & Mycielski 2001 | 无 DOI | **未独立核验**，转引自 P3 参考文献 [2]、P1 参考文献表 | 未核验（见 §3.1，**不入** `.bib`） |

**DOI 大小写**：OpenAlex 返回的是小写 `10.48550/arxiv.…`；本包照抄该字符串。DOI 解析对大小写不敏感，但形式以检索返回为准。

### 3.1 未核验题录（不得入 `.bib`，不得进正文参考文献）

| 条目 | 题录（转引，未核验） | DOI |
|---|---|---|
| Kaczmarz 1937 | Kaczmarz, S. *Angenäherte Auflösung von Systemen linearer Gleichungen.* Bulletin International de l'Académie Polonaise des Sciences et des Lettres, Classe des Sciences Mathématiques et Naturelles, Série A, 35 (1937) 355–357；英译 Internat. J. Control 57 (1993) 1269–1271。 | **未核验，留空** |
| Kwapień & Mycielski 2001 | Kwapień, S., Mycielski, J. *On the Kaczmarz algorithm of approximation in infinite-dimensional spaces.* Studia Mathematica 148 (2001) 75–86。 | **未核验，留空** |

两条题录均只来自 `haller2005kaczmarz` 的参考文献表（P1 的参考文献表也列了 Kwapień–Mycielski）。本轮未取得原文，故**不写入 `bibliography.bib`**；C3(d) 的周期结论若要正式引用这两条，须先按原文核对卷期页码。

---

## 4. 全文证据的可复核性（重要）

- **我读到的全文来自出版方/arXiv 的 PDF**（arXiv 直链、PMLR、IMPAN 产品页）。
- Worker Kit 的 `cite` 副本对这 4 篇只有**题录 + 摘要**；Haller–Szwarc 连摘要都没有（`copy: unavailable`）。
- `parse_document` 对 `cit_01M88M0TSHXT20EJQCNQESQKJG` 两次调用均在 **300 s** 内未返回（MCP idle timeout），未取得 Kit 侧全文副本。
- **后果**：提交结果（`submit_result`）中挂 `cit_` 的引文只能来自摘要句；正文里按页码引用的定理内容（如 P3 Thm 1 的 "partial isometry"、P1 Prop 4 的递推式）**无法用 Kit 存储副本复核**，只能由读者按本文件给出的版本与页码自行对照 PDF。
- 这**不改变**"已读全文"的事实，但**降低**了引文的机器可复核等级。下一轮若需在正文中逐字引用，应先解决 Kit 侧全文入库。

---

## 5. 未覆盖的文献与问题（按重要性）

1. **$G_\tau$ 等距的优先权未查**。$C^\top G_\tau C=G_\tau$ 属不定度量（Krein 空间）/二次特征值问题的经典对象。W2 检索未命中相关结果，但检索式设计不佳，**不能**据此说"未见先行工作"。这是 C2 唯一没被四篇覆盖的部分，也是本轮最大的未知。
2. **投影乘积的窗口压缩（PE-3）未查**。P3 给出的是精确刻画（部分等距），比任何窗口条件都强；PE-3 的充分性很可能是投影乘积一般定理的推论。本轮未检索该文献群。
3. **系统辨识中的"预测误差 vs 参数收敛"未系统检索**。只有一条摘要级线索（Oveissi & Goel 2026）。C3 的定性句在这一领域可能是教科书内容。
4. **二阶/higher-order in-context 学习未系统检索**。P1 只用一句话承认"高阶可经 token 提升处理"，但 2024–2026 是否有专门处理二阶递推的 Transformer 可实现性工作，本轮未知。
5. **中文文献零覆盖**。若目标刊例允许中文引用，须补 CNKI。
6. **P2、P4 的附录未逐行读**。P2 附录 A.3/A.5、P4 附录 A 只通读，未逐行验算。
7. **P3 的两条关键转引未读**（Kwapień–Mycielski 2001、Kaczmarz 1937）。C3(d) 的"周期轨道不恢复"与 P3 周期定理的张力，最终要靠这两篇说清。

---

## 6. 本文件支持什么、不支持什么

**支持**
- "在本轮读过的 4 篇中，P1 覆盖 C2 的实现层与 C3 的定性层，P3 覆盖 C3 的结构层，P4 覆盖 C1 的归一化机制。"（可逐条指到页码）
- "四篇中没有任何一篇处理 $G_\tau$ 度量下的 companion 等距。"（就这四篇的全文而言）
- "C3(d) 与 P3 的周期乘积压缩定理表面冲突，正文必须写清'不线性稠密'这一前提。"（P3 p.123 的 effective 定义 + p.126 Thm 1 的 linearly dense 前提）

**不支持**
- "文献中没有 X"——除上述 4 篇的全文范围外，一律不成立。
- "本文首次/最先/novel"——任何形式都不成立（见 `priority_notes.md` §0）。
- "已做文献综述"——本轮是定向审计，检索式见 §2，覆盖见 §5。
- "C2 的几何一半是新的"——只能说"这四篇未覆盖"，其优先权待查。

---

## 7. 与 Task C 台账的接口

- `status_ledger.csv` 的 **D6-60**（"No systematic literature comparison was carried out for any item in this pack"，状态 `unverified`）**本轮不升级**。理由：4 篇全文不足以支撑"系统比较"。
- `claim_gate.csv` 四行的 `fulltext_read` 目前全为 `no`。本轮的事实是"4 篇已读全文、其余未检索"，建议下一轮改为 **`partial`** 并在备注写"4 篇全文（Sander–Peyré 2025 / Sander et al. 2024 / Haller–Szwarc 2005 / Zou et al. 2026），其余未检索"。**不得**改为 `yes`。
- `central_idea.md` §7-1 说"没有做文献综述……`fulltext_read = no`"。本轮把其中 4 篇推到全文，**不改变**该段的结论（仍无系统检索、仍无优先权判断），但该段的字面表述在下一轮需要更新，否则与 `claim_gate.csv` 的 `partial` 冲突。
