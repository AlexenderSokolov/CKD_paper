# C · 局限、状态分级与必须由数学合作者裁决的条目

> Round 03 · Task C。**状态词汇只用**：`proved / conditional / refuted / unverified`
> （外加 C 自己的路由词 `main / appendix / footnote / hold / not_written`，不混用）。
> 每一条状态都来自 A/B 的最终裁决，**不继承** R02 的 `proved`
> （R02 台账原样保存在 `status_ledger.csv`，修订见 `claim_gate.csv` 的 `status_revision` 段）。

---

## 1. proved（可进正文，按此措辞）

| # | 陈述 | 谁证 / 在哪 | 正文位置 | 允许的措辞 |
|---|---|---|---|---|
| P-1 | $v^\star=A^{-1}(A-D_A)\hat y$ 唯一，与 $\eta$ 无关 | 候选稿 Prop 2.2 + 附录 A.1（A/B 未改） | §3 | "the unique solution of the causal linear system" |
| P-2 | $L\ne I$ 时不存在常数内积使其为梯度流 | Thm 2.4 + 附录 A.1 | §3 | "not a gradient flow in any constant metric" |
| P-3 | 预算恒等式（精确可实现 + $\kappa_t>0$ + $W_0=0$） | Lem 5.1 + 附录 A.4 | §3 | "exact residual ledger, under (H1)-(H3)" |
| P-4 | 两轨迹 $L=(L^{(S)})^{s_\tau^2}$，不可互换 | Prop 5.3 + 附录 A.4 | §3 | "not related by the scale factor" |
| P-5 | 两套预算 $d/(1-\tau^2)$ 与 $e\,d/(1-\tau^2)$ | Thm 5.2 + 附录 A.4 | §3 | "two budgets for two trajectories" |
| P-6 | $C^\top G_\tau C=G_\tau\iff A_2\in O(d),A_1=\tau(A_2-I)$ | Theorem 3 + 附录 A.2 | §4 | "for every real $\tau$" |
| P-7 | 每 $T$ 一个 $T$ 层网络，权重只依赖 $(d,\tau)$，$v_T^{(T)}=v_T^\star$ | Thm 6.1（X1–X3）+ 附录 A.5 | §4 | 必须写 "for each $T$, a $T$-layer network" |
| P-8 | $Q$ 只进数据，$\lVert W_g\rVert_{\HS}^2=d/(1-\tau^2)$ | Rem 6.4 | §4 | "Q enters the input and the target, not the weights" |
| P-9 | PE-3 ⇒ PE-2；PE-2 ⇏ PE-3（$\log t$）；(a)(b)(d)(e) | Thm 4.1 + 附录 A.3；B2 复核 | §5 | 逐项写，不合并成"PE 不足" |
| P-10 | 固定前缀 $S_T$ 重排不变；PE-1 全排列不变；PE-2/3/4 整序列重排不变为假 | Thm 4.1(f)（修正版）+ 附录 A.3；A1 | §5 | "for fixed $T$ …"；不得写"同 $S_T$" |
| P-11 | 同多重集两个排序、恢复极限不同 | 新 Prop（A1-5）；附录 A.3 | §5 | "the order, not the multiset" |
| P-12 | $\lVert E_t\rVert\le q^{\lfloor t/L\rfloor}\lVert E_0\rVert$，任意 $m$ | Thm 4.2（主界）+ 附录 A.3；B2 独立重证 | §5 | 不附带条件数从句 |
| P-13 | $\Delta_{\mathrm{bud}}$ 恒等式；周期公式；判据 $\operatorname{ran}(W_g^*)\subseteq V$ | Prop 5.4（修正版）+ A3-2/A3-3 | §5 | "if and only if" 只对判据写 |
| P-14 | 伴随族周期轨道 $\Delta_{\mathrm{bud}}>0$（永不恢复算子） | 新 Corollary（A3-4） | §5 | 必须写 "periodic" |
| P-15 | $r_t\to0$，$\lVert E_t\rVert\downarrow\lambda=0.4871488244649379\ldots$，$E_t\to\lambda w^\top$（$1\times2$） | Prop 7.1（修正版）；A4 + B1 独立重建 | §5 | 行向量；$\lambda$ 15 位以上 |
| P-16 | $\lVert E_t\rVert\ge364/(545\sqrt2)$，非锐 | Prop 7.1(ii)；A4-2 + B1-17 | §5 | "valid but non-sharp" |
| P-17 | $9/7$ 与 $0.4871\ldots$ 是两个对象（不相似） | Rem 7.2；A4-3 + B1-24 | §5 | 不得并列成一条曲线 |
| P-18 | 无固定深度精确到达固定点（$(-1)^{\ell+1}a\binom{T-2}{\ell}$） | Prop 6.3（修正版）；A5-1/A5-2 | §6 | 只否"精确到达" |
| P-19 | PE-5 ⇒ PE-3（$\mu=\gamma^2/(2^L-1)^2$） | B（新证明） | 附录（**待签字**） | 签字前不写 "equivalent" |

