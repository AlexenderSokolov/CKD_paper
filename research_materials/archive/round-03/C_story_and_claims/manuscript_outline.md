# 八页正文骨架与页预算（冻结版）

> Round 03 · Task C。规范只要求「8 页 ICML 风格目录／贡献草案」，**没有给章节模板**
> （`R03_SPEC_DIGEST.md` §3 末段；全文检索 `8 页|eight-page|八页|storyline|figure plan` 只命中
> `START_PROMPT` 一句与规范 §3 两处）。本文件因此**冻结一套骨架**，并说明取舍。
> 目标刊例：ICML 2026 风格，双栏 10pt，**正文 ≤ 8 页**（不含参考文献与附录），图表计入正文。
> 候选稿现状：`paper_candidates.tex` 20 页、单栏 11pt article → 需约 **2.5:1** 压缩。

---

## 1. 冻结的骨架（一页速览）

```
0  Abstract                                        0.15 p
1  Introduction（含 Fig.3 teaser）                 1.02 p
2  Setting: CKD, kernels, tokens, PE-1…PE-6        0.78 p
3  What CKD targets, and what normalisation does   1.25 p   [C1]  + Fig.1
4  Second-order dynamics and shared geometry       1.35 p   [C2]  + Table 1
5  Prediction consistency vs operator recovery     1.30 p   [C3]  + Fig.2
6  Boundary: no depth independent of T             0.55 p   [BND]
7  Related work                                    0.55 p
8  Discussion and limitations                      0.55 p
9  Conclusion                                      0.10 p
   headings / footnotes / repro statement (slack)  0.40 p
                                                  ------
                                                  8.00 p
References ≈ 1 p（不计入）；Appendix ≤ 12 p（不计入）
```

**这条骨架的读法**：§3–§5 各承载**一条** main claim，§6 只承载 boundary，§1 只做承诺与地图，
§2 只放对象与定义，§7–§8 只做定位与自我限制。**没有任何一节承载两条 claim，也没有任何 claim 跨两节。**

---

## 2. 逐节大纲（含承载内容与页预算）

### §0 Abstract — 0.15 p（≈150 词）

四句：①CKD 的不动点是因果线性系统的解而非极小点；②源归一化改变目标本身，二阶伴随族共享
$G_\tau$，因此存在权重只依赖 $(d,\tau)$ 的 $T$ 层实现；③但方向序列的激励条件只保证残差小，
不保证算子恢复，残差趋零与 $\lVert E_t\rVert\to\lambda>0$ 并存；④并且不存在与 $T$ 无关的固定深度。
**不写** first/novel；**不写** 具体常数（留给 §5）。

### §1 Introduction — 0.72 p 文本 + 0.30 p teaser

- ¶1（0.15 p）：CKD 作为因果 Transformer 的显式机制（sander2024/sander2025 题录级引用）；
  高阶递推经 pair 提升为一阶；问「提升后一致性是否保持」——这是原稿的问题，也是本文的入口。
- ¶2（0.18 p）：三个发现各一句，对应 C1/C2/C3；boundary 一句。
- ¶3（0.15 p）：**贡献列表 = 3 条 main + 1 条 boundary**（正好 4 个 bullet，第 4 个明确标
  "Boundary (negative)"）。每条后跟理论地址（§号）与实验地址（Fig/Table 号）。
- ¶4（0.10 p）：与「Transformer 学梯度下降」文献群的一句话区别（构造 vs 训练），并声明不声称可学性。
- ¶5（0.14 p）：结果地图 + 阅读指引（附录 A 证明，附录 B 不可写入清单）。
- **Fig.3（teaser，0.30 p，单栏）**：三段式地图（目标 → 几何 → 一致性 vs 恢复），箭头标注支撑定理号。

### §2 Setting — 0.78 p

- 2.1 CKD 更新与因果核（0.25 p）：$W_t=W_{t-1}+\kappa_t^{-1}r_t\phi_t^\top$，三种核一句话各一行
  （齐次线性 / 仿射 / 度量指数），并**明说**正文只用度量指数核，仿射核与任意有限阶进附录。
