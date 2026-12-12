# R3｜原 CKD 末次预测的可见物理置信区间

日期：2026-12-12。作者证明稿；最终采用状态由独立复核及对应哈希确定。

## 1. 问题与对象

本稿研究原 source 已经给出的预测究竟离干净物理目标多远。共享系统族、完整指数核及 source 更新保持。拟合出的辅助系统只用于计算该预测的证书。

令

$$
z_s=(x_s,x_{s-1}),\quad
x_{s+1}=\tau(Q-I)x_s+Qx_{s-1}+\xi_s,\quad
Q^\top Q=I_d,\quad |\tau|<1.
$$

初态固定，当前状态在创新揭晓之前可见。已知条件创新合同为
时序采用嵌套 sigma 代数 \(\mathcal F_s^-\subseteq\mathcal F_s\subseteq\mathcal F_{s+1}^-\)：\(z_s\) 为 \(\mathcal F_s^-\)-可测，\(\xi_s\) 为 \(\mathcal F_s\)-可测。以下逐次条件期望均相对于此顺序。

$$
\mathbb E[\xi_s\mid\mathcal F_s^-]=0,\qquad
\|\xi_s\|\le b.
\tag{PC.1}
$$

更一般地，可以直接假设一个预先已知、与 s 无关的条件线性 MGF 代理 \(\sigma\)：

$$
\mathbb E[\exp(u^\top\xi_s)\mid\mathcal F_s^-]
\le \exp(\sigma^2\|u\|^2/2)\quad\text{对所有 }u\in\mathbb R^d.
\tag{PC.2}
$$

条件分布取支持所有可预见方向的共同版本。对 (PC.1)，令 a=b‖u‖，标量 X=uᵀξ_s 满足 |X|≤a 且条件均值为零。指数函数在 [−a,a] 上的端点弦界给条件期望至多 cosh(a)≤exp(a²/2)（a=0 直接成立）。因此 B-MDS 合同给出 \(\sigma=b\)。对事先固定的变幅度日程，可保守取 \(\sigma=\max_{s<H}b_s\)。

第 H 个查询只使用 H−1 个过去标签 \(y_s=x_{s+1}\)。原算法的预测记作

$$
v_H^*=W_{H-1}\phi_G(z_H)
=\sum_{s<H}\vartheta_{s,H}y_s,\qquad
e_H=Bz_H-v_H^*.
\tag{PC.3}
$$

\(\vartheta\) 仍是原 source 的精确历史标签权重。

## 2. 共享族给出的可见回归

定义输入、响应

$$
r_s=x_{s-1}+\tau x_s,\qquad
u_s=y_s+\tau x_s.
$$

则原动力学精确等价于

$$
\boxed{u_s=Qr_s+\xi_s.}
\tag{PC.4}
$$

\(r_s\) 在创新 \(\xi_s\) 之前可见。对 \(s<H\)，\(u_s\) 也已被观察。查询方向 \(r_H\) 可以依赖全部过去创新；下面的事件将同时控制所有方向。

固定 \(\lambda>0\)，在读取当前轨迹之前声明。令

$$
\mathsf S_H=\lambda I_d+\sum_{s<H}r_sr_s^\top,\qquad
\widehat Q_H=
\left(\sum_{s<H}u_sr_s^\top\right)\mathsf S_H^{-1},
\tag{PC.5}
$$

以及

$$
\chi_H(\delta)=
\sqrt{d\log\det(\lambda^{-1}\mathsf S_H)+2\log(1/\delta)}.
\tag{PC.6}
$$

辅助估计 \(\widehat Q_H\) 不要求正交。它和 R2 的正交 Procrustes 候选使用不同符号、承担不同作用。

## 3. PC-T1：一个矩阵事件同时控制全部查询方向

**定理。** 固定 H、\(\lambda>0\)、\(\delta\in(0,1)\) 及模型中的真实固定 Q。在 (PC.2) 下，以概率至少 \(1-\delta\)，下式对全部 \(a\in\mathbb R^d\) 同时成立：

$$
\|(\widehat Q_H-Q)a\|
\le
\mathcal R_H(a)
:=
\sigma\chi_H(\delta)\sqrt{a^\top \mathsf S_H^{-1}a}
+\lambda\|\mathsf S_H^{-1}a\|.
\tag{PC.7}
$$

因此可以把观察全部前缀后得到的 \(a=r_H\) 代入，无需把它当作可预见噪声乘子，也无需为方向选择另付失败概率。

