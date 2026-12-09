# A 线续研交接｜L1 扩张参数与 L2 两频实际误差

**停止快照：17 项 A 线登记中 15 项 PROVED，2 项 PARTIAL。** 最短接手路线是先复核 A3.4 的第十档下端作者稿，再在第十档剩余区间隔离主根；A-L2.3 可以独立推进原根式轨道的真谱低谷。两题均有可直接使用的局部定理。不要按历史派工表重新做第九档或重新建立两频全谱尾。

状态口径来自 `work/outputs/CLOSURE_LEDGER.json`、`work/outputs/OPEN_ITEMS.md` 和 `work/outputs/FINAL_REPORT.md`。 `work/outputs/RESUME.md` 是按运行次序累加的历史，其末尾简表仍有过期派工。本次交接核对了下列稿件、原任务口径、原执行端签署的范围及入选文件字节，未重跑区间证书，未独立证明这些定理。配套 `A_EVIDENCE.json` 列出定位、SHA-256 及各题的原回执，区分逐式审查、对抗审查和实际复算。作者稿首页的“已证”或“待审”均须与**同一文件、同一节**的回执核对。

## A3.4｜哪些真实扩张轨道能预测成功？

**冻结对象和目标。** 真实标量 AR(2) 取 \(A_1=1+\lambda,A_2=-\lambda,Z_1=(\lambda,1),G=(2\log2/5)I_2\)。零初值、先预测后揭晓、单位增益、单轨单遍。\(q_t=\lambda^{t-1}\)，\(y_t=BZ_t=\lambda^{t+1}>0\)，\(a=(2\log2/5)(1+\lambda^2)\)。对每个固定 \(\lambda>1\) 分别判定 \(|r_t|\to0\) 与 \(|r_t|/\lambda^{t+1}\to0\)，极限沿全部槽位。真实残差是 \(r_t=y_t-\sum_{s<t}r_s\exp[a(q_tq_s-q_s^2)]\)。共同父题为整条 \(\lambda>0\) 特征线。衰减段绝对成功、相对失败，常值端点两种误差自首次更新后为零。核、相邻状态、物理读出或标签的任一更换都会改变原问题。合同及物理归约见 `work/tasks/A_L1_L2_ALL_REMAINING.md` §§2、6.1–6.5，`work/outputs/theory/A3.md`「A3.1」。

**判据。** 唯一 \(\mu_j>1\) 满足 \(\mu_j^{j+1}=1+\mu_j\)。令 \(k\) 满足 \(\lambda^k<1+\lambda\le\lambda^{k+1}\)，则 \(k\ge2\) 档为 \([\mu_k,\mu_{k-1})\)。令 \(C=a/(1+\lambda),\ S_t=C(q_t^2-1),\ u_t=(-1)^{t-1}e^{-S_t}r_t,\ U=\lim u_t\)。\(U\ne0\) 时，两误差都趋于无穷。\(U=0\) 时才能使用条件次主迹 \(V_\infty=\lim V_t\)，其中 \(V_t=e^{C\lambda(\lambda-1)(q_t^2-1)}u_t\)。对于剩余近一域，\(V_\infty\ne0\) 同样足以使两误差趋于无穷。若前两迹都为零，须回到真实衔接条件。\(k\) 条衔接式全部为零等价于相对成功，严格档同时给出绝对成功；通过相对匹配的并列点，绝对成功还要求交替常数 \(\mathcal L=0\)，其原单位余项见式 (7)。稿中可认证非零的级数不能单凭数值很小确认零点。见 `work/outputs/theory/A3_growth.md` §§1–4，尤以 (4)–(7) 为准，及 `work/outputs/theory/A3_expanding_two_scale_separation.md` §§1、5。

