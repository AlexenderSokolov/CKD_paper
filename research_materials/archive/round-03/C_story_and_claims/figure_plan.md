# 图与表计划（每行一图，含「删了谁失支撑」）

> Round 03 · Task C。目标：8 页正文里 **2 张数据图 + 1 张表 + 1 张可选地图**。
> 纪律：**任何数字都不是从渲染图里读回来的**；图由其数据文件直接画出，数据文件由脚本生成。
> 现有可用资产来自 D6（`make_figure.py` / `fig_operator_gap_data.csv`，120 行，精确有理数）与原稿
> （`fig:normalization` / `tab:identities`）。Task D 的复现脚本**尚未产出**，凡涉及处一律标 `planned`。

---

## 1. 计划总表

| 图号 | 标题（正文用） | 要回答的问题 | 数据源 / 脚本 | 证据等级 | 对应 claim | **若删则哪条 claim 失去支撑** | 页预算 | 状态 |
|---|---|---|---|---|---|---|---|---|
| **Fig.1** | *What source normalisation changes* | 源归一化改变的是目标还是单位？（raw 核是否停在 $9/7$，两种修正是否到数值精度） | `paper/data/normalization.csv`（400 行 × 6 列）；原稿 `04_numerical_illustration.tex`；D 计划 `reproduce_fig1.py` | 原稿图 + 参考曲线；**重算未做** | C1 | **C1**：没有它，「源归一化改变目标」只剩解析论证；且 $9/7$ 失去图形见证（仍可由 Prop 2 支撑） | 0.30 p | 可用（原稿）；重算 planned |
| **Table 1** | *The shared geometry is realisable* | $G_\tau$ 等距、轨道能量、direct–lifted、两头部、深度 $T$ 五项在同一构造里是否同时成立？ | `sections/geometry_rows.tex`（3 行成品值）；构造细节在 `appendix_core.tex` §A.4；D 计划 `reproduce_table1.py` | 原稿表；**只用成品值**，重算需自造 16×3 个 $Q$ | C2 | **C2**：删掉后 C2 只剩定理，没有任何构造侧数值检查；审稿人会问「权重真的存在吗」 | 0.25 p | 可用（原稿）；重算 planned |
| **Fig.2** | *Consistent predictions, unrecovered operator* | 残差趋零时算子误差是否也趋零？ | `fig_operator_gap_data.csv`（120 行，`t,r_abs,E_norm`）+ `make_figure.py`；D6 精确有理数 | 精确有理数重生成（可复算） | C3 | **C3**：核心图示；删掉后「一致 ≠ 恢复」仍由 Prop 7.1 证明，但全文最强的视觉论证消失，且 §5 会变成纯公式节 | 0.35 p（通栏） | 可用（D6） |
| **Fig.3** | *Map of the three claims* | 三个 claim 如何串成一条线？（目标 → 几何 → 一致 vs 恢复） | 手绘 TikZ，无数据 | 示意（非证据） | 无（导航） | **无**：删掉不损失任何 claim，只损失读者导航 | 0.30 p（单栏） | 可选，第一顺位可删 |
| **Fig.4** | *Finite-depth grid*（计划） | 固定点误差与有限层误差在 $T\times\ell$ 网格上如何分离？unnormalized 与 row-softmax 是否分开？ | D 计划 `finite_depth_grid.py`（**未产出**） | 计划 | BND（+ C2） | **BND**：当前 BND 的证据是 `a5_fixed_depth` 的精确有理数，不依赖此图 | 0.35 p（若加则压 §7/§8） | **planned，不承诺** |

**结论**：可删的两项是 Fig.3（无 claim 依赖）与 Fig.4（未产出，不承诺）；**不可删**的是 Fig.1 / Table 1 / Fig.2，
它们分别是 C1 / C2 / C3 的唯一实验锚点。

---

## 2. 与 D2 的最小新实验挂钩（一一对应）

D2 的规定（`R03_SPEC_DIGEST.md` §4）是：`T×ℓ` 误差网格，**unnormalized source-only 与 row-softmax 分开**，
**fixed-point 与 finite-layer 误差分开**报告；固定点恢复 vs 算子恢复用旧 Fig.12 的冻结查询/全历史满秩对照。
本计划的挂钩方式：

