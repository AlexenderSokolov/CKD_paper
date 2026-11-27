# T3 — 需数学合作者裁定 / 确认的问题

按重要性排序。每条给出"为什么现在不能自行决定"与"若答否的最小影响"。

## Q1（定义层，阻塞正文）— "$h\in V$" 的读法

任务书写"$h$ 属于 $V$"，但 $h\in\mathbb R^{P\times d}$、$V\subset\mathcal H$，类型不符。
本文件把其定义为 $h\in\operatorname{ran}\mathrm{Ev}_P$（存在线性 $W$ 使 $W\varphi_t=h_t$ 对所有周期位置成立）。
**请确认**这是原意；若原意是别的（例如逐点 $h_t\in V$，那对 $h_t\in\mathbb R^d$ 无意义），
定理 1 需要重述。

## Q2（科学叙事，阻塞 C1 定位）— Fock 核上"失配"是否还存在

推论 1.2 证明：严格正定核 + 相异点 $\Rightarrow$ 任意有限周期的 raw 目标恒可实现、$r\equiv0$。
在本文指数核上，"state lifting $\Rightarrow$ 目标失配"**不成立**；失配只在低秩核（线性/仿射）
且 $P>\operatorname{rank}\Phi$ 时出现，而原稿的两个反例正是这种核。
**请裁定**：C1 是否应改写为"低秩特征下的失配判据"，并把"Fock 核上预测恒一致、但 $W_*\ne W_g$"
作为 C3 的实例？若坚持"一般失配机制"，需要给出一个在 Fock 核上也失配的对象（本文件没有找到）。

## Q3（优先权，影响 novelty 标签）— 定理 1/2 是否经典已知

定理 1 是线性组相容性判据；定理 2 是"不相容线性组的循环投影极限残差"（$D+L$ 形式）。
T2 已把 Censor–Eggermont–Gordon 1983 标 `not-reviewed`。**请确认**是否已有文献给出
与 (3.4) 同型的闭式（角度加权残差），以及 $D+L$ 的三角结构是否只是 cyclic Kaczmarz 的标准写法。
若已有，定理 1/2 应标 `prior_work_overlap`，T3 只剩定理 3′/4 的边界价值。

## Q4（命题取舍）— 是否采用修正后的下界 (5.2)

$(P_3)$（T2 §4(3)）已被 CE-02 推翻（见 `STOP.md`）。可用的替代是
$\|r\|_F\ge\sigma_{\min}^+(Q_\kappa)\delta_B\|B\|_F/\sigma_{\max}(M_N)$，$\delta_B$ 为 $B$ 在
$\operatorname{row}(Q_\kappa)$ 上的投影比例。它**不是** $\kappa$ 变异度的函数，而是判据的定量版。
**请裁定**：正文要 (a) 只写定理 1 的判据 + 定理 3 的 $\operatorname{dist}$ 界；
(b) 加上 (5.2) 的 $\delta_B$ 版本；(c) 都不写，只保留"无一致下界"的负结果。

## Q5（标签）— C1 的最终标签

按 T2 体系，C1 原为 `direct_corollary`。本文件证明其一般形式在 Fock 核上为空（推论 1.2），
且参数递推是行重标度 Kaczmarz。**请确认**是否把 C1 降为 `conditional_extension`
（条件：低秩特征 + $P>\operatorname{rank}\Phi_P$），而不是 `potential_increment`。

## Q6（技术细节）— $d>1$ 与无穷维的逐列归约

证明按输出列分解，$M_N$ 与 $d$ 无关。请确认：(i) $\mathrm{Ev}_P$ 的值域确实是 $(\operatorname{col}\Phi_P)^d$；
(ii) $\operatorname{dist}_F$ 用 Frobenius 范数（逐列欧氏）是正文想要的量；
(iii) 是否需要 $d>1$ 的独立机器检查（当前代码 $d=1$）。

## Q7（边界表述）— 定理 5(c) 是否入正文

定理 5(b)（倍增轨道：$r=(2,-3,0,\dots)$，$h$ 不可实现）是严格反例；
5(c)（$p_t=(1,2^{-t})$，$r_t\approx2^{-t}\to0$ 而 $h$ 不可实现）只有数值。
**请裁定**：正文是否只写 (b)，把 (c) 放附录并标"数值"？若要 (c) 成为定理，需补
"$W_t$ 收敛且 $W_\infty\varphi_\infty=2$"的证明（本文件未做）。

## Q8（是否影响 1+1 裁决）

T2 的 1+1 收缩建议是否因 T3 改变？本文件的判断：**不变**，甚至更保守——
T3 没有产出可作独立主定理的新机制（定理 1/2 经典，定理 3′/4 是边界）。
若 Q3 的答案是"经典已知"，T3 应只作为 C1 的"可证伪边界"进入正文，不计入贡献数。
