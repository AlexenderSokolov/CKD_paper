# CKD Round 02 — 纠错、补全构造与论文级证明（DeepSeek 独立执行）

**范围**：仅处理原论文 CKD 数学与其实现。未投稿，保密。**不访问 GitHub，不上传原稿，不修改原始 paper，不训练其他模型。**

## 0. 目标与顺序

**Round 01 已收材料**并非全部通过独立审阅。本轮不要重做 A/B/C 的全部证明；任务是检查和修复五个问题，然后完成一个真正可写入论文的结论链。

每个任务严格采用状态 `proved / conditional / refuted / unverified / blocked`；对 **原稿已有 vs Round 01 自称 proved vs Round 02 修正版**分别记录，不得自动继承 status。

阅读顺序：`README_START_HERE.md` → `context/INDEPENDENT_AUDIT.md` → `context/ROUND_01_REPORT.md` → 解压两份 sources → 原稿 Section 2、Section 3、Appendix A.1/A.3 及 R01 A/B/C 的 `statement.md` 和 `proof.md`。

## A（P0）：四个确切性修正 + 一处证明笔误

### A1：固定点可否是标量目标的最小点？

- R01 A 反复主张“CKD 固定点不最小化任何损失／只有对称 A 才有凸目标”；请**独立判定并修正**。
- 给定 `Av=b` 且 A 可逆，验证 `F(v)=1/2||Av-b||²` 的极小点就是 v*=A^{-1}b，Hessian A^T A≻0。
- 再严格分析更新向量场 `-(Av-b)` 何时是**同一欧氏空间中**某个标量势的负梯度；充分必要条件涉及 Jacobian 对称性。区分“一个迭代过程是梯度下降”与“它的固定点有优化表述”。
- 禁止泛称“CKD 绝不最优化”或“凡非对称 A 没有凸目标”。

### A2：共享几何的 P6 当 τ=0 时是否成立？

- Round 01 C-P6 断言 `(A1∝A2) iff Q∈{+I,-I}`，其范围包含 `τ=0`。取 `τ=0, d=2, Q=[[0,-1],[1,0]]`，证明此时 A1=0，A2=Q，仍满足共享几何等式，但 Q≠±I。
- 根据“比例”是否允许零倍数，写出**严格正确、可用于正文的修正版**；对 `τ≠0` 才可使用何种刻画？
- 在符号/数值检查中**必须包含 τ=0**，并记录旧 H5 为什么未检出。

### A3：PE 一词究竟指哪种条件？

- R01 B-P7 的 `u_t=(cos(log t+0.3),sin(log t+0.3))` 证明全历史平均协方差下界，但**不代表标准固定窗口均匀 PE**。
- 明确定义 ① prefix empirical covariance full rank, ② `liminf λ_min(T^{-1}Σ_{t≤T}u_tu_t^T)>0`, ③ uniformly sliding-window PE: `Σ_{s=t}^{t+L-1}u_su_s^T≽µI` for all t。
- 严格证明例子满足哪种、反驳哪种；不得用“经典 PE⇒恢复已否定”作为无条件结论。
- 用至少一个固定 L 的窗口最小特征值变化作检查，但解析论证必须独立成立。

### A4：C proof §6 迭代方程缺少对角排除

- R01 C §6 写 `v^{ell+1}=v^{ell}-L(v^{ell}-hat y)`，核对原稿 Eq. (7) 实际为 `v^{ell+1}=v^{ell}-L v^{ell}+(L-diag L)hat y`。
- 给出最小 2×2 反例说明这两个式子不同；修复后再证明误差 `v^ell-v*=(I-L)^ell(v^0-v*)` 与 `L` 单位下三角时深度 T 精确终止。

### A5：修订的汇总

为 A1–A4 每条提供：原句的文件+小节；错误反例；准确修正版；独立证明；针对边界的单元测试。输出到 `results/A_corrections/`。

## B（P0）：重新审核 Corollary 2 — 不是简单认定缺少构造

**关键事实**：原稿 `paper/sections/appendix_core.tex` **Appendix A.1 已给出**双头 Q/K/V：

`q_t^-=(Rp_t,1)`, `k_s^-=(Rp_s,-ell_s)`, `a_s^-=-eta v_s^ell`, 
`k_s^+=(Rp_{s-1},-ell_{s-1})` for `s>1`, `a_s^+=eta x_s`, shifted head `s=1` 有零值零分数边界；`ell_s=log κ_s`。

原稿 Proposition 1 提供通用 exact prepared-token 构造，Theorem 3 给固定 `τ` 下不依赖 Q 的度量；Corollary 2 讨论 `η=1`、深度 T 的 `A=L` 构造。R01 C 把 Corollary 2 标 conditional 的理由是 `app:geometry` 未重复这些公式，但这可能是**遗漏交叉引用**。

本轮严格要求：