| 参数 | 可复用结论与证据等级 | 先读的位置 |
|---|---|---|
| \([\mu_1,\infty)\) | 两个成功集合均为单点 \(\{\lambda_*\}\)，\(1.743<\lambda_*<1.744\)，唯一简单主根；同档除该点外，所有参数的两种误差都趋于无穷，含 \(\mu_1\)。另一个使 \(r_2=0\) 的参数落在 \((709/500,71/50)\)，最终两误差发散。第六轮两类子审。 | `work/outputs/theory/A3_expanding_root_isolation.md` §2。 |
| \([\mu_8,\mu_1)\)，即第 2–8 档 | 各档均排除两种一致性，含各档左端。个别根盒证明误差无界，与每槽都趋于无穷应分别表述。账本针对这三段分别链接第八、十、十一轮逐式审查。第八档的逐式签署限 §6，未覆盖该稿 §§1–5。 | `work/outputs/theory/A3_expanding_higher_lag_roots.md`「并列点」，`work/outputs/theory/A3_expanding_near_one.md`「k=7 段的有理排除」，`work/outputs/theory/A3_expanding_k_ge_8.md` §6。 |
| \([\mu_9,\mu_8)\) | 两误差对全档每个参数都趋于无穷。11 段覆盖，5 个简单主根盒上的条件次主迹依次为 \(+,-,+,-,+\)；左端 \(U(\mu_9)<0\)。第二十轮对抗稿为静态检查，逐式稿首轮只跑完 2/11，后续分段复算回执补足 11/11 和全部五个条件迹。 | `work/outputs/theory/A3_expanding_two_scale_separation.md` §5，`work/outputs/checks/A3_k9_transition_certificate.py`，`work/outputs/reviews/A3_k9_segmented_recompute.md`「执行结果」。 |
| 第 10 档的 \(I=[15/14-1/25000,15/14+1/25000]\) | \(-5.20\times10^{-10}<U<-4.18\times10^{-10}\)，两误差趋于无穷。第二十五轮同版双审。48 个有理节点、47 层差分加 Cauchy 插值余项覆盖整段，再加 \(t>96\) 的统一无限尾。 | `work/outputs/theory/A3_beyond_k9_signed_gap.md` §§2–4，`work/outputs/reviews/twentyfifth_equation_audit_A3_k10_interval.md` 及 `work/outputs/reviews/twentyfifth_adversarial_audit_A3_k10_interval.md`。 |
| 第 10 档下端 \(\mu_{10}\) | **作者稿，未双审**。在宽 \(10^{-40}\) 的闭有理盒 \(J\ni\mu_{10}\) 声称 \(-1.767\times10^{-10}<U<-1.766\times10^{-10}\)。文件名暗示分档，正文只给下端盒，最近主根及盒与 \(I\) 之间均未判定。 | `work/outputs/theory/A3_k10_band_partition.md` §§1–3。 |
| 其余近一域 | 当前已审排除后的待判域是 \((1,\mu_9)\setminus I\)，包括未签的 \(\mu_{10}\)。十九轮双审给共零必要条件；二十轮双审给充分高档位、含其并列点上的带符号估计。适用截止依赖 \(h=\log\lambda\)，不能直接覆盖所有 \(k\ge10\)。 | `work/outputs/theory/A3_near_one_common_zero_analytic.md` (A)–(D)，`work/outputs/theory/A3_near_one_signed_separation.md` §§2–4，特别是 (2)–(3)。 |

**恢复顺序与判停条件**

