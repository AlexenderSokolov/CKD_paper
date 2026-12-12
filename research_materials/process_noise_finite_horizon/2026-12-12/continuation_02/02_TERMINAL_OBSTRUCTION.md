# T2｜同族有限前缀的末槽必要障碍

**日期：2026-12-12。状态：作者完成，待独立复核。**

本文给出原共享守恒系统族内部的一个有限前缀反例：固定非零创新幅度，只把一个均值为零的脉冲安排在末次预测的严格过去位置 \(H-1\)，则平均干净平方误差按 \(H^{-1}\) 下降，而第 \(H\) 次更新前的干净平方误差恒为该脉冲的平方幅度。所有查询来自同一系统的真实连续轨迹；使用原几何、实际指数核、指定目标 \(W_g\) 和单位增益 source。

**量词预告。** 本文证明的是“对每个有限 \(H\)，存在一个合法前缀分布”；改变 \(H\) 时，脉冲时刻也改变。它排除允许把固定创新预算安排在任意严格过去位置时的统一末槽衰减，不能据此声称某个固定无限噪声过程的末槽误差不收敛，更不能声称每个合法噪声模型都有正的干净误差底。

## 1. 继承的对象、时序与记号

系统和概率合同来自 [01_STATE_KERNEL.md，§1–§4](../01_STATE_KERNEL.md)；source、指定目标和严格过去预算来自 [02_SOURCE_ENERGY.md，§0–§3、§5](../02_SOURCE_ENERGY.md)。本稿按 [本批次共同计划](00_PLAN.md) 使用标签权重 \(\vartheta_{s,H}\)、状态重构缺陷 \(\zeta_H\) 和特征残留 \(R_H^\phi\)。以下实际需要的反例计算均在稿内证明。

固定 \(d\ge2\)、\(|\tau|<1\)，保持

\[
G=\begin{pmatrix}I_d&\tau I_d\\ \tau I_d&I_d\end{pmatrix},\qquad
A_1=\tau(Q-I_d),\quad A_2=Q,\quad B=[A_1\ A_2],
\]
\[
z_t=(x_t,x_{t-1}),\qquad
x_{t+1}=A_1x_t+A_2x_{t-1}+\xi_t,\qquad
y_t=x_{t+1},\quad \mu_t=Bz_t.
\tag{T2.1}
\]

令 \(R=G^{1/2}\)，使用原 Fock 特征

\[
\phi_G(z)=\bigoplus_{k\ge0}\frac{(Rz)^{\otimes k}}{\sqrt{k!}},
\quad
K_G(z,w)=\langle\phi_G(z),\phi_G(w)\rangle=e^{z^\top Gw},
\quad
\kappa_t=K_G(z_t,z_t).
\]

指定目标仍为 \(W_g=BR^{-1}\pi_1\)，故
\(W_g\phi_G(z)=Bz\) 且
\(a_0=\|W_g\|_{\rm HS}^2=d/(1-\tau^2)\)；没有为反例另选目标延拓。写 \(\phi_t=\phi_G(z_t)\)。单位增益 source 为

\[
W_0=0,\qquad
v_t^*=W_{t-1}\phi_t,\qquad
W_t=W_{t-1}
+\frac{(y_t-W_{t-1}\phi_t)\phi_t^*}{\kappa_t}.
\tag{T2.2}
\]

干净误差与实际下一状态误差分别为

\[
e_t=\mu_t-v_t^*,\qquad r_t=y_t-v_t^*=e_t+\xi_t,\qquad
\mathcal A_H=\frac1H\sum_{t=1}^H\|e_t\|^2.
\tag{T2.3}
\]

这里 \(e_t\) 表示误差向量。为避免与它混淆，下文欧氏坐标单位向量记为 \(\mathbf e_1,\mathbf e_2\)。

## 2. FH-T2.1｜固定系统、固定初态、一个严格过去脉冲

**命题。** 对任意固定 \(d\ge2\)、\(|\tau|<1\)、幅度 \(b>0\) 和整数 \(H\ge2\)，存在满足 B-MDS 的长度 \(H\) 创新序列，使同一真实轨迹上的单位增益 source 逐路径满足

\[
\boxed{
\|z_1\|_G^2=1,\qquad
\|e_H\|^2=b^2,\qquad
\mathcal A_H=\frac{1/[2(1+\tau)]+b^2}{H}.}
\tag{T2.4}
\]

