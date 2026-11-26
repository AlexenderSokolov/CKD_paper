# 来源、命题状态与保密说明

该整理以已上传的具体材料为依据，按原稿章节与标签定位，而不是依据 Agent 自评摘要重新发明理论。

## 一手源码（原稿）

- `Final_version_for_CKD （论文源码）.zip`
- `sections/02_framework.tex`：Theorem 1、Proposition 1、`eq:direct`、`eq:source`。
- `sections/03_main_results.tex`：Lemma 1、Proposition 2、Theorem 2、Corollary 1、Proposition 3、Theorem 3、Corollary 2。
- `sections/04_numerical_illustration.tex`：原稿 Fig.1 (`fig:normalization`)。
- `sections/appendix_core.tex`：证明、实验细节与几何表格。
- `data/normalization.csv`、`data/geometry.csv`：原稿归档数值。

## 四轮增量文件（本包不复制全部大 ZIP）

- `CKD_R01_RESULTS v2.zip`：`results/A_normalization/`、`B_operator_gap/`、`C_shared_geometry/`。
- `CKD_R02_RESULTS.zip`：`results/B_corollary2_bridge/`、`C_budget_scale/`、`D_PE_clarification/`、`E_paper_integration/`。
- `CKD_R03_RESULTS.zip`：`results/A_proof_repairs/`、`B_independent_review/`、`C_story_and_claims/`、`D_experiments/`、`E_novelty_audit/`；细节以包中真实路径为准。
- `CKD_R04_RESULTS v2.zip`：`results/T1A/`、`T1B/`、`T1C/`、`T1REV/`、`T2_novelty/`、`T3/`、`SIGNOFF_PACKET.md`。

## 状态与例外

- **数学状态**：新结论大多由 Agent 逐步证明、代码核验、第二轮 AI 复审；尚不能视为人类同行评审。签字材料参考 R04 `SIGNOFF_PACKET.md`。
- **先行工作状态**：Sander–Peyré、Kaczmarz、经典投影积、结构伴随矩阵已有许多相关定理；R04 T2 的保守结论为「已确认独立新定理 0、待确认边界候选 1」，并非穷尽所有公开研究后的绝对零判断。
- **重要纠错**：raw CKD 针对 `κ_t y_t` 的缩放约束也可写成正交 Kaczmarz 投影，不能把「raw 非正交」作为创新理由；source 版本投影的是原目标 `y_t`。
- **原稿 Thm.2 假设**：需明确 `y_t=W_gφ_t`、`κ_t>0`、`W_0=0` 的确切范围；不能把误差预算用于任意不可实现任务。
- **核与轨迹边界**：`9/7` 为低秩齐次线性核/三周期；`±4/5` 为低秩仿射核/六周期；严格正定指数核的有限周期成功边界不能泛化为非周期任务必然成功。
- **实验状态**：原稿 Fig.1 已按归档数据 400×6 对齐；Table 1 由附录协议重建，缺原始生成器/逐 prompt 数据，尾位近似并非逐位复现；旧 Fig.12 不是原稿实际图号。

## 仓库

私有仓库 `AlexenderSokolov/CKD_paper`。原稿已在 `main/paper/` 归档；研究结果和独立审查分别在 Round 01–04 的私有研究分支与 Draft PR。此整理不代表已把待审命题提交到正式论文。

**保密**：尚未投稿的合作论文；仅供本人、数学合作者和获授权研究人员审阅，不公开发布。