# 状态依赖末次噪声：非作者独立复核

日期：2026-12-12。审阅者：`dependent_tail_independent_review`，未参与本批次理论、证书实现、结果或整合稿的作者工作。

**最终结论：SCOPED PASS；未解决阻塞为 0。** 接收对象为本回执绑定的 28 个本批次科学/验证文件；另绑定 12 个继承输入及前置来源文件。作者稿的历史待审页眉由本回执对匹配哈希版本的结论替代。该结论不涵盖后续文件改写、外部发布状态或尚未完成的开放项。

## 1. 审阅范围与方法

- D1：原模型、严格过去信息、末次权重展开，径向 cosh 不等式、可预见预算、固定 MGF 代理、参照族后选、末次缩放、矩阵高斯混合、全体末次回归系数、凸最小值与零点最优性、固定时间子空间、物理风险和计算精度接口。
- D2：归一化指数特征和投影差、两条独立权重扰动界、共享守恒几何、真实无噪参照、固定 H 的二次修正、条件矩解释、正偏差两点反例及其量词。
- 数值实现：输入信息隔离，辅助特征用途、固定正则化尺度、幅度/代理区别、浮点候选与严格认证区别、原冻结数据来源和完整汇总。
- 审阅者独立运行 4 项定向测试；另用独立代码和原配置直接重建原有理轨迹，核对全部末次行与汇总。独立检查代码保存在本目录，不导入作者证书函数。

## 2. 数学逐项核验

| 项目 | 核验结论 | 保留的假设/解释 |
| --- | --- | --- |
| 径向 cosh 弦界 | 成立；函数 cosh(λ√u) 在非负 u 上单调凸 | 用条件零均值消去可预见向量与本步创新的线性内积 |
| 标量高斯混合 | 配方系数和对数项成立 | ρ 必须预先给定；不能观察后无代价优化 |
| 已知向量 MGF 半径 | Chernoff 参数和常数成立 | 累计代理须有确定上界；二维四点代理 b²/2 与总能量 b² 分开 |
| 参照后选与缩放 | 可数并集及单参照全部 c 同时控制成立 | 参照生成规则需可预见，事后参照选择计入先验/失败概率 |
| 矩阵混合 | 行协方差 V 和 d 列行列式幂匹配 | 特征行可预见；固定 λ；终点 β 可随全部历史变化 |
| 零点最优判据 | 支撑直线证明成立；无零权重时的必要性成立 | 有零权重时选 sign(0)=0 给充分条件，失败不推出非最优 |
| 时间子空间 | Frobenius 鞅增量总平方预算为 r | 子空间预定；任意终点拟合系数同时有效 |
| 指数特征扰动 | 全局常数 1 与核梯度 1/√e 成立 | 真实核保持，归一化只用于等价分析 |
| 反向投影扰动 | DG.14 的精确算子差及望远镜界成立 | 顺序保持；未交换投影 |
| 三角求解扰动 | T+Tᵀ=I+Γ 给 ||T⁻¹||≤2，后续界成立 | 该结论只界定逆范数，不声称条件数恒定 |
| 二次依赖修正 | K_{H,*}b² 逐路径界成立 | 固定 H、初态尺度、幅度日程和 b_*；常数可随 H 快速增长 |
| 无噪参照 | ||θ⁰||₂≤1 成立 | θ⁰ 依赖真实未知 Q，通常是理论/评分端信息 |
| H=2 正均值反例 | 均值 b sinh(ab)、方差 b²cosh²(ab) 成立 | 只针对历史噪声分量；完整误差还包含相关物理偏差项 |
| 旧反例与退化 | H=1、零噪声和末端脉冲相容 | 未推出固定噪声下统一末次消失或完整算子恢复 |

## 3. 独立数值证据

