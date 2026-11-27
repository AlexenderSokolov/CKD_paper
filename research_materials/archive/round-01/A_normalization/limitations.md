# Task A 边界、反例、失败尝试与未解决问题

> 本文件只记录**负结果与限制**。凡与此处冲突的正面表述以本文件为准。

---

## 1. 结论的适用范围（不能越界的地方）

1. **固定点 ≠ 有限深度。** P2 的"同一固定点"只对 $Av=(A-D_A)\hat y$ 的解集成立。
   有限层输出由 $I-\eta A$ 决定（P4），两者不同；$2\times2$ 与 $3\times3$ 的精确反例见
   `results.json` 的 `EX_A/EX_B/EX_C`：$2\times2$ 中 `raw` 深度 1 给 $(0,1)$、
   `row(raw)` 给 $(0,1/2)$，而两者固定点都是 $(0,1/2)$。
2. **固定点 ≠ 最优解。** 迭代没有标量目标（`statement.md` §4 第二行）。任何"最小化某损失"的说法
   都需要额外证明，本文没有。
3. **固定点 ≠ 算子恢复。** 本文只描述 $(v^*_t,r_t,W_t)$ 的代数结构；$W_t\to W_g$ 属 `thm:budget`
   的范畴，且需要可实现性假设 A6，本任务**不主张**。
4. **线性核的实验不是 attention。** `prop:counterexample`、`thm:budget`、Fig. 1 用 $K=p^\top q$，
   可出现负值；由 P9(i)，任何指数头都无法实现它们。反之，`prop:attention` 的双头只实现指数核的
   `source`/`row(source)`。两者不可互相引用为同一实验（D1 工作表 R-02、R-04）。
5. **$T\to\infty$ 未处理。** 所有命题都是固定有限前缀 $T$。本文不讨论 $T\to\infty$ 时 $v^*_T$ 的极限、
   极限与求和的交换、或 $\kappa_t$ 无界的情形（见 §4 Q2）。
6. **不假设 $K$ 对称。** 这是优点（只用到下三角），但也意味着本文的公式对"行/列索引不对称"的
   非对称核同样成立——不要把它误读为"$K$ 必须对称"。

---

## 2. 反例与退化情形清单（全部可精确复核）

| 编号 | 情形 | 数据 | 结论 | 位置 |
|---|---|---|---|---|
| C1 | 有符号核下 $\bar A_{tt}>1$ | $p_1=(1,-1)$，$p_2=(-2,1)$，$K=p^\top q$ | $\bar K_{22}=5/2$，$\rho(I-\bar K)=3/2$，$\eta=1$ 时 $v_2^{\ell+1}=-\tfrac32v_2^\ell-\tfrac32y_1$ **发散**，固定点仍 $=-\tfrac35y_1$ | `checks.py` P5；`proof.md` §6 |
| C2 | 行和为 0 | $p_2=(-1,1)$，$p_1=(1,-1)$ | 第 2 行和 $=0$，$\bar K$ **未定义**（0/0） | 同上 |
| C3 | 未校正的双头无法匹配 | 原稿构造去掉 $-\ell_s$ | 第 $t$ 行失配 $e^{\kappa_t}-e^{b}$；单常数 $b$ 仅在 $\kappa_t\equiv b$ 时匹配 | `checks.py` P6 |
| C4 | 负核不可实现 | $a=(2,1)$，$b=(-3,2)$ 的线性核 | $a^\top b=-4$；指数头权重恒 $>0$，无法给出负权 | `checks.py` P9；`proof.md` §10 |
| C5 | 零核 | $K\equiv0$ | $\kappa_t=0$ 违反 A1；更新为恒等，**每个** $v$ 都是固定点 | `checks.py` P10 |
| C6 | 部分零对角 | $\kappa_{t_0}=0$，同行有非零非对角元 | 第 $t_0$ 行不含 $v_{t_0}$，成为约束；一般无固定点，$v_{t_0}$ 冻结 | `proof.md` §11(a) |
| C7 | 秩一核 | $K=uu^\top$ | 两种归一化都退化为 lag-1 预测器；`raw`: $v_t^*=u_{t-1}y_{t-1}/u_t$，零残差 $\iff u_ty_t$ 常数 | `checks.py` P10 |
| C8 | 步长边界 | $A=\mathrm{diag}(2,2,2)+$ 严格下三角，$\eta=1$ | $I-\eta A$ 有特征值 $-1$；$\rho=1$，迭代不收敛（$v^\ell$ 振荡） | `checks.py` P4 |
| C9 | 常数但错误的 $\rho$ | P7 的失配，$\rho_t\equiv\rho\ne1$ | 固定点被缩放 $\rho$ 倍——**不是**零操作；P2 的行不变性不适用 | `proof.md` §8 注 8.1 |
| C10 | 交叉差分 | $d=2$ 随机 $p$，$T=5$ | $\log|p_t^\top Gp_s|$ 的 $2\times2$ 交叉差分非零，故不可加分离 | `checks.py` P9 |
| C11 | 低温遮蔽 | $b\ne u_{tt}$ 但某过去分数严格主导两个分母，$\tau=0.05$ | $\rho_t\to1$ 而失配仍存在：低温柔**掩盖**失配，不消除它 | `checks.py` P8 |

