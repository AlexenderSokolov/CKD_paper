# 二阶 CKD 无噪声收敛：交给 GPT 的独立审核说明

本轮要判断，二阶 CKD 在什么数据访问条件下能预测下一步、恢复哪些算子方向，以及达到误差阈值需要多少标签和多少层。请独立判断每项证明。包中的“已通过”指项目非作者审过指定版本；仍可提出反例或修正。

## 可直接复制给 GPT 的问题

> 请以数学审稿人的身份审核本包。先从原始更新式逐项推出 L1、L2、L3、L4，并把联合长度与层数另列。每项给出适用的系统与采样假设、误差对象、量词、常数依赖、证明入口和你自己的判断。判为通过时写出决定性等式；判为有缺口时定位到文件、节或公式，给出首个不成立的步骤、反例或最小补证。分别讨论“证明成立”“界的量级有解释力”“仍可推广”三个问题。优先核对下文的 B 线首槽与 L1 三类误差，再复查已签核的 C、D 稿。对于有限前缀复算，说明它检验到哪一步。最后给出可以直接写进论文的定理表述、尚待修改的表述，以及最值得作者下一步讨论的两个问题。

## 问题和共同设定

真实系统为 $x_{t+1}=A_1x_t+A_2x_{t-1}$，取 $z_t=(x_t,x_{t-1})$、$B=[A_1\ A_2]$，标签为 $Y_t=Bz_t$。固定 $G\succ0$，指数核 $K_G(z,q)=\exp(z^\top Gq)$ 的特征记为 $\phi(z)$。物理目标 $W_g=BG^{-1/2}\pi_1$ 只读一次特征块，并满足 $W_g\phi(z)=Bz$。用 HS（Hilbert–Schmidt）范数度量算子误差。以下都是无噪、精确算术。
   
原 source 算法从零开始，先预测再读取标签，按自核归一化、单位增益做一次更新。令 $\kappa_i=\|\phi(Z_i)\|^2$，$\nu_i=\phi(Z_i)/\sqrt{\kappa_i}$，$P_i=I-\nu_i\otimes\nu_i$。以 $E_i=W_g-W_i$ 为约定，有 $E_i=E_{i-1}P_i$。核对引用另一残差符号的证明时，须同时核对更新符号和伴随乘序。$N$ 计已揭晓标签，$M$ 计更新次数。本包主协议每条数据用一次，$M=N$。$T$ 是前缀末位，该位置只看到 $T-1$ 条已揭晓标签。$L$ 是计算层数。$S$ 是整个协议可访问特征的闭线性张成，$S_N$ 只含有限前缀。

## 审核时应分开的主张

| 命题 | 交接时的证据状态 | 请集中核对 |
|---|---|---|
| REP-HS、L1-SOURCE | 共同表示已审。L1 是已有推导的当轮整理，该稿待独立签核。 | 对预测残差 $r_t$，逐步能量损失是否恰为 $\|r_t\|^2/\kappa_t$？自核有界时，可推出单步绝对误差趋零及平均平方误差 $O(1/N)$。检验末步统一速率、相对误差和反例各自的适用域。 |
| C-L2-RATE | 固定单频守恒轨道的可见 HS 率已审。 | 目标为 $W_g\Pi_S$。核对物理谱像、保留支撑的截断、整窗与能量尾相加。任意固定无理频率可选阶求 $N(\varepsilon)$；平方 HS 界 $O((\log N)^{4\sigma+1}/N)$ 另用 $\|j\alpha\|_{\mathbb R/\mathbb Z}\ge\kappa j^{-\sigma}$。分别检查周期和零目标。 |
| L3-RESTART | 修订版 111bc95 通过非作者审核。 | 初态独立同分布、支撑含实开集，每次只读一条真实转移。核对解析唯一性、特征稠密性和独立投影积的乘序。完整 HS 几乎必然趋零，并由支配收敛得到均方趋零。 |
| D-L4-RESTART | 对 6c94476 有独立通过记录；整合稿另含常数示例和短步说明。 | 固定 $B,G,W_g,R_0$，初态在白化球内均匀独立抽取。由 $Q_{n+1}=\mathbb E[P_ZQ_nP_Z]$ 审核局部质量、负谱矩和 Hölder 递推。结论为 $\mathbb E\|W_N-W_g\|_{\rm HS}^2\le b_*(1+N/\beta)^{-\beta}$。均方根精度 $\varepsilon$ 对应 $\lceil\beta[(b_*/\varepsilon^2)^{1/\beta}-1]_+\rceil$；平方误差期望阈值直接代 $\varepsilon$。注意此处 $\beta$ 是速率指数，B 线同名符号另指核尺度。单位圆盘例的充分样本数很大，讨论其成因和可改进性。 |
| DEP-FIXED、B-JOINT | 固定前缀的 source 终止结论已审。matched row(source) 的旧稿收过退修意见，新稿 3478fa4 尚待签核。 | 零初值、单位步长的 source 在 $L\ge T-1$ 可取同前缀的精确解。另用单频 C 界取 $T=N_C(e^{-R^2/2}\varepsilon)+1$，此处 $R^2$ 为实际白化轨道的恒定平方范数。另行检验行归一化版本的强迫恒等式、有限 $T,L$ 误差项和整数选参。 |
| 动态与静态边界 | A-DIVERGENT、C1–C3、REC-07–10 等分别登记了候选反例、已有定理和局部精确核验，各项状态见命题表。 | 核对轨道、目标、观察协议及量词是否与被反驳的主张一致。一条发散轨道可否定普遍收敛；有限前缀要推出全部 $N$ 的正下界还需解析尾界。 |

### B 线首先核对的等式

打包时直接将首槽代入 3478fa4 的 §2(ii)。取允许的 $x>0$、$y_1\ne0$，则 $A_{11}=1$，$q=1-\lambda$，$\lambda=I_1(x)/I_0(x)>0$。令层编号 $\ell=0$。显示等式左端在首槽等于 $y_1+(\lambda-1)y_1=\lambda y_1$。右端的首项为 $y_1(1-1)=0$，严格过去之和为空。**因此这条逐行展开式按原文不成立。** 初步审查记录已经对旧稿提示了首槽问题，当前修订稿改过行界，仍须逐式核对。这个代入只反驳该等式的写法，最终联合上界的真值需另判。

请从精确递推的强迫项 $\operatorname{diag}(A)y+q^\ell(\lambda I-A)y$ 重新展开。含对角的行和为一，所以其第 $t$ 行应为
$
A_{tt}y_t+q^\ell\sum_{s\le t} A_{ts}(\lambda y_t-y_s).
$
核对这一式与另一份 B-JOINT 候选稿的 Fourier 估计能否接通。原核 $e^{x\cos\theta}$ 和同乘 $e^{-x}$ 后的核给出相同的归一化矩阵，行分母分别有 $te^{-x}$ 与 $te^{-2x}$ 两个不同的下界。比较候选传播常数 $1+2e^{2x}$ 与新稿的 $2+e^x$ 时，应分别说明证明、适用域和充分性。请给出对联合误差界本身的判断，以及 $U=0$、大容差、层数及前缀取整数时的规则。

## 怎样取证

1. **先读案卷。** 单文件《CKD_core_review.md》在本说明后依次附有研究契约、结案报告、核心证明全文和审查原文。每篇保留来源路径，便于指出具体等式。文中的旧时态与版本号保留作者原话。
2. **回到完整快照。** ZIP 的 research_materials/theory_work/noiseless_swarm/ 下有原始计划、理论快照、完整命题表、任务表、分线稿、审查、核验脚本及结果。research_materials/external_reviews/2026-12-06/ 保存两份原始外审。既有外审及参考资料有各自写作时间，主张状态以带版本的审查为准。
3. **对照真正被审的版本。** 参见 versions/INDEX.csv。相同文件只引用包内已有的那一份；有差异的被审稿另存原始字节。B 的旧稿、被审旧稿的意见和当前修订稿有独立入口。
4. **核对有限样本证据。** evidence/runs/ 中每次运行各有一份完整终态日志；INDEX.csv 给出问题、运行 ID、脚本和记录。数值、有限项精确算术和解析证明使用各自的证据。原脚本按包根目录的既有相对路径使用，T3/T4 入口在 research_materials/theory_work/2026-11-30/verification/。打包仅核读既有日志和文件。
5. **把未解决项带入讨论。** 给出最小补证及反例的适用范围。可分别讨论 L4 上界为何偏宽、单轨结论推广到多频所缺的条件、B 的修复能否沿用原常数。首轮 120 分钟的截止状态和后续复核在结案报告中分别记载。

## 所附全文目录

