# PROTOCOL — D_experiments（Round 03 Task D：D0 复现 + 有限深度实验）

本文件冻结所有可复跑参数、假设与误差口径。所有脚本固定随机种子、只读输入、
只写 `outputs/`。**未修改 `paper/` 或 `sources/`，未访问 GitHub / Notion。**

---

## 0. 命名纪律（必须遵守）

| 名称 | 指什么 | 出处 |
|---|---|---|
| **Fig.1** | 原稿 `fig:normalization`，400 个上下文位置的绝对残差三曲线 | `CKD_Round01_Input_v2.zip::paper/sections/04_numerical_illustration.tex`，数据 `paper/data/normalization.csv` |
| **Table 1** | 原稿 `tab:identities`，`d=4`、三个 τ、16 prompts 的最大偏差 | `paper/sections/appendix_core.tex` Appendix A.4，数据 `paper/data/geometry.csv`、`geometry_rows.tex` |
| **Fig.12 / operator-gap** | R02 候选稿唯一的图 `fig_operator_gap`（λ=0.4871… 的算子不恢复） | `CKD_R02_RESULTS.zip` / R01 `evidence/fig12_*` |

本目录**不**生成、不命名任何“Fig.1 operator-gap”。R02 的图一律称 **Fig.12**。
`reproduce_fig1.py` 只对应原稿 `fig:normalization`。

---

## 1. 输入与来源（只读）

| 输入 | 路径（ZIP 内） | 用途 | sha256 / 备注 |
|---|---|---|---|
| 原稿 Fig.1 数据 | `CKD_Round01_Input_v2.zip::paper/data/normalization.csv` | 400 行 × 6 列参考曲线 | 已复制到 `outputs/reference/normalization.csv`（逐字节副本） |
| 原稿 Table 1 数据 | `CKD_Round01_Input_v2.zip::paper/data/geometry.csv` | 3 行聚合最大值 | 已复制到 `outputs/reference/geometry.csv` |
| 协议文本 | `paper/sections/appendix_core.tex` §A.4；`04_numerical_illustration.tex` | 参数与检查定义 | 只读 |
| Task A A5 反例 | `results/A_proof_repairs/proof.md` §A5 | 常值轨道、`L` 全 1、误差公式 | 只读 |
| Task B B1 轨迹 | `results/B_independent_review/independent_proofs.md` §1 | `x_t=47/40−(7/8)5^{−t}`、λ | 只读 |

**关键事实（V-14，来自 R01 自身审计）**：`CKD_Round01_Input_v2.zip` 内**没有任何生成
`normalization.csv` / `geometry.csv` 的脚本**。因此：

- Fig.1 是“按 Appendix A.4 重建生成程序，再与归档数据逐位比对”；
- Table 1 是“按 Appendix A.4 重建，再与 3 行聚合值比对”，**原件脚本无法重跑**。

---

## 2. 运行环境

| 项目 | 值 |
|---|---|
| Python | 3.12.13（Clang 22.1.1 构建） |
| NumPy | 2.5.3 |
| 平台 | Linux-6.6.95.bck.4-rc5-amd64-x86_64-with-glibc2.35 |
| 随机源 | `numpy.random.default_rng(20260919)`（`Generator`/PCG64）；仅在 Table 1 与 D0 companion 中使用 |
| 浮点 | IEEE-754 binary64；BLAS/LAPACK 为 NumPy 自带 OpenBLAS |

> 原稿未记录 NumPy/BLAS 版本。`standard_normal` 的 ziggurat 流在 NumPy ≥1.17 稳定，
> 但 `np.linalg.qr`、矩阵乘法与 `np.linalg.solve` 的末位舍入依赖 LAPACK 版本。
> 这正是 Table 1 无法逐位复现的**已声明**原因之一。

---

## 3. Fig.1 协议（`reproduce_fig1.py`）

### 3.1 轨道与递推（Appendix A.4 “Core comparison”）

- `x_0 = 1`，`x_1 = 2`，`x_{t+1} = −x_t − x_{t−1}`；`p_t = (x_t, x_{t−1})`，`y_t = x_{t+1}`；
  `T = 400`，`W_0 = 0`。