**关于"数值巧合"的三条纪律**（本文已按此执行）：

- 任何"两格相等"的经验观察必须同时报告 $K_{21}$、$\kappa$、$y$；当 $K_{21}=0$ 或 $y_1=0$ 时
  相等来自退化而非等价（`proof.md` 注 4.2）。
- 任何"分母匹配"的 $\tau$ 扫描必须在 $b\ne u_{tt}$ 下做；若 $b=u_{tt}$，匹配对所有 $\tau$ 精确成立，
  扫描会给出平凡的全 1，不能据此宣称"匹配是近似的"（见 §3 失败尝试 (b)）。
- 固定点用**有理数前代**独立求解，浮点只作交叉验证（`checks.py` 的 `Fraction` 路径）。

---

## 3. 失败尝试记录（真实发生，供合作者避坑）

**(a) 把 (7) 误向量化为 $A(v-\hat y)$。**
第一版脚本写成 `v = v - eta*A@(v-yhat)`，于是第 $t$ 行的对角项变成 $A_{tt}(v_t-y_t)$ 而非 $A_{tt}v_t$，
固定点系统性偏移 $A^{-1}D_A\hat y$，数值上表现为 $\|v^\ell-v^*\|$ 不收敛。修正为
$v\leftarrow v-\eta(Av-A_<\hat y)$ 后误差 $10^{-15}$。**这是本任务最容易犯的错**，已在 `proof.md` §0 显式标注。

**(b) 温度检验的平凡匹配。**
第一次检验 $\tau\to\infty$ 时取 $b=0$，而原稿构造恰有 $u_{tt}=0$，于是 $Z^-\equiv Z^+$ 对**所有** $\tau$ 成立；
若只看数值就会得到"匹配与温度无关、误差恒为 0"的错误印象（其实是精确匹配）。改用 $b=-0.3$ 后才看到
$\rho_t-1\propto1/\tau$ 的标度律。**教训**：$b$ 与 $u_{tt}$ 的差才是失配的自由度。

**(c) 误以为 $\mathrm{row}(L)=\mathrm{row}(K)$。**
两者行和不同，矩阵一般不相等；只有固定点相同（P2）。该断言已从检查中删除，替换为
"矩阵不同、固定点相同"的联合断言（`checks.py` P5）。

**(d) 误以为 $T-1$ 层不够。**
初版断言"$T-1$ 层不到固定点"，数值给出 $4\times10^{-16}$。原因：$v^0=0$ 时
$(I-A)^{T-1}(v^0-v^*)$ 只有一个可能非零元，而它乘的是 $(v^0-v^*)_1=v^*_1=0$。
正确陈述：$v^0=0$ 时 $T-1$ 层已足够，一般 $v^0$ 才需 $T$ 层（P4(c)）。

**(e) 秩一核的零残差条件写错。**
初版写"$r=0\iff y\propto u$"，正确为 "$u_ty_t$ 为常数"（`raw`）；
$Y\propto u$ 只在 $\kappa$ 恒定时才等价。

**(f) 用非单位对角的 $K$ 检验"$T$ 层终止"。**
初版 $3\times3$ 例取 $\mathrm{diag}K=(1,4,9)$，但 `raw` 的 $A_{tt}=\kappa_t$，$\eta=1$ 不但不幂零、
还因 $|1-4|>1$ **发散**。改用单位对角的 $L$（即 `source`）才正确。**教训**：
"$T$ 层精确终止"是 $A_{tt}=1$（$L$ 或 $d_t=1/\kappa_t$）的性质，**不是** `raw` 的性质；
对 `raw`，$\eta=1$ 只有在 $\kappa_t\equiv1$ 时才幂零，而那时 `raw`$=$`source`。

---

## 4. 未解决问题（给数学合作者的清单，按重要性排序）

**Q1（最重要）是否存在 $v^*$ 的变分/最优性刻画？**
目前只能说"无标量目标"。若 $v^*$ 是某个加权最小范数解或某个 KRR 问题的解，就能把 A 与
`thm:budget`、`cor:porder` 统一起来。本文未能找到；不建议在论文中暗示存在。

