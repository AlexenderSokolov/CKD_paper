# CKD 最新仓库只读来源审计

核对日期：2026-12-12；最后读回 main 为 02:41:42 UTC。
仓库：AlexenderSokolov/CKD_paper。
本次固定来源提交：fcf87735d7104f99476d8081290d318a2044ff94。

## 1. 可以直接采用的判断

1. 当前 main 已在 2026-12-12 02:05:29 UTC 加入完整的一般无噪数值稳定性与有限精度专题。只用12/11暂停包或12/12较早总表会遗漏这一批新证明。
2. 当前入口明确采用“无噪 L1–L4 的一般条件性保障已经建立；一般误差传播、实现精度与数值范围也已完成；下一步论文整合与明确入口的含噪理论”。这不是原62题逐条全部完成的声明。
3. 历史 B3.4 仍为 PARTIAL，它还含全域最少同物理容差深度、必要／充分最优配对等义务。当前通用充分深度与精度定理没有把这些历史最优性题全部证明。按当前AGENTS，专门周期、固定频率、算术端点及低谷任务停止，保留证据，不恢复。
4. 12/11的 P1/M1 仍有应保留的一般工具：真实强迫与固定点补项、同预算有限包络、严格充分路径、临界次阶窗口及条件联合尾。已整理成可直接并入的中文附录。
5. 对最新01/03/06关键数学链条的独立解析抽查未发现硬缺式。符号跨稿冲突需要编辑统一；不能从局部重名直接拼接公式。

## 2. 分支与版本

| 分支 | 当前读取到的 SHA |
|---|---|
| main | `fcf87735d7104f99476d8081290d318a2044ff94` |
| research/continuation-20261209 | `4fbdd1612c167fb5c61ad5c8ab0eb047e6192c07` |
| research/continuation-20261210 | `d5d8bc402c3055821000ccf0da2ab51337a868cf` |

main 相对 research/continuation-20261210 的 d5d8bc4 **ahead 2、behind 0**。这两条提交为：

| SHA | 时间 UTC | 内容 |
|---|---|---|
| 8ba581570ae71d0e1644cdf8f48521382fa79854 | 2026-12-11 17:01:17 | Consolidate CKD general theory, guarantees, and noise roadmap |
| fcf87735d7104f99476d8081290d318a2044ff94 | 2026-12-12 02:05:29 | Prove general noiseless CKD stability and finite-precision guarantees |

最后一次 branch/main 读回仍为上述 fcf8773。两个提交的 compare 返回文件列表止于300条，因此没有用该列表声称完成全部文件枚举；准确历史覆盖应使用逐文件来源地图和基线清单。

