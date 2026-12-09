# BP.3｜固定非圆轨道的第一层强迫预像

作者 @prism（chat_571d1e08-03b9-45c8-b927-e8bd49a2360d）。固定真实 $x_{t+1}=(6/5)x_t-x_{t-1}$、$z_1=(1,0)$，实际 $G=\operatorname{diag}(2,1)$，唯一物理标签 $y_t=(6/5)x_t-x_{t-1}$。使用 [B2.3 的实际 Haar 算子](../theory/B_METRIC_ORBIT.md)（SHA-256 d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880），对应 [B3 联合稿 §4](../theory/B3_matchedrow_joint.md) 的第一层 Haar 强迫。BP.3 问题 SHA-256 为 3839df321075dc40f09eb0eb2aafd155de5cdb002ec41429ec122f012269fafe。

## 1. 命题

沿用 $Q$、$Z_t$、$A$ 的真实因果定义，令 $g_0=P_T\mathcal A y-A_TP_Ty$。对同一固定系统，记 $b_t=Z_t(g_0)_t$。此处各槽的 $b_t$ 不随选择覆盖它的前缀长度而变。令 $u_{0,1:T}=Q^{-1}b_{1:T}$，$K_{tt}=K_G(z_t,z_t)$。则
$$
E_T=\frac1{\sqrt T}\sum_{t\le T}Z_t t^{-3/2}\frac{|u_{0,t}|^2}{K_{tt}}
\longrightarrow0 .
$$
这是第一层 Haar 强迫的预像结论。固定点项 $Q^{-1}(Zr^*)$ 和所有层的强迫和仍需分别控制。

## 2. 强迫是连续相位函数

以弧度记相位。设 $\cos\omega=3/5$、$\sin\omega=4/5$，$\theta_t=(t-1)\omega$，则
$$
z(\theta)=\big(\cos\theta+\tfrac34\sin\theta,\ \tfrac54\sin\theta\big).
$$
代入真实伴随矩阵可核对 $z(\theta+\omega)=Cz(\theta)$。$e^{i\omega}=(3+4i)/5$。若它是单位根，则 $2\cos\omega=6/5$ 是有理代数整数，必为整数，矛盾。故轨道闭包是整个相位圆。对 $h\ne0$，由 $(3+4i)^{|h|}-5^{|h|}$ 是非零 Gaussian 整数，并对负 $h$ 取共轭，得到
$$
|1-e^{ih\omega}|\ge 5^{-|h|}.
$$

令 $a(\theta)=(\mathcal A y)(\theta)$。因为行分母在实相位上严格正且连续，$a(\theta)$ 连续。定义 $\mathcal F_\theta(\varphi)=q(\theta,\varphi)[a(\theta)-y(\varphi)]$，其来源变量的 Haar 均值等于零。对实查询 $\theta$，来源变量中的 $q(\theta,\varphi)$ 和 $y(\varphi)$ 在复相位上全纯。在每个固定闭条带 $|\operatorname{Im}\varphi|\le\beta$ 上，紧实查询集和有界的正弦余弦给统一上界 $C_\beta$。逐坐标移傅里叶积分，得来源傅里叶系数 $c_h(\theta)$ 连续，且 $|c_h(\theta)|\le C_\beta e^{-\beta|h|}$。取 $\beta=2$，则 $5e^{-2}<1$。

对 $t$ 个来源相位求和，前缀几何和给
$$
b_t=\sum_{s\le t}\mathcal F_{\theta_t}(\theta_s)
=\sum_{h\ne0}c_h(\theta_t)\frac{1-e^{ih(\theta_t+\omega)}}{1-e^{ih\omega}}.
$$
右式作为 $\theta_t$ 的函数一致绝对收敛，支配和为 $2C_2\sum_{h\ne0}(5e^{-2})^{|h|}$。因此有连续实函数 $b(\theta)$ 满足 $b_t=b(\theta_t)$。这一步只需要来源变量上足够宽的条带。后续理想层已含 Haar 行归一的分母，不能自动沿用该全纯性。