**Q2 无穷前缀极限。** $v^*_T$ 是否收敛？在 $c=1/\kappa$、$\kappa_t\le\kappa_{\max}$、A6 下，
`thm:budget` 给出 $\sum\|r_t\|^2<\infty$，但这不直接给出 $v^*_T$ 的极限（$v^*_T$ 依赖全部历史）。
`raw` 在 $\kappa_t\to\infty$ 时 $h_t=\kappa_ty_t$ 不可实现，是否必然发散？未证。

**Q3 P3(iv) 的例外分类。** 当 $K$ 分块下三角（某些 $(K^{-1})_{ts}=0$）时，非恒定 $c$ 也可能保持固定点。
完整的"何时列标度可吸收"分类未做；目前只有充分条件（$\kappa$ 常数）与一般位置的充要条件。

**Q4 失配迭代的收敛性。** P7 假设 (8.1) 收敛。$\rho_t\in(0,\infty)$ 有界时是否总能收敛？
需要 $\max_t|1-\eta W_{tt}/Z^-_t|<1$ 之类的条件，但 $\rho_t$ 同时改变目标项，谱分析不再是纯三角的。
未证。

**Q5 P6 的开集假设是否本质？** 若分数阵列被约束在低维流形上（例如所有 $u_{ts}$ 由单一标量参数化），
$\tau_+\ne\tau_-$ 也可能"碰巧"匹配。P6 的正确读法是"对一般数据"；对特定数据的例外未分类。

**Q6 多头/可学习温度的推广。** 真实 Transformer 的每头温度、每头 $G$ 都可学习；P6 的"同 $G$、同 $\tau$"
条件在训练后会漂移。需要"近似匹配"的定量版本（P8 只给了一阶）。

---

## 5. 与原稿的具体冲突与建议改写（**未修改 `paper/`**）

| 编号 | 位置 | 现状 | 问题 | 建议（diff 文本，供作者决定） |
|---|---|---|---|---|
| S1 | `03_main_results.tex` L100–101 | "The row-normalized matrix has the same fixed point and positive diagonal at most one; its depth convergence also holds for $0<\eta<2$." | 仅当 $L\ge0$ 时 $\bar L_{tt}\in(0,1]$；线性核下可 $>1$ 或 $\le0$，$\eta=1$ 发散（C1） | 句首加 "When $L\ge 0$ (in particular for the exponential kernel),"，并补 "$\bar L_{tt}=1/\sum_{r\le t}L_{tr}$" |
| S2 | `02_framework.tex` L88–90 | "Both $L$ and $\bar L$ have the same fixed point, since positive row scaling leaves a triangular fixed-point equation unchanged." | 结论对，但"same fixed point"易被读成"same objective"；且未说明有限层不同 | 改为 "have the same **fixed-point set** … the depth iterates differ, and neither corresponds to a gradient flow of a scalar objective" |
| S3 | `03_main_results.tex` L21–22 vs `appendix_core.tex` L14–19 | 两处 "unnormalized" 含义不同 | 二义（D1 工作表 R-01） | 分别改为 "kernel-uncorrected ($c_t=1$)" 与 "denominator-free" |
| S4 | `02_framework.tex` L78–86 (`prop:attention`) | "a zero-score, zero-value boundary source … matches the two normalizers" | 只说充分；未说"BOS 分数等于自分数"是充要 | 补 "(and this is necessary: the two normalizers agree for all $t$ iff the BOS score equals the self score)" |
| S5 | `03_main_results.tex` L45–74 (`thm:budget`) | 隐含 $y_t=W_g\phi_t$ 与 $\kappa_t>0$ | 假设未写全（D1 工作表 V-17） | 在定理陈述中显式列出 A6 与 A1 |

以上只是文本建议；按 spec 要求**没有改动** `paper/` 任何文件。

---

## 6. 文献核查记录（仅用于"经典 / 候选"的定位，不作 novelty 断言）

- **Kaczmarz 型键范数归一化**：Zou, Ren, Liu, *Kaczmarz Linear Attention*, arXiv:2605.08587
  （`cit_01M876QJQ2RJWX1BXN9P68FX82`）。摘要明确给出动态步长
  "$\beta_t=\eta_t/(\|k_t\|_2^2+\varepsilon)$"，即在 online-regression/delta-rule 目标下按键范数归一化残差更新。
  这说明**核校正作为 Kaczmarz 步长**在序列模型文献中已有对应；本文的 P1/P2 只是其代数重述，
  **不构成新结果**。