这些前缀可共用 \(Q=I_d\) 和同一个确定初态；总严格过去幅度预算为 \(b\)，总严格过去平方幅度和条件方差预算均为 \(b^2\)，且当前创新 \(\xi_H=0\)。结论在两个可能的创新符号上完全相同。

### 2.1 构造与条件零均值

取

\[
Q=I_d,\qquad A_1=0,\quad A_2=I_d,\quad B=[0\ I_d],
\qquad x_{t+1}=x_{t-1}+\xi_t.
\tag{T2.5}
\]

令

\[
u=\frac{\mathbf e_1}{\sqrt{2(1+\tau)}},\qquad
c:=\|u\|^2=\frac1{2(1+\tau)},\qquad x_0=x_1=u.
\]

因 \(\tau>-1\)，\(c\) 为正的有限数，且

\[
\|(u,u)\|_G^2
=2(1+\tau)\|u\|^2=1.
\tag{T2.6}
\]

在两点概率空间上取随机符号 \(\varepsilon\)，满足
\(\Pr(\varepsilon=1)=\Pr(\varepsilon=-1)=1/2\)，并定义

\[
\xi_t=\begin{cases}
\varepsilon b\,\mathbf e_2,&t=H-1,\\
0,&1\le t\le H,\ t\ne H-1.
\end{cases}
\qquad
\delta:=\xi_{H-1}.
\tag{T2.7}
\]

取自然信息

\[
\mathcal F_t^-=\sigma(\xi_1,\ldots,\xi_{t-1}),\qquad
\mathcal F_t=\sigma(\xi_1,\ldots,\xi_t),
\tag{T2.8}
\]

空生成集对应平凡信息，确定初态也包含在其中。这样
\(\mathcal F_t^-\subseteq\mathcal F_t=\mathcal F_{t+1}^-\)。
在 \(t=H-1\) 前没有随机信息，故
\(\mathbb E[\xi_{H-1}\mid\mathcal F_{H-1}^-]=0\)；
其余创新恒为零，条件均值也为零。更精确地，

\[
\|\xi_t\|\le b_t^{(H)}:=b\,\mathbf 1_{\{t=H-1\}},\qquad
\mathbb E[\|\xi_t\|^2\mid\mathcal F_t^-]
=\sigma_t^2:=
b^2\,\mathbf 1_{\{t=H-1\}}.
\tag{T2.9}
\]

因此满足 B-MDS，且预算是确定数。这里的 \(b^2\) 是整个向量的能量；不乘维数 \(d\)。初态、系统参数和过去标签均没有提前揭示符号 \(\varepsilon\)。在 \(t=H\) 时，符号已经属于过去信息，这是合法的。

### 2.2 真实状态传播与干净目标

由 \(x_0=x_1=u\)、递推 (T2.5) 及
\(\xi_1=\cdots=\xi_{H-2}=0\)，直接归纳得到

\[
x_t=u\quad(0\le t\le H-1),\qquad
x_H=u+\delta,\qquad x_{H+1}=u.
\tag{T2.10}
\]

最后两个等式分别使用第 \(H-1\) 步脉冲和第 \(H\) 步的 \(\xi_H=0\)。特别地，

\[
z_t=z^\circ:=(u,u)\quad(1\le t\le H-1),\qquad
z_H=(u+\delta,u),\qquad z_{H+1}=(u,u+\delta).
\tag{T2.11}
\]

这不是冻结旧无噪输入后只改一条标签：脉冲实际生成 \(x_H\)，并且第 \(H\) 次查询确实使用受扰状态 \(z_H\)。第 \(H+1\) 个状态仍带有该脉冲，没有重置轨迹。

因为 \(B=[0\ I_d]\)，所有相关位置的干净目标和标签为

\[
\mu_t=x_{t-1}=u\quad(1\le t\le H),\qquad
y_t=\begin{cases}
u+\delta,&t=H-1,\\
u,&1\le t\le H,\ t\ne H-1.
\end{cases}
\tag{T2.12}
\]

在末次查询中，脉冲改变第一状态块，干净目标选择第二状态块。因此 \(\mu_H=u\)，尽管 \(z_H\ne z^\circ\)。

### 2.3 实际指数核与源归一化权重

由 \(u\perp\delta\)，对所有 \(s,t<H\) 有

\[
z_t^\top Gz_s=1,\qquad K_G(z_t,z_s)=e,\qquad\kappa_s=e.
\]