- 2.2 两条轨迹（0.20 p）：未缩放 vs 单位能量，$s_\tau$、$\kappa_t$、$\ell_s$ 的定义；
  一张 2×3 小表（轨迹 / 目标 / 自核），不占浮动体预算（inline tabular）。
- 2.3 PE-1…PE-6（0.25 p）：**压缩成 6 行表**（条件 / 量词 / 作用对象），完整定义进附录。
  这是把 R02 §4 的 1.5 页压到 0.25 页的关键动作。
- 2.4 记号（0.08 p）：$E_t$、$P_t$、$\Delta_{\mathrm{bud}}$、$\Delta_{\mathrm{ang}}$ 的区分一行。

### §3 C1 — 1.25 p（0.95 文本 + Fig.1 0.30）

- **Prop 3.1（= Prop 2.2）**：不动点 $v^\star=A^{-1}(A-D_A)\hat y$，唯一性，$\eta$ 无关。（0.15 p）
- **Rem 3.2（脚注级）**：$\Phi_{\mathrm{CKD}}$ 在极小点恒为 0，不是目标泛函；只以否定句出现。（0.05 p）
- **Thm 3.3（= Thm 2.4）**：非梯度流；四问四答（欧氏 / 任意常数内积 / 可对角化 / $L=I$）。（0.25 p）
- **Lem 3.4 + Prop 3.5 + Thm 3.6（= 5.1 / 5.3 / 5.2）**：预算恒等式、两轨迹不可互换、两套预算。（0.30 p）
  这里必须写出 $L_{t,s}=(L^{(S)}_{t,s})^{s_\tau^2}$ 与 $r_2=2e^{-6}$ vs $s_\tau\bar r_2=2e^{-3/2}$ 的对照。
- **Fig.1（0.30 p，单栏）**：三条残差曲线；图注一句话点明 $9/7$ 平台只属于 raw 核。
- 收束句（0.10 p）：归一化是对象的一部分，不是单位换算 → 引出 §4 的「单位能量轨道」。

### §4 C2 — 1.35 p（1.10 文本 + Table 1 0.25）

- **Thm 4.1（= Theorem 3 / `thm:geometry`）**：$C^\top G_\tau C=G_\tau\iff A_2\in O(d),A_1=\tau(A_2-I)$，
  一切实 $\tau$；一句「同 $\tau$ 不同 $Q$ 共用同一度量」。（0.25 p）
- **Rem 4.2**：$\tau=0$ 的奇偶解耦，压成脚注（不再单列一节）。（0.05 p）
- **Thm 4.3（= Thm 6.1）**：$T$ 层双头网络，权重只依赖 $(d,\tau)$，$v_T^{(T)}=v_T^\star$，
  $\sum_t\lVert r_t\rVert^2\le e\,d/(1-\tau^2)$；**X1–X3 写在假设里**，量词「每个 $T$ 一个 $T$ 层网络」
  加粗。（0.45 p）
- **Rem 4.4（= Rem 6.4）**：$Q$ 只进数据；$\lVert W_g\rVert_{\HS}^2=d/(1-\tau^2)$ 与 $Q$ 无关。（0.15 p）
- **Table 1（0.25 p，单栏或通栏）**：五列构造检查；图注声明 QR 正号约定与 NumPy 版本。
- 收束句（0.10 p）：几何共享 + 精确终止 ⇒ 一族网络；**但族不是单网络** → 指向 §6。

### §5 C3 — 1.30 p（0.95 文本 + Fig.2 0.35）

