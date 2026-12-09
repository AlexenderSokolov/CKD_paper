# BP.3｜有界缩放失谐族的物理残差

作者 @prism。BP.3 题 SHA-256：`3839df321075dc40f09eb0eb2aafd155de5cdb002ec41429ec122f012269fafe`。依赖[调和权稿](B_PROPAGATION_JOINT_DETUNING_HARMONIC_TAIL.md)，SHA-256 `24e801b1a042f03f3e448198fdafc65d46d46bc008baa34105cdfa15b83d3079`。本文处理真实物理标签，沿用实际 source 和 matched row 的各自协议。作者证明，待双审。

## 1. 命题

取调和权稿的真实 AR(2) 族，即 $\alpha=\pi/2-\beta$、$A_1=2\cos\alpha,\ A_2=-1,\ x_0=0,x_1=1$。固定 $C_0<\infty$，考虑 $0\le T\beta\le C_0$。每条轨道使用自身固定的实际 $G\succ0$；允许 $G$ 在任一预先固定的正定矩阵紧集内变化。令物理标签 $y_t=Bz_t$，其中 $z_t=(x_t,x_{t-1})$，$\|B\|$ 有统一上界；真实的下一槽值取 $B=(2\cos\alpha,-1)$。计算按实际指数 Fock 核，保留因果三角 $Q$、完整行和 $Z$、$A=\operatorname{diag}(Z)^{-1}Q$、$U=I-A$。初始预测为零。

记 $r^*=Q^{-1}y$ 为 source 的真实残差，matched row 同一前缀的真实残差为 $r^{(L)}=r^*+U^L(y-r^*)$。存在统一的 $C,T_*$ 和 $\rho<1$，使所有 $T\ge T_*$、整数 $L\ge0$ 满足
$$
 \|r_T^*\|_2\le C\big(T^{-1}+\rho^{\lfloor(T-1)/4\rfloor}\big),\qquad
 \|r_T^{(L)}-r_T^*\|_2\le C\big((L+1)^{-1/4}+T^{-1/4}\big).
 \tag{1}
$$
因此同族中任意 $T,L\to\infty$ 路径均有 $\|r_T^{(L)}\|_2\to0$，包括 $L=\lfloor a\log T\rfloor$ 和 $L=\lfloor a T^\gamma\rfloor$ 对固定 $a,\gamma>0$。没有在轨道内改变标签、度量或更新规则。该结论不判定冻结域内所有固定非周期系统，也不主张所给深度指数最优。

## 2. 权与局部递推对实际度量的一致性

按调和权稿把前缀因果延长到 $m=4\lceil T/4\rceil$，记 $c=m\beta$，波浪线表示以 $D_\xi=\operatorname{diag}(K_{tt}^{-1/2})$ 作相似。其 §2–§3 中四相位平均的 $0\preceq S^0\preceq I$ 对任一 $G$ 成立：证明只用归一化 Gram 的对称非负核及严格正的保持向量。所用的 $q_\pm$、对角相似的范数及状态到核的 Lipschitz 界都可在给定紧集取统一值。偏差算子 $B_t$ 是最多三个 $H_t^0-S^0$ 的前缀和，故其范数也统一有界。权参数的选择、式 (4)–(6) 和 $\sup_{j,m}\|\widetilde U_m^j\|_2<\infty$ 于是保持有效。第 $T$ 行的平滑因子仍是 $\|\widetilde A_{T,:}\|_2\le1/(q_-\sqrt T)$。

## 3. source 固定点门槛

按四槽成块，记 $u_n=4n/m$。用 $L_n$ 表示 $Q_m$ 的第 $n$ 个因果对角块，$B_{n,k}$ 表示完整的过去块。由 $Qr^*=y$ 相减相邻两块，得到
$$
 L_n r_n^*+(B_{n,n-1}-L_{n-1})r_{n-1}^*
 +\sum_{k<n-1}(B_{n,k}-B_{n-1,k})r_k^*
 =y_n-y_{n-1}.
 \tag{2}
$$
对同一相位，状态在一完整周期的变化为 $O(m^{-1})$，因为白化前的角差为 $-4\beta$；因此 $y_n-y_{n-1}=O(m^{-1})$。其余历史系数为 $O(m^{-1})$，由查询状态的同一变化及物理核的统一 Lipschitz 界。块对角为单位下三角且条目一致有界，故 $\|L_n^{-1}\|$ 一致有界。