### 3.1 完整概率证明

先设 \(\sigma>0\)。记

$$
M_H=\sum_{s<H}\xi_sr_s^\top.
$$

对任意确定矩阵 \(A\in\mathbb R^{d\times d}\)，(PC.2) 与 \(r_s\) 的可预见性给出

$$
\mathbb E\exp\left\{
\sigma^{-1}\operatorname{tr}(A^\top M_H)
-\frac12\operatorname{tr}[A^\top A(\mathsf S_H-\lambda I)]
\right\}\le1.
\tag{PC.8}
$$

证明为逐次条件期望：第 s 项的线性指数为
\(\sigma^{-1}\xi_s^\top A r_s\)，相应条件 MGF 上界正好是
\(\exp(\|Ar_s\|^2/2)\)，被二次项抵消。

对 A 的各行独立取 \(N(0,\lambda^{-1}I_d)\) 并积分。该积分分布在数据之前固定，是证明工具。由非负性可交换积分与期望。对每一行完成平方，可得

$$
\mathbb E\left[
\det(\lambda^{-1}\mathsf S_H)^{-d/2}
\exp\left\{\frac{\|M_H\mathsf S_H^{-1/2}\|_{\rm F}^2}{2\sigma^2}\right\}
\right]\le1.
\tag{PC.9}
$$

Markov 不等式说明：以概率至少 \(1-\delta\)，

$$
\|M_H\mathsf S_H^{-1/2}\|_{\rm F}\le\sigma\chi_H(\delta).
\tag{PC.10}
$$

这一个矩阵事件支持全部 a。又由 (PC.4)–(PC.5)，

$$
\widehat Q_H-Q
=M_H\mathsf S_H^{-1}-\lambda Q\mathsf S_H^{-1}.
\tag{PC.11}
$$

在 (PC.10) 上，

$$
\|M_H\mathsf S_H^{-1}a\|
\le\|M_H\mathsf S_H^{-1/2}\|_{\rm F}\|\mathsf S_H^{-1/2}a\|
\le\sigma\chi_H\sqrt{a^\top \mathsf S_H^{-1}a}.
$$

而 \(Q^\top Q=I\) 精确给出

$$
\|\lambda Q\mathsf S_H^{-1}a\|=\lambda\|\mathsf S_H^{-1}a\|.
$$

三角不等式完成证明。若 \(\sigma=0\)，(PC.2) 蕴含创新几乎处处为零；\(M_H=0\)，直接用 (PC.11) 即得确定性结论。证毕。

### 3.2 方法来源与本稿贡献边界

自归一化鞅及高斯混合是标准方法。标量输出的经典原始来源是 Abbasi-Yadkori、Pál、Szepesvári，*Improved Algorithms for Linear Stochastic Bandits*，NeurIPS 2011，Theorem 1 和 Theorem 2：
https://sites.ualberta.ca/~szepesva/papers/linear-bandits-NeurIPS2011.pdf 。

continuation_03/01_PREDICTABLE_ANCHOR.md 的 PA-T2 已给出适用于本项目的矩阵形式。本稿将同一工具用于当前共享二阶族的精确回归 (PC.4)，利用 Q 的正交性保留方向相关的精确 ridge 偏差，再转为原 CKD 输出的可见物理区间。概率工具本身不计作 CKD 新贡献。

## 4. PC-T2：直接给原 CKD 误差范数一个区间

令

$$
\widehat\mu_H=\widehat Q_Hr_H-\tau x_H,\qquad
d_H=\|\widehat\mu_H-v_H^*\|,\qquad
\rho_H=\mathcal R_H(r_H).
\tag{PC.12}
$$

所有量只使用 \(z_1,\ldots,z_H,\tau,b,\lambda,\delta\)。在 PC-T1 的同一事件上，

$$
\boxed{
\max\{0,d_H-\rho_H\}
\le\|Bz_H-v_H^*\|
\le d_H+\rho_H.}
\tag{PC.13}
$$

**证明。** \(Bz_H=Qr_H-\tau x_H\)，故
\(\|Bz_H-\widehat\mu_H\|\le\rho_H\)。对
\(Bz_H-v_H^*=(Bz_H-\widehat\mu_H)+(\widehat\mu_H-v_H^*)\)
使用正、反三角不等式。证毕。

旧逐路径界记为

$$
C_H^{\rm old}=D_\tau(\zeta_H)+\mathcal L_H.
$$

