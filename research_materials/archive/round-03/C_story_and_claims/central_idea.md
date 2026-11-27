# C · 论文核心贡献凝练：一个故事、三条主张、一条边界

> Round 03 · P0 · Task C。交付目录 `results/C_story_and_claims/`。
> 输入：`CKD_R03_DeepSeek_Offline.zip`、`R03_SPEC_DIGEST.md`、Task A 六件、Task B 五件、
> Round 02 D6 候选稿与 60 条台账。
> **本文件不改 `paper/`、不改 `sources/`、不改 R02 的 60 条台账**（修订一律另表，见 `claim_gate.csv`）。
> 本文件不新增任何未经证明的定理；正文只允许写入 A/B 已定级、且在 `required_edits.tex` 中有精确文本的陈述。

---

## 0. 一页结论

**配额读法（冻结）**：规范 Task C 同时写了「4 个以内的主结论」与「最多 3 个 main claims + 1 个严格
boundary proposition」。本文件采用后者为权威读法：**3 + 1 = 4，boundary 计入 4，不额外加第 5 条**
（与 `R03_SPEC_DIGEST.md` §6-4 的建议一致）。任何「第 4 条主结论」的提法一律不进正文。

| 编号 | 角色 | 一句话 | 先行工作标签 | 理论地址 | 实验地址 | 状态 |
|---|---|---|---|---|---|---|
| **C1** | main | CKD 的隐含目标是一个因果线性系统的解，不是一个被优化的泛函；源归一化改变的是**目标本身**（两条轨迹不可用单位换算互换） | 直接推论 | Prop 2.2 / Thm 2.4 / Lem 5.1 / Prop 5.3 / Thm 5.2 | 原稿 Fig.1（`fig:normalization`） | proved |
| **C2** | main | 二阶伴随族共享同一个度量 $G_\tau$：同一个 $\tau$、不同 $Q$ 共用逐层权重，$Q$ 只进数据；每层一步 CKD、$T$ 层精确终止 | 条件下区别 | Thm 3 / Thm 6.1 / Rem 6.4 | 原稿 Table 1（`tab:identities`） | proved（X1–X3 显式） |
| **C3** | main | 预测一致 ≠ 算子恢复：PE 只约束方向序列；PE-2 不足、PE-3 充分；残差 →0 可与 $\lVert E_t\rVert\to\lambda>0$ 并存，缺口有充要判据 | 条件下区别（优先权未审查） | Thm 4.1 / Thm 4.2 / Prop 5.4 / Prop 7.1 | Fig.12（`fig:r02-operator-gap`） | proved（三处按 corrected 写） |
| **BND** | boundary | **不存在与 $T$ 无关的深度**能在该族中精确到达固定点：每个固定 $\ell$、$T=\ell+2$ 处误差恰为 $\pm a$ | 直接推论 | Prop 6.3（修正版） | A `counterexamples.py::a5_fixed_depth` | proved（范围：仅「精确到达」） |

**当前最大 novelty 风险 = C2**（详见 §3.2）：两头部 Q/K/V 构造已见于原稿附录 A.1 与「Transformer 实现算法」
文献群；若不把落点放在「权重与 $Q$ 无关 + 网络**族**而非单网络」上，审稿人最可能把本文读成
「已知构造 + 显式假设」。

---

## 1. 冻结的三条编辑读法（规范没有给的部分）

规范只到「8 页 ICML 风格目录／贡献草案」的粒度（`R03_SPEC_DIGEST.md` §3 末段已确认这是**规范空缺**，
不是漏读）。为了让 A/B 的结论和页数预算不打架，本文件先冻结三条读法，再写大纲：

1. **8 页骨架冻结在本文件与 `manuscript_outline.md` 里**（见 §6）。骨架 = 摘要 + 9 个编号节（§1–§9，其中 §7 为相关工作）+ 附录；正文 ≤ 8 页（不含参考文献与附录），双栏 10pt，图表计入正文页数。
   冻结的代价与取舍写在 `manuscript_outline.md` §4。