- **softmax 分母与 sink**：Ran-Milo, *Attention Sinks Are Provably Necessary in Softmax Transformers*,
  arXiv:2603.11487（`cit_01M876QJQGBDZ2AYGM94DV34CZ`）；
  Zuhri et al., *Softpick: No Attention Sink, No Massive Activations with Rectified Softmax*,
  arXiv:2504.20966（`cit_01M876QJQBG24MDC9CN4WZW7F7`）。两文都研究"固定、内容无关的位置主导 softmax 分母"，
  与本文的 BOS 槽 / 分母匹配（P6）现象同源。**本文未逐条核对这些文献的定理内容**，
  故只把它们作为"该现象已被研究"的旁证，不引用其结论。
- **结论**：P3/P5/P6/P7/P9 的**组合形式**在本文检索范围内未见相同表述，但**未做系统检索**，
  只能标为"候选，需文献确认"。任何"首次/新结果"的措辞都不应写入论文。

---

## 7. 证据等级与不可越界推论

| 结果 | 等级 | 可否写入论文 |
|---|---|---|
| P1（主公式） | 原稿直接推论 + 本文推广 | 可（作为 `lem:target` 的等价改写，注明任意 $c$） |
| P2（行不变性） | 经典（左预条件不改变解）+ 原稿一句话 | 可，但须写明"固定点集合" |
| P3（列差公式） | 解释性补充 | 可作附录命题；需文献确认是否已有 |
| P4（谱判据/幂零） | 经典（三角阵谱、Richardson） | 可，属教科书事实 |
| P5（适用范围修正） | 本文反例 | **应当**写入（修正原稿的无限定句） |
| P6（分母匹配充要） | 解释性补充 | 可作附录；建议标"elementary" |
| P7（失配项） | 候选新结果 | 仅在附录，标"candidate" |
| P8（温度一阶） | 候选新结果（平凡展开） | 不建议单独成命题 |
| P9（实现对象/两障碍） | 解释性补充 | 可作 remark |
| P10（退化） | 解释性补充 | 可作 remark 或脚注 |

**不可越界推论**：
1. 不得由 P2 推出"$L$ 与 $\bar L$ 优化同一目标"。
2. 不得由 P4(c) 推出"$\bar L$ 也在 $T$ 层内精确"（C1 与 EX 反例）。
3. 不得把 C1 的发散读成"固定点不存在"——固定点存在且与 `source` 相同，只是 $\eta=1$ 的迭代不稳定。
4. 不得把 P9(vi) 的"可实现"读成"raw 是合理选择"：raw 拟合 $\kappa_ty_t$，$\kappa$ 变化时不可实现，
   这正是 `prop:counterexample` 的机制。
5. 不得把本文的 $[\mathrm{diag}\kappa,K^{-1}]y$ 与 `thm:budget` 的误差界混为一谈：
   前者是**固定点之差**（代数恒等式），后者是**残差能量**（需要 A6）。

---

## 8. D5 整合审计追加记录（2026-11-25，由 D5 追加，未改动上文）

> 本节只登记**跨任务整合**时发现的表述层问题；D2 的数学命题与状态不变。

- **D5-A-01（表述过强，待合作者定稿）**：`statement.md` §3 P1"含义"段写"$W_t$ 随 $t$ 变化，
  即使在深度固定点也不收敛为常数"。Task B 在具体轨道上证明了相反的**收敛性**：
  $W_t\to W_\infty\ne W_*$（`B_operator_gap/statement.md` T3/T6）。准确表述应为
  "不存在对全部 $t$ 通用的单一算子；运行序列是否收敛是另一个问题，且收敛也未必到 $W_*$"。
  这是措辞冲突，不影响 P1 的公式与证明；D5 未改原文，仅在报告中列为"待合作者判断"。
- **D5-A-02（状态标签补全）**：`statement.md` §6 的表把 P1–P10 全列为 `proved`，但正文有两条
  `refuted` 读法未单列：P5 对原稿"row-normalized 正对角 $\le1$"的**无限定读法**（有符号核），
  以及 P6 推论 7.3"任意未经校正的双头自动实现 raw row-softmax"。D5 在 `00_CROSSREF.csv`
  中以 `A-REF-1`、`A-REF-2` 两条单列，状态 `refuted`；原 P1–P10 的 `proved` 不变。
- **D5-A-03（证据等级编号冲突）**：本文 L1–L4（L1 原稿已证 / L2 原稿要点式 / L3 本文独立证明 /
  L4 候选）与 D1 `00_WORK_MAP.md` §3 的 L1–L3（L1 原稿 / L2 本轮候选 / L3 历史实验）**同号不同义**。
  最终报告 `ROUND_01_REPORT.md` 改用文字三层级（原稿已有 / 本轮候选 / 历史实验），不再使用 L 编号。
- **D5-A-04（跨任务编号碰撞）**：本文的 P7/P8/P9 与 Task B 的 P7/P8/P9 是不同命题。最终报告统一用
  `A-P*`、`B-*`、`C-*` 前缀；阅读单独文件时须带目录名。