- **Thm 5.1（= Thm 4.1(a)(c)(f)）**：PE-3⇒PE-2；$\log t$ 反例；重排分离（修正后的 (f)，三句话）。（0.25 p）
- **Thm 5.2（= Thm 4.2）**：$q$ 压缩；**末句已删**；PE-3⇒PE-5 一句。（0.15 p）
- **Prop 5.3（= Prop 5.4 修正版）**：$\Delta_{\mathrm{bud}}$ 恒等式；周期公式；
  判据 $\Delta_{\mathrm{bud}}=0\iff\operatorname{ran}(W_g^*)\subseteq V$；周期轨道永不恢复。（0.20 p）
- **Prop 5.4（= Prop 7.1 修正版）**：$r_t\to0$；$\lVert E_t\rVert\downarrow\lambda$；$E_t\to\lambda w^\top$（$1\times2$）。（0.20 p）
- **Rem 5.5（= Rem 7.2）**：$9/7$ 与 $0.4871$ 是两个对象，两句话。（0.05 p）
- **Fig.2（0.35 p，双栏通栏，两面板）**：面板 (a) $\lvert r_t\rvert$ 与 $12\cdot5^{-t}$ 包络；
  面板 (b) $\lVert E_t\rVert$ 放大到 $[0.462,0.545]$，$\lambda$ 虚线与 $364/(545\sqrt2)$ 点划线。
- 铰链句（0.10 p）：$\lambda^2=\Delta_{\mathrm{bud}}$ —— C3 的失败量就是 C1 的预算缺口。

### §6 Boundary — 0.55 p

- **Prop 6.1（= Prop 6.3 修正版）**：陈述 + 误差公式 $(-1)^{\ell+1}a\binom{T-2}{\ell}$（0.25 p）。
- 证明梗概三行（$(I-L)^\ell=(-1)^\ell N^\ell$ + 曲棍球棒恒等式）（0.10 p）。
- **范围句（必须写）**（0.10 p）：只否定精确到达固定点；不断言「任何固定层数预测都不一致」；
  并说明 $v^0=0$ 时 $T-1$ 层已足够（所以边界不是「差一层」，而是「无法与 $T$ 无关」）。
- 与 C2 的接口（0.10 p）：定理是族；boundary 是族与单网络之间的那一步。

### §7 Related work — 0.55 p

四段各 3–4 行：投影估计（Kaczmarz / normalized LMS）、PE 理论、Transformer 实现算法、系统辨识中的
「预测一致 ≠ 参数恢复」。**每段只写「该文献群处理的是……」，不写「某某证明了……」**；
结尾一句：本文不声称优先权，文献比较留待系统检索。

### §8 Discussion and limitations — 0.55 p

四句：①PE-3 不必需只对投影积成立；②$\lambda$ 无初等闭形式只是 PSLQ 负结果；
③$m\ge3$ 的角度刻画未做；④PE-5⇒PE-3 待合作者复核（若 §附录收录）。
再加一句 reproducibility statement（代码 / 数据 / 精确算术）。

### §9 Conclusion — 0.10 p

两句话，不重复贡献列表。

---

## 3. Figure Storyline（叙事顺序，与图号一致）

> **Storyline**：先用地图（Fig.3）告诉读者「目标 → 几何 → 一致性」三段；
> 再用 Fig.1 把第一段钉在数据上（raw 核停在 $9/7$，源归一化到 $10^{-15}$）；
> 用 Table 1 把第二段钉在构造上（等距缺陷、两头部、深度 $T$ 五列全过）；
> 最后用 Fig.2 给出反转（预测残差指数下降，算子误差收敛到 $0.4871$ 而不是 $0\)；
> §6 用一张表（无图）收尾，说明这条构造链的边界是「族，不是单网络」。

| 顺序 | 图/表 | 首次出现 | 叙事作用 | 承载 claim |
|---|---|---|---|---|
| 1 | Fig.3 地图 | §1 | 承诺：三个问题、三条答案 | 无（导航） |
| 2 | Fig.1 归一化 | §3 | 第一段落地：目标与归一化 | C1 |
| 3 | Table 1 构造 | §4 | 第二段落地：几何是可实现 | C2 |
| 4 | Fig.2 算子缺口 | §5 | 反转：一致 ≠ 恢复 | C3 |
| 5 | （无图）| §6 | 收尾：边界 | BND |

