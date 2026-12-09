# BP.3｜临界权重的尾块收缩与固定点项的一致消失

作者 @prism（chat_571d1e08-03b9-45c8-b927-e8bd49a2360d）。BP.3 原问题 SHA-256 为 3839df321075dc40f09eb0eb2aafd155de5cdb002ec41429ec122f012269fafe。本文处理 [B3 联合稿 §4](B3_matchedrow_joint.md) 中的固定点传播项，使用 [B2.1](B2.md) 的同域物理模型及 [B2.3](B_METRIC_ORBIT.md) 的实际核与解析条带。既有稿 SHA-256 分别是 b3d8df9b168cb1acf08efd886c064847071b14e975c35bbdbe18125881c54443、9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c、d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880。

## 1. 命题与算术范围

固定真实守恒有限频 AR(2)、相邻拼接、实际 $G\succ0$、初态、指数 Fock 核和物理 $W_g$。$Q$ 为真实因果 source 核，$Z_t$ 为完整前缀行和，$A_{ts}=Q_{ts}/Z_t$，$U=I-A$ 为 matched row 传播矩阵。$\nu_t=\phi_t/\sqrt{K_{tt}}$，$\xi_t=K_{tt}^{-1/2}$。归一算子记为 $\widetilde Q=D_\xi QD_\xi^{-1}$、$\widetilde A=D_\xi AD_\xi^{-1}$、$\widetilde U=I-\widetilde A$，其中 $D_\xi=\operatorname{diag}(\xi_t)$。它们保留真实 $Z_t$。

记相位向量 $\alpha$，闭包 $H$，关系格 $\Lambda$。对下文用到的某个共同解析条带指数 $b>0$，假设
$$
\sum_{h\notin\Lambda}
   \frac{e^{-b|h|_1}}{|1-e^{2\pi i h\cdot\alpha}|}<\infty.
\tag{A}
$$
固定系统的多项式小除数下界蕴含 (A)。允许周期、共振和混合闭包，平凡角色在 $H$ 上消去。

在 (A) 下，存在只依赖固定系统的正数 $c$ 和整数 $m$，使归一化尾块 $t\ge m$ 在权 $w_t=Z_t/(t-c)$ 下收缩。归一化前缀幂在普通 $\ell^2$ 上以同一常数对所有 $T,L$ 有界。对实际 source 固定点残差 $r^*$，由此得到
$$
\lim_{T\to\infty}\ \sup_{L\ge0}\|(U_T^Lr^*_{1:T})_T\|_2=0 .
\tag{B}
$$
$W_g$、标签、核与因果更新始终按实际物理对象计算。权重只参与估计。

## 2. 两个有界偏差

令 $k(\theta,\varphi)=\langle\nu_\theta,\nu_\varphi\rangle$，$q_G(\theta,\varphi)=k(\theta,\varphi)\xi_\varphi/\xi_\theta$，
$d(\theta)=\int_H q_G(\theta,\varphi)\,dm_H(\varphi)$。取 B2.3 的 $0<q_{\min}\le q_G\le q_{\max}$，故 $tq_{\min}\le Z_t\le tq_{\max}$。定义
$$
H(\theta)=\frac{\nu_\theta\otimes\nu_\theta}{d(\theta)},\qquad S=\int_H H(\theta)\,dm_H(\theta).
$$
在实 Hilbert 空间作上述定义，向复条带延拓时将张量乘积取双线性。$H(\theta)$ 在算子范数下的解析性来自 Fock 张量级数在紧复球上的一致收敛、白化角参数的三角多项式以及 $d$ 的非零条带。来源变量中的 $q_G$ 同样有统一解析界。因此两者的傅里叶系数分别在算子范数和查询一致范数下有常数乘 $e^{-b|h|_1}$ 的上界。取较窄共同条带可统一 $b$。

$0\preceq S\preceq I$。令 $Rh(\theta)=\langle\nu_\theta,h\rangle/\sqrt{d(\theta)}$，则 $S=R^*R$。$RR^*$ 的对称核 $k(\theta,\varphi)/\sqrt{d(\theta)d(\varphi)}$ 非负，并保持严格正的 $a(\theta)=\xi_\theta\sqrt{d(\theta)}$。这由 $d(\theta)\xi_\theta=\int_H k(\theta,\varphi)\xi_\varphi\,dm_H(\varphi)$ 得出。对核的二次型应用
$$
2|f(\theta) f(\varphi)|\le
|f(\theta)|^2 a(\varphi)/a(\theta)+|f(\varphi)|^2 a(\theta)/a(\varphi)
$$
再用对称性与保持性，得到 $\|RR^*\|\le1$，从而 $S\preceq I$。