2. **状态不继承。** R02 的 `proved` 一律作废重定；本文件出现的每个状态都来自 A/B 的最终裁决
   （A1 corrected、A2 refuted 仅末句、A3 corrected、A4 corrected、A5 corrected；
   B1 主链 accepted + 三处 corrected/conditional；B2 主定理 accepted + (0.1) 缺转置 + PE-5⇒PE-3 新证明）。
3. **先行工作标签与「是否读过全文」分列两栏。** 四类标签（前作已有／直接推论／条件下区别／未审查）
   说的是**逻辑关系**；`fulltext_read` 说的是**证据等级**。本轮没有读任何一篇文献的全文
   （D6-60 与 B `limitations.md` L-E-1 都如此记录），因此 `claim_gate.csv` 的 `fulltext_read` 全部为
   `no`，正文禁止出现 first / novel / new 一类断言。

**术语纠正（规范摘要的一处笔误，须记录）**：`R03_SPEC_DIGEST.md` §3 把「二阶 companion 几何 Theorem 3」
标注为 `thm:r02-budget`。原稿中 Theorem 2 是 `thm:budget`（`rem:r02-hypotheses` 明写
"the manuscript's Theorem 2"），**Theorem 3 是 `thm:geometry`（Companion isometries of $G_\tau$）**，
正是「二阶共享几何」。本文件按原稿编号：**Theorem 3 = `thm:geometry`**，
`thm:r02-budget` 归入 C1 的预算部分（候选稿 `thm:r02-budget`）。

---

## 2. 统一故事：五个要素如何串成一条线

这条线的逻辑形式是：**先问它解什么（目标）→ 再问哪个版本的目标可实现（归一化）→
再问它凭什么能被固定参数的有限层网络算出来（动力学 + 几何）→ 最后问残差小能推出什么、不能推出什么
（一致性 vs 恢复）。** 每一环都是下一环的前提，删掉任何一环，后面的主张都会读成「技术报告式的事实堆叠」。

### 2.1 要素一：CKD 的隐含目标不是一个泛函

CKD 的不动点是因果线性系统
$$v^\star=A^{-1}(A-D_A)\hat y,\qquad A_{ts}=\mathbf 1_{s\le t}K(p_t,p_s),\ D_A=\operatorname{diag}(A)$$
的唯一解（`prop:r02-fixed-point`，Prop 2.2）。它是**插值条件** $Av=(A-D_A)\hat y$ 的解，不是任何
「CKD 目标泛函」的极小点：$\Phi_{\mathrm{CKD}}(v)=\tfrac12\lVert Av-B_A\hat y\rVert^2$ 对**任意可逆 $A$**
在极小点恒为 0，不含核、特征、预算中的任何量（`rem:r02-feasibility`，只配脚注、且以否定句出现）。
实质的负命题是 Theorem 2.4：更新场 $Av-b$ 是欧氏梯度场 $\iff A=A^\top$；在任意常数内积下 $\iff A$ 可实对角化；
对单位下三角的 $L$，只有 $L=I$ 才可能。故 $L\ne I$ 时**不存在**任何常数内积使其成为梯度流。

> 这一步的作用不是「证明它不是优化」，而是**把问题换掉**：既然没有目标泛函，唯一有内容的问法就是
> 「它解哪个线性系统、用哪个归一化、这个系统能不能被一个权重固定的有限层网络精确实现」。

### 2.2 要素二：源归一化改变的是目标本身

未归一化的 CKD 拟合的是**被自核缩放过的目标** $\kappa_t x_{t+1}$（$\kappa_t=K_2(p_t,p_t)$）。
当 $\kappa_t$ 沿轨道变化时，这些目标不必再线性可表示——原稿 Proposition 2 的 $9/7$ 残差就是这一点的
显式见证（bounded AR(2)、raw 齐次线性核、3-周期轨道、$r_t\to 9/7\ne0$）。
按自核逐源归一化后 $\bar y_t=y_t/s_\tau$，目标恢复为 $y_t=W_g\phi_t$ 的精确可实现形式，
残差才可能趋零（原稿 Fig.1 的三条曲线：raw 停在常数平台，source-normalized 与 $G_{1/2}$ 都到数值精度）。