同一事件上可进一步取

$$
\|e_H\|\le C_H^{\rm phys}:=\min\{C_H^{\rm old},d_H+\rho_H\}.
\tag{PC.14}
$$

旧界逐路径成立，故这里取最小值无需分配额外失败概率。若还要对本稿界与 R2 的另一个随机事件取最小值，应先分配总失败概率；本批次诊断分别报告两个 95% 方法。

同样的区间构造也可评价任何使用该可见信息的预测输出；本稿将其作为原 CKD 的辅助诊断。它不属于 source 专有的收敛机制。

本区间保留了完整物理误差中的可能抵消。它不需要先把误差拆为 \(B\zeta_H\) 和历史噪声后分别取范数。原预测 \(v_H^*\) 完全保持。

## 5. 何时区间收紧：方向覆盖而非凭空恢复整个算子

(PC.7) 的关键可见量是

$$
\ell_H(r_H)=r_H^\top \mathsf S_H^{-1}r_H.
\tag{PC.15}
$$

它衡量当前查询方向在过去回归输入中受到多少约束。令
\(s_H=\lambda_{\min}(\sum_{s<H}r_sr_s^\top)\)。则

$$
\rho_H
\le
\|r_H\|
\left[
\frac{\sigma\chi_H(\delta)}{\sqrt{\lambda+s_H}}
+\frac{\lambda}{\lambda+s_H}
\right].
\tag{PC.16}
$$

这是充分界；实际方向杠杆可能在 \(s_H=0\) 时仍然很小。

例如对某个有限前缀若已检查
\(\sum_{s<H}r_sr_s^\top\succeq c(H-1)I\)，且
\(\max_{s\le H}\|r_s\|\le R\)，则

$$
\chi_H^2
\le d^2\log\left(1+\frac{(H-1)R^2}{d\lambda}\right)
+2\log(1/\delta),
$$

由特征值均值不等式
\(\det \mathsf S_H\le(\operatorname{tr} \mathsf S_H/d)^d\) 得到。因此 (PC.16)
具有通常的方向估计尺度。该前缀覆盖条件需要检查；本稿没有从一般受扰轨迹自动推导它，也没有宣称固定噪声下原 CKD 末次误差趋零。

若区间半宽 \(\rho_H\) 很小，我们知道原 CKD 误差接近可见中心 \(d_H\)。\(d_H\) 本身可大可小。辅助估计变得精确与原 CKD 已学好是两个不同命题。

## 6. 原始信息下的退化边界

- **H=1：** 无历史，\(\widehat Q_H=0\)、\(\mathsf S_H=\lambda I\)；ridge 偏差项为 \(\|r_H\|\)。尚无历史数据时区间自然保留方向不确定性。可用确定性的正交幅度界替代额外随机项。
- **b=0：** 创新项精确为零，保留 \(\lambda\|\mathsf S_H^{-1}r_H\|\)；这来自辅助 ridge 正则化，属于证书宽度，不是原动力学中的噪声。
- **秩亏输入：** \(\mathsf S_H\succ0\) 始终可逆。若查询具有未覆盖分量，该分量在 \(\lambda \mathsf S_H^{-1}r_H\) 中保留；正则化不会凭空创造信息。
- **未知 Q：** 只出现在证明和评分，未进入任何可见计算。估计矩阵符号 \(\widehat Q_H\) 不表示已经证明整个真实算子恢复。
- **数据后调 lambda：** 当前定理对预先声明的 lambda 成立。若观察数据后选多个 lambda，需要共同事件或失败概率分配；本批固定 lambda=1。
- **数值接口：** 公式为精确实数定理。float64 实现用于诊断，不自动具备严格向外舍入保证。若实际输出为有限层、有限精度的 \(\widehat v_H\)，且已有验证界 \(\|\widehat v_H-v_H^*\|\le\varepsilon_{\rm comp}\)，则可在 (PC.13) 的上下端点分别减、加 \(\varepsilon_{\rm comp}\)，下端截断为零；或直接用可见的 \(\widehat v_H\) 作为区间中心所评价的输出。

## 7. 当前结论状态

PC-T1、PC-T2、PC.16 都有完整证明。它们为原 source 输出提供可计算、保留信息时序的物理置信区间。适用前提、可见输入、不同概率事件、查询覆盖和数值误差均显式保留。最终结论须与独立复核绑定版本一起使用。