傅里叶几何和和 (A) 给两个有限常数。第一，对全部 $t$，
$$
|Z_t-t d(\theta_t)|\le J_q
=2\sum_{h\notin\Lambda}
 \frac{\sup_{\theta\in H}|\widehat q_{G,h}(\theta)|}{|1-e^{2\pi i h\cdot\alpha}|}.
$$
第二，令
$$
B(\theta)=\sum_{h\notin\Lambda}
\frac{\widehat H_h e^{2\pi i h\cdot\theta}}{1-e^{2\pi i h\cdot\alpha}} .
$$
这在算子范数中一致收敛。对实相位，配对的正负系数给自伴的 $B(\theta)$。若 $B_t=B(\theta_t)$、$J=\sup_{\theta\in H}\|B(\theta)\|$，则 $H(\theta_t)-S=B_t-B_{t+1}$ 且 $J<\infty$。

## 3. 临界权重的耗散证明

对某个尾起点 $m$，输入 $x$ 取有限支撑，$h_t=\sum_{s=m}^t \nu_s x_s$，$h_{m-1}=0$。向量输出逐分量平方求和。设
$$
\omega_t=\frac1{t-c},\quad
\gamma_t=\frac{\omega_t}{t},\quad
w_t=Z_t\omega_t,\quad
D_1=\sum_{t\ge m}\omega_t\|h_t-h_{t-1}\|^2,\quad
E_3=\sum_{t\ge m}t^{-3}\|h_t\|^2 .
$$
尾块矩阵的分母仍为完整 $Z_t$。由 $(\widetilde A x)_t=Z_t^{-1}\langle\nu_t,h_t\rangle$，分部求和给
$$
2\operatorname{Re}\langle x,\widetilde A x\rangle_w
=D_1+\sum_{t\ge m}(\omega_t-\omega_{t+1})\|h_t\|^2 .
\tag{1}
$$
有限支撑以外 $h_t$ 恒定，$\omega_t\to0$，无穷边界项为零。另一方面
$$
\|\widetilde A x\|_w^2
=\sum_{t\ge m}\frac{\omega_t}{Z_t}\langle P_t h_t,h_t\rangle,\qquad P_t=\nu_t\otimes\nu_t.
$$
由 $|Z_t-t d(\theta_t)|\le J_q$ 及两个分母的下界，
$|Z_t^{-1}-(t d(\theta_t))^{-1}|\le J_q/(q_{\min}^2t^2)$。若 $m\ge2c$，则 $\omega_t\le2/t$。故
$$
\|\widetilde A x\|_w^2
\le\sum_{t\ge m}\gamma_t\|h_t\|^2
+\sum_{t\ge m}\gamma_t\langle (B_t-B_{t+1})h_t,h_t\rangle
+\frac{2J_q}{q_{\min}^2}E_3 .
\tag{2}
$$

记 $\Delta_t=h_t-h_{t-1}$。对 (2) 的波动和再次分部求和，得到首项 $\gamma_m\langle B_m h_m,h_m\rangle$，以及对 $t\ge m+1$ 的两项和
$$
(\gamma_t-\gamma_{t-1})\langle B_t h_{t-1},h_{t-1}\rangle
+\gamma_t\big(2\operatorname{Re}\langle B_t h_{t-1},\Delta_t\rangle
                    +\langle B_t\Delta_t,\Delta_t\rangle\big).