关键而容易写错的一点：**源归一化不是单位换算**。两条轨迹的权重满足
$L_{t,s}=(L^{(S)}_{t,s})^{s_\tau^2}$（Prop 5.3），偏置项相差 $r_2-s_\tau\bar r_2=(\Ltr_{21}-L_{21})y_1$；
只有 $s_\tau=1$ 时二者才可互换。预算也不同：轨迹 U 是 $d/(1-\tau^2)$（乘 $e^{s_\tau^2}$ 回到物理残差），
轨迹 S 是 $e\,d/(1-\tau^2)$。**两套预算约束的是两条不同的序列**——这是 C1 的落点，
也是后面 C2 能用「单位能量轨道」写定理的前提。

### 2.3 要素三：有限阶动力学——层数就是前缀长度，不是迭代次数

二阶递推 $x_{t+1}=\tau(Q-I_d)x_t+Qx_{t-1}$ 经 pair 提升 $p_t=(x_t,x_{t-1})$ 成为**精确**的一阶系统
（`eq:lift`）；并且在相同注意力矩阵、步长与深度下，直接 pair CKD 与提升 CKD 的对应块逐点相等
（原稿 Theorem 1，`thm:equivalence`）。companion 矩阵 $C=\begin{psmallmatrix}\tau(Q-I)&Q\\ I&0\end{psmallmatrix}$。
所以「二阶」不是近似，是一次坐标变换。

由此，`I-L` 的单位下三角性给出 $(I-L)^T=0$：**$T$ 层精确终止**是有限前缀的代数事实，不是渐近收敛。
这决定了本文的时间语义：深度 = 前缀长度 $T$，网络是**族** $\{N_{d,\tau,T}\}_T$，而不是一个固定深度的网络。
BND 命题正是这条语义的边界（§4）。

### 2.4 要素四：二阶共享几何——一个度量族，多个动力学，一族网络

对 companion 矩阵与度量族
$$C=\begin{psmallmatrix}A_1&A_2\\ I_d&0\end{psmallmatrix},\qquad
G_\tau=\begin{psmallmatrix}I_d&\tau I_d\\ \tau I_d&I_d\end{psmallmatrix},\ |\tau|<1,$$
有 $C^\top G_\tau C=G_\tau\iff A_2\in O(d),\ A_1=\tau(A_2-I_d)$，**对一切实 $\tau$（含 $\tau=0$）成立**
（Theorem 3 = `thm:geometry`；候选稿 `prop:r02-tau-zero-isometry`）。这正是「共享」二字的来源：
**同一个 $\tau$、不同的 $Q$，共用同一个 $G_\tau$**，于是共用同一个自核 $K(p,q)=e^{p^\top G_\tau q}$、
同一个特征映射 $\phi_G$、同一组逐层权重（$R=G_\tau^{1/2}$、$\ell_s=1$、$\vartheta=\eta=1$、BOS 槽、键位移规则
都只依赖 $(d,\tau)$）。$Q$ 只通过输入轨道与目标 $\bar y_t=B_Q\bar p_t$ 进入；实现算子
$W_g=B_QR^{-1}$ 确实依赖 $Q$，但它是**被预测的对象**而非注意力权重，且
$\lVert W_g\rVert_{\HS}^2=d/(1-\tau^2)$ 与 $Q$ 无关（Rem 6.4）。所以「权重与 $Q$ 无关」不是循环论证。

$\tau=0$ 是这套几何的端点：两种读法都失去内容，动力学按奇偶解耦 $p_{t+2}=(Q\oplus Q)p_t$
（Rem 3.3）。它是 C2 的一个脚注级事实，不单独成节。

### 2.5 要素五：预测一致 ≠ 算子恢复

PE-1…PE-6 全部只是**方向序列 $(u_t)$ 的条件**：给定 $E_t=E_{t-1}P_t$，它们只控制齐次乘积；
噪声/不可实现项与 $\kappa_t$ 的双边界都不在其中（`prop:r02-pe-scope` 的恒等式）。因此：