1. 完整读原稿 Section 2、Proposition 1、Appendix A.1、Theorem 3、Corollary 2 与 Appendix A.3，写一张依赖图（每条边准确到 label）。
2. 在固定 `(d,τ)` 下，构造 `R=Gτ^{1/2}`、归一化 `p_t/sτ`、正指数核、自核 `κ=e`、`ell=1`、边界 BOS，逐项代入原稿 Q/K/V，说明**每个参数是否依赖未知 Q**。
3. 用 `t=1,2,3` 展示因果性：目标 `y_s` 只在 `s<t` 使用，prepared token 要有的 shifted values/previous pairs 如何由已经观察的数据获得。若前处理需要额外运算，准确说明。
4. **分开**（a）unnormalized exponential with source correction `L`、`η=1` 的 T 层精确终止；（b）matched row-softmax `bar L` 的同固定点但通常不能在 T 层终止；给 2×2 精确反例。
5. 查清是否真的有未证的实现缺口：若能由 A.1 和已证定理直接推导，请把 `conditional` 的原因改为“仅在 exact prepared-token 假设下的构造”；若发现漏洞，列出精确断点，**不要因构造不在同一小节就宣告其不存在**。
6. 输出一份纸面完整构造和可复算的小规模张量测试。不能声称训练可学或一般 Transformer 的自动学得性。

产出 `results/B_corollary2_bridge/{statement.md,proof.md,check_heads.py,results.json,limitations.md,paper_candidate.tex}`。

## C（P0）：整族预算与初值尺度两种情形

将 `B_Q=[τ(Q−I),Q]` 与 `B_Q Gτ^{-1} B_Q^T=I/(1−τ²)` 明确分开以下两种约定：

- **未缩放轨迹**：`p_t`、`y_t=B_Qp_t`，`p_t^T Gτ p_t=s²`；核 `K(p,q)=exp(p^T Gτq)`，selfkernel `e^{s²}`。若 HS 表示可用，得到 `Σ||r_t||²≤e^{s²} d/(1−τ²)`。
- **按 prompt 缩放轨迹**：`bar p_t=p_t/s`、`bar y_t=y_t/s`，核 `K(bar p,bar q)=exp(bar p^T Gτ bar q)`，selfkernel `e`，得到 `Σ||bar r_t||²≤e d/(1−τ²)`；重新换回物理尺度要乘 `s²`。

需要独立推导而非仅数值；假设包括 `s>0`, `|τ|<1`, `Q∈O(d)`, `K` PSD, exact Hilbert-space realizability, fixedpoint source CKD。不给最后位置统一速率、不暗示算子恢复。明确列出两套预算的比较不能混用。

产出 `results/C_budget_scale/{statement.md,proof.md,check_scale.py,results.json,limitations.md,paper_candidate.tex}`。

## D（P1，A/B/C 完成后）：标准窗口 PE 和投影积关系

设 `u_t∈R^m`, `||u_t||=1`，`P_t=I−u_tu_t^T`。研究条件：存在固定 `L,µ>0`，对所有起点 t，`Σ_{s=t}^{t+L−1}u_su_s^T≽µ I`。

候选结论：存在 `q(L,µ,m)<1` 使 `||P_{t+L−1}…P_t||≤q`，因而 `E_t=E_0 P_1…P_t` 几何衰减。

证明路线：长度 L 的单位向量组在紧集上、Gram 下界为闭条件；乘积范数连续。若乘积范数等于 1，则存在单位向量在每次正交投影中都保持长度，故它同时正交于全部 `u_s`，与 Gram 下界矛盾。使用连续性与紧致性得到统一 `q<1`。**注意矩阵乘积转置与右乘顺序**，逐式检查。

另提供 R01 B 的 `log t` 例子不满足此窗口条件的解析证明，重新界定“PE 不足”的含义。经典投影算法相关先行文献需注明“本轮独立证明，不代表首创”。

产出 `results/D_PE_clarification/{statement.md,proof.md,check_windows.py,results.json,limitations.md}`。

## E（P1）：两个文章插入候选及 novelty 归属

整理**不是重写整篇文章**：

1. A 的 fixed-point/归一化澄清，控制在最多一页主文+附录细节。
2. B-T3/T5 分离命题、证明与 Fig.12 caption（原 AR(2) 的 `9/7` 与此 `0.4871` 必须区分）。
3. C Theorem 3 的 defect 和统一预算推论，精确说明 `(d,τ)` 固定而 `Q` 未知。
4. Corollary 2 的精确构造引用和 `L` vs `bar L` 的层数边界。

输出 `results/E_paper_integration/{claim_evidence_table.md,paper_candidates.tex,related_work_comparison.md,open_questions.md}`。若无法检索文献，就将 novelty 标为 `unverified`，**不可凭直觉写首创**。不修改 `paper/`。

## 每轮交付与验收

`results/ROUND_02_REPORT.md` 按 P0/P1 列出每项 `status`、修正前原话/修正后陈述、证明位置、可复现命令、失败反例、与原稿的 exact label 对齐、可写入论文的程度、交给数学合作者的问题。未完成仍必须如实打包。

执行 `python3 verify_inputs.py`，然后 `python3 pack_results.py` 生成 `CKD_R02_RESULTS.zip` 供用户回传。不得推送、公开或访问 GitHub。