末次交叉内积必须按受扰状态计算：

\[
\begin{aligned}
(z^\circ)^\top Gz_H
&=u^\top(u+\delta)+\tau u^\top u
+\tau u^\top(u+\delta)+u^\top u\\
&=2(1+\tau)\|u\|^2+(1+\tau)u^\top\delta
=1.
\end{aligned}
\tag{T2.13}
\]

末次自核则发生变化：

\[
\|z_H\|_G^2
=\|u+\delta\|^2+\|u\|^2+2\tau(u+\delta)^\top u
=1+b^2,\qquad \kappa_H=e^{1+b^2}.
\tag{T2.14}
\]

因此

\[
\boxed{
q_{H,s}:=\frac{K_G(z_H,z_s)}{\kappa_s}=1
\quad(1\le s<H),\qquad
\frac{K_G(z_{H-1},z_H)}{\kappa_{H-1}}=1.}
\tag{T2.15}
\]

这里分母是源位置 \(s\) 的自核。若误用末查询自核 \(\kappa_H\)，会得到不同权重，已经改变算法。全部查询的实际半径为
\(\max_{t\le H}\|z_t\|_G=\sqrt{1+b^2}\)，不随 \(H\) 增长。

### 2.4 全部 source 更新与末次预测

记 \(\phi^\circ=\phi_G(z^\circ)\)，则
\(\|\phi^\circ\|^2=e\)。所有已见标签位置 \(t<H\) 使用同一特征 \(\phi^\circ\)。从 \(W_0=0\) 出发，归纳可得

\[
\boxed{W_t=\frac{y_t(\phi^\circ)^*}{e}
\quad(1\le t\le H-1).}
\tag{T2.16}
\]

事实上首步由 (T2.2) 直接得到该式。若它对 \(t-1\) 成立，则
\(W_{t-1}\phi^\circ=y_{t-1}\)，故

\[
W_t=\frac{y_{t-1}(\phi^\circ)^*}{e}
+\frac{(y_t-y_{t-1})(\phi^\circ)^*}{e}
=\frac{y_t(\phi^\circ)^*}{e}.
\]

因此当 \(H\ge3\) 时，首步用 \(y_1=u\) 建立
\(W_1=u(\phi^\circ)^*/e\)；第 \(2,\ldots,H-2\) 步标签仍为 \(u\)，更新增量为零；第 \(H-1\) 步残差为 \(\delta\)，将算子改为

\[
W_{H-1}=\frac{(u+\delta)(\phi^\circ)^*}{e}.
\tag{T2.17}
\]

空索引范围不含任何更新。对于 \(H=2\)，首个标签已经是 \(u+\delta\)，(T2.17) 由首步直接成立，不需要此前有一个干净更新。

第 \(H\) 次预测尚未见 \(y_H\)，只使用 \(W_{H-1}\) 和当前可见的 \(z_H\)。用 (T2.13)，

\[
\boxed{
v_H^*=W_{H-1}\phi_H
=(u+\delta)\frac{K_G(z^\circ,z_H)}e
=u+\delta,\qquad
e_H=\mu_H-v_H^*=-\delta.}
\tag{T2.18}
\]

故 \(\|e_H\|^2=b^2\) 逐路径成立。

### 2.5 历史标签权重、重构缺陷与特征残留

为明确区分“每个原始核比均为 \(1\)”与“最终标签系数”，令
\(\nu_t=\phi_t/\sqrt{\kappa_t}\)、\(P_t=I-\nu_t\nu_t^*\)，并保持有序右乘积
\(\mathcal P_{a:b}=P_aP_{a+1}\cdots P_b\)，空乘积为 \(I\)。
由 (T2.2)，

\[
W_t=W_{t-1}P_t+\frac{y_t\nu_t^*}{\sqrt{\kappa_t}}.
\]

从 \(W_0=0\) 展开至 \(H-1\) 并作用于 \(\phi_H\)，得到

\[
v_H^*=\sum_{s<H}\vartheta_{s,H}y_s,\qquad
\vartheta_{s,H}
=\frac{\nu_s^*\mathcal P_{s+1:H-1}\phi_H}{\sqrt{\kappa_s}}.
\tag{T2.19}
\]