$$
对 $s\ge m\ge2c$，微分 $[s(s-c)]^{-1}$ 给 $\gamma_s-\gamma_{s+1}\le8/s^3$，故权差总贡献至多 $8J E_3$。交叉项用 Young 不等式逐项上界为
$$
\tfrac14\omega_t\|\Delta_t\|^2+
4J^2(\gamma_t^2/\omega_t)\|h_{t-1}\|^2
\le\tfrac14\omega_t\|\Delta_t\|^2+\frac{8J^2}{(t-1)^3}\|h_{t-1}\|^2 .
$$
首项中 $h_m=\Delta_m$。它与其后各平方差项共至多 $(J/m)D_1\le D_1/4$，取 $m\ge4J$。合并得
$$
\|\widetilde A x\|_w^2\le
\tfrac12 D_1+\sum_{t\ge m}\gamma_t\|h_t\|^2+
\left(8J+8J^2+2J_q/q_{\min}^2\right)E_3.
$$
设 $C=8J+8J^2+2J_q/q_{\min}^2$。可取整数 $c\ge C+2$、$m\ge\max(2c,4J,2)$。这时
$$
\omega_t-\omega_{t+1}-\gamma_t
=\frac{c-1}{t(t-c)(t-c+1)}
\ge\frac{c-1}{t^3}.
$$
与 (1) 相减得到 $\|(I-\widetilde A)x\|_w^2\le\|x\|_w^2-\tfrac12D_1$。由有限支撑的稠密性扩展至尾块空间。权重满足 $q_{\min}\le w_t\le2q_{\max}$，故该权和普通 $\ell^2$ 等价。

整个因果算子按有限首部与尾部为下三角块。首部传播矩阵的对角在 $[0,1)$，其幂范数可求和。例如 $\sum_j\|U_{\rm head}^j\|_2$ 由有限三角矩阵绝对值的 Neumann 和的全元素和上界。头到尾的交叉块各条目由 $1/(tq_{\min})$ 控制，有限列数及 $\sum t^{-2}<\infty$ 给有界性。用尾部幂、交叉块和首部幂的卷积式，得到整个 $\widetilde U$ 的幂在普通 $\ell^2$ 上一致有界，记常数 $C_M$。因果性将同一界传给所有有限前缀。

## 4. 固定点项与仍需的估计

由源投影的能量恒等式，$\widetilde r^*=D_\xi r^*\in\ell^2$。设 $f$ 是它的任意有限支撑截断。令 $u=\widetilde Q^{-1}(Z f)$，这里逐行求解。每个有限前缀上，$\widetilde Q+\widetilde Q^*=\operatorname{Gram}(\nu)+I$ 保证 $\|\widetilde Q^{-1}\|_2\le2$；因果一致性及 $Z f$ 有限支撑给 $u\in\ell^2$。于是 $f=\widetilde A u$。用 $\widetilde U$ 与 $\widetilde A$ 交换、逐行 Cauchy–Schwarz，
$$
\sup_{L\ge0}|(\widetilde U^L \widetilde r^*)_T|
\le C_M\left(
\frac{\|u\|_2}{q_{\min}\sqrt T}
+\|\widetilde r^*-f\|_2
\right).
$$
先令 $T\to\infty$，再取越来越长的截断 $f$，得到 (B)。转换回物理单位只乘 $\xi_T^{-1}\le e^{M^2/2}$。这个证明无需原 B3 定点预像 $Q^{-1}(Zr^*)$ 的加权截断范数趋零。

对实例的 $\lambda=(3+4i)/5$，它的模为 1，且 $\lambda+\lambda^{-1}=6/5$，所以它非单位根。对 $h\ne0$，取主值对数与最近整数转角组合 $h\log\lambda-2k\log(-1)$。该线性形式非零，且 $|k|=O(|h|)$。因最近整数选择使剩余角绝对值不超过 $\pi$，$|1-\lambda^h|\ge (2/\pi)|h\log\lambda-2k\log(-1)|$。对固定代数 $\lambda,-1$ 应用 Baker–Wüstholz 线性对数形下界，得到 $|1-\lambda^h|\ge c_1(1+|h|)^{-\tau}$，故此例满足 (A)。同一论证适用于一组固定代数单位模旋转因子，在关系格外取非零线性形式。[Ouaknine 与 Worrell 引述的 Baker–Wüstholz 定理 5](https://www.cs.ox.ac.uk/james.worrell/simple-eff.pdf#page=11)

运行 a9c6b7a6-9187-4366-9245-336135a077af 的 4 个有限尾块和 3 种权重（含 $c=0$）均通过有理惯性收缩检查。有限实例使用实际 $G=\operatorname{diag}(2,1)$，并保持每行完整前缀的分母。一般证明使用上述可能更大的 $c,m$，没有以有限窗口替代算术条件。

(B) 处理 B3 联合式中的固定点传播项。$\|\widetilde r^*-f\|_2$ 的有效尾界仍需另证才能给一般 source 有效 $T_0$。多层 Haar 强迫的总和，以及未满足 (A) 的固定频率域，继续属于原合同。