| D2 要求 | 本计划的落点 | 状态 |
|---|---|---|
| $T\times\ell$ 网格（两头部**分开**） | Fig.4 的两个面板：左 unnormalized source-only，右 row-softmax；两面板共享 $T$、$\ell$ 轴 | planned |
| fixed-point 误差 vs finite-layer 误差**分开** | Fig.4 的两条曲线族：实线 = $\lVert v^{(\ell)}-v^\star\rVert$（有限层），虚线 = $\lVert v^{(T)}-v^\star\rVert$（固定点侧，恒 0） | planned |
| 固定点恢复 vs 算子恢复 | Fig.2 面板 (b)（$\lVert E_t\rVert$ 的常值极限）+ 一条「全历史满秩但 $\Delta_{\mathrm{bud}}>0$」的注记 | Fig.2 可用；注记文字化 |
| 共享 $G_\tau$ 族同 $\tau$ 不同 $Q$ 的构造检查 | Table 1（16 个 $Q$ / $\tau$，三档 $\tau$） | 原稿成品值可用 |
| **不得**把只验证定理恒等式写成模型性能 | 所有图注加一句「这是构造检查，不是训练或性能实验」 | 文本纪律 |

**最低可发表配置（若 Task D 未运行）**：Fig.1 + Table 1 + Fig.2 + §6 的精确有理数表。
此配置下 C1/C2/C3 各有锚点，BND 由 `counterexamples.py::a5_fixed_depth`（精确分数，$T\le8$）支撑；
正文必须写明「D2 网格未纳入本稿」。

---

## 3. 与旧 Fig.12 冻结查询的关系（必须写清的出处问题）

- 旧 Fig.12 的入口是 `CKD_Round01_Input_v2.zip::evidence/{fig12_original_old.png,
  fig12_residual_operator_summary.json}`，字段为 `projection_product_norm / coverage /
  final_block_min_eigenvalue`。
- **包内没有生成脚本**，R01 的 `limitations.md` N2 已把这些字段标 `unverified`。
  因此：**冻结查询只能按 JSON 定义重建，且只能作一致性对照，不能作证据**。
- 本计划的 Fig.2 **不读旧图、不读旧 JSON 的数**：它与旧 Fig.12 是同一条轨道、同一批常数，
  但数据由 `make_figure.py` 用精确有理算术重新生成（120 行 CSV）。旧 JSON 若被引用，只允许写成
  「与 R01 冻结查询的定性结论一致」，并标注 `unverified`。
- 题注必须包含原稿 `fig:r02-operator-gap` 已有的那句：**这不是 Proposition 2 的 AR(2) 轨道**
  （$x_{t+1}=-x_t-x_{t-1}$，raw 核，$9/7$）——两个数不得合并。

---

## 4. 每图题注的必备要素（写作检查清单）

| 图 | 必备句 |
|---|---|
| Fig.1 | ①$T=400$，横轴 context position；②raw 欧氏线性 / source-normalized / $G_{1/2}$ 三条曲线的核与归一化；③低于 $10^{-15}$ 显示为绘图下限；④「raw 的平台是 $9/7$，属 Proposition 2 的轨道」 |
| Table 1 | ①$d=4$，$\tau\in\{.2,.4,.7\}$，每档 16 个 QR 正交 $Q$（正对角修正）；②五列各查什么；③seed 20260919；④「构造检查，不是模型性能」 |
| Fig.2 | ①轨道 $x_t=47/40-(7/8)5^{-t}$，源归一化投影更新，$W_0=0$；②面板 (a) $\lvert r_t\rvert$ 与 $12\cdot5^{-t}$；③面板 (b) $\lVert E_t\rVert$ 纵轴放大区间、$\lambda$ 虚线与 $364/(545\sqrt2)$ 点划线；④「精确有理数生成」；⑤**与 $9/7$ 无关** |
| Fig.3 | ①「示意图，不是数据」；②三个方框对应 §3/§4/§5；③boundary 用虚线框 |
| Fig.4 | ①「unnormalized source-only 与 row-softmax 分开」；②「fixed-point 与 finite-layer 分开」；③「$v^0=0$」 |

---

## 5. 生成与复现纪律

1. 每条曲线/每个点由一个数据文件驱动；数据文件由脚本在**精确有理数或高精度浮点**下生成。
2. 图注中的每个常数必须在数据文件里可查到（不得手敲）。
3. 交付时同时给：图 PDF、数据 CSV、生成脚本、运行日志（`python -I`）。
4. 若重画 Fig.1 / Table 1，必须记录 NumPy 版本与 QR 正号约定（D0 的已知差异来源），
   并声明容差（建议相对误差 $10^{-12}$，先声明后使用）。
