# Task C 限制、未证事项与风险清单

> 本文件按 SPEC 的五状态词（`proved / conditional / unverified / refuted / blocked`）逐条记录
> Task C 的边界。凡本文件未列 `proved` 的陈述，论文中不得当作结论使用。

---

## 1. 范围与输入

- 本任务只处理 **Task C**（两套尺度下的统一预算）。不修改 `paper/`；不访问 GitHub / Notion；未上传原稿。
- 未做**文献检索**（SPEC 不要求；E 任务负责 novelty）。因此一切"首创/首次"表述均为 `unverified`。
- 输入为 R02 handoff 内的 `ROUND_02_FULL_SPEC.md`、`sources/CKD_Round01_Input_v2.zip`（原稿）、
  `sources/CKD_R01_RESULTS_v2.zip`（R01 A/B/C 结果）。未使用 R02 之外的任何外部数据。
- 原稿只读；所有"修正版"写在 `paper_candidate.tex`，未回写 `paper/`。

---

## 2. 状态边界（逐条）

| 编号 | 状态 | 边界说明 |
|---|---|---|
| C-L1, C-L2, C-L3, C-L4 | `proved` | 抽象引理与 HS 表示的证明不依赖族；常数 $d/(1-\tau^2)$ 依赖 $Q^{\trans}Q=I$。 |
| C-T1, C-T2 | `proved` | 依赖 $p_1\ne0$、$\lvert\tau\rvert<1$、$Q\in\Ocal(d)$。C-T2 的归一化在 $s_\tau=0$ 时无定义。 |
| C-T3 | `proved` | "$\iff s_\tau=1$"需要 $y_1\ne0$ 且 $p_1\not\parallel p_2$；否则有退化例外（§10.8）。 |
| C-P1（缺口等式） | `proved` | $\Delta$ 存在且 $= \lim\lVert W_g-W_N\rVert^2$；不需要任何附加假设。 |
| C-P1（恢复判据） | `conditional` | 只在"轨道从 $t=1$ 起周期（$p_{t+P}=p_t$ 对所有 $t\ge1$；族内 $C$ 可逆，故等价于最终周期）"下证明。**一般轨道**的 $W_N$ 收敛是 von Neumann 型乘积投影问题，本任务不声称；$\dim V<\infty$ 本身**不够**（F6 的慢旋转反例：$V=\R^2$ 但 $\Delta=\lambda^2>0$）。 |
| C-P2 | `proved` | 命题是"预算的假设不蕴含速率"，用一族显式实例证明；**不是**说"本族轨迹可以任意慢"——族内速率由角度结构决定（例如 2 维旋转为几何速率或有限终止）。 |
| C-P3 | `refuted`（字面）/ `proved`（补 (H3) 后） | 只针对原稿 `thm:budget` 的**假设列表**；不否认其证明在 (H3) 下的正确性。 |
| C-P4 | `proved` | 有限输出维数、有界 $W$；无限输出维数时 HS 才是实质限制（D6）。 |
| C-P5 | `proved` | 一般 $Q$ 的常数；但 $Q\notin\Ocal(d)$ 时轨道可无界，第二个不等式（$\sum\lVert r_t\rVert^2$）未必有意义。 |
| C-P6 | `proved` | 边界逐条见 `proof.md §10`。$\lvert\tau\rvert=1$ 时预算**不适用**（表示失效），不是"常数无穷大"。 |
| C-R1, C-R2 | `proved` / `conditional` | C-R2 的"conditional"仅指"R01 的句子若按同一轨迹读则错"；其作为另一条轨迹的陈述为真。 |
| C-X1 | `proved` | 与 Task B 的常数/系统一致性核对；Task B 的 AR(2) 不在族内。 |
| C-N1 | `unverified` | 首创性未检索。 |

`blocked`：无（无缺失输入）。

---

## 3. 证明层面的具体限制

1. **精确可实现 (H3) 不可去**。去掉后恒等式变为含交叉项的 (3.1)，且可构造 $\sum\lVert r_t\rVert^2$ 发散而右端有界的
   反例（D1/D2）。这不是"证明技巧"缺口，而是命题本身需要该假设。
2. **$\kappa_t>0$**。指数核自动满足（$\kappa\ge1$）；线性核在 $p_t=0$ 处失效（D3）。论文若换核必须显式声明。
3. **$W_0=0$**。非零 $W_0$ 把常数改为 $\lVert W_g-W_0\rVert^2$ 并一般改变固定点（E6/E7）。"初值项"与深度初值
   $v^{(0)}$ 不可混淆。
4. **恢复判据的"周期轨道"假设**。若审稿人要求稠密轨道（如 $\tau=3/5$、$Q=-1$ 的无理旋转），
   需要 $\prod_t P_t\to P_{V^\perp}$ 的强收敛；这是经典乘积投影问题，本任务不声称。R01-B 的慢旋转反例
   （F6，$\lambda\approx0.176734$）说明 $\dim V<\infty$ 不能替代该假设。