---

## 2. conditional（只能带条件写，且条件必须印在陈述里）

| # | 陈述 | 缺什么条件 | 正文处理 |
|---|---|---|---|
| C-1 | 条件数形式 $q(\mu_*)\le(1-1/(4m\kappa L))^{1/2}$ | 需 $\kappa=\sup_t\operatorname{cond}(G_{t,L})<\infty$，且左端用 $\mu_*$ 而非假定的 $\mu$ | 只进附录；正文删去条件数从句（A2） |
| C-2 | 原稿 `cor:fixedtau` 字面 | 需 X1 exact prepared tokens、X2 深度 $=T$、X3 source-only heads | 正文用 Thm 6.1 取代；字面形式不写 |
| C-3 | 一般族 $(c,b,\rho)$ 的 $B_t\ge B_1$ | 只证了 $\lambda>0$；$B_t\ge B_1$ 只有 30 点数值 | 不写（B1-3） |
| C-4 | 增长窗 $L=L(T)$ 的速率 | 无 $T$-一致速率 | 不写（D6-32） |
| C-5 | PE-3 对 **AR 模型** 不必需 | 反例只对投影积构造 | 正文只说 "for projection products"（B L-B2-3） |

---

## 3. refuted（按"仅哪一句"精确记录，不得扩大）

| # | 被否的句子 | 范围 | 保留了什么 |
|---|---|---|---|
| R-1 | "PE-1 与 PE-2 对 $(u_t)$ 的排列不变；故同一多重集两序有相同 $S_T$" | **仅 PE-2 部分 + "同 $S_T$" 的推理**（A1） | 固定前缀恒等式、PE-1 不变性、PE-3/PE-4 的非不变性 |
| R-2 | "$\operatorname{cond}(G)$ 给出 $q\le(1-1/(4m\operatorname{cond}(G)L))^{1/2}$" | **仅 Theorem 4.2 末句**（A2） | 主界 eq. (10) 与 PE-3⇒PE-5 |
| R-3 | "伴随族中 $\Delta=0$ 当且仅当 degree-one sector $\subseteq V$" | **作为一般命题为假**；在伴随族中空洞真（A3） | 等式、周期公式、充分性 $H_1\subseteq V\Rightarrow\Delta=0$ |
| R-4 | "$E_t\to\lambda ww^\top$"（$2\times2$） | **仅台账 D6-57 的字符串**（A4） | 论文 Prop 7.1(iii) 本来就是行向量 |
| R-5 | R01 `statement.md:205` 的链 $\lVert E_t\rVert\ge B_t/\sqrt2\ge364/(545\sqrt2)$；`proof.md:229` 的 $B_1/\sqrt2=364/(545\sqrt2)$ | **两条中间行**（B1-18b/18c） | 最终不等式 $\lVert E_t\rVert\ge364/(545\sqrt2)$ |
| R-6 | 式 (0.1) 作为矩阵恒等式 | **仅显示恒等式**（B2-18b） | 范数界 $q^{\lfloor t/L\rfloor}$ |
| R-7 | A5 原证明（"存在任意初值向量"） | **仅证明，不是结论**（A5） | 结论为真，改用真实族反例 |

**纪律**：正文若提到上表任何一条，必须写成"we withdraw the sentence that …"或直接不写；
**禁止**写成"the theorem is false"（R-2、R-5、R-6 都只是局部）。

---

## 4. unverified / not-reviewed（不得作为结果出现）

| # | 条目 | 状态 | 为什么不能升级 |
|---|---|---|---|
| U-1 | $\lambda$ 无初等闭形式 | unverified（猜想） | PSLQ 分母 $\le10^8$ 返回 None 只是负结果，且未复跑（B1-25 / L-B1-3） |
| U-2 | R01 P7–P9（协方差 PE、角度覆盖、子空间 confinement） | not-reviewed | 不在 B1 清单，B 未独立验证 |
| U-3 | $m\ge3$ 的角跨幅刻画 | not-reviewed | 原稿自标 blocked；正确推广就是窗口 Gram 下界本身 |
| U-4 | novelty / 文献优先权 | unverified | 未读任何全文；D6-60 与 B L-E-1 均如此记录 |
| U-5 | $\lVert E_t\rVert-\lambda\le2.03\cdot25^{-t}$ | unverified（仅有限数值） | 无证明；数值 max $=0.446$（$t\le60$） |
| U-6 | 旧 Fig.12 冻结查询字段 | unverified | 包内无生成脚本；只能按 JSON 定义重建作一致性对照 |
| U-7 | Task D 的四项实验 | 未产出 | `reproduce_fig1.py` / `reproduce_table1.py` / `finite_depth_grid.py` / Fig.12 对照均不存在 |

---

## 5. 必须由数学合作者裁决的条目（M1–M9）