1. 从 `work/outputs/theory/A3_k10_band_partition.md` §1 的两个整数多项式符号开始，独立以其 §3 的 \(10^{65}\) 外向网格复算 96 槽和 \(\max|u_s|<2\)，再核 §2 的无限尾 \(|U-u_{96}|<10^{-125}\)。有限算术与解析尾两项都签署后，才能将 \(J\cap[\mu_{10},\mu_9)\) 移出待判集合。该证书正文内含复算规则，没有必要从头设计另一项有限实验。
2. 沿第九档 §5 的区间证书方法，对 \([\mu_{10},\mu_9)\) 除已认证区域外的部分构造首尾连续覆盖：交替的严格 \(U\) 符号与 \(U'\) 单调段、根盒两端异号、每个候选上的带无限余量 \(V_\infty\) 包围；两端用 \(\lambda^{j+1}=1+\lambda\) 判归属。不能预设第十档的根数及符号型等于第九档。
3. 无限多个高档位需要统一证明。在真实 \(U=0\) 上，带符号稿 (2) 给 \(|V_\infty-X_m|\le R_m\)，其中 \(X_m=V_m-e^{-\delta_m}V_{m-1}\)，\(R_m=F_{m+1}+\varepsilon_m e^{-\delta_m}N_m\)。下一个待证引理是实际前向差在所有这些候选上满足 \(|X_m|>R_m\)，或另一严格分离。稿 §4 的首个 \(2h\delta_m\ge(p+3)\log(1/h)\) 截止只控制误差，未证明实际差有下界。若找到真共零参数，继续检验余下衔接式；遇并列点单独给原单位交替常数。若拟调用两级稿 §6 的任意级 \(L_d\) 公式，先补该节专门的同版审查，第九档签署只覆盖 §5 及所用接口。统一证明须给覆盖阈值或处理阈值以前各档。
4. 新研究写入 `work/outputs/continuation_20261209/Aexp/` 下的版本化增量正文与可复核证书，保持原 `work/outputs/theory/A3.md` 和旧证书字节。由可变的规范卷与 I0 覆盖表将原任务要求的扩张分节、`A3_expanding_raw.md` 入口映射到新版本；两名新非作者的不同回执保存在同一续研目录的 reviews 子目录，绑定准确的正文、依赖与证书。更新共享账本由主控完成。只有实际两种成功集合都覆盖全域、含每个候选和并列点，才可关闭。

**已知无效捷径。** A4 的可见 HS 缺口、归一化能量预算 \(d_t\to0\)、某个有限槽的 \(r_2=0\)，都不能推出原单位及相对一致性。第三尺度前向行在 \(t-2,t-3\) 的正权对每个 \(\lambda>1\) 精确并列，交替化后异号；增大固定截止也无法分离这两个权重。原因果矩阵有负三阶子式，直接套核全正性失效。见 `work/outputs/theory/A3_near_one_signed_separation.md` §1 和 `work/outputs/theory/A3_expanding_near_one.md`「三角核的一个实负子式」。

## A-L2.3｜固定轨道、固定族，两种不同的尖锐性问题

**先固定误差。** 取两频守恒真实 AR(2)，实际正定 \(G\)、两非零旋转半径、允许常值分量，仍用原单轨 source。\(S\) 是整条轨道的特征闭张成，\(D_N=\|W_N-W_g\Pi_S\|_{\rm HS}\)，\(V=D_0\)。以下匹配平方 HS，\(V=0\) 时误差为零；其余置 \(Y_N=ND_N^2/V^2\)、\(M_N=\log N/\log\log N\)（大整数）。族 \(\mathfrak F_2(\mathcal P)\) 须先固定 \((d,g_-,g_+,r_-,r_+,c_+,L,\kappa,\sigma)\) 并证非空，所有成员满足全整数共同频距 \(\|h\cdot\alpha\|_{\mathbb R/\mathbb Z}\ge\kappa\|h\|_\infty^{-\sigma}\) 对 \(h\ne0\)。原任务与物理基线的位置见 `work/tasks/A_L1_L2_ALL_REMAINING.md` §§1、10；基本有限窗、盒/总阶数/质量截断和整数证书见 `work/outputs/theory/A_L2_SHARPNESS.md` 以及 `work/outputs/checks/A_L2_truncation_comparison.md`。

| 对象与量词 | 已有结论 | 尚缺与证据位置 |
|---|---|---|
| 每个固定合法组，所有成员及所有大整数 | 完整外盘 Cauchy 分母的相异零点 \(z_k\)，\(\delta_k=\lvert z_k\rvert^2-1\)，五点真实物理分子 \(B_{\rm phys}\)。\(D_N^2=(1+o_{\mathcal P}(1))\sum_{\|k\|_\infty\ge K_*}\delta_k(1+\delta_k)^{-N}\|B_{\rm phys}(z_k)\|^2\)，误差对组内 \(V>0\) 成员一致。每条固定轨道有峰值子序列 \(Y_N\gtrsim_{\rm orbit}M_N^4\)，纯 \(O(N^{-1})\) 平方端点被排除。共同 \(\sigma=2\) 时峰值可匹配，尚不能据此给每个整数同阶下界。 | `work/outputs/theory/A_L2_two_frequency_target_tail_remainders.md` 式 (1)–(4)、(7)–(9)、§§5–6；第十二轮同版两类审查。用全谱和及均匀余项作为输入。 |
| 指定非空 \(\mathcal P_*=(2,1/8,2,1/2,2,1,10,7^{-3},3)\) 的族上确界 | \(cM_N^6/N\le\sup_{\mathfrak F_2(\mathcal P_*),V>0} D_N^2/V^2\le CM_N^6/N\) 对每个整数 \(N\ge N_0(\mathcal P_*)\)。下侧对指定 \(N\) 在同一许可范围内调频率和半径。另有一条固定构造轨道的峰值子序列。 | `work/outputs/theory/A_L2_frozen_sigma3_all_integer_envelope.md` 式 (1)、「在同一族内匹配径向时间窗」「两类时间量词」，第十六轮双审；固定构造见 `work/outputs/theory/A_L2_sigma_gt_two_arithmetic_failover.md` §§2–4，第十五轮双审。 |
| 原 A1 固定根式 \(\alpha=(\sqrt2-1,2-\sqrt3)\)，其原半径、初态、目标都固定 | \(\limsup\log Y_N/\log M_N=4\)。若 \(d(Q)=\min_{0<\|h\|_\infty\le Q}\|h\cdot\alpha\|\)，则 \(D_N^2=O(M_N^4/N)\iff\inf_{Q\in\mathbb N}Q^2d(Q)>0\)。任意 \(4+\eta\) 的全整数充分界与峰值子序列已得到。 | 临界等价式两边的真值仍未知。`work/outputs/theory/A_L2_A1_algebraic_endpoint.md` (1)–(6)，第十七轮 `work/outputs/reviews/seventeenth_equation_audit_BP3_A1.md`、`work/outputs/reviews/seventeenth_adversarial_audit_BP3_A1.md` 中的 A1 节。 |
| 全整数低侧与同一固定根式的低谷 | 任意固定合法组的每条轨道有 \(Y_N\gtrsim_{\mathcal P} M_N/\log M_N\) 对所有大整数。原根式的这个比值趋于无穷，且 \(1\le\liminf\log Y_N/\log M_N\le2\)。同一条可计算低谷子序列对每个固定 \(\epsilon>0\) 满足 \(Y_{N_j}=O_\epsilon(M_{N_j}^{2+\epsilon}/(\log M_{N_j})^2)\)。逐块有限枚举可计算，不附实用复杂度。 | 下对数指数及相匹配的精确低包络仍未知。`work/outputs/theory/A_L2_A1_fixed_orbit_lower_envelope_failover.md` (1)–(8)、§4，结合 `work/outputs/theory/A_L2_fixed_orbit_log_time_valleys.md`；第十八轮两类回执签了使用到的时间窗论证及新子定理。 |
| 其他预冻结的适用参数组 | 现有实际可行频距函数 \(\Psi_{\mathcal P}\) 控制峰值，有限算术和与真实各整数误差相对等价；有可行截线余量时可构造固定组峰值。 | 一般非空并不保证截线仍有正余量，也不保证组内半径可填满径向窗。其他组何时获得显式匹配阶仍需证明。见 `work/outputs/theory/A_L2_sigma_gt_two_arithmetic_failover.md` §§5–7、(6)–(10)。 |

**下一步需要证明的三个不同命题**

1. **固定根式的低谷。** 直接取全谱 (8) 的主谱 \(\mathcal J_N=\{k:p_k<N^{-4/5},\ \|k\|_\infty\le8M_N\}\)。在同一个 Bessel 质量带内同时跟踪到真实物理极点的角距秩、\(p_k\)、径向中心 \(-\log\delta_k\)。靠近一个非零物理系数时，低包络稿 §1 给 \(\delta_k\sim p_k t_k^2/p_a^2\)，其中 \(t_k=|\zeta_k-\zeta_a|\)。需证明整批近极点的时间窗覆盖使所有大整数都有所需低侧，或证明某些无界时间块有足量缺口，并以上下两端在同一真实轨道上匹配。沿用 §2–4 的跨壳不重数，以及谱外 \(o(V^2N^{-2})\) 余量。
2. **固定根式的临界端点。** 给出统一 \(c>0\) 使 \(Q^2d(Q)\ge c\) 对每个正整数 \(Q\) 成立，或构造 \(Q_j\to\infty\) 使 \(Q_j^2 d(Q_j)\to0\)，即可用临界稿 (2) 回到原物理量。Schmidt 的每个 \(\epsilon>0\) 指数损失不能令 \(\epsilon=0\)。既有 \(Q\le131072\) 扫描的最小值出现在 \(Q=56075\)，仅作有限记录；对日志的独立复核也不会增强其无穷量词。见 `work/outputs/RESUME.md` #509–510。
3. **其他冻结族。** 首先列明要处理的 \(\mathcal P\)，在物理合法类证明接近 \(\Psi_{\mathcal P}(R)\) 的近共振可与真实非零目标极点耦合。若走截线路线，先证明扣掉前 \(R\) 层禁带后的剩余长度大于 \(8\kappa\sum_{H>R}H^{1-\sigma}\)（该路线适用 \(\sigma>2\)）。若要给族的全整数下界，每个指定 \(N\) 还须令 \(N\delta_k\) 落在共同正窗内；按 \(k\) 反选 \(N=\lceil1/\delta_k\rceil\) 只给峰值子序列。完成后在 `work/outputs/continuation_20261209/Asharp/` 新版本中按原 §10 六栏列旧/新上界、点态/族下界、差距、可否称最优，独立下界正文、证据和审查同目录分存。保持原 `work/outputs/theory/A_L2_SHARPNESS.md` 与旧下界证据字节，通过可变规范卷和 I0 覆盖表建立原任务入口与新版本的映射。

**已经识别的障碍和勘误。** 低包络稿 §4 构造了仅满足秩权 \(j^{-2}\) 与单位径向积分的抽象摆放，恰可填满时间窗；这些粗约束单独不足以改进现有低谷界。盒截断损失、单个有利原子、无共同算术常数的 A2.2 坏族、有限径向先筛或只按角距排序的代理都不签定原题。按 `work/outputs/RESUME.md` #509–510、#531，改变排序已使原先的两块空窗各出现 8 个有效窗，后续应以真实谱估计为主。A1 临界稿第 37 行的标签应为 \(BZ_t=x_{t+1}\)；低包络稿第 138 行所引截线稿的正确 SHA-256 为 `176ccfb22e4c24362ab18a51451b52afab13ff87d707eda8a3ffa341f1cf40ff`，由 `work/outputs/reviews/eighteenth_adversarial_audit_A1_lower_envelope.md` R1 核实。保留受审文件原字节，在新稿引用勘误。

## 已关闭项的使用边界

任务卡 §3 的 A2.3 按 §5.4 登记成点态与族两个 ID，故 A 线共 17 行。对其余 15 行的账本摘要与任务域作了范围对照，未见必须改判数学状态的明显冲突；本次没有逐篇重新审定这 15 项。整合时的实质性范围风险如下。

| 原执行端已关项 | 可继承的边界 |
|---|---|
| A2.1、A2.2、A2.3-pointwise、A2.3-uniform、A2.4 | 同轨全整数上界、跨无理频率且无共同算术常数的族下界、单个 \(\sqrt2-1\) 的匹配峰值子序列、先冻结的单频算术类上的匹配上包络，各有不同量词。单频族的匹配只承诺注册尺度上的无界子序列；充分证书的首达用运行最小值处理非单调性，须区别真实首达。见任务卡 §§2.2、5.3–5.5 和账本对应记录。 |
| A3.1、A3.2、A3.3、A3.5 | 归约适用于整个所选 \(\lambda>0\) 子族。衰减/常值/零标签延拓及物理与抽象读出的边界结论已签，扩张父题仍有余域；零标签延拓不提供相对成功见证。 |
| A4.1、A4.2、A4.3 | 同一 \(G\)、所有 \(\lambda\in[199/100,201/100]\) 和每个 \(N\ge2\) 的可见 HS 正缺口 \(D_N>9/50\)。它对应算子恢复，不能代入 A3 当期预测误差。 |
| A-L2.1、A-L2.2、A-L2.4 | 有限频距、秩 0/1/2 的关系格合并及扭结、固定有限多频的全整数充分包络可以作依赖。物理目标系数可抵消，常数的有效性由输入合同决定；这些结果既不提供通用两频最优率，也不消除完整目标的静态缺口。 |

原合同还要求 A0.R 的勘误映射及 A1 的定性/定量区别，属于规范整合依赖。旧稿多由主入口加增量稿组成，账本的 `primary_artifact` 单独打开可能只看到最早归约。取用定理时同时跟随该行的 `required_artifacts` 和回执的实际受审范围；15 个已关行不代替 A 线最终规范整合与终验。