- **raw**：`v*_t = W_{t−1} p_t / ‖p_t‖²`，`W_t = W_{t−1} + r_t p_tᵀ`。
- **source**：`v*_t = W_{t−1} p_t`，`W_t = W_{t−1} + r_t p_tᵀ/‖p_t‖²`。
- **metric**：对 `R p_t` 施用 raw 规则，`RᵀR = G_{1/2}`，`G_{1/2} = [[1, 1/2], [1/2, 1]]`。

### 3.2 `R` 的取法（原稿未写明 —— 本目录的关键重建假设）

原稿只写 `Rᵀ R = G_{1/2}`，未给矩阵。**本目录采用上三角 Cholesky 因子**
`R = np.linalg.cholesky(G).T`，即 `[[1, 1/2], [0, √3/2]]`。

理由（可检验，非猜测）：该选择使 `metric_residual`、`metric_abs_plot` 两列 400 行
**逐位等于**归档 CSV；对称平方根 `V diag(√λ) Vᵀ` 只能到 `8.88e−16`（392/400 行末位不同）。
详见 `RESULTS.md` §2。

### 3.3 绘图底

`*_abs_plot = max(|residual|, 1e−15)`；`1e−15` 是**显示底**，不是测量值。
原稿称 source/metric “达到数值精度”，实际是浮点下溢/饱和（R01 R-18），报告时写
“≤1e−15（浮点精度）”，不写 “exact zero”。

### 3.4 判定阈值

- 逐位列回归：要求 `max |diff| = 0`（逐位相等）；
- 结构恒等式 `4r_{3m+2}+10r_{3m+3}=18`：报实测最大偏差，不设硬阈值；
- 有理数校验（前 24 步，`Fraction`）：与 float64 的最大差应 `< 1e−14`。

---

## 4. Table 1 协议（`reproduce_table1.py`）

### 4.1 严格参数（Appendix A.4）

| 参数 | 值 |
|---|---|
| `d` | 4 |
| `τ` | 0.2, 0.4, 0.7（**递增**顺序，外循环） |
| prompts | 每 τ 16 个 |
| seed | 20260919（`np.random.default_rng`） |
| `Q` | 每个 prompt：Gauss 4×4 → `np.linalg.qr` → 正对角修正 `Q ← Q·sign(diag R)` |
| 初值 | Gauss 对 `g ∼ N(0, I_8)`，缩放 `p_1 = g/√(gᵀG_τg)` 至单位 `G_τ` 范数 |
| orbit energy | `t ≤ 200` |
| 构造检查 | 前 12 位置、零预测、8 层、`η = 0.25` |
| 深度终止 | unnormalized 指数头、`η = 1`、12 层，对照直接三角解 |
| 头 | 指数头与行 softmax 头都用 source-corrected scores，matched boundary score = 0 |
| 矩阵 | `A_2 = Q`，`A_1 = τ(Q−I)`，`C = [[A_1,A_2],[I,0]]`，`G_τ = [[I,τI],[τI,I]]` |

### 4.2 五个列的定义

| 列 | 定义 | 聚合 |
|---|---|---|
| Isometry | `‖CᵀG_τC − G_τ‖_F / ‖G_τ‖_F` | 16 prompts 最大 |
| Orbit energy | `max_{t≤200} |p_tᵀG_τp_t − 1|` | 16 prompts 最大 |
| Direct/lifted | `max |Π_x u_t^{(ℓ)} − v_t^{(ℓ)}|`，8 层、`η=.25`、12 位置 | 位置/坐标/层/ prompt 最大 |
| Two heads | `max |注意头输出 − 同矩阵直接更新|`（指数头对 `L`；softmax 头对 `L̄`） | 同上 |
| Depth T | `max |v^{(12)} − v*|`，`η=1`、12 位置、`v*` 为三角解 | 同上 |

其中 `L_{t,s} = exp(p_tᵀG_τp_s − ℓ_s)`（`s<t`），`L_{t,t}=1`，`ℓ_s = p_sᵀG_τp_s`（单位轨道上 `≈1`），
**对角分数显式置 0** 以保证 `h̃_{t,t}=0`；`L̄ = L / rowsum(L)`。

### 4.3 重建假设（原始脚本缺失，逐条列出）