本例的历史 \(\nu_s=\nu^\circ:=\phi^\circ/\sqrt e\) 和 \(P_s=P^\circ\) 全部相同，且
\((\nu^\circ)^*P^\circ=0\)。因此若 \(s\le H-2\)，右乘积至少含一个 \(P^\circ\)，故 \(\vartheta_{s,H}=0\)；最后一项为空乘积，由 (T2.15) 得

\[
\boxed{\vartheta_{s,H}=0\ (1\le s\le H-2),\qquad
\vartheta_{H-1,H}=1.}
\tag{T2.20}
\]

历史标签被每次单位增益拟合覆盖，因而最终只有最近一个标签保留。特别地，(T2.20) 在 \(H=2\) 时只含 \(\vartheta_{1,2}=1\)。

据此，

\[
\zeta_H:=z_H-\sum_{s<H}\vartheta_{s,H}z_s=(\delta,0),\qquad
B\zeta_H=0,\qquad
\sum_{s<H}\vartheta_{s,H}\xi_s=\delta.
\tag{T2.21}
\]

将 \(y_s=Bz_s+\xi_s\) 代入 (T2.19)，直接重得
\(e_H=B\zeta_H-\sum_{s<H}\vartheta_{s,H}\xi_s=-\delta\)。
这同时说明：本例的物理目标重构项已精确为零，末槽误差来自未被压低的最近创新系数。

另外，因 \(H-1\ge1\)，有 \((P^\circ)^{H-1}=P^\circ\)，故

\[
R_H^\phi=\mathcal P_{1:H-1}\phi_H
=\phi_H-\phi^\circ,\qquad
\|R_H^\phi\|^2=e^{1+b^2}-e.
\tag{T2.22}
\]

于是直接核验

\[
\sum_{s<H}\kappa_s\vartheta_{s,H}^2=e
=\kappa_H-\|R_H^\phi\|^2.
\]

以上为实际 Fock 特征的计算，没有将其替换为线性核或归一化查询核。

### 2.6 全前缀误差、\(H=2\) 与当前创新为零

首步 \(v_1^*=0\)，所以 \(e_1=u\)。若 \(H\ge3\)，在第 \(2,\ldots,H-1\) 次预测前已有相同特征处的干净标签 \(u\)，因此这些位置 \(v_t^*=\mu_t=u\)，干净误差为零。结合末次误差，

\[
e_1=u,\qquad
e_t=0\ (2\le t\le H-1),\qquad
e_H=-\delta,
\tag{T2.23}
\]

其中中间范围在 \(H=2\) 时为空。这证明
\(\mathcal A_H=(c+b^2)/H\)，完成 (T2.4) 的证明。

为单独核验最短边界，\(H=2\) 的全部时序为

| 位置 | 可见查询 | 更新前预测 | 干净目标 | 本步标签与更新 |
| --- | --- | --- | --- | --- |
| \(t=1\) | \((u,u)\) | \(v_1^*=0\) | \(u\) | 揭晓 \(y_1=u+\delta\)，随后 \(W_1=(u+\delta)(\phi^\circ)^*/e\) |
| \(t=2\) | \((u+\delta,u)\) | \(v_2^*=u+\delta\) | \(u\) | 预测完成后才揭晓 \(y_2=u\)；该标签不参与 \(v_2^*\) |

此时 \(\|e_1\|^2=c\)、\(\|e_2\|^2=b^2\)，因此平均值确为 \((c+b^2)/2\)。

由于 \(\xi_H=0\)，末槽的真实下一状态误差也满足

\[
r_H=e_H,\qquad
\mathbb E[\|r_H\|^2\mid\mathcal F_H^-]
=\|e_H\|^2=b^2,\qquad
\mathbb E[\|\xi_H\|^2\mid\mathcal F_H^-]=0.
\tag{T2.24}
\]

因此这里的末槽误差不是不可预测的当前创新方差所致。第 \(H-1\) 步创新在末次预测时已属于过去，却通过标签拟合及真实状态传播留下了误差。若随后执行第 \(H\) 次更新，source 的同槽拟合会给出 \(W_H\phi_H=y_H=u\)；这不改变已经发生的更新前误差。

顺带可逐路径核对实际下一状态的平均误差：

\[
\frac1H\sum_{t=1}^H\|r_t\|^2=\frac{c+2b^2}{H}.
\tag{T2.25}
\]

当 \(H\ge3\) 时，额外的 \(b^2\) 来自第 \(H-1\) 槽；当 \(H=2\) 时，
\(r_1=u+\delta\)，由 \(u\perp\delta\) 得 \(\|r_1\|^2=c+b^2\)，所以同一公式仍成立。