---

## 4. 冻结这套骨架的取舍（为什么不是别的骨架）

### 4.1 被否决的三个替代骨架

| 替代方案 | 否决理由 |
|---|---|
| **A. 四条主结论**（目标 / 归一化 / 几何 / 分离各一条） | 违反 3+1 配额（会变成 4+1=5）；且「目标」与「归一化」共用同一组恒等式，拆开会产生两条互相引用的 claim，审稿人会问「为什么不合并」。 |
| **B. 理论先行**（§3 放全部定理，§4 放全部实验） | ICML 审稿人先读图；Fig.1/Table 1 必须紧贴它们支撑的 claim。理论先行还会让 §3 变成 1.8 页的定理墙，挤压 §5 的分离论证。 |
| **C. 综述式**（§2 写 0.9 页相关工作） | 本轮没有做文献综述（D6-60 / B L-E-1 均记 unverified），写长相关工作等于逼出优先权断言。相关工作压到 0.55 页并明说「不声称优先权」是唯一诚实的选择。 |

### 4.2 为了 8 页做的六个硬取舍

1. **21 条 R02 main → 14 条进正文、7 条降附录**（D6-12、D6-14、D6-20、D6-23、D6-29、D6-30、D6-52）。
   降级的共同特征：它们是某条主 claim 的**旁证或细节**，不是承载句。逐条理由见 `claim_gate.csv`。
2. **六种 PE 压成 6 行表**（0.25 p），完整定义与 (a)–(e) 的分离证明进附录。
3. **$\tau=0$ 从一节降为一个脚注**（Rem 4.2）。它在数学上是端点，在叙事上是细节。
4. **条件数从句整段删除**，只在附录留 A2-3 的条件版本（必须写 $\mu_*$ 与 $\sup_t\operatorname{cond}$）。
5. **「不可写入」12 条长表进附录**；正文只在必要处用一句否定句。
6. **不设独立实验节**：Fig.1 与 Table 1 复用原稿，Fig.2 由 D6 的精确有理数脚本重生成。
   Task D 的 `T\times\ell` 网格只有在投稿前真正产出时才作为 Fig.4 加入（并释放 0.35 p 的
   §7/§8 压缩空间）；**当前版本不依赖它**。

### 4.3 冻结后的风险与预留

- **风险 1**：§4 的 1.35 页要装 Theorem 3 + Thm 6.1 + Rem 6.4 + Table 1，最紧。若排版溢出，
  先删 Rem 4.4 的证明性句子（保留「$Q$ 只进数据」一句），把 Table 1 改单栏。
- **风险 2**：§5 承载四个命题，是第二紧的节。若溢出，把 Thm 5.1 的 (a) 压成一句，
  把 $\log t$ 轨道的定义移入图注。
- **预留**：§1 的 teaser（0.30 p）是第一顺位可删项；删掉后正文余 0.30 p 可补给 §4/§5，
  代价是读者失去地图（三条 claim 仍各自完整）。
- **不预留**：boundary（§6）不得压缩到 0.3 p 以下——它是唯一防止 C2 被读成「一个 Transformer」的段落。

---

## 5. 与 R02 候选稿的章节映射

| 候选稿节 | 8 页去向 |
|---|---|
| §1 How to read this pack | 删（编辑元数据） |
| §2 Fixed points / feasibility / no gradient | §3（C1 前半） |
| §3 The endpoint $\tau=0$ | §4 脚注 + 附录 |
| §4 Persistent excitation | §5 前半 + §2.3 表 + 附录 |
| §5 The residual budget | §3 后半（C1）+ §5 后半（C3） |
| §6 The fixed-$\tau$ causal realisation | §4（C2）+ §6（BND） |
| §7 Prediction consistency without operator recovery | §5（C3）+ Fig.2 |
| §8 Statements that must not appear | 附录 B |
| Appendix A proofs | 附录 A（编号重排） |