`check_dg_identities.py` 独立验证 DG.14 二维非平行例、DG5 的两点均值/方差，并重建两条已存轨迹（b=0.01、seed=0、H=32；b=0.05、seed=127、H=128）检验归一化权重和余项链。原轨迹哈希匹配。后者真实系数余项约 0.268156，状态几何上界约 8.426560；这符合其保守且依赖有限 H 的定位。

`check_frozen_results.py` 从原 `config.json` 读取有理系统系数，使用独立递推重建 384 个原轨迹并核对 SHA-256。解析写出 G_τ 的 Cholesky 白化，重新评价全部 1,152 行的概率项、幅度残差、参照折点最小值、保存候选 β 的目标值及零最优余量。完成 26,343 项标量比较和 1,179 项汇总统计/计数核验。

最大差异为 1.78×10⁻¹⁵（零最优余量）；参照最小值差异不超过 1.67×10⁻¹⁶；其余主要项直接一致。原幅度项的不同求和次序差异不超过 2.22×10⁻¹⁶。没有新增随机样本。

这些数值是浮点重算一致性证据，理论由上面的独立逐式审阅承担；没有把它们称为定向舍入的区间认证。

## 4. 发现与修正

1. 初稿 D1 的幅度项 L_H 与 D2 的权重扰动量 L_H 同名。作者已分开：D1 使用幅度项 \(\mathcal L_H\)，D2 使用权重扰动量 \(L_H^w\)。
2. 最终 D1 页标题与 D1 交叉引用已统一；D1/D2 共同使用 \(\mathcal Z_H\) 记历史噪声。D2 的幅度日程 \(\bar b_s\) 与 D1 的幅度加权权重 \(\widetilde\vartheta_H\) 分开；原有在线增益符号 ω_t 得以保留。标准自归一化方法已引用 Abbasi-Yadkori–Pál–Szepesvári（2011）原始 Theorem 1。
3. 证书代码初稿在有限输入但极小非零参照下可能产生不可表示折点。作者已增加非有限折点检测；原冻结输入未触发该情况。
4. 提醒结果稿明确：本次协议在正式后处理前固定，已有轨迹早已存在。表格是回溯诊断；概率定理的事前规则要求用于后续实际使用或合法同时字典，零次观察违例不构成新覆盖率定理。

5. 最后核对原有在线增益符号后，D2、整合稿和台账把小噪声幅度日程统一写为 \(b_s=b\bar b_s\)。此次仅作符号清理；当前 DG4 公式、概率推论和解释已再次核对。其余 25 个科学/验证文件和全部 12 个继承文件的字节保持一致，所有数值文件保持一致。

## 5. 最终接收边界

最终整合稿、18 行命题台账、完整结果稿及两张 PNG/SVG 图均已核对。图中数据来自已复核的 CSV；第二张图只是 DG5 精确函数的连续图像。图表的单位、额外参照信息及单个构造的置信口径均标明，长轴标签的版式问题已修正并重新目视核验。

接收的具体结论如下。

- PA-L1a、PA-L1b、PA-L2、PA-T1、PA-T2、PA-T2a、PA-T3 及物理/计算误差接口的完整证明，在各自列出的合同下成立。
- DG1–DG5 的全部几何、固定 H 的二次修正及两点反例成立。整合稿中的 Q 无关参数推论也成立：若幅度日程不超过 1，则参照鞅变换的确定平方预算不超过 b²，故可接无维数半径，再加 K_{H,*}b²。无噪参考权重本身仍依赖 Q。
- 一般 B-MDS 的五维可见特征在原 768 个含噪前缀上未缩紧，所有零点判据的浮点余量为正，最小约 1.246583。报告将其作为有明确余量的浮点诊断，未声称区间认证。
- 额外无噪参照下，H=128 的一般合同噪声界均值在 b=0.01 时由 0.0631961960 降至 0.0354994305，在 b=0.05 时由 0.3081403093 降至 0.2726682174；实际 CKD 输出保持原样。该分析的额外信息前提已反复标明。
- 全部覆盖计数保留回顾性描述，多个 H/多个规则需分配失败概率；未用零次观察违约推导新置信定理。