## 3. 精确量词：排除了什么，没有排除什么

固定 \(d\ge2\)、\(|\tau|<1\) 及 \(b>0\)。
记 \(\mathbb P_H\) 为上述“脉冲放在 \(H-1\)”的前缀分布。命题给出

\[
\boxed{
\forall H\ge2,\ \exists\mathbb P_H:\quad
\mathbb P_H\!\left\{
\|e_H\|^2=b^2,\quad
\mathcal A_H=\frac{c+b^2}{H}
\right\}=1.}
\tag{T2.26}
\]

这里 \(Q=I_d\)、\(x_0=x_1=u\)、\(G\)、\(W_g\)、source 算法、初态能量 \(1\)、总幅度预算 \(b\)、总平方预算 \(b^2\) 及实际查询半径上界 \(\sqrt{1+b^2}\) 全部可固定；变化的是创新脉冲相对于时域的位置。

因此，对任意 \(\epsilon>0\) 和整数 \(N\ge2\)，取整数
\(H\ge\max\{N,(c+b^2)/\epsilon\}\)，便存在满足上述全部固定限制的前缀，使

\[
\mathcal A_H\le\epsilon,\qquad \|e_H\|^2=b^2
\quad\text{几乎处处}.
\tag{T2.27}
\]

具体排除以下推断。

1. **仅由小平均风险推出小末槽风险。** 不存在适用于上述全部有限前缀、在平均风险趋零时也趋零的无时域因子模量 \(f\)，使 \(\|e_H\|^2\le f(\mathcal A_H)\)。因为沿 (T2.26) 右端趋零而左端恒为 \(b^2\)。一般恒等的粗界 \(\|e_H\|^2\le H\mathcal A_H\) 当然没有被排除。
2. **允许任意安排固定过去预算时，仅由增加历史长度得到统一末槽衰减。** 若 \(\mathscr C_H(b)\) 是包含本例的所有合法长度 \(H\) 前缀的类，即使附加相同初态、相同系统、总幅度和平方预算限制以及相同查询半径上界，也有
   \[
   \sup_{\mathbb P\in\mathscr C_H(b)}
   \mathbb E_{\mathbb P}\|e_H\|^2\ge b^2
   \quad\text{对每个 }H\ge2.
   \tag{T2.28}
   \]
   因此不存在对该类统一有效的末槽上界 \(U_H\to0\)。
3. **上述统一结论的高概率版本。** 对任意固定置信失败水平 \(0<\alpha<1\) 和任意确定阈值 \(u_H\to0\)，一旦 \(u_H<b^2\)，就有
   \(\mathbb P_H\{\|e_H\|^2\le u_H\}=0<1-\alpha\)。同一反例同时排除在该类上统一趋零的高概率阈值。

“增加干净历史”在这里指：随着 \(H\) 增大，脉冲前有 \(H-2\) 个干净标签，脉冲始终位于末次查询的前一个位置。没有在脉冲后增加多个干净更新。因此本例不排除额外控制最近创新、在脉冲之后增加有效更新、或满足其他明确末槽条件时得到更小误差。

必须保留以下量词边界。

- **并非单一无限过程的渐近反例。** 可以对每个固定脉冲时刻 \(j\) 定义一个无限过程：仅 \(\xi_j=\pm b\mathbf e_2\)，其后创新恒为零并按原递推延续。本稿只评价这个过程的 \(H=j+1\) 槽。式 (T2.26) 随 \(H\) 改变所选择的过程，未证明存在一个固定 \(\mathbb P\) 使 \(\|e_H\|^2=b^2\) 对任意大的 \(H\) 都成立，也没有研究任一固定过程之后的极限。
- **并非所有噪声模型的普遍干净误差底。** B-MDS 只有上界合同，允许创新为零。本例中间干净误差本来就为零；全零创新时，同一个系统从第二次查询起也有零干净误差。反例中的正误差来自一个明确且非零的脉冲。
- **并非所有预测器的信息论下界。** 本稿分析指定的单位增益 source；没有对所有预测器取下确界。也没有把未知真实 \(Q\)、\(B\) 或创新实现值提供给预测器。
- **并非否定带有额外时序限制的固定预算表。** \(b_t^{(H)}\) 随 \(H\) 移动。若某个命题预先固定一张预算表、要求末端预算衰减，或要求脉冲距末槽足够远，本稿不自动反驳该命题；需重新核验其条件和量词。