- **H1**：`q_t`/`p_t` 由 `default_rng`（新式 `Generator`）抽取，不是 legacy `RandomState`；
- **H2**：抽样顺序为“τ 外层；每个 prompt 先抽 4×4 矩阵，再抽 8 维 pair”；
- **H3**：`Q` 的正号修正为**列**乘 `sign(diag R)`（非行乘、非 det 修正）；
- **H4**：`ℓ_s = log κ_s` 以 `p_sᵀG p_s` 计算（等价到 1e−16）；
- **H5**：五个列都取“prompt × 位置 × 坐标 × 层”的**绝对**最大偏差（Appendix 原文）；
- **H6**：`np.linalg.solve` 作为“direct triangular solve”。

**H2 与 H3 无法由 3 行聚合值唯一确定**；`outputs/table1_ensemble.csv` 给出 5 种变体
（canonical / pair_first / two_vectors / block_per_tau / all_matrices_first / legacy）的敏感性范围，
用于说明“哪些差异来自协议自由度”。

### 4.4 判定口径（先声明，后判定）

- **逐位一致**：`repr` 相等（CSV 里写成最短往返表示）；
- **同阶一致**：`|a−b|/|b| ≤ 1`（同一数量级）——这是 1e−16 级舍入聚合量的唯一现实标准；
- **不可复现**：若连同阶都不满足，或超出 ensemble 范围。

`geometry.csv` 只有 3 行**聚合最大值**（V-13），没有逐 prompt 值、没有 RNG 中间态，
因此**不存在**能唯一确定生成程序的检验；本目录**不声称** Table 1 逐位复现。

---

## 5. 仿射核反例（`matched_affine_counterexample.py`）

- 轨道：`x_{t+1} = x_t − x_{t−1}`，`(x_0,x_1) = (2,1)`，周期 6；
  `p_t=(x_t,x_{t−1})`，`y_t=x_{t+1}`。
- 核：`K(p,q) = 1 + pᵀq`，特征 `φ=(1,p) ∈ R³`，`κ_t = 1+‖p_t‖² ∈ {3,6}`。
- **同一个核**下比较两条规则：
  - raw：`v* = Wφ/κ`，`W += rφᵀ`；
  - source：`v* = Wφ`，`W += rφᵀ/κ`。
- **精确部分**：`r_t` 由 `r_t = y_t − (S0_t + p_t·Sv_t)/κ_t` 定义，`S0=Σ_{s<t}r_s`、
  `Sv=Σ_{s<t}r_s p_s`。因 `(p_t,y_t,κ_t)` 周期 6，六步映射在状态 `(S0,Sv)` 上是仿射的：
  `S ↦ MS + c`。对本题 `‖M‖_∞ = ‖M‖_1 = 359/972 < 1`，故唯一不动点全局吸引；
  代入得**精确**周期残差 `r = (−4/5, +4/5, …)`。
- **浮点部分**：`T=600` 的在线递推，只作一致性检查。

**范围声明**：`‖M‖<1` 是对这条轨道、这个核的**精确证明**；它不证明“任何有界 AR(2)
在仿射核下都 raw 失败”。source 收敛由原稿 budget 定理（`κ_t` 有界）保证，本脚本只做数值核对。

---

## 6. 有限深度网格（`finite_depth_grid.py`）

### 6.1 三个必须分开的对象

| 记号 | 定义 | 列名 |
|---|---|---|
| **理论固定点** | 无限深度极限 `v*_T`（三角解） | `fixed_point_pred_error_last` |
| **有限层输出** | 从 `v^0=0` 迭代 `ℓ` 层的 `v^{(ℓ)}` | `finite_layer_error_inf = ‖v^{(ℓ)}−v*‖_∞`，`prediction_error_last = |y_T − v^{(ℓ)}_T|` |
| **真实算子误差** | `‖W_* − W^{(ℓ)}‖_2`，`W^{(ℓ)} = Σ_{s≤T} r_s^{(ℓ)} p_s/κ_s` | `operator_error`（固定点值另列 `operator_error_fixedpoint`） |

**不得**把 `finite_layer_error → 0` 读成“学到了正确算子”，也不得把
`prediction_error → 0` 读成“算子恢复”。B1 正是反例。