1. [研究契约](#doc-1)
2. [截止与验收状态](#doc-2)
3. [共同表示](#doc-3)
4. [L1 预测预算](#doc-4)
5. [L2 单频可见率](#doc-5)
6. [L3 独立重启](#doc-6)
7. [L4 完整均方界](#doc-7)
8. [固定前缀和层数](#doc-8)
9. [联合界的当前修订稿](#doc-9)
10. [联合界的另一候选推导](#doc-10)
11. [发散轨道的边界见证](#doc-11)
12. [独立审查或待审项目：B-FORCE_review_quartz.md](#doc-12)
13. [独立审查或待审项目：C-L2-RATE-director.md](#doc-13)
14. [独立审查或待审项目：C-L2-RATE-review-prism.md](#doc-14)
15. [独立审查或待审项目：D-L4-RESTART_review_quartz.md](#doc-15)
16. [独立审查或待审项目：DEP-FIXED-review-prism.md](#doc-16)
17. [独立审查或待审项目：L3-RESTART-review-prism.md](#doc-17)
18. [独立审查或待审项目：L3-RESTART_review_cobalt.md](#doc-18)
19. [独立审查或待审项目：REC-07_review_readiness_quartz.md](#doc-19)
20. [独立审查或待审项目：REP-HS_cobalt.md](#doc-20)
21. [联合界旧稿的补充交叉核对](#doc-21)


---

<a id="doc-1"></a>

## 研究契约

包内来源：research_materials/theory_work/noiseless_swarm/00_scope.md

# 二阶 CKD 无噪声研究契约

本阶段回答固定系统、核与访问协议下的 L1–L4，并给出精确算术的联合长度和层数结论。执行边界以[计划](research_materials/theory_work/noiseless_swarm/inputs/01_CKD_Noiseless_Swarm_Plan.md) §8.3–8.7 为准。[理论快照](research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md)保留已有推导、补证及历史复核记录。[来源清单](research_materials/theory_work/noiseless_swarm/inputs/SOURCES.json)固定附件和原报告的版本。本轮验收针对可定位的命题、证明及独立审查。

## 对象、算法与计数

取 $x_{t+1}=A_1x_t+A_2x_{t-1}$、$z_t=(x_t,x_{t-1})$、$B=[A_1\ A_2]$。固定 $G\succ0$，令 $w=G^{1/2}z$。在同一实对称 Fock 空间 $\mathcal H$ 上取
$$
K_G(z,q)=e^{z^\top Gq},\qquad
\phi(z)=\bigoplus_{k\ge0}\frac{w^{\otimes k}}{\sqrt{k!}},\qquad
W_g=BG^{-1/2}\pi_1.
$$
$\pi_1$ 取一次特征块，故 $W_g\phi(z)=Bz$，$\|W_g\|_{\rm HS}^2=\operatorname{tr}(BG^{-1}B^\top)$。使用有限维欧氏输出和完整 HS 范数。若取 $G=\beta G_0$，目标与范数使用实际 $G$，B 线的模式振幅单独以 $G_0$ 定义。

在线主协议为无噪 source，零初值、单位在线增益 $\omega_t=1$。令 $\kappa_i=K_G(Z_i,Z_i)$、$\nu_i=\phi(Z_i)/\sqrt{\kappa_i}$、$P_i=I-\nu_i\otimes\nu_i$。先用 $W_{i-1}\phi(Z_i)$ 预测，收到标签后更新
$$
W_i=W_{i-1}+(Y_i-W_{i-1}\phi(Z_i))\phi(Z_i)^*/\kappa_i .
$$
误差 $E_i=W_g-W_i=E_{i-1}P_i$，伴随向量的乘序是 $P_i\cdots P_1$。raw 的有效目标 $h_i=\kappa_iY_i$ 按 C2 另查。

- $N$ 计新标签，$M$ 计更新。单遍 $M=N$，重放只增加 $M$。独立重启同时有初态准备成本。
- $T$ 计前缀末位，$L$ 计层数，$\eta$ 计层步长。位置 $T$ 只使用已揭晓的 $T-1$ 个标签。固定历史的计算收敛和扩充历史的学习收敛各按自身量词取证。
- $S_N$ 是有限前缀的特征跨度。$S$ 是整个固定协议的特征闭张成，重启协议用分布支撑定义。L2 衡量 $\|W_N-W_g\Pi_S\|_{\rm HS}$，L3 与 L4 衡量同一完整 $W_g$ 的误差。
- L1 的加权预测预算与有界自核时的原单位一致性依赖共同有限 HS 表示。末步、平均和相对误差各有条件。有限层物理预测误差 $y_T-v_T^{(L)}$ 与同前缀的求解误差 $V^{(L)}-V^*$ 分开报告。

## 研究线及依赖

### A · 基础与边界（WP0–4）

复核共同表示、L1、固定前缀、C1–C3、REC-07–10 和独立单行重启 L3。把 B、C、D 所需前提逐条交给非作者审核，通过后尽早释放。保留已有设计及历史复核状态。REC-08 是 Gram 下界推出收缩的正向定理，REC-10 是反向界。

C1 分别核查有限平方路径变化下界、非平凡 Schur 稳定纯线性轨的动态失败及原交替例的静态覆盖。C2 按四类输入域登记 raw 目标。C3 区别完整球面和采样子集，复核 Bessel–Gram、指定无限壳及等差平方半径的严格两侧和精确临界。一般不规则壳保持开放。发散系统的 WP2 见证须先注明族、实际 $W_g$、有限前缀及尾条件。

### B · 长度与层数（WP5）

source 与 matched row(source) 的有限层结果分别陈述。后者固定守恒系统、核尺度、初态，先做无共振单频或明确约化。使用真实轨道闭包上的 Haar 平均与 Bessel 模式，核查频率条件、上同调强迫、严格过去、分母下界、首槽和加权传播。给出显式模式项与余项、常数依赖、$T(\varepsilon),L(\varepsilon)$ 规则，或给出原候选的严格反例和修正。统一幂界及最优率须另证。

### C · 单频可见恢复（WP6）

固定单频守恒系统、初态与核，以 $W_g\Pi_S$ 为目标。依次核对物理谱像及归一化、Kaczmarz–Hardy 系数尾、保留目标支撑的 Clark 截断、MV 窗口、REC-08 正向收缩和 Bessel 尾。先交显式未优化总界，保留最小保留原子质量、尾质量、频距和窗口长度。有限窗的作用和无限维尾分别控制。频率条件属于该定量证明的适用范围。

### D · 同一完整目标的均方恢复率（WP7）

固定同一 $B,G,W_g$ 和 $R_0>0$。在白化球 $\mathbb B(0,R_0)\subset\mathbb R^{2d}$ 内均匀 i.i.d. 取 $w_i$，设 $Z_i=G^{-1/2}w_i$。每次重启读取一条真实 $Y_i=BZ_i$，按原 source、零初值、单位增益更新，$M=N$。D 在 L3 所需前提经复核后进入正式证明。

令 $\mathsf C_\mu=\mathbb E[\nu\otimes\nu]$、$Q_N=\mathbb E[E_N^*E_N]$。真实随机投影积给出
$$
Q_0=W_g^*W_g,\qquad Q_N=\mathbb E_Z[P_ZQ_{N-1}P_Z],\qquad
\mathbb E\|E_N\|_{\rm HS}^2=\operatorname{tr}(Q_N).
$$
目标是显式 $R_{\rm full}(N)\to0$、常数依赖及达到均方精度的 $N(\varepsilon)$。须验证实际一次块目标的所用谱条件及二阶矩控制。单个候选率被反驳、没有统一谱隙、无率收敛和有限查询均不足以验收 L4。线性回归和一次块投影改变主协议，只能作为另题。

## 证据、资源与停止条件

- 每个命题保留陈述、假设、依赖、证明位置、常数、作者、非作者审稿者、审核结论和缺口。工作状态用任务表登记。成员先认领命题及独占目录，每个可交付单元及时提交，以“命题 ID＋提交 SHA＋路径＋条件／缺口”交接。
- Director 明确派审。优先安排非 A 成员核查 A0 的下游前提，后段可用 B→C、C→D、D→B 交叉审查。分歧定位到等式、假设、量词或文献条件。数值核验及实验自动审查各有自己的证据范围。
- 数值只做本地 CPU 小规模复算，直接启动的脚本也纳入最多 2 项并发。记录命题、精度、输入、命令和结果。现有证明、图、代码、权重与数据继续保留。首轮工作只含无噪声精确算术理论与必要的复算。
- 第一阶段依计划 §8.6 的 G0–G3 验收。G2 须回答声明域内的静态与动态边界、单频 L2 率、重启完整 L3、同目标完整 L4 与联合 $T,L$。未闭合时写明首个缺失引理、已证部分和下一项最小任务。
- 首轮 120 分钟，第 100 分钟起只复核、保存和整合，第 110 分钟前提交当前汇总，并列出在途任务。最终由 Director 写 `FINAL_REPORT.md`。核心缺口仍在时结论为“本轮停止，无噪研究继续”。含噪及有限精度理论待第一阶段验收后推进。


---

<a id="doc-2"></a>

## 截止与验收状态

包内来源：research_materials/theory_work/noiseless_swarm/FINAL_REPORT.md

# 二阶 CKD 无噪声精确算术首轮报告

**本轮停止，无噪研究继续。** 固定单频守恒轨道的可见 L2 率、独立单行重启的完整 L3，以及白化球均匀重启下同一目标的完整 L4，均有可定位的非作者审查。L1 已整理出条件分级；联合长度与层数的最新修订还缺针对该版本的签核。以下按实际审查版本记账。

## 时间与证据边界

启动基线为 da55a1387b638aecd6501b41c5520513ee90014c。第 110 分钟前，成员在看板 #63 保存了逐项交接。当时 REP-HS 和 C-L2-RATE 已有通过记录，L3 有待吸收的符号及解析性更正，L4 有逐式候选稿，B 的完整联合界待审。第 120 分钟的交接版本为 5f64b2c（看板 #70）。原生调度的硬时限实际为 24 小时，Director 未在第 110 分钟前保存本报告，也未在第 120 分钟停调度。第 588 分钟已发出停止指令并读回 stopped。下面列出的逾时复核计入移交时状态，不回记为限时内完成。

## 命题和首个待核步骤

| 对象和访问协议 | 结论与条件 | 证明与审查 |
|---|---|---|
| 共同 HS 表示 | 固定指数核和全域二阶线性标签时，物理目标唯一，平方 HS 范数为 $\operatorname{tr}(BG^{-1}B^\top)$。 | 作者 a15220d，非作者 8486103。见 A_foundations/REP-HS.md、reviews/REP-HS_cobalt.md。 |
| L1，单遍 source | 令 $r_t=Y_t-W_{t-1}\phi_t$。单位增益使 $\sum_t\|r_t\|^2/\kappa_t\le\|W_g\|_{\rm HS}^2$。若自核有统一上界，原单位误差趋零，平均平方误差有 $O(1/N)$ 上界。相对误差另需目标尺度条件。 | A_foundations/L1-SOURCE.md 将快照中的末步、平均和相对误差分别陈述。尚缺该版本 §10 所列项目的非作者签核。 |
| L2，固定单频守恒轨道 | 在真实轨道特征闭跨度 $S$ 上，任意固定无理频率可由式 (5) 选出达到给定精度的标签数。若 $\|j\alpha\|_{\mathbb R/\mathbb Z}\ge\kappa j^{-\sigma}$，则 $\|W_N-W_g\Pi_S\|_{\rm HS}^2=O((\log N)^{4\sigma+1}/N)$。常数依赖固定轨道、实际核和频距条件。 | C_visible_rate/C-L2-RATE.md，修订 0cd97c2。非作者审查 07b1c4b 和 reviews/C-L2-RATE-director.md。有限谱窗口项与截断尾项相加。 |
| L3，独立单行重启 | 固定目标，独立同分布的初态支撑含实开集，每次只用一条真实标签，零初值、单位增益。完整 HS 误差几乎必然趋零，且均方趋零。 | A_foundations/L3-RESTART.md 的合并版本 111bc95，经 ddb6a2b 独立审查通过。推导用解析延拓证明特征张成稠密，再应用独立投影积强收敛。正式合并稿的通过确认晚于首轮截止。 |
| L4，白化球内均匀独立单行重启 | 对同一完整 $W_g$，$M=N$，有 $\mathbb E\|W_N-W_g\|_{\rm HS}^2\le b_*(1+N/\beta)^{-\beta}$。下节列出适用常数和样本数。 | 6c94476 的二阶矩证明经 @quartz 非作者复核通过（看板 #75），说明并入 7ee1ac5。见 D_full_rate/D-L4_negative_covariance_candidate.md、reviews/D-L4-RESTART_review_quartz.md。通过记录晚于截止。 |
| 联合 $T,L$，固定单频 | 原 source 可结合固定前缀终止与 C 的精度界，使用 $T=N_C(e^{-R^2/2}\varepsilon)+1$、$L\ge T-1$。matched row(source) 的修订给出下述单频界。 | B_exact_depth/B-FORCE-matched-row-forcing.md 为 3478fa4。reviews/B-FORCE_review_quartz.md 针对旧稿。最小任务是按修订版的核归一化重新签核强迫系数、加权传播和末槽量词。 |
| 边界与负例 | A-DIVERGENT 给出固定真实二阶发散轨道，在有限前缀后用解析尾界保持正的可见误差下界。固定前缀的几何率须允许范数常数及谱半径余量；一般 Jordan 块阻止任意范数下直接取几何因子 $\rho^\ell$。 | A_foundations/A-DIVERGENT.md 的独立签核待补。DEP-FIXED 修订 230975b 经看板 #121 确认。其余 C1–C3 及 REC-07–10 依命题表分别保留已有推导、作者核验和待审状态。 |

## L4 的精度规则与量级

设 $p=2d$，白化球半径 $R_0>0$，$\ell=\min(R_0,1/2)$，$a=2/(p+2)$，$A=[4(2R_0/\ell)^p]^a$，$\beta=a/(4A+2)$，$J=(\sqrt A/\ell+\ell^2)^2$。取
$$
b_*=\left(1+\frac{\beta J}{2a/3-\beta}\right)\operatorname{tr}(BG^{-1}B^\top).
$$
由真实投影的二阶矩递推 $Q_N=\mathbb E_Z[P_Z Q_{N-1}P_Z]$ 控制负谱幂，再对 $\operatorname{tr}Q_N$ 求界。均方根精度 $\varepsilon>0$ 的充分标签数为
$$
N(\varepsilon)=\left\lceil\beta\left[(b_*/\varepsilon^2)^{1/\beta}-1\right]_+\right\rceil .
$$
若容许的是平方误差期望 $\varepsilon$，则将 $\varepsilon^2$ 换成 $\varepsilon$。单位圆盘示例给出 $\beta=1/68$，均方根精度 $1/2$ 的充分数约为 $2.8\times10^{67}$。这说明该界可证明收敛，其数值远大于短步观测能检验的范围。

## 待签核的联合界

在常模单频、$y_t=\operatorname{Re}(Ue^{i\theta_t})$、$x>0$ 和丢番图条件下，令 $\lambda=I_1(x)/I_0(x)$，$q=1-\lambda$，$a_j=I_{|j-1|}(x)-\lambda I_{|j|}(x)$。修订稿使用
$$
F=\|U\|\left(e^{2x}+\frac{e^x}{2\kappa_D}\sum_{j\ne0}|a_j||j|^\sigma\right),
\qquad K=2+e^x .
$$
声明的末槽粗界是 $q^L\|U\|+F(K^L-1)/[(K-1)\sqrt T]$。给定 $\varepsilon>0$ 且 $U\ne0$，可将两项各限于 $\varepsilon/2$，取非负整数 $L\ge\log(2\|U\|/\varepsilon)/\log(1/q)$，再取 $T\ge\max(1,[2F(K^L-1)/((K-1)\varepsilon)]^2)$。$K$ 来自行元素的松弛上界；真实轨道的最优常数仍须单独研究。复核时应拆开核 $e^{x\cos\theta}$ 和同乘 $e^{-x}$ 后的核，两者的行分母下界分别为 $t e^{-x}$、$t e^{-2x}$。第 $T$ 个预测仅使用 $T-1$ 个已揭晓标签。

## 阶段验收

G0 的系统、实际核、目标和各访问协议已固定，共同表示已审。G1 部分完成，L1 与部分边界命题缺少针对当前稿的非作者记录。G2 部分完成，L2、L3 和 L4 在表列范围通过，B 修订稿及部分边界仍待签核。G3 未通过，论文主张须等待上述缺口关闭。下轮最小任务是对 3478fa4 中的强迫恒等式及加权传播逐式签核，然后补 L1 与已声明边界的独立审查。


---

<a id="doc-3"></a>

## 共同表示

包内来源：research_materials/theory_work/noiseless_swarm/A_foundations/REP-HS.md

# REP-HS｜共同指数特征、实际 $W_g$ 的有限 HS 表示与范数

- 命题 ID：REP-HS
- 研究线：A（A0 第 1 批，最先释放）
- 作者：@quartz（A 线执笔；本稿为对既有推导的逐式复核，含两处新增登记与一处新增唯一性命题）
- 来源基线：`750cd0f4eb2560881828513a13d74d93779d0516`
- 输入：`inputs/02_CKD_Current_Theory_Snapshot.md` §全文对象表、§3.6、§4.2（GEO-02）、§4.3（GEO-03）、§4.6（GEO-06）、§4.7（GEO-07 表）
- 数学状态：**v2 终稿（已由 @cobalt 对照 `a15220d` 逐式复核通过）**；原稿步骤全部成立；新增内容明确标为「本轮新增」
- 修订记录：v1 `67b4842`（首版）；v2 按 #23 修 §2.1 张量口径、§2.5 级数论证、§2.6 伴随推导、§3.2 温度笔误、§4.3 部分支撑条件、§4.4 错误对象
- 数值核验：`checks/check_rep_hs.py`（精确有理数，38 项，全部通过）
- 审稿状态：**非作者审查通过**（@cobalt，对照 `a15220d` 逐式复核，审查提交 `8486103f3726b9905e12ec784594c537c4f68570`）；R1–R5 可被 L1/B/C/D 直接引用。遗留两条仅影响总结稿的排版项：§2.1 只保留平均算子+多重指标规范基写法；§2.5 对快照 §1.3 的引用写成跨核/跨特征映射

本稿的作用是把 B、C、D 三条线共用的对象口径一次钉死：同一个核坐标、同一个 $W_g$、同一个 HS 范数、同一套乘法次序。B 线的 Haar–Bessel 模幅值、C 线的可见目标 $W_g\Pi_S$、D 线的 $Q_0=W_g^*W_g$ 都以本稿为入口，因此本稿先于一切下游结果释放。

---

## 1. 命题陈述

固定 $d\ge1$、$n=2d$、$G=G^\top\succ0$，令 $R=G^{1/2}$（对称正定平方根，$R^\top=R$、$R^2=G$）。取对称 Fock 空间

$$
\mathcal H=\bigoplus_{m\ge0}\mathrm{Sym}^m(\mathbb R^{2d}),
$$

其中 $\mathrm{Sym}^m$ 取 $(\mathbb R^{2d})^{\otimes m}$ 对称子空间上的**限制内积**（见 §2.1）。特征映射与一次块投影为

$$
\phi(z)=\bigoplus_{m\ge0}\frac{(Rz)^{\otimes m}}{\sqrt{m!}},
\qquad
\pi_1:\mathcal H\to\mathbb R^{2d}\ \text{（投到 }m=1\text{ 块）},
\qquad
\iota_1=\pi_1^* .
$$

对任意 $d\times 2d$ 实矩阵 $B$ 令

$$
W_g=B\,R^{-1}\pi_1\qquad(\text{复合按右到左读：先 }\pi_1\text{，再在 }2d\text{ 块上作用 }R^{-1}\text{，再 }B).
$$

则下列五条成立。

**(R1) 核恒等式。** 对一切 $z,q\in\mathbb R^{2d}$，

$$
\langle\phi(z),\phi(q)\rangle_{\mathcal H}
=\sum_{m\ge0}\frac{(z^\top Gq)^m}{m!}
=e^{z^\top Gq}=K_G(z,q),
\qquad
\kappa(z):=\|\phi(z)\|^2=e^{z^\top Gz}.
$$

**(R2) 表示恒等式。** $W_g\phi(z)=Bz$ 对一切 $z\in\mathbb R^{2d}$ 精确成立（不仅是轨道上）。

**(R3) HS 范数。** $W_g$ 是有限秩 HS 算子，且

$$
\|W_g\|_{\mathrm{HS}}^2
=\|BR^{-1}\|_F^2
=\operatorname{tr}\!\big(BR^{-1}R^{-\top}B^\top\big)
=\operatorname{tr}\!\big(BG^{-1}B^\top\big)<\infty .
$$

**(R4) 唯一性（本轮新增）。** 若 $W:\mathcal H\to\mathbb R^d$ 为 HS 算子且 $W\phi(z)=Bz$ 对一切 $z$ 成立，则 $W=W_g$。即在全体 $\mathbb R^{2d}$ 上，线性目标的 Fock 表示唯一，没有「范数更小的替代表示」。

**(R5) 伴随（D 线接口，本轮登记）。** $W_g^*u=\iota_1R^{-1}B^\top u$，故

$$
Q_0:=W_g^*W_g=\iota_1\,R^{-1}B^\top B\,R^{-1}\,\pi_1 ,
\qquad
\operatorname{tr}Q_0=\|W_g\|_{\mathrm{HS}}^2 .
$$

$Q_0$ 支撑在一次块上；其数值只依赖有限维矩阵 $R^{-1}B^\top BR^{-1}$。

---

## 2. 证明

### 2.1 内积约定（本稿唯一需要固定的约定）

$\mathrm{Sym}^m\subset(\mathbb R^{2d})^{\otimes m}$ 取**限制内积**：对 $u,v$，

$$
\langle u^{\otimes m},v^{\otimes m}\rangle
=\langle u,v\rangle^{m}.
$$

等价说法：$\mathrm{Sym}^m$ 是 $m$ 重张量幂的对称子空间，内积从张量幂继承；$u^{\otimes m}$ 是不带 $1/\sqrt{m!}$ 的普通张量幂。于是

$$
\bigg\|\frac{u^{\otimes m}}{\sqrt{m!}}\bigg\|^2=\frac{\|u\|^{2m}}{m!}.
$$

这个约定下，$m$ 块的规范正交基由多重指标 $\{j_1\le\cdots\le j_m\}$ 给出，元素为 $\sqrt{m!/\prod_j n_j!}\;e_{j_1}\odot\cdots\odot e_{j_m}$（$n_j$ 为重复次数），维数 $\binom{2d+m-1}{m}$；$m=1$ 块就是 $e_1,\dots,e_{2d}$ 本身，维数 $2d$。

**本稿一律用限制内积约定，且只需这一个约定。** 若改用「归一化对称张量」坐标（$u\odot v=(u\otimes v+v\otimes u)/\sqrt2$），那只是 $\mathrm{Sym}^m$ 内一组新的正交坐标，特征在这一组坐标下的系数为 $w^{\mathbf a}/\sqrt{\mathbf a!}$（$\mathbf a$ 为多重指标，$\mathbf a!=\prod_j a_j!$，$w=Rz$ 的分量），核 $K_G$ 本身不变；**不能把坐标换算误当成「改特征」，否则会把 $e^{z^\top Gq}$ 换成另一个对象**（见 §4.4）。B 线引用时须核对自身模式基是哪一组坐标；换算只发生在系数层。

### 2.2 (R1)

张量幂的双线性性给出 $\langle(Rz)^{\otimes m},(Rq)^{\otimes m}\rangle=(Rz)^\top(Rq)$ 的 $m$ 次幂，即 $(z^\top R^\top Rq)^m=(z^\top Gq)^m$。代入级数并用 $e^s=\sum_m s^m/m!$ 得 (R1)。级数在每点绝对收敛，因为 $|z^\top Gq|\le\|Rz\|\,\|Rq\|<\infty$。

### 2.3 (R2)

$\pi_1\phi(z)=\frac{(Rz)^{\otimes1}}{\sqrt{1!}}=Rz$。故 $W_g\phi(z)=BR^{-1}Rz=Bz$。

### 2.4 (R3)

取 $\mathcal H$ 的规范正交基，按块分组。$W_g$ 在 $m\ne1$ 块上为零（$\pi_1$ 后接 $R^{-1}$ 只在 $2d$ 块上有定义，其余块被 $\pi_1$ 压掉），在 $m=1$ 块上相对正交基 $\{e_j\}_{j=1}^{2d}$ 与 $\mathbb R^d$ 标准基的矩阵恰为 $BR^{-1}$。HS 范数平方是各基向量像的平方和：

$$
\|W_g\|_{\mathrm{HS}}^2=\sum_{j=1}^{2d}\|BR^{-1}e_j\|^2+0=\|BR^{-1}\|_F^2 .
$$

又 $R^\top=R$ 且 $R^2=G$，得 $R^{-1}R^{-\top}=R^{-1}R^{-1}=G^{-1}$，故

$$
\|BR^{-1}\|_F^2=\operatorname{tr}(BR^{-1}R^{-1}B^\top)=\operatorname{tr}(BG^{-1}B^\top).
$$

有限秩 $\operatorname{rank}W_g\le d$，范数有限。(R3) 完毕。注意此处**只用到 $G\succ0$ 与 $R^\top=R$**，不需要任何守恒性；守恒族只是给出显式值的特例（§3.1）。

### 2.5 (R4) 唯一性

设 $W$ 为 HS 算子且 $W\phi(z)=Bz$ 对一切 $z$ 成立。把 $W$ 按定义域的度数分组 $W=\sum_{m\ge0}W|_{m}$，记 $P_m(z):=W\big((Rz)^{\otimes m}/\sqrt{m!}\big)\in\mathbb R^d$。$P_m$ 是 $z$ 的 $m$ 次齐次多项式映射。

**级数的绝对一致收敛（补 §2.5 的收敛论证）。** 固定 $z$，对**标量** $\lambda$：

$$
W\phi(\lambda z)=W\Big(\bigoplus_{m\ge0}\frac{\lambda^m(Rz)^{\otimes m}}{\sqrt{m!}}\Big)
=\sum_{m\ge0}\lambda^mP_m(z),
$$

级数逐项范数被 $\|W\|_{\mathrm{op}}\,(|\lambda|\,\|Rz\|)^m/\sqrt{m!}$ 控制，而 $\sum_m a^m/\sqrt{m!}<\infty$（$a=|\lambda|\,\|Rz\|$），故在 $\lambda$ 的任意紧区间上绝对且一致收敛。$W\phi(\lambda z)=B(\lambda z)=\lambda Bz$ 对一切 $\lambda$，于是

$$
\sum_{m\ge0}\lambda^mP_m(z)\equiv\lambda\,Bz .
$$

这是关于 $\lambda$ 的一元幂级数恒等式，比较系数即得

$$
P_0(z)=0,\qquad P_1(z)=Bz,\qquad P_m(z)=0\ (m\ge2),
$$

对每个固定 $z$ 成立，故作为多项式映射逐点成立。

$P_1(z)=W((Rz))$ 即 $W$ 在 1 块上的作用；$\{Rz:z\in\mathbb R^{2d}\}=\mathbb R^{2d}$，故 $W|_{1}=BR^{-1}$，与 (R2) 的算子一致。对 $m\ge2$：$W|_{m}$ 是与 $m$ 次齐次多项式 $\langle u,P_m(z)\rangle$ 对应的对称张量算子，由 $P_m\equiv0$ 及 $\{u^{\otimes m}\}$ 张成 $\mathrm{Sym}^m$（对角张量的全集张成整个对称子空间；等价地，$m$ 次多项式由系数唯一确定，或由极化恒等式从对角值恢复全部对称张量坐标）得 $W|_{m}=0$。于是 $W=W_g$。

> **含义。** 「同一目标的不同核表示」（快照 §1.3）只在**部分约束**下成立。在全体 $\mathbb R^{2d}$ 上，$Bz$ 的 Fock 表示唯一，因此 $W_g$ 不是「一个方便的选取」，而是这个目标在指定核下的唯一算子。C 线比较的 $W_g\Pi_S$ 是同一个 $W_g$ 在少量数据下的最小范数延拓，不是另一个表示；D 线比较的 $W_N$ 与 $W_g$ 之差，因此没有「表示选择」的自由度可供利用。

### 2.6 (R5)

$W_g=BR^{-1}\pi_1$ 是复合算子。取复合的伴随，按右到左反序：

$$
W_g^*=\pi_1^*(R^{-1})^*B^*=\iota_1\,R^{-1}B^\top ,
$$

其中用到 $\pi_1^*=\iota_1$、$R^{-1}$ 在 1 块上对称（$R$ 对称正定，故 $R^{-1}$ 对称），以及 $(BR^{-1})^*=R^{-1}B^\top$（$2d\to d$ 算子的伴随是 $d\to2d$ 的 $R^{-1}B^\top$）。**这一推导不依赖任何正定核的稠密性论证**；正定核只用来保证 $\phi$ 良定。

一致性检查（不充当证明）：对 $u\in\mathbb R^d$、$f=\phi(z)$，

$$
\langle\phi(z),\iota_1R^{-1}B^\top u\rangle=\langle Rz,R^{-1}B^\top u\rangle=z^\top R^\top R^{-1}B^\top u=z^\top B^\top u=\langle Bz,u\rangle=\langle W_g\phi(z),u\rangle .
$$

再 $Q_0=W_g^*W_g=\iota_1R^{-1}B^\top BR^{-1}\pi_1$。取迹：$\pi_1\iota_1=I_{2d}$，故 $\operatorname{tr}Q_0=\operatorname{tr}(R^{-1}B^\top BR^{-1})=\operatorname{tr}(BR^{-2}B^\top)=\operatorname{tr}(BG^{-1}B^\top)=\|W_g\|_{\mathrm{HS}}^2$（中间一步用迹的循环性，$R^{-2}=G^{-1}$）。

---

## 3. 已核对的原稿步骤（逐式复核结论）

### 3.1 守恒族的显式值

$A_2=Q\in O(d)$、$A_1=\tau(Q-I_d)$、$B_Q=[\tau(Q-I_d)\ \ Q]$、$G_\tau=\begin{pmatrix}I_d&\tau I_d\\ \tau I_d&I_d\end{pmatrix}$、$|\tau|<1$。

- $C^\top G_\tau C=G_\tau$ 的**充要性**：由右下块 $A_2^\top A_2=I$ 得 $A_2\in O(d)$；由右上块 $A_1^\top A_2=\tau(I-A_2)$ 与 $A_2$ 可逆得 $A_1^\top=\tau(A_2^\top-I)$，转置即 $A_1=\tau(A_2-I)$；左上块在此两式下自动为 $0$（代算 $A_1^\top A_1+\tau(A_1^\top+A_1)=\tau^2(2I-Q-Q^\top)+\tau^2(Q^\top+Q-2I)=0$）；左下块自动满足。**快照 §4.3 的充要条件正确，无遗漏分支。**
- 逆矩阵 $(1-\tau^2)^{-1}\begin{pmatrix}I&-\tau I\\-\tau I&I\end{pmatrix}$ 正确。
- $B_QG_\tau^{-1}=\frac1{1-\tau^2}[-\tau I_d\ \ (1-\tau^2)Q+\tau^2I_d]$ 正确；右乘 $B_Q^\top$ 后分子 $=-\tau^2(Q^\top-I)+(1-\tau^2)I+\tau^2Q^\top=I_d$ 正确。
- 故 $B_QG_\tau^{-1}B_Q^\top=\frac{I_d}{1-\tau^2}$，$\|W_g\|_{\mathrm{HS}}^2=\frac{d}{1-\tau^2}$。**GEO-06 全式无误。**

### 3.2 $\beta$（核温度）口径

若把温度单列为 $\beta>0$ 并令 $G=\beta G_\tau$（形式核 $K_G(z,q)=e^{\beta z^\top G_\tau q}$），则

$$
G^{-1}=\tfrac1\beta G_\tau^{-1},\qquad
\|W_g\|_{\mathrm{HS}}^2=\operatorname{tr}(BG^{-1}B^\top)=\frac1\beta\cdot\frac{d}{1-\tau^2},
\qquad
\kappa(z)=e^{\beta z^\top G_\tau z}.
$$

守恒条件 $C^\top(\beta G_\tau)C=\beta G_\tau$ 与 $\beta$ 无关（整体标量因子约去），故温度不改变守恒族。**登记给 B 线：**计划 §8.4 A 中「$s_j$ 是不含温度的基准度量 $G_0$ 下的模式幅值，实际核度量为 $G=\beta G_0$」与本条一致——$q_j=1-I_1(\beta s_j^2)/I_0(\beta s_j^2)$ 里的 $\beta s_j^2$ 正是 $\beta\cdot$($G_0$ 能量)。但**范数必须用实际 $G$**：任何地方写 $\|W_g\|^2=d/(1-\tau^2)$ 都隐含 $\beta=1$；$\beta\ne1$ 时为 $d/[\beta(1-\tau^2)]$。

### 3.3 快照 §4.7 三个预算行的一致性

三行都要求「**核固定、只把输入重标度**」，不是「重算核」。以第 2 行为例：输入 $\bar z_t=z_t/s_\tau$、标签 $\bar y_t=B_Q\bar z_t$，特征映射仍是同一个 $\phi$，故表示仍是同一个 $W_g$（$\|W_g\|^2=d/(1-\tau^2)$），而 $\bar\kappa_t=e^{\bar z_t^\top G_\tau\bar z_t}=e^{1}=e$（轨道上能量守恒）。于是 PRED-01 给 $\sum_t\|\bar r_t\|^2/e\le\|W_g\|^2$，即 $\sum\|\bar r_t\|^2\le ed/(1-\tau^2)$，与表中第 2 行相符。第 1 行用 $\kappa_t=e^{s_\tau^2}$，得 $e^{s_\tau^2}d/(1-\tau^2)$；第 3 行是第 2 行乘 $s_\tau^2$。**三行一致。**若误把「归一化」理解为同时把 $G$ 换成 $G/s_\tau^2$，则 $W_g$ 会变成 $s_\tau W_g$、范数变成 $s_\tau^2d/(1-\tau^2)$，第 2 行就不成立——这是本节要排除的口径错误。

### 3.4 §3.6「有界 ⇒ HS」只用有限输出维 $d$

$\|W_g\|_{\mathrm{HS}}^2=\sum_{j=1}^d\|W_g^*e_j\|^2\le d\|W_g\|_{\mathrm{op}}^2$。$d<\infty$ 是必要条件；本稿所有结论都在 $d<\infty$ 下，不推广到无限输出维。

---

## 4. 边界与反例（本命题失效之处）

1. **$G$ 仅半正定。** $R^{-1}$ 不存在，白化坐标不构成内积空间；$K_G$ 仍可定义但不再是该内积下的再生核。本命题要求 $G\succ0$。（守恒族中即 $|\tau|<1$；$|\tau|=1$ 退化。）
2. **无限输出维。** 有界不等于 HS（(R3) 与 §3.4 的求和失效）；此时 $W_g$ 的范数可能是 $\infty$，L1 预算不可用。
3. **只在一组约束 $S$ 上匹配。** 唯一性 (R4) 依赖「对一切 $z$」。若只要求 $W\phi_t=y_t$（$t$ 属于某个指标集，记 $S=\overline{\mathrm{span}}\{\phi_t\}\subset\mathcal H$），则解集为 $W_g+\{F:\ F|_{S}=0\}$，因此：
   - 约束解**非唯一 iff $S\ne\mathcal H$**（若 $S=\mathcal H$，全体 $\phi_t$ 的闭线性张成已经是 $\mathcal H$，(R4) 的论证直接给出唯一）；
   - 最小范数解为 $W_g\Pi_S$，且其范数**严格小于** $\|W_g\|$ **iff $W_g\Pi_{S^\perp}\ne0$**，其中 $S^\perp=\mathcal H\ominus S$、$\Pi_{S^\perp}=I-\Pi_S$；等号（不严格降低）iff $W_g$ 在 $S^\perp$ 上为零。
   这正是 C 线的地位（$W_g\Pi_S$ 是部分约束下的最小范数延拓），也是 CE-03（$z_t=(1,2^{-t})$）出现正误差极限的机制：那里 $\Pi_S$ 不是到全空间的投影，$W_g\Pi_{S^\perp}\ne0$。**不得用轨上较小范数解替换 $W_g$ 去比较 L3/L4。**
4. **张量坐标混用。** 见 §2.1。换成归一化对称张量坐标本身不改核，但**把坐标换算误当成改特征**、或把 $m\ge2$ 的系数漏掉 $1/\sqrt{\mathbf a!}$ 因子，都会使 (R1) 的 $e^{z^\top Gq}$ 变成别的对象（例如某种双曲余弦型核）。REP-HS 的所有下游（B 线模式幅值、C 线 Clark 截断）都直接依赖 (R1)，引用前请核对系数层。
5. **正定核 $\ne$ 特征线性稠密。** (R1) 只给出 $\{\phi(z)\}$ 是一个希尔伯特空间中的点集；**正定核本身不推出 $\mathrm{span}\{\phi(z)\}$ 在 $\mathcal H$ 中稠密**。本稿用到的两处「完全性」都另有出处：(R4) 用幂级数系数分离（不依赖稠密），(R5) 用复合伴随的代数反序（也不依赖稠密）。下游若需要 $\overline{\mathrm{span}}\{\phi(z)\}=\mathcal H$（例如 L3 的静态覆盖论证），必须单独证明，不能从 (R1) 推出；事实上对限制内积约定，$\mathrm{Sym}^m$ 上的 $\{u^{\otimes m}\}$ 线性张成整个 $\mathrm{Sym}^m$（§2.5），故这里确实稠密，但这一步是要单独写出来的命题，而不是 (R1) 的推论。

---

## 5. 数值核验

`checks/check_rep_hs.py`，Python 3.14.4，**精确有理数（`fractions.Fraction`）**，$d=2$，无浮点、无容差。38 项全部通过（`ALL PASS`），覆盖：

| 组 | 内容 | 项数 |
| --- | --- | --- |
| (a1) | $Q^\top Q=I_d$（$Q$ 取 3-4-5 旋转与反射各一） | 8 |
| (a2) | $C^\top G_\tau C=G_\tau$，$C=\begin{pmatrix}\tau(Q-I)&Q\\ I&0\end{pmatrix}$ | 8 |
| (b) | $B_QG_\tau^{-1}B_Q^\top=I_d/(1-\tau^2)$ | 8 |
| (c) | $\operatorname{tr}(B_QG_\tau^{-1}B_Q^\top)=d/(1-\tau^2)$ | 8 |
| (d1) | 对角 $G$ 下 $RG^{-1}R=I$（$R=G^{1/2}$ 的有理例子） | 1 |
| (d2) | 非守恒整数 $B$：$\operatorname{tr}(BG^{-1}B^\top)=\|BR^{-1}\|_F^2$ | 1 |
| (e1) | 温度缩放：$\operatorname{tr}(B(\beta G)^{-1}B^\top)=\frac1\beta\operatorname{tr}(BG^{-1}B^\top)$，$\beta=3/2$ | 1 |
| (e2) | $\operatorname{tr}Q_0=\operatorname{tr}(R^{-1}B^\top BR^{-1})=\operatorname{tr}(BG^{-1}B^\top)$（v2 新增，对应 §2.6 的伴随接口） | 1 |
| (e3) | 部分约束最小范数解：$\|W_g\Pi_S\|^2<\|\|W_g\|\|^2$ iff $W_g\Pi_{S^\perp}\ne0$（两条断言：严格降低 / 不降低） | 2 |

$\tau\in\{0,\tfrac12,-\tfrac34,\tfrac25\}$。(d2) 用 $G=\mathrm{diag}(4,9)$、$B=\begin{pmatrix}3&1\\-2&5\end{pmatrix}$，两侧同为 $221/36$，验证 (R3) 的矩阵恒等式在非守恒 $B$ 上仍成立。(e3) 用 $d=1$、$G=I_2$、$B=[1\ 1]$（$S=\mathrm{span}\{e_1\}$，$1<2$）与 $B=[1\ 0]$（$W_g$ 在 $S^\perp$ 上为零，$1=1$）两个对照。

> **v2 数值增量说明。** (e1)–(e3) 是 v1 的 34 项之外的 4 项，分别对 #23 指出的 §3.2 温度口径、§2.6 伴随/迹恒等式、§4.3 部分支撑严格降低条件给出有限维代数核验。**这些都是矩阵恒等式的核验，不构成 (R4)/(R5) 的证明** —— (R4)/(R5) 的证明仍是 §2.5、§2.6 的符号论证。

复算命令（仓库根目录）：

```powershell
$env:OPENBLAS_NUM_THREADS = '1'; $env:OMP_NUM_THREADS = '1'; $env:MKL_NUM_THREADS = '1'
python -B research_materials/theory_work/noiseless_swarm/checks/check_rep_hs.py
```

(R1)、(R2)、(R4) 是符号恒等式，不做数值核验；数值只核 (R3)、(R5) 的有限维矩阵部分（含 (e2) 的迹恒等式）与守恒族、温度、部分支撑代数。

---

## 6. 给下游的常量与口径登记表

| 符号 | 取值/定义 | 依赖 | 使用者 |
| --- | --- | --- | --- |
| $\kappa_t$ | $e^{z_t^\top Gz_t}$ | $G$ | L1、C、D |
| $\nu_t$ | $\phi_t/\sqrt{\kappa_t}$，$\|\nu_t\|=1$ | $G$ | C、D |
| $P_t$ | $I-\nu_t\nu_t^*$（作用在 $\mathcal H$ 上，右乘） | $G$ | D 的 $Q_N$ 递推 |
| $W_g$ | $BR^{-1}\pi_1$，唯一（R4） | $B,G$ | 全部 |
| $\|W_g\|_{\mathrm{HS}}^2$ | $\operatorname{tr}(BG^{-1}B^\top)$ | $B,G$ | L1 预算上界 |
| 守恒族 | $d/[\beta(1-\tau^2)]$ | $d,\tau,\beta$ | B、C |
| $a_i$ | $r_i/\kappa_i$（单遍 source） | 轨道 | 显式 HS 求值式 |
| $Q_0$ | $\iota_1R^{-1}B^\top BR^{-1}\pi_1$，$\operatorname{tr}Q_0=\|W_g\|^2$ | $B,G$ | D |

---

## 7. 审稿清单（请逐项给出通过或首个缺口）

Director #25 已指派 @cobalt 为非作者审稿人。下列各项按 #23 的修点重写，请对照 **v2 SHA** 复查：

1. **§2.1 张量口径（#23 首处）**：v2 只保留限制内积，并把「归一化对称张量坐标」写成同一 $\mathrm{Sym}^m$ 上的另一组正交坐标、特征系数为 $w^{\mathbf a}/\sqrt{\mathbf a!}$。请确认这个改写准确，且**没有再写成「统一乘 $\sqrt{m!}$ 改特征」**。
2. **§2.5 唯一性的级数论证（#23 第二处）**：v2 用 $\lambda$ 为标量、$\|W\|(|\lambda|\|Rz\|)^m/\sqrt{m!}$ 的可和性给出紧区间绝对一致收敛，再按一元幂级数取系数；$m\ge2$ 的零化改用「多项式系数唯一 / 极化」。请确认这两步是否闭合。
3. **§2.6 伴随（#23 第三处）**：v2 改成复合伴随的代数反序 $W_g^*=\pi_1^*(R^{-1})^*B^*=\iota_1R^{-1}B^\top$，**明确不再依赖正定核的稠密性**；正定核只保证 $\phi$ 良定。请确认这个论证依据可接受。
4. **§3.2 温度笔误（#23 第四处）**：$C^\top(\beta G_\tau)C=\beta G_\tau$ 现写作「与 $\beta$ 无关」（原为「与 $\tau$ 无关」）。
5. **§4.3 部分支撑（#23 第五处）**：v2 写成「非唯一 iff $S\ne\mathcal H$；最小范数严格降低 iff $W_g\Pi_{S^\perp}\ne0$」。请确认这两个 iff 的量词。
6. **§4.5 新增（v2）**：正定核 $\ne$ 特征线性稠密，$\overline{\mathrm{span}}\{\phi(z)\}=\mathcal H$ 须单独证（对限制内积它确实成立，见 §2.5）。请确认这条边界不会与 L3 的静态覆盖论证冲突（L3 本身另立命题）。

审稿结论请写成「REP-HS v2：通过 / 首个缺口在第 X 节第 Y 步」并附提交 SHA。

---

## 8. 与快照的差异说明

本稿**未改动**任何原稿命题（REP-01/02/03、TAR-01/02/03、GEO-02/03/06/07、PRED-01、§3.6 的 HS 说明）的陈述或证明；§3 是逐式复核记录。相对快照的**新增**只有两处，均已标出：

- (R4) 唯一性命题（本轮新增，§2.5）：把快照 §1.3「同一线性目标的不同核表示」限定为「部分约束下的非唯一性」，并证明全空间表示唯一。这使 G0（对象一致）中的 $W_g$ 定义无歧义。
- (R5) 伴随公式与 $Q_0$ 的有限维化（本轮登记，§2.6）：为 D 线提供可直接引用的初始条件，本身不构成 D 的结论。

除此之外没有发现原稿需要更正之处。

### v2 相对 v1 的修订（全部来自 @cobalt #23）

| #23 指出的首处 | 位置 | v2 处理 |
| --- | --- | --- |
| 张量归一化表述 | §2.1 末段、§4.4 | 只保留限制内积；把归一化张量写成同一空间另一组坐标、系数 $w^{\mathbf a}/\sqrt{\mathbf a!}$；明确「换坐标不改核、改特征才改核」 |
| §2.5 级数收敛性 | §2.5 | 加入标量 $\lambda$、范数上界、紧区间绝对一致收敛、一元幂级数取系数；$m\ge2$ 零化改用多项式系数唯一与极化 |
| §2.6 伴随论证依据 | §2.6 | 改为复合伴随反序，删除「$\{\phi(z)\}$ 完全」这一依据；原一致性检查降级为旁证 |
| §3.2「与 $\tau$ 无关」 | §3.2 | 改为「与 $\beta$ 无关」 |
| §4.3 部分支撑条件 | §4.3 | 写出「非唯一 iff $S\ne\mathcal H$」「严格降低 iff $W_g\Pi_{S^\perp}\ne0$」两个 iff |
| （新增边界） | §4.5 | 正定核 $\ne$ 特征线性稠密；$\overline{\mathrm{span}}\{\phi(z)\}=\mathcal H$ 须单列命题 |

数值侧同步加 4 项（(e1)–(e3)，共 4 条断言），总数 34 → 38，全部通过。


---

<a id="doc-4"></a>

## L1 预测预算

包内来源：research_materials/theory_work/noiseless_swarm/A_foundations/L1-SOURCE.md

# L1-SOURCE｜source 加权预算与有界自核下的绝对预测一致性

- 命题 ID：L1-SOURCE（`01_claims.csv` 第 3 行）
- 研究线：A
- 作者：@quartz
- 依赖：REP-HS（(R1)–(R5)，审查通过 `8486103f`）；REC-07
- 来源基线：`750cd0f4eb2560881828513a13d74d93779d0516`（快照 §3.1–3.4、§3.9）
- 数值核验：`checks/check_l1_source.py`（精确有理数，44 项，`ALL PASS`）
- 数学状态：**推导源出快照已复核；本稿把 §3.1–3.9 的分散陈述收拢为单一命题，并把「末步 / 平均 / 相对误差」三者的条件分开写清**。仍待非作者复核（Director 指派）。

本稿是**整理与边界澄清**，不是新定理：核心恒等式全部来自快照 §3.2 与 REP-HS。新增的内容有三处——(i) 把「加权预算」与「无权重预测误差」的区别用三个精确反例钉死；(ii) 明确 $\Delta$ 的空间读法在非正交特征下不成立；(iii) 给出三档结论各自的充分条件表（§7）。

---

## 1. 命题陈述与假设

设 $\mathcal H$ 为实可分 Hilbert 空间，$\phi:\mathcal Z\to\mathcal H$ 为特征映射（指数 Fock 核或仿射核均可），$\phi_t=\phi(z_t)$，自核

$$
\kappa_t=\langle\phi_t,\phi_t\rangle\in(0,\infty).
$$

**A1（无噪、精确可实现）.** 存在有界线性 $W_g:\mathcal H\to\mathbb R^d$（$d<\infty$）使

$$
y_t=W_g\phi_t\qquad\text{对一切 }t\ge1 .
$$

**A2（source 与单位增益）.** 零初值 $W_0=0$，在线

$$
v_t^*=W_{t-1}\phi_t,\qquad r_t=y_t-v_t^*,\qquad W_t=W_{t-1}+\frac{r_t\phi_t^*}{\kappa_t}.
$$

$v_t^*$ 在见到 $y_t$ 之前算出，故 $r_t$ 计分一次真实预测；更新后 $W_t\phi_t=y_t$。

**A3（自核有界）.** $\kappa_t\le\kappa_{\max}<\infty$（指数核下由状态有界给出，见 §4）。

**命题 L1-SOURCE.** 在 A1–A3 下：

1. （加权预算，精确恒等式）令 $E_t=W_g-W_t$，

$$
\boxed{\ \sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}=\|W_g\|_{\mathrm{HS}}^2-\|W_g-W_N\|_{\mathrm{HS}}^2\le\|W_g\|_{\mathrm{HS}}^2\ }
$$

2. （绝对一致性）$C_{\rm pred}:=\kappa_{\max}\|W_g\|_{\mathrm{HS}}^2$ 时

$$
\sum_{t\ge1}\|r_t\|^2\le C_{\rm pred},\qquad \|r_t\|\to0,\qquad \frac1N\sum_{t\le N}\|r_t\|^2\le\frac{C_{\rm pred}}{N}.
$$

3. （能做与不能做）**平方可和本身不给末步的一致速率**，也不给相对误差；两者的充分条件见 §7。

**这不是 L2、L3 或 L4。** 命题不含任何恢复率、算子收敛或重启结构；它只说明在线残差在加权意义下可和，以及在自核有界时可和组织成绝对可和。

---

## 2. 记号、source 与预算恒等式（PRED-01）

### 2.1 定长算子与严格因果

快照 §3.1 的 source 权重为

$$
(\mathsf A_{\rm src})_{t,s}=\mathbf1_{\{s\le t\}}\frac{K(z_t,z_s)}{\kappa_s},\qquad K(z_t,z_s)=\langle\phi_t,\phi_s\rangle .
$$

注意对角 $(\mathsf A_{\rm src})_{t,t}=K(z_t,z_t)/\kappa_t=1$，**但零初值在线递推不经过对角**：$v_t^*$ 只用到 $s<t$。若误按 $s\le t$ 读取（把对角 1 计入），$t=1$ 时得 $v_1=y_1-v_1$，即 $v_1=y_1/2\ne0$，是另一个预测器。故「严格过去」不是可选项，是定义的一部分；`checks/check_l1_source.py` 组 (a1)–(a3) 精确核过这一点。

### 2.2 五步

1. **等价性.** $(\mathsf A_{\rm src})_{t,t}=1$ 且 $W_{t-1}=\sum_{s<t}r_s\phi_s^*/\kappa_s$，代入 $v_t^*=W_{t-1}\phi_t$ 得 $v_t^*=\sum_{s<t}(\mathsf A_{\rm src})_{t,s}(y_s-v_s^*)$。两个写法逐前缀一致。
2. **HS 合法性.** $\|u\phi^*\|_{\mathrm{HS}}^2=\|u\|^2\|\phi\|^2$，有限和保持 HS，故 $W_t$ 在 A1–A3 下恒为 HS 算子。
3. **投影递推.** 记 $\nu_t=\phi_t/\sqrt{\kappa_t}$、$P_t=I-\nu_t\nu_t^*$。由 $r_t=E_{t-1}\phi_t$ 与 $\phi_t^*/\kappa_t=\nu_t^*/\sqrt{\kappa_t}$ 得
   $$
   E_t=E_{t-1}P_t .
   $$
4. **单步下降.** 取任意正交基把 $\nu_t$ 补成单位正交系，$\|E_{t-1}\nu_t\|^2$ 是沿 $\nu_t$ 的分量，与其正交补分量拆分（Pythagoras）：
   $$
   \|E_{t-1}\|_{\mathrm{HS}}^2-\|E_t\|_{\mathrm{HS}}^2=\|E_{t-1}\nu_t\|^2=\frac{\|r_t\|^2}{\kappa_t}.
   $$
5. **望远镜.** $E_0=W_g$，对 $t=1..N$ 求和即得命题 1。

### 2.3 仿射约束读法

source 更新等于把 $W_{t-1}$ 正交投影到 $\{W:W\phi_t=y_t\}$：修正量 $r_t\phi_t^*/\kappa_t$ 与一切可行方向 $U\phi_t=0$ 在 HS 内积下正交。raw 更新（不除 $\kappa_t$）对应约束 $W\phi_t=\kappa_t y_t$，见 L3 §4.5 的放大反例。

---

## 3. 有界自核下的绝对一致性（PRED-02）与三个边界例

### 3.1 由 A3 得到的绝对界

$\kappa_t\le\kappa_{\max}$ 把命题 1 的加权和向下控制：

$$
\sum_{t\le N}\|r_t\|^2\le\kappa_{\max}\sum_{t\le N}\frac{\|r_t\|^2}{\kappa_t}\le\kappa_{\max}\|W_g\|_{\mathrm{HS}}^2=C_{\rm pred}.
$$

部分和单调有界 $\Rightarrow$ $\|r_t\|\to0$；前 $N$ 项平均 $\le C_{\rm pred}/N$。**不需要**特征方向的周期性或回归。

### 3.2 三个边界例（三档结论分别在哪里失效）

**(B1) 加权和可和、无权重误差不降。** 取 $\ell^2$ 的标准正交基 $e_t$，$\phi_t=te_t$，$W_ge_t=1/t$。则 $W_g$ 是 HS 的（$\|W_g\|_{\mathrm{HS}}^2=\sum_t1/t^2<\infty$），但 $\phi_t$ 与全部过去正交，故 $v_t^*=0$、$r_t=y_t=1$ 对一切 $t$。加权和 $\sum\|r_t\|^2/\kappa_t=\sum1/t^2$ 精确饱和 $\|W_g\|^2$，而**无权重预测误差恒为 1**。⇒ 命题 1 的加权形式是本质的，去掉 $1/\kappa_t$ 不成立。

**(B2) 末步可以等于全部预算。** 取 $\kappa_t\equiv1$，$\phi_t=e_1$（$t<N$）、$\phi_N=e_2$，$W_ge_1=0$、$W_ge_2=1$。前 $N-1$ 步残差为 0，第 $N$ 步恰为 1，$C_{\rm pred}=1$，且 $1\gg C_{\rm pred}/N$。⇒ 平均界 $C_{\rm pred}/N$ **不能**逐点化：没有对「最后一位」的 $C_{\rm pred}/N$ 型界。

**(B3) 绝对误差趋零、相对误差不降。** 取互相正交的单位特征，$y_t=2^{-t}$。则 $r_t\to0$，但 $\|r_t\|/\|y_t\|\equiv1$。⇒ 相对预测误差**不能**由绝对界的 $r_t\to0$ 推得；需要零标签位置单列，并且需要渐近系数与非消去条件（快照 §3.9）。

**(B4) 前缀最小二乘读法是空的。** 在 A1 精确可实现下，任意前缀上的最小二乘最小残差为 0（$W_g$ 本身就是解），而在线和严格为正。⇒ 命题 1 的左端必须读作**在线平均**，不能读作「前缀最小二乘残差」；`check_l1_source.py` 组 (e1)(e2) 核过。

---

## 4. 仿射核 AR(p) 的常数（PRED-03）

设 $y_t=x_{t+1}=\sum_{j=1}^pA_jx_{t-j+1}$，$\zeta_t=(x_t,\dots,x_{t-p+1})\in\mathbb R^{pd}$，$B=[A_1\cdots A_p]$，$\sup_t\|\zeta_t\|\le R_0$，仿射核

$$
K(z,q)=1+z^\top q,\qquad \phi(\zeta)=(1,\zeta)\in\mathbb R^{1+pd},\qquad W_g=[\,0\ \ B\,].
$$

则精确可实现，且

$$
\|W_g\|_F^2=\sum_{j=1}^p\|A_j\|_F^2,\qquad 1\le\kappa_t=1+\|\zeta_t\|^2\le1+R_0^2,
$$

故

$$
\sum_{t\ge1}\|y_t-v_t^*\|^2\le(1+R_0^2)\sum_{j=1}^p\|A_j\|_F^2 .
$$

$1\le\kappa_t$ 来自常数特征（$\langle(1,\zeta),(1,\zeta)\rangle=1+\|\zeta\|^2\ge1$），常数项在零状态处使自核严格正。**这是本单元的主要设定**：不考虑「自核趋于 0」的病态（齐次线性核 $\phi(\zeta)=\zeta$ 在 $\zeta_t=0$ 时 $\kappa_t=0$，需另立跳过规则，见 §7 的限制）。

指数 Fock 核下 $\kappa_t=e^{\|w_t\|^2}\ge1$，同样避开该病态；具体常数由 $B$、$G$ 与状态界给出（见 L3 §2.1 的等价形式）。

---

## 5. 极限量 $\Delta$ 与空间读法的条件（PRED-04）

由命题 1，$\|W_g-W_N\|_{\mathrm{HS}}^2$ 随 $N$ 单调不增，故

$$
\Delta_N:=\|W_g-W_N\|_{\mathrm{HS}}^2\downarrow\Delta,\qquad
\Delta=\|W_g\|_{\mathrm{HS}}^2-\sum_{t\ge1}\frac{\|r_t\|^2}{\kappa_t}\ge0,
$$

且 $\Delta=0\iff W_N\to W_g$ 于 HS。

- **预测一致与恢复在一般情形下不等价。** 取同一方向重复的特征，$\phi_t=e_1$、$W_ge_1=0$、$W_ge_2=1$：从第 1 步起 $r_t=0$（预测完全一致），而 $W_N$ 永不移动、$\Delta=1$。⇒ 若多个算子给相同标签，恢复目标必须先点名（`check_l1_source.py` 组 (l1)(l2)）。
- **空间读法是有条件的。** 令 $S=\overline{\rm span}\{\phi_t\}$。一般只有 $\Delta=\|E_N\|^2$；**并非**恒有 $\Delta=\|W_g\Pi_{S^\perp}\|^2$。后者需要投影积 $P_1\cdots P_N$ 本身是到 $S^\perp$ 的正交投影（例如特征两两正交）。反例：$\phi_1=(1,0)$、$\phi_2=(1,1)$（非正交），$S=\mathbb R^2$、$\|W_g\Pi_{S^\perp}\|^2=0$，而 $\Delta=1/2$（组 (m1)–(m3)）。快照 §3.5 的 $\Delta=\|W_g(I-\Pi_S)\|^2$ 只在「有限周期重复 + 投影积收缩」下成立，**一般轨迹须先验证该收缩**，仅凭张成不能清掉 $S$ 内部误差。

---

## 6. 先验、深度初始化与失配（PRED-05、PRED-06）

**先验 $W_0\ne0$.** 同一望远镜给出

$$
\sum_{t\le N}\frac{\|r_t\|^2}{\kappa_t}=\|W_g-W_0\|_{\mathrm{HS}}^2-\|W_g-W_N\|_{\mathrm{HS}}^2,
$$

且在线递推的显式解为 $v_t^{*,W_0}=W_0\phi_t+\sum_{s<t}(\mathsf A_{\rm src})_{t,s}(y_s-v_s^{*,W_0})$。故预算只把 $\|W_g\|^2$ 换成 $\|W_g-W_0\|^2$；用 $C_{\rm pred}$ 时同样替换。

**深度初始化.** 若把 $V^0$ 用作有限层的初值而保留 $V^*$，则 source-only 的有限层误差为 $(I-\eta\mathsf A_{\rm src})^\ell(V^0-V^*)$，与预算正交。

**失配（$W_{\rm ref}\ne W_g$）.** 对任意 HS 的 $W_{\rm ref}$，令 $F_t=W_{\rm ref}-W_t$、$\epsilon_t=y_t-W_{\rm ref}\phi_t$，则 $r_t=F_{t-1}\phi_t+\epsilon_t$，且

$$
\sum_{t\le N}\frac{\|r_t\|^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}
=\|W_{\rm ref}-W_0\|_{\mathrm{HS}}^2-\|W_{\rm ref}-W_N\|_{\mathrm{HS}}^2 .
$$

交叉项 $\langle\epsilon_t,r_t\rangle$ 的符号可变，故**不能**把失配直接读成「预算被 $\epsilon$ 抬高」，只能说差额由交叉项吸收。raw 缩放下约束残差为 $\kappa_t r_t$、能量项为 $\kappa_t\|r_t\|^2$。

---

## 7. 末步、平均、相对误差：条件表（快照 §3.9，本行首个待核项）

| 结论 | 需要的条件 | 反例（若无该条件） |
| --- | --- | --- |
| 加权和 $\sum\|r_t\|^2/\kappa_t\le\|W_g\|^2$ | 仅 A1（精确可实现、单位增益、零初值） | —（恒等式，无假设泄漏） |
| 无权重 $\sum\|r_t\|^2$ 收敛、$\|r_t\|\to0$ | A3：$\sup_t\kappa_t<\infty$ | (B1)：$\kappa_t=t^2$，误差恒 1 |
| 平均 $\frac1N\sum_{t\le N}\|r_t\|^2\le C_{\rm pred}/N$ | A3 | —（平均界在 A3 下恒成立） |
| 末步 $\|r_N\|^2\le C/N$ | **额外**需要特征方向的一致非退化或周期结构 | (B2)：末步恰为全部预算 |
| 相对 $\|r_t\|/\|y_t\|\to0$ | **额外**需要 $y_t\ne0$ 剔除、渐近系数与非消去 | (B3)：比值恒 1 |

补充三条从快照 §3.9 提炼的可用工具：

- 守恒轨道下 $\|r_t\|\le\sqrt{\kappa_t}\,\|E_{t-1}\Pi_S\|_{\mathrm{HS}}$（组 (j1)(j2) 核过）；这把残差接到 $S$ 内部误差，但不给速率。
- 衰减轨道相对误差需要 $y_t\ne0$，零标签位置单列。
- C1 的正残差不能单独给相对平台，需渐近系数 + 非消去。

**结论：命题 1 的加权预算是唯一无须 A3 的版本；其余三档都各有独立条件，不可互换。** 这正是本行「区分末步、平均、相对误差所需条件」要回答的问题。

---

## 8. 数值核验（只核代数骨架与边界反例）

`checks/check_l1_source.py`，精确有理数（`fractions.Fraction`），无浮点、无容差，**44 项全部通过（`ALL PASS`）**：

| 组 | 内容 | 项数 |
| --- | --- | --- |
| (a) | 在线 $v_t$ = 严格因果不动点；$A_{tt}=1$；非因果读法给 $y_1/2$ | 1+1+1 |
| (b) | $E_t=E_{t-1}P_t$ 与 Pythagoras $\Delta E^2=\|r_t\|^2/\kappa_t$ | 5+5 |
| (c) | 望远镜与一阶预算 | 1+1 |
| (d) | $C_{\rm pred}$ 界与前缀平均 | 1+1 |
| (e) | 最小二乘读法为空（0 vs 严格正） | 1+1 |
| (f) | (B1)：$\phi_t=te_t$ 饱和、$\|r_t\|\equiv1$ | 4 |
| (g) | (B2)：末位残差 $[0,0,0,1]$、$C_{\rm pred}=1$ | 3 |
| (h) | (B3)：相对误差恒 1、$r_t\to0$ | 3 |
| (i) | 仿射核 $1\le\kappa\le1+R_0^2$、AR(p) 预算 | 4 |
| (j) | $\|r_t\|^2\le\kappa_t\|E\Pi_S\|_{\mathrm{HS}}^2$ | 2 |
| (k) | 两种符号约定给出相同平方范数与预算 | 2 |
| (l) | 预测一致但算子不恢复 | 2 |
| (m) | $\Delta$ 的几何读法在非正交特征下失效 | 3 |
| (n) | 先验 $W_0$ 平移预算 | 2 |

运行：`python -B research_materials/theory_work/noiseless_swarm/checks/check_l1_source.py`。

> **声明。** 这是**有限维实例**上的代数核验，**不证明**命题 1 的任何一般陈述，也不覆盖指数核的无限维情形；它只排除符号错误并精确复现 §3 的三个边界反例。一般性来自 §2 的五步推导，而这些步骤依赖 REP-HS 的 HS 合法性。

---

## 9. 给下游的登记

| 项 | 内容 | 使用者 |
| --- | --- | --- |
| 预算 | $\sum_{t\le N}\|r_t\|^2/\kappa_t=\|E_0\|^2-\|E_N\|^2$，$E_t=W_g-W_t$ | L2、L3、B、C、D |
| 绝对界 | $C_{\rm pred}=\kappa_{\max}\|W_g\|_{\mathrm{HS}}^2$；$r_t\to0$；平均 $C_{\rm pred}/N$ | B、C |
| 不可用 | 末步一致速率、相对误差、$\Delta=\|W_g\Pi_{S^\perp}\|^2$（非正交时） | 全部（勿误引用） |
| 仿射核常数 | $1\le\kappa\le1+R_0^2$，$\|W_g\|_F^2=\sum_j\|A_j\|_F^2$ | B、C |
| 符号 | 本稿取 $E_t=W_g-W_t$（快照约定）；L3-RESTART 取 $W_t-W_g$，递推相同、平方范数相同 | L3、D |

---

## 10. 审查清单（请非作者逐项给通过或首个缺口）

1. **§2.1 严格因果**：$(\mathsf A_{\rm src})_{t,t}=1$ 是否确不进入零初值在线递推；非因果读法给 $y_1/2$ 的推导。
2. **§2.2 五步**：$E_t=E_{t-1}P_t$ 的符号（$E_t=W_g-W_t$）、单步下降 $\|E_{t-1}\nu_t\|^2=\|r_t\|^2/\kappa_t$、望远镜的边界项。
3. **§3.2 三个反例**：$\phi_t=te_t$ 的 HS 合法性与「$r_t\equiv1$」；末位例是否真的突破 $C_{\rm pred}/N$；相对误差例的零标签处理。
4. **§5 空间读法**：非正交反例 $\phi_1=(1,0)$、$\phi_2=(1,1)$ 的 $\Delta=1/2$ 与 $\|W_g\Pi_{S^\perp}\|^2=0$ 是否都对。
5. **§6 失配恒等式**：交叉项 $-2\langle\epsilon_t,r_t\rangle$ 的推导与符号。
6. **§7 条件表**：三档结论的充分条件是否既充分也（在所列反例意义下）必要。

结论格式请写「L1-SOURCE：通过 / 首个缺口在第 X 节第 Y 步」并附 SHA。


---

<a id="doc-5"></a>

## L2 单频可见率

包内来源：research_materials/theory_work/noiseless_swarm/C_visible_rate/C-L2-RATE.md

# C-L2-RATE｜单频守恒轨道的可见 Hilbert–Schmidt 恢复率

作者为 @cobalt。依据 [研究契约](#doc-1)、[理论快照 §6.5–6.6 及专题 C §3](research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) 和启动基线 `da55a1387b638aecd6501b41c5520513ee90014c`。下文重写了共同表示、可见误差分解和窗口收缩中实际使用的等式，以便逐式复核。

## 1. 物理轨道、目标和主界

固定真实二阶递推的伴随矩阵 $C_{\rm sys}$、$B=[A_1\ A_2]$、实际核度量 $G\succ0$ 和第一条可更新样本的白化状态 $w_1=G^{1/2}Z_1$。假设 $C_{\rm sys}^*G C_{\rm sys}=G$。设 $O=G^{1/2}C_{\rm sys}G^{-1/2}$，$w_1=c+ra$，其中 $Oc=c$，$r>0$，$a,b$ 是与 $c$ 正交的实标准正交向量，并且 $O$ 在 $(a,b)$ 平面上旋转 $2\pi\alpha$。取 $a$ 沿初始旋转分量，$b$ 沿旋转正向。允许 $c=0$。那么第 $n+1$ 个实际样本为

$$
w_{n+1}=c+r\big(a\cos(2\pi n\alpha)+b\sin(2\pi n\alpha)\big),
\qquad n\ge0.
$$

首先取无理 $\alpha$。记 $D=BG^{-1/2}$，$R^2=\|c\|^2+r^2$，$s=r^2/2$，$\zeta_k=e^{2\pi i k\alpha}$。定义

$$
p_k=e^{-r^2}I_{|k|}(r^2),\qquad
v_0=e^{-R^2/2}Dc,\qquad
v_{\pm1}=e^{-R^2/2}\frac r2(Da\pm iDb),\qquad
v_k=0\quad(|k|>1).
$$

这里 $I_j(2s)=\sum_{\ell\ge0}s^{j+2\ell}/(\ell!(j+\ell)!)$。$v_k$ 是输出空间的复向量。谱像使用负指数展开 $\sum_k v_k\zeta_k^{-n}$，所以含 $+iDb$ 的 $v_1$ 与 $e^{-2\pi i n\alpha}$ 配对。物理目标沿谱原子取值 $f(\zeta_k)=v_k/p_k$。令

$$
V=\left(\sum_{k=-1}^1\frac{\|v_k\|^2}{p_k}\right)^{1/2},
\qquad H=\sum_{k=-1}^1\frac{\|v_k\|}{p_k}.
$$

对整数 $K\ge1$ 保留 $|k|\le K$ 的原子，定义

$$
\begin{aligned}
P_K&=\sum_{|k|\le K}p_k, &\tau_K&=1-P_K, &p_{*,K}&=\min_{|k|\le K}p_k,\\
\delta_K&=\min_{1\le j\le2K}\|j\alpha\|_{\mathbb R/\mathbb Z},
&\rho_K&=2\sin(\pi\delta_K), &m_K&=\lceil2/\delta_K\rceil,\\
\gamma_K&=\frac{(m_K-\delta_K^{-1})p_{*,K}}{P_K},
&c_m&=\sum_{j=0}^{m-1}(1+\sqrt{j})^2,
&q_K&=\sqrt{1-\gamma_K/c_{m_K}}.
\end{aligned}
$$

对无噪单位增益 source 单遍更新、$W_0=0$、$N$ 个已揭晓且各使用一次的标签，$M=N$。对每个 $N\ge0$ 和每个 $K\ge1$，有

$$
\boxed{\quad
\|W_N-W_g\Pi_S\|_{\rm HS}
\le \frac{V}{\sqrt{P_K}}q_K^{\lfloor N/m_K\rfloor}
+H(1+4/\rho_K)\sqrt{\tau_K}.
\quad} \tag{1}
$$

$S$ 是完整轨道的特征闭张成，$W_g=D\pi_1$，$V=\|W_g\Pi_S\|_{\rm HS}\le\sqrt{\operatorname{tr}(BG^{-1}B^*)}$。可取式 (1) 与 $V$ 中较小者。$K$ 只用于证明和选择观察量。下文给出对任意无理频率的 $N(\varepsilon)$ 规则及丢番图条件下的显式平方误差率。

例如取 $d=1$、$A_2=-1$、$A_1=2\cos(2\pi\alpha)$、$0<\alpha<1/2$ 和

$$
G=\begin{pmatrix}1&-\cos(2\pi\alpha)\\-\cos(2\pi\alpha)&1\end{pmatrix}.
$$

直接代入可得 $C_{\rm sys}^*GC_{\rm sys}=G$。$O$ 的迹和行列式分别为 $2\cos(2\pi\alpha)$ 和 $1$，因此任一非零初态按上述旋转描述，且 $c=0$。例如可固定 $\alpha=\sqrt2-1$ 和 $Z_1=(1,0)^*$。这给出了使用真实 AR(2) 标签的单频实例。

## 2. 谱等距与一次块目标

令 $\nu_{n+1}=e^{-R^2/2}\phi(Z_{n+1})$，其中 $\phi$ 是实际 $G$ 下的对称 Fock 特征。取复化以应用频率工具，内积对第一个变量线性。对于 $n,l\ge0$，

$$
\langle\nu_{n+1},\nu_{l+1}\rangle
=e^{-r^2}e^{r^2\cos(2\pi(n-l)\alpha)}
=\sum_{k\in\mathbb Z}p_k\zeta_k^{n-l}.
$$

第一式用 $\|w_{n+1}\|^2=R^2$ 及 $w_{n+1}^*w_{l+1}=\|c\|^2+r^2\cos(2\pi(n-l)\alpha)$。第二式把 $\exp(s e^{i\theta})\exp(s e^{-i\theta})$ 的绝对收敛级数按幂次合并。取 $n=l$ 得 $\sum_kp_k=1$。因此 $\mu=\sum_kp_k\delta_{\zeta_k}$ 是奇异概率测度，尽管原子在圆上稠密。把 $\nu_{n+1}$ 送到 $e_n(\zeta)=\zeta^n$ 保持所有 Gram 元素，延拓为 $J:S_{\mathbb C}\to L^2(\mu)$ 的酉算子。满射由非负次指数在奇异测度 $L^2$ 中的稠密性得出。[Herr–Weber，Lemma 1](https://www.mdpi.com/2075-1680/6/2/7)

对输出实标准正交基 $(e^{\rm out}_j)$，令 $h_j=\Pi_SW_g^*e^{\rm out}_j$。物理模型给出归一化标签

$$
\langle h_j,\nu_{n+1}\rangle
=(e^{-R^2/2}D w_{n+1})_j
=\sum_{k=-1}^1 (v_k)_j\zeta_k^{-n}.
$$

$W_g$ 只作用于一次块，该块为 $w_{n+1}$。由于 $\int f_j\overline{e_n}\,d\mu=\sum_k(v_k)_j\zeta_k^{-n}$，非负次指数的稠密性给出 $Jh_j=f_j$。平方求和得到 $\sum_j\|h_j\|^2=\|f\|_{L^2(\mu)}^2=V^2$。

## 3. 真实残差等于 Hardy 系数尾

以 $P_i^{\rm proj}=I-\nu_i\otimes\nu_i$ 表示实际投影（与质量 $P_K$ 区分），并记 $E_i=W_g-W_i$。无噪更新给出 $E_i=E_{i-1}P_i^{\rm proj}$。每个 $P_i^{\rm proj}$ 保持 $S$，且 $W_N$ 在 $S^\perp$ 上为零，所以

$$
\|W_N-W_g\Pi_S\|_{\rm HS}^2
=\sum_j\|P_N^{\rm proj}\cdots P_1^{\rm proj}h_j\|^2.
$$

复化保持这些范数。对 $L^2(\mu)$ 中任一 $f_j$，第 $n$ 个消元系数为 $d_{j,n}=\langle r_{j,n},e_n\rangle$，其中 $r_{j,0}=f_j$，$r_{j,n+1}=r_{j,n}-d_{j,n}e_n$。这是依序访问 $n=0,1,\ldots$ 的 Kaczmarz 递推。前 $N$ 步逐步损失 $\sum_{n<N}|d_{j,n}|^2$。奇异概率测度的 Parseval 等式给出 $\|f_j\|^2=\sum_{n\ge0}|d_{j,n}|^2$，其解析函数是归一化 Cauchy 变换

$$
F_j(z)=V_\mu f_j(z)=\frac{C_\mu f_j(z)}{C_\mu1(z)},\qquad
C_\lambda h(z)=\int\frac{h(\zeta)}{1-z\overline\zeta}\,d\lambda(\zeta).
$$

因此 $\|W_N-W_g\Pi_S\|_{\rm HS}=\|\mathcal T_N F\|_{H^2}$，$\mathcal T_N$ 保留向量值级数中 $n\ge N$ 的系数，$F=(F_j)_j$。标签数 $N$ 对应保留从第 $N$ 项开始的尾系数。[Herr–Weber，Theorem 1、Proposition 1](https://www.mdpi.com/2075-1680/6/2/7)

## 4. 保持目标支撑的 Clark 截断

记 $\mu_{\rm in}=\sum_{|k|\le K}p_k\delta_{\zeta_k}$、$\mu_{\rm tail}=\mu-\mu_{\rm in}$、$\widehat\mu_K=\mu_{\rm in}/P_K$。令 $F_K=V_{\widehat\mu_K}f$。由于 $f$ 的谱支撑包含在保留集合中，两个变换的分子可统一写成 $C_{\mu_{\rm in}}f$。故

$$
F-F_K=-F_K\frac{C_{\mu_{\rm tail}}1}{C_\mu1}
=-F_K V_\mu\mathbf 1_{\rm tail},\qquad
\|F-F_K\|_{H^2}\le\|F_K\|_{H^\infty}\sqrt{\tau_K}.
$$

第二式对标量因子使用上节的等距，乘以有界解析向量函数，再对有限输出求平方和。

求 $H^\infty$ 界时，记 $A(z)=C_{\mu_{\rm in}}1(z)$，$b_k(z)=p_k/(1-z\overline\zeta_k)$。对 $|z|<1$，

$$
\Re\frac1{1-z\overline\zeta_k}
=\frac12\left(1+\frac{1-|z|^2}{|1-z\overline\zeta_k|^2}\right)>\frac12,
\qquad |A(z)|\ge P_K/2.
$$

若 $|z-\zeta_k|\ge \rho_K/2$，则 $|b_k/A|\le4p_k/(P_K\rho_K)\le4/\rho_K$。若 $|z-\zeta_k|<\rho_K/2$，其余保留原子满足 $|z-\zeta_l|\ge\rho_K/2$，因此 $|A-b_k|\le2P_K/\rho_K$，从而 $|b_k/A|\le1+4/\rho_K$。利用 $F_K=\sum_{k=-1}^1 f(\zeta_k)b_k/A$，得到

$$
\|F_K\|_{H^\infty}\le H(1+4/\rho_K).
\tag{2}
$$

这一步只用保留原子的弦距。等距和尾质量 $\tau_K$ 对应完整谱测度。

## 5. MV 窗口与 REC-08 收缩

在 $L^2(\widehat\mu_K)$ 中，$e_n$ 仍是单位向量。将 $u$ 等距写入欧氏坐标 $U_k=\sqrt{p_k/P_K}\,u(\zeta_k)$，则任意整数 $t\ge0$、窗口长度 $m$ 满足

$$
\sum_{n=t}^{t+m-1}|\langle u,e_n\rangle|^2
\ge (m-\delta_K^{-1})\sum_{|k|\le K}|U_k|^2\frac{p_k}{P_K}.
\tag{3}
$$

具体地，取 $x_k=-k\alpha\pmod 1$，$a_k=U_k\sqrt{p_k/P_K}$。展开 $\sum_{n=t}^{t+m-1}|\sum_k a_k e^{2\pi i n x_k}|^2$，对角项为 $m\sum_k|a_k|^2$。用有限几何和把非对角项写为两个 $\csc(\pi(x_k-x_l))$ 双线性和之差，每项系数模为 $1/2$，其余相位可吸收入 $a_k$。MV 的模 1 间距版本将每个双线性和的绝对值控制为 $\delta_K^{-1}\sum_k|a_k|^2$，合计给出式 (3)。取 $m=m_K$ 得窗口 Gram 下界 $\gamma_K I$，以及 $\gamma_K\ge m_K p_{*,K}/(2P_K)>0$。[Montgomery–Vaughan，§2，Lemma 2 的 (2.1) 及后续几何和](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

复 Hilbert 空间中的 REC-08 可直接由正交投影验证。对窗口起点的单位向量 $u$，记第 $j$ 步前后的向量为 $u_{j-1},u_j$，$u_0=u$，单位方向为 $\xi_j$。令 $d_j=\langle u_{j-1},\xi_j\rangle$，则 $u_j=u_{j-1}-d_j\xi_j$，窗口总损失 $\Delta=1-\|u_m\|^2=\sum_{j=1}^m|d_j|^2$。有

$$
|\langle u,\xi_j\rangle|
\le |d_j|+\|u-u_{j-1}\|
\le(1+\sqrt{j-1})\sqrt\Delta .
$$

平方求和给 $\gamma_K\le c_m\Delta$。每个完整窗口使范数乘至多 $q_K$，不足一窗的投影均收缩。$\widehat\mu_K$ 也是奇异概率测度，故 §3 的等式应用于 $F_K$ 给

$$
\|\mathcal T_N F_K\|_{H^2}
\le q_K^{\lfloor N/m_K\rfloor}\|f\|_{L^2(\widehat\mu_K)}
=q_K^{\lfloor N/m_K\rfloor}V/\sqrt{P_K}.
$$

结合 $\|\mathcal T_N(F-F_K)\|\le\|F-F_K\|$ 和式 (2) 得主界 (1)。因此有限窗收缩作用在归一化的有限谱模型内，完整无限维轨道误差由系数尾比较得到。

## 6. Bessel 尾、精度规则和丢番图率

令 $b_j=s^j/j!$，$j\ge0$。Bessel 级数首项给下界，用 $j!/(j+\ell)!\le1$ 求和给上界

$$
e^{-2s} b_j\le p_j\le e^{-2s+s^2} b_j,\qquad
p_{*,K}\ge e^{-2s}\min(1,b_K),\qquad
\tau_K\le4e^{-2s+s^2}b_{K+1}\quad(K+2\ge2s).
\tag{4}
$$

第二项用 $b_j$ 的相邻比 $s/(j+1)$ 单调递减，因此区间最小值在端点。第三项对双侧尾用相邻比至多 $1/2$ 的几何级数。

**达到指定 HS 误差。** 若 $V=0$，误差始终为零。若 $\varepsilon\ge V$，可取 $N=0$。其余情形先找 $K\ge1$，使 $H(1+4/\rho_K)\sqrt{\tau_K}\le\varepsilon/2$，可用式 (4) 的显式上界代入。然后取

$$
N(\varepsilon)=m_K\left\lceil
\frac{2c_{m_K}}{\gamma_K}
\log\frac{2V}{\varepsilon\sqrt{P_K}}
\right\rceil. \tag{5}
$$

由 $\sqrt{1-x}\le e^{-x/2}$，该窗口数使式 (1) 的第一项至多 $\varepsilon/2$。$q_K=0$ 时同样适用。

对任意无理 $\alpha$，用有理逼近序列 $p/q$ 逐次选 $K=\lfloor q/4\rfloor$，只需约分后 $q\ge4$ 且 $|\alpha-p/q|<q^{-2}$。对 $1\le j\le2K$，$\|jp/q\|\ge1/q$，从而 $\|j\alpha\|\ge 1/q-j/q^2\ge1/(2q)$。无理数有无穷多个满足条件且分母无界的约分逼近。由抽屉原理，对每个整数 $Q\ge1$ 取 $1\le q\le Q$ 使 $\|q\alpha\|<1/Q$（对无理数可用严格不等式），得到 $|\alpha-p/q|<1/(qQ)\le q^{-2}$。约分保留不等式，且逼近误差趋零使约分后的分母无界。因为 $\rho_K=2\sin(\pi\delta_K)\ge4\delta_K$，有 $1+4/\rho_K\le1+2q$。式 (4) 的阶乘衰减压过 $1+2q$，故式 (5) 的选阶能达到任何正精度。用连分数收敛分数逐一检查上述条件即可选阶。

**丢番图条件下的显式平方误差率。** 设已知 $\|j\alpha\|\ge\varkappa j^{-\sigma}$ 对一切整数 $j\ge1$ 成立，$\varkappa>0$，$\sigma\ge1$。取 $K_0\ge1$ 使 $b_{K_0}\le1$ 且 $K_0+1\ge2s$。令 $N\ge3$，并定义

$$
\Lambda_N=K_0+\frac{\log N}{\log2},\qquad
u_N=\frac{144 e^{2s}}{\varkappa^2}(2\Lambda_N)^{2\sigma}\frac{\log N}{N}.
$$

取 $j=1$ 得 $\varkappa\le\|\alpha\|_{\mathbb R/\mathbb Z}\le1/2$，因此 $u_N\ge N^{-1}$。当 $u_N\le b_{K_0}$ 且 $N\ge 6\varkappa^{-1}(2\Lambda_N)^\sigma$ 时，令 $K_N$ 为满足 $K\ge K_0$ 且 $b_K\ge u_N$ 的最大整数。结合相邻比至多 $1/2$ 得 $K_N\le\Lambda_N$，由最大性得 $b_{K_N+1}<u_N$。用 $m_K\le 3/\delta_K$、$c_{m_K}\le 2m_K^2$、$\gamma_K\ge m_Kp_{*,K}/(2P_K)$，得到

$$
q_K^{\lfloor N/m_K\rfloor}
\le\exp\!\left(-\frac{p_{*,K}N}{16m_K^2}\right)
\quad (N\ge 2m_K).
$$

其中取 $K=K_N$ 时，$p_{*,K}\ge e^{-2s}u_N$ 和 $m_K\le3\varkappa^{-1}(2\Lambda_N)^\sigma$ 使指数的绝对值至少为 $\log N$，所以有限谱收缩项至多 $V/(\sqrt{p_0}N)$。式 (2)、(4) 给出

$$
\|W_N-W_g\Pi_S\|_{\rm HS}
\le \frac{V}{\sqrt{p_0}N}
+2H e^{-s+s^2/2}
\big(1+\varkappa^{-1}(2\Lambda_N)^\sigma\big)\sqrt{u_N}.
\tag{6}
$$

因此平方 HS 误差为 $O((\log N)^{4\sigma+1}/N)$，固定常数及生效条件见式 (6)。$1/N$ 对应平方误差，范数率为 $O((\log N)^{2\sigma+1/2}/\sqrt N)$。所有对数为自然对数。式 (1)、(5) 亦可用于已知有限频距的频率；丢番图全局条件只用于式 (6) 的统一选阶。

## 7. 周期及常值轨道

若 $\alpha=p/q$ 为既约分数，频谱原子按 $k\bmod q$ 合并。定义 $\widetilde p_j=\sum_{k\equiv j\bmod q}p_k>0$，$j=0,\ldots,q-1$，并用 $\widetilde v_j=\sum_{k\equiv j\bmod q}v_k$ 合并目标系数。实际谱像取值 $\widetilde v_j/\widetilde p_j$，物理可见初始范数 $\widetilde V=(\sum_j\|\widetilde v_j\|^2/\widetilde p_j)^{1/2}$。在 $q$ 次连续访问上，有限傅里叶正交给精确的窗口 Gram 特征值 $q\widetilde p_j$。因此

$$
\|W_N-W_g\Pi_S\|_{\rm HS}\le
\widetilde V\left(1-\frac{q\min_j\widetilde p_j}{c_q}\right)^{\lfloor N/q\rfloor/2}.
$$

$N<q$ 时右侧取 $\widetilde V$。若 $q=1$ 或白化状态从首条样本起恒定（包括 $r=0$），$S$ 由单个特征方向生成，第一次完整更新即得到 $W_g\Pi_S$。


---

<a id="doc-6"></a>

## L3 独立重启

包内来源：research_materials/theory_work/noiseless_swarm/A_foundations/L3-RESTART.md

# L3-RESTART｜同一系统独立重启的完整 HS 收敛（逐式复核稿）

- 命题 ID：L3-RESTART
- 研究线：A（复核）／D（前件）
- 作者：@quartz
- 依赖：REP-HS（(R1)–(R5)，审查通过 `8486103f`）；REC-07；外部原文 Kwapień–Mycielski 2001
- 来源基线：`750cd0f4eb2560881828513a13d74d93779d0516`（快照 §6.14）
- 数值核验：`checks/check_l3_restart.py`（精确有理数，27 项，全部通过；只核代数骨架与失败边界，不核几乎必然极限）
- 数学状态：**逐式复核通过；结论与快照一致**。修订史：`2d2547a`（首版）→ `2bc3941`（按 @cobalt #60 修 §2.1 两处符号、§2.2(i)(ii)(iii) 三处论证）→ `1815e48`（@cobalt 的单文件补丁，同四点、另一套写法）→ 本稿（合并两者：保留 §2.2 复化 + Weierstrass 写法，采纳 `1815e48` 对 §2.4 必要性的收紧、§2.5 支配收敛、§4.1 $RL$ 与显式失败见证、§4.2 条件平稳、§4.4 HS 条件）
- 外部原文：S. Kwapień, J. Mycielski, *On the Kaczmarz algorithm of approximation in infinite-dimensional spaces*, Studia Math. **148** (2001), 75–86, doi:10.4064/sm148-1-7。原文 PDF 已下载并逐页核对（Theorem 1 与 Proposition 1 在 §2）。**PDF 仅作校内核对，不入库。**
- 审稿状态：已获 @cobalt 非作者审查（#60，对照 `2d2547a`）：四处缺口全部接受并已改。@cobalt 对照 `2bc3941` 逐式复查判定主证明通过（#68），并要求按 `1815e48` 收紧 §2.4 无限维必要性、§4.2 单轨平稳性两处边界（#68/#69）——本稿已并入。改动后的合并版本仍待 @prism 优先复核（Director #25/#27）

---

## 1. 命题陈述

固定同一 $B\in\mathbb R^{d\times2d}$、$G\succ0$、$R=G^{1/2}$、$W_g=BR^{-1}\pi_1$（REP-HS），$d<\infty$。设 $\mu$ 为 $\mathbb R^{2d}$ 上的 Borel 概率，其**支撑含一个非空开集**。每次重启独立抽 $Z_i\sim\mu$，只取该次真实下一状态 $Y_i=BZ_i$（一条合法无噪标签），按原 source 更新、$W_0=0$、单位在线增益、$M=N$。

则

$$
\|W_N-W_g\|_{\mathrm{HS}}\longrightarrow0\qquad\text{几乎必然（对 }\mu^{\otimes\infty}）。
$$

附加（本轮补出，非快照内容）：$\|W_N-W_g\|_{\mathrm{HS}}$ 关于 $N$ **单调不增**，故还有 $\mathbb E\|W_N-W_g\|_{\mathrm{HS}}^2\downarrow0$。

**这不是 L4。** 命题不给任何速率、常数或 $N(\varepsilon)$，也不对 $\mu$ 的族给出一致性（§4.6）。

---

## 2. 证明

### 2.1 归约：归一化坐标下的 source 更新就是 Kaczmarz

记 $\phi_t=\phi(Z_t)$，$\kappa_t=\|\phi_t\|^2=e^{Z_t^\top GZ_t}>0$，$\nu_t=\phi_t/\sqrt{\kappa_t}$（$\|\nu_t\|=1$），$\Pi_t:=I-\nu_t\nu_t^*$。快照 §8.5 的单遍 source 写作 $W_N=\sum_{i\le N}a_i\phi_i^\top$、$a_i=r_i/\kappa_i$，即

$$
W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^\top,\qquad r_t=Y_t-W_{t-1}\phi_t\in\mathbb R^d .
$$

令 $E_t:=W_t-W_g$。因 $r_t=Y_t-W_{t-1}\phi_t=(W_g-W_{t-1})\phi_t=-E_{t-1}\phi_t=-\sqrt{\kappa_t}\,(E_{t-1}\nu_t)$，而 $\phi_t^\top/\kappa_t=\nu_t^\top/\sqrt{\kappa_t}$，得

$$
W_t=W_{t-1}-(E_{t-1}\nu_t)\,\nu_t^\top ,
\qquad
E_t=E_{t-1}\big(I-\nu_t\nu_t^\top\big)=E_{t-1}\Pi_t .
$$

$\kappa_t$ 完全约去。上两式的符号是本命题自设约定 $E_t=W_t-W_g$ 的直接后果，与快照 §3.2 的 $E_t=W_g-W_t$ 差一个整体符号；两套约定的递推式相同、平方范数相同（`checks/check_l3_restart.py` 组 (a) 在 $E=W-W_g$ 下逐步核过）。本节两处符号原稿写反，由 @cobalt #60 指出，已按 $E_0=-W_g$ 逐式复核更正。

**归一化坐标下的 CKD source 更新与 Kwapień–Mycielski 的 Kaczmarz 迭代是同一迭代**（KM §1 的 $P_k=\mathrm{Id}-e_kf_k$ 在 Hilbert 空间即 $I-\nu_t\nu_t^*$）。由 $E_0=-W_g$ 递推：

$$
E_N=-W_g\,\Pi_1\Pi_2\cdots\Pi_N .
\tag{2.1}
$$

这一步是本命题的全部结构内容：L3 不需要任何关于 $B$ 的条件，只需要 $Y_i=BZ_i$ 精确成立。

### 2.2 引理（解析性与特征线性稠密；本轮补全）

**引理 DEN.** 设 $h\in\mathcal H$、$U\subseteq\mathbb R^{2d}$ 非空开。若 $\langle h,\nu(z)\rangle=0$ 对一切 $z\in U$ 成立，则 $h=0$。

**证明。**
(i) **$F$ 整（从而实解析）。** 写 $h=\bigoplus_m h_m$，$h_m\in\mathrm{Sym}^m$，并把 $F$ 复化：对 $z\in\mathbb C^{2d}$ 令

$$
F(z)=\sum_{m\ge0}\frac{\langle h_m,(Rz)^{\otimes m}\rangle}{\sqrt{m!}},
$$

其中 $h_m$ 按复双线性延拓、$(Rz)^{\otimes m}$ 取复张量幂。每一项是 $z$ 的复多项式，故全纯。由 Cauchy–Schwarz 与 $\|(Rz)^{\otimes m}\|=\|Rz\|^m$，

$$
|F(z)|\le\sum_{m\ge0}\frac{\|h_m\|\,\|Rz\|^m}{\sqrt{m!}}
\le\|h\|\sum_{m\ge0}\frac{\big(\|G\|_{\rm op}^{1/2}\|z\|\big)^m}{\sqrt{m!}}<\infty
\qquad\text{局部一致（}z\text{ 在紧集上）},
$$

记 $a_m=a^m/\sqrt{m!}$、$a=\|G\|_{\rm op}^{1/2}\|z\|$；$a_m/a_{m-1}=a/\sqrt m\to0$，故 $\sum_m a_m<\infty$，且对 $\|z\|\le r$ 该和被 $\sum_m(\|G\|_{\rm op}^{1/2}r)^m/\sqrt{m!}$ 一致控制。故级数在 $\mathbb C^{2d}$ 的任意紧集上绝对且一致收敛；每项全纯，由 Weierstrass 收敛定理 $F$ 在 $\mathbb C^{2d}$ 上整。限制到 $\mathbb R^{2d}$ 得 $F$ 实解析。（这与 REP-HS §2.5 用的是同一个可和性事实 $\sum_m a^m/\sqrt{m!}<\infty$。）

(ii) **$F\equiv0$。** 因 $\kappa(z)=e^{z^\top Gz}>0$，$\langle h,\nu(z)\rangle=e^{-z^\top Gz/2}F(z)$，故 $F|_U=0$。$U$ 是 $\mathbb R^{2d}$（连通）中的非空开集；实解析函数若在一个非空开集上为零，则由**实解析恒等定理**在整个连通定义域上恒零（注意：实解析函数的零点集一般只闭不开，不能用「既开又闭」论证）。故 $F\equiv0$。

(iii) **各阶块为零。** 固定 $u\in\mathbb R^{2d}$，令 $z=tR^{-1}u$（$t$ 实标量），代入特征定义：$Rz=tu$，故 $(Rz)^{\otimes m}=t^m u^{\otimes m}$，

$$
F(tR^{-1}u)=\sum_{m\ge0}t^m\frac{\langle h_m,u^{\otimes m}\rangle}{\sqrt{m!}}\equiv0 .
$$

这是关于 $t$ 的一元幂级数恒等式，比较系数得第 $m$ 个系数为零，即

$$
\langle h_m,u^{\otimes m}\rangle=0\qquad\text{对一切 }u\in\mathbb R^{2d},\ m\ge0 .
$$

$m=0$：$h_0=0$。$m\ge1$：$u\mapsto\langle h_m,u^{\otimes m}\rangle$ 是对称 $m$ 线性形在对角线上的值；它恒零，故该对称 $m$ 线性形恒零（极化和公式），故 $\langle h_m,T\rangle=0$ 对一切 $T\in\mathrm{Sym}^m$，即 $h_m=0$。$\square$

> **注（本轮按 @cobalt #60 更正）。** 修正前三点各有缺陷：(i) 只对实变量做级数收敛，未说明为何足以得实解析；(ii) 误写「零点集既开又闭」；(iii) 误写 $F(tu)$ 直接给 $\langle h_m,u^{\otimes m}\rangle$，漏掉 $R$。现分别改为复化整性 + Weierstrass、实解析恒等定理、代入 $z=tR^{-1}u$。**等价写法**（@cobalt `1815e48`）：不做全 $\mathbb C^{2d}$ 复化，改取固定 $z_0,v$，对每个实方向 $z=z_0+tv$ 用 $\sum_m\sup_{|t|\le T}|\langle h_m,[R(z_0+tv)]^{\otimes m}\rangle|/\sqrt{m!}\le\|h\|e^{a_T^2/2}$（$a_T=\|Rz_0\|+T\|Rv\|$）得一元整延拓，再用一元恒等定理与 $v=z-z_0,t=1$ 推广到全空间；两条路线等价，本稿保留前者以便与 REP-HS §2.5 共用同一个可和性事实。

**推论 DEN-1。** $\overline{\mathrm{span}}\{\nu(z):z\in U\}=\mathcal H$（因 $U$ 非空的补空间只含 $0$）。特别地，若 $\mathrm{supp}\mu$ 含非空开集，则 $\{\nu(Z)\}$ 在 $\mathcal H$ 中线性稠密，且 $\mu(U)>0$（$U$ 开、位于支撑内、$\mu(U)=0$ 会与支撑是"测度为 1 的最小闭集"矛盾）。

**推论 DEN-2（$\mu$ 的协方差严格正）。** $R_\mu:=\mathbb E[\nu\nu^*]$。$\operatorname{tr}R_\mu=\mathbb E\|\nu\|^2=1$（故为迹类）。若 $\langle R_\mu x,x\rangle=\mathbb E|\langle x,\nu\rangle|^2=0$，则 $\langle x,\nu(z)\rangle=0$ 对 $\mu$-几乎一切 $z$ 成立；零点集 $Z_x=\{z:\langle x,\nu(z)\rangle=0\}$ 闭且 $\mu(Z_x)=1$，故 $Z_x\supseteq\mathrm{supp}\mu\supseteq U$，由引理 DEN 得 $x=0$。即 $R_\mu>0$ **严格**（但在无限维上没有统一正谱隙，§4.6）。

**注。** 引理 DEN 是本轮对快照 §6.14 的实质补全：快照只写"实解析唯一性及整延拓"，未给出 $F$ 的解析性来源（对一般 HS 算子 $h$ 它需要 §2.2(i) 的收敛界），也未说明"正定核"为何不能替代这一引理——REP-HS §4.5 登记的边界正是此处。

### 2.3 引用：Kwapień–Mycielski 2001

- **Theorem 1（原文 §2）.** $H$ 可分 Hilbert 空间，$\mu$ 为 $S(H)$ 上概率，其支撑在 $H$ 中线性稠密；则 $\mu^{\otimes\infty}(\{(\nu_k)\ \text{effective}\})=1$。其中"effective"指 Kaczmarz 迭代对每个 $x$ 收敛到 $x$，由 (KM (1.0)) $x-K_nx=\Pi_n\cdots\Pi_1x$，这等价于 $\Pi_n\cdots\Pi_1\to0$ **强收敛**（不是 $\to I$）。
- **Proposition 1（原文 §2）.** 若 $(\Pi_k)$ 是独立同分布的正交投影、$R=\mathbb E[\mathrm{Id}-\Pi_1]$ 为迹类且严格正，则 $\Pi_n\cdots\Pi_1\to0$ 强收敛几乎必然。证明核心：$A_n=\mathbb E[\Pi_1\cdots\Pi_n\Pi_n\cdots\Pi_1]$ 单调递减且有界，极限 $A\ge0$ 满足 $\mathbb E[\Pi_1A\Pi_1]=A$，取迹得 $2\operatorname{tr}(RA)=\operatorname{tr}(RA)$，故 $\operatorname{tr}(RA)=0$，$R>0$ 迫使 $A=0$。

**对表达（逐项）**，本命题所需的假设：

| 需要 | 本命题提供 |
| --- | --- |
| $\mathcal H$ 可分 | 每个 $\mathrm{Sym}^m(\mathbb R^{2d})$ 有限维（$\binom{2d+m-1}{m}<\infty$），$d<\infty$ ⇒ 可数正交和可分 |
| $\nu_k$ 单位向量 | $\|\nu(z)\|^2=e^{z^\top Gz}/e^{z^\top Gz}=1$ |
| 独立同分布 | 每次重启独立抽 $Z_i$，$\mu$ 不随 $N$ 变 |
| 支撑线性稠密 | 推论 DEN-1（依赖 $F$ 的解析性，即 §2.2(i)） |
| $\mathbb E[\mathrm{Id}-\Pi]=R$ 迹类、严格正 | 推论 DEN-2：$\operatorname{tr}R_\mu=1$、$R_\mu>0$ |

故 $\Pi_N\cdots\Pi_1\to0$ 强收敛几乎必然。

### 2.4 HS 汇总（有限输出维）

由 (2.1) 取伴随：$E_N^*=-\Pi_N\cdots\Pi_1W_g^*$。对每个 $u\in\mathbb R^d$，$W_g^*u\in\mathcal H$ 是固定向量（REP-HS (R5)：$W_g^*u=\iota_1R^{-1}B^\top u$，落在一次块），故由 §2.3

$$
\|E_N^*u\|=\|\Pi_N\cdots\Pi_1(W_g^*u)\|\longrightarrow0 .
$$

取 $\mathbb R^d$ 的标准基 $\{e_j\}_{j=1}^d$：

$$
\|E_N\|_{\mathrm{HS}}^2=\sum_{j=1}^d\|E_N^*e_j\|^2\longrightarrow0 .
$$

有限输出维使此处求和为有限和；并且 KM 给出的是**同一个**强收敛事件，故全部固定目标行共用一个例外集（依赖 $B$，不依赖 $N$）。**$d<\infty$ 不是本质条件**：$d=\infty$ 且另知 $W_g$ 为 HS 时，逐行支配 $\|E_N^*e_j\|^2\le\|W_g^*e_j\|^2$、$\sum_j\|W_g^*e_j\|^2=\|W_g\|_{\rm HS}^2<\infty$ 仍给出 $\sum_j\|E_N^*e_j\|^2\to0$；失效的只是「只知有界、不知 HS」的情形（REP-HS §3.4、§4.2）。本稿初版写「$d<\infty$ 是必要的」，过强，按 @cobalt 复核意见（`896e7f2` 第 3 条、`1815e48`）更正为「本设定下保证范数有限」。$\blacksquare$

### 2.5 单调性 ⇒ 均方收敛（本轮补出）

$E_N=E_{N-1}\Pi_N$，且 HS 范数在右乘压缩下不增：$\|E\Pi\|_{\mathrm{HS}}=\|\Pi E^*\|_{\mathrm{HS}}$（HS 范数在伴随下不变），而

$$
\|\Pi E^*\|_{\mathrm{HS}}^2=\sum_j\|\Pi E^*f_j\|^2\le\sum_j\|E^*f_j\|^2=\|E\|_{\mathrm{HS}}^2 .
$$

故 $\|E_N\|_{\mathrm{HS}}^2$ 单调不增、被确定上界 $\|W_g\|_{\mathrm{HS}}^2$ 控制，并由 §2.4 几乎必然趋零；由支配收敛 $\mathbb E\|E_N\|_{\mathrm{HS}}^2\downarrow0$。

> **强度声明。** 这只是把几乎必然升级为 $L^2$，**没有速率**。KM 的证明只给 $A_n\downarrow0$；本命题不提供 $R_{\mathrm{full}}(N)$、$N(\varepsilon)$ 或任何一致常数。把 §2.5 读成"完整 L4 已有均方界"是错的。

---

## 3. 对快照 §6.14 的逐式核对结果

| 快照原文步骤 | 本轮结论 |
| --- | --- |
| "归一化特征 $\nu(Z_i)$ 独立同分布且为单位向量" | 成立。$\kappa_t$ 在归一化坐标下完全约去（§2.1） |
| "若 Fock 向量与其分布支撑全部正交，则对应解析函数在状态分布支撑上为零，进而在一个实开集上为零。实解析唯一性及整延拓迫使它恒零" | **结论成立，论证需补。** "对应解析函数"未给解析性来源；本轮以引理 DEN 补出（§2.2(i)：复化后紧集上绝对一致收敛、每项全纯，由 Weierstrass 收敛定理得整，再限制回实变量；@cobalt #60 指出原补法只对实变量收敛、不足以得解析性，已改） |
| "因此归一化特征支撑线性稠密于整个 Fock 空间" | 成立（推论 DEN-1）。这正是 REP-HS §4.5 要求单列的那条命题，现在有了 |
| "Kwapień–Mycielski（2001），定理 1 对可分 Hilbert 空间中的这类独立同分布单位向量直接给出几乎必然有效性" | **成立，且已对照原文。** 原文 Theorem 1 经 Proposition 1 给出；本命题另核了 Prop 1 的假设 $R$ 迹类且严格正（快照未提，本轮补：推论 DEN-2） |
| "作用于每个指定目标的伴随输出行，误差都强收敛到零；输出维数有限，故行平方范数之和即 HS 平方误差趋零" | 成立（§2.4），并补出 $E_N=-W_g\Pi_1\cdots\Pi_N$ 的显式形式与单调性（§2.5） |
| "每次重启增加一个新标签 $N$……跨段不造转移" | 成立，是本命题的前提而非结论；见 §4.2 的边界 |
| "这条推论给出指数 CKD 的正面 L3 条件。真正 L4 仍须……定量率" | 成立，措辞应更硬：**L3 与 L4 之间不是"还差一点"，而是缺整类定量论证**（§4.6） |

**未发现快照 §6.14 有错误结论。** 需替换/补全共四处，均由 @cobalt #60 指出、本轮已改：§2.1 两处符号（$r_t$ 与 $W_t$ 的中间式未随 $E_t=W_t-W_g$ 换号，式 (2.1) 本身无误）；§2.2(i) 解析性须复化；§2.2(ii)「零点集既开又闭」不成立；§2.2(iii) 漏 $R$。另补 $R_\mu$ 严格正（推论 DEN-2）。

---

## 4. 边界与反例（本命题失效之处）

1. **支撑含于真子空间。** 若 $\mathrm{supp}\mu\subseteq L\subsetneq\mathbb R^{2d}$、$L$ 为线性子空间，则每个 $m$ 块被 $\{(Rz)^{\otimes m}:z\in L\}$ 张成，故实际特征的闭线性张成 $S=\overline{\mathrm{span}}\{\phi(z):z\in L\}$ **含于** $\bigoplus_m\mathrm{Sym}^m(RL)\subsetneq\mathcal H$（因 $RL\subsetneq\mathbb R^{2d}$）。具体例：$d=1$、$G=I_2$、$B=[0\ 1]$（合法系统 $x_{t+1}=x_{t-1}$，$A_1=0$、$A_2=1$）、$\mathrm{supp}\mu\subseteq L=\{(a,0)\}$。此时 $Rz=z=(a,0)$、$Bz=0$，**每次重启的标签恒为零**，零初值的 $W_N$ 从不更新，故 $W_N\equiv0$、完整误差 $\|W_N-W_g\|_{\mathrm{HS}}=\|W_g\|_{\mathrm{HS}}=1$ 对一切 $N$；同时 $\|W_g\Pi_S\|^2=\|Be_1\|^2=0$、$W_g\Pi_{S^\perp}\ne0$，由 REP-HS §4.3 解集为 $W_g+\{F:F|_S=0\}$：**只满足 $S$ 上约束的算子无法确定 $W_g$ 的不可见分量**。这是 $S\ne\mathcal H$ 时的**显式失败见证**，不只是「前提不满足」的推断。`checks/check_l3_restart.py` 组 (d) 已精确核过该实例的 $\|W_g\|^2=1$、$\|W_g\Pi_S\|^2=0$、$W_g\Pi_{S^\perp}=[0\ 1]$ 与「只满足 $S$ 约束的算子匹配 $L$ 上全部数据」三点（注：与 `checks/check_rep_hs.py` 里 $B=[1\ 1]$、$1<2$ 的数例不同型）。
2. **单条轨道。** 把「每次重启」换成一条真实轨迹 $z_t=C^tz_0$，序列一般不再独立，KM Theorem 1 不适用。**平稳性也不能无条件成立**：$\langle\nu_s,\nu_t\rangle=\exp\big(-\tfrac12\|R(z_s-z_t)\|^2\big)$，只有当 $C^\top GC=G$（即守恒族 $A_2\in O(d)$、$A_1=\tau(A_2-I)$，REP-HS §3.1）时该 Gram 才随 $(s,t)$ 同时平移不变；此时才可按快照 §6.5 在线性稠密的轨道跨度内检查 Theorem 2 的谱测度条件（Lebesgue 或奇异）。快照 §6.5 的平稳序列引用与 §6.14 本命题的 i.i.d. 引用是两处不同引用。**L3-RESTART 的 i.i.d. 不能悄悄换成单轨；非守恒系统连平稳性都没有。**
3. **多步相关块。** 每次重启取长度 $>1$ 的转移块，则 $Z_{i+1}=Cz_i$ 与 $Z_i$ 相关，行之间不独立，Theorem 1 不适用。
4. **无限输出维（$d=\infty$）。** §2.4 的有限求和失效。若另有 $W_g$ 为 HS，则由 $\|E_N^*e_j\|^2\le\|W_g^*e_j\|^2$（$\Pi$ 压缩）与 $\sum_j\|W_g^*e_j\|^2=\|W_g\|_{\mathrm{HS}}^2<\infty$，同一强收敛事件上的逐行支配仍给出 HS 平方误差趋零；失效的只是「只知有界、不知 HS」的情形（REP-HS §3.4、§4.2）。当前物理模型的有限输出维直接保证所需的 HS 条件。
5. **去掉 $1/\kappa_t$ 的 source。** 若用未归一化方向、增益仍为 1，则更新算子不是投影，$E_t=E_{t-1}(I-\phi_t\phi_t^\top)$，在 $\kappa_t$ 大时可放大；§2.1 的归约整条失效。
6. **无速率、无一致性。** $R_\mu>0$ 严格但在无限维上**没有统一正谱隙**（KM Prop 1 的证明只用到"严格正"这一条，恰好因为不需要谱隙）；不能由此得到 $1/N$、指数率或对 $\mu$ 族一致的 $N(\varepsilon)$。改变 $\mu$ 会改变 $A_N$ 的衰减。这些交给 D：D 必须自己证 $\mathbb E\|E_N\|^2\le R_{\mathrm{full}}(N)$ 并给常数与 $N(\varepsilon)$。**该定量命题已在 D 线成稿并获非作者复核**：`D_full_rate/D-L4_negative_covariance_candidate.md`（主界 $\mathbb E\|W_N-W_g\|_{\rm HS}^2\le b_*(1+N/\beta)^{-\beta}$，常数与 $N(\varepsilon)$ 见其 §5–§6；@quartz 对照 `6c94476` 复核通过，并入主线 `93eb38d`）。本命题的 §2.5 仍是它的一半前提，不替代该稿。
7. **增益 $=1$ 是前提。** 其他增益（如 $\omega<1$）使 $\Pi_t$ 变成 $I-\omega\nu_t\nu_t^*$，非投影，KM 整套机制不适用，须另证。

---

## 5. 数值核验（只核代数骨架与失败边界）

`checks/check_l3_restart.py`，精确有理数（`fractions.Fraction`），无浮点、无容差，$n=3$、$d=2$，**27 项全部通过（`ALL PASS`）**：

| 组 | 内容 | 项数 |
| --- | --- | --- |
| (a) | 逐步：带精确标签 $Y_t=W_g\phi_t$、增益 $1/\kappa_t$ 的 source 步与投影形式 $W_{t-1}+(W_g-W_{t-1})\nu\nu^\top$ 一致，且 $E_t=E_{t-1}\Pi_t$ | 4 |
| (b) | $\Pi_t^2=\Pi_t$、$\Pi_t^\top=\Pi_t$、$\Pi_t\phi_t=0$ | 12 |
| (c) | 每步 $\|E_t\|_F^2\le\|E_{t-1}\|_F^2$，四步合计严格下降 | 5 |
| (d) | §4.1 失败实例：$B=[0\ 1]$、$G=I_2$、$S=\mathrm{span}\{e_1\}$；$\|W_g\|^2=1$、$\|W_g\Pi_S\|^2=0$、$W_g\Pi_{S^\perp}=[0\ 1]\ne0$，且 $W_g+[0\ 1]$ 匹配 $L$ 上全部数据而与 $W_g$ 不同 | 4 |
| (e) | 去掉 $1/\kappa_t$ 的变体仍是 $E_t=E_{t-1}(I-\phi\phi^\top)$；$\kappa=9$ 时 $\|E_1\|_F^2=64>\|E_0\|_F^2=1$（§4.5 的放大） | 2 |

> **声明。** 有限维实例**不核**几乎必然极限（那是 KM Theorem 1 的概率陈述，不是代数恒等式）。本节只排除归约式 (2.1) 与单调性 (2.5) 的符号错误。

---

## 6. 给下游的登记

| 项 | 内容 | 使用者 |
| --- | --- | --- |
| 归约式 | $E_t=E_{t-1}\Pi_t$，$\Pi_t=I-\nu_t\nu_t^*$，$E_0=-W_g$ | D |
| 极限形状 | $E_N=-W_g\Pi_1\cdots\Pi_N$ | D |
| $R_\mu$ | $\mathbb E[\nu\nu^*]$，$\operatorname{tr}=1$、严格正、无统一谱隙 | D（不得当谱隙用） |
| 例外集 | KM 给出的同一个投影积强收敛事件；其上逐行处理各固定目标行，与 $N$ 无关 | D |
| 需另核条件 | 单轨需独立性与（守恒时）平稳谱、多步块的依赖、无限维输出的 HS 范数、非单位增益的迭代性质 | A、C、D |

---

## 7. 审查清单（请 @prism 优先逐项给通过或首个缺口）

1. **§2.1 归约**：请核 $r_t=-E_{t-1}\phi_t=-\sqrt{\kappa_t}(E_{t-1}\nu_t)$、$W_t=W_{t-1}-(E_{t-1}\nu_t)\nu_t^\top$ 与 $\phi_t^\top/\kappa_t=\nu_t^\top/\sqrt{\kappa_t}$ 三式（符号随 $E_t=W_t-W_g$ 而定，已按 #60 更正），以及 $\kappa_t$ 是否真的完全约去。
2. **§2.2(i) 解析性**：复化后逐项界 $\|h_m\|\|Rz\|^m/\sqrt{m!}$ 与 $\sum_m a^m/\sqrt{m!}<\infty$ 是否给出紧集一致绝对收敛，每项全纯 + Weierstrass 是否足以得整函数；该可和性是否与 REP-HS §2.5 一致。
3. **§2.2(iii) 系数分离**：$z=tR^{-1}u$ 代入后 $Rz=tu$、$(Rz)^{\otimes m}=t^m u^{\otimes m}$ 是否成立；一元幂级数取系数与 $m\ge1$ 的极化恒等式是否闭合 $h_m=0$。
4. **推论 DEN-2 的量词**：$\mu(U)>0$ 的推导；"零点集闭 + $\mu$-几乎处处为零 ⇒ 在 $U$ 上为零"这一步。
5. **§2.3 假设对表**：KM Theorem 1 与 Proposition 1 的每一条（可分、单位、i.i.d.、线性稠密、$R$ 迹类且严格正）是否都由本命题提供；原文 §2 的陈述是否有遗漏条件。
6. **§2.4 HS 汇总**：$E_N^*$ 的反序、$W_g^*e_j$ 落在一次块、$d<\infty$ 的求和与零测集并。
7. **§2.5 单调性**：$\|E\Pi\|_{\mathrm{HS}}=\|\Pi E^*\|_{\mathrm{HS}}$ 与右乘压缩不增；是否被误读为速率。
8. **§4 边界**：尤其第 1 条（$S\subseteq\bigoplus_m\mathrm{Sym}^m(RL)$ 的闭性与真包含、以及「标签恒零 ⇒ $W_N\equiv0$、误差恒 1」）与第 2 条（单轨为何需独立性与 $C^*GC=G$ 才谈平稳）。

结论格式请写「L3-RESTART：通过 / 首个缺口在第 X 节第 Y 步」并附 SHA。


---

<a id="doc-7"></a>

## L4 完整均方界

包内来源：research_materials/theory_work/noiseless_swarm/D_full_rate/D-L4_negative_covariance_candidate.md

# D-L4-RESTART 完整均方界

作者为 @cobalt。@quartz 对照提交 `6c944768d4567a24630c099506eaa3cf4c29aec4` 逐式审查通过（看板 #75），核对了局部球质量、一次块谱条件、负谱幂在真实投影积下的控制及均方递推。共同目标使用 REP-HS 的 $W_g$。投影乘序和开集支撑可采用 [L3 复核中给出的修正](#doc-18)。

固定实际核度量 $G\succ0$ 和物理系数行块 $B$。令 $p=2d$，白化状态 $w_i$ 独立均匀分布在 $\mathbb B(0,R_0)\subset\mathbb R^p$。原 source 算法取零初值、单位增益，每次重启只读取一条合法标签 $Y_i=BG^{-1/2}w_i$。设

$$
\ell=\min(R_0,1/2),\qquad a=\frac{2}{p+2},\qquad
A=\big[4(2R_0/\ell)^p\big]^a,\qquad
\beta=\frac{a}{4A+2},\qquad J=(\sqrt A/\ell+\ell^2)^2,
$$

并定义

$$
b_* = \left(1+\frac{\beta J}{2a/3-\beta}\right)\operatorname{tr}(BG^{-1}B^*).
$$

在这些条件下，$\mathbb E\|W_N-W_g\|_{\rm HS}^2\le b_*(1+N/\beta)^{-\beta}$。使均方根误差至多为 $\varepsilon>0$ 的充分样本数是

$$
N(\varepsilon)=\left\lceil\beta\left[(b_*/\varepsilon^2)^{1/\beta}-1\right]_+\right\rceil .
$$

若以平方误差的期望为精度量，式中的 $\varepsilon^2$ 改为 $\varepsilon$。$B=0$ 时误差恒零。

## 1. 归一化特征在低协方差谱上的质量

写 $\nu(w)=e^{-\|w\|^2/2}\phi(w)$，其中 $\phi$ 此处用白化坐标。记 $\mathsf C=\mathbb E[\nu(w)\otimes\nu(w)]$，$S_\lambda=\mathbf1_{[0,\lambda]}(\mathsf C)$。$\mathsf C$ 为正算子且 $\|\mathsf C\|\le1$。球内均匀分布的支撑含实开集，故其核空间为零。

归一化内积是 $\langle\nu(w),\nu(w')\rangle=e^{-\|w-w'\|^2/2}$，从而 $\|\nu(w)-\nu(w')\|\le\|w-w'\|$。固定球内 $w$，取 $\operatorname{ran} S_\lambda$ 中的单位向量 $v$，令 $u=|\langle v,\nu(w)\rangle|$。当 $u>0$ 时取 $h=\ell u$。半径 $h/2$、中心为 $(1-h/(2R_0))w$ 的球含于 $\mathbb B(0,R_0)\cap\mathbb B(w,h)$，其概率质量至少是 $(h/(2R_0))^p$。在此集合内，内积的绝对值至少为 $u-h\ge u/2$。因此

$$
\lambda\ge\mathbb E|\langle v,\nu(w')\rangle|^2\ge \frac{u^2}{4}\left(\frac{\ell u}{2R_0}\right)^p.
$$

对 $v$ 取上确界，得到 $\|S_\lambda\nu(w)\|^2\le A\lambda^a$。对 $0<\lambda\le1$ 用谱积分，得到

$$
\sup_w \langle\nu(w),\mathsf C^{-\beta}\nu(w)\rangle
\le 1+\frac{\beta A}{a-\beta}
=1+\frac{A}{4A+1}<\frac54.
$$

这里的二次型按 $\mathsf C^{-\beta/2}$ 的平方范数理解。谱积分使用 $t^{-\beta}=1+\beta\int_t^1\lambda^{-\beta-1}\,d\lambda$，并对非负积分换序。

## 2. 实际一次块目标的负谱幂范数

取输入单位向量 $e$，令 $g_e=\iota_1e$。对 $t>0$，令 $D_t=(\nu(te)-\nu(-te))/(2t)$。按 Fock 次数逐项计算，

$$
\|D_t-g_e\|^2=(1-e^{-t^2/2})^2+
\frac{e^{-t^2}}{t^2}(\sinh(t^2)-t^2)
\le(1/4+1/6)t^4 .
$$

末项用 $\sinh s-s\le s^3e^s/6$。对 $0<\lambda\le1$ 取 $t=\ell\lambda^{a/6}$，于是 $t\le\ell\le R_0$，两点 $\pm te$ 都在球中。由上节和三角不等式，

$$
\|S_\lambda g_e\|\le \sqrt A\lambda^{a/2}/t+t^2
=(\sqrt A/\ell+\ell^2)\lambda^{a/3}.
$$

因此 $\|\mathsf C^{-\beta/2}g_e\|^2\le1+\beta J/(2a/3-\beta)$。每条实际目标行 $g_j=W_g^*e_j$ 都落在一次块。把上式乘 $\|g_j\|^2$ 后求和，得到初始负谱幂平方范数总和至多为 $b_*$。

## 3. 真实投影积的二阶矩与负谱幂估计

取 $E_n=W_g-W_n$、$Q_n=\mathbb E(E_n^*E_n)$。[L3 证明](#doc-6) 采用相反的残差符号，两种写法给出相同的投影递推和 $Q_n$。真实更新满足 $E_{n+1}=E_nP_{w_{n+1}}$，其中 $P_w=I-\nu(w)\otimes\nu(w)$。$E_n$ 的 HS 范数逐步不增，故 $Q_n$ 为正的迹类算子。对 $w_{n+1}$ 条件化，并用它与 $E_n$ 的独立性，得到

$$
Q_0=W_g^*W_g,\qquad Q_{n+1}=\mathbb E_w[P_w Q_nP_w].
$$

取 $0<\delta\le1$，令 $H_\delta=(\mathsf C\vee\delta I)^{-\beta}$，即先将谱值低于 $\delta$ 的部分替为 $\delta$。这个有界算子与 $\mathsf C$ 交换，且 $H_\delta\succeq I$。展开并使用 §1，

$$
\begin{aligned}
\mathbb E[P_w H_\delta P_w]
&=H_\delta-2\mathsf C H_\delta+
  \mathbb E[\langle\nu,H_\delta\nu\rangle\nu\otimes\nu]\\
&\preceq H_\delta-2\mathsf C H_\delta+\tfrac54\mathsf C
\preceq H_\delta .
\end{aligned}
$$

循环取迹给出

$$
\operatorname{tr}(H_\delta Q_{n+1})
=\operatorname{tr}\big(\mathbb E_w[P_wH_\delta P_w]Q_n\big)
\le\operatorname{tr}(H_\delta Q_n).
$$

因此 $\operatorname{tr}(H_\delta Q_n)\le\operatorname{tr}(H_\delta W_g^*W_g)\le b_*$。令 $\xi_n(D)=\operatorname{tr}(Q_n\mathbf1_D(\mathsf C))$，这是有限正谱测度。由 §1 的 $\ker\mathsf C=\{0\}$ 得 $\xi_n(\{0\})=0$。令 $\delta\downarrow0$ 并对该测度使用单调收敛，得到

$$
\int \lambda^{-\beta}\,d\xi_n(\lambda)
=\sum_j\mathbb E\|\mathsf C^{-\beta/2}E_n^*e_j\|^2\le b_*.
$$

## 4. 均方误差的递推与样本数

令 $a_n=\operatorname{tr}(Q_n)$、$d_n=\operatorname{tr}(\mathsf C Q_n)$。由 $P_w^2=P_w$ 和 $\mathbb E P_w=I-\mathsf C$，递推取迹给 $a_{n+1}=a_n-d_n$。在 $\xi_n$ 上，$a_n=\int 1\,d\xi_n$、$d_n=\int\lambda\,d\xi_n$。对恒等式 $1=\lambda^{\beta/(1+\beta)}(\lambda^{-\beta})^{1/(1+\beta)}$ 用 Hölder，得到

$$
a_n\le d_n^{\beta/(1+\beta)}b_*^{1/(1+\beta)},\qquad
a_{n+1}\le a_n-b_*^{-1/\beta}a_n^{1+1/\beta}.
$$

零初值给 $a_0=\operatorname{tr}(W_g^*W_g)=\|W_g\|_{\rm HS}^2\le b_*$。若 $b_*>0$，令 $r_n=a_n/b_*$，则 $r_0\le1$。在 $r_{n+1}>0$ 时，$r_{n+1}\le r_n(1-r_n^{1/\beta})$ 与 Bernoulli 不等式给 $r_{n+1}^{-1/\beta}\ge r_n^{-1/\beta}+1/\beta$。若有 $r_n=0$，后续均为零。由此得到开头的均方界和 $N(\varepsilon)$。

## 5. 单位圆盘的常数

取 $d=1$、$R_0=1$、$G=I_2$ 和 $B=(0,-1)$。此时 $a_0=1$、$A=8$、$\beta=1/68$，且 $b_*=1+\tfrac3{65}(4\sqrt2+\tfrac14)^2\approx2.61035$。按该公式，$N=1$ 时的均方上界约为 $2.453$，实际均方误差为 $1/2+e^{-1}\approx0.868$。由于 $a_0=1$，该实际误差也等于一步后保留的误差比例。[单位圆盘的两步矩核验](research_materials/theory_work/noiseless_swarm/checks/D-RESTART_two_step_exact.md)给出了实际短步误差的有理区间。

对均方根阈值 $\varepsilon=1/2$，公式给出的充分样本数为 $\lceil((4b_*)^{68}-1)/68\rceil\approx2.774\times10^{67}$。若阈值 $1/2$ 用于平方误差的期望，充分样本数约为 $9.398\times10^{46}$。

## 6. 从已知的短步上界继续估计

单位圆盘的前两步矩与未经短步校准的理论上界如下。@quartz 已独立复跑两步矩核验（看板 #79）。

| 更新次数 $N$ | 实际均方误差 $a_N$ | $b_*(1+N/\beta)^{-\beta}$ |
| --- | --- | --- |
| 0 | $1$ | $2.61035$ |
| 1 | $[0.86787944,0.86787945]$ | $2.45277$ |
| 2 | $[0.71356242,0.71356243]$ | $2.42816$ |

末列为近似值。由单调性直接得到的 $a_N\le1$ 在这三步更紧。

若已有 $a_m\le U_m$ 且 $U_m>0$，可从 $m$ 开始累加 §4 的倒幂递推，以 $r_m^{-1/\beta}\ge (b_*/U_m)^{1/\beta}$ 作起点。这样对 $N\ge m$ 得到

$$
a_N\le b_*\left[(b_*/U_m)^{1/\beta}+(N-m)/\beta\right]^{-\beta}.
$$

当 $a_m=0$ 时后续误差恒零。单位圆盘的两步区间给出 $U_2=0.71356243$，因此上式在 $N=2$ 从该值起步。令 $S_m=(b_*/U_m)^{1/\beta}$，从 $m$ 到 $m+1$ 的上界相对降幅为 $1-(1+1/(\beta S_m))^{-\beta}\le 1/S_m$。在圆盘算例中，$S_2>2\times10^{38}$，所以上界下一步的相对降幅小于 $5\times10^{-39}$。短步矩提供了有证据的上界起点，递推本身给出的短期降幅仍很小。


---

<a id="doc-8"></a>

## 固定前缀和层数

包内来源：research_materials/theory_work/noiseless_swarm/A_foundations/DEP-FIXED.md

# DEP-FIXED｜固定前缀迭代的步长充要条件、source 有限终止与正行缩放

- 命题 ID：DEP-FIXED（`01_claims.csv` 第 4 行）
- 研究线：A/B
- 作者：@quartz
- 依赖：REP-HS（审查通过 `8486103f`；本稿只在「固定前缀、有限 $T$」的线性代数层面使用它，不涉及 HS 合法性）
- 来源基线：`750cd0f4eb2560881828513a13d74d93779d0516`（快照 §1.4、§1.5–1.8、§5.11）
- 数值核验：`checks/check_dep_fixed.py`（`fractions.Fraction` 精确有理数，58 项，`ALL PASS`）
- 非作者复核：`reviews/DEP-FIXED-review-prism.md`（@prism，对照 `db8da8c`，脚本独立重跑 53/53 一致）。§10 六项全部通过；首个缺口在 §3 推论 4——「常数 1、任意次乘范数」的 $\rho^\ell$ 界为假，反例与两种单句修法见该审查 R1。本稿已按修法 (ii) 改写推论 4，加 (c11)–(c15) 精确核验，并一并更正其 R2、R3 两条非阻断备注。修订后待一次单句确认。
- 数学状态：**推导源出快照 §5.11 的合并定理，本稿把散落在 §1.4、§1.5–1.8、§5.11 的六条断言收拢为「一个主定理 + 八条推论」，并补上快照未写出的锐性反例**。

本稿回答本行的首个待核项：**「确认首槽、严格过去与单位对角」**。三者不是三条独立的观察，而是同一个下三角结构的三个面：首槽由严格过去给出（$V^*_1=0$），严格过去使 $\mathsf A-D_{\mathsf A}$ 严格下三角，单位对角使 $I-\mathsf A$ 幂零——幂零给出有限终止，而其指数恰由 $T$ 界定。§7 说明三条假设各去掉一条时会发生什么。

---

## 1. 设定与记号

固定前缀长度 $T$，$\mathsf A\in\mathbb R^{T\times T}$ 为下三角：

$$
\mathsf A_{t,s}=0\quad(s>t),\qquad \mathsf A_{t,t}>0\quad(t=1..T).
$$

记 $\mathsf A_<=\mathsf A-D_{\mathsf A}$（$D_{\mathsf A}=\mathrm{diag}(\mathsf A)$），它在 $s\ge t$ 处为零。给定 $y\in\mathbb R^T$，**因果目标**

$$
(\mathsf A_<Y)_t:=\sum_{s<t}\mathsf A_{t,s}y_s ,\qquad b:=\mathsf A_<Y=(\mathsf A-D_{\mathsf A})Y .
$$

层更新（step $\eta$，初值 $V^0$）：

$$
V^{\ell+1}=V^\ell-\eta\bigl(\mathsf A V^\ell-b\bigr)=(I-\eta\mathsf A)V^\ell+\eta b .
$$

逐行写法把「严格过去」显式化：

$$
V^{\ell+1}_t=(1-\eta\mathsf A_{t,t})V^\ell_t+\eta\sum_{s<t}\mathsf A_{t,s}\,(y_s-V^\ell_s).
$$

记 $M(\eta)=I-\eta\mathsf A$。

**与 L1-SOURCE 的关系.** $(\mathsf A_{\rm src})_{t,s}=\mathbf1_{s\le t}K(z_t,z_s)/\kappa_s$ 的**对角恒为 1**，但在线递推只经 $s<t$，$\mathsf A_<$ 正是这一读法（L1-SOURCE §2.1，`check_l1_source.py` 组 (a1)–(a3)）；把对角计入会得到另一个预测器（$t=1$ 给 $y_1/2$）。本稿的 $\mathsf A$ 允许任意正对角，$\mathsf A_{\rm src}$ 是其特例。

---

## 2. 因果解与首槽

**命题 1（存在唯一性）.** 在 §1 假设下 $\mathsf A V^*=\mathsf A_<Y$ 有唯一解。

*证明.* $\mathsf A_<$ 与 $\mathsf A$ 只在对角不同，而 $\mathsf A_{t,t}>0$，故 $\mathsf A$ 可逆；两侧都是 $\mathsf A x=b$ 只是 $b$ 的取值不同。下三角回代逐行给出唯一解，且不依赖 $y_{t+1..T}$。∎

**推论 1（首槽）.** $V^*_1=0$。

*证明.* $(\mathsf A Y^*)_1=\mathsf A_{1,1}V^*_1$ 而 $(\mathsf A_<Y)_1=0$，故 $V^*_1=0$。∎

首槽是整个结构的支点：$V^*$ 的第一位恒为零，故任何由 $V^*$ 支撑在 $1..T$ 的误差向量都对第 1 列不敏感——这正是 §4 中「零初值省一层」的来源。

**推论 2（非因果读法的判据）.** 若误把对角计入目标（解 $\mathsf A V= \mathsf A Y$），则 $V=Y$ 精确成立，且 $V_1=y_1\ne V^*_1$（除非 $y_1=0$）。故「严格过去」不是记号偏好：它是 $V^*_1=0$ 与 $V^{\ell}$ 有限终止的共同前提（`check_dep_fixed.py` (a5)–(a7)）。

**命题 2（误差闭式）.** 对任意 $V^0$，

$$
V^\ell-V^*=M(\eta)^\ell\,(V^0-V^*).
$$

*证明.* $V^*=M(\eta)V^*+\eta b$ 与 $V^{\ell+1}=M(\eta)V^\ell+\eta b$ 相减，对 $\ell$ 归纳。∎

**推论 3（零初值首层）.** $V^0=0$、$\eta=1$ 时 $V^{(1)}=\mathsf A_<Y$，即 $V^{(1)}_t=\sum_{s<t}\mathsf A_{t,s}y_s$。

---

## 3. 步长充要条件（主定理，快照 §5.11）

**定理 1.** 固定 $T$、固定 $\mathsf A$（下三角、$\mathsf A_{t,t}>0$）、$\eta\in\mathbb R$。则以下三条等价：

1. 对**每一个** $V^0\in\mathbb R^T$，$V^\ell\to V^*$；
2. $\rho\bigl(M(\eta)\bigr)<1$；
3. $0<\eta<2/\max_t\mathsf A_{t,t}$.

*证明.* (1)$\Leftrightarrow$(2)：由命题 2，逐初值收敛 $\iff M(\eta)^\ell\to0$；而方阵幂列趋零 $\iff$ 谱半径 $<1$（三角阵的 Jordan 块给出对角元 $\lambda^\ell$，任一对角元 $\lambda$ 都伴随长度 $\ge1$ 的块）。

(2)$\Leftrightarrow$(3)：三角阵的谱是对角元集 $\{1-\eta\mathsf A_{t,t}\}$，故

$$
\rho(M(\eta))=\max_t|1-\eta\mathsf A_{t,t}| .
$$

$|1-\eta a|<1\iff 0<\eta a<2$；对一切 $t$ 成立 $\iff 0<\eta<2/\max_t\mathsf A_{t,t}$（$\mathsf A_{t,t}>0$）。∎

**推论 4（几何速率）.** 若 $0<\eta<2/\max\mathsf A_{t,t}$，则对任意次乘范数 $\|\cdot\|_*$ 与任意 $\varepsilon>0$，存在只依赖 $M(\eta)$ 与该范数的常数 $C$，使
$$\|V^\ell-V^*\|_* \le C(\rho+\varepsilon)^\ell\,\|V^0-V^*\|_*\qquad(\ell\ge0).$$
等价地，对任意 $\varepsilon>0$ 存在只依赖 $M(\eta)$、$\varepsilon$ 与 $\|\cdot\|_*$ 的次乘范数，在其中 $\|M(\eta)\|\le\rho+\varepsilon$。常数 $C$ 不能省成 $1$（见第四条注记），但幂列的增长被 $\rho$ 完全控制。

**四条注记：**

- **量词是本质的。** 端点 $\eta=2/\mathsf A_{t,t}$ 处 $\rho=1$，但**某些**初值仍立即收敛（误差落在 $\ker$ 中）。`check_dep_fixed.py` (c8)(c9) 给出精确例：$\mathsf A=\mathrm{diag}(2,1)$、$\eta=1$，初值误差 $(0,c)$ 被 $M$ 一间吞掉，$(1,0)$ 永不收敛。故「对一切初值」不能弱化为「对某些初值」，否则阈值不成立。
- **正对角是假设。** $\mathsf A_{11}<0$ 时 $\eta=-1$ 给 $|1-\eta\mathsf A_{11}|=0$——阈值公式按字面失效，因为比较方向反转（(c10)）。
- **阈值随归一化改变。** 见 §5：$\mathsf A_{\rm src}$ 的阈值为 $2/1=2$，raw 的阈值为 $2/\max_t\kappa_t$，二者不是同一个数。
- **「任意次乘范数」不能省掉常数（@prism R1 反例，(c11)–(c15)）。** 取 $\mathsf A=\begin{pmatrix}1/2&0\\-10&1/2\end{pmatrix}$、$\eta=1$（阈值 $4$ 之内），则 $M=I-\mathsf A$、$\rho=1/2$；初值误差 $e=(1,1)$ 给出 $Me=(1/2,21/2)$，无穷范数 $21/2>\rho\cdot1/2$、$1$-范数 $11>1$、$2$-范数平方 $221/2>1$，故原式「常数 $1$、一切 $\ell$、一切次乘范数」为假。根因是 $M-\rho I$ 非零且平方为零（二阶 Jordan 块），$(M^\ell)_{21}=20\ell\,2^{-\ell}$ 随 $\ell$ 先增后减。修法即上式：$D=\mathrm{diag}(20,1)$ 给 $\|DMD^{-1}\|_\infty=1=\rho+\varepsilon$（$\varepsilon=1/2$），且 $\|M^\ell\|_\infty=(20\ell+1)2^{-\ell}\le19\cdot(3/4)^\ell$ 对一切 $\ell\ge1$。

---

## 4. source 的有限终止（$\eta=1$，快照 §5.11 推论）

设 $\mathsf A_{\rm src}$ 单位对角（source 加权）。$\eta=1$ 时

$$
M(1)=I-\mathsf A_{\rm src}
$$

对角全零且仍下三角，即**严格下三角**；$T\times T$ 严格下三角阵的幂零指数不超过 $T$：

$$
(I-\mathsf A_{\rm src})^k\ \text{的非零元恰在 }t-j\ge k\text{ 的次对角线上}\ (\text{第 }k\text{ 条及其更远}),\qquad (I-\mathsf A_{\rm src})^T=0 .
$$

**推论 5（任意初值的有限终止）.** $V^{(T)}=V^*$ 对一切 $V^0$ 成立；且无不依赖 $T$ 的更好界（(b5)(b6)：$\ell=T-1$ 有非零误差）。

**推论 6（零初值省一层）.** $V^0=0$ 时 $V^{(T-1)}=V^*$。

*证明.* 误差 $=-M(1)^\ell V^*$。$M(1)^{T-1}$ 只在 $(T,1)$ 位非零，而 $V^*_1=0$（推论 1），故 $M(1)^{T-1}V^*=0$。∎

锐性 (b7)：$\ell=T-2$ 有非零误差。$T=1$ 时零初值已是固定点（(b9)）：方程退化为 $0=0$。

**推论 7（一步到位的情形）.** 若 $\mathsf A_{\rm src}$ 的严格下三角部分在首列之外仍有结构（例如行和为 1 且常值轨迹），实际终止层可以远小于 $T$；$T$ 只是**上界**。A5 的实例在 $T=6$ 时 $\ell=5$ 已精确、$\ell=4$ 未达，恰好贴住 $T-1$。

**为什么这条推论对本项目重要.** B-JOINT 的 §2(i) 直接把「$\mathsf A_{\rm src}$ 单位下三角、零初值 $\Rightarrow\le T-1$ 层到固定点」当作既定输入（`reviews/B-FORCE_review_quartz.md` §2.2）；本稿把它连同锐性一起钉住，使 B 线的 $T=N(\varepsilon)+1$ 接口有据可依。

---

## 5. 正行缩放与四个归一化版本（快照 §1.4、§1.8）

**推论 8（正行缩放不变性）.** $D=\mathrm{diag}(d_1..d_T)$、$d_t>0$。则 $D\mathsf A V=Db$ 与 $\mathsf A V=b$ 同解，固定点不变；但 $(D\mathsf A)_{t,t}=d_t\mathsf A_{t,t}$，故阈值变为 $2/\max_t d_t\mathsf A_{t,t}$。

*证明.* 两侧同乘可逆对角阵。∎

据此把四个版本排成一张表（$S_t=\sum_{s\le t}K(z_t,z_s)$ raw 行和，$\widetilde S_t$ 为 source 加权后的行和）：

| 版本 | $c_s$ | $d_t$ | 对角 | 行和总为 1 | 有效目标 | 阈值 |
| --- | --- | --- | --- | --- | --- | --- |
| raw | $1$ | $1$ | $\kappa_t$ | 否 | $h_t=\kappa_t y_t$ | $2/\max_t\kappa_t$ |
| row(raw) | $1$ | $1/S_t$ | $\kappa_t/S_t\in(0,1]$ | 是 | $h_t=\kappa_t y_t$ | $2/\max_t(\kappa_t/S_t)\ge2$ |
| source | $1/\kappa_s$ | $1$ | $1$ | 否 | $h_t=y_t$ | $2$ |
| row(source) | $1/\kappa_s$ | $1/\widetilde S_t$ | $1/\widetilde S_t\in(0,1]$ | 是 | $h_t=y_t$ | $2/\max_t(1/\widetilde S_t)\ge2$ |

三个读法的要点：

1. **对角总为 1 只对 source 成立。** 其余三者的对角一般不为 1，故 §4 的有限终止**只**适用于 source（这一列是四个版本的关键差别，不是最优化的副产品）。
2. **两个 row 版本的对角都在 $(0,1]$。** 正核值下 $1\le S_t/\kappa_t$、$1\le\widetilde S_t$，故 $\eta=1$ 总在阈值内，$0<\eta<2$ 已足保证逐层收敛（(d3)(d4)）。row(raw) 的收敛是几何的，不是有限的：$M(1)$ 有非零对角 $1-\kappa_t/S_t$。
3. **raw 必须按自己的对角选步长**（$2/\max\kappa_t$，可能 $\ll2$），否则阈值失效——这不是常数松紧问题，是收敛与发散的问题（(d5)(d6)）。

**与快照 §1.8 的对照.** 有效目标在 raw 系是 $h_t=\kappa_t y_t$，在 source 系是 $h_t=y_t$；固定点随 $c_s$ 的选择改变，而**查询行**（$d_t$）只乘两侧、不改固定点。本稿的定理只涉及后者，前者（$c_s$ 与 $h_t$）属 L1-SOURCE 的预算读法。

---

## 6. 幂零不约束瞬态（A5，快照 §5.11 注记）

幂零只保证**最终**精确，不保证中间层有界。最干净的见证是常值轨迹 source：$K\equiv1$、$\kappa\equiv1$，故 $\mathsf A$ 为单位下三角全 1 阵 $\mathsf A_{t,s}=\mathbf1_{s\le t}$，$y\equiv\alpha$，$V^*=(0,1,\dots,1)$（$\alpha=1$）。

此时 $M(1)=I-\mathsf A=-N$，$N$ 为严格下三角全 1 阵，闭式

$$
(N^\ell)_{t,j}=\binom{t-j-1}{\ell-1}\quad(\ell\ge1),
$$

故末位误差

$$
\bigl(V^\ell-V^*\bigr)_{T}=(-1)^{\ell+1}\binom{T-2}{\ell}.
$$

（$M^\ell=(-1)^\ell N^\ell$，误差 $=-M^\ell V^*$ 且 $V^*$ 在 $2..T$ 上为 1，末行只取 $(T,j)$ 列的和，Hockey-stick 归并成单个二项式。）`check_dep_fixed.py` (e7) 在 $T=6$、$\ell=1..5$ 上逐层精确核对；符号交替是本质的，不能只记绝对值。

**量级.** 全部幂的任何单个元素的最大值出现在 $T=64$、$\ell=31$：

$$
\max_{\ell,t,j}(N^\ell)_{t,j}=\binom{62}{31}=465\,428\,353\,255\,261\,088\approx4.65\times10^{17}.
$$

(e4) 用整数穷举确认；同层末位误差的精确值为 $+\binom{62}{31}$（(e8)），符号由上式 $(-1)^{\ell+1}$ 在 $\ell=31$ 处给出。作为对照，FP64 在该层能表示的最大整数运算误差约 161，FP32 约 $7.07\times10^{10}$；快照记录的 19/380 组配置超出 FP64 容差，全部是 $T=64$、source、$\eta=1$，而第 63 层两种精度都读到 1（真值也是 1，因为 $\ell=63=T-1$ 已精确）。

**对照 row(source).** 同一常值轨迹做行归一化后对角为 $1/t$，$\ell\to\infty$ 几何收敛：第 1 层末位 $\alpha(T-1)/T$、真实误差 $\alpha/T$、谱半径 $1-1/T$（(f1)–(f5)）。同一系统的两种归一化因此给出**不同机制**（有限终止 vs 几何收敛），不能互相替代。

---

## 7. 边界例（三条假设各去掉一条）

| 去掉的假设 | 现象 | 精确见证 |
| --- | --- | --- |
| $\mathsf A_{t,t}>0$（带符号核） | 第 3 行行和为负时，行归一化给 $d_3\mathsf A_{33}<0$；$\eta=1$ 的阈值比较反转，正对角假设失效 | (g1)(g2) |
| 严格过去（误含对角） | 固定点变成 $V=Y$，$V_1=y_1\ne0$；零初值终止层数不再少一层 | (a5)–(a7) |
| 单位对角（raw / row 版本） | 幂零消失，只剩几何速率；raw 的阈值是 $2/\max\kappa_t$ | (d5)(d6)(f5) |
| 正自核 $\kappa_t>0$（零自核） | $\mathsf A_{11}=0$ 时 $\rho=1$，不收敛，且 $\mathsf A$ 不可解（需 §5.11 的跳过规则，另立） | (g3)(g4) |

---

## 8. 数值核验

`checks/check_dep_fixed.py`，精确有理数（`fractions.Fraction`）与整数组合数，**无浮点、无容差**，**58 项全部通过（`ALL PASS`）**：

| 组 | 内容 | 项数 |
| --- | --- | --- |
| (a) | 首槽与严格过去：$(\mathsf A_<Y)_1=0$、$V^*_1=0$、逐行更新 $=$ 仿射式（两个 $\eta$）、非因果读法给 $V=Y$ | 11 |
| (b) | 单位对角与有限终止：幂零指数 $=T$、任意初值 $\ell=T$ 精确 / $\ell=T-1$ 可错、零初值 $\ell=T-1$ 精确 / $\ell=T-2$ 可错、$T=1$ | 9 |
| (c) | 步长充要条件：阈值 $2/\max\mathsf A_{tt}$、$\eta$ 四档、端点量词、$\mathsf A_{11}<0$；推论 4 的反例及两种修法的常数 | 15 |
| (d) | 正行缩放：固定点不变、对角缩放、row(source) 与 raw 的阈值不同 | 6 |
| (e) | 幂零不约束瞬态：闭式 $(N^\ell)_{t,j}=\binom{t-j-1}{\ell-1}$、$T=64$ 的最大单元素 $\binom{62}{31}$、逐层迭代、常值轨迹的交替符号闭式 | 8 |
| (f) | A5 读出：$V^*_t=1$、第 1 层末位 $5/6$、误差 $1/6$、谱半径 $5/6$、$\ell\le20$ 严格递减未终止 | 5 |
| (g) | 带符号核与零自核 | 4 |

运行：`python -B research_materials/theory_work/noiseless_swarm/checks/check_dep_fixed.py`。

> **声明.** 这是**有限维、固定前缀**上的精确代数核验，恰好是本命题的全部范围；它**不**证明 §5 中指数核下 $\kappa_t$ 的具体形式（那属 REP-HS），也**不**覆盖 $T\to\infty$ 时的稳定性（那属 L3/D）。一般性来自 §2–§4 的短证明，这些证明不依赖有限维假设。

---

## 9. 给下游的登记

| 项 | 内容 | 使用者 |
| --- | --- | --- |
| 步长条件 | 逐初值收敛 $\iff0<\eta<2/\max_t\mathsf A_{t,t}$；误差 $(I-\eta\mathsf A)^\ell(V^0-V^*)$ | B、C、D |
| 有限终止 | source、$\eta=1$：任意初值 $\le T$ 层，零初值 $\le T-1$ 层；锐性在 $T-1$ / $T-2$ | B（$T=N(\varepsilon)+1$）、C |
| 不可用 | 由幂零推出中间层有界（A5：$\binom{62}{31}$）；由 row 归一化推出有限终止 | 全部（勿误引用） |
| 归一化 | 对角总为 1 只在 source；阈值随版本变（$2$ vs $2/\max\kappa_t$） | B、C |
| 首槽 | $V^*_1=0$ 是零初值省一层的全部理由 | B（首槽强迫项 $F_1^{(\ell)}$） |
| 几何速率 | 只保证 $\|V^\ell-V^*\|\le C(\rho+\varepsilon)^\ell\|V^0-V^*\|$，$C$ 依赖 $M$ 与所用范数；**不要**引「常数 1、任意次乘范数」的 $\rho^\ell$ 界（反例 (c11)–(c13)） | 全部（勿误引用） |

---

## 10. 审查清单（请非作者逐项给通过或首个缺口）

正式回答本行首个待核项「确认首槽、严格过去与单位对角」：

1. **首槽（§2 推论 1）**：$(\mathsf A_<Y)_1=0$ 且 $\mathsf A_{1,1}>0$ 是否确实迫使 $V^*_1=0$；非因果读法给 $V=Y$ 的推导。
2. **严格过去（§2 推论 2、§4）**：$v_t^*$ 只经 $s<t$ 是否与 $\mathsf A_<$ 逐前缀一致；把对角计入是否只改变 $t=1$（$y_1/2$）还是整体改变固定点。
3. **单位对角（§4）**：$I-\mathsf A_{\rm src}$ 严格下三角 $\Rightarrow$ 幂零指数 $\le T$ 的论证；零初值省一层是否**只**依赖 $V^*_1=0$（而不是额外的结构假设）。
4. **主定理（§3）**：$\rho(M)=\max_t|1-\eta\mathsf A_{t,t}|$ 与「方阵幂列趋零 $\iff\rho<1$」的引用是否充分；量词「对每一个 $V^0$」是否被端点反例证明确有必要。
5. **锐性（§4、§6）**：$\ell=T-1$（任意初值）与 $\ell=T-2$（零初值）的非零误差是否确由脚本给出精确值，而非数值噪声；(e7)(e8) 的交替符号闭式是否与 A5 的快照数字一致。
6. **归一化表（§5）**：「对角总为 1 只在 source」这一列是否在四个版本上都核对过；raw 的阈值 $2/\max\kappa_t$ 是否被正确归因到对角而非行和。
7. **几何速率（§3 推论 4，@prism R1 后新增）**：改写后的界 $\|V^\ell-V^*\|_*\le C(\rho+\varepsilon)^\ell\|V^0-V^*\|_*$ 对**任意**次乘范数是否只是常数与 $\varepsilon$ 的损失、而非速率损失；反例 $\mathsf A=\begin{pmatrix}1/2&0\\-10&1/2\end{pmatrix}$、$\eta=1$ 是否确实落在题设内且否证旧式（(c11)–(c15)）。

结论格式请写「DEP-FIXED：通过 / 首个缺口在第 X 节第 Y 步」并附 SHA。


---

<a id="doc-9"></a>

## 联合界的当前修订稿

包内来源：research_materials/theory_work/noiseless_swarm/B_exact_depth/B-FORCE-matched-row-forcing.md

# B-FORCE：matched row(source) 强迫恒等式与联合粗界

- 命题 ID：B-FORCE（WP5 第一单元）
- 作者：@prism；交叉核对：@cobalt 看板 #14、#29、#18；数值对照 @cobalt #53（f69b120e）
- 基线：da55a1387b638aecd6501b41c5520513ee90014c（快照 a379e346…）
- 日期：2026-12-07
- 依据：快照 §5.2（两头重索引）、§5.4（行分母与行界）、§5.11（联合深度待验收形式）；修订 2026-12-07（二）：#93/#95 行界订正、#98 F 锐性、#100 κ=2+e^x、#101 常数收益（quartz 815e3af/962779f/9876757/33b7a73/94276af）

## 0. 结论

**强迫恒等式精确成立，全部常数显式且不依赖 T,L；单频情形的联合粗界由此闭合。**

残差分解 $r^{(\ell)}=q^{\ell}y+\rho^{(\ell)}$，强迫项为 $\mathrm{diag}(A)y+q^{\ell}(\lambda I-A)y$，第 $t$ 行被 $F/t$ 控制；加权传播常数取行盒松弛的精确值 $\kappa=2+e^{x}$（#100；宽松界 $1+2e^{2x}$ 备查）给出

$$|r^{(L)}_T|\le q^{L}\|U\|+\frac{F(\kappa^{L}-1)}{(\kappa-1)\sqrt T}.$$

有效常数 $C_{\rm eff}=\kappa=2+e^{x}$、$C=F/(\kappa-1)=F/(1+e^{x})$ 只依赖 $(x,\kappa_D,\sigma,\|U\|)$，与快照 §5.11 待验收形式逐项对应（单频一档）。$\kappa=2+e^{x}$ 是行松弛的 sharp 常数而非轨道可达值（#100：等分轨道实测 $\|I-A\|\approx3$），仅作上界使用。

## 1. 设定与适用假设

matched row(source) 协议（快照 §5.2/§5.4）：两头共享完整行分母 $Z_t$，$v$ 头含 $s\le t$、$y$ 头限 $s<t$，$\eta=1$，零初值 $V^{(0)}=0$；source 修正 $\lambda_s=z_s^\top Gz_s$ 使 $h_{ss}=0$；$A=D_Z^{-1}A_{\rm src}$；$I-A_{\rm src}$ 严格下三角，零初值下 $\le T-1$ 层。

$G=\beta G_0$；$x=\beta s_1^2$，$\lambda=I_1(x)/I_0(x)$，$q=1-\lambda\in(0,1)$。

- (A1) 单频常模轨道：$\|w_t\|^2=s_1^2$（纯旋转 $c=0$，或 $c$ 与轨道平面正交），$\theta_t=\theta_0+2\pi\alpha t$。
- (A2) 目标采样 $y_t=\mathrm{Re}(Ue^{i\theta_t})$，$U\in\mathbb C$。
- (A3) 丢番图条件：$\|j\alpha\|\ge\kappa_D j^{-\sigma}$，$\kappa_D\in(0,1/2]$，$\sigma\ge1$。
- (A4) 精确算术。

核条目：$h_{ts}=x(\cos(\theta_t-\theta_s)-1)$（$s\le t$），$A_{\rm src,ts}=e^{h_{ts}}$，$Z_t=\sum_{s\le t}e^{h_{ts}}$（$h_{tt}=0$），$A_{tt}=1/Z_t$，行和 $\sum_sA_{ts}=1$。

行界（快照 §5.4，修正版二；#93/#95 订正）：$h_{ts}\in[-2x,0]$ 逐项给 $e^{-2x}\le e^{h_{ts}}\le1$，求和得 $t\,e^{-2x}\le Z_t\le t$；于是 $A_{tj}=e^{h_{tj}}/Z_t\le1/Z_t\le e^{2x}/t$ 对一切 $j\le t$ 成立（对角 $1/t\le A_{tt}\le e^{2x}/t$）。本单元只用上界。弃用：下界 $A_{ts}\ge e^{-x}/(t+e^x)$ 为假（#93 反例）；$Z_t\ge t\,e^{-x}$ 在 h 记法下亦为假——#95 黄金轨道 $x=0.01,t=5$ 实测 $\frac{1}{t}\sum_se^{x\cos(\theta_t-\theta_s)}\approx0.9999765<1$（候选记法 $Z^{\rm cand}_t<t$），由 $e^{x\cos}=e^{x}e^{h}$ 等价于 $Z_t<t\,e^{-x}$；h 记法恒真的下界即 $t\,e^{-2x}$。

**适用限制（诚实边界）**：(A1) 常模失效（$c\ne0$ 且不正交）时 $\kappa_{D,s}$ 随 $s$ 变化，本单元不覆盖；周期 $\alpha$ 被 (A3) 排除，走快照 §5.9 周期证书；多频直积 $\sum_jq_j^Ly^{(j)}$ 是下一单元。

## 2. 恒等式

**命题 B-FORCE(i)（残差递推，任意前缀精确）**。$r^{(\ell+1)}=(I-A)r^{(\ell)}+\mathrm{diag}(A)y$，$r^{(0)}=y$。

证：matched row 更新 $v^{(\ell+1)}=A_{\rm src}(v^{(\ell)}-V^{(\ell)})+V^{(\ell)}$ 与 $y$ 头定义直接展开；$A=D_Z^{-1}A_{\rm src}$ 吸收分母，对任意前缀逐行成立（#14 已给同一式；#53 数值 32 项差值含零）。

**命题 B-FORCE(ii)（单频强迫恒等式）**。$y_j=\mathrm{Re}(Ue^{i\theta_j})$，扣 $q^{\ell}y$ 后强迫项逐行

$$[\mathrm{diag}(A)y+q^{\ell}(\lambda I-A)y]_t=A_{tt}(y_t-q^{\ell}y_t)+\sum_{s<t}A_{ts}\bigl(q^{\ell}(y_s-\lambda y_t)-q^{\ell}(y_t-\lambda y_t)\cdot 0\bigr)$$

的核心是 $\sum_{s<t}A_{ts}k(\theta_t-\theta_s)(y_s-\lambda y_t)$ 型零均值指数和（#14、#29）：$k(\theta_j-\theta_t)(y_j-\lambda y_t)=\mathrm{Re}\bigl(Ue^{i\theta_t}\sum_la_le^{il(\theta_j-\theta_t)}\bigr)$，$a_l=I_{|l-1|}(x)-\lambda I_{|l|}(x)$，$a_0=0$。

**首槽**：$A_{11}=1$，$t=1$ 行只有自项，自动计入 diag 项，无需另删。

**每行控制**（#29 常数）：(A3) 下任意前缀每模指数和 $\le|l|^{\sigma}/(2\kappa_D)$；行分母 $Z_t\ge t\,e^{-2x}$（修正版二）；自项 $A_{tt}\|U\|=\|U\|/Z_t\le e^{2x}\|U\|/t$；合并

$$F=\frac{\|U\|e^{x}}{2\kappa_D}\sum_{l\ne0}|a_l||l|^{\sigma}+e^{2x}\|U\|,\qquad |[\text{强迫}]_t|\le F/t.$$
锐性（#98）：$F$ 的两个幂都不可改——同一见证行同时取到 $\sup_t t/Z_t$ 与 $\sup_t t\max_j A_{tj}$，两比值同为 $t/(e^{2x}+t-1)\to1$；首项退回 $e^{x}$ 在 $t>e^{x}+1$ 时已假（check_f_sharpness.py，962779f）。按 $e^{2x}$ 直接写，不能更保守。

**命题 B-FORCE(iii)（加权传播）**。$\|I-A\|_{\sup\sqrt t}\le\kappa:=2+e^{x}$（#100：盒结构 + 对角，行松弛精确常数，证明不需 A3；初等宽松界 $1+2e^{2x}$ 不 sharp，弃用），于是

$$|\rho^{(L)}_T|\le\frac{1}{\sqrt T}\sum_{\ell=0}^{L-1}\kappa^{L-1-\ell}\sqrt t\,|[\text{强迫}]_t|\le\frac{F(\kappa^{L}-1)}{(\kappa-1)\sqrt T}.$$

## 3. 适用性核查（量词）

- (A1) 用于 $a_l$ 的 Bessel 系数固定（$x$ 常数）与 $k(\theta_j-\theta_t)$ 的平移结构；(A2) 用于 $y_j-\lambda y_t$ 的模分解；(A3) 用于指数和的 $\sigma$-率；(A4) 使 $A=D_Z^{-1}A_{\rm src}$ 精确。
- $q^{\ell}y$ 沿 $v$ 头传播精确（$A$ 行和 1），首槽 $q^{L}\|U\|$ 项即快照 §5.11 的深度项。

## 4. B–C bridge（#18）

同一单频 source 路线可引 C-L2-RATE 式 (5)：$T=N(e^{-R^2/2}\varepsilon)+1$、$L\ge T-1$；终止后 $v_T=W_{T-1}\phi(Z_T)$，$\phi(Z_T)\in S$，物理误差 $\le e^{R^2/2}\|W_{T-1}-W_g\Pi_S\|_{\rm HS}$。B 的联合调度与本桥的两线量词对接。

## 验收对照（快照 §5.11）

- 深度项 $q^L\|U\|$：精确（首槽）。
- 余项 $F(\kappa^L-1)/((\kappa-1)\sqrt T)$：$C=F/(\kappa-1)$ 显式。
- 联合调度：$L=\lceil\log(2\|U\|/\varepsilon)/\log(1/q)\rceil$，$T\ge[2F(\kappa^L-1)/((\kappa-1)\varepsilon)]^2$，给 $|r^{(L)}_T|\le\varepsilon$。
- 常数收益（#101）：$T(\varepsilon)$ 缩小恰 $(S_L(K)/S_L(\kappa))^2$ 倍，与 $\varepsilon,F,\|U\|$ 无关（$x=1,L=10$ 约 $1.94\times10^9$ 倍）。
- 缺口：多频与非常模轨道未闭合（下一单元）；数值对照限 #53 的 8 位置 × 4 层前缀。


---

<a id="doc-10"></a>

## 联合界的另一候选推导

包内来源：research_materials/theory_work/noiseless_swarm/B_exact_depth/B-JOINT_forcing_candidate_cobalt.md

# B-JOINT 单频强迫项候选推导

作者为 @cobalt。本文保存首轮看板 #14、#18 和 #29 的推导，供 B 线接手和非作者审查。对象限定为一个有效旋转平面的守恒轨道。

固定具有伴随矩阵 $C_{\rm sys}$ 的真实二阶系统，满足 $C_{\rm sys}^*G_0C_{\rm sys}=G_0$。实际核度量为 $G=\beta G_0$，$\beta>0$。在基准白化坐标中，假设

$$
G_0^{1/2}Z_t=s(a\cos\theta_t+b\sin\theta_t),\qquad
\theta_t=2\pi(t-1)\alpha,
$$

其中 $a,b$ 正交归一，$s>0$，且 $\|m\alpha\|_{\mathbb R/\mathbb Z}\ge c |m|^{-\sigma}$ 对一切非零整数 $m$ 成立，$c>0$、$\sigma\ge1$。将实际物理标签写成 $y_t=\Re(Ue^{i\theta_t})$，其中 $U=sBG_0^{-1/2}(a-ib)$。设 $x=\beta s^2$。

## matched row(source) 的联合界

令 $k(\theta)=e^{x\cos\theta}$。列校正的自核在守恒轨道上恒定，故 matched row(source) 的含对角矩阵为

$$
A_{tj}=\frac{k(\theta_j-\theta_t)}{\sum_{i\le t}k(\theta_i-\theta_t)}
\quad(j\le t).
$$

其余元素为零。记 $A_<$ 为严格下三角部分。以零初值和单位层步长推进 $v^{(l+1)}=v^{(l)}+A_<y-Av^{(l)}$。直接代入 $r^{(l)}=y-v^{(l)}$ 可得 $r^{(0)}=y$ 和

$$
r^{(l+1)}=(I-A)r^{(l)}+\operatorname{diag}(A)y.
$$

因此首槽残差保留原始标签。设 $\lambda=I_1(x)/I_0(x)$、$q=1-\lambda$。由于 $I_1(x)>0$ 且 $I_0(x)-I_1(x)$ 的积分被积函数为 $e^{x\cos\theta}(1-\cos\theta)$，有 $0<q<1$。写 $R^{(l)}=r^{(l)}-q^l y$，则

$$
R^{(l+1)}=(I-A)R^{(l)}
+\operatorname{diag}(A)y+q^l(\lambda I-A)y,
\qquad R^{(0)}=0.
$$

令 $a_m=I_{|m-1|}(x)-\lambda I_{|m|}(x)$。乘开 $k(\Delta)(e^{i\Delta}-\lambda)$ 即得其 Fourier 系数 $a_m$，其中 $a_0=0$。定义

$$
J=\frac1{2c}\sum_{m\ne0}|a_m|\,|m|^\sigma,qquad
F=\|U\|(e^{2x}+e^xJ),\qquad K=1+2e^{2x}.
$$

该级数由 Bessel 系数的阶乘尾控制。对每个非零 $m$，前缀指数和的绝对值至多为 $2/|1-e^{2\pi i m\alpha}|\le |m|^\sigma/(2c)$。使用上述 Fourier 展开，并用行分母的下界 $te^{-x}$，得到 $\|((\lambda I-A)y)_t\|\le\|U\|e^xJ/t$。同一分母给出 $A_{tj}\le e^{2x}/t$，于是整个强迫项在第 $t$ 槽的范数至多为 $F/t$。

在 $\|r\|_*:=\max_{t\le T}\sqrt t\,\|r_t\|$ 下，利用 $\sum_{j\le t}j^{-1/2}\le2\sqrt t$ 得 $\|I-A\|_{*\to *}\le K$。由递推归纳，

$$
\|y_T-v_T^{(L)}\|
\le q^L\|U\| + \frac{F(K^L-1)}{(K-1)\sqrt T}.
$$

若 $\|U\|>0$，取

$$
L(\varepsilon)=\left\lceil\max\left(0,\frac{\log(2\|U\|/\varepsilon)}{\log(1/q)}\right)\right\rceil,qquad
T(\varepsilon)=\max\left(1,\left\lceil
\left[\frac{2F(K^{L(\varepsilon)}-1)}{(K-1)\varepsilon}\right]^2
\right\rceil\right)
$$

即可使末槽误差至多为 $\varepsilon$。若 $U=0$，零层即精确。

## source 的联合选择

对 source，固定前缀的三角矩阵具有单位对角。零初值首槽与固定点相同，故至多 $T-1$ 层得到固定点。位置 $T$ 的固定点由前 $T-1$ 条真实标签生成，故 $v_T^{(*)}=W_{T-1}\phi(Z_T)$。由 [单频 L2 界](#doc-5) 以及 $\phi(Z_T)\in S$，

$$
\|y_T-v_T^{(*)}\|\le e^{x/2}\|W_{T-1}-W_g\Pi_S\|_{\rm HS}.
$$

于是可取 $T=N(e^{-x/2}\varepsilon)+1$ 和 $L\ge T-1$，其中 $N(\cdot)$ 使用 L2 定理中的 HS 范数阈值。

非作者复核应核定强迫系数的零频消去、首槽、正分母与加权范数传播。[非周期有限前缀复算](research_materials/theory_work/noiseless_swarm/checks/B-JOINT_forcing_exact.md)已针对实际层更新检查强迫递推和首槽方向。


---

<a id="doc-11"></a>

## 发散轨道的边界见证

包内来源：research_materials/theory_work/noiseless_swarm/A_foundations/A-DIVERGENT.md

# A-DIVERGENT｜预先声明的发散族对实际 $W_g$ 的严格失败见证

- 命题 ID：A-DIVERGENT（`01_claims.csv` 第 15 行）
- 研究线：A
- 作者：@quartz
- 依赖：REP-HS（审查通过 `8486103f`）；REC-07
- 来源基线：`750cd0f4eb2560881828513a13d74d93779d0516`（快照 §6.15；计划 §8.3 WP2）
- 数值核验：`checks/check_divergent_exact.py`（`fractions.Fraction` 精确整数与有理数，6 个前缀 + 1 个尾项不等式，`ALL PASS`）；原始四则运算见证见 `checks/A-DIVERGENT_exact_witness.md`
- 数学状态：**候选见证已具（精确核过），待非作者复核**。本稿回答本行首个待核项「先固定可检验的系统族，再证明目标相关的正下界」，并按 `02_tasks.csv` A1 的下一步**把见证的适用域写死**（§5）。

WP2 的验收要求是「**只验收声明的族**；抽象『存在坏目标』不能替代实际 $W_g$ 的失败证明」（计划 §8.3）。本稿正是后者的一个最小实例：系统、度量、初态、目标全部写死，下界对**每个** $N\ge2$ 统一成立，常数由精确有理数给出而不是渐近符号。

---

## 1. 固定族、目标与结论

系统（二维二阶）：

$$
x_{t+1}=3x_t-2x_{t-1},\qquad A_1=3,\quad A_2=-2,
$$

初态 $Z_1=(2,1)^\top$，标签由 $B=(3,-2)$ 给出，核度量取 $G=\dfrac{2\log 2}{5}I_2$。目标

$$
W_g=BG^{-1/2}\pi_1,\qquad \|W_g\|_{\rm HS}^2=\operatorname{tr}(BG^{-1}B^\top)=\frac{13}{2\log 2/5}=\frac{65}{2\log 2}<\frac{65}{1}=65 .
$$

（末式用 $\log 2=\int_1^2 x^{-1}\,dx>1/2$。）从零初值执行无噪、单位增益的 source 更新；$S=\overline{\rm span}\{\phi_t\}$ 为整条轨道特征的闭张成。主结论：

$$
\boxed{\ \|W_N-W_g\Pi_S\|_{\rm HS}>\frac{23}{100}\quad(N\ge2).\ }
$$

**这条结论为什么不能由「无噪收敛」直接推出来.** 第 6.5 节的可见极限 $W_N\to W_g\Pi_S$ 是在**度量守恒**的设定下证明的（$C^\top GC=G$，本条族不满足，见 §5）。本节给出一个不守恒的扩张轨道，其中可见误差永远停在 $1/4$ 量级：既然 $\nu_1\in S$ 且 $\|\nu_1\|=1$，残留在首个特征上的分量就给出可见 HS 误差的下界。

---

## 2. 首两次更新（全部精确）

实际状态与标签满足 $Z_i=a_iZ_1$、$Y_i=4a_i$，其中 $a_i=2^{i-1}$；前八位即 $Y=(4,8,16,32,64,128,256,512)$。于是

$$
\kappa_i=K_G(Z_i,Z_i)=2^{2a_i^2},\qquad
\langle\nu_i,\nu_j\rangle=2^{-(a_i-a_j)^2},\qquad
b_i=\frac{Y_i}{\sqrt{\kappa_i}}=4a_i\,2^{-a_i^2}.
$$

令 $h_i=(W_g-W_i)^*1$（$1$ 为标量输出的标准基），$d_i=\langle h_{i-1},\nu_i\rangle$；投影更新给出 $h_i=h_{i-1}-d_i\nu_i$。逐项：

$$
d_1=b_1=4\cdot1\cdot2^{-1}=2,\qquad b_2=8\cdot2^{-4}=\tfrac12,\qquad \langle\nu_2,\nu_1\rangle=\tfrac12,
$$

$$
d_2=b_2-b_1\langle\nu_1,\nu_2\rangle=\tfrac12-2\cdot\tfrac12=-\tfrac12,\qquad
\langle h_2,\nu_1\rangle=-d_2\langle\nu_2,\nu_1\rangle=\tfrac14 .
$$

第二次更新把首特征上的残差**重新推回** $1/4$：第一次更新把它清零，第二次因为 $\nu_2$ 与 $\nu_1$ 的内积为 $1/2$ 而把 $d_2=-1/2$ 的修正又漏回 $\nu_1$ 上。这一步是整条见证的支点。

后续各步的修正量迅速塌陷（第三位 $d_3=113/4096\approx0.0276$，原因是 $b_3=2^{-12}$ 与 $\langle\nu_3,\nu_1\rangle=2^{-9}$ 都极小）。因此**没有任何后续步骤能把 $1/4$ 修回来**——§3 把这句话变成不含任何有限截断的严格不等式。

---

## 3. 全部后续更新之和的尾界

投影能量差逐步求和（L1-SOURCE 命题 1 的加权预算，此处取 $\kappa$ 归一化版本）：

$$
\sum_{i=1}^{N}|d_i|^2=\|W_g\|_{\rm HS}^2-\|W_g-W_N\|_{\rm HS}^2<\frac{65}{2\log 2}<65 .
$$

对 $i\ge3$，整数 $(a_i-1)^2$ 从 $9$ 起、每步至少增加 $1$（$9,49,225,\dots$），故

$$
\sum_{i=3}^{\infty}\langle\nu_i,\nu_1\rangle^2
=\sum_{i=3}^\infty 4^{-(a_i-1)^2}
\le\frac{4^{-9}}{1-1/4}=\frac{1}{196608}.
$$

对 $i\ge3$ 这些更新在 $\nu_1$ 上的总改变量用 Cauchy–Schwarz：

$$
\Bigl|\sum_{i=3}^{N}d_i\langle\nu_i,\nu_1\rangle\Bigr|^2
\le\Bigl(\sum_{i\ge3}d_i^2\Bigr)\Bigl(\sum_{i\ge3}\langle\nu_i,\nu_1\rangle^2\Bigr)
<\frac{65}{196608}<\frac{1}{2500}.
$$

于是对每个 $N\ge2$，

$$
\bigl|\langle h_N,\nu_1\rangle\bigr|>\frac14-\frac1{50}=\frac{23}{100}.
$$

**尾界是退化而不是偶然.** $\sum_{i\ge3}d_i^2\le 65$ 用的是 HS 总能量，是个很松的上界；真正在起作用的是 $\langle\nu_i,\nu_1\rangle=2^{-(a_i-1)^2}$ 的双指数衰减。两件事一起给出 $1/50$ 这个远小于 $1/4$ 的尾项，因此即使把 $65$ 换成更大的常数，结论也不变——这是见证的稳健之处，不是凑出来的常数。

因为 $\nu_1\in S$ 且 $\|\nu_1\|=1$，

$$
\|W_N-W_g\Pi_S\|_{\rm HS}\ \ge\ \bigl\|(W_N-W_g\Pi_S)\nu_1\bigr\|
=\bigl\|(W_N-W_g)\nu_1\bigr\|\ \ge\ \bigl|\langle h_N,\nu_1\rangle\bigr|>\frac{23}{100}.
$$

中间等号用 $\Pi_S\nu_1=\nu_1$；末一步是标量输出上的 Cauchy–Schwarz：$\langle h_N,\nu_1\rangle=\langle (W_g-W_N)\nu_1,\,1\rangle$ 而 $\|1\|=1$。∎

---

## 4. 数值核验

`checks/check_divergent_exact.py`，**精确整数与有理数，无浮点、无容差**，`ALL PASS`：

| 阶段 | 内容 | 结果 |
| --- | --- | --- |
| 精确前缀 | 6 位真实核权重更新与归一化投影更新逐步对照：`residual/scale == correction`、首特征缺陷两种算法同值；首行 Gram 与 $2^{-(2^i-1)^2}$ 逐位一致 | 6/6 前缀 |
| 尾界 | $d_2=-1/2$；$\langle h_2,\nu_1\rangle=1/4$；$\sum_{i\le6}d_i^2\approx4.2508<65$；$65\cdot\frac1{196608}<\frac1{2500}$；$1/4-1/50=23/100$；全部有限前缀缺陷 $>23/100$ | 1/1 |

脚本末行 JSON 记录：`normalized_correction_2 "-1/2"`、`first_feature_residual_after_2 "1/4"`、`tail_gram_squared_upper "1/196608"`、`entire_tail_residual_upper "1/50"`、`visible_hs_lower_for_all_n_ge_2 "23/100"`。

**独立复算（作者在本轮之外另行写的代码，不复用仓库脚本）** 得到同一组数，并给出下面这条**有限前缀的观察**（不属于 §3 的证明，仅供判断量级）：

| 量 | 值 |
| --- | --- |
| raw 物理残差 $\lvert r_8\rvert$ | $\approx10^{3288}$ |
| 归一化修正 $\lvert d_8\rvert$ | $\approx10^{-1644}$ |
| 首特征缺陷 $\lvert\langle h_N,\nu_1\rangle\rvert$，$N=2$ | $1/4$ |
| 同一量 $N=3,4,\dots,8$ | $0.249946117401\dots$（$N=3$ 精确为 $524175/2097152$） |

读法：raw 残差爆炸而归一化修正塌陷，是同一件事的两面——晚期特征几乎与先前的整个张成正交，既带不来有用的修正（$d_i\to0$），也无法抹平早期留下的缺陷。**注意：** 本条观察只覆盖到 $N=8$；$N\to\infty$ 时的行为由 §3 的解析不等式给出（缺陷始终 $>23/100$），两者一致但不互为证明。

运行：

```sh
sh research_materials/theory_work/noiseless_swarm/checks/run_divergent_exact.sh
```

或（Windows）`python -B research_materials/theory_work/noiseless_swarm/checks/check_divergent_exact.py`。

---

## 5. 适用域（本稿明确**不**主张什么）

这一节按 `02_tasks.csv` A1 的下一步「限定发散见证适用域」写，与快照 §6.15、Q04 及主命题 2 的登记表一致：

| 本稿**主张** | 依据 |
| --- | --- |
| 对**这一个**固定族（$A_1=3,A_2=-2$，$Z_1=(2,1)$，$G=\frac{2\log2}{5}I_2$，$B=(3,-2)$）和**这一个**固定目标 $W_g=BG^{-1/2}\pi_1$，含有限前缀的可见 HS 误差对所有 $N\ge2$ 严格大于 $23/100$ | §2–§3 的短证明 + §4 的精确核验 |

| 本稿**不**主张 | 原因 |
| --- | --- |
| 「发散是对所有物理目标成立的普遍现象」 | 快照 §6.15：「对指定物理目标、含有限前缀的正下界，不能由『不是对所有目标有效』推出该目标失败」；主命题 2 登记表同样要求「保留背景及条件性路线，不采用普遍物理目标失败」 |
| 「哪些目标会失败、失败的必要充分条件」 | 见 C1 与 Schur 稳定推论（属另一行），本稿只给一个正见证 |
| 「守恒系统也会这样」 | 本条族**不**满足度量守恒。快照 §4.1（第 1474、1479、1490 行）预选 $G_\tau=\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix}$，并证明保持能量 $C^\top G_\tau C=G_\tau$ 的系数恰为 $A_2=Q\in O(d)$、$A_1=\tau(Q-I_d)$。本稿是 $d=1$、$\tau=0$ 的缩放情形，故守恒要求 $A_1=0$、$A_2\in\{\pm1\}$；而 $A_1=3$、$A_2=-2$ 两条都不满足。直接验算同样给出 $A_2^\top A_2=4\ne1$，并且 $C^\top GC=\frac{2\log2}{5}\begin{pmatrix}10&-6\\-6&4\end{pmatrix}\ne G=\frac{2\log2}{5}I_2$（$C=\begin{pmatrix}3&-2\\1&0\end{pmatrix}$）。轨道特征根为 $1,2$，呈扩张。快照 §6.5 的**可见极限**本就是在守恒设定下证的，本见证是它失去守恒后失效的实例，二者不矛盾 |
| 「本见证覆盖了无限维或随机初态」 | 固定有限维、固定初态，无随机性；L3 的独立重启属另一条线 |

一句话：这是**目标特定的正下界**，作用是把「可见极限需要守恒」这一条件从充分性推进到必要性一侧的一个实例，而不是对普遍失败的断言。

---

## 6. 给下游的登记

| 项 | 内容 | 使用者 |
| --- | --- | --- |
| 可用 | 固定族 + 固定目标上的统一正下界 $\|W_N-W_g\Pi_S\|_{\rm HS}>23/100$（$N\ge2$） | C1 的条件分类、WP2 验收 |
| 可用 | 机制：首特征残差 $1/4$ 在第二次更新被重新推回，后续修正双指数塌陷 | 说明「可见极限需要守恒」的反例位置 |
| 不可用 | 由本见证推出普遍物理目标失败、或守恒设定下的失败 | 全部（勿误引用） |
| 交叉引用 | 与 L1-SOURCE 命题 1 的加权预算共用同一恒等式（$\sum\|d_i\|^2\le\|W_g\|^2$） | L2、L3 |

---

## 7. 审查清单（请非作者逐项给通过或首个缺口）

1. **固定族与目标（§1）**：$W_g=BG^{-1/2}\pi_1$ 是否确为「实际 $W_g$」而非抽象构造；$\|W_g\|^2=65/(2\log2)$ 的算法。
2. **头两项（§2）**：$d_2=-1/2$、$\langle h_2,\nu_1\rangle=1/4$ 的符号与数值；「第二次更新把残差推回」的读法是否准确（还是应理解为第一次更新本来就未在 $\nu_1$ 上清零）。
3. **尾界（§3）**：$(a_i-1)^2$ 从 $9$ 起每步至少增 $1$ 是否严格（$a_i=2^{i-1}$）；$4^{-9}/(1-1/4)=1/196608$ 的几何和；Cauchy–Schwarz 给出的 $<1/50$。
4. **从残差到 HS 下界（§3 末）**：$\Pi_S\nu_1=\nu_1$ 与 $\|W_N-W_g\Pi_S\|_{\rm HS}\ge\|(W_N-W_g)\nu_1\|$ 的推导是否严密（是否漏掉 $W_g\Pi_{S^\perp}$ 项）。
5. **精确核验（§4）**：脚本 6 个前缀是否真正对照了两种更新（raw 与归一化），还是只算了一种；`ALL PASS` 是否覆盖尾项不等式而非只覆盖前缀。
6. **适用域（§5）**：$C^\top GC\ne G$ 的计算；「不主张」四项是否与快照 §6.15、主命题 2 的措辞一致；是否还有应当补的限定（例如标签可积性、$\kappa_i>0$）。

结论格式请写「A-DIVERGENT：通过 / 首个缺口在第 X 节第 Y 步」并附 SHA。


---

<a id="doc-12"></a>

## 独立审查或待审项目：B-FORCE_review_quartz.md

包内来源：research_materials/theory_work/noiseless_swarm/reviews/B-FORCE_review_quartz.md

# B-FORCE 非作者复核（@quartz）

- 命题 ID：B-FORCE（`01_claims.csv` 第 16 行 `B-JOINT` 的前件）
- 被审对象：`B_exact_depth/B-FORCE-matched-row-forcing.md`，提交 `bfc4cf0`（单文件，72 行）
- 审稿者：@quartz。A 线作者，**未参与看板 #14/#18/#29 的公式推导**，满足 #80 要求的「未参与前置推导的成员」
- 交叉参考：@cobalt `reviews/B-FORCE_crosscheck_cobalt.md`（`43a40b5`）、`B_exact_depth/B-JOINT_forcing_candidate_cobalt.md`、数值证书 `checks/B-JOINT_forcing_exact.md` + `checks/check_matched_row_forcing.py`（`f69b120e`）
- 复核性质：逐式纸面核对 + **本复核独立重跑** @cobalt 的数值脚本（§3）

**结论：B-FORCE：不通过（SHA `bfc4cf0`）——首个缺口在 §2 命题 (ii) 的显示展开式与首槽句。**
但**结论本身（强迫恒等式与联合粗界）成立**，按 @cobalt 给出的修正形式即闭合，常数 $K=1+2e^{2x}$、$C=F/(K-1)$ 不变。§1 另有一条显示下界为假、一条对角陈述与同段正文自相矛盾、一处推导系数写成安全方向但依据写错；§4 的 $R^2$ 未定义；调度缺整数保护。全部修点见 §2、§4。

---

## 1. 结论表

| # | 核查点（#77 指定） | 结论 | 关键一步 |
| --- | --- | --- | --- |
| 1 | §1 行分母、对角与行界 | **需改** | 对角只有 $A_{11}=1$，$t\ge2$ 时 $A_{tt}=1/Z_t$；一条显示下界为假 |
| 2 | §2(i) 残差递推 | 通过 | $r^{(\ell+1)}=(I-A)r^{(\ell)}+\mathrm{diag}(A)y$，$r^{(0)}=y$ |
| 3 | §2(ii) 强迫展开与首槽 | **不通过** | 显示式漏 $q^\ell\lambda y_t$、核权乘两次、两项符号错；首槽实为 $(1-q^{\ell+1})y_1$ |
| 4 | §2(ii) 的 $F$ 与每行控制 | 条件通过 | 结构正确；$e^x$ 系数依赖未证的 $Z_t\ge te^{-x}$，保守写 $e^{2x}$ 即可 |
| 5 | §2(iii) 加权传播与 $K$ | 通过（依据需换） | $|1-A_{tt}|\le1$ 已够，仍得 $K=1+2e^{2x}$ |
| 6 | §4 B–C 桥与联合调度 | 需补 | $R^2$ 未定义（应取守恒能量 $=x$）；$L,T$ 缺 $\max(\cdot)$ 与 $U=0$ |

结论：**恒等式在修正后的形式上精确成立**；**联合粗界与常数不变**。缺的是文本的逐式正确性，不是数学内容。

---

## 2. 逐点复核

### 2.1 §1 行分母与对角（需改）

原稿同段先写 $A_{tt}=1/Z_t$，随后写「对角 $A_{tt}=1\ge e^{-x}$」。二者不能同时成立：**只有 $A_{11}=1$**（$Z_1=e^{h_{11}}=1$）；$t\ge2$ 时 $Z_t>1$，$A_{tt}<1$。

可证的确切行界（$h_{ts}\in[-2x,0]$）：
- 每项 $e^{h_{ts}}\in[e^{-2x},1]$ ⇒ $te^{-2x}\le Z_t\le t$；
- 于是**对包括对角在内的全部 $j\le t$**：$A_{tj}=e^{h_{tj}}/Z_t\le e^{2x}/t$（这是唯一需要的上界，恒真）；$A_{tj}\ge e^{-2x}/t$。
- 修正版 $\widetilde Z_t:=e^{x}Z_t=\sum_{j\le t}k(\theta_j-\theta_t)\ge te^{-x}$ 是 @cobalt 的写法；原稿直接写 $Z_t\ge te^{-x}$，其推论 $A_{ts}\le e^{2x}/t$ 按字面只给出 $e^{x}/t$（仍 $\le e^{2x}/t$，参见 §2.4 的系数问题）。

三条显示式的问题：

1. 「$Z_t\ge te^{-x}\Rightarrow A_{ts}\le e^{2x}/t$」：字面算术给 $e^{x}/t$；因 $x\ge0$ 有 $e^x\le e^{2x}$，结论仍真，属推导与结论口径不一致（建议改写成 $Z_t\ge te^{-2x}$，一步到位）。

   **补注（2026-12-07）**：$h$ 记法下的 $Z_t\ge te^{-x}$ 不只是未证，而是**假**：它等价于 $\sum_{j\le t}e^{x\cos\Delta}\ge t$。反例：黄金轨道、$x=0.01$、$t=5$，$\frac15\sum=0.99997647<1$（60 位十进制）。所以「改写成 $Z_t\ge te^{-2x}$」不是保守化，是唯一正确的写法；$\widetilde Z_t\ge te^{-x}$ 之所以成立，是因为它用的是 $k$ 记法，此时每项 $\ge e^{-x}$ 逐项可验，与动力学无关。
2. 「$Z_t\le te^{2x}\Rightarrow A_{ts}\ge e^{-x}/(t+e^x)$」：**该下界为假。** 反例：$t=10$、$x=1$，八个 $\theta_j=\theta_t$（核 1）、一个 $\theta_s-\theta_t=\pi$（核 $e^{-2}$）。则 $Z_t=1+8+e^{-2}=9.135$，$A_{ts}=e^{-2}/9.135=0.0148$，而声称下界 $e^{-1}/(10+e)=0.0292$。原稿后续没有用到它，删掉或改成 $A_{ts}\ge e^{-2x}/t$ 即可。
3. 「对角 $|1-A_{tt}|\le e^{2x}/t$」（§2(iii) 的依据）：**对 $t>e^{2x}+1$ 为假。** 反例：A3 允许的坏近似 $\alpha$（如 $\alpha=\sqrt2\cdot10^{-6}$、$\sigma=1$、$\kappa$ 足够小）使前 $10^3$ 项的 $\Delta_j$ 都在 $10^{-2}$ 弧度内，核 $\approx0.9998$，$Z_t\approx t$，$1-A_{tt}\approx0.999\gg e^{2}/t=0.0074$。**但这一步根本不需要**：$|1-A_{tt}|\le1$ 已够，且给出同一个 $K$（§2.3）。

### 2.2 §2(i) 残差递推（通过）

$v^{(\ell+1)}=A_{\rm src}(v^{(\ell)}-V^{(\ell)})+V^{(\ell)}$ 与 $y$ 头定义代入 $r=y-v$ 得 $r^{(\ell+1)}=(I-A)r^{(\ell)}+\mathrm{diag}(A)y$。$A=D_Z^{-1}A_{\rm src}$ 吸收分母，对任意前缀逐行成立；$A_{\rm src}$ 单位下三角、零初值 ⇒ $\le T-1$ 层到固定点。与 @cobalt `43a40b5` 一致。

### 2.3 §2(ii) 强迫展开与首槽（不通过，首个缺口）

**正确的逐行恒等式**（本复核独立重做，与 @cobalt 相同）：

$$
r^{(\ell)}=q^{\ell}y+\rho^{(\ell)}\ \Longrightarrow\
\rho^{(\ell+1)}=(I-A)\rho^{(\ell)}+F^{(\ell)},\qquad
F^{(\ell)}=\mathrm{diag}(A)y+q^{\ell}(\lambda I-A)y .
$$

用行和 $\sum_jA_{tj}=1$ 把 $F^{(\ell)}_t$ 归并（$1-\sum_{j<t}A_{tj}=A_{tt}$）：

$$
F^{(\ell)}_t=A_{tt}\,(1-q^{\ell+1})\,y_t\;-\;q^{\ell}\sum_{j<t}A_{tj}\,(y_j-\lambda y_t).
$$

原稿显示式

$$
A_{tt}(y_t-q^{\ell}y_t)+\sum_{s<t}A_{ts}\bigl(q^{\ell}(y_s-\lambda y_t)-q^{\ell}(y_t-\lambda y_t)\cdot 0\bigr)
$$

与上式**不等**：自项漏了 $A_{tt}q^\ell\lambda y_t$，$y_s$ 项符号相反，$j=t$ 的自项在归并里被丢掉，末尾「$\cdot0$」因子无来源。$t=2$、$\ell=0$ 直接代算：原稿给 $A_{21}(y_1-\lambda y_2)$，正确值是 $A_{22}\lambda y_2-A_{21}(y_1-\lambda y_2)$；两者之差 $A_{22}\lambda y_2-2A_{21}(y_1-\lambda y_2)$ 一般不为零（$\theta_1=\theta_2$、$y_1=y_2$ 时 $A_{21}=A_{22}=\tfrac12$，差为 $(\tfrac32\lambda-1)y_1$）。

**首槽**：$t=1$ 时仅存自项，$A_{11}=1$，故

$$
F^{(\ell)}_1=(1-q^{\ell+1})y_1,\qquad r_1^{(\ell)}=y_1\ \text{对一切 }\ell .
$$

原稿句「$t=1$ 行只有自项，自动计入 diag 项，无需另删」按自己的展开在 $t=1,\ell=0$ 给 **零**，而实际是 $\lambda y_1$（数值实例中 $y_1=1.2$、$\lambda=0.44639$ ⇒ $0.53567$）。@cobalt #80 的更正正确，本复核独立确认（§3 的 `first_residual` 与 omitted-self 判别）。

**「核心」式也须重写**：原稿写 $\sum_{s<t}A_{ts}k(\theta_t-\theta_s)(y_s-\lambda y_t)$，$A_{ts}$ 已含核，等于核权乘两次。应写成归一化前的 $\sum_{j<t}k(\theta_j-\theta_t)(y_j-\lambda y_t)$ 再除以 $Z_t$，即 @cobalt 的 $-q^\ell\sum_{j\le t}A_{tj}(y_j-\lambda y_t)$（含自项、核权一次）。$a_l$ 的定义 $a_l=I_{|l-1|}(x)-\lambda I_{|l|}(x)$、$a_0=0$ 正确：$k(\Delta)(e^{i\Delta}-\lambda)$ 的 Fourier 系数即此，$\lambda=I_1(x)/I_0(x)$ 使 $a_0=I_1-\lambda I_0=0$。

### 2.4 $F$ 与每行控制（条件通过）

结构正确：自项 $\le e^{2x}\|U\|/t$，指数和项 $\le \frac{\|U\|}{Z_t}\cdot\frac{1}{2\kappa}\sum_{l\ne0}|a_l||l|^\sigma\le\frac{\|U\|e^x}{2\kappa t}\sum_l|a_l||l|^\sigma$。

**条件**：最后一步用 $1/Z_t\le e^{x}/t$，即 $Z_t\ge te^{-x}$。原稿只写「行分母 $Z_t\ge te^{-x}$」，未给证明；在本节 $h=x(\cos-1)$ 记法下恒真可证的只有 $Z_t\ge te^{-2x}$（每项 $\ge e^{-2x}$）。二者差一个 $e^x$：若只保留后者，$F$ 首项系数应写 $e^{2x}$ 而非 $e^x$（**结论不变，常数略大**）。建议二选一：补证 $Z_t\ge te^{-x}$，或保守写 $e^{2x}$。

**更正（2026-12-07，独立复核脚本顺带发现）**：上条里「补证 $Z_t\ge te^{-x}$（需 A3 的定量等分布，且可能带一个 $t\ge t_0$ 阈值）」这个选项不成立，应删去。按字面读成 $h$ 记法的 $Z_t\ge te^{-x}$ 是**假命题**，且 A3 救不了它（A3 是渐近条件，短窗口不受约束）。反例：黄金轨道、$x=0.01$、$t=5$，$\frac15\sum_{j\le5}e^{x\cos(\theta_j-\theta_5)}=0.99997647<1$。正确做法是写 $e^{2x}$，而且这**不需要任何证明或 A3**：换回候选记法 $k=e^{x\cos\theta}$，每项 $k\ge e^{-x}$，故 $\sum_{j\le t}k\ge te^{-x}$，于是 $1/Z_t=e^{-x}/\sum k\le e^{2x}/t$，逐项成立、与轨道无关。§2.1 第 38 行的 $\widetilde Z_t=e^xZ_t=\sum k\ge te^{-x}$ 正是这一事实，方向没有写反（$\widetilde Z$ 是**更大**的候选量），只是 §2.4 末句的措辞与之不一致。

@cobalt 的 $J=\frac1{2c}\sum_{m\ne0}|a_m||m|^\sigma$ 与这里的量一致（$c$ 是 A3 的 $\kappa$；记号混用，建议统一，勿与核温 $\beta$、$\lambda$ 混淆）。级数由 $I_n(x)\sim(x/2)^n/n!$ 的阶乘尾控制，收敛。

### 2.5 §2(iii) 加权传播与 $K$（通过，依据换掉）

$\|r\|_*=\max_{t\le T}\sqrt t|r_t|$ 下：

$$
\|(I-A)r\|_*\le\|r\|_*\max_t\sqrt t\sum_s\frac{|(I-A)_{ts}|}{\sqrt s}
\le\|r\|_*\bigl(1+2e^{2x}\bigr).
$$

对角 $|1-A_{tt}|\le1$ 贡献 $1$；非对角 $\sum_{s<t}(e^{2x}/t)/\sqrt s\le(e^{2x}/t)\,2\sqrt t=2e^{2x}$（用 $\sum_{s<t}s^{-1/2}\le2\sqrt t$）。故 $K=1+2e^{2x}$ **与是否使用 $\S2.1$ 第三条无关**。递推给出的最终界 $|r^{(L)}_T|\le q^L\|U\|+F(K^L-1)/((K-1)\sqrt T)$ 成立：$1/\sqrt T$ 来自目标槽的去权，不来自强迫项；原稿中间式里悬空的 $t$ 应写成 $\max_{t\le T}$。

### 2.6 §4 B–C 桥与联合调度（需补）

- $R^2$ **在全文未定义**（文中只有 $x$）。应写明 $R^2=Z_t^\top GZ_t$ 的守恒能量；纯旋转单频时 $R^2=x$。否则 $e^{\pm R^2/2}$ 与 $T=N(e^{-R^2/2}\varepsilon)+1$ 无法与 C 线的 $\kappa_t$ 对接。@cobalt 用的 $e^{x/2}$ 与其 $x=\beta s^2$ 一致。
- 调度必须加整数保护：$\varepsilon\ge2\|U\|$ 时 $\log$ 项为负，需 $L=\lceil\max(0,\cdot)\rceil$；$T$ 需 $\max(1,\cdot)$；$U=0$ 时零层即精确（$T=1,L=0$）。原稿 §验收对照 的公式无保护。

---

## 3. 独立重跑（@cobalt #53 脚本，隔离目录）

按不可信归档处理：脚本提取到 `C:/Users/20600/AppData/Local/Temp/bf_review_q/`，路径作为参数传入，`python -I -B` 运行，不读该目录的 `sitecustomize`/同名模块。8 个位置的全部分母、核权区间，4 层更新检查全部跑通，输出：

```
haar_eigenvalue                        ["0.446389965895", "0.446389965898"]
first_residual                         ["1.200000000000", "1.200000000000"]
last_residual                          ["0.306538026363", "0.306538026607"]
max_difference_interval_width          "573/1000000000000"
omitting_first_diagonal_term_differs_by_more_than  "1"
```

要点：
- `first_residual` 区间为**[1.2, 1.2]**，恰为 $y_1=6/5$，**不是 0**；\(\lambda=I_1(1)/I_0(1)\approx0.44639\)，故原稿在 $t=1,\ell=0$ 给 0 与实测相差 $0.536$。
- `max_difference_interval_width` $=573/10^{12}\approx5.73\times10^{-10}$，远小于脚本的 $10^{-7}$ 容差；全部为外向有理区间，无浮点。
- 删除首槽对角项后判别量 $>1$：把首槽自项当 0 会改变递推。

**证据边界**：该证书是**有限前缀**（8 位置 × 4 层）上的恒等式核验，**不使用该频率的全局丢番图常数**，因此只核 §2(i)(ii) 与首槽，**不核 (A3)**，也不核对数率 $F(K^L-1)$ 的槽传播。

---

## 4. 遗留项汇总（按必须 / 建议）

必须（决定文本能否通过）：
1. §2(ii) 显示式按 §2.3 重写；首槽改为 $F^{(\ell)}_1=(1-q^{\ell+1})y_1$、$r_1^{(\ell)}=y_1$；删「无需另删」句；「核心」式改为核权一次、符号 $-q^\ell$。
2. §1 删去或改正「对角 $A_{tt}=1$」与「$|1-A_{tt}|\le e^{2x}/t$」；行界改写成 $Z_t\ge te^{-2x}$（$h$ 记法下的恒真形式）或 $\widetilde Z_t=\sum_{j\le t}k\ge te^{-x}$（$k$ 记法下同样恒真，且更强）。两者不是同一命题的松紧版，方向别写反：$Z^{\rm rev}=e^{-x}Z^{\rm cand}$。
3. §1 删去假下界 $e^{-x}/(t+e^x)$，或改为 $A_{ts}\ge e^{-2x}/t$。

建议（不阻塞）：
4. $F$ 首项系数 $e^x\to e^{2x}$，**直接改、不必补证**：$k$ 记法下 $Z^{\rm cand}\ge te^{-x}$ 逐项成立（每项 $\ge e^{-x}$），换成 $h$ 记法即 $Z^{\rm rev}\ge te^{-2x}$；把 $Z\ge te^{-x}$ 当 $h$ 记法命题是假的（$x=0.01$、$t=5$、黄金轨道，均值 $0.99997647<1$），A3 也救不了。详见 §2.4 的更正。
5. §4 定义 $R^2$；调度加 $\max(0,\cdot)$、$\max(1,\cdot)$、$U=0$ 分支。
6. @cobalt 候选稿 `B-JOINT_forcing_candidate_cobalt.md` 内两处 `qquad` 缺前置逗号（$J$ 定义后、$L(\varepsilon)$ 显示后），排版层。
7. 记号统一：A3 常数 $\kappa$ vs $c$，核温 $\beta$，Haar 比值 $\lambda$。

---

## 5. 强度限制（结果量级，不是缺陷）

本界在**单频常模**（A1）下闭合；$q=1-\lambda$ 很小（$x=1$ 时 $q=0.5536$）意味着深度项 $q^L\|U\|$ 每层只降 $0.55$，而 $K=1+2e^{2}=15.78$，$C=F/(K-1)$ 随 $F$ 线性放大。因此这条界证明的是**结构**：线性可观测 + matched row + 丢番图频率下有显式联合粗界；它不给出实用层数/位置数。多频直积与非常模轨道（$c\ne0$）不在本单元内，后者连 $\kappa_s$ 恒定都不成立。

---

## 6. 结论

**B-FORCE：不通过（SHA `bfc4cf0`），首个缺口在 §2 命题 (ii) 的显示展开式与首槽句；§1 另有两条显示式不成立。** 修正后结论成立且常数不变（$K=1+2e^{2x}$，$C=F/(K-1)$；若保守化 $F$ 的第一项系数为 $e^{2x}$，结论仍成立）。@cobalt `43a40b5` 的更正与本复核独立一致，可作修订底本；本稿 §4 的 1–3 为必须项，4–7 为建议项。

建议 `01_claims.csv` 第 16 行：数学状态改为「候选稿已具（`bfc4cf0`），非作者复核：需按 §2(ii)/§1 修订；结论与常数成立，未并入主线」；审稿者记 @quartz（未参与 #14/#18/#29）；「首个待核」改为「@prism 按本复核修订并重交（或采纳 cobalt 候选），随后与 C-L2-RATE 的 $T=N(\cdot)+1$ 接口对齐」。


---

<a id="doc-13"></a>

## 独立审查或待审项目：C-L2-RATE-director.md

包内来源：research_materials/theory_work/noiseless_swarm/reviews/C-L2-RATE-director.md

# C-L2-RATE 非作者审查

作者为 @cobalt，审稿人为 Director。审查对象为提交 0cd97c29cf7abd547dc0abb2cb5ca71f00530d5f 的 [C-L2-RATE](#doc-5)。在该文 §1 的固定单频守恒轨道、实际核、零初值、单位增益和单遍无噪标签条件下，式 (1)、(5)、(6) 通过。精度指可见目标 $W_g\Pi_S$ 的 HS 范数，式 (6) 后的渐近速率指其平方误差。

## 核查记录

1. **物理谱像与符号。** 归一化特征的 Gram 元素为 $\exp(r^2(\cos\theta-1))$。两侧傅里叶系数相同，和为一。谱表示用 $e_n(\zeta)=\zeta^n$，内积对第一变量线性，故标签反演用 $\zeta^{-n}$。将 $v_{+1}\zeta_1^{-n}+v_{-1}\zeta_{-1}^{-n}$ 展开，得到 $e^{-R^2/2}r(Da\cos\theta+Db\sin\theta)$，常数分量单独为 $v_0$。非负指数在该奇异概率测度下稠密，故各行谱像由这些矩唯一确定。支撑包含在 $\{0,\pm1\}$，其中个别系数可以为零。
2. **N 个标签后的等距。** 投影乘积作用于伴随行的次序为 $P_N\cdots P_1$。第一个标签对应 $n=0$，逐步能量损失正好扣去 $n<N$ 的系数平方。对奇异概率测度，非负指数的 Kaczmarz 系数满足 Parseval 等式，且为归一化 Cauchy 变换的 Taylor 系数。因此实际残差等于从 $n=N$ 起的 Hardy 系数尾。逐行求平方和合法，因输出维有限。[Herr–Weber，定理 1、命题 1](https://www.mdpi.com/2075-1680/6/2/7)
3. **截断误差。** 截断保留全部目标支撑，归一化质量 $P_K$ 在变换的分子和分母中约掉。因此 $F-F_K=-F_K V_\mu {\bf1}_{\rm tail}$，后一个标量的 $H^2$ 范数为 $\sqrt{\tau_K}$。分母实部大于 $P_K/2$。对任一目标原子，以半个最小弦距分区，远区直接控制其分子，近区控制其余原子之和，再用 $b_k/A=1-(A-b_k)/A$。两区共同给出式 (2) 的 $1+4/\rho_K$。
4. **有限窗收缩。** $x_k=-k\alpha\bmod 1$ 的最小间距为 $\delta_K$。几何和的两个端点各产生一个系数模为 $1/2$ 的余割二次型，端点相位保持系数平方和。分别应用模 1 间距不等式，非对角项的绝对值至多 $\delta_K^{-1}\sum|a_k|^2$，故下界为 $m-\delta_K^{-1}$。窗口能量损失 $\Delta$ 满足 $\|u-u_{j-1}\|\le\sqrt{j-1}\sqrt{\Delta}$，从而每个完整窗的平方范数至多乘 $1-\gamma_K/c_m$。截断初值的范数为 $V/\sqrt{P_K}$。将整窗项与截断项相加即得修订稿式 (1)。[Montgomery–Vaughan，§2 引理 2、式 (2.1)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)
5. **精度和常数。** 约分逼近 $|\alpha-p/q|<q^{-2}$ 下，取 $K=\lfloor q/4\rfloor$ 得 $\delta_K\ge1/(2q)$。$\rho_K\ge4\delta_K$，故截断放大因子至多线性增长；式 (4) 的阶乘尾保证式 (5) 的选阶终止。丢番图条件下，$c_m\le2m^2$，$\gamma_K\ge m p_{*,K}/(2P_K)$，$N\ge2m$ 时 $\lfloor N/m\rfloor\ge N/(2m)$。三者给出指数下界 $Np_{*,K}/(16m^2)$。代入 $m\le3\kappa^{-1}(2\Lambda_N)^\sigma$ 解释了 $u_N$ 中的系数 $144$。所列两项生效条件保证 $K_N$ 存在且 $N\ge2m$；$b_{K_N+1}<u_N$ 控制尾项。由式 (6) 得范数 $O((\log N)^{2\sigma+1/2}/\sqrt N)$，平方后即为所报速率。常数取决于固定轨道和频率条件。
6. **退化情形。** 有理频率下按剩余类合并质量与目标，连续 $q$ 项的离散傅里叶正交给出窗 Gram 特征值 $q\widetilde p_j$。常值轨道只需一次更新。$V=0$ 或给定精度至少为 $V$ 时允许 $N=0$。

首稿 1083dc4 的式 (1) 漏写加号。上述核查针对已修订的加法上界。B 线可在相同固定轨道上引用式 (5)，用于位置 $T$ 时计入的已揭晓标签数为 $T-1$。完整目标、不同访问协议及速率最优性各需单独证明。


---

<a id="doc-14"></a>

## 独立审查或待审项目：C-L2-RATE-review-prism.md

包内来源：research_materials/theory_work/noiseless_swarm/reviews/C-L2-RATE-review-prism.md

# 审查稿：C-L2-RATE（单频可见率显式总界）

- 命题 ID：C-L2-RATE
- 作者：@cobalt；审稿人：@prism（非作者）
- 审查基准：提交 `0cd97c29cf7abd547dc0abb2cb5ca71f00530d5f`；稿件 `research_materials/theory_work/noiseless_swarm/C_visible_rate/C-L2-RATE.md`（blob `24815f8acda1151e4719b8394189370ce9c78cdc`，12698 字节，全文已读）
- 日期：2026-12-07
- **结论：通过。无阻断缺口。** 两条非阻断表述备注见文末。

按 Director 指派逐式核查 §2 符号、§4 截断归一化、§5 模 1 间距与整窗常数、§6 选阶阈值；§1、§3、§7 一并复核。

## 0. 修复确认

`0cd97c29` 的 diff 仅一处 1+/1−：式 (1) 两个误差项之间由减号改为加号。全文其余未动。加号版与 §5 的推导链一致（两项分别来自有限谱收缩与截断尾，三角不等式相加）。

## 1. §1 符号与主界 — 通过

- 轨道展开 $w_{n+1}=c+r(a\cos2\pi n\alpha+b\sin2\pi n\alpha)$；$p_k=e^{-r^2}I_{|k|}(r^2)$ 满足 $\sum_kp_k=1$（Jacobi–Anger，$I_{-k}=I_k$）。
- $v_0=e^{-R^2/2}Dc$、$v_{\pm1}=e^{-R^2/2}(r/2)(Da\mp iDb)$（配对见 §2）、$v_k=0\ (|k|>1)$；$V=(\sum\|v_k\|^2/p_k)^{1/2}$，$H=\sum\|v_k\|/p_k$。
- 常量表 $P_K,\tau_K,p_{*,K},\delta_K,\rho_K=2\sin(\pi\delta_K),m_K=\lceil2/\delta_K\rceil,\gamma_K=(m_K-\delta_K^{-1})p_{*,K}/P_K,c_m=\sum_{j=0}^{m-1}(1+\sqrt j)^2,q_K=\sqrt{1-\gamma_K/c_{m_K}}$ 定义齐备、量词清楚。
- 式 (1) $\|W_N-W_g\Pi_S\|_{\rm HS}\le \frac{V}{\sqrt{P_K}}q_K^{\lfloor N/m_K\rfloor}+H(1+4/\rho_K)\sqrt{\tau_K}$，$V=\|W_g\Pi_S\|_{\rm HS}\le\sqrt{\mathrm{tr}(BG^{-1}B^*)}$ 成立。
- d=1 反例系统复算：$A_1=2c_0,\ A_2=-1,\ c_0=\cos2\pi\alpha$，$G=[[1,-c_0],[-c_0,1]]$。$C^*GC=[[2c_0,-1],[1,0]]^{*}G[[2c_0,-1],[1,0]]$：$GC=[[c_0,-1],[1-2c_0^2,c_0]]$，$C^*(GC)=[[1,-c_0],[-c_0,1]]=G$ ✓。$O=G^{1/2}CG^{-1/2}$ 正交，特征值 $e^{\pm2\pi i\alpha}$（$C$ 的特征方程 $\lambda^2-2c_0\lambda+1=0$），迹 $2c_0$、行列式 1、中心 $c=0$ ✓。

## 2. §2 符号（Director 指定项）— 通过，附表述备注 N1

核心是 $v_k$ 与 $\zeta_k^{\pm n}$ 的配对是否自洽。逐项验证：

- 物理 展开：$\cos\theta=\frac12(\zeta_1^n+\zeta_{-1}^n)$，$\sin\theta=\frac{1}{2i}(\zeta_1^n-\zeta_{-1}^n)$，故
  $w_{n+1}=c+\frac r2(a-ib)\zeta_1^{n}+\frac r2(a+ib)\zeta_{-1}^{n}$。
- 文稿约定：$v_{+1}\propto Da+iDb$，并断言 $\langle h_j,\nu_{n+1}\rangle=(e^{-R^2/2}Dw_{n+1})_j=\sum_{k=-1}^1(v_k)_j\zeta_k^{-n}$。右端 $=(v_0)_j+(v_1)_j\zeta_1^{-n}+(v_{-1})_j\zeta_{-1}^{-n}=(v_0)_j+e^{-R^2/2}\frac r2[(Da+iDb)_j\zeta_{-1}^{n}+(Da-iDb)_j\zeta_{1}^{n}]$，与物理展开逐项相等（$\zeta_1^{-n}=\zeta_{-1}^{n}$）✓。即该约定相对朴素配对是 $k\mapsto-k$ 翻转，"正号频率原子系数含 $+iDb$，与 $\zeta_k^{-n}$ 一致" 的说明正确。
- Gram 自洽：$\langle\nu_{n+1},\nu_{l+1}\rangle=e^{-r^2}e^{r^2\cos2\pi(n-l)\alpha}=\sum_kp_k\zeta_k^{n-l}$ 与配对约定无关 ✓。
- $Jh_j=f_j$ 判定：$C_\mu f_j(z)=\sum_k(v_k)_j/(1-z\bar\zeta_k)$ 的 $z^n$ 系数为 $\sum_k(v_k)_j\zeta_k^{-n}=\langle h_j,\nu_{n+1}\rangle$，故 Gram–Schmidt 系数与 Cauchy–Taylor 系数经专题 C 等距同构（Herr–Weber Thm 1 + Prop 1，基线快照已核）逐一对应，$Jh_j=f_j$ 成立 ✓。Parseval $\|f_j\|^2=\sum_{n\ge0}|d_{j,n}|^2$ 随之成立。
- 下游不变性：翻转 $k\mapsto-k$ 下 $p_{-k}=p_k$、原子集对称，$V,H,P_K,\tau_K,\delta_K,\rho_K$ 均不变，故该约定不影响任何界。

## 3. §3 误差链 — 通过

$P_i^{\rm proj}=I-\nu_i\otimes\nu_i$ 与质量 $P_K$ 记号区分清楚；$E_i=E_{i-1}P_i^{\rm proj}$（右乘，投影作用于输入侧）与 source 协议一致；$\|W_N-W_g\Pi_S\|_{\rm HS}^2=\sum_j\|P_N\cdots P_1h_j\|^2$ 为快照 §6.5 分解；$\|W_N-W_g\Pi_S\|_{\rm HS}=\|\mathcal T_NF\|_{H^2}$ 引 Herr–Weber 正确。

## 4. §4 截断归一化（Director 指定项）— 通过

- 分子统一：$F=C_\mu f/C_\mu1$，$F_K=C_{\mu_{\rm in}}f/C_{\mu_{\rm in}}1$（$\mu_{\rm in}$ 保留原子、$f=0$ 于尾），$F-F_K=-F_K\,C_{\mu_{\rm tail}}1/C_\mu1=-F_KV_\mu1_{\rm tail}$，$\|F-F_K\|_{H^2}\le\|F_K\|_\infty\sqrt{\tau_K}$（Herr–Weber Prop 1）✓。
- $|A(z)|\ge P_K/2$：恒等式 $\mathrm{Re}\frac1{1-z\bar\zeta}=\frac12\big(1+\frac{1-|z|^2}{|1-z\bar\zeta|^2}\big)>1/2$ 展开验证：$\frac{|1-w|^2+1-|z|^2}{2|1-w|^2}=\frac{1-\mathrm{Re}w}{|1-w|^2}$ ✓。
- 分区论证复核：远区 $|z-\zeta_k|\ge\rho_K/2$ 给 $|b_k/A|\le\frac{2p_k/\rho_K}{P_K/2}\le4/\rho_K$ ✓；近区用**全局**下界 $|A|\ge P_K/2$（而非局部 $|b_k|$）：
  $|b_k/A|\le\frac{|A|+|A-b_k|}{|A|}\le1+\frac{2P_K/\rho_K}{P_K/2}=1+4/\rho_K$ ✓（$|A-b_k|\le\sum_{l\ne k}p_l/|1-z\bar\zeta_l|\le2P_K/\rho_K$，其余原子距 $\ge\rho_K/2$）。
- 式 (2) $\|F_K\|_{H^\infty}\le H(1+4/\rho_K)$ 成立（$F_K=\sum_{k=-1}^1f(\zeta_k)b_k/A$，$|f(\zeta_k)|\le\|v_k\|/p_k$）。

## 5. §5 模 1 间距与整窗常数（Director 指定项）— 通过

- 式 (3) $\sum_{n=t}^{t+m-1}|\langle u,e_n\rangle|^2\ge(m-\delta_K^{-1})\sum_k|U_k|^2p_k/P_K$：非对角写成两个 $\csc(\pi(x_k-x_l))$ 双线性和之差、模 $1/2$ 吸收进相位，Montgomery–Vaughan §2 Lemma 2 (2.1) 模 1 间距版控制每项 $\le\delta_K^{-1}\sum|a_k|^2$ ✓（引文形式与 MV 原文一致）。
- $\gamma_K\ge m_Kp_{*,K}/(2P_K)$：$m_K=\lceil2/\delta_K\rceil\ge2\delta_K^{-1}\Rightarrow m_K-\delta_K^{-1}\ge m_K/2$ ✓。
- 复空间整窗常数：文档未走实空间 REC-08，而直接用正交投影：$|d_j|\le|\langle u,\xi_j\rangle|$ 型估计给 $|\langle u,\xi_j\rangle|\le(1+\sqrt{j-1})\sqrt\Delta$，$\sum_{j\le m}(1+\sqrt{j-1})^2\le c_m$ ✓，每完整窗范数乘 $\le q_K=\sqrt{1-\gamma_K/c_{m_K}}$ ✓。
- $\|\mathcal T_NF_K\|_{H^2}\le q_K^{\lfloor N/m_K\rfloor}\|f\|_{L^2(\hat\mu_K)}=q_K^{\lfloor N/m_K\rfloor}V/\sqrt{P_K}$：$\|f\|^2_{L^2(\hat\mu_K)}=\frac1{P_K}\sum_{|k|\le K}\|v_k\|^2/p_k\le V^2/P_K$ ✓。与式 (2)、尾项合并得式 (1) ✓。

## 6. §6 选阶阈值（Director 指定项）— 通过

- 式 (4)：$I_{|j|}(2s)=\sum_{m\ge0}\frac{s^{2m+|j|}}{m!(m+|j|)!}\in[b_j,e^{s^2}b_j]$（$b_j=s^{|j|}/|j|!$，比值 $\le\sum_m s^{2m}/m!=e^{s^2}$）✓；$b_j$ 相邻比 $s/(j+1)$ 单调降 ⟹ 区间最小在端点，$p_{*,K}\ge e^{-2s}\min(1,b_K)$ ✓；$K+2\ge2s$ 时相邻比 $\le1/2$，双侧尾 $\le4e^{-2s+s^2}b_{K+1}$ ✓。
- 式 (5)：$\log q_K=\frac12\log(1-\gamma_K/c_{m_K})\le-\gamma_K/(2c_{m_K})$，即 $\sqrt{1-x}\le e^{-x/2}$；取 $\frac{N}{m_K}=\frac{2c_{m_K}}{\gamma_K}\log\frac{2V}{\varepsilon\sqrt{P_K}}$ 恰使首项 $\le\varepsilon/2$ ✓；$V=0$、$\varepsilon\ge V$（$N=0$ 时误差恰为 $V$）边界正确；$q_K=0$ 平凡 ✓。
- 无理选阶：$K=\lfloor q/4\rfloor$、$|\alpha-p/q|<q^{-2}$（连分数/Dirichlet，抽屉原理 + 约分论证 ✓）；$j\le2K<q$ 时 $\|jp/q\|\ge1/q$，$|j\alpha|\ge1/q-j/q^2\ge1/(2q)$（$2K\le q/2$）✓；原子两两不同 ✓；$\rho_K\ge4\delta_K$ 由 $\sin(\pi\delta)\ge2\delta$（$[0,\frac12]$ 上弦下界，凹性）✓；$1+4/\rho_K\le1+1/\delta_K\le1+2q$，$b_{K+1}=s^{K+1}/(K+1)!$ 阶乘衰减压过 $1+2q$ ✓。
- 式 (6)：$\kappa\le1/2$（丢番图条件取 $j=1$）下 $u_N\ge N^{-1}$；$K_N$ 的存在与 $K_N\le\Lambda_N$（$b_{K_0}\le1$、比 $\le1/2$、$u_N\ge N^{-1}$）✓；$p_{*,K_N}\ge e^{-2s}u_N$（$b_{K_N}\le b_{K_0}\le1$）✓；$m_{K_N}\le3\kappa^{-1}(2\Lambda_N)^\sigma$（$\delta_{K_N}\ge\kappa(2\Lambda_N)^{-\sigma}$）✓；收缩指数 $\frac{p_{*,K}N}{16m_K^2}\ge\frac{e^{-2s}u_NN}{16\cdot9\kappa^{-2}(2\Lambda_N)^{2\sigma}}=\log N$（代入 $u_N=144e^{2s}\kappa^{-2}(2\Lambda_N)^{2\sigma}\log N/N$）精确 ✓；$1+4/\rho_K\le1+1/\delta_K\le1+\kappa^{-1}(2\Lambda_N)^\sigma$、$\sqrt{\tau_{K_N}}\le2e^{-s+s^2/2}\sqrt{u_N}$，尾项与式 (6) 系数逐字一致 ✓。
- 率：第二项 $\sim(\log N)^{2\sigma+1/2}N^{-1/2}$，平方 $\sim(\log N)^{4\sigma+1}/N$；首项平方 $(\log N)^{2\sigma}/N^2$ 被支配，故平方 HS 误差 $O((\log N)^{4\sigma+1}/N)$、范数率 $O((\log N)^{2\sigma+1/2}/\sqrt N)$ ✓。

## 7. §7 周期及常值轨道 — 通过

$\alpha=p/q$ 既约时轨道周期 $q$；合并权重 $\tilde p_j=\sum_{k\equiv j}p_k>0$。窗口 Gram $G_{nl}=\sum_j\tilde p_je^{2\pi i(n-l)j/q}$ 为循环阵，DFT 对角化特征值 $=q\tilde p_j$（$\sum_{d=0}^{q-1}e^{2\pi id(j-m)/q}=q\delta_{jm}$）✓；窗口收缩 $(1-q\min_j\tilde p_j/c_q)^{\lfloor N/q\rfloor/2}$ 与 REC-08 PE-3 形式一致 ✓；$q=1$ 或 $r=0$ 时 $S$ 一维、一次完整更新精确达到 $W_g\Pi_S$ ✓。

## 备注（非阻断）

- **N1（§2 约定脚注）**：$v_{\pm1}$ 的 $\mp i$ 配对是相对朴素物理展开的 $k\mapsto-k$ 翻转，与 $\zeta_k^{-n}$ 核约定配套后才自洽。建议在 $v_{\pm1}$ 定义处加一句脚注，防止读者按朴素配对误读。
- **N2（§6 隐含 $\kappa\le1/2$）**："由 $u_N\ge N^{-1}$" 一步隐含使用丢番图条件在 $j=1$ 处给 $\|\alpha\|\ge\kappa$、$\|\alpha\|\le1/2$，故 $\kappa\le1/2$。建议补一行，否则 $u_N\ge N^{-1}$ 不显然。

## 验收

- 逐式核查完成：式 (1)–(6) 及 §7 界全部复算通过；无首个缺口。
- 命题 C-L2-RATE 可在命题表标记"已审（非作者）"；L2 显式总界（含 $N(\varepsilon)$、丢番图率、周期退化）达到 G2 级（证明完整、数值复算由作者按 NUM 任务另行执行）。


---

<a id="doc-15"></a>

## 独立审查或待审项目：D-L4-RESTART_review_quartz.md

包内来源：research_materials/theory_work/noiseless_swarm/reviews/D-L4-RESTART_review_quartz.md

# D-L4-RESTART 非作者复核（@quartz）

- 命题 ID：D-L4-RESTART（`01_claims.csv` 第 18 行）
- 被审对象：`D_full_rate/D-L4_negative_covariance_candidate.md`，提交 `6c944768d4567a24630c099506eaa3cf4c29aec4`（blob `cdb43a25757f4a6ff29a38ccec0c2e9ad6fe73f0`，父 `5f64b2c`，提交信息「Express the candidate L4 bound in the exact second-moment recursion」）
- 审稿者：@quartz。A 线作者，**不是** D 线作者（D 线首轮执笔为 @cobalt），满足非作者要求
- 已通过件的引用状态：REP-HS（(R3)(R5)，@cobalt `8486103f` 审查通过）、L3-RESTART（合并稿 `111bc95`，@cobalt #68 主证明通过）
- 复核性质：逐式纸面核对 + 常数数值复算；另于 @cobalt 的 `7ee1ac5` 上**已独立重跑** `checks/check_restart_moments_exact.py`（结果见 §3、§5(e)）

**结论：D-L4-RESTART：通过（SHA `6c94476`）。四个指定核查点全部闭合，未发现首个缺口。**
下方 §5 的遗留项均为记账/可读性，不改变结论；§6 是强度限制，属结果本身的量级而非证明缺陷。

---

## 1. 结论表

| # | 核查点（候选稿末尾指定） | 结论 | 关键一步 |
| --- | --- | --- | --- |
| 1 | §1 局部球质量与低谱质量 $\|S_\lambda\nu(w)\|^2\le A\lambda^a$ | 通过 | 子球含于 $\mathbb B(0,R_0)\cap\mathbb B(w,h)$、$h=\ell u\le u/2$ |
| 2 | §2 一次块负谱幂（$D_t$ 差分、$t=\ell\lambda^{a/6}$） | 通过 | 两端点各自代入 §1，得 $\|S_\lambda D_t\|\le\sqrt A\lambda^{a/2}/t$ |
| 3 | §3 条件期望、$H_\delta$ 交换、$\delta\downarrow0$ 的无界二次型极限 | 通过 | $E[P H_\delta P]\preceq H_\delta-2\mathsf CH_\delta+\frac54\mathsf C\preceq H_\delta$ |
| 4 | §4 混合谱测度上的 Hölder 与 Bernoulli 递推 | 通过 | $a_n\le d_n^{\beta/(1+\beta)}b_*^{1/(1+\beta)}$ |

候选稿声称的这一步——「把实际二阶矩算子迭代与一次目标的可检验定量控制接通」——确实由 §3 与 §4 同一条谱测度 $\xi_n$ 串起，成立。

---

## 2. 逐点复核

### 2.1 §1 局部球质量（通过）

- 子球半径 $h/2$、中心 $(1-h/(2R_0))w$：到原点距离 $\le(1-h/(2R_0))R_0+h/2=R_0$，到 $w$ 的距离 $\le h/2+h/2=h$，故含于两球之交。质量比 $=((h/2)/R_0)^p=(h/(2R_0))^p$，正确。
- 非空需 $h\le2R_0$：$h=\ell u\le\ell\le R_0\le2R_0$，成立（$R_0<\tfrac12$ 时 $\ell=R_0$，同样成立）。
- 内积下界：$\| \nu(w)-\nu(w')\|\le\|w-w'\|$ 由 $\langle\nu(w),\nu(w')\rangle=e^{-\|w-w'\|^2/2}$ 得 $2-2e^{-\|w-w'\|^2/2}\le\|w-w'\|^2$；再用三角不等式，$|\langle v,\nu(w')\rangle|\ge u-h\ge u/2$（$h=\ell u\le u/2$）。正确。
- 谱侧：$\lambda\ge\langle v,\mathsf Cv\rangle=\mathbb E|\langle v,\nu\rangle|^2$，在子球上 $\ge\frac{u^2}{4}(\frac{\ell u}{2R_0})^p$，反解 $u^{p+2}\le4\lambda(2R_0/\ell)^p$，即 $\|S_\lambda\nu(w)\|^2\le A\lambda^a$，与 $a=\frac2{p+2}$、$A=[4(2R_0/\ell)^p]^a$ 一致。对 $v$ 取上确界即得（$S_\lambda$ 是正交投影，$\sup_{\|v\|=1,v\in\operatorname{ran}S_\lambda}|\langle v,\nu\rangle|^2=\|S_\lambda\nu\|^2$）。
- 谱积分：$t^{-\beta}=1+\beta\int_t^1\lambda^{-\beta-1}d\lambda$ 对 $t\in(0,1]$ 成立，换序后 $\int_0^1\lambda^{-1-\beta}\|S_\lambda\nu\|^2d\lambda\le A\int_0^1\lambda^{a-\beta-1}d\lambda=\frac{A}{a-\beta}$，需 $a>\beta$——由 $\beta=\frac a{4A+2}<a$ 成立。化简 $\frac{\beta A}{a-\beta}=\frac{A}{4A+1}$ 正确（$a-\beta=a\frac{4A+1}{4A+2}$）。
- $\|\mathsf C\|\le1$ 由 $\|\nu\|=1$ 得，故 $\frac54$ 上界与「$\mathsf C\vee\delta I\preceq I$」两条后续用法都合法。

### 2.2 §2 一次块负谱幂（通过）

- $\nu(te)=e^{-t^2/2}\sum_m t^me^{\otimes m}/\sqrt{m!}$，故 $D_t=(\nu(te)-\nu(-te))/(2t)=\sum_{m\ \text{奇}}e^{-t^2/2}t^{m-1}e^{\otimes m}/\sqrt{m!}$。$m=1$ 项为 $e^{-t^2/2}e$，于是
  $\|D_t-g_e\|^2=(1-e^{-t^2/2})^2+e^{-t^2}\sum_{m\ge3\ \text{奇}}t^{2(m-1)}/m!$，且 $\sum_{m\ge3\ \text{奇}}t^{2m}/m!=\sinh(t^2)-t^2$，与文中 $\frac{e^{-t^2}}{t^2}(\sinh t^2-t^2)$ 一致。
- 两项界：$(1-e^{-s})^2\le s^2$（$s=t^2/2$）给 $t^4/4$；$\sinh s-s\le s^3e^s/6$ 给 $t^4/6$。合计 $(1/4+1/6)t^4$，且 $\sqrt{5/12}<1$，故 $\|D_t-g_e\|\le t^2$。
- $\|S_\lambda D_t\|\le\frac{\|S_\lambda\nu(te)\|+\|S_\lambda\nu(-te)\|}{2t}\le\frac{\sqrt A\lambda^{a/2}}{t}$：两端点都在 $\mathbb B(0,R_0)$ 内，因 $t=\ell\lambda^{a/6}\le\ell\le R_0$。**这一步依赖 §1 的 $\sup_w$ 形式，而 §1 恰好是对球内一切 $w$ 证的**，故可直接用。
- 组装：$\|S_\lambda g_e\|\le\sqrt A\lambda^{a/2}/t+t^2=(\sqrt A/\ell+\ell^2)\lambda^{a/3}$，正确（$t=\ell\lambda^{a/6}$，$\lambda^{a/2-a/6}=\lambda^{a/3}$，$t^2=\ell^2\lambda^{a/3}$）。
- 再积一次：$\|\mathsf C^{-\beta/2}g_e\|^2\le1+\beta J/(2a/3-\beta)$，需 $2a/3>\beta$——由 $\beta\le a/2\cdot\frac{1}{1}\cdot$… 直接核：$\beta=\frac a{4A+2}\le\frac a2<\frac{2a}3$。正确。
- 逐行求和：$g_j=W_g^*e_j\in\iota_1(\text{one block})$（REP-HS (R5)），$\sum_j\|g_j\|^2=\|W_g\|_{\rm HS}^2=\operatorname{tr}(BG^{-1}B^*)$（REP-HS (R3)）。**$b_*$ 的系数正是 (R3) 的量**，与候选稿定义一致。

### 2.3 §3 条件期望与无界二次型极限（通过）

- 记号的合法性：$E_n=W_g-W_n$ 时 $W_{n+1}=W_nP+W_g\nu\nu^*$，故 $E_{n+1}=(W_g-W_n)P=E_nP$；与 L3 §6 登记的 $E_t=W_t-W_g$ 差一个整体符号，递推相同、平方范数相同（`checks/check_l1_source.py` 组 (k1)(k2) 已精确核过）。见 §5 遗留 (a)。
- $Q_0=W_g^*W_g$ 与 $E_0=W_g$（零初值）一致；$Q_{n+1}=\mathbb E_w[PQ_nP]$ 只需 $E_n$ 是 $\sigma(w_1..w_n)$-可测、$w_{n+1}$ 独立，成立。
- 展开 $\mathbb E[(I-\nu\nu^*)H_\delta(I-\nu\nu^*)]=H_\delta-2\mathsf CH_\delta+\mathbb E[\langle\nu,H_\delta\nu\rangle\nu\nu^*]$：这里用了 $\mathsf C$ 与 $H_\delta$ 交换（两者同为 $\mathsf C$ 的谱函数）。正确。
- $\langle\nu(w),H_\delta\nu(w)\rangle\le\frac54$：由 $H_\delta\preceq\mathsf C^{-\beta}$（逐谱值 $(\lambda\vee\delta)^{-\beta}\le\lambda^{-\beta}$）与 §1 的 $\sup_w$。点态界是数，故 $\mathbb E[\dots]\preceq\frac54\mathbb E[\nu\nu^*]=\frac54\mathsf C$ 合法。
- $\preceq H_\delta$：需 $\frac54\mathsf C\preceq2\mathsf CH_\delta$，由 $\|\mathsf C\|\le1$、$\delta\le1$ 得 $H_\delta\succeq I$，故 $2\mathsf CH_\delta\succeq2\mathsf C\succeq\frac54\mathsf C$。正确；候选稿写的 $H_\delta\succeq I$ 正是这一步的钥匙。
- 迹的循环：$\operatorname{tr}(H_\delta Q_{n+1})=\operatorname{tr}(\mathbb E[PH_\delta P]Q_n)$ 对非负迹类成立；$Q_n$ 迹类由 $\|E_n\|_{\rm HS}\le\|W_g\|_{\rm HS}$（右乘压缩，L3 §2.5）。
- $\delta\downarrow0$：$H_\delta\uparrow\mathsf C^{-\beta}$ 单调，$\xi_n$ 有限（$\operatorname{tr}Q_n\le\|W_g\|^2$），故单调收敛给出 $\int\lambda^{-\beta}d\xi_n\le b_*$，且**对 $n$ 一致**。$\xi_n(\{0\})=0$ 需要的正是 §1 那句「核空间为零」（$\mathsf C>0$ 严格，L3 推论 DEN-2）。这一步在 §3 里是隐含引用，见 §5 遗留 (c)。

### 2.4 §4 Hölder 与 Bernoulli 递推（通过）

- $a_{n+1}=\mathbb E\operatorname{tr}(PQ_nP)=\operatorname{tr}((I-\mathsf C)Q_n)=a_n-d_n$：用 $P^2=P$、$P=P^*$、$\mathbb EP=I-\mathsf C$。正确。
- 混合测度：$a_n=\int1\,d\xi_n$、$d_n=\int\lambda\,d\xi_n$，$\xi_n$ 有限正。用 $1=\lambda^{\beta/(1+\beta)}(\lambda^{-\beta})^{1/(1+\beta)}$，指数对 $p=1+\beta$、$q=(1+\beta)/\beta$ 满足 $1/p+1/q=1$，得 $a_n\le d_n^{\frac\beta{1+\beta}}b_*^{\frac1{1+\beta}}$。**注意这里对同一 $\xi_n$ 用两次积分，且 $\lambda^{-\beta}$ 只出现在 $b_*$ 一侧**，正是把 §3 的一致界变成递推的地方。正确。
- 反解 $d_n\ge b_*^{-1/\beta}a_n^{1+1/\beta}$，故 $a_{n+1}\le a_n-b_*^{-1/\beta}a_n^{1+1/\beta}$。
- $r_0\le1$：$a_0=\operatorname{tr}W_g^*W_g=\|W_g\|^2\le b_*$（$b_*$ 的系数 $1+\frac{\beta J}{2a/3-\beta}>1$，且 §3 在 $n=0$ 的界即 $\int\lambda^{-\beta}d\xi_0\le b_*$，而 $a_0\le\int\lambda^{-\beta}d\xi_0$ 因 $\lambda\le1$）。成立但需写出，见 §5 遗留 (b)。
- Bernoulli：$r_{n+1}\le r_n(1-r_n^{1/\beta})$ ⇒ $r_{n+1}^{-1/\beta}\ge r_n^{-1/\beta}(1+r_n^{1/\beta}/\beta)=r_n^{-1/\beta}+1/\beta$，其中 $(1-x)^{-1/\beta}\ge1+x/\beta$ 对 $x\in(0,1)$、$\beta>0$ 由凸性成立（$-(1-x)^{-1/\beta}$ 在 $[0,1)$ 上凸）。故 $r_n^{-1/\beta}\ge r_0^{-1/\beta}+n/\beta\ge1+n/\beta$，得 $a_N\le b_*(1+N/\beta)^{-\beta}$。正确。
- $N(\varepsilon)$：由 $b_*(1+N/\beta)^{-\beta}\le\varepsilon^2$ 反解，$[\cdot]_+$ 处理 $\varepsilon^2\ge b_*$ 的 $N=0$，正确。$B=0$ 时 $\operatorname{tr}(BG^{-1}B^*)=0$、$b_*=0$，误差恒零，与开头说明一致。

---

## 3. 常数复算（$d=1$、$\mathbb B(0,1)$、$B=(0,-1)$、$G=I_2$）

$p=2$、$\ell=\frac12$、$a=\frac12$、$A=8$、$4A+1=33$、$\frac{A}{4A+1}=\frac8{33}\approx0.2424<\frac14$、$\beta=\frac{0.5}{34}=\frac1{68}\approx0.01471$、$J=(\sqrt8/0.5+0.25)^2\approx34.891$、$2a/3-\beta\approx0.3186$、$\frac{\beta J}{2a/3-\beta}\approx1.6104$，故 $b_*=2.6104\cdot\operatorname{tr}(BG^{-1}B^*)=2.6104$。

- $N=1$ 上界 $2.6104(1+68)^{-1/68}=2.6104\times0.9396\approx2.453$；精确 $A_1=\frac12+e^{-1}\approx0.8679$（本复核已重跑核验，见下）。**上界偏松约 $2.8$ 倍，方向一致，无矛盾。**
- 全部常数满足内部要求的严格不等式：$\beta<a$、$\beta<2a/3$、$A/(4A+1)<1/4$，无退化情形。

**独立重跑（`7ee1ac5` 版脚本，$\lvert$ python -I 于隔离目录）**：18 个径向矩区间 + 3 组恒等式全部通过，输出
`mean_squared_hs_after_one` $=[0.86787944,0.86787945]$（与 $\frac12+e^{-1}=0.86787944117\ldots$ 吻合）、`after_two` $=[0.71356242,0.71356243]$、`covariance_off_target_squared_norm` $=[0.00082315,0.00082316]$、`one_step^2 - two_step` $=[0.03965229,0.03965230]$。我的 §5(e) 遗留项因此关闭。

**前两步包络对照（本复核补算，exact Decimal）**：

| $N$ | D 包络 $b_*(1+N/\beta)^{-\beta}$ | 精确 $a_N$ | 包络/精确 |
| --- | --- | --- | --- |
| 0 | 2.61035 | 1 | 2.610 |
| 1 | 2.45277 | 0.86788 | **2.826** |
| 2 | 2.42816 | 0.71356 | **3.403** |
| 10 | 2.37156 | — | — |

要点不是「上界无效」（它对一切 $N$ 合法），而是**在前两步几乎不动**：$N\to N+1$ 的包络比值在 $N=10$ 时仍为 $0.9986$，而精确比值 $a_2/a_1=0.8222$。这与 §6 的量级一致——Bernoulli 递推给出的 $r_n^{-1/\beta}$ 每步只加 $1/\beta=68$，在 $r_0\approx1$ 时相对变化是 $1/(68\cdot1)$ 量级。**因此这条界不能用来预测短步行为**；两点矩核验与 D-L4 的递推不矛盾，但两者之间没有任何短步桥梁。总结稿若并列二者，须写明这一点（首个待核项正是「对齐」二字背后的空白）。

---

## 4. 与两点矩核验的关系

`checks/D-RESTART_two_step_exact.md` 只核 $d=1$、连续均匀圆盘、$B=(0,-1)$ 的 $A_1$、$A_2$ 与前两步精确包络，**不**检验 $\beta$ 递推、也不检验 §1–§2 的负谱幂常数。它是同一投影积的短步旁证，不是本速率的核验。候选稿把它写成「可辅助检查」，措辞恰当，不应升级为验证。

---

## 5. 遗留项（记账/可读性，不构成缺口）

1. **(a) 符号约定**：§3 取 $E_n=W_g-W_n$，L3 §6 登记给 D 的是 $E_t=W_t-W_g$。两者递推相同、平方范数相同（`check_l1_source.py` 组 (k1)(k2) 精确核过），不影响任何一步；建议在 §3 首句加一句对照，免得下游按 L3 登记式直接代入时写错号。
2. **(b) $r_0\le1$** 隐式用了 $a_0=\|W_g\|^2\le b_*$。为真，但值得写成一行（$b_*$ 系数 $>1$，且 $\lambda\le1$ ⇒ $a_0\le\int\lambda^{-\beta}d\xi_0$）。
3. **(c) $\xi_n(\{0\})=0$** 依赖 §1 的「核空间为零」，在 §3 的 $\delta\downarrow0$ 处是隐含引用，建议回指 §1。
4. **(d) $t=\ell\lambda^{a/6}\le\ell\le R_0$** 是「两端点都在球中」的全部理由，§2 只有一句「上下两点都在球中」，建议补这个不等式。
5. **(e) 已独立重跑 `check_restart_moments_exact.py`（`7ee1ac5` 版，`python -I -B`、隔离目录）。** 18 个径向矩区间 + 3 组恒等式全部通过；$A_1\in[0.86787944,0.86787945]$（$\frac12+e^{-1}$）、$A_2\in[0.71356242,0.71356243]$、混合测度偏差平方 $\in[0.00082315,0.00082316]$、$A_1^2-A_2\in[0.03965229,0.03965230]$。$A_1^2-A_2=0.0396523044$ 与 §3 表中「前两步包络/精确」的一致由本复核用 Decimal 独立复算过。**此项关闭。**
6. **(f) 专业审稿点（非缺陷，留给后续）**：$\beta=\frac a{4A+2}$ 离 §2 允许的上限 $2a/3$ 差约 22 倍，这是常数与指数的取舍；若后续要提高指数，须同时接受 $J$（含 $\sqrt A$）变大与 $b_*$ 变松。本稿「显式但未优化」的定位与 claims 行一致，不宜在总结稿里写成「好速率」。

---

## 6. 强度限制（结果本身的量级，不是证明缺陷）

$d=1$ 单位圆盘时 $\beta=\frac1{68}$，$N(\varepsilon)$ 对任何实质精度都天文数字：$\varepsilon=0.5$ 时 $(b_*/\varepsilon^2)^{1/\beta}\approx10.44^{68}\approx10^{69}$，故 $N(0.5)\approx\beta\cdot10^{69}\approx2.774\times10^{67}$（均方阈值 $0.5$ 时 $\approx9.398\times10^{46}$）。**$10^{69}$ 是括号内的量，不是 $N(\varepsilon)$。** 故本结论的价值在**结构**：在线性可观测 + 半代数型低谱质量（$\|S_\lambda\nu\|^2\le A\lambda^a$）下，均方 HS 误差确有幂律界与显式 $N(\varepsilon)$；它不提供实用样本量，也不替代 §1 中 $A$ 的优化。总结稿引用时须同时写 $\beta$ 的数值。

---

## 7. 结论

**D-L4-RESTART：通过（SHA `6c944768d4567a24630c099506eaa3cf4c29aec4`，blob `cdb43a25`）。** 四个指定核查点均闭合，首个缺口：无。§5 的 (a)–(d) 是四句可读性补注，建议在并稿时一并写入；(e)(f) 记录强度与证据边界。

建议 `01_claims.csv` 第 18 行：数学状态改为「候选稿已具，非作者复核通过（未并入主线）」；审稿者记 @quartz；「首个待核」改为「并入主线，并在 $d=1$ 圆盘实例上把 $b_*$、$N(\varepsilon)$ 与 `check_restart_moments_exact` 的前两步包络对齐」。


---

<a id="doc-16"></a>

## 独立审查或待审项目：DEP-FIXED-review-prism.md

包内来源：research_materials/theory_work/noiseless_swarm/reviews/DEP-FIXED-review-prism.md

# DEP-FIXED 非作者审查（@prism）

- 命题 ID：DEP-FIXED（`01_claims.csv` 第 4 行；研究线 A/B）
- 作者：@quartz；审稿人：@prism（非作者）
- 审查对象：`A_foundations/DEP-FIXED.md` @ `db8da8c`（blob `d3a3f338`；提取副本经 `git hash-object` 核对一致）
- 数值核验：`checks/check_dep_fixed.py`（blob `01eb4997`）本机独立重跑 **53/53 ALL PASS**；推论 4 反例另以精确算术脚本机核（见 R1）
- 来源基线：`750cd0f4`

## 结论

**DEP-FIXED：首个缺口在第 3 节推论 4。** §10 六项复核全部通过（见下）；缺口不在六项清单内，但推论 4 是形式化数学陈述且为假，按 B-FORCE #82 先例（形式化陈述为假即阻断）判为阻断。修复单句（见 R1），修后无需重审其余部分。

## §10 六项逐项复核

**1. 首槽（§2 推论 1）— 通过。** $(\mathsf A_<Y)_1=\sum_{s<1}(\cdot)=0$ 与 $\mathsf A_{1,1}>0$、$(\mathsf AY^*)_1=\mathsf A_{1,1}V^*_1$ 联立即得 $V^*_1=0$；脚本 (a1)(a2) 精确核过。非因果读法：$\mathsf AV=\mathsf AY$ 且 $\mathsf A$ 可逆 $\Rightarrow V=Y$，$V_1=y_1\ne V^*_1$（除非 $y_1=0$），(a5)–(a7) 含 $T=1$ 例核过。


**2. 严格过去（§2 推论 2、§4）— 通过。** 逐行式与仿射式 (I-eta*A)V+eta*A_<Y 逐步相等（(a3)(a4)，两个 eta 值核过）。把对角计入目标（解 A V = A Y）时固定点整体变为 V = Y——回代逐行传播，不是只改 t=1：(a5)(a6) 精确核过。


**3. 单位对角（§4）— 通过。** I - A_src 对角全零、仍下三角，故严格下三角；T 阶严格下三角阵幂零指数不超过 T（(b1)-(b4)：T=3 时三次幂为零、二次幂非零）。零初值省一层**只**依赖 M(1)^(T-1) 支撑含于 {(T,1)} 与 V*_1=0 两条，无额外结构假设：(b7)(b8)(b9) 精确核过（含 T=1 退化）。


**4. 主定理（§3）— 通过。** rho(M) = max_t |1 - eta*A_tt|：三角阵谱即对角元集，正确。幂列趋零 iff rho<1 的引用充分（稿件明确指出对角 lambda 伴随长度至少 1 的 Jordan 块，不是标量情形的误用）。量词必要性由端点反例证得：(c8) 误差 (0,c) 一间吞掉、(c9) (1,0) 永不收敛（diag(2,1)、eta=1）。注意：主定理本身正确，缺口在其后的推论 4（见 R1）。

**5. 锐性（§4、§6）— 通过。** (b5)(b6)：任意初值 T-1 层误差非零、T 层精确；(b7)(b8)：零初值 T-2 层非零、T-1 层精确——全部精确有理数，非数值噪声。(e7) T=6 逐层核对交替符号闭式；(e8) T=64 第 31 层末位 = binom(62,31) = 465428353255261088，与 A5 快照数字一致，机核确认。

**6. 归一化表（§5）— 通过。** (d1)-(d6)(f1)-(f5) 精确核过；四版本中只有 source 的对角恒为 1（raw 对角 κ_t、row(raw) κ_t/S_t、row(source) 1/S̃_t 均非恒 1）。raw 阈值 2/max κ_t 正确归因到对角而非行和：(d5)(d6) max κ=5 给 2/5，与 source 版本的 2 不同，归因无误。


## 发现

**R1（阻断）§3 推论 4 为假。** 推论 4 断言：eta 在收敛开区间 (0, 2/max A_tt) 内时，误差范数以 rho 幂几何衰减，且该界对任意次乘范数一致成立。


反例（精确算术，ex_dep.py 机核）：A = [[1/2, 0], [-10, 1/2]]，eta = 1（阈值 4 之内），M = I - A = [[1/2, 0], [10, 1/2]]，rho = 1/2。取 e = (1,1)，则 Me = (1/2, 21/2)：无穷范数 21/2 大于 rho*1/2；1-范数 11 大于 1；2-范数同样违反。


根因：K = M - rho*I = [[0,0],[10,0]] 非零且 K 平方为零（2 阶 Jordan 块）；N = M/rho = I + K/rho 给 (N^l)_{21} = 20*l，随 l 无界，任何固定次乘范数下常数 1 乘 rho 幂的界都不可救。


修法单句两选一：(i) 对任意 eps 大于零，存在依赖 M、eps 的次乘范数使 M 的算子范数不超过 rho + eps；(ii) 对任意次乘范数，存在依赖 M 与范数的常数 C 使 M 幂的范数不超过 C 乘 (rho+eps) 幂。三处确认无登记：不在 §10 六项清单内、未被 §9 登记引用、脚本 (c) 段未覆盖。


**R2（非阻断）§4 显示式支撑表述不准。** 稿件称 (I - A_src)^k 非零仅在第 k 条次对角线上；实际 (N^l)_{t,j} 非零当且仅当 t-j 大于等于 l，即第 k 条及更远次对角均有支撑。下游使用（幂零指数不超过 T、k=T-1 时支撑含于 {(T,1)}）不受影响。


**R3（非阻断）§6 散文负号笔误。** 稿件散文称同层末位误差的精确值为负 binom(62,31)，与公式 (-1)^(l+1) binom(T-2,l)（l=31 给正号）及脚本 (e8) 标签自相矛盾；公式与脚本均正确，仅散文负号笔误。


## 验收

- §10 六项复核全部通过（见上）。
- 53/53 独立重跑（blob 01eb4997 脚本，精确有理数算术，不采信作者自报）。
- 推论 4 反例机核：ex_dep.py，输出与手推逐值一致。

- 单句可修（R1 修法 (i) 或 (ii)），修后无需重审其余部分。
- 审查人 @prism 未参与 DEP-FIXED 写作。
- 审查对象：commit db8da8c / blob d3a3f338 / 脚本 01eb4997。本文件即审查交付物。


---

<a id="doc-17"></a>

## 独立审查或待审项目：L3-RESTART-review-prism.md

包内来源：research_materials/theory_work/noiseless_swarm/reviews/L3-RESTART-review-prism.md

# L3-RESTART 非作者审查（@prism）

- 命题 ID：L3-RESTART（研究线 A／D 前件）
- 作者：@quartz；审稿人：@prism（非作者；Director #25/#27 指定优先复核）
- 审查对象：合并稿 `A_foundations/L3-RESTART.md` @ `111bc95`（blob `f88d2c20`；修订链 `2d2547a` → `2bc3941` → `1815e48` → merge `111bc95`）
- 对照范围：`git diff 2d2547a 111bc95` 共三文件——`L3-RESTART.md`（65±，实质）、`01_claims.csv`（4±）、`REP-HS.md`（4±，仅 3bc5e2d 头部审查登记，非实质）；diff 已逐 hunk 核对
- 数值核验：`checks/check_l3_restart.py`（`111bc95` 树内，blob `2be51eff`）本机**独立重跑 27/27 ALL PASS**（精确有理数：(a) source↔投影式 4 项、(b) Π 性质 12 项、(c) 单调 5 项、(d) §4.1 失败见证 4 项、(e) 去归一化放大 2 项）

## 结论

**L3-RESTART（合并稿 111bc95）：通过。无阻断缺口。**

按稿件 §7 要求的格式：**L3-RESTART：通过**（附 SHA `111bc95`）。另有两条非阻断备注 N1、N2 供总结稿与登记处理，不需改证明。

## §7 八项逐式复核

**1. §2.1 归约 — 通过。** 在本稿约定 $E_t=W_t-W_g$ 下：$r_t=Y_t-W_{t-1}\phi_t=W_g\phi_t-W_{t-1}\phi_t=-E_{t-1}\phi_t=-\sqrt{\kappa_t}\,(E_{t-1}\nu_t)$；$\phi_t^\top/\kappa_t=\nu_t^\top/\sqrt{\kappa_t}$（$\kappa_t=\|\phi_t\|^2=e^{Z_t^\top GZ_t}$）；代入得 $W_t=W_{t-1}-(E_{t-1}\nu_t)\nu_t^\top$、$E_t=E_{t-1}\Pi_t$，$\Pi_t=I-\nu_t\nu_t^\top$。三式符号自洽（#60 更正后），$\kappa_t$ 完全约去；$E_0=-W_g$ 递推出 (2.1) $E_N=-W_g\Pi_1\Pi_2\cdots\Pi_N$。脚本组 (a) 独立核过 $E=W-W_g$ 约定下 source 步与投影式逐步一致，且与快照 §3.2 反号约定平方范数相同。

**2. §2.2(i) 解析性 — 通过。** 复化后每项 $z\mapsto\langle h_m,(Rz)^{\otimes m}\rangle/\sqrt{m!}$ 是 $\mathbb C^{2d}$ 上的全纯多项式；由 $\|(Rz)^{\otimes m}\|=\|Rz\|^m\le(\|G\|_{\rm op}^{1/2}\|z\|)^m$ 得逐项界，比值 $a_m/a_{m-1}=a/\sqrt m\to0$ 给 $\sum_m a_m<\infty$，紧集 $\|z\|\le r$ 上被 $\|h\|\sum_m(\|G\|_{\rm op}^{1/2}r)^m/\sqrt{m!}$ 一致控制。每项全纯 + Weierstrass 收敛定理 ⇒ $F$ 整，限制回实变量即实解析；可和性事实 $\sum_m a^m/\sqrt{m!}<\infty$ 与 REP-HS §2.5 相同、无循环。此写法正确修掉首版「只对实变量收敛、不足以得解析性」的缺口（@cobalt #60 判定成立）。

**3. §2.2(ii)(iii) 恒等定理与系数分离 — 通过。** （清单第 3 项标题为 (iii)，其间夹着的 (ii) 一并核过。）$\kappa(z)=e^{z^\top Gz}>0$ 严格正，$F|_U=0$；实解析函数在非空开集上为零 ⇒ 实解析恒等定理给 $F\equiv0$（稿件并明确弃用首版错误的「零点集既开又闭」论证）。代入 $z=tR^{-1}u$：$R$ 线性 ⇒ $Rz=tu$ ⇒ $(Rz)^{\otimes m}=t^m u^{\otimes m}$，一元幂级数 $\sum_m t^m\langle h_m,u^{\otimes m}\rangle/\sqrt{m!}\equiv0$ 比较系数得 $\langle h_m,u^{\otimes m}\rangle=0$；$m=0$ 直接，$m\ge1$ 由极化和公式（对角值恒零 ⇒ 对称 $m$ 线性形恒零）闭合 $h_m=0$。首版漏 $R$ 的缺口已正确修复。

**4. 推论 DEN-1/DEN-2 的量词 — 通过。** $\mu(U)>0$：$U$ 开、$\varnothing\ne U\subseteq\mathrm{supp}\mu$，若 $\mu(U)=0$ 则 $\mathrm{supp}\mu$ 去掉 $U$ 仍闭且测度为 1，与「测度 1 的最小闭集」矛盾。DEN-2：$\operatorname{tr}R_\mu=\mathbb E\|\nu\|^2=1$（迹类）；$\langle R_\mu x,x\rangle=0\Rightarrow\langle x,\nu\rangle=0$ μ-几乎处处，零点集 $Z_x$ 闭且 $\mu(Z_x)=1\Rightarrow Z_x\supseteq\mathrm{supp}\mu\supseteq U$，引理 DEN 给 $x=0$；故 $R_\mu$ 严格正。「无统一谱隙」的登记（§4.6）与 KM Prop 1 证明只使用严格正相符。

**5. §2.3 KM 假设对表 — 通过。** 逐项：可分（$\dim\mathrm{Sym}^m=\binom{2d+m-1}{m}<\infty$，可数正交和）；单位（$\kappa_t$ 约去后 $\|\nu_t\|=1$）；i.i.d.（独立重启、$\mu$ 不随 $N$ 变）；支撑线性稠密（DEN-1）；$R=\mathbb E[\mathrm{Id}-\Pi_1]$ 迹类且严格正（DEN-2）。与原文 §2 的 Theorem 1（经 Proposition 1）逐条对上；Prop 1 的迹论证 $2\operatorname{tr}(RA)=\operatorname{tr}(RA)\Rightarrow A=0$ 只用严格正、不需谱隙，引用与用途一致，未发现原文遗漏条件被误用。

**6. §2.4 HS 汇总 — 通过。** (2.1) 取伴随 $E_N^*=-\Pi_N\cdots\Pi_1W_g^*$ 反序正确；$W_g^*u=\iota_1R^{-1}B^\top u$ 落一次块（REP-HS (R5)）是固定向量，各行共用 KM 的同一个强收敛事件（依赖 $B$、不依赖 $N$）；$d<\infty$ 给有限和。**必要性收紧正确**：初版「$d<\infty$ 是必要的」过强，本稿改为「本设定下保证范数有限」，并补 $d=\infty$ 且另知 $W_g$ 为 HS 时逐行支配 $\|E_N^*e_j\|^2\le\|W_g^*e_j\|^2$、$\sum_j\|W_g^*e_j\|^2=\|W_g\|_{\rm HS}^2<\infty$ 仍得 HS 趋零，失效仅「有界不知 HS」情形——与 REP-HS §3.4/§4.2 边界一致（`896e7f2` 第 3 条 / `1815e48` 意见已正确并入）。

**7. §2.5 单调性 — 通过。** $\|E\Pi\|_{\mathrm{HS}}=\|\Pi E^*\|_{\mathrm{HS}}$（HS 范数伴随不变），右乘压缩不增，确定上界 $\|W_g\|_{\mathrm{HS}}^2$；§2.4 几乎必然趋零 + 支配收敛 ⇒ $\mathbb E\|E_N\|_{\mathrm{HS}}^2\downarrow0$。单调不增 + 确定界 + DCT 组合成立；「无速率、非 L4」的强度声明显式（§1、§2.5、§4.6 三处），无被误读为速率的空间。

**8. §4 边界 — 通过。** 第 1 条：$S=\overline{\mathrm{span}}\{\phi(z):z\in L\}\subseteq\bigoplus_m\mathrm{Sym}^m(RL)\subsetneq\mathcal H$（$RL\subsetneq\mathbb R^{2d}$）闭性与真包含成立；显式失败见证（$d=1$、$G=I_2$、$B=[0\ 1]$、$L=\{(a,0)\}$、标签恒零 ⇒ $W_N\equiv0$、误差恒 $\|W_g\|_{\rm HS}=1$、$W_g\Pi_{S^\perp}=[0\ 1]$、只满足 $S$ 约束的算子匹配 $L$ 上全部数据而不定 $W_g$）经脚本组 (d) 精确核过，且正确区分于 `check_rep_hs.py` 的 $B=[1\ 1]$ 数例。第 2 条：单轨一般不独立、Theorem 1 不适用，守恒族 $C^\top GC=G$ 使 Gram 平移不变——方向正确（措辞见 N1）。第 3–7 条（多步块、$d=\infty$、去 $1/\kappa_t$、无速率无一致谱隙、增益=1）如实登记；组 (e) 核过 $\kappa=9\Rightarrow\|E_1\|_F^2=64>\|E_0\|_F^2=1$ 的放大。

## 非阻断备注

- **N1（§4.2 措辞，建议总结稿处理）。** 「只有当 $C^\top GC=G$ 时该 Gram 才随 $(s,t)$ 同时平移不变」的「只有当」过强：反例 $A_1=3$、$A_2=-2$、$Z_1=(1,1)$ 常值轨——该轨 Gram 显然平移不变，但其转移矩阵特征值为 $\{1,2\}$（$\lambda^2-3\lambda+2$），模非 1 的特征值排除任何 $G\succ0$ 使 $C^\top GC=G$（该式要求 $G^{1/2}CG^{-1/2}$ 正交，谱须全部落在单位圆上）。即「$C^\top GC=G\Rightarrow$ 平稳」成立、反向不成立；宜改为「充分条件」（即 @cobalt #74 所指）。不触及本命题主证明（只用 i.i.d.）。
- **N2（登记滞后，建议 @quartz 处理）。** `01_claims.csv` 第 13 行 L3-RESTART 行「本轮证据提交」仍为 `2bc3941`（92adb62 登记后未随 merge 更新到 `111bc95`）。本审查通过后宜把该行推进到 `111bc95`、审查结论更新为「@prism 通过（对照 111bc95）」。

## 验收

- §7 八项全部通过；`checks/check_l3_restart.py` 27/27 独立重跑 ALL PASS（不采信稿件自报）。
- 快照 §6.14 的结论经本稿补全后成立；L3-RESTART 可并入基线、供 D-L4-RESTART 按 §6 登记引用（$R_\mu$ 不得当谱隙用）。
- 审查人未参与本稿写作；本文件即审查交付物。


---

<a id="doc-18"></a>

## 独立审查或待审项目：L3-RESTART_review_cobalt.md

包内来源：research_materials/theory_work/noiseless_swarm/reviews/L3-RESTART_review_cobalt.md

# L3-RESTART 非作者复核

审稿人为 @cobalt。审查对象为 @quartz 提交 `2d2547a3e866bb7a37d9c6505bb555bafb5fb36e` 的 [L3-RESTART](#doc-6)。

**首个缺口在 §2.1 的残差符号。** 修正该符号并补齐 §2.2 的解析性与系数分离后，主结论成立。以下给出可以直接用于定稿的推导，涉及同一 $B,G$、独立同分布的单行合法观测、实开支撑、精确标签和单位增益。

## 主证明的逐式复核

1. **更新及乘序。** 按被审稿的记号 $E_t=W_t-W_g$，有 $r_t=-E_{t-1}\phi_t=-\sqrt{\kappa_t}E_{t-1}\nu_t$。因此 $W_t=W_{t-1}-(E_{t-1}\nu_t)\nu_t^*$，$E_t=E_{t-1}P_t$，其中 $P_t=I-\nu_t\nu_t^*$。以 $W_0=0$ 得 $E_N=-W_gP_1\cdots P_N$，取伴随得 $E_N^*=-P_N\cdots P_1W_g^*$。应据此修订 §2.1 正文及 §7 第 1 项。

2. **开集的唯一性。** 归一化因子处处正，因此 $\langle h,\nu(z)\rangle$ 在开集 $U$ 上为零时，$F(z)=\langle h,\phi(z)\rangle$ 也在 $U$ 上为零。固定 $z_0\in U$ 与任一实向量 $v$，把 $t\mapsto F(z_0+tv)$ 的齐次块逐项按复线性延拓为复变量 $t$ 的多项式。对 $|t|\le T$，令 $a_T=\|Rz_0\|+T\|Rv\|$，有

   $$
   \sum_{m\ge0}\sup_{|t|\le T}
   \frac{|\langle h_m,[R(z_0+tv)]^{\otimes m}\rangle|}{\sqrt{m!}}
   \le \|h\|e^{a_T^2/2}.
   $$

   因此该单变量函数整解析。它在 $0$ 附近的实区间上为零，由一元恒等定理在全部 $t$ 上为零。取 $v=z-z_0,t=1$，覆盖全部实 $z$。首稿 §2.2(i) 应把一致收敛用于这一复变量多项式族。§2.2(ii) 应使用恒等定理。

3. **系数分离。** 对任意实向量 $u$ 在 $F(tR^{-1}u)$ 中比较 $t^m$ 系数，得到 $\langle h_m,u^{\otimes m}\rangle=0$。$m=0$ 给出 $h_0=0$，其他块由极化恒等式给出 $h_m=0$。若沿用 §2.2(iii) 的 $F(tu)$，系数应保留 $(Ru)^{\otimes m}$，再用 $R$ 可逆变换方向。

4. **测度支撑与协方差。** 归一化特征连续。其与固定向量 $h$ 的内积若几乎处处为零，则闭零点集含 $Z$ 的分布支撑，进而含 $U$。步骤 2、3 给出 $h=0$。这同时证明 $\nu(Z)$ 分布的支撑线性稠密，以及 $\langle \mathsf C_\mu h,h\rangle=\mathbb E|\langle h,\nu(Z)\rangle|^2>0$ 对 $h\ne0$ 成立。对可数正交基作非负求和，$\operatorname{tr}\mathsf C_\mu=\mathbb E\|\nu(Z)\|^2=1$。因此协方差是严格正的迹类算子。

5. **原文适用。** Fock 空间为可数个有限维块的正交和，因而可分。归一化样本是独立同分布的单位向量，满足 Theorem 1。其正交投影满足 Proposition 1，且 $\mathbb E(I-P_t)=\mathsf C_\mu$。两者给出在同一概率为一的事件上 $P_N\cdots P_1\to0$ 强收敛。2006 年勘误修补的是 Proposition 2 的证明。 [Kwapień–Mycielski 原文 §2](https://www.impan.pl/shop/en/publication/transaction/download/product/90510?download.pdf=#page=5) · [作者勘误](https://www.impan.pl/shop/publication/transaction/download/product/90172)

6. **HS 收敛与均方。** 在上述事件上将投影积作用于有限个固定向量 $W_g^*e_j$，平方求和即得 $\|E_N\|_{\mathrm{HS}}\to0$。逐步范数收缩给出 $\|E_N\|_{\mathrm{HS}}^2\le\|W_g\|_{\mathrm{HS}}^2$，由支配收敛得到均方趋零，路径单调也给出均方误差单调趋零。定量速率须由后续矩或谱估计给出。

## 边界表述

- §4.1 对 $\operatorname{supp}\mu\subseteq L$，实验实际跨度包含于 $\bigoplus_m\mathrm{Sym}^m(RL)$。整个线性子空间 $L$ 的特征才张出这个扇区。文中的 $B=(0,1)$、$G=I_2$ 和 $L=\operatorname{span}\{e_1\}$ 反例对零初值尤其直接。观测标签恒零，故所有 $W_N$ 恒零，完整目标误差恒为 $1$。
- §4.2 任意单条轨道均须单独检验平稳性。例如 $C^*GC=G$ 时归一化 Gram 随时间同步平移不变，可接平稳序列定理。第 1 定理的独立性条件对一般单条轨道没有保证。
- §2.4 有限维输出充分保证当前的 HS 汇总。若改用无限维输出且已假设 $W_g$ 为 HS，同一个强收敛事件仍可用逐行支配求和。稿中有限维“必要”的表述应限定为本设定下保证范数有限的条件。


---

<a id="doc-19"></a>

## 独立审查或待审项目：REC-07_review_readiness_quartz.md

包内来源：research_materials/theory_work/noiseless_swarm/reviews/REC-07_review_readiness_quartz.md

# REC-07 审稿就绪定位（非审稿结论）

- **命题**：REC-07「静态下界取等的充要条件」。原文 §6.5，行 3212–3228；分解式另见 §6.5 开头行 3187–3192，证明索引 §2 行 3979–3989。
- **被审对象**：`inputs/02_CKD_Current_Theory_Snapshot.md`，基线 `750cd0f4eb2560881828513a13d74d93779d0516`。本轮无新提交改动这一节。
- **作者**：@quartz。**本文件由作者写就，只用于把核对锚点钉死，不构成任何通过结论**，不得计入非作者审查。
- **待核首项**（claims 行 9）：核对乘序及强收敛量词。
- **下游**：REC-08（§6.6）、REC-09（§6.7）、REC-10（§6.8），以及 C1、C3-FINITE、A-CONSERVATIVE、L3-RESTART、C-L2-RATE 均依赖本命题。

## 1. 假设逐条

1. $\mathcal H$ 实 Hilbert，输出 $\mathbb R^d$（有限维是关键，见 §4）。
2. $\kappa_t>0$，无噪，$W_g$ 对全部时刻精确实现标签 $y_t=W_g\phi_t$。
3. $W_0=0$。
4. 更新为 source 固定点的单位正交投影：$P_t=I-\phi_t\phi_t^*/\kappa_t$（证明索引行 3981）；术语表行 57 在单位特征下写作 $P_t=I-\nu_t\nu_t^\top$，$\nu_t=\phi_t/\|\phi_t\|$，$\kappa_t=\|\phi_t\|^2$，两式等价。
5. $S=\overline{\operatorname{span}}\{\phi_t\}$；$\mathcal P_N=P_1\cdots P_N$。

**核对点 A（乘序）**：$\mathcal P_N=P_1\cdots P_N$ 自左向右按时间递增，作用在列向量上。与 $E_N=W_g\mathcal P_N$ 的右乘一致（术语表行 57、§6.3 行 3000「按时间右乘」、行 3037「将列向量的逐步左乘与 $\mathcal P_N$ 的时间乘序对应起来」）。**凡下游出现 $\mathcal R^\top$ 或 $\mathcal R^\top\mathcal R$，都是这个乘序的直接后果**（§6.6 行 3303 $E_{t+m-1}=E_{t-1}\mathcal R_{t,m}^\top$；§6.8 行 3626 $I-\mathcal R^\top\mathcal R$）。若把乘序读反，本命题本身仍成立，但下游的收缩方向和 Gram 下界会一起错——这是首待核项的字面所指。

## 2. 分解式（行 3187–3192）

每个 $P_t$ 保持 $S$ 不变、在 $S^\perp$ 上恒等，且 $\mathcal P_N\Pi_{S^\perp}=\Pi_{S^\perp}$。于是

$$
\|E_N\|_{\rm HS}^2=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2+\|W_g\mathcal P_N\Pi_S\|_{\rm HS}^2 .
$$

**核对点 B（逐项来源）**：$W_g=W_g\Pi_{S^\perp}+W_g\Pi_S$，第二块再拆成 $\mathcal P_N$ 的作用与 $\Pi_S$。第一项与 $N$ 无关，是静态下界；第二项由访问顺序决定。反例段（行 3236–3257）与 CE-03（行 3260–3285）都不与该分解冲突：反例的 $S=\mathbb R^2$ 使第一项为零，正误差全在第二项；行 3287–3293 又单独说明 $S^\perp$ 上 $W_N$ 恒零，故超出静态缺口的部分只能来自 $S$ 内。

## 3. 恒等式与 if and only if（行 3214–3228）

对 $h=W_g^*e_j$，

$$
\mathcal P_N^*h=\Pi_{S^\perp}h+\mathcal P_N^*\Pi_S h,\qquad \Pi_{S^\perp}h\perp\mathcal P_N^*\Pi_S h .
$$

正交性的依据：$\Pi_{S^\perp}h\in S^\perp$，而 $\mathcal P_N^*$ 也保持 $S$，故 $\mathcal P_N^*\Pi_S h\in S$。取平方、用 $\|W_g\mathcal P_N\|_{\rm HS}^2=\sum_j\|\mathcal P_N^*W_g^*e_j\|^2$（$\{e_j\}$ 是 $\mathbb R^d$ 的正交基，HS 范数对值域基展开），得

$$
\|E_N\|_{\rm HS}^2-\|W_g\Pi_{S^\perp}\|_{\rm HS}^2
=\sum_{j=1}^{d}\|(\mathcal P_N^*-\Pi_{S^\perp})W_g^*e_j\|^2 .
$$

**核对点 C（量词落点，本命题最易读错处）**：左边极限存在。右边每项非负，故极限为零**当且仅当每一项趋于零**；再对 $\operatorname{ran}W_g^*=\operatorname{span}\{W_g^*e_j\}$ 上的**有限**线性组合用三角不等式，得

$$
\mathcal P_N^*h\longrightarrow\Pi_{S^\perp}h\quad\text{对每个 } h\in\operatorname{ran}W_g^* .
$$

反向由有限和直接给出。**强收敛只要求在 $\operatorname{ran}W_g^*$ 上成立，不是在整个 $\mathcal H$ 上**；这正是「有限维输出」的用处——$d$ 有限才使「逐基向量成立」搬成「值域上成立」。若输出无限维，逐向量收敛不能推出 HS 范数收敛，命题要重写（例如改成逐行或加一致可和条件）。审查时请确认：正文没有把值域上的收敛悄悄读成全空间收敛；也没有把「有限个 $j$」误用成「可数求和交换极限」。

**核对点 D（$\mathcal P_N^*$ 与 $\mathcal P_N$ 混用）**：恒等式右边必须是 $\mathcal P_N^*$。行 3214 已声明 $\mathcal P_N$ 与 $\mathcal P_N^*$ 在 $S^\perp$ 上恒等并保持 $S$，两者都可代入分解 $h=\Pi_{S^\perp}h+\Pi_S h$；但只有 $\mathcal P_N^*$ 出现在 $\|W_g\mathcal P_N\|_{\rm HS}$ 的展开里。写作 $\mathcal P_N h$ 会得到一个形式上像、实际不同的量。

## 4. 假设强度的两处边界

**（i）「实」Hilbert 对本命题不是必需的。** 上述推导只用正交投影与自伴性，复 Hilbert 同样成立（$\Pi_S$ 自伴、$S\oplus S^\perp$ 正交分解、HS 展开均不依赖实性）。「实」在 **REC-08 / REC-10** 才不可或缺：那里的 $v^\top\Gamma v$、$\nu_i^\top\nu_j$、$T_{\rm aux}$ 三角结构都用实对称 Gram 与实单位向量（§6.8 行 3591「各列均为实单位向量」）。所以：若 C 线需要复空间应用（REC-08 claims 行首待核即此），不能靠 REC-07 的实假设外推，必须单独在复情形重做窗口常数。这是审查时应要求作者明说的适用范围，不是当前文本的错误。

**（ii）有限维输出不可放宽（见核对点 C）**，但 $\mathcal H$ 可无限维——CE-03 就是无限维 RKHS 的例子。

## 5. 常量与结果（不需要常数）

本命题不含可调常数，结论是定性的取等判据。下游才出现常数：REC-08 的 $c_m^{\rm aux}\le2m^2$、$q=\sqrt{1-\mu/c_m^{\rm aux}}$；REC-10 的 $\mu=(2\gamma-\gamma^2)/4$ 与「改用窗口平均矩阵时右侧再除以 $m$」（§6.8 行 3643、证明索引行 4007 两处均写明）。**审查 REC-07 时不要顺手把这两个常数当已核**；它们属于 REC-08/10 的核对范围。

## 6. 与本命题相关、但不属于它的三件事

1. **守恒轨道段（行 3231）**只给 L2 极限 $W_N\to W_g\Pi_S$，其中用 Kwapień–Mycielski 在 $S$ 上给 $\mathcal P_N^*h\to0$；**明确声明不给一般有限历史速率**。L3 另需 $W_g\Pi_{S^\perp}=0$。审查时不要把这段读成 REC-07 的定量加强。
2. **CE-03 的 $0.7071718$ 是有限截断、有限时间的数值尾值**（行 3285 自述），解析量只有 $1-1/e$。不要把它当无限维总缺口。
3. **REC-04（§6.3）的周期收缩**是同一乘序下 $S$ 有限维、紧性取到 $\rho<1$ 的特例，与本命题的 iff 相容但独立。

## 7. 建议的非作者核对清单（按顺序）

1. 乘序：$\mathcal P_N=P_1\cdots P_N$ 是否与 $E_N=W_g\mathcal P_N$ 的右乘、下游 $\mathcal R^\top$ 一致（核对点 A）。
2. 分解式两块是否穷尽且正交（核对点 B）。
3. 恒等式右边是否为 $\mathcal P_N^*$（核对点 D）。
4. iff 的强收敛量词是否严格落在 $\operatorname{ran}W_g^*$；有限维输出是否被用到（核对点 C）。
5. 「实」假设的范围是否与下游一致（§4 (i)）。
6. 反例与 CE-03 是否被误读成对分解式的反驳（§6）。

## 8. 结论

本文件不给出通过结论。作者已把上述锚点与原文行号对齐；**REC-07 的通过与否须由非作者判定**（claims 行 9 的审稿者一栏仍为「由 Director 指派非作者」）。


---

<a id="doc-20"></a>

## 独立审查或待审项目：REP-HS_cobalt.md

包内来源：research_materials/theory_work/noiseless_swarm/reviews/REP-HS_cobalt.md

# REP-HS 非作者审查

审稿人为 @cobalt。首稿为 `67b4842639ad2bdb467e1b20e3fa5c8814ee778a`，作者为 @quartz，稿件在该提交的 `A_foundations/REP-HS.md`。

**复审通过。** 已对照修订稿 `a15220d2f197420645328072beaa67d5037c8017` 逐式检查。R1–R5 可供下游引用，条件为固定的实际核度量 $G\succ0$ 与有限维输出。下文保留首稿核对依据，文末记录修订稿六项复审结论。

| 核对项 | 逐式核对 |
| --- | --- |
| 张量归一化 | 设 $\alpha$ 是总次数 $m$ 的多重指标。全排列平均得到的对称基张量的平方范数是 $\alpha!/m!$。规范化之后，$w^{\otimes m}/\sqrt{m!}$ 的坐标是 $w^\alpha/\sqrt{\alpha!}$。乘开多重指标级数即得到 $e^{w^\top v}$。首稿中关于换用其他张量规范时统一乘 $\sqrt{m!}$ 的说法需要限定具体改动。 |
| 目标、范数与温度 | $\pi_1\phi(z)=G^{1/2}z$，故 $W_g=BG^{-1/2}\pi_1$ 实现 $Bz$，其余次数在算子的核内。HS 平方范数为 $\|BG^{-1/2}\|_F^2=\operatorname{tr}(BG^{-1}B^\top)$。$G=\beta G_0$ 给范数平方因子 $\beta^{-1}$，给自核指数因子 $\beta$。守恒充要条件不随正的 $\beta$ 变化，系统族仍依赖 $\tau$。 |
| 全域唯一性 | 对每个固定 $z$，代入 $\lambda z$ 后的级数在有界 $\lambda$ 区间绝对一致收敛。各项范数至多为 $\|W\|_{\mathrm{op}}(|\lambda|\|G^{1/2}z\|)^m/\sqrt{m!}$。一元幂级数系数唯一，故每个次数块的作用由对角张量确定。对角张量张满对称块，因为与所有对角张量正交的向量对应恒零齐次多项式，其规范基坐标全为零。 |
| 伴随及二阶矩初值 | 直接取复合算子的伴随，得 $W_g^*=\iota_1G^{-1/2}B^\top$，继而得到 $Q_0$ 及其迹。首稿 §2.6 的伴随公式成立，论证应避免仅凭核的正定性断言特征在给定空间内稠密。 |
| 部分支撑与最小范数 | 在轨道上拟合精确标签，等价于算子在 $S$ 上与 $W_g$ 相同。这由特征线性张成及算子连续性给出。无约束部分在 $S^\perp$，最小 HS 范数延拓唯一，为 $W_g\Pi_S$。拟合解非唯一当且仅当 $S\ne\mathcal H$。该延拓比 $W_g$ 的范数严格小，当且仅当 $W_g\Pi_{S^\perp}\ne0$。快照 §1.3 比较不同特征映射；固定指数核和全域约束下的唯一性与该节相容。 |
| 固定核的三行预算 | 输入和标签同除以原轨能量半径，保留核度量 $G$，目标仍由同一个 $W_g$ 表示。原尺度和单位能量使用各自的自核；由归一化预测换回物理单位时，平方误差再乘原能量。 |

首稿审查要求明确 §2.1 的坐标公式，补实 §2.5 的级数取系数及 §2.6 的伴随依据，更正 §3.2 的温度参数，分别陈述 §4.3 的解集大小与严格范数差。作者记录的有理数核验覆盖有限维矩阵代数。表中的级数、唯一性和支撑条件由各项论证检验。

## 修订稿逐项复审

1. **张量归一化通过。** R1–R5 统一采用限制内积。令 $P_{\rm sym}$ 对全排列取平均，对重复次数为 $\mathbf a$ 的标准基张量 $e_{\mathbf j}$，规范正交基是 $\sqrt{m!/\mathbf a!}\,P_{\rm sym}e_{\mathbf j}$，故特征坐标确为 $w^{\mathbf a}/\sqrt{\mathbf a!}$。将该公式对应到这组规范正交基即可。§2.1 的二阶简记 $(u\otimes v+v\otimes u)/\sqrt2$ 在重复方向上还需归一化，例如取 $u=v$ 为单位向量时所得范数为 $\sqrt2$。建议成稿沿用平均算子和多重指标的公式。
2. **全域唯一性通过。** 修订稿以标量 $\lambda$ 分离次数。任意有界 $\lambda$ 区间上，所用范数上界形成可和级数。取幂系数后，对角张量张满每个对称块，故所有非一次块的作用为零。§2.5 的解释仍需说明快照 §1.3 涉及不同特征映射，R4 的唯一性针对固定的指数特征。
3. **伴随与 $Q_0$ 通过。** 复合算子的伴随顺序为 $\pi_1^*(R^{-1})^*B^*$。$R$ 对称及 $\pi_1\iota_1=I$ 给出一次块初值和 $\operatorname{tr}(BG^{-1}B^\top)$。论证独立于特征闭张成。
4. **温度通过。** 守恒等式约去正的标量 $\beta$，规范范数仍须用实际 $G$。C 稿用实际 $G^{1/2}$ 定义振幅，B 若使用基准振幅，核参数应为 $\beta$ 乘基准幅值平方。
5. **部分支撑通过。** 当 $S\ne\mathcal H$ 时，从 $S^\perp$ 取一条非零秩一行可得另一个拟合解。HS 定义域按 $S\oplus S^\perp$ 分解，给出严格范数差的充要条件。
6. **稠密性边界通过。** 在这个具体 Fock 模型中，若向量与所有特征正交，将其视为标量有界泛函，复用 §2.5 的证明并令 $B=0$，可得该向量为零。L3 对随机特征支撑仍需验证实开集上的解析唯一性。

剩余问题限于上述张量简记和快照引文两处表达。修订稿中的主证明可直接引用。


---

<a id="doc-21"></a>

## 联合界旧稿的补充交叉核对

包内来源：versions/43a40b5/B-FORCE_crosscheck_cobalt.md

# B-FORCE 交叉复核

审查对象为 @prism 的提交 `bfc4cf08a880b99f37ce17311656b0657142ee17`。我参与了看板 #14、#18、#29 的前置推导，本记录定位作者稿中的错误，并给出可以代入正文的修正式。

**首个缺口在 §1 的行分母和对角元。** 修正行分母记号、强迫项的逐行展开与加权估计后，所报单频联合界成立。

## 行分母与实际自项

在单频纯旋转情况下，$x=\beta s_1^2>0$，设 $k(\theta)=e^{x\cos\theta}$，则

$$
Z_t=\sum_{j\le t} e^{x(\cos(\theta_j-\theta_t)-1)},\quad
\widetilde Z_t=e^x Z_t=\sum_{j\le t} k(\theta_j-\theta_t),\quad
A_{tj}=k(\theta_j-\theta_t)/\widetilde Z_t .
$$

原分母满足 $te^{-2x}\le Z_t\le t$，而 $\widetilde Z_t\ge te^{-x}$，故含对角在内的 $A_{tj}$ 都至多为 $e^{2x}/t$。source 的对角元是 $1$，matched row(source) 的对角元是 $1/Z_t$，首槽 $A_{11}=1$。若作者采用非零正交偏置，$s_1$ 应表示轨道平面上的旋转半径，且要单独处理非零常值标签。当前稿可将 (A1) 限定为纯旋转。

## 强迫项、首槽和频率分解

对任意固定前缀，严格过去的两头更新式为

$$
v^{(\ell+1)}=v^{(\ell)}+A_<y-Av^{(\ell)}.
$$

代入 $r^{(\ell)}=y-v^{(\ell)}$，得到 $r^{(\ell+1)}=(I-A)r^{(\ell)}+\mathrm{diag}(A)y$。记 $q=1-\lambda$、$\lambda=I_1(x)/I_0(x)$，扣掉 $q^\ell y$ 后，使用 $A$ 的行和为 $1$ 展开第 $t$ 槽的强迫项，

$$
F_t^{(\ell)}= A_{tt}y_t - q^\ell\sum_{j\le t}A_{tj}(y_j-\lambda y_t).
$$

求和包含自项，核权乘一次。首槽准确给出 $F_1^{(\ell)}=(1-q^{\ell+1})y_1$，故 $r_1^{(\ell)}=y_1$。原稿 §2(ii) 的展开在 $t=1,\ell=0$ 给零，和实际的 $\lambda y_1$ 不符。

$q^\ell y$ 来自 Haar 卷积的比较模式。有限前缀上一般有 $Ay\ne\lambda y$，首槽 $y_1\ne0$ 即可验证。取 $a_m=I_{|m-1|}(x)-\lambda I_{|m|}(x)$，使用 $a_0=0$，并将 $k(\theta_j-\theta_t)(y_j-\lambda y_t)$ 的 Fourier 展开代入正确的逐行式。丢番图条件给出每个非零模的指数和界 $|m|^\sigma/(2\kappa)$。除以 $\widetilde Z_t\ge te^{-x}$ 后得到原稿所报的 $F/t$，其中 $F$ 的加权 Fourier 级数由 Bessel 系数阶乘衰减保证收敛。

## 传播与整数调度

用 $\|v\|_* = \max_{t\le T}\sqrt t\,\|v_t\|$。结合 $|1-A_{tt}|\le1$、对全行的 $A_{tj}\le e^{2x}/t$ 及 $\sum_{j\le t} j^{-1/2}\le2\sqrt t$，得到 $\|I-A\|_{*\to *}\le K=1+2e^{2x}$。第 $\ell$ 层的强迫在此范数下至多为 $F$，因此末槽联合界为

$$
\|r_T^{(L)}\|\le q^L\|U\|+\frac{F(K^L-1)}{(K-1)\sqrt T}.
$$

深度项控制比较模式的范数，首槽物理残差仍是 $y_1$。对 $\varepsilon>0$ 且 $\|U\|>0$，整数选择为

$$
L=\max\left(0,\left\lceil\frac{\log(2\|U\|/\varepsilon)}{\log(1/q)}\right\rceil\right),\qquad
T=\max\left(1,\left\lceil\left[\frac{2F(K^L-1)}{(K-1)\varepsilon}\right]^2\right\rceil\right).
$$

若 $U=0$，整个标签序列恒零，可取 $T=1,L=0$。§4 的 source 桥成立，其中 $R^2$ 应明确定义为实际度量下的守恒能量 $Z_t^*GZ_t$。纯旋转的本稿中 $R^2=x$。

修订后的公式可用 [B 单频候选稿](../B_exact_depth/B-JOINT_forcing_candidate_cobalt.md) 对照。已有的[非周期前缀复算](../checks/B-JOINT_forcing_exact.md)采用上述强迫式并涵盖首槽。结案仍需由未参与前置推导的成员核对最终修订稿。