- **PE-2（Cesàro 平均）不足**：$\log t$ 轨道满足 PE-2 而 $\lVert E_t\rVert\ge e^{-\pi^2/6}\lVert E_1\rVert$；
- **PE-3（一致滑窗）充分**：$\lVert E_t\rVert\le q^{\lfloor t/L\rfloor}\lVert E_0\rVert$，$q=\sqrt{1-\mu/(4L^2)}$；
- **PE-3 不必需**（对投影积；对 AR 模型未构造，见 §7 的诚实边界）；
- 每窗满秩**不充分**（$\log t$ 轨道，$\inf_t\lambda_{\min}=0$）。

而「一致」有两种，必须分开说：

| | 命题 | 对象 | 典型值 |
|---|---|---|---|
| 预测一致 | $r_t=y_t-W_{t-1}p_t\to0$ | 残差序列（标量） | $\lvert r_t\rvert\le12\cdot5^{-t}$ |
| 算子恢复 | $E_t=W_\star-W_t\to0$ | 算子（$1\times2$ 矩阵） | $E_t\to\lambda w^\top$，$\lambda=0.4871488244\ldots>0$ |

在 $x_t=\tfrac{47}{40}-\tfrac78 5^{-t}$ 上，前者成立、后者失败，且失败量**恰是预算缺口**：
$\lambda^2=\lVert W_\star\rVert^2-\sum_t r_t^2/\lVert p_t\rVert^2$。一般的判据是
$$\Delta_{\mathrm{bud}}=0\iff V^\perp\subseteq\ker W_g\iff\operatorname{ran}(W_g^*)\subseteq V,$$
并在伴随族的周期轨道上恒有 $\Delta_{\mathrm{bud}}>0$（$V\cap H_1=\{0\}$）——**周期轨道永不恢复算子**。
这就是 C3；它把「PE 条件」从「恢复的充分条件」降格为「压缩的充分条件」，并把「恢复」的正确判据交还给
特征空间的几何。

### 2.6 一句话把五个要素串起来

> **CKD 解的是一个因果线性系统（要素一）；源归一化决定这个系统是否精确可实现（要素二）；
> 二阶伴随结构把它写成有限层的精确终止（要素三）；$G_\tau$ 的等距性让同一族动力学共享同一组权重（要素四）；
> 而方向序列的条件只保证预测残差小，不保证算子恢复——两者的差额就是预算缺口（要素五）。**

三条 main claim 各承担一环：C1 = 要素一 + 二，C2 = 要素三 + 四，C3 = 要素五。BND 命题切断的正是
要素三到「一个网络」之间的那一步。

---

## 3. 三个 main claims（逐条给出规范要求的四项）

### 3.1 C1 — 目标与归一化

**陈述（正文可写的最强形式）**
CKD 的不动点是因果线性系统 $Av=(A-D_A)\hat y$ 的唯一解；更新场不是任何常数内积下的梯度场
（$L\ne I$ 时不存在）。未归一化 CKD 拟合 $\kappa_t x_{t+1}$，在 $\kappa_t$ 变化时不必线性可实现
（$9/7$ 见证）；源归一化恢复精确可实现性，且两条轨迹的权重与预算**不能**用 $s_\tau^2$ 互换。

- **一句话 novelty 风险**：审稿人可能指出预算恒等式与「源归一化恢复可实现性」都是 Kaczmarz 投影能量恒等式
  的直接重写，本轮没有新估计器、没有新收敛率，因此这条主张容易被判为「整理而非贡献」。
- **先行工作标签**：`直接推论`（投影能量恒等式属标准工具；`related_work_comparison.md` §4 已如此定位）。
- **理论地址**：`prop:r02-fixed-point`（Prop 2.2）、`thm:r02-no-gradient`（Thm 2.4）、
  `lem:r02-ledger`（Lem 5.1）、`prop:r02-two-scales`（Prop 5.3）、`thm:r02-budget`（Thm 5.2）；
  证明在 `paper_candidates.tex` 附录 A.1 与 A.4；A 组未改这些条目（A2 的 `refuted` 不触及它们）。
- **实验地址**：原稿 `fig:normalization`（= Fig.1，`paper/data/normalization.csv`，$T=400$，三条绝对残差曲线）；
  计划中的 `reproduce_fig1.py`（Task D，**尚未产出**，见 §7-6）。