5. **指数核的符号验证方式**。$\exp(a)$ 是超越数，sympy 不能直接约简 $e^{-6}e^{-1.5}=e^{-7.5}$。
   本任务用替换 $\exp(a)\mapsto z^{Ma}$（$Ma\in\mathbb Z$）在 $\mathbb Q(z)$ 中验证恒等式；其合法性依赖
   $X^M-e$ 在 $\mathbb Q(e)\cong\mathbb Q(t)$ 上不可约（Eisenstein at $t$）。这验证的是**代数恒等式**，
   不是数值近似；但它不能替代对真实核的收敛性证明（本任务的收敛性来自抽象引理，与核无关）。
6. **C-P2 的实例不在 Theorem 3 族内**。它是 2 维线性核、单位特征、$\kappa_t=1$ 的抽象实例，满足预算的全部假设。
   这足以证明"假设不蕴含速率"，但不能被读成"族内存在任意慢的轨道"。

---

## 4. 未做 / 不可声称

- **文献首创性**（`unverified`）：未检索 "two-scale residual budget"、"Hilbert–Schmidt kernel regression
  residual identity" 等；E 任务负责。
- **有限深度**：预算关于固定点；$v_T^{(\ell)}$ 的误差未在本文处理（原稿 `prop:depth` 单独控制）。
- **注意力实现**：本文只做数学预算，不涉及 prepared-token 构造是否可实现（Task B）。
- **噪声 / 近似目标**：只给出失配恒等式（3.1），未给带噪声的界（正负交叉项无法统一控制）。
- **无限输出维数**：未展开（D6 只给反例说明 HS 是实质的）。
- **$d>3$ 的符号检查**：A2 到 $d=3$；更大 $d$ 只做了数值（H1 到 $d=3$）。
- **一般 $Q\notin\Ocal(d)$ 的数值扫描**：未做；只做了常数的符号推导（A2）。
- **常数锐性**：未讨论 $d/(1-\tau^2)$ 是否在某个轨迹上可取；只知道在有限维张成时预算可取等（E8、F2a）。

---

## 5. 数值的角色与误差

- 所有决定性断言都有精确（`fractions.Fraction`）或符号（`sympy`）检查；浮点只用于：
  F1（$T=600$ 的族内轨迹，验证 $\Delta>0$ 与跨度公式一致到 $10^{-6}$）、
  F3（$T=4\times10^5$，局部指数）、F6（$T=2\times10^5$，复现 R01-B 的 $0.176734$）、
  H1（24 个族内实例，最大恒等式误差 $2.5\times10^{-14}$）。
- F1 的 $r_T$ 报"机器零"依赖浮点下溢；精确陈述是 $\lVert r_t\rVert\to0$ 且 $\Delta>0$，见 `proof.md §8.1`。
- 指数核在 $s$ 较大时 $\kappa=e^{s^2}$ 可能溢出浮点；本任务的精确检查用 $s=2$（$\kappa=e^4$）与 $s=1$，
  数值扫描把 $p_1$ 归一到 $G_\tau$-单位能量。

---

## 6. 风险与需合作者确认的问题

1. **恢复判据的一般化**：能否对族内稠密轨道证明 $\prod_tP_t\to P_{V^\perp}$？若不能，论文只能把它写成
   "eventually periodic" 版本（本文件的写法）。
2. **"度 1 ⊂ V" 的可判定性**：对无理旋转轨道，$V$ 无限维，判据是否退化？数值上 $W_N$ 收敛很慢，未定论。
3. **原稿 `thm:budget` 的措辞修补**：建议在假设句加 "and $y_t=g(p_t)$ for all $t$, with $\kappa_t>0$ and
   $W_0=0$"；需作者确认是否愿意改动定理陈述（一行）。
4. **两套约定的论文写法**：本文件建议把它们写成"two data sets, same algorithm"，并明确 $s_\tau^2$ 只是
   单位换算；若审稿人希望只保留一套，建议保留归一化版（常数 $e\,d/(1-\tau^2)$，与 `app:geometry` 的
   $\kappa_t=e$ 一致）。
5. **与 Task B 的符号统一**：Task B 的 $\kappa_t=\lVert p_t\rVert^2$ 与本任务的 $e^{s^2}$ 不可互换；
   合并进论文时需在记号表里分列。

---

## 7. 复现

```
cd results/C_budget_scale
python3 check_scale.py            # 50 checks, ~9 s, writes results.json
```

环境：Python 3.12、sympy 1.14.0、numpy 2.5.3（见 `results.json` 的 `python/sympy/numpy` 字段）。
日志：`logs/check_scale.log`（完整 stdout）、`logs/run.log`（调用与环境）。
`paper_candidate.tex` 可在 `pdflatex` 下独立编译（两遍；仅 `thm:geometry`、`thm:budget`、`eq:features`
四个**论文内部** label 在独立编译时未定义，插入论文后自动解析）。