这些不是"再检查一遍"，而是**两个自洽读法会得出不同正文**的地方。签字前按"保守列"写。

| # | 问题 | 为何必须裁决 | 裁决前的保守写法 |
|---|---|---|---|
| **M1** | A1-5 的分离用了恰好正交的一对方向（$0,\pi/2$），属"测度零"的巧合；A1-6 是无巧合版本，但 $\sum\Delta^2$ 只以 $\asymp\log\log T$ 发散 | 若审稿人要求"无巧合"，正文命题要换成 A1-6，证明与数值展示都要改 | 正文用 A1-5，脚注列 A1-6 为 robust variant |
| **M2** | PE-4 的"非不变"依赖未取模 $\pi$ 的角度定义；若论文改用 Theorem 4.3 的 mod-$\pi$ 角（PE-6$'$），结论需重核 | A `limitations.md` §1.1 明写此点；两种角度约定在原文都出现 | §5 只写 PE-1/2/3 的重排陈述，PE-4 一句进附录 |
| **M3** | A3-3（$V\cap H_1=\{0\}$）的指数线性无关论证：需确认对任意周期（含非本原周期、$Q$ 有重特征值）成立；且**非周期**轨道不满足（可能 $H_1\subseteq V$） | 这是"周期轨道永不恢复"的全部重量所在；"periodic" 若可省，结论会反过来 | 正文写 "for a periodic orbit"，并明说该词不可省 |
| **M4** | PE-5 ⇒ PE-3（B 的新证明，$\mu=\gamma^2/(2^L-1)^2$） | 未经第三方；且需核对论文的 PE-5 定义（固定 $L$、谱范数、$\gamma\in(0,1]$）与证明所用定义逐字一致 | 不写 "equivalent"；只用 PE-3⇒PE-5 单向 |
| **M5** | A5 的边界是否足够：只否"精确到达固定点"，不否"任何固定层数预测都不一致" | 若论文叙事需要后者，必须另立命题并对模型类重新量化（A5-4） | §6 写范围句；标题用 "attain the fixed point" |
| **M6** | A4-3 只证了"不相似 + 时间重标度不可行"；未讨论非线性重参数化 | 正文若写"任何变换都不能把两常数互换"就越界 | 只写 "the two companion matrices are not similar; no time rescaling relates them" |
| **M7** | B1-11（$2.03\cdot25^{-t}$）保留为数值观察还是删除；是否补证 | 它不在 Prop 7.1 里，但 R01 的叙述里有；若审稿人回溯 R01 会看到不一致 | 不写入正文；需要时标 "numerical observation" |
| **M8** | A2-3 的 $\kappa=\sup_t\operatorname{cond}$：是否接受为假设，常数 $L/(m\kappa)$ 是否是想要的 | 这是唯一能写条件数的版本；拒绝则只能保留 $q(\mu)$ | 附录命题，正文不提 |
| **M9** | 8 页骨架与 7 条降级（D6-12/14/20/23/29/30/52） | 编辑决定，非数学；但会改变"哪些命题算本文结果" | 已冻结，需 PI 签字后执行 |

---

## 6. C 自己引入的风险（必须披露）

1. **8 页骨架是我冻结的，不是规范给的**（`manuscript_outline.md` §4 已写取舍与三个被否决方案）。
   如果 PI 想要"4 条主结论"的读法，配额会变成 5，需重排。
2. **最大 novelty 风险在 C2**：构造在原稿附录 A.1 已存在；本轮只补假设、量词与边界。
   若审稿人把"可实现性"读成"训练可学性"，整条会被判越界（`central_idea.md` §3.2）。
3. **C3 的"预测一致 ≠ 恢复"是已知现象**；本轮增量是显式常数与判据，不是发现。
   把这条写成"we discover"是最容易犯的错。
4. **没有运行任何新实验**。所有实验地址要么是原稿图表，要么是 Task D 的计划脚本；
   正文若声称"我们的实验表明"，即为不实。
5. **没有做文献检索**。`claim_gate.csv` 的 `fulltext_read` 全为 `no`；
   先行工作标签只是逻辑关系，不是优先权判断。

---

## 7. 一张总表（claims × 状态）

| claim | 陈述状态 | 证明状态 | 实验状态 | 可进正文？ |
|---|---|---|---|---|
| C1 | proved | proved（A 未改；A2 重证主界） | 原稿 Fig.1（重算未做） | 是，按 P-1…P-5 措辞 |
| C2 | proved（X1–X3） | proved（Theorem 3 + Thm 6.1） | 原稿 Table 1（重算未做） | 是，且必须配 BND |
| C3 | proved（三处 corrected） | proved（A1/A3/A4 + B1 重建） | Fig.2（D6 精确有理数） | 是，按 R-1…R-4 的裁剪 |
| BND | proved | proved（A5-1/A5-2，精确有理数） | `a5_fixed_depth`（精确分数） | 是，按 M5 的范围句 |