- **状态**：proved（各分句）；「$9/7$ 与 $0.4871\ldots$ 是两个对象」另见 Rem 7.2，已由 B1-24 复核。

### 3.2 C2 — 共享几何与可实现性

**陈述（正文可写的最强形式）**
对每个 $\tau\in(-1,1)$、每个 $Q\in O(d)$、每个 $T$，存在一个 $T$ 层、双头、精确 prepared-token 网络
$N_{d,\tau,T}$，其逐层权重只依赖 $(d,\tau)$（不依赖 $Q$），使单位能量轨道在位置 $T$、深度 $T$ 的输出
$v_T^{(T)}=v_T^\star$ 精确成立，且 $\lVert v_T^{(T)}-\bar x_{T+1}\rVert=\lVert r_T\rVert\to0$，
$\sum_t\lVert r_t\rVert^2\le e\,d/(1-\tau^2)$。几何侧：$C^\top G_\tau C=G_\tau\iff A_2\in O(d),A_1=\tau(A_2-I)$，
对一切实 $\tau$ 成立。

- **一句话 novelty 风险**：两头部 Q/K/V 构造已见于本项目原稿附录 A.1 与「Transformer 实现算法」文献群，
  若不以「权重与 $Q$ 无关 + 网络族而非单网络」为落点，审稿人会把这条读成已知构造加显式假设。
- **先行工作标签**：`条件下区别`（与「Transformer 通过训练学得梯度下降」的区别是**构造 vs 训练**；
  与本项目原稿的区别是**补 X1–X3 假设与量词**）。
- **理论地址**：Theorem 3（`thm:geometry`，原稿 §3；候选稿 `prop:r02-tau-zero-isometry`）、
  Thm 6.1（`thm:r02-cor2`，替换原 `cor:fixedtau`）、Rem 6.4（`rem:r02-q-dependence`）；
  证明在候选稿附录 A.2、A.5。
- **实验地址**：原稿 Table 1（`tab:identities`，`sections/geometry_rows.tex`；$d=4$，$\tau\in\{.2,.4,.7\}$，
  每 $\tau$ 16 个 QR 正交 $Q$，五列：等距缺陷 / 轨道能量 / direct–lifted / 两头部 / 深度 $T$）；
  计划中的 `reproduce_table1.py`（Task D，**尚未产出**）。
- **状态**：proved（X1–X3 已显式写入定理；D4 S3 确认链闭合。Round 03 的 B 未覆盖本条
  （其范围是 R01-B 与 R02-D），故本条只有 D4 一次独立复核，没有第二轮）。
- **必须同时写的一句**（否则整条主张被误读）：定理是**族** $\{N_{d,\tau,T}\}_T$，不是单个网络；
  固定深度不可能（BND）。

### 3.3 C3 — 预测一致 ≠ 算子恢复

**陈述（正文可写的最强形式）**
(a) PE-3 ⇒ PE-2 且给出 $q=\sqrt{1-\mu/(4L^2)}$ 的几何压缩（任意 $m$）；PE-2 ⇏ PE-3（$\log t$）；
(b) 固定 $T$ 的 Gram 和与 PE-1 对重排不变，但 PE-2/PE-3/PE-4 对**整条序列**的重排不变性为假，
    且「同多重集、不同恢复极限」的反例必须新构造（A1-5/A1-6），不能由有限前缀的乘积差代替；
(c) 残差趋零与算子不恢复可以并存：$r_t\to0$、$\lVert E_t\rVert\downarrow\lambda=0.4871488244649379\ldots$、
    $E_t\to\lambda w^\top=(0.3444662372\ldots,-0.3444662372\ldots)$（$1\times2$ 行向量）；
(d) 缺口判据 $\Delta_{\mathrm{bud}}=0\iff\operatorname{ran}(W_g^*)\subseteq V$；伴随族周期轨道 $\Delta_{\mathrm{bud}}>0$。

- **一句话 novelty 风险**：「预测一致但参数不恢复」在系统辨识中是已知现象；若不以显式常数 $\lambda$
  与充要判据 $\operatorname{ran}(W_g^*)\subseteq V$ 为增量，且文献优先权仍为未审查，这条会被判为
  「把已知现象定量化」。
