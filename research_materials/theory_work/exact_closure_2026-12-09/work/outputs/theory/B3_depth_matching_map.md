# B3.6 深度上下界对照

作者 chat_11f4cc12-f664-19c6-df31-417ed645eee3。本文是 B3.6 初稿。编稿起点为 47 个已入账结论、62 道冻结问题。B3.6 对照保留各题的原范围，未匹配项随相应数学原题继续处理。

| 冻结入口 | 版本 |
| --- | --- |
| B3.6 原题 | `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8` |
| [任务卡 §7.6](../../tasks/B_DEPTH_ALL_REMAINING.md) | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |
| [注册表](../../plan/04_QUESTION_REGISTER.json) | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| [编稿起点的账本](../CLOSURE_LEDGER.json) | `7c298c396bf253de2bff0691564a06e716ce8123dbfaf168f4966b771ad3e391`，47/62。 |
| 编稿中补读的同一账本 | `f7ee135ce22d97ef7006dd81393bfd28fa1709dc6f8f1bff49e478c0d28f163f`，48/62。B3.3 两题、B3.4、A3.4、BP.2/.3 仍为 PARTIAL。 |
| 包清单及基线 | 清单 SHA-256 `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d`，268 项校验通过。工作树 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`。 |

B2、BP、B3 使用固定真实紧致有限频 AR(2)、实际相邻状态 $z_t=(x_t,x_{t-1})$、实际正定 $G$、$K_G(z,z')=e^{z^\top Gz'}$ 和真实物理标签 $y_t=Bz_t=x_{t+1}$。底层动力学有守恒度量，实际 $G$ 可与它不同。所有前缀从零预测初始化，层增益为一，末槽只用 $N=T-1$ 个已揭晓标签，$L$ 单独计。A3/A4 的自然轨道比较另按其单遍 source 协议。

记 $Q_{ts}=\mathbf1_{s\le t}K_G(z_t,z_s)/K_G(z_s,z_s)$，$Z_t=\sum_{s\le t}Q_{ts}$，$A_{ts}=Q_{ts}/Z_t$，$D_A=\operatorname{diag}A$，$U_T=I-A_T$。原 source 用 $(Q,Q-I)$ 两头，matched row 用 $(A,A-D_A)$ 两头。对有限前缀，
$$
r^*=Q^{-1}y,\qquad r^{(L)}=r^*+M_T^L(y-r^*),
$$
其中两算法的 $M_T$ 分别为 $I-Q_T$ 与 $U_T$。除明确标注外，目标均为实际原单位末槽范数 $E_{T,L}=\|r_T^{(L)}\|_2$。$r^*_T$ 是同核单遍 source 在槽 $T$ 的预测残差。算子常数、固定点求解误差和可见 HS 范数在各自指标行比较。

按已放行的 [R0.1](../baseline/PROPAGATION_NORM_ERRATUM.md)，$\|u\|_*=\max_t\sqrt t\|u_t\|_2$ 下的真实一步诱导范数是 $\max_{t\le T}(1-A_{tt}+\sum_{s<t}A_{ts}\sqrt{t/s})$，该值由达到最大值的一行的符号对齐输入实现。按已放行的 [R0.2](../baseline/SMALL_DIVISOR_ERRATUM.md)，黄金比频率可用 $\|j\alpha\|>1/(3|j|)$。以下 $\sqrt2-1$ 的常数由其自身的二次整范数给出。

## 1. 同目标上下界对照

所有表中的逐系统结论均先固定系统、实际度量和初态。族结论明确把上确界放在前缀和深度选定之后。$L_c(T)=\max(1,\lfloor c\log T\rfloor)$，$L_{c,\beta}(T)=\max(1,\lfloor cT^\beta\rfloor)$，其中 $c>0$、$0<\beta\le1$ 固定。

### 基础边界、一步常数与固定变量极限

| 系统域 | 算法 | 目标 | 量词 | 充分上界 | 实际必要下界或精确值 | 未匹配区间 |
| --- | --- | --- | --- | --- | --- | --- |
| B2.1–.5，固定紧致轨道，任意实际 $G$，含周期、共振、零幅和正负一 | matched row | $E_{T,L}$ | 固定系统、全整数 $T,L$ | B2.3 的理想点值界和前缀余量。实际 $G$ 在轨道张成上等距时，B2.2/.4 可用合并后每个实际物理角色的 $q_j^L$ 和显式角色尾。一般 $G$ 用双变量核。 | 首槽任意层为 $\lVert y_1\rVert $，零层为 $\lVert y_T\rVert $。零物理目标各层为零。纯直流的精确值见下表。 | 这组全整数上界自身不判定增长层的相消。非平凡物理相位的长期下界见 B3.1。 |
| BP.1，同一固定紧致轨道、任意实际 $G$ | matched row | 加权最大范数的一步传播 | 全 $T$、全部输入 | $K_*=\sup_t R_t$，其中 $R_t$ 为 R0.1 行和。$R_t\to3$，在认证参数和精确关系接口下可用有限段与尾包围至任意精度。 | 行符号对齐达到有限前缀最大行和，所以 $K_*$ 是这一个诱导范数问题的最小常数。常值例 $K_*=3$，固定近共振例有 $K_*>3$。 | 极值输入由行挑选，不能作为真实层残差或最少深度下界。 |
| BP.2，一般实际 $G$、固定非周期或周期 | matched row | 真实理想层差 $\lVert r_T^{(L)}-f_L(\theta_T)\rVert $ | 全整数 $T,L$；有已认证小除数或周期时另有定量短层界 | 同核带符号路径可给有限认证。对槽强迫上界 $F/t$，有 $\frac F T\sum_{k<L}\binom L{k+1}(C_0\mathcal H_T)^k/k!\le FL e^{2\sqrt{C_0L\mathcal H_T}}/T$。此行 $C_0=q_{\max}/q_{\min}$。无算术率时仍可用实际非负前缀递推。 | 同系统的实际主项下界见 B3.2。有限槽的相消检查只判该槽和该层。 | 正项主宰不能给一般层和的必要传播常数。长短深度之间的物理接桥见 §3。 |
| B3.1，任意固定实际 $G$ 的紧致有限频系统 | matched row | 固定深度的 $E_{T,L}$ 与最终全晚精度 | 先固定整数 $L$，再取 $T\to\infty$ | $\limsup E_{T,L}=M_L=\max_H\lVert f_L\rVert $。$M_L<\varepsilon$ 时该层最终全晚达标。 | $m<M_L$ 有同一轨道的无界坏前缀；最终全晚达标必有 $M_L\le\varepsilon$。纯无直流单频 $M_L=q^LM_y$，常值与零模式按实际目标处理。 | $M_L=\varepsilon$ 需实际带符号残差。已证固定系统上有等号失败，未判任意实际系统的等号。 |
| B3.3，任意固定前缀、任意实际 $G$ | 两算法分别 | $E_{T,L}$ 和距 $r_T^*$ 的求解误差 | 固定 $T$，$L\to\infty$ | source 从 $L=T-1$ 起精确到 $r_T^*$；matched row 的三角谱 $1-1/Z_t\in[0,1)$，物理极限为 $\lVert r_T^*\rVert $。 | 固定该前缀时长期物理下限等于 $\lVert r_T^*\rVert $。$T=1$ 时任何层都保留 $\lVert y_1\rVert $。 | 有限层可能与 $r_T^*$ 相消；固定点误差非零时，求解得更精确不保证真实预测达标。 |
| B2.6，固定紧致系统的物理精度 | 两算法分别 | 给定 $\varepsilon>0$ 的整数 $(N,L)$ | 先固定系统，再选前缀和层；勿与固定 $T$ 或全晚 $T$ 混用 | matched row 的二阶段预算给固定 $L$ 与所有 $T\ge T_0$，误差至多 $5\varepsilon/8$，有效输入含精确关系判定。source 由固定点物理残差的严格达标前缀公平枚举，选 $L=T-1$。 | 首槽和零层由实际标签决定。纯直流等具体子域已有精确首达；固定层全晚必要性见 B3.1。 | 一般系统的实际最早前缀、最少层和两资源权衡仍未匹配。source 可选一个前缀与有效整尾阈值分属不同量词。 |

### 指定路径、长深度与族

| 系统域 | 算法 | 目标 | 量词 | 充分上界 | 实际必要下界或精确值 | 未匹配区间 |
| --- | --- | --- | --- | --- | --- | --- |
| B3.2，守恒单频、有效小除数、无物理直流 | matched row | $E_{T,L(T)}$ 主项 | 同一固定系统，$0\le L(T)\le c\log T$，相位量词见 §2 | 若 $\delta=1-e^{2x}/s-c(\log(1/q)+\log(1+s))>0$，则真实主项余量为 $O(q^LT^{-\delta})$。 | 常模见证所有足够晚 $T$ 有 $E_{T,L}\sim bq^L$；一般有零点的实际标签在 $\lVert y_T\rVert \ge m>0$ 的无界访问上有对应下界。 | $\delta=0$ 只控相对余量有界，不能判定相消；斜率界外的主导率未由该证书确定。 |
| B3.3-paths/universal 的 source 子域，固定紧致有限频、任意实际 $G$ | source | $E_{T,L(T)}\to0$ | 预定整数路径对每个固定系统保证，起点允许逐系统 | 最终 $L(T)\ge T-1$ 即充分。故幂路径 $\beta=1,c\ge1$ 成功，含 $c=1$。 | 同一非零常值系统在每个 $L\le T-2$ 的晚前缀有 $E_{T,L}\ge\lVert b\rVert $。固定层、任意固定 $c$ 的对数、$\beta<1$ 或 $\beta=1,c<1$ 均无法给全域保证。$L(T)=T-2$ 否定 source 的任意联合路径全称。 | 全域路径保证已对齐；非常值单个系统的最早成功路径仍需 B3.4 的实际相消估计。 |
| B3.3，任意固定有限周期及任意实际 $G$ | matched row | $E_{T,L}$ | 固定系统，全整数 $T,L$；联合尾 | 作者周期证明给 $C(q^L+T^{-1/4})$，$0<q<1$。常值还可用 §2 的全正层 $O(T^{-1/2})$，固定周期源固定点有显式周期收缩率。 | 固定层的相位最大值由 B3.1 给出。常值正层的联合尾趋零，固定 $T$ 的慢层率另见下行。 | 一般周期的联合最优率尚无同域匹配下界。 |
| B3.4，非零常值物理轨道，$T\ge2$ | 两算法分别 | 原单位首达层数和固定 $T$ 的深层误差 | 固定 $T$，source 任意 $0\le\varepsilon<b$；matched row 固定 $T$ 再令 $\varepsilon\downarrow0$ | source $T-1$ 层物理精确。matched row 渐近 $b(1-1/T)^L$，有显式双边常数和起点；可变 $T$ 时一层误差 $b/T$。 | source 首达恰 $T-1$。matched row 全部有限层非零，固定 $T$ 的最少层数是 $\log(b/\varepsilon)/[-\log(1-1/T)]+O_T(1)$。$T=2$ 的所有正层精确为 $b2^{-L}$。 | 固定 $T$ 渐近不能作联合增长下界；常值公式也不能替代非常值。 |
| B3.3，实际 $G$ 在活动轨道上守恒，固定有限多频含共振和固定 Liouville | matched row | $E_{T,L}$ | 固定系统；任意 $T,L\to\infty$ | 残差稳定稿给 $Cq^L+\epsilon_T$，$q<1,\ \epsilon_T\to0$ 对深度统一。对数及所有登记幂路径均覆盖。 | B3.1 的固定层下界及 B3.2 的局部速率下界适用各自条件。 | 该逐系统证书未给统一前缀幂率。B3.5 的无统一几何率结论针对跨频率族。 |
| B3.3，有效小除数的一般非周期实际 $G$；含一般交叉度量 | matched row | $E_{T,L(T)}$ | 固定系统，固定 $c$ 或给定深度路径 | 一般度量强迫稿给 $C(1+L)^{1-\tau}e^{-a\log T/\log\log T}$ 的合成强迫界，$0<\tau<1/2$。连同理想项及固定点项，覆盖所有固定 $c>0$ 对数路径和相应超对数区间。 | 固定层由 B3.1 判定。尚无这类一般实际系统的正幂或任意联合路径物理反例。 | 一般 $L\asymp T^\beta$ 中间区及临界等号需真实高层频率积分，见 §3。 |
| B3.3，单椭圆、分块多频，或特定保持总次数的跨频块 | matched row | $E_{T,L(T)}$ | 按相应作者稿固定系统及有效或明示软算术条件 | 高层频率稿给低谱尾到平方可积强迫，覆盖任意联合路径。包含一个满足软条件的固定非圆 Liouville 正例；不等强度、保角或反取向后保角的跨块双频另有待审作者扩展。 | 这些子域的固定层下界仍由 B3.1 给出；缺联合收敛的速度下界。 | 同时有保角与反保角成分的一般跨块和不满足软条件的固定非守恒 Liouville 仍开放。各稿证据等级见 §3。 |
| BP.3，固定一般 $G$ 的松弛全尾 | matched row；以 source 求 $r^*$ | 求解误差与 $E_{T,L}$ | 固定 $T$ 后对全部 $L\ge L_0$；物理结论再要求 $T$ 过门槛 | $\lVert (U_T^L(y-r^*))_T\rVert \le P_T\eta_T^{L/2}$，给可认证的 $L_0(T,\delta)$。显式联合充分深度规模为 $O(T\log T+T\log(1+1/\delta))$。周期可另认证 $\lVert r_T^*\rVert \le\varepsilon-\delta$ 的整尾。 | 没有全域同量词的必要大深度下界。固定常值前缀的慢谱仅判该前缀。 | 一般非周期有效 $T_0$ 和短长两端之间的带符号强迫均待补。 |
| B3.5，共享正能量区间、物理幅值和小除数常数的固定族 | matched row | $\sup E_{T,L(T)}$ | 先定族和短对数路径，常数统一；再取 $T\to\infty$ | $bq(x_-)^L(1+O(T^{-\delta_*}))$ 的上端。 | 同族一个固定成员 $(x_-,\sqrt2-1)$ 给相同主项下端，且在全部足够晚前缀成立。 | 短对数区间外未匹配，不据此给任意深度的族最坏率。 |
| B3.5，小能量退化的两个族 | matched row；source 固定点另计 | 原单位末槽；source 为 $\lVert r_T^*\rVert $ | 先定频率及幅值或度量族，再取上确界；逐个系统的固定层量词另计 | 固定 $b$ 只变 $G_x$ 时短对数区间包络 $b+O(T^{-\delta})$；固定 $G=I_4$ 而 $b\in[0,b_+]$ 时最坏阶 $\sim(2eL)^{-1/2}$。 | 两端由退化实际成员的理想项和统一余量夹得。固定小 $x$、$0<\varepsilon<b$ 的固定层必要深度随 $x^{-1}$ 发散。对同一变度量族，source 的 $\sup_x\lVert r_T^*\rVert \ge2b\lvert \sin(\pi\alpha)\rvert $ 对每个 $T\ge2$。 | source 的族阈值反例不改变逐系统 $r_T^*\to0$。无其他增长区间的统一包络。 |
| B3.5，固定正能量与幅值、无共同小除数的无理频率族 | matched row | 指定 $L(T)$ 上的真实 $\sup_\alpha E_{T,L(T)}$ | 固定 $L(T)=\max(1,\lfloor\log T/100\rfloor)$；允许见证频率随 $T$ 变 | 能量 16 的固定参考轨道有 $bq^L(1+o(1))$，$q<1/16$。族统一的精确非几何上界未证。 | 能量 16 的明确近共振成员有 $2\pi\sqrt2\,b\,10^{-L}(1+o(1))$。另一固定超越能量族对任意 $0<\rho<1$、全部足够晚 $T$，下界 $c_\rho\rho^{L(T)}$，排除统一几何及统一 $O(T^{-\eta})$（$\eta>0$）。 | 不判该族是否以某个非几何率统一趋零。不能把跨频率变动见证读成同一固定系统的任意联合失败。 |

[固定周期与常值联合界](B3_matchedrow_joint.md) · [非周期推进](B3_matchedrow_aperiodic.md) · [真实固定点残差稳定](B3_matchedrow_residual_stability.md) · [一般实际度量强迫](B3_matchedrow_general_metric_forcing.md) · [高频谱尾](B3_general_metric_resolvent_high_frequency.md) · [不等强度跨块扩展](B3_general_metric_cross_block.md) · [BP.3 长深度](B_PROPAGATION_LONG_DEPTH.md)。

### A3/A4 的自然轨道接口

| 系统域 | 算法 | 目标 | 量词 | 充分上界 | 实际必要下界或精确值 | 未匹配区间 |
| --- | --- | --- | --- | --- | --- | --- |
| A3.2/.3/.5，$x_t=\lambda^t$ 的物理纯特征线，$G=(2\log2/5)I_2$ | 单遍 source | 原单位 $\lvert r_t\rvert $ 与非零标签相对误差分别 | 每个固定 $0<\lambda<1$ 的全部晚位置；$\lambda=1$ 单列 | $\lvert r_t\rvert \le J_\lambda(1-\lambda)\lambda^{t-2}$，$J_\lambda=\lambda^2\sqrt{(1+a_\lambda)e^{a_\lambda}}$，$a_\lambda=(2\log2/5)(1+\lambda^2)$。$\lambda=1$ 时 $t\ge2$ 精确。 | 相对误差有严格正极限 $(1-\lambda)C_\lambda/\lambda^3$，其中 $C_\lambda\ge\lambda^2(1-a_\lambda)>0$，故衰减段的绝对误差也在固定 $\lambda$ 下有同阶下界。$\lambda=0$ 自然延拓为全零目标。 | 只适用于实际单遍 source。同一上界不能迁移到 matched row，零标签处相对指标不适用。 |
| A3.4/.5，固定 $\lambda>1$ 的自然扩张纯特征线 | 单遍 source | 原单位／相对末槽误差 | 每个固定 $\lambda$ 及真非零标签 | 已审局部结果给尾拼接条件，符合对应零条件时获得各自的误差结论；并列点的绝对成功另需交替常数为零。 | 已审排除区间给实际失败，在已隔离物理参数上有双成功见证。 | A3.4 在账本为 PARTIAL，完整参数集合及右近 $\lambda=1$ 的联合尾未闭合。扩张域独立于 B 的紧致域。 |
| A4.1–.3，同一实际度量、$\lambda\in[199/100,201/100]$ | 单遍 source | 可见 $D_N=\lVert W_N-W_g\Pi_{S_\lambda}\rVert _{\rm HS}$ | 区间内全部 $\lambda$ 及全部 $N\ge2$ | 投影收缩给每个系统 $D_N\le\lVert W_g\Pi_{S_\lambda}\rVert _{\rm HS}$。 | 已审族统一 $D_N\ge9/50$。 | 该下界只约束算子可见恢复；下一实际特征方向上的原单位残差和 matched row 的任何层数都需要独立证据。 |
| A3.5 固定 Schur 稳定对照，或实际有界自核的物理 source | 单遍 source | 原单位末槽误差 | 固定系统的所有晚时刻 | $\sum_t\lVert r_t\rVert ^2/\kappa_t\le\lVert W_g\rVert _{\rm HS}^2$，$\sup_t\kappa_t<\infty$ 时 $\lVert r_t\rVert \to0$。 | 相对目标另由实际标签决定，衰减纯特征线给分离见证。 | 能量界只给绝对尾的存在性，未给跨系统或一般有效尾阈值。 |

[A3 原递推](A3.md) · [A3 衰减](A3_decay_and_boundary.md) · [A3 扩张条件](A3_growth.md) · [A3.5 边界](A3_boundaries_and_contracts.md) · [A4 可见 HS](A4.md)。

## 2. 已匹配子域的复算

### B3.1 固定层及精度等号

取 $P_T$ 为采样，实际理想函数 $f_L=(I-\mathcal A_G)^Ly$。由初值 $r^{(0)}=y$ 和两条更新，
$$
r^{(L)}-P_Tf_L=\sum_{\ell=0}^{L-1}U_T^{L-1-\ell}
\left(D_Ay+(P_T\mathcal A_G-A_TP_T)f_\ell\right).
$$
B2.3 对第 $t$ 槽用 $Y/(tq_{\min})+\beta\varepsilon_t$ 主宰强迫，$Y\ge\sup_H\|y\|$，$\beta$ 是实际条带商的常数，$\varepsilon_t$ 来自非平凡角色的有限几何均值。加权行传播给 $\|r_T^{(L)}-f_L(\theta_T)\|\le S_L(K)[Y/(q_{\min}\sqrt T)+\beta\widetilde\varepsilon_T]$。其中 $S_L(K)=\sum_{j=0}^{L-1}K^j$，$S_0=0$。固定系统、固定 $L$ 时各非平凡角色的均值趋零，指数尾可和，故余量趋零。每段后缀稠密于同一闭包，最大值邻域在无界前缀上被访问，遂得 $\limsup_T E_{T,L}=\max_H\|f_L\|$。对 $m<M_L$，选 $\|f_L\|>(M_L+m)/2$ 的开集；把前缀余量压到 $(M_L-m)/2$ 后，每次访问均给严格违例。已知精确关系的有效输入可先截角色盒、再把有限部分压到预算，得到有限起点。

守恒卷积时，合并后的实际系数为 $\bar u_j(1-\lambda_j)^L$。$L\ge1$ 时直流的 $\lambda_0=1$。在仍有非零旋转目标时，含最大有效衰减底数 $q_{\max}>0$ 的任一非零角色给下界 $\|\bar u_j\|q_{\max}^L\le M_L$，因为 Fourier 系数范数不超过点值上确界；全模式和给 $M_L\le(\sum_j\|\bar u_j\|)q_{\max}^L$。这比较的是先取前缀 limsup 后的层率。纯单频无直流时 $M_L=q^LM_y$，最终全晚精度必有
$$
L\ge \left\lceil\frac{\log(M_y/\varepsilon)}{\log(1/q)}\right\rceil\qquad(0<\varepsilon<M_y).
$$
若 $q^LM_y<\varepsilon$ 则充分。混合直流时正深度只保留旋转项，零层仍用 $\max\|y\|$。

对等号，取物理常模圆 $x_t=bR_{2\pi t\alpha}e_1$、$\alpha=\sqrt2-1$、$G=I_4$、$2b^2=x=1/100$，$A_1=0,A_2=R_{4\pi\alpha}$。一层沿当前标签投影，除以 $b$ 再减去 $q$ 的分子为 $e^x+\sum_{k<T}g(k\alpha)$，其中 $g(u)=e^{x\cos(2\pi u)}(\lambda-\cos(2\pi u))$、$\lambda=1-q$，分母为正的行核和。$g_0=0$，带小除数的双边 Fourier 和一致收敛。其几何和随端相位的平均等于 $g(0)/2$，因为每对 $\pm h$ 的系数为偶实且 $\operatorname{Re}(1-e^{2\pi i h\alpha})^{-1}=1/2$。故总分子的均值是 $(1+\lambda)e^x/2>0$，同一轨道有无界次正投影违例。容差 $bq$ 在该例的最终全晚精度由两层首次达到。

### B3.2 同系统短对数路径

对固定无直流圆，真实槽强迫至多 $F/t$。记 $C_0=e^{2x}$、$\mathcal H_T=\sum_{t<T}1/t$。严格下三角跳 $J_{ts}=\mathbf1_{s<t}/t$ 作用于 $1/t$ 的 $k$ 次项，末槽至多 $\mathcal H_T^k/(Tk!)$，因为严格降序仅保留互异索引集合各一次。逐层求和给 $\binom L{k+1}$，再用 $\binom L{k+1}s^{k+1}\le(1+s)^L$ 得
$$
R(T,L)=\|r_T^{(L)}-q^Ly_T\|\le (F/(sT))(1+s)^L e^{C_0\mathcal H_T/s}.
$$
固定 $a=\log(1/q)$、$s,c>0$，若 $\delta=1-C_0/s-c(a+\log(1+s))>0$，则对每个 $L\le c\log T$，$R(T,L)\le E q^LT^{-\delta}$，其中 $E=(F/s)e^{C_0/s}$。常模 $b$ 的上述物理系统上，反三角及三角不等式给从 $T\ge\max(2,\lceil(2E/b)^{1/\delta}\rceil)$ 开始的 $(b/2)q^L\le E_{T,L}\le(3b/2)q^L$。沿 $L_c(T)$ 更有 $E_{T,L_c}/(bq^{L_c})\to1$，而 $T^{-ac}\le q^{L_c}\le q^{-1}T^{-ac}$ 对足够晚 $T$ 成立。

B1 同系统传播项给 $R/q^L\le [F/(K_{\rm orb}-1)]T^{-1/2}e^{L(a+\log K_{\rm orb})}$。其相对余量趋零的充分斜率端点小于 $1/(2\log3)<23/50$。取同一物理见证的 $s=3,c=93/200$，$e^{1/50}\le50/49$、$a<1/189$、$\log4<7/5$ 给 $\delta\ge353/55125>1/200$。这严格扩大的是可证匹配区间。$\delta=0$ 时余量可能和下界同阶，现式不判这个端点的实际主项。

### B3.4 常值轨道和 source 的路径分界

固定 $x_{t+1}=x_{t-1}$、$x_0=x_1=b\ne0$。任意实际 $G$ 均有 $Q_{ts}=\mathbf1_{s\le t}$、$A_{ts}=\mathbf1_{s\le t}/t$、$r^*=be_1$。source 的严格三角幂从槽 $T$ 向前选 $L$ 个互异索引。终点 1 的固定点预测为零，剩下从 $\{2,\ldots,T-1\}$ 选索引，所以 $T\ge2$ 时 $r_{T,\mathrm{src}}^{(L)}=(-1)^L\binom{T-2}{L}b$，超出上标时取零。因此 $\varepsilon<|b|$ 的真实首达恰为 $T-1$。

任意紧致系统中的原 source，$v_1^*=0$，严格三角传播同样给 $L\ge T-1$ 后原槽残差为 $r_T^*$。用 $\kappa_t=K_G(z_t,z_t)$，实际在线投影能量式给 $\sum_t\|r_t^*\|^2/\kappa_t\le\|W_g\|_{\rm HS}^2$，紧致性使 $\sup_t\kappa_t<\infty$，故 $r_T^*\to0$。上面的一个固定常值轨道同时给全域路径保证的必要方向，若无界多次 $L\le T-2$ 则至少有 $\|b\|$ 残差。特别地，对正幂路径唯一成功的全域保证区是 $\beta=1,c\ge1$；固定层、对数路径以及 $c<1$ 的线性路径都留下同一常值违例。

对常值 matched row，$U_T\mathbf1=0$，故正层且 $T\ge2$ 时 $r_T^{(L)}=-b(U_T^Le_1)_T$。置 $u_j(t)=\binom{t-1}{j-1}$，累加再除以 $t$ 得 $Au_j=u_j/j$。二项式定理给 $e_1=\sum_j(-1)^{j-1}u_j$。于是
$$
r_T^{(L)}/b=\sum_{j=2}^T(-1)^j\binom{T-1}{j-1}\lambda_j^L,\qquad \lambda_j=1-1/j.
$$
$L=1$ 恰为 $1/T$。对 $L\ge2$，把上式乘以 $T D^{L-1}$，$D=\operatorname{lcm}(1,\ldots,T)$，得整数和 $\sum_{j=2}^T(-1)^j\binom Tj(j-1)^L(D/j)^{L-1}$。不超过 $T$ 的最大二次幂 $m$ 是唯一使 $D/j$ 为奇数的 $j$，且由 $(1+X)^T\equiv(1+X^m)(1+X)^{T-m}\pmod2$ 得 $\binom Tm$ 奇数。故和非零，有限层不能精确为零。固定 $T$ 的最大本征值有末槽系数 $(-1)^T$，其它项之和至多 $(2^{T-1}-2)\lambda_{T-1}^L$。$T\ge3$ 时从该上界不超过 $\lambda_T^L/2$ 的层起，有 $(|b|/2)\lambda_T^L\le E_{T,L}\le (3|b|/2)\lambda_T^L$。阈值前只有有限个非零误差，故足够小的容差具有表中匹配首达渐近。$T=2$ 直接由唯一项得精确式。

常值的联合深度可由同一交错和控制，令 $\mathscr L_L$ 为标准 Laguerre 多项式，逐项积分给 $j\int_0^\infty e^{-ju}\mathscr L_L(u)\,du=\lambda_j^L$。将首槽向量的交错和放回积分，取 $x=e^{-u}$ 得权函数 $g_T(x)=(1-x)^{T-2}(1-Tx)$。利用 $\int e^{-u}\mathscr L_L^2du=1$ 和 Cauchy–Schwarz 得全正层
$$
\sup_{L\ge1}E_{T,L}\le |b|\sqrt{(T-1)/[(2T-3)(2T-1)]}.
$$
这说明固定 $T$ 的慢模态在联合极限中可与其余模式强烈相消。零层和 $T=1$ 的误差恒为 $|b|$，当 $T$ 可选且 $\varepsilon>0$ 时一层和 $T\ge\max(2,\lceil|b|/\varepsilon\rceil)$ 足够。

### B3.5 族上界、实际坏前缀和算术反例

对共享能量区间 $[x_-,x_+]$、固定物理输出幅值 $b$ 和同一个小除数证书的族，$I_1/I_0$ 的导数是倾斜余弦分布下的严格正方差，故 $q_*=q(x_-)$。Bessel 阶乘尾在能量闭区间上一致，$F$ 有共同上界 $F_+$。取 $E_+=(F_+/s)e^{e^{2x_+}/s}$，若 $\delta_*=1-e^{2x_+}/s-c(\log(1/q_*)+\log(1+s))>0$，则真实有序余项小于 $E_+q_*^L T^{-\delta_*}$。所有成员的理想模长不超过 $bq_*^L$。在同一个固定成员 $x=x_-$、$\alpha=\sqrt2-1$ 上，所有槽的该理想模长恰取上端。由三角不等式的两个方向得到共同族最坏阶及同一固定系统的无界坏前缀。

只让 $x\downarrow0$ 而 $b$ 固定时，统一有序余差在相应短对数区间为 $O(T^{-\delta})$，$\sup_{x>0}q(x)^L=1$，故族最坏误差是 $b+O(T^{-\delta})$。$-\log q(x)\sim x/2$，给固定 $0<\varepsilon<b$ 的必要固定深度 $\sim2\log(b/\varepsilon)/x$。实际 $G=I_4$ 时令 $x=2b^2$，固定 $b\in[0,b_+]$ 的族上限 $b_+>0$。以 $u=b\sqrt L$ 作尺度，$uq(2u^2/L)^L\to ue^{-u^2}$ 在紧 $u$ 集一致，且用 $ue^{-c_1u^2}$ 控尾。极大值为 $1/\sqrt{2e}$；统一前缀误差 $o(L^{-1/2})$，给实际 $\sup E_{T,L}\sim(2eL)^{-1/2}$。对同一个固定 $b$ 的变度量族，固定 $T$ 让 $x\downarrow0$ 得 $Q_x^{-1}y\to Q_0^{-1}y$，其末槽为 $y_T-y_{T-1}$，故任取 $\varepsilon<2b|\sin(\pi\alpha)|$ 都没有 source 的共同全尾起点。

两篇近共振稿使用相同预定深度 $L=\max(1,\lfloor\log T/100\rfloor)$，族内均固定 $b,G$ 及正能量；为选择坏前缀允许改变 $\alpha,A_2,B$ 和初态中的 $x_1$：

- 在能量 16 的族内，取无理 $\alpha_T=\sqrt2/(T5^L)$。累计角 $\delta=2\pi\sqrt2\,5^{-L}$ 使实际行与 Cesàro 行的差为 $O(\delta^2)$。比较行的传播把线性序列 $t-1$ 乘以 $1/2$。第二坐标的物理主项为 $b\delta2^{-L}$，实际历史对角项相对它为 $O(4^L/T)$。核与正弦替换相对误差为 $O((L+1)4^L\delta^2)$。第一坐标的上界为 $O(b3^L/\sqrt T+(L+1)2^Lb\delta^2)$，也是低阶。固定参考频率的 $q<1/16$，由 Bessel 正级数尾认证及 B3.2 的正余量指数知实误差 $\sim bq^L$。族见证排除这个固定频率率的统一使用。
- 在固定超越能量族中，比较缩放角 $\delta=2\pi T\alpha$ 的真实前缀和 Volterra 端点函数 $f_L(\delta)=(I-V)^L(be^{iz})(\delta)$。$V$ 的核为 $k(z(1-u))$ 除以它在 $u\in[0,1]$ 的积分，$k(z)=e^{x(\cos z-1)}$。同一实际历史对角及右端求积误差给 $C(1+L)4^L/\sqrt T$，沿指定路径是 $O(e^{-10L})$。Taylor 的第 $j$ 个对角为 $j/(j+1)$，最高阶 $n$ 的投影系数是非零有理复系数多项式在所选超越能量处的值。故固定 $n$ 的 Taylor 系数下界为 $c_n(n/(n+1))^L$。两常数估计把该下界转到实角，损失可使几何底数任意接近 1。再用有限前缀对频率连续及正无理频率稠密，把下界移回真实族。对任意 $0<\rho<1$，取中间底数严格超过 $\max(\rho,e^{-10})$ 即可吸收离散误差，得到 $c_\rho\rho^L$ 的全晚下界。排除某个固定几何上界时须取比该上界底数更大的 $\rho$。任何 $O(T^{-\eta})$ 则由 $\rho=e^{-50\eta}$ 排除。

[B3.1/.2 主入口](B3.md) · [常值代数](../checks/B3_source_necessity.md) · [共同算术与退化族](B_PHYSICAL_FAMILY_WORST_CASE.md) · [显式近共振见证](B_NEAR_RESONANCE_DEPTH_WITNESS.md) · [无统一几何率](B_NEAR_RESONANCE_NO_GEOMETRIC_RATE.md)。

## 3. 未匹配行的首个缺式

### B3.3 的一般非周期实际度量与弱算术

设 $\xi_t=K_{tt}^{-1/2}$、$D_\xi=\operatorname{diag}\xi_t$、$\widetilde U_T=D_\xi U_TD_\xi^{-1}$。用实际 Haar 算子在同一坐标共轭后记 $\widetilde{\mathcal A}$，取 $h_0=\xi y$、$h_\ell=(I-\widetilde{\mathcal A})^\ell h_0$，$J$ 为采样。由真实更新，归一化末槽恰分成固定点、固定点传播、理想项和强迫和：
$$
\widetilde r_T^{(L)}=\widetilde r_T^*-(\widetilde U_T^L\widetilde r^*)_T+h_L(\theta_T)+\mathcal D_{T,L},\qquad
\mathcal D_{T,L}=\left[\sum_{\ell<L}\widetilde U_T^{L-1-\ell}
(\widetilde U_TJ-J(I-\widetilde{\mathcal A}))h_\ell\right]_T .
$$
真实固定点残差稳定稿的式 (5) 控制前两项对层一致趋零，理想点值随 $L$ 趋零。一般非周期实际度量的首个未证式是同一固定系统的 $\mathcal D_{T,L}\to0$ 于任意联合路径，或一条固定系统路径使它在无界前缀有实际非零下界。证明 $\sup_L\|\mathcal D_{T,L}\|\to0$ 是更强的充分接口。逐点物理尺度仅乘有界正的 $\xi_T^{-1}$。

- **有效小除数、一般非守恒跨块。** 已有作者界给全部对数路径，短层三角和在固定正幂 $L\asymp T^\beta$ 时失去衰减。使用真实层频率 $p=-1/2+iv$、$F_p=(I+p\mathcal A_G)^{-1}y$，把真实行差 $P_T\mathcal A_GF_p-A_TP_TF_p$ 乘回 $Z_t$ 得相位分子 $b_p$。一般度量强迫稿的式 (10)–(11) 把高频部分界为 $C(\int_{|v|\ge K_0\sqrt T}\|b_{-1/2+iv}\|_\infty^2\,dv)^{1/2}$。基线只有 $y\in\operatorname{ran}\mathcal A_G^{1/2}$，条带插值给每个 $s<1/2$ 的 $O(|v|^{-s})$，不足以证明该平方积分尾趋零。单椭圆、分块多频和特定总次数块的作者结果给低谱投影尾 $C\exp[-c\log(1/\epsilon)/\log\log(1/\epsilon)]$，在相应子域填上该缺式。一般跨块若同时混合保角和反保角项，实际目标会耦合到任意高总次数，首要任务是证明带这些耦合的真实半阶源向量的低谱尾，或直接证明带符号高频积分尾消失。
- **很弱算术、固定非守恒轨道。** 在群角色上 $D(K)=\max_{0<|h|\le K}|1-\lambda_h|^{-1}$。当前谱尾法在所列结构域允许 $\log D(K)=o(K/\log K)$，其中已有固定非圆 Liouville 正例。极端固定 Liouville 的共轭势中，非零系数除以小除数可能无界，证明只排除了连续共轭势方法。实际有限前缀几何和仍有 $\min(t,2/|1-\lambda_h|)$ 截断。首个可推进式是带这个截断和真实查询相位的高层频率尾，必须与实际 $F_p$ 同时估计；也可直接构造该固定系统的 $\mathcal D_{T,L}$ 无界子序列。近共振跨频率族不能承担此反例。
- **非恒定物理 source 和固定前缀的 matched row 必要性。** source 的一般差式为 $r_T^*+(-1)^L[(Q-I)^L(y-r^*)]_T$。在 $L=T-2$，留下单条链，瞬态是 $(-1)^{T-2}y_1\prod_{j=2}^T Q_{j,j-1}$。固定非零守恒单频中乘积按每步平方弦长给指数衰减，所以该路径在此系统已有原单位收敛。更浅的固定路径仍缺真实标签加权的多链带符号估计。matched row 的固定前缀若 $1-A_{TT}$ 是唯一最大对角值，首个需检查的是实际物理系数 $e_T^\top P_{1-A_{TT}}(y-r^*)$ 及它与 $r_T^*$ 和其余谱项的相消；并列时需相应广义谱块。

其中一般度量强迫、高层频率和跨块子域按作者证据列示。B3.3 两父题在 47/62 快照均为 PARTIAL，尚无该一般父域的审定联合结论。

### BP.2/BP.3 的两端证书与有效尾

- **短长接桥。** BP.2 已能逐前缀认证带符号路径，BP.3 的全整数求解包络为 $2B_*\sqrt{C_w}\,T^{C_0+1/2}e^{-L/(4Tq_{\max})}$，此行 $C_0=q_{\min}^{-1}$。两证书可在同一 $(T,L)$ 各取可用上界，仍缺中间区同目标的必要边界。先算真实 $r^*$，给求解留 $\delta$，物理全尾还要 $\|r_T^*\|\le\varepsilon-\delta$。对固定前缀可直接用 $\eta_T=1-\frac12\min a_t$ 和 $(P_T^{\rm sol})^2=\sum_{s\le T}w_s\|y_s-r_s^*\|^2/w_T$ 认证 $L_0$；若 $P_T^{\rm sol}>\delta$，取 $\lceil\log((P_T^{\rm sol})^2/\delta^2)/[-\log\eta_T]\rceil$。这只是该求解包络的充分整数。等号或数值不可判时用保守外向上界。其中 $a_t=1/Z_t$、$\eta_T\in(0,1)$，实际折扣权为 $w_t=\omega_t Z_t/K_{tt}$，$\omega_1=1,\ \omega_2=1/2$，$\omega_{t+1}=(1-a_t)\omega_t$ 对 $t\ge2$。有限周期另用 Gram 最小特征值 $\lambda_p>0$ 得 $B_*(1-2\lambda_p/[p(p+1)])^{\lfloor(T-1)/p\rfloor/2}$ 物理固定点尾。
- **一般非周期有效 $T_0$。** 需要用固定系统的有效输入认证 $\sup_{T\ge T_0}\|r_T^*\|\le\varepsilon-\delta$。已证 $\sum_t\|r_t^*\|^2/K_{tt}<\infty$ 给存在性。候选可计算充分式是对有限 $N_0$ 认证 $\|(W_g-W_{N_0})\Pi_{\mathcal S}\|_{\rm HS}\le(\varepsilon-\delta)e^{-M^2/2}$，其中 $\sup_t\|G^{1/2}z_t\|\le M$，$\mathcal S$ 是物理轨道特征的闭张成。后续投影收缩可保留这份预算。一般非周期实际 $G$ 下该证书未证明会有限终止；可改为直接认证实际物理末槽尾，无需证明整个可见 HS 强恢复。
- **算术域的另一条接桥。** 在临界权稿的共同条带算术条件下，逐层真实共轭分子 $b_\ell$ 的层差在固定解析范数中可和。对 $K_{T,j}b=[(I-U_T^j)Q_T^{-1}P_Tb]_T$，真实强迫经有限层分部求和等于 $K_{T,L}b_0+\sum_{\ell=0}^{L-2}K_{T,L-1-\ell}(b_{\ell+1}-b_\ell)$。目前逐三角多项式输入的消失和固定非圆轨道的第一层预像估计已给出。该路线缺的是 $\sup_{T,j}\|K_{T,j}\|_{\eta\to{\rm Euclid}}<\infty$，或在实际 $b_0$ 与可和层差上直接给统一支配。第一层估计单独不足以通过该层和。

[BP.2 有序传播](B_PROPAGATION_FORCING.md) · [BP.3 长深度证书](B_PROPAGATION_LONG_DEPTH.md) · [第一层预像](../checks/B_BP3_first_forcing_preimage.md) · [临界权](B_PROPAGATION_CRITICAL_TAIL.md) · [层间差](B_PROPAGATION_FORCING_VARIATION.md)。

## 4. 交接边界与证据版本

当前可称最小的量是 BP.1 的指定一步诱导常数、常值 source 的实首达及常值 matched row 在固定前缀上的渐近首达。B3.1 的固定层最终全晚必要条件保留等号分支。B3.2 的斜率是已证匹配区间，B3.5 的跨频最坏见证只排除指定增长路径上的统一几何和幂次率。其余资源数值均按当前证书标为充分。

下一项最小数学工作是针对一个**同一固定非周期实际系统**、保角与反保角同时存在且有效小除数已认证，先给真实 $y$ 的高层频率积分尾 $\int_{|v|\ge K_0\sqrt T}\|b_{-1/2+iv}\|_\infty^2\,dv=o(1)$，或给同一带符号末槽积分趋零。它直接检验一般实际度量的正幂中间区，也能用作 BP.2/BP.3 接桥比较。一般非周期 source 的有效整尾起点仍是独立工作单元。复算以有理数直接迭代常值轨道的两个因果更新，覆盖 $1\le T\le12$、$0\le L\le19$，两式与有限层非消失共 720 项精确断言通过。B3.2 指数余量以有理数复算。全范围证据来自 §2 的解析式。

下表记录本稿实际采用的证明文件。B2、BP.1、B3.1/.2/.5 及 A4 的已证明状态来自编稿快照。BP.2/.3、B3.3、B3.4 和 A3.4 的局部作者证据按其适用域引用。

| 证明入口 | 实测 SHA-256 |
| --- | --- |
| [PROPAGATION_NORM_ERRATUM.md](../baseline/PROPAGATION_NORM_ERRATUM.md) | `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957` |
| [SMALL_DIVISOR_ERRATUM.md](../baseline/SMALL_DIVISOR_ERRATUM.md) | `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb` |
| [B1_orbit_propagation.md](../../inputs/round2/results/B_exact_depth/B1_orbit_propagation.md) | `a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a` |
| [B2.md](B2.md) | `9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c` |
| [B_METRIC_ORBIT.md](B_METRIC_ORBIT.md) | `d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880` |
| [B_CONSERVING_MULTIFREQUENCY.md](B_CONSERVING_MULTIFREQUENCY.md) | `ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c` |
| [B_RESONANT_HAAR_MERGE.md](B_RESONANT_HAAR_MERGE.md) | `0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2` |
| [B_BOUNDARIES_AND_INTEGER_SCHEDULE.md](B_BOUNDARIES_AND_INTEGER_SCHEDULE.md) | `bbd1bedf9a95b94144db42cfc748ecbe12c20dd28372bd69868cc5b7c9c09099` |
| [B_PROPAGATION_CONSTANT.md](B_PROPAGATION_CONSTANT.md) | `f3dfce36005690b64b17dd6524e0619a164dbd9191c6efd12e79634b6f8969db` |
| [B_PROPAGATION_CONSTANT_general_G.md](B_PROPAGATION_CONSTANT_general_G.md) | `c07a8e646d575756a314695254520c0de56201f5538e8dcb9ea1048b66b10598` |
| [B_PROPAGATION_FORCING.md](B_PROPAGATION_FORCING.md) | `bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb` |
| [B_PROPAGATION_LONG_DEPTH.md](B_PROPAGATION_LONG_DEPTH.md) | `6c6a70ba8d1a63c56878e34fa697fc27e945de853d686723250fdffecb6b115a` |
| [B_PROPAGATION_CRITICAL_TAIL.md](B_PROPAGATION_CRITICAL_TAIL.md) | `4ffcf2e7d0fde38fefc548b9f60acacf76f7693fa25b5035a95bdcbc99c835aa` |
| [B_PROPAGATION_FORCING_VARIATION.md](B_PROPAGATION_FORCING_VARIATION.md) | `5877a1d557677052f45705999ee4791a1382c2d9b9f51d1298a08be0bd51032a` |
| [B_BP3_first_forcing_preimage.md](../checks/B_BP3_first_forcing_preimage.md) | `af71cdcbee00e1dfc7d452329b642eb49d29ba294f0d30d9f77e8c537ecd938a` |
| [B_SOURCE_MATCHEDROW.md](B_SOURCE_MATCHEDROW.md) | `0ebb6d8f12090aa0ccb5030043d1bd55728cc732e1ea5f1530b8379ede44d44b` |
| [B3.md](B3.md) | `a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac` |
| [B3_matchedrow_joint.md](B3_matchedrow_joint.md) | `b3d8df9b168cb1acf08efd886c064847071b14e975c35bbdbe18125881c54443` |
| [B3_matchedrow_aperiodic.md](B3_matchedrow_aperiodic.md) | `8d089930a7aee836d114ac5f713009b11334c52c573ec8eece980e220c1c1861` |
| [B3_matchedrow_residual_stability.md](B3_matchedrow_residual_stability.md) | `004f45ef46a3caa992dd04673ce3b791a1877f1d82e09f8223b2a34a0b5e9b96` |
| [B3_matchedrow_general_metric_forcing.md](B3_matchedrow_general_metric_forcing.md) | `9c500ed74c3003530221df244bd90d98528c7541b91af312d45d18e686750f3f` |
| [B3_general_metric_resolvent_high_frequency.md](B3_general_metric_resolvent_high_frequency.md) | `b073434c30a6fa31bc51d573bfb19a17f68f1914e5164054ead409774fd088c3` |
| [B3_general_metric_cross_block.md](B3_general_metric_cross_block.md) | `60df4a5eedbe4f8eb36b5b0c058c573679d41484832292f23ba8017ca80d3740` |
| [B3_source_necessity.md](../checks/B3_source_necessity.md) | `76a8e9328c9a3c7ea6c909bee40ac1bcd0f7537347a1a63d0376217f27abce0e` |
| [B_PHYSICAL_FAMILY_WORST_CASE.md](B_PHYSICAL_FAMILY_WORST_CASE.md) | `3b093e7619c908b76768ebd23d0075ab3461c9de1eda5aa373f7c2fec5da5c01` |
| [B_NEAR_RESONANCE_DEPTH_WITNESS.md](B_NEAR_RESONANCE_DEPTH_WITNESS.md) | `fe13ce1122bc6ca12001c7d09b09b80477720b9b60963dc22ac9353f6c39b08e` |
| [B_NEAR_RESONANCE_NO_GEOMETRIC_RATE.md](B_NEAR_RESONANCE_NO_GEOMETRIC_RATE.md) | `00a539b298e96486932276eef93b7c510cae5dc9b941744c60f2d7cf091adbe7` |
| [A3.md](A3.md) | `5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588` |
| [A3_decay_and_boundary.md](A3_decay_and_boundary.md) | `cbd48a053e76fbd2e558f7e3185f867793a93ab2f91c91b6f7c3b740702e0af1` |
| [A3_growth.md](A3_growth.md) | `fdc87ec0b9cbeb64ade7645900e5d9f085c9263bfa3b82fc3a460b17fcdca6d0` |
| [A3_boundaries_and_contracts.md](A3_boundaries_and_contracts.md) | `1bbd21018f8b6617bc4a480321ca3c4632777b4068886ea6765714a54f62d16e` |
| [A4.md](A4.md) | `9e71d1f1a71b437c3d4d730bbb85b7365b1d265a9c2e6f4c3a8f010e4e55b205` |
