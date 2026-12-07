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