可引用提交：
- [最新数值理论提交](https://github.com/AlexenderSokolov/CKD_paper/commit/fcf87735d7104f99476d8081290d318a2044ff94)
- [统一整理提交](https://github.com/AlexenderSokolov/CKD_paper/commit/8ba581570ae71d0e1644cdf8f48521382fa79854)

## 3. 当前入口与完整本地原文

已保存到 \`/workspace/scratch/1acde6259ac6/work/repository_current/\`：

- AGENTS.md、README.md、START_HERE.md。
- consolidation_2026-12-12 下01成果总表、02无噪保障、03研究计划、04来源地图。
- noiseless_precision_2026-12-12 下完整00–06，包括英文论文节选tex。
- 12/11归档的进展总表及P1/M1关键原文和复核，共5份附加文件。

这19份本地文件已逐一计算 Git blob SHA，与 connector 返回值完全相同，未改动原文。
来源清单为：
- work/repository_current/SOURCE_MANIFEST.json（14份）
- work/repository_current/ARCHIVE_ADDITIONS_MANIFEST.json（5份）

### 最重要的固定来源路径

所有路径相对于仓库根，均在提交 fcf87735d7104f99476d8081290d318a2044ff94。

| 路径 | Git blob SHA | 用途 |
|---|---|---|
| AGENTS.md | 961ee8611fc50a1675acf8757a94cc76ead48cd3 | 当前范围和停止旧支线的明确指令 |
| START_HERE.md | beef4eb4d4469b1ef6c9c82eec828babaa1486a7 | 最新接手状态 |
| research_materials/consolidation_2026-12-12/01_PROJECT_RESULTS.md | 3eda3939d39d91d87e4afb25892ae38c4877f492 | 基础、L1–L4、计算、实验和修订总表 |
| research_materials/consolidation_2026-12-12/02_NOISELESS_GUARANTEES.md | 8d00044883a63168ee11a46fe626832504bf2e84 | 定理A–G的准确范围及新增精度概述 |
| research_materials/consolidation_2026-12-12/03_RESEARCH_PLAN.md | 3b960efa21aa3ad44c46143b0cbc8f15eb56b31b | 论文整合与四类噪声入口 |
| research_materials/consolidation_2026-12-12/04_SOURCE_MAP.md | ba5d0c88a637304159a7c44f02079f724d8f2f36 | 历史逐项来源与原编号辨析 |
| research_materials/theory_work/noiseless_precision_2026-12-12/00_README.md | 317f7a17d074fa26c320235c2f0765ce0febad2e | 新数值理论整体结论与参数 |
| 同目录/01_GENERAL_PROPAGATION.md | 9e610df0c36fa8e02f628db78a35e0e1b24261de | Gram、source路径、row全深度、显式深度 |
| 同目录/02_roundoff_and_range.md | 442012405a440e66a02e103db0119c1b3fa6b54b | 指定算术图、舍入与范围 |
| 同目录/03_SOURCE_STRUCTURAL_PRECISION.md | defdda94dc03afdd15465732a4ceaafd91ad15b8 | 逐坐标有效系数、masked能量、source强终点 |
| 同目录/04_PAPER_INSERT.tex | ddce880a84a973a76459e771d490f6c91afc783e | 英文可用论文节选 |
| 同目录/05_PROOF_REVIEW.md | 23f87b5aa0a303d2426335448fe1135633b6130d | 原推导交叉审读与修订 |
| 同目录/06_PREPARATION_AND_UNDERFLOW.md | 25b5d5871faf35eea9245a5c88ed0b907999287f | 全准备与层下溢、闭式p及指数范围 |

注意：04_SOURCE_MAP.md 在最新精度提交中没有改动，表中的“传播与实现精度”仍主要指旧稿。最终整合的总来源图需要显式补上数值专题00–06，不能把这份04当成自动涵盖最新提交的完整清单。

## 4. 实际读到的无噪主结论及使用条件

| 主题 | 当前文稿支持的结论 | 保留的前提／误差对象 |
|---|---|---|
| 共同表示 | 指数Fock目标 \(W_g=BG^{-1/2}\pi_1\)，能量 \(a_0=\operatorname{tr}(BG^{-1}B^\top)\) | 固定实际G；物理B与特征算子W_g分开 |
| L1 | 精确加权能量恒等式；有界自核时预测一致及平均平方 \(O(1/N)\) | 同一有限HS目标实现全部标签；更新前预测；平均界不当末步率 |
| L2 | 静态／动态正交分解；实际G等距有限维轨道上可见HS恢复 | 一般定性结论无需丢番图条件；显式速度另需频距、质量等条件 |
| L3 | 一般Borel分布下独立单行重启，a.s./均方恢复可见目标；完整恢复iff目标覆盖 | 自然单轨与独立重启分开；固定同一系统、真实合法状态对 |
| L4 | 样本与目标负谱矩的统一率接口；有厚度的椭球混合族上全N均方界与充分标签数 | \(0<\gamma<1\)；共同维数、混合质量、内外轴界及目标规模；跟踪真实双侧二阶矩 |
| 固定前缀 | 下三角正对角的Richardson步长充要条件；source单位步长有限终止 | 一般初值T层；零初始化严格过去可用T−1；非最优深度声明 |
| 有限频深尾 | 任意实际SPD的固定紧致有限频轨道，误差 \(C(1+\log(2+T))(1+1/(KT))^{-L}\) | 固定系统常数；充分深尾可为 \(T\log\log T\)；不是所有核前缀的同一常数 |
| 一般计算深度 | 新01对任意满足尺度的前缀给 \(L=O(T[\log T+\log(1/\varepsilon_{\rm dep})])\) | 保留核、标签尺度；与上行较细轨道结果并存 |
| source计算精度 | 静态确定严格过去覆写在全部L≥T−1等于浮点前代；强终点误差；固定尺度p约 \(2\log_2T+\log_2(1/\varepsilon_{\rm num})+O(1)\) | 不能直接搬到带自槽反馈的原双头或row；指数范围另计 |
| row计算精度 | 任意逐层缺陷全深度增益、状态与舍入闭合、显式p | 正条目PSD核、共同分母；小增益条件；任意有偏历史依赖缺陷可处理 |

最新计算主线必须区分三项：
\[
\|\widehat v_T^L-y_T\|
\le\|v_T^*-y_T\|+\|v_T^L-v_T^*\|
+\|\widehat v_T^L-v_T^L\|.
\]
三项分别是同一前缀的学习误差、有限深度求解误差和准备/算术误差。

## 5. P1/M1 整合与后续状态修正

已交付 work/historical_general_tools.md，包含完整中文整合段与原编号/符号映射。

重要范围：
- P1一般SPD：平方根合成、\(K\asymp(\log\log L)^2\)、严格条件 \(\kappa\sqrt J<b\)；两特殊几何类：指数合成、\(K\asymp\log\log L\)、严格条件 \(\kappa_1J<b_0\)。均须同预算支付传播开销。
- 真实固定点补项为 \(r_T^*-(M_T^Lr^*)_T\)，不是单独传播项。
- M1在同预算两条全尾不等式以及有利次阶余量
\(\theta(k)+\omega(Jk)\to\infty\) 下给
\(\forall\varepsilon\,\exists N\,\forall T,L\ge N:\|r_T^{(L)}\|<\varepsilon\)。
- M1 v03复核的早期句子仍说真实等号系统未证；后续director_actual_critical_system_v01及双审已构造一个真实固定系统满足同预算等号与 \(k^{1/4}\) 有利余量。该构造范围不能因旧回执措辞被遗漏，也不能升级为任意等号系统。

附录证据从当前 main 读取：
- research_materials/archive/2026-12-11_swarm/results/P1/composite_scale_correction_v01.md
- 同目录/P1/composite_scale_correction_independent_review_v01.md
- 同目录/M1/critical_window_v03.md
- 同目录/M1/constant_correction_review_v03.md
- 同目录/RESEARCH_PROGRESS.md

真实临界构造及其范围接受记录已从用户暂停包完整读取；两份复核原件也在该包中，其准确SHA由范围接受记录绑定并列在附录。父代理已有原件来源目录。

## 6. 历史状态不能按文件名推断“最新”

当前 main 的旧
research_materials/theory_work/exact_closure_2026-12-09/work/outputs/FINAL_REPORT.md
（blob 70ab12f70b54a6fdf3b1527dafafc4e86fed2b00）
仍保留12/09的“51/62、11项开放”阶段正文。

同目录 CLOSURE_LEDGER.json
（blob 9ded564cb338a45c4905854c73d6c3d967593df5）
读到62题，4 FIXED、2 INTEGRATED、43 PROVED、4 CLASSIFIED、9 PARTIAL，即53已接受/9部分完成。12/10接续分支与交接明确采用53/62。

所以：
- FINAL_REPORT文件名不代表当前主线状态。
- 新综述依据当前入口和匹配版本证据；旧报告保留原字节。
- B3.4精确记录为PARTIAL、answers_original_question=false、scope_changed=false；原题SHA-256为 e3d939ad00a496b2f8b7da0af90dd1dab65b2b2b2e2aa8966f617de9ab03456d。
- 该条已接受source首非零物理标签s∈{1,2}时永久精确终止深度max(0,T−s)，并明确允许更早孤立相等；没有将永久终止等同最小容差首达。
- B3.4旧next_action只是当时冻结合同，不覆盖当前AGENTS已停止专门研究的指令。

## 7. 最新实际缺口与噪声准备

当前需要完成的是论文章节与符号整合，以及明确噪声入口下的新理论；不应继续把已完成的数值精度写成研究任务。

原计划明确四种入口：过程创新、观测误差、输入表征误差、计算舍入。已有新精度理论解决最后一类的计算合同，不自动证明前三类的统计性质。

下一阶段尚需独立建立：
- 干净Hilbert特征、带噪标签的条件能量式；固定/递减增益的不同风险结论。
- 过程创新改变未来特征后的状态能量、指数核矩及覆盖条件；状态二阶矩不能直接替代指数矩。
- 输入和标签同时受观测误差时的目标识别与偏差；有限维结构去偏估计器与原Fock-CKD分开。
- 旧BCLS“校正矩阵正定即求逆”在已分析连续高斯模型中的无限有限样本平方风险必须保留；采用明确谱下限/正则化后重新证明风险。
- 在声明协议下含噪L2–L4的可见误差、完整恢复和样本复杂度。

这些是新含噪研究问题，不是本次整理中承诺已经证明的无噪结论。

## 8. 覆盖和审计边界

当前来源地图说明：整理前仓库基线d5d8bc4有3179个文件的路径/blob/模式清单；暂停包603项科研映射中66项与既有仓库相同，537项新或不同版本按原字节归档；还保存11页Notion快照与旧入口。此为源文件登记，不等于每份历史数学稿本次重新独立证明。

本次实际阅读：
- 当前AGENTS/README/START_HERE，consolidation01–04；
- 新数值00、01、03、05、06的关键/完整章节，以及02指定underflow和终点接口；
- 当前历史FINAL_REPORT，CLOSURE_LEDGER的状态与B3.4条目；
- 12/11 P1勘误及完整独立复核、M1v03及复核、真实等号构造和范围接受记录；
- 暂停包START_HERE与研究成果总表的相关段落。

完整原文已保存供其他审查代理读取。另交付：
- work/historical_general_tools.md：P1/M1中文整合附录。
- work/precision_independent_spotcheck.md：关键式独立解析抽查详情。