这只是原系统族的一个有限前缀障碍，不展开任何特殊周期、频率或长期轨道课题。

## 4. 最近创新的直接系数与可验证的必要项

对任意合法轨迹和任意 \(H\ge2\)，不要求本例的特殊初态，最后一次已见标签的系数由空乘积直接给出：

\[
\boxed{
\vartheta_{H-1,H}
=q_H^{\rm last}
:=\frac{K_G(z_H,z_{H-1})}{\kappa_{H-1}}
=\exp\!\left(z_H^\top Gz_{H-1}-\|z_{H-1}\|_G^2\right)>0.}
\tag{T2.29}
\]

它可由第 \(H\) 次预测时已见的查询状态和 \(G\) 计算。直接将第 \(H-1\) 次更新作用于 \(\phi_H\)，也得到

\[
v_H^*
=W_{H-2}\phi_H
+q_H^{\rm last}\bigl(y_{H-1}-W_{H-2}\phi_{H-1}\bigr).
\tag{T2.30}
\]

故若定义

\[
d_H^{\rm rem}
:=
B(z_H-q_H^{\rm last}z_{H-1})
-W_{H-2}(\phi_H-q_H^{\rm last}\phi_{H-1}),
\]

则有精确逐路径分解

\[
\boxed{e_H=d_H^{\rm rem}-q_H^{\rm last}\xi_{H-1}.}
\tag{T2.31}
\]

这个等式没有把 \(q_H^{\rm last}\) 或 \(d_H^{\rm rem}\) 当作与 \(\xi_{H-1}\) 独立的量：它们通过受扰查询 \(z_H\) 依赖最近创新。不能直接对 (T2.31) 套用 MDS 来删掉交叉项。

有两种不同层级的必要结论，需要区分。

**对指定幅度证书的必要条件。** 本批次的可观测合同证书为

\[
\mathcal C_H
=\frac{\|\zeta_H\|_G}{\sqrt{1-\tau^2}}
+\sum_{s<H}|\vartheta_{s,H}|b_s.
\tag{T2.32}
\]

因为右侧各项非负，且最后一项由 (T2.29) 给出，

\[
\mathcal C_H\ge q_H^{\rm last}b_{H-1}.
\tag{T2.33}
\]

所以 \(\mathcal C_H\to0\) 必须有
\(q_H^{\rm last}b_{H-1}\to0\)。这是对该证书趋零的可验证必要项，不是任意真实误差趋零的必要条件：上界预算可能不紧，真实向量项也可能相互抵消。

本例中 \(q_H^{\rm last}=1\)、\(b_{H-1}=b\)、\(\|\zeta_H\|_G=b\)，故证书精确代入为

\[
\mathcal C_H=b\left(1+\frac1{\sqrt{1-\tau^2}}\right).
\tag{T2.34}
\]

它确实不随新增干净前史消失。实际 \(B\zeta_H=0\)，而族统一范数上界仍按非零 \(\|\zeta_H\|_G\) 计费，所以证书在此并不等于真实误差 \(b\)。

**有额外下界信息时，对实际误差的必要条件。** 从 (T2.31) 的反三角不等式直接得到

\[
\|e_H\|\ge
\bigl(q_H^{\rm last}\|\xi_{H-1}\|-\|d_H^{\rm rem}\|\bigr)_+,
\qquad (a)_+:=\max\{a,0\}.
\tag{T2.35}
\]

若另有明确且有效的下界 \(\|\xi_{H-1}\|\ge\ell_{H-1}\)，以及可验证的上界
\(\|d_H^{\rm rem}\|\le D_H\)，则达到 \(\|e_H\|\le\epsilon\) 的必要条件是

\[
q_H^{\rm last}\ell_{H-1}\le\epsilon+D_H.
\tag{T2.36}
\]

例如利用原系统族的
\(\|BG^{-1/2}\|_{\rm op}=1/\sqrt{1-\tau^2}\)，可取只使用已见查询、已见标签、source 算子和 \(G\) 的上界

\[
D_H=
\frac{\|z_H-q_H^{\rm last}z_{H-1}\|_G}{\sqrt{1-\tau^2}}
+\|W_{H-2}(\phi_H-q_H^{\rm last}\phi_{H-1})\|.
\tag{T2.37}
\]

