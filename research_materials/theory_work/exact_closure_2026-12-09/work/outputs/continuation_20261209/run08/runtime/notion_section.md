## <date start="2026-12-10" />｜检查点 8

**固定同一输入后，source 从哪一层开始能一直保持精度？** 对非恒定轨道和非零输出，任意固定正容差下，全尾最少层数已经能定位到有界加法误差。八篇稿件经十六份非作者 AI 复核，另有一份独立范围审计。六个数学父题和三项最终整合仍开放，**原题 53/62**。

[中文报告](https://github.com/AlexenderSokolov/CKD_paper/blob/1f7ef3a262bcf864183a1f2879a49db5c077633a/docs/CKD_Research_Progress_2026-12-10_Run08.md) · [八份证明及审阅](https://github.com/AlexenderSokolov/CKD_paper/blob/1f7ef3a262bcf864183a1f2879a49db5c077633a/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/README.md) · [覆盖审计](https://github.com/AlexenderSokolov/CKD_paper/blob/1f7ef3a262bcf864183a1f2879a49db5c077633a/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/integration/scope_audit.md) · [精确余项](https://github.com/AlexenderSokolov/CKD_paper/blob/1f7ef3a262bcf864183a1f2879a49db5c077633a/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/integration/remaining.json) · [更正](https://github.com/AlexenderSokolov/CKD_paper/blob/1f7ef3a262bcf864183a1f2879a49db5c077633a/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/integration/erratum.md)

### 给定长度与深度时的真实预测误差

- [全尾深度](https://github.com/AlexenderSokolov/CKD_paper/blob/1f7ef3a262bcf864183a1f2879a49db5c077633a/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/tail/finite_depth_v01.md)　在同一前缀比较相邻两层，克服单层偶然抵消。最少层数除以 T 趋于压力零点 c∗。次指数逆除数且临界入口非零时，固定正容差下为 $c_*T-\log T/(2t_*)+O(1)$。正阶零点的奇偶修正见证明。首次达标仍单列。
- [高幂次](https://github.com/AlexenderSokolov/CKD_paper/blob/1f7ef3a262bcf864183a1f2879a49db5c077633a/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/crossing/last_crossing_v01.md)　每个指定初相、任意固定实际度量与频率算术，$1/2<\beta<1$ 的 source 都达到最高对数上极限 1。包含此前空缺的 $\beta=2/3$。
- [低幂次](https://github.com/AlexenderSokolov/CKD_paper/blob/1f7ef3a262bcf864183a1f2879a49db5c077633a/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/source/clustered_plateaus_v01.md)　连续环面维数为 r 时，$0<\beta<1/[1+(r+1)(r+2)/2]$ 保证无界误差子列。秩一仍用旧的 $\beta<1/3$。等号及余下初相不能由新界判定。

### matched row 与算子恢复

- [任意共振和度量](https://github.com/AlexenderSokolov/CKD_paper/blob/1f7ef3a262bcf864183a1f2879a49db5c077633a/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/resonant/ideal_localization_v01.md)　定义 D(k) 为合并同频后的最大逆频差，长度至多 k。若 $\log\log(e+D(k))=o(\sqrt{k})$，所有联合路径都收敛。包括每个有限指数增长率。[两类特殊度量](https://github.com/AlexenderSokolov/CKD_paper/blob/1f7ef3a262bcf864183a1f2879a49db5c077633a/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/joint/finite_drive_v01.md) 右端可放宽到 $o(k)$。判据外仍缺一致尾或合法固定反例。
- [指定立方例](https://github.com/AlexenderSokolov/CKD_paper/blob/1f7ef3a262bcf864183a1f2879a49db5c077633a/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/spectral/log_envelope_v01.md)　误差取后半窗口最大值。对数衰减指数的下极限在 $[1/2,1]$。上界覆盖所有充分晚的窗口，下界沿子列。第一坐标逆谱矩的发散范围扩大到所有严格大于二的阶。
- [临界参数族](https://github.com/AlexenderSokolov/CKD_paper/blob/1f7ef3a262bcf864183a1f2879a49db5c077633a/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/arithmetic/critical_primitive_v01.md)　算术指数为 2、共同常数在文中范围时，允许只取一个半径。平方误差族最坏率为 $(\log N/\log\log N)^4/N$，见证可随 N 改变。固定根式端点与谷底指数仍待解。

[本轮内容提交](https://github.com/AlexenderSokolov/CKD_paper/commit/1f7ef3a262bcf864183a1f2879a49db5c077633a) 已从远端重新导出并复算。原始材料和历次检查点保留。

---