仍开放的两条台账为 OPEN-REPRESENTATION（原可见信息下有实质作用的预声明结构/条件）与 OPEN-NUMERIC（证书自身计算的严格外包络）。固定非零噪声、H→∞ 的统一末次消失、完全算子恢复和一般参数下的实用缩紧均未列为本批次已完成结论。

最终复验已重新运行两个独立检查脚本与 4 项定向测试，均返回通过；代码来源哈希、4 个图文件的字节数/SHA-256 及图表脚本来源全部匹配。

## 6. 最终文件哈希

本表所有 SHA-256 均由最终本地字节重新计算。可机读清单为 [review_manifest.json](review_manifest.json)。执行台账、计划及后续外部同步回执不计入科学接收文件数；本回执自身不作循环哈希。

### 6.1 本批次 28 个文件

| 文件（相对 continuation_03） | SHA-256 |
| --- | --- |
| `01_PREDICTABLE_ANCHOR.md` | `db96d2f86e4fb1ce875cb5a498524de1a77b6d1cf3802eb25f6b86ee74c5d070` |
| `02_DEPENDENCE_AND_GEOMETRY.md` | `fb0741bf4a396321421219bf874db966854948309e2c627166e93159a228e2f2` |
| `03_VALIDATION_PROTOCOL.md` | `8c58d0a1cea4a34adc5bcdbd4f44e05ccc1e871bbef9a7741d5e14cdc06b347e` |
| `04_RESULTS.md` | `e34698502da15729c6618f1f1e87cc3efd1c8c8b6b1482431accf1b987020fb0` |
| `05_INTEGRATION.md` | `12b2d881ee328f11026e23e9535a957fd371996396de4c244aab0d8138124dc0` |
| `CLAIMS.csv` | `a9f6f26fb806124abfe10d477d9464a4a56bab70815886928ca86443f052fbf9` |
| `README.md` | `4764ce43971132af687c8fb949ffcfcd6c028a5d5579a84d711a65199eca6749` |
| `figures/dependent_noise_reference_comparison.png` | `6a0bd0a9edc92dabc79c1739d7c95fafb0f3dbfee7f459d0ef3745398cd62ab3` |
| `figures/dependent_noise_reference_comparison.svg` | `1949eb17e4b0df6d00115f26cf187b4a4f96d47d6730bc5c7ab98da6f6670e42` |
| `figures/dependent_noise_second_order_bias.png` | `0f62c1ff66189da8f24b5d2d610cb92792485932f96d3ccfb46496ae676b424b` |
| `figures/dependent_noise_second_order_bias.svg` | `d846e12016020b7be8d772c94b7b6b599a01b0e1bfa3fb47cd4a43366ff8c471` |
| `results/dependent_noise_endpoints.csv` | `230f8672f1a1df8d15efb64b0ba8640819765b5e3bb23bfe74d1c412514387b7` |
| `results/dependent_noise_summary.csv` | `2c65934cf7b225db836a7126298aacdd88d073ca5f6ac5cb8c6fdeec886b023e` |
| `results/deterministic_reference_weights.csv` | `125b18e0baeb6264e817aa3efe94cf7030a60afc4e1b8948099901eeee048873` |
| `results/figure_build.log` | `5051617190b843712352cdef989f1794bf7dfc08f87430b1a3ecf6d275953962` |
| `results/figure_provenance.json` | `ab6b83f3f202055ec8380ed570a278dd1f2094e3260de919067ee843b4230455` |
| `results/postprocess.log` | `e409aa57407212a90ab86b4ebd122d88a7240ef03d22933a424716d302e0578a` |
| `results/provenance.json` | `80e88840f602db956802c757c1800ba68f677035f94b3e27f9a9785c82b5d319` |
| `results/targeted_tests.log` | `525650832eaec2184c0f6025d0d0c809e42fd657fd79e46977321eab466462e9` |
| `results/trajectory_verification.csv` | `cca4c156d4629d2b98ed5ddf67ea81079379ef06fd8d8e9e06ec674a839975ee` |
| `reviews/check_dg_identities.py` | `6bc4194a5d6b829af0533f398ce01c85eef964cf9b520c69be96dfc908fdcfe8` |
| `reviews/check_frozen_results.py` | `f279b300d7f4a83fcbe0c1d136dcb7c9c1ed4d486df57fa218bd3708ee880e12` |
| `reviews/dg_identity_checks.json` | `59e8ee1ac5961a8ae06ea856fd4261b3cfb01d64d05f79c45484ee2fd710dab7` |
| `reviews/frozen_result_checks.json` | `df1b76124d78d3d5f4361621dd5b007a689ea420d2c824491b0edad08c5c4ae7` |
| `scripts/dependent_noise_certificate.py` | `c4bf1d9befd049d41b765574a5e31e33fb954775b3e88fa48f6b77b4b69b3cb0` |
| `scripts/make_dependent_noise_figures.py` | `0700ece8139f55e4ed872dd373d5c084f7c283a97addedc05f4be1ad1a094f93` |
| `scripts/postprocess_dependent_noise.py` | `3e57d607125a8e1efb97709ef6774af8933684032082df3f057a130bb5b1636c` |
| `tests/test_dependent_noise.py` | `de6791efde58e795057653ea93980dac34d4f5709a018511ca5aaab668ca2037` |