- **先行工作标签**：`条件下区别`（本稿的差别是**显式常数 + 非渐近判据**，不是发现现象）。
- **理论地址**：Thm 4.1（`thm:r02-pe-separations`，含修正后的 (f)）、Thm 4.2（`thm:r02-pe-suffices`，
  末句已撤回）、Prop 5.4（`prop:r02-gap`，判据已改正）、Prop 7.1（`prop:r02-separation`，维度已改正）；
  证明见候选稿附录 A.3、A.4 与 R01 `B_operator_gap/proof.md` §4、§6（B1 独立重建）。
- **实验地址**：Fig.12 → 正文 Fig.2（`fig:r02-operator-gap`；数据 `figures/fig_operator_gap_data.csv`，
  120 行精确有理数；生成脚本 `make_figure.py`）；计划中的 `finite_depth_grid.py` 与
  Fig.12 冻结查询对照（Task D，**尚未产出**）。
- **状态**：proved，但**三处必须按 corrected 写**（A1 的 (f)、A3 的末句、A4 的维度）；
  A2 的条件数从句一律不写（见 `claim_gate.csv` 的 REV-A2-*）。

**为什么这三条构成「一个故事」而不是三篇论文**：C1 说「目标是线性解 + 哪个归一化可实现」；
C2 说「这个解被一个共享几何的有限层网络精确算出」；C3 说「算得准（残差小）不等于算对（算子恢复）」。
三者共享同一组对象（$A$、$\kappa_t$、$L$、$G_\tau$、$E_t$），共享同一套证明工具（投影恒等式 + 预算望远镜 +
Fock 特征），并且**C3 的失败量恰好是 C1 的预算缺口**（$\lambda^2=\Delta_{\mathrm{bud}}$）——
这条等式是全文的铰链，必须在 §5 显式写出。

---

## 4. Boundary proposition（严格失败命题）

**选择**：从 A/B 的真实失败边界中选「**固定深度不足**」（A5 修正版 / Prop 6.3），不选 PE-2 不足、
也不选预算/几何边界。

**陈述（正文写法）**
> 不存在与 $T$ 无关的深度 $\ell$ 使 Theorem 6.1 的 $T$ 层精确性对一切 $T$ 成立。
> 见证在定理自身的族内：$d=1$、$Q=I$、$|\tau|<1$、$x_t\equiv a=1/\sqrt{2(1+\tau)}$（$G_\tau$-单位常值轨道），
> $L$ 为下三角全 1 矩阵，$v^0=0$，$\eta=1$，source-only 未归一化指数头；则对 $1\le\ell\le T-1$，
> $$\bigl[v^{(\ell)}-v^\star\bigr]_T=(-1)^{\ell+1}a\binom{T-2}{\ell},$$
> 故每个固定 $\ell$、$T=\ell+2$ 处误差绝对值为 $a>0$。

**为什么选它（证据强度匹配）**

1. **它是本文自己构造的边界**：不是从文献借来的反例，而是把 C2 的定理推到极限后剩下的那一步
   （族 vs 单网络）。删掉它，C2 会被读成「一个 Transformer 就能做」，那是**过度声明**。
2. **证据等级最高**：A5-1/A5-2 是解析证明 + 精确有理数逐项核对（`Fraction`，$2\le T\le8$、$1\le\ell\le T-1$
   全部匹配）；不依赖浮点、不依赖 60 位数值。
3. **量词已修好**：原证明对「任意 $v^0$」量化，而 Corollary 2 固定 $v^0=0$——A5 用真实族反例补上了这个缺口。
   这是本轮唯一「结论为真但证明无效」的条目，作为 boundary 最能体现「严格」二字。
4. **它有诚实的范围**：只否定**精确到达固定点**，不否定「任何固定层数的预测都不一致」。正文必须写这一句
   （A5 注 A5-4，`limitations.md` §4 同）。

**为什么不选另外两个**

- **PE-2 不足**：证据同样严格（$\log t$ 轨道，$\lVert E_t\rVert\ge e^{-\pi^2/6}\lVert E_1\rVert$），但它已经是
  C3 的组成部分（Thm 4.1(c) + Rem 4.7）。若再单列为 boundary，就是把同一命题算两次，违反「不堆命题」。
