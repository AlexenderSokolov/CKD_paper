## <date start="2026-12-10" />｜检查点 7

**已解决 source 对数深度下的全部指定初相。** 五篇新证明通过十份独立非作者数学复核。冻结原题仍为 **53/62**，六项数学、三项最终整合仍有余项。

[本轮中文报告](https://github.com/AlexenderSokolov/CKD_paper/blob/a224f7d0f4ea9995f435358e4fe105e8ce75954d/docs/CKD_Research_Progress_2026-12-10_Run07.md) · [五篇证明与逐篇审稿](https://github.com/AlexenderSokolov/CKD_paper/blob/a224f7d0f4ea9995f435358e4fe105e8ce75954d/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/README.md) · [覆盖审计](https://github.com/AlexenderSokolov/CKD_paper/blob/a224f7d0f4ea9995f435358e4fe105e8ce75954d/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/integration/scope_audit.md) · [精确提交](https://github.com/AlexenderSokolov/CKD_paper/commit/a224f7d0f4ea9995f435358e4fe105e8ce75954d)

### 固定同一条真实轨道后，哪些层数会出现无界误差

固定紧致有限频二阶系统、真实初始相邻状态、算法实际使用的正定度量 G。T 表示前缀长度，N = T − 1 为已揭示标签数，L 是层数。假设物理标签不恒零，零预测起步，单位增益。

- **[source 对数调度](https://github.com/AlexenderSokolov/CKD_paper/blob/a224f7d0f4ea9995f435358e4fe105e8ce75954d/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/source/source_log_all_phases.md)**　每个预先指定的初相、任意正对数斜率都有无界误差子序列。结论还包括非降、发散且至多多对数增长的整数层数。

- **[source 高幂次](https://github.com/AlexenderSokolov/CKD_paper/blob/a224f7d0f4ea9995f435358e4fe105e8ce75954d/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/powers/sector_saddle_v01.md)**　对每个 c > 0 和 2/3 < β < 1，取 L = max(1, ⌊cT^β⌋)，同一结论覆盖每个初相。入口即使有无穷多个正零点，仍能选取足够好的尺度，用实际整数层数取回大误差。

- **[共用的例外初相集](https://github.com/AlexenderSokolov/CKD_paper/blob/a224f7d0f4ea9995f435358e4fe105e8ce75954d/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/phase/common_exception_v01.md)**　连通闭包或通过周期和检验的分量上，所有 c > 0、0 < β < 1 共用一个例外集 E，Hausdorff 维数至多为连续相位维数 r 减一。集外每个固定初相均有坏槽，具体位置可随调度变化。一维时 E 仍可能非空。

上述三项在各自范围内都得到 log ‖末槽残差‖ 除以 L log(T/L) 的上极限为 1。每个固定有限容差都会被反复超过。早先发现的任意准确返回仍可同时成立。

### 同一任务的另外两条进展

- **[matched row](https://github.com/AlexenderSokolov/CKD_paper/blob/a224f7d0f4ea9995f435358e4fe105e8ce75954d/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/joint/truncated_discrepancy_v01.md)**　保留真实槽位顺序，按实际前缀长度截断小除数误差。全联合收敛充分域从 γ < b 扩到 γ < b/(1 − c₀/2)，包括 γ = b。若 log log(e + D(k)) = o(k)，所有固定正对数斜率收敛。各符号与严格条件见报告。

- **[A-L2.3](https://github.com/AlexenderSokolov/CKD_paper/blob/a224f7d0f4ea9995f435358e4fe105e8ce75954d/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/arithmetic/primitive_shell_v01.md)**　σ > 2 且可实现频率内域有严格算术见证时，半径固定为单点也能得到每个充分大整数 N 上的族最坏平方误差匹配率。达到下界的系统可以随 N 改变。

### 下一处需要攻克的数学问题

1. source 在 0 < β ≤ 2/3 剩余的指定例外初相和未通过周期和检验的分量。旧定理已覆盖的情形继续有效。

2. 任意算术、一般实际 G 的 matched row 全联合真伪。同步补足真实传播差与同精度的必要和充分深度。

3. 固定根式的端点常数正负、精确低谷及其余冻结参数族。待数学范围完整后再做七卷终审、最终同步和归档。

### 第五、六轮接续

[第五轮结果](https://github.com/AlexenderSokolov/CKD_paper/blob/a224f7d0f4ea9995f435358e4fe105e8ce75954d/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/README_CHECKPOINT05.md) · [第六轮中文报告](https://github.com/AlexenderSokolov/CKD_paper/blob/a224f7d0f4ea9995f435358e4fe105e8ce75954d/docs/CKD_Research_Progress_2026-12-10_Run06.md)。保留非零 Perron 均值、固定前缀完整分类及真实振荡等既有结果。通用入口有限幂下界和全驱动矩阵因子化已被反例排除。

---

## 历史记录｜第四检查点及此前成果
