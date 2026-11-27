# A 目录 —— D1 原件出处、命名互换与实跑记录

> 本文件只记录**出处与复跑**，不改写任何原件内容、不改变任何数学结论。
> 记录时间：2026-11-25。环境：Python 3.12.13 / NumPy 2.5.3（本脚本只用标准库 `fractions`、`math`、`json`）。

## 1. 纳入的原件（byte-identical）

| 输入 art_ id | 交付时文件名 | 实际内容 | 本包内路径 | 字节 | SHA-256 |
|---|---|---|---|---|---|
| `art_01M88J9B2TESVV1KTCA7G200H4` | `counterexamples.log` | **Python 源码**（16928 B，含 shebang 与 `python -I counterexamples.py` 用法说明） | `results/A_proof_repairs/counterexamples.py` | 16928 | `eb0a5ea15242ed4fbeb59954534228b252ec04aad186e6a0993c343034d66030` |
| `art_01M88J9JW67D67PB0G4F5DHRMF` | `counterexamples.py` | **脚本 stdout 捕获**（JSON 结果 + 末行 `[written] counterexamples_out.json`） | `results/A_proof_repairs/counterexamples.log` | 11860 | `a0d24ce8bcf1dfd6c2ce44ea1eab14c0d894eeabf69f05704f0faa3182bc54f0` |

**必须记录的一处事实**：两个输入件的**文件名与其内容互换了**——名为 `counterexamples.py` 的
文件是输出 JSON，名为 `counterexamples.log` 的文件才是可执行源码。本包按**内容角色**放置：
源码落在 `counterexamples.py`（可执行），stdout 捕获落在 `counterexamples.log`。
**两个文件的字节与上表 SHA-256 完全一致，未增删一行、未加文件头**；因此无论按文件名还是按
内容去核对，都能在包内找到原件。

## 2. 实际接口与实跑

原件的接口（源码 docstring 原文）：

```
Run with:  python -I counterexamples.py
Output:    stdout (captured in counterexamples.log) and counterexamples_out.json
```

即：**无命令行参数**；`counterexamples_out.json` 写入**当前工作目录**；stdout 打印同一 JSON。
因此 `run_original_A.sh`（包根）先 `cd results/A_proof_repairs` 再执行，命令与 exit code 见
`SMOKE_TEST.md §5`。

- `original_run.log`：本次实跑的完整 stdout（11860 B）。
- `counterexamples_out.json`：本次实跑写出的结果文件（11823 B，
  SHA-256 `826b4319e2a38542a4fdadbc9cdd347b01305dcc3083ff6957886d049e711c79`）。

**复现强度**：本次实跑 stdout 与交付的原件 stdout **逐字节相同**
（两者 SHA-256 均为 `a0d24ce8…c54f0`），解析后的 JSON 亦与原件完全相同
（`rerun_json_equals_delivered_D1_stdout=True`）。这不是"同阶一致"，是**逐字节复现**。

## 3. 重跑覆盖：9 个检查节 / 6 项反例

原件 `main()` 依次调用 9 个检查节，全部在本次实跑中执行并产出（无 `NOT_RECOMPUTED`）：

| 节 | 内容 | 本次结果 |
|---|---|---|
| `A1_fixed_prefix` | 固定前缀重排下 `S_T` 不变（6 组随机 + 1 组精确算例） | `random_exact_checks_all_equal=true`, `worked_example_equal=true` |
| `A1_PE2` | 交替序 vs 二次幂位序，`λ_min(S_N)/N` 分别 → 1/2 与 → 0 | `limit_alternating=0.5`, `limit_powers_of_two=0.0` |
| `A1_recovery_separation` | 同一可数多重集两种排序的恢复极限分离 | A：`t_last=0.7855170191868863`；B：`t_last=4.86e−17` |
| `A1_block_variant` | block order 的 `ΣΔ²` 随 N 增长、单调序饱和 | `block@1e6=0.5744544549345277`；`monotone@1e6=0.11637424896772279` |
| `A2` | 条件数上界的精确否证 + 精确判据 | `q²−rhs²=999999/16000000`, `q=0.9999999687499995` |
| `A3_abstract` | 秩一抽象反例：`Δ=0` 但 degree-one sector ⊄ V | `Delta=0.0`, `degree_one_contained_in_V=false`, `ran_Wg_star_contained_in_V=true` |
| `A3_family` | 伴随族三条周期轨道 `Δ>0` 且 `V∩H₁={0}` | `Δ=1.1864 / 0.0671 / 0.0309`，三条 `V_intersect_H1_trivial=true` |
| `A4` | `E_t∈R^{1×2}`、`λ` 60 位、`364/(545√2)`、√2 口径 | `λ=0.4871488244649378679…`, `B1_abs_equals_364_over_545sqrt2=0.472269483214501` |
| `A5` | 精确有理数固定层数反例 `(−1)^{ℓ+1}a·C(T−2,ℓ)` | `all_T_between_2_and_8_match=true`，`T=ℓ+2` 时 `|误差|=a` 全真 |

其中**六项反例**（`A1_PE2`、`A1_recovery_separation`、`A1_block_variant`、`A2`、
`A3_abstract`、`A3_family`）全部重跑成功，零失败。

输出 JSON 共 **293 个标量证据字段 / 55 个布尔判定字段**（true 51、false 4；4 个 `false`
分别是 `degree_one_contained_in_V`、三条 `H1_in_V`——它们**正是**反例要成立的断言，
不是失败）。

## 4. 与旧版"重建脚本"的关系

上一版包内的 `counterexamples.py`/`.log`/`counterexamples_out.json` 是整合者依 `results.json`
**重建**的替代脚本（11 项检查，其中 `A1_block_variant`、`A3_family` 标 `NOT_RECOMPUTED`，
`A1_recovery_separation` 因插入点未定义产生 `DIFF`）。三件已整体移入
`superseded_reconstruction/` 留档，**不再是本目录的证据路径**。

原件实跑后，上述三个缺口全部关闭：
- `A1_block_variant`：原件给出 4 个 N 的 block/monotone `ΣΔ²`（复算，非记录）；
- `A3_family`：原件给出三条周期轨道的 `Δ` 与秩（复算，非记录）；
- `A1_recovery_separation`：原件 `A_last=0.7855170192` 与归档值**一致**，旧 `DIFF` 消失
  （重建脚本的 `0.793385` 源于自行选定的插入点，不是归档口径）。