### 6.2 四个族

| 族 | 设定 | `η` | 作用 |
|---|---|---|---|
| B1 | `x_t=47/40−(7/8)5^{−t}`，source 线性核 | 1 | 预测一致但算子不恢复；`λ=0.4871488…` |
| A5 | 常值轨道、`L` 全 1 下三角、`a=1` 缩放 | 1 | 精确有理数验证 `(−1)^{ℓ+1}aC(T−2,ℓ)` |
| AFFINE | 周期 6 + `K=1+pᵀq` | raw 0.25 / source 1 | 固定点本身错 4/5，深度无法修复 |
| D0_COMPANION | 单个随机 `Q`、`τ=0.4` | 0.25 | 指数头 vs 行 softmax 头**分开**报告 |

### 6.3 头/矩阵分离

- `source_exp` / `companion_exp`：`A = L`（对角 1、严格下三角 ⇒ `(I−L)^T=0`，`ℓ≥T` 精确）；
- `source_rowsoftmax` / `companion_rowsoftmax`：`A = L̄`（行和 1，几何收敛，非幂零）。
两类**分行写入 CSV**，不合并、不取平均。

### 6.4 已知的数值现象（写进 RESULTS，不隐藏）

- B1 在 `η=1`、`ℓ<T` 时中间迭代量可增长到 `~1e4`（非正规矩阵），这是 `(I−L)` 幂零前的暂态；
  `ℓ≥T` 后回到 `1e−11` 以下。**不**把中间大值当发散。
- AFFINE raw 的迭代矩阵对角为 `κ_t∈{3,6}`（非 1），`I−ηA` 谱半径 `1−2η` 但非正规，
  `ℓ=T` 时尚未收敛；`AFFINE_DEEP` 探针把 `ℓ` 推到 512 显示收敛到 `v*`（而 `v*` 仍差 `y` 4/5）。

---

## 7. 复跑命令与运行时间

```bash
cd results/D_experiments

python -I reproduce_fig1.py                --outdir outputs
python -I reproduce_table1.py              --outdir outputs --ensemble
python -I matched_affine_counterexample.py --outdir outputs
python -I finite_depth_grid.py             --outdir outputs

# 或一次性：
bash run_all.sh
```

| 脚本 | 运行时间（本机） | 主要输出 |
|---|---|---|
| `reproduce_fig1.py` | < 1 s | `outputs/fig1_reproduced.csv`, `fig1_comparison.json`, `fig1_reproduced.png`, `logs/reproduce_fig1.log` |
| `reproduce_table1.py` | < 2 s | `table1_reproduced.csv`, `table1_per_prompt.csv`, `table1_ensemble.csv`, `table1_comparison.json`, `logs/…` |
| `matched_affine_counterexample.py` | < 1 s | `affine_counterexample.csv/.json`, `logs/…` |
| `finite_depth_grid.py` | < 1 s | `finite_depth_grid.csv/.json`, `a5_exact_check.csv`, `logs/…` |

所有脚本 `-I`（隔离模式）运行，不依赖当前目录的模块；输出目录参数化；退出码 0=成功。

---

## 8. 状态词汇

每个结论在 `RESULTS.md` 中标注三类之一：

| 标签 | 含义 |
|---|---|
| **精确算术** | `Fraction`/整数运算的有限等式，可逐项复核 |
| **浮点数值** | IEEE-754 结果，仅作一致性/量级检查，不作证明 |
| **理论结论** | 引用原稿或 Task A/B 的解析定理（本目录不重证） |

可复现度另用：`bitwise`（逐位）、`reconstruction`（按文本重建并比对）、
`not_reproduced`（未能复现，注明原因）。

---

## 9. 明确不做的事

1. 不做任何神经网络训练；不训练、不微调、不评估模型。
2. 不做 noisy VAR / SOTA 大网格；本目录的网格只覆盖解析可控族（B1/A5/AFFINE/D0 单 Q）。
3. 不修改 `paper/`、`sources/`、`claims.py` 或任何 R02 历史产物。
4. 不把浮点证据写成定理；不把重建写成“重跑原脚本”。
5. 不访问 GitHub / Notion。
