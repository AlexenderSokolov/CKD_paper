# B3.6｜固定混合度量的短对数路径：真实二倍窗口的匹配指数

作者 @prism。冻结题 SHA-256 `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`。保持[固定立方数双频轨道、实际非保角混合度量与真实下一槽标签](B3_fixed_nonconformal_high_frequency_compact.md)；只分析第一物理输出 $y_t=x_{t+1,1}$。以下为作者证明，待独立复核。[谱矩原证书](../checks/B3_physical_spectral_sign_bound.md)（SHA-256 `460134f8e28d5de0ed6eb948336426e17f97fe5e67a2872625e1cab53278dba8`）保持原样。

## 1. 命题、运行证书与未决范围

以 $\mathcal A$ 表示该系统的实际 Haar 行归一算子，$\nu_y$ 表示第一物理标签关于 $\mathcal A$ 的谱测度，记 $\lambda_*=\inf\operatorname{supp}\nu_y$、$q_*=1-\lambda_*$。对每个预先固定的 $c>0$，令
$$
 L(t)=\max(1,\lfloor c\log t\rfloor),\qquad
 E_c(T)=\max_{\lceil T/2\rceil\le t\le T}\big|[r_t^{(L(t))}]_1\big| .
$$
这里每个前缀按原 matched-row 协议独立从零预测出发，$\log$ 为自然对数。若 $c\log(1/q_*)<1/4$，则
$$
 \lim_{T\to\infty}\frac{\log E_c(T)}{\log T}=c\log q_* .
 \tag{1}
$$
若 $q_*=1$，条件涵盖每个固定 $c>0$，右端为零；这时 (1) 给对数指数，不主张误差趋向正数。

运行 `030e62ce-5f2e-4ab3-9ae2-51b4a1bb1b06` 的 4 组谱矩区间及其 Haar 误差预算见原证书。本文不重算网格，也不把有限矩阵的最小特征值当作实际谱下边缘。式 (1) 是关于实际谱边缘的解析结论；其数值推论依赖原证书通过审核。该证书给出 $q_*>0.909$，因此 $0<c<[4\log(1/0.9)]^{-1}$ 是可直接读出的保守充分区间。本文不判定逐槽误差、$\lambda_*$ 是否为零、临界等号 $c\log(1/q_*)=1/4$，或更大增长区间的匹配必要率。窗口最大值是同一预指定整数路径上的量。

## 2. 理想层的谱支撑与固定层真实极限

记 $m_H$ 为实际相位闭包上的 Haar 概率测度，$\pi=d_G\xi^2m_H$ 为实际平衡测度，$\xi(\theta)=K_G(z_\theta,z_\theta)^{-1/2}$。写 $\mathcal A=PP^*$、$S=P^*P$；由实际半阶源，$y=Pa$，可把 $a$ 投影到 $(\ker P)^\perp$。令
$$
 f_j=(I-\mathcal A)^j y=P(I-S)^j a .
$$
两者的正谱部分经极分解对应，$\nu_y$ 是 $a$ 的 $S$ 谱测度乘以 $\lambda$ 所得。因 $a\perp\ker P$，乘以 $\lambda$ 不改变正谱支撑或其下端，且 $\nu_y(\{0\})=0$。于是由 $P$ 的原物理点值上界、以及 $\pi$ 与 $m_H$ 的有界正密度，
$$
 \|f_j\|_\infty\le C q_*^j,\qquad
 \int_H |f_j|^2\,dm_H\ \ge C^{-1}\nu_y((0,1-a_0))a_0^{2j}
 \quad(0<a_0<q_*) .
 \tag{2}
$$
后一质量严格正，由 $\lambda_*<1-a_0$ 和无零点原子得到。固定系统的 $f_j$ 还在一个共同窄条带上一致有界，由 Fock 点值界及 $\|(I-S)^j a\|\le\|a\|$ 得出。

先固定 $j$，真实轨道的固定层极限给 $M_j=\limsup_{T\to\infty}|[r_T^{(j)}]_1|=\|f_j\|_\infty$；也可由下节的真实余量趋零和实际闭包的稠密访问直接得到。式 (2) 给 $\lim_{j\to\infty}M_j^{1/j}=q_*$。若采用谱矩证书的数值区间，则 $J_{24}(0.1)<-1.56\cdot10^{-11}$，因为 $J_{24}(1/8)<-5.66\cdot10^{-11}$ 且 $\|g_{24}\|^2<1.64\cdot10^{-9}$。由
$-J_{24}(0.1)\le0.1\nu_y((0,0.1))$，该区间的实际物理谱质量大于 $1.56\cdot10^{-10}$。又 $\pi(H)\le1$，因为 $d_G(\theta)\xi(\theta)^2=\xi(\theta)\int k(\theta,\varphi)\xi(\varphi)\,dm_H(\varphi)\le1$，其中 $k$ 是归一化 Fock Gram 核。故每个固定整数 $j\ge0$ 有
$$
 M_j\ge1.24\cdot10^{-5}\,0.9^j .