先取连续同槽组的四个实际相位状态 $(\cos(r\pi/2-cu),\sin(r\pi/2-cu))$，$r=0,1,2,3$。它们的归一化 Fock Gram 矩阵 $\Gamma(u)$ 一致正定，由互异白化状态的 Vandermonde 论证及紧致性。实际局部算子 $-L_n^{-1}(B_{n,n-1}-L_{n-1})$ 经相似后与 $H=I-\operatorname{tril}(\Gamma(u_n))^{-1}\Gamma(u_n)$ 相差 $O(m^{-1})$：两个局部块可用同一个 $u_n$ 的核替换，因相邻块的尺度差为 $4/m$，各相位真实状态与连续状态也仅差 $O(m^{-1})$。在 $\Gamma(u_n)$ 能量下，$\Gamma-H^*\Gamma H=(I-H)^*(I-H)$。一致正定和相邻能量的 $1+O(m^{-1})$ 比较给出统一严格收缩常数 $\rho<1$（必要时增大 $\rho$）。故 (2) 给
$$
 \|r_n^*\|_{\Gamma,n}
 \le \rho\|r_{n-1}^*\|_{\Gamma,n-1}
   +\frac{C_1}{m}\left(1+\sum_{k<n-1}\|r_k^*\|_{\Gamma,k}\right).
$$
首块通过有限三角回代得统一上界。展开几何递推，得系数 $O(m^{-1})$ 的离散 Gronwall 不等式，驱动项 $a_n=O(\rho^n+m^{-1})$。因为 $n\le m/4$，卷积上界为 $C_2 m^{-1}\sum_{k<n} (1+C_2/m)^{n-1-k}a_k=O(m^{-1})$。权和物理单位之间的相似与能量比较一致，故逐槽 $\|r_t^*\|_2\le C_3(m^{-1}+\rho^{\lfloor(t-1)/4\rfloor})$。在原第 $T$ 槽得到 (1) 的第一项。

这一界还给 $\sup_L\|[U^Lr^*]_T\|_2=O(T^{-1/2})$。证明是在 $k=\lceil a_0\log(2+T)\rceil$ 截断归一化的 $r^*$，其中 $a_0$ 固定且足够使几何尾的 $\ell^2$ 范数为 $O(T^{-1/2})$。剩下的 $O(m^{-1})$ 部分的 $\ell^2$ 范数也是 $O(T^{-1/2})$，直接用幂界。截出的首部恰等于 $\widetilde A u$，其中 $u=\widetilde Q^{-1}\operatorname{diag}(Z_t)(D_\xi r^*)_{\le k}$。因为 $\|\widetilde Q^{-1}\|_2\le2$ 且 $Z_t=O(t)$，$\|u\|_2\le C_4(1+k^{3/2}/m)=O(1)$。由交换性、末槽平滑与幂界得首部的同阶估计。

## 4. matched row 的物理齐次项

令 $Y_r(u)=B(\cos(r\pi/2-cu),\sin(r\pi/2-cu))^\top$。记 $P_m$ 为调和权稿的四相位取样，则 $\|y-P_mY\|_\infty=O(m^{-1})$。用调和权稿式 (7) 的第二类 Volterra 求逆，连续地求两次预像 $Y=\mathcal A_c g_1$、$g_1=\mathcal A_c g_2$：先对右端 $\operatorname{diag}(d_c)Y$ 求逆，再对 $\operatorname{diag}(d_c)g_1$ 求逆。它们都在零处消失。Gram 的一致正定、紧集内核的光滑性和 Volterra 迭代级数给出逐槽有界的两个剖面及其一致光滑范数。每行按相位作 Riemann 和，实际 $A_m P_m g_i$ 与 $P_m\mathcal A_c g_i$ 相差 $O(1/t)$：两和乘 $4/m$ 后的误差为 $O(m^{-1})$，而实际分母乘 $4/m$ 后至少为 $4tq_-/m$。这些步骤逐输出坐标适用。

因此在实际坐标下有 $D_\xi y=\widetilde A^2 z+\widetilde A d+e$，其中 $z=D_\xi P_mg_2$ 逐槽一致有界，$\|d_t\|_2+\|e_t\|_2\le C_5/t$。调和权稿式 (6) 与末槽行平滑给第一项的末槽界 $O((L+1)^{-1/4}+T^{-1/2})$；第二项用 $\|d\|_2=O(1)$ 给 $O(T^{-1/2})$。对第三项，在 $\lfloor\sqrt T\rfloor$ 处截断；短前缀写成 $\widetilde A\widetilde Q^{-1}\operatorname{diag}(Z)e_{\le\lfloor\sqrt T\rfloor}$，利用 $\|Z_t e_t\|=O(1)$，与余项的 $\ell^2$ 尾相加给 $O(T^{-1/4})$。以上三项均估计原始第 $T$ 槽，延长到 $m$ 不改变该槽。换回实际物理单位，得到 $\|[U^L y]_T\|_2\le C_6((L+1)^{-1/4}+T^{-1/4})$。再用 §3 的 $U^Lr^*$ 界，得 (1) 的第二项。

若给定 $0<\delta<\varepsilon$，第一项可用 $C_S/T$ 上界，充分的 source 门槛为 $T\ge\max(T_*,\lceil C_S/(\varepsilon-\delta)\rceil)$。若同时要求 $T\ge(2C/\delta)^4$，则 $L\ge\lceil(2C/\delta)^4\rceil$ 足以使全部后续层的求解误差不超过 $\delta$；较短前缀可用[既有有限前缀证书](B_PROPAGATION_LONG_DEPTH.md)的求解尾。这里的常数来自上界，不能当作首次达到容差的精确深度。