### 6.2 12 个继承输入与前置来源

原数据/实现列用于来源完整性，前置 T1/T2 列用于结论衔接；未将本轮接收解释为重新审阅全部历史项目。

| 文件（相对过程噪声根目录） | SHA-256 |
| --- | --- |
| `continuation_02/01_TERMINAL_CERTIFICATE.md` | `e3bf29d4ba3bda82d34da342d9bcf9587fbe5d06b136e85936048f6505215fa9` |
| `continuation_02/02_TERMINAL_OBSTRUCTION.md` | `d4a7c1edb19f48f85aaa22faa73a5c58a51b9c782719936426240e124fe7d2b0` |
| `continuation_02/results/terminal_endpoints.csv` | `ed040d0204cd5f39e35412051dae3f03b10b066048795f3e78d7b72af4f0dc37` |
| `continuation_02/results/terminal_weights.csv.gz` | `14872117d3199674226e9d59b0ff1d658d7ac583a88a64ef2522fc3bfa1021e3` |
| `continuation_02/scripts/postprocess_frozen_terminal.py` | `5537fa2fe4019c69ee042008471d6a45de1abb1451f2b81437ed5cd78b657705` |
| `results/pilot/config.json` | `eaaeac6f06b199f556774d7528628fedef1e91314214d0df4fb2bd845ca01764` |
| `results/pilot/innovation_streams.json` | `b26f08510a5dde05f960d65580975f3f7d97e28d73a1287c9d86092b45e9ab42` |
| `results/pilot/per_timestep.csv.gz` | `3132b3a3d36bdb36dd9c3d7fba05795673313481b60d8636660c46165f2fe83c` |
| `results/pilot/statistics.csv` | `80bc8e0b493fb6294f46d3092bae461e96db501a4387eff48e1a8402b65c9104` |
| `results/pilot/trajectory_hashes.jsonl` | `0a9f299b340f3b9073025fa0401214c6ac2ef6c0a217e282b8725840185aa5ef` |
| `scripts/ckd_reference.py` | `91a8f9360684205f4bcfcbcf295e6498736f27d9c36c614a4eece66707d23b40` |
| `scripts/process_fixture.py` | `382dbe39f8b0e0dc6dfb920e23ae6dc600d0e6c907c73f313cfd9e7683df7f3e` |

