# T2 · 检索、阅读与判断的边界（limitations）

> 本文件的作用：让读者判断"这份优先权裁决能支持到哪一步"。**它不是系统综述，也不是优先权排查。**

---

## 0. 一句话边界

本轮对 **6 篇指定先行工作 + 1 篇勘误** 做了全文级比较（W1–W6、W4 的勘误），对 **3 条**（Kaczmarz 1937、Censor–Eggermont–Gordon 1983、Gohberg–Lancaster–Rodman 2005）只做到题录核验，标 `not-reviewed`。任何"文献中没有人做过 X"的判断都**超出**本轮证据范围。裁决（收紧为 1+1）只依赖前 6 篇的全文，不依赖未读条目；未读条目只会让结论**更保守**（把 C1/C2 进一步降级），不会让它更强。

---

## 1. 时间、工具、数据库

| 项 | 记录 |
|---|---|
| 检索/阅读日期 | 2026-11-25（单日） |
| 工具 | Worker Kit `search`（OpenAlex / arXiv / Europe PMC 聚合）、`cite`、Crossref REST API、出版方页面（PMLR、IMPAN、Springer）、arXiv PDF 直链、作者主页 PDF |
| 实际可用的数据库 | Crossref（题录核验）、OpenAlex（题录/摘要）、arXiv（全文 PDF）、IMPAN（Studia Mathematica 全文 PDF）、PMLR（页码元数据） |
| 失败/不可用 | Europe PMC 多次 `timeout`；OpenAlex 多次 `rate_limited`；Springer 页面不返回可解析摘要；Worker Kit 的 `parse_document` 两次 300 s 超时（与 R03 记录一致） |
| 未使用 | Web of Science、Scopus、Google Scholar、Semantic Scholar、DBLP、MathSciNet、zbMATH、**CNKI/万方（中文文献零覆盖）** |
| 引文追踪 | **未做**（既未前向也未后向追引）。这是本轮最大的方法缺口：H–S 与 K–M 的施引文献里很可能有把"有效/强有效"细化到定量判据的工作，本轮没有查 |

---

## 2. 读到了哪一层（逐条）

| 编号 | 工作 | 深度 | 依据 |
|---|---|---|---|
| W1 | Sander & Peyré, ICLR 2025 | **全文**（pp.1–10 + 附录定理陈述） | arXiv:2410.03011v2 出版版 PDF |
| W2 | Sander et al., ICML 2024 | **全文**（pp.1–9 + 附录索引） | arXiv:2402.05787v2；PMLR 页码元数据独立核验 |
| W3 | Haller & Szwarc, Studia 169 (2005) | **全文**（pp.123–132，含证明） | IMPAN 出版 PDF |
| W4 | Kwapień & Mycielski, Studia 148 (2001) | **全文**（pp.75–86，含证明） | IMPAN 出版 PDF |
| W4e | 同上勘误，Studia 176 (2006) | **全文**（1 p.） | IMPAN 出版 PDF |
| W5 | Zou, Ren & Liu, arXiv 2026 | **全文**（pp.1–6 正文 + 附录结构） | arXiv:2605.08587v1 |
| W6 | Tisseur & Meerbergen, SIAM Rev. 43 (2001) | **全文**（52 pp. 期刊版式） | 作者主页 SIAM 出版版 PDF |
| W7 | Kaczmarz 1937 | **not-reviewed** | 付费墙；仅在 H–S p.123 / K–M p.75 的二手转述中出现 |
| W8 | Censor–Eggermont–Gordon 1983 | **not-reviewed** | 付费墙；Crossref/OpenAlex 均无摘要 |
| W9 | Gohberg–Lancaster–Rodman 2005 | **not-reviewed** | 书，无公开全文 |

**满足"至少 4 篇直接工作基于全文比较"**：W1–W6 共 6 篇（外加 1 篇勘误）。

### 2.1 阅读深度的具体含义

- W1、W2、W5："全文"指**正文逐段读**、附录只读定理编号与证明梗概，**未逐行核验长证明**。所以本文件对它们的引用只到"定理陈述 + 页码"级别，不声称核验了证明的正确性。
- W3、W4："全文"指**逐页读，含证明**（10 页 / 12 页）。
- W6："全文"指 52 页期刊版式，重点读 §1、§3.4、§3.10、§5.3；其余节为通读。引用只到"伴随线性化/结构保持是经典"这一层。

---

## 3. 检索式与"无命中"的解释

本轮执行的检索式（全部为**通用技术术语**，不含任何未公开论文的句子、公式、数据）：

1. `Kwapień Mycielski Kaczmarz algorithm approximation infinite-dimensional spaces Studia Mathematica 2001`
2. `indefinite inner product G-unitary matrix companion matrix isometry Krein space`
3. `structure-preserving linearization quadratic eigenvalue problem companion form`
4. `in-context learning higher-order linear recurrence transformer state augmentation theory`

以及 Crossref 的 5 次 `query.bibliographic`（Tisseur–Meerbergen、Censor et al.、Kaczmarz 1937、Gohberg et al.、Azizov–Iokhvidov）与 1 次 book 检索。