- **预算/几何边界**（周期轨道永不恢复算子，$\Delta_{\mathrm{bud}}>0$）：它比 boundary 更像**定理**
  （A3-4 对整族成立），放进 C3(d) 更合适；作为「失败命题」它反而会让人以为这是反例而非结构结论。

---

## 5. 闸门规则（正文禁止出现什么）

下列条目**不进 8 页正文**，全部有明确去向（详见 `claim_gate.csv` 的五条路由汇总行、
`ledger_routing.csv` 的逐行明细，以及 `manuscript_outline.md` §4）：

1. 六种 PE 的完整分离表（(a)–(e)）：正文只留 (a)(c) 与一句 (f)，其余进附录。
2. $\tau=0$ 的单独一节：压成 §4 的一个脚注（Rem 3.3 的奇偶解耦）。
3. 条件数从句：一律删除；只保留 A2-3 的条件版本进附录，且必须写 $\mu_*$ 与 $\sup_t\operatorname{cond}$。
4. 「预算不给速率」的一般族反例：一句话进 §3，构造进附录。
5. 仿射核与任意有限阶（`cor:porder`）：附录。正文只保留度量指数核。
6. 「不可写入」长表（12 条）：附录，正文不出现。
7. 任何 first / novel / new / 「首次」措辞：禁止（D6-60 = unverified）。
8. `9/7` 与 `0.4871` 的任何并列比较：禁止；两者必须分属 Fig.1 与 Fig.2 的独立句。

---

## 6. 与 R02 的关系（数字）

- R02 台账 60 条：47 proved / 5 refuted_as_stated / 1 refuted / 2 conditional / 4 unverified / 1 definition。
- 本轮 A/B 触发 **5 条降级为 corrected**（D6-23、D6-40、D6-50、D6-57、D6-59）、
  **1 条升级**（D6-28：unverified → proved，待合作者签字）、**3 条新增**（D6-23N、D6-25b、D6-50b）。
- 修订后（仍在 60 条内）：43 proved / 5 corrected / 5 refuted_as_stated / 1 refuted / 2 conditional /
  3 unverified / 1 definition = 60。新增 3 条后共 63 行。
- **原 60 行一字不改**；修订只出现在 `claim_gate.csv` 的 `status_revision` 段，并逐行给出
  旧状态 / 新状态 / 理由 / 影响位置。
- 路由（正文/附录/脚注/暂留/不写入）：14 / 27 / 3 / 4 / 12 = 60。逐行明细在 `ledger_routing.csv`
  （60 行：id / R02 路由 / C 路由 / 状态 / 理由）；`claim_gate.csv` 只保留五条汇总行与完整 id 列表。
  R02 原有 21 条 main 中，
  **7 条降为附录**（D6-12、D6-14、D6-20、D6-23、D6-29、D6-30、D6-52），其余 14 条留正文。

---

## 7. 本文件的边界（哪些话不能说）

1. **没有做文献综述**。所有「先行工作」判断基于 D6 的题录级检索与本轮内部定位，`fulltext_read = no`。
   正文不得出现优先权断言。
2. **Task D 的实验尚未运行**。`reproduce_fig1.py` / `reproduce_table1.py` / `finite_depth_grid.py` /
   Fig.12 冻结查询对照都是**计划地址**，不是证据。正文的实验支撑目前只有原稿 Fig.1、Table 1 与
   D6 的 Fig.12（精确有理数重生成）。
3. **PE-5 ⇒ PE-3 是 B 的新证明**，未经第三方审阅；只能进附录、且标 `proved (B, pending sign-off)`。
   签字前不得写「等价」。
4. **A3 的抽象反例不是伴随族的参数点**；只能作为「一般陈述为假」的证据，不能写成「伴随族里有 $\Delta=0$」。
5. **PE-3 不必需**只对投影积成立；对某个 AR 模型未构造（B `limitations.md` L-B2-3）。
6. **A5 的边界只到「精确到达」**；不得升级为「任何固定深度预测都不一致」。