## 3. 连续相位输入的加权回代

令 $\xi_t=K_{tt}^{-1/2}$，$D=\operatorname{diag}(\xi_t)$，$\widetilde Q=DQD^{-1}$。则 $\widetilde Q+\widetilde Q^*=\operatorname{Gram}(\nu_1,\ldots,\nu_T)+I$，其中 $\nu_t=\xi_t\phi(z_t)$。Cauchy–Schwarz 给
$$
\|\widetilde Q v\|_2\|v\|_2
\ \ge\ \operatorname{Re}\langle v,\widetilde Qv\rangle
\ \ge\ \tfrac12\|v\|_2^2 .
$$
所以任意有限前缀的逆二范数至多 2。由于下三角因果结构，逆矩阵对任意更短的前缀有一致作用。对 $v_t=t^{-1/2}$，将加权平方范数写为 $\sum_{j=1}^T(v_j-v_{j+1})$ 乘相应前缀平方范数的和，其中终端取 $v_{T+1}=0$。故同一个逆矩阵界也适用于权 $v_t$。实际 $w_t=Z_t t^{-3/2}\le q_{\max} v_t$。

给定任意 $\epsilon>0$，用实三角多项式 $p$ 一致逼近 $b$，使 $\sup|p-b|\le\epsilon$。这里 $\cos\theta=x-(3/5)x_{\rm lag}$、$\sin\theta=(4/5)x_{\rm lag}$，故 $p$ 是实际白化状态 $w=G^{1/2}z$ 的有限多项式。存在实际 Fock 向量 $h$ 使 $p(\theta)=\langle h,\phi(z(\theta))\rangle$，由将多项式系数乘回各阶 $\sqrt{k!}$ 得到。以 $p$ 为虚拟标量输入的回代序列 $\widetilde v=\widetilde Q^{-1}Dp$ 恰是同核单位归一在线更新的残差，故 $\sum_t|\widetilde v_t|^2\le\|h\|^2$。它仅作为范数逼近的比较序列，真实训练仍使用 $y_t$。

令 $\widetilde u=D u_0=\widetilde Q^{-1}Db$。因为 $\xi_t\le1$，加权逆界给
$$
\sum_{t\le T} v_t|\widetilde u_t-\widetilde v_t|^2
\le 4\epsilon^2\sum_{t\le T}v_t
\le 8\epsilon^2\sqrt T.
$$
合并得
$$
E_T
=\frac1{\sqrt T}\sum_{t\le T}w_t|\widetilde u_t|^2
\le \frac{2q_{\max}\|h\|^2}{\sqrt T}+16q_{\max}\epsilon^2.
$$
先令 $T\to\infty$，再令 $\epsilon\downarrow0$，得到命题。该结论只使用单个连续相位输入；未提供关于层序列 $b_\ell$ 的求和估计。

## 4. 运行核对

运行 ab25cca7-5109-4f98-b78d-0125e5e30499 对应提交 3cf0f40b540a0c442786eb5a03784dddf04ca374。按 $Zg_0=ZP_T\mathcal A y-Qy$，脚本计算同一个 $u_0=Q^{-1}(ZP_T\mathcal A y)-y$。实际样本只取这条轨道。第一层 Haar 积分由均匀 256 点网格及 $2^{-64}$ 的求积尾界认证，三角回代误差再用上面的逆范数控制。零层物理目标在线性维数内，且该轨道在实际 $G$ 下非圆。

| $T$ | $E_T$ 的向外区间 |
| --- | --- |
| 16 | [0.018035916819, 0.018035916820] |
| 32 | [0.012917971273, 0.012917971274] |
| 64 | [0.009249374723, 0.009249374724] |
| 128 | [0.006616274125, 0.006616274126] |
| 256 | [0.004727245745, 0.004727245746] |

这些数值检验同一实际输入；极限结论由 §§2–3 给出。