**必须记录的失败解释**：
- 检索式 2 返回的是 Krein 空间博士论文、惯性定理等泛结果，**"无相关命中"不等于"无先行工作"**；该检索式设计不佳。
- 检索式 4 返回的是 RL / bandit / 蛋白质等无关条目，说明"二阶 in-context"这个关键词组合在 arXiv/OpenAlex 的相关度排序里不成立；**不能据此判断该方向无人做过**。
- 因此：**本轮没有做"优先权排查"，只做了"点名文献的全文对照"。**

---

## 4. 引文核对路径（重要）

Worker Kit 对 W1–W5 的 `cite` 副本只有摘要（W3 连摘要都没有，`copy: unavailable`），`parse_document` 两次 300 s 超时。因此：

- 本轮的**逐字引文**来自 **arXiv / IMPAN / PMLR / 作者主页的出版方 PDF**，核对路径是"出版方 PDF + 页码"，**不是 Kit 存储副本**；
- 提交结果里可挂 `cit_` 的只有各篇**摘要句**；定理级陈述以"work + 页码 + 定理号"标注，不挂 Kit 引文；
- 这不改变"已读全文"的事实，但意味着**任何第三方复核都必须回到出版方 PDF**，不能只查 Kit。

已知的版本/页码口径差异：
- **W2**：定理位置按 **arXiv v2 的 PDF 页**（Def. 1 p.4、Prop 3 p.5、Prop 6 p.6）；**PMLR 235 的印刷页 43235–43254** 只核验了起止页（`citation_firstpage` / `citation_lastpage`），**未逐页比对**。若正文按 PMLR 页码引用，需重新定位。
- **W1**：arXiv v2 即 ICLR 2025 出版版（页眉有 "Published as a conference paper at ICLR 2025"），页码稳定。
- **W6**：作者主页 PDF 是 SIAM 期刊版式（页眉含卷期与页码），页码可用。
- **W3/W4**：IMPAN PDF 与印刷页一一对应。

---

## 5. 未读条目及其对结论的潜在影响

| 条目 | 为什么重要 | 若读到全文，最可能改变什么 |
|---|---|---|
| **Censor–Eggermont–Gordon 1983** | C1 的"行标度改变 Kaczmarz 极限"若已是经典结论，C1 的机制不再是"对象不同"而是"已知事实" | C1 从 `direct_corollary` → `known`；主叙事必须改写 |
| Gohberg–Lancaster–Rodman 2005 | $G$-unitary 矩阵的标准参考 | C2 从 `direct_corollary` → `known` |
| Azizov–Iokhvidov 1971 | $G$-度量算子理论 | 同上 |
| Kaczmarz 1937 | 周期 + 线性稠密 ⇒ 有效的原始出处 | 只影响"周期情形"的归属，不影响 C3 的 `known` |

**这四条不改变本轮的主裁决**：C3 与 C2 已被 W1/W3/W4/W6 的全文覆盖；C1 的最坏情形只会让它更弱。**裁决的方向是保守的。**

---

## 6. 本轮没有做的事（明确列出）

1. **没有系统检索**：没有引文网络、没有作者全集、没有中文库、没有 MathSciNet/zbMATH。
2. **没有核验证明**：W1/W2/W5 的附录证明只读梗概；本轮不宣称它们正确，只引用其陈述。
3. **没有读 T1 的 PE 文献群**：PE-5 ⇔ PE-3 的一般投影积理论**未检索**，故在 §3(c) 标 `unverified`，不并入 T2 的四项标签。
4. **没有对 $G_\tau$ 族做文献优先权排查**：只确认了"伴随线性化/结构保持"是经典纲领，没有确认该具体族是否已被写过。
5. **没有评价实验**：D4 的复跑、Table 1、Fig.1、Fig.12 不在 T2 范围；本文件不引用任何实验数字作为 novelty 证据。

---

## 7. 判断的置信度

| 判断 | 置信度 | 依据 |
|---|---|---|
| C3 的结构核心在 H–S Thm 1/2 中 | **高** | 逐字读了 pp.123–132，式 (1) 与 CKD 递推同型 |
| C3 的预算恒等式 = K–M p.77 | **高** | 逐字读了 p.77 |
| C2 的实现层 = P1 Thm 1/Prop 5 | **高** | 逐字读了 pp.5、9、17–18 |
| C2 的几何 = 经典 $G$-正交 + 三行计算 | **中高** | W6 确认框架；具体族未在任何文献中逐字见到 |
| C1 的机制 = Kaczmarz 单位回归量假设 | **高** | H–S p.123、K–M p.75/p.77 |
| C1 的"行标度改变极限"不是新事实 | **中** | W8 未读，只作风险 |
| BND = 幂零性 | **高** | 自明；P1 p.5 给正面形式 |
| "收紧为 1+1" | **中高** | 依赖上述；若 T3 定理成立可回到 1+1+1 |

---

## 8. 隐私与合规

- 所有公共检索只使用**通用技术术语**（见 §3），没有把原稿、draft proof、私有代码、实验结果或任何未公开段落放入搜索引擎/API。
- 未访问 GitHub / Notion；未修改 `inputs/` 或原稿；所有写入都在 `results/T2_novelty/`。
- 唯一发送到外部服务的是公开文献的题录标识（DOI/arXiv 号）与通用关键词，以及公开 PDF 的下载请求。