第二项等于两次已有 source 函数求值之差的范数，可用已见标签和有限核值计算；不需要访问无限维特征坐标。式 (T2.36) 的创新下界是额外合同，不能由原 B-MDS 的幅度上界 \(b_{H-1}\) 推出。

在本例中可直接用 (T2.21) 和
\(W_{H-2}(\phi_H-\phi^\circ)=0\) 验证
\(d_H^{\rm rem}=0\)：当 \(H=2\) 时 \(W_{H-2}=W_0=0\)，当 \(H\ge3\) 时 \(W_{H-2}=u(\phi^\circ)^*/e\)，而
\(\langle\phi^\circ,\phi_H-\phi^\circ\rangle=e-e=0\)。
再用 \(\|\xi_{H-1}\|=b\)，得到实际误差达标的精确必要且充分条件 \(b\le\epsilon\)。这只是所构造有限前缀上的陈述。

## 5. 与既有能量及平均风险定理的相容性

首先核对 [FH-L2 的严格过去预算](../02_SOURCE_ENERGY.md)。
本例的末查询自核与脉冲位置自核不同，所以精确归一化量为

\[
\mathcal N_H
=\sum_{t\le H}\frac{\|e_t\|^2}{\kappa_t}
=\frac ce+\frac{b^2}{e^{1+b^2}},\qquad
S_{H-1}
=\sum_{s<H}\frac{\|\xi_s\|^2}{\kappa_s}
=\frac{b^2}{e}.
\tag{T2.38}
\]

由于

\[
\frac c{a_0}=\frac{1-\tau}{2d}<1,\qquad
\frac{b^2}{e^{1+b^2}}\le\frac{b^2}e,
\]

确有
\(\mathcal N_H\le a_0+S_{H-1}\)。
还可从 (T2.17) 直接计算

\[
\|W_g-W_{H-1}\|_{\rm HS}^2
=a_0-\frac ce+\frac{b^2}e,
\tag{T2.39}
\]

因为
\(\langle W_g,W_{H-1}\rangle_{\rm HS}
=\langle W_g\phi^\circ,u+\delta\rangle/e=c/e\)，且
\(\|W_{H-1}\|_{\rm HS}^2=(c+b^2)/e\)。
于是末次预测使用的剩余投影能量为

\[
c_H=\|(W_g-W_{H-1})P_H\|_{\rm HS}^2
=a_0-\frac ce+\frac{b^2}e-\frac{b^2}{e^{1+b^2}}\ge0,
\]

并逐项验证
\(\mathcal N_H=a_0+S_{H-1}-c_H\)。末槽 \(b^2\) 没有违反归一化能量预算。

其次，与上一轮 [联合指数势–能量平均风险定理 FH-J2–FH-J4](../continuation_01/01_EXPONENTIAL_POTENTIAL.md) 完全相容。本例的精确平均风险已经是
\((c+b^2)/H\)。若还希望落在旧稿显式小预算界 (J.52) 的适用域，只须固定
\(0<b^2<1/2\)。取该稿主合同允许的标量代理
\(v_t=(b_t^{(H)})^2\)，则
\(q_H=\sum_{s<H}v_s=b^2\)、\(r_0^2=1\)、
\(\mathsf B_{H-1}=b^2\)，旧定理给出

\[
\mathbb E\mathcal A_H
\le
\frac{a_0e+b^2}{H(1-2b^2)^d}
\exp\!\left(\frac{2b^2}{1-2b^2}\right).
\tag{T2.40}
\]

右侧是常数乘 \(H^{-1}\)，而本例仍有
\(\mathbb E\|e_H\|^2=b^2\)。两者没有冲突：平均风险允许有限总误差集中在少数位置；仅从平均界能够直接推出的是
\(\mathbb E\|e_H\|^2\le H\,\mathbb E\mathcal A_H\)，并非一个趋零的末槽界。

本稿因此只补上平均风险结论不能自动升级为统一末槽结论的必要障碍。要得到末槽精度，需使用实际末槽重构和噪声传播条件，或另立更强的模型条件。本稿没有新增训练、参数扫描、随机采样或算法，也没有改动旧材料。

**作者完成，待非作者独立复核。复核重点：真实状态传播、\(H-1\) 标签计数、源自核分母、最后标签权重、\(H=2\) 首步脉冲、条件均值信息集、随时域变化的前缀分布量词，以及与平均风险定理的相容性。**