$$
这是与运行证书相连的两阶段下界；增长路径由以下两节另证。

## 3. 真实有序强迫的全深度余量

令 $\mathcal J$ 为同一真实轨道的采样，$Q_{ts}=\mathbf1_{s\le t}K_{ts}/K_{ss}$、$Z_t=\sum_{s\le t}Q_{ts}$、$A=\operatorname{diag}(Z)^{-1}Q$、$U=I-A$，全部用原前缀。matched row 的第一分量递推为 $r^{(\ell+1)}=Ur^{(\ell)}+\operatorname{diag}(A)\mathcal J y$。因此相对理想层的实际强迫为
$$
 H^{(\ell)}=(\mathcal J\mathcal A-A\mathcal J) f_\ell
               +\operatorname{diag}(A)\mathcal J y,\qquad
 r^{(L)}-\mathcal J f_L=\sum_{\ell<L}U^{L-1-\ell}H^{(\ell)} .
 \tag{3}
$$
这里 $r^{(\ell)}$ 与 $H^{(\ell)}$ 都取第一分量；式中的 $\operatorname{diag}(A)$ 按对角矩阵理解。查询和来源保留同一个真实轨道。前一项乘回 $Z_t$ 后是来源 Haar 均值为零的核函数的前缀和。$f_\ell$ 的共同解析条带与该立方数旋转的固定多项式小除数界，给出关于 $\ell,t$ 一致的 Fourier 几何和上界；后一项也只乘 $1/Z_t$。故 $|H_t^{(\ell)}|\le C/t$。

写 $\widetilde A=D_\xi A D_\xi^{-1}$，其他量同样归一。[临界权稿](B_PROPAGATION_CRITICAL_TAIL.md)的算术条件由原固定立方数旋转的多项式界满足，给出所有前缀及 $j\ge0$ 上统一的 $\|\widetilde U^j\|_{2\to2}\le C$。另外 $\|\widetilde Q^{-1}\|_{2\to2}\le2$，因为 $\widetilde Q+\widetilde Q^*=I+\operatorname{Gram}(\nu)$，其中 $\nu_t=D_{\xi,tt}\Phi_t$。取 $n=\lfloor\sqrt t\rfloor$，将任何满足 $|h_s|\le C/s$ 的归一化强迫分为短段 $h_{\le n}$ 和长段。短段精确写成 $\widetilde A u$，$u=\widetilde Q^{-1}\operatorname{diag}(Z)h_{\le n}$，故 $\|u\|_2\le C\sqrt n$。由单位 Gram 元素的模至多 1 及 $Z_t\ge q_-t$，$\widetilde A$ 第 $t$ 行的二范数至多 $1/(q_-\sqrt t)$。将 $\widetilde A$ 与 $\widetilde U^j$ 交换，得短段的末槽贡献为 $O(\sqrt{n/t})$。长段由 $\ell^2$ 尾和幂界得 $O(n^{-1/2})$。转换回原物理单位仅乘有界因子。由 (3) 得
$$
 \big|[r_t^{(L)}]_1-f_L(\theta_t)\big| \le C L t^{-1/4}.
 \tag{4}
$$
该上界逐项使用真实因果次序；不要求跨层重新选择强迫。

## 4. 同一短对数路径的窗口上下界

固定 $c$ 且 $c\log(1/q_*)<1/4$。在所取二倍时间窗上，$L(t)=c\log T+O_c(1)$。由 (2) 与 (4)，$E_c(T)\le C T^{c\log q_*}+O(\log T\,T^{-1/4})$，得到上指数。取任意足够接近 $q_*$ 的 $a_0<q_*$，使 $c\log(1/a_0)<1/4$。

窗内至多 $2+\lceil c\log 2\rceil$ 个等深连续段，故有一个连续等深平台 $J_T$ 长度 $\gtrsim_c T$；设平台深度为 $j_T$。$|f_j|^2$ 在共同窄条带上有一致 Fourier 指数尾（对实相位的两个因子作解析延拓）。按实际旋转的几何和，平台平均与其 Haar 积分的误差为 $O(T^{-1})$，常数与平台起点和 $j_T$ 无关。式 (2) 及 $2c\log(1/a_0)<1$ 因而给该平台某个实际槽 $t$ 满足 $|f_{j_T}(\theta_t)|\ge C_{a_0,c}a_0^{j_T}$。在同一个槽 $t$，式 (4) 的误差是 $O(\log T\,T^{-1/4})=o(T^{c\log a_0})$，故 $E_c(T)\ge C'_{a_0,c}T^{c\log a_0}$。先取 $T\to\infty$，再取 $a_0\uparrow q_*$，下指数匹配上指数，得 (1)。
