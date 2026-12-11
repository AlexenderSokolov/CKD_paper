# M1 平方根型算术常数 v01 逐式审查

**判定 PASS。** 审查人 @boron，未参与 @quartz 的严格充分条件推导。受审提交为 `6cb6bdb60bd8a2f684df1d6fbde220673c8d8edd`。正文 SHA-256 为 `6dcf22003cbffb255c8668bba76195b7a8c6c9b64b86fbec2a954d7d085c810f`，清单 SHA-256 为 `5e19917b298bef29c29a80d54ad1ce0d645e5978bdee1c159ceda4093f1595d6`。已按 Git 原件核对 14 项作者绑定和 B3.3-paths、B3.3-universal 的冻结原题哈希。

接受范围为固定真实紧致有限频 AR(2) 的 matched row 末槽。对任意实际正定 $G$ 和实际频率关系，$d_2\sqrt J<b$ 保证独立整数 $T,L\to\infty$ 的联合尾。$d_3\sqrt J<b$ 保证任意固定指数的至多多对数发散路径。$d_2,d_3$ 以及 $b,J$ 均用原稿定义，常数依赖固定系统，且合成预算必须与传播估计所用预算相同。

## 预算与截断常数

resonant `1 的 $\eta_K\le Ce^{-b\sqrt K}$ 针对 joint 式 (4) 的实际物理 Fock 合成误差。先固定满足 resonant 估计的 $A_0$，再取这个 $A_0$ 对应的 joint 式 (6) 固定整数 $J$。两稿使用实际闭包合并后的角色、同一个最短词长和同一个 $D(k)$，适用于共振、有限因子、静态分量及零输出。$e^{-b_0K}$ 的两类特殊度量结论没有被用于一般 $G$。

对 $\ell=2$ 或 $3$，严格条件允许取 $d'_\ell>0$ 使 $d_\ell<d'_\ell<b/\sqrt J$，而
$$
 b^{-2}<A<\frac{1}{J(d'_\ell)^2}
$$
是非空开区间。它同时给出 $b\sqrt A>1$ 和 $d'_\ell\sqrt{JA}<1$。$d_\ell=0$ 也允许正的 $d'_\ell$。令 $x=\log\log L$，取 $K=\lceil Ax^2\rceil$。晚整数 $L$ 下 $K\ge2$、$\sqrt K=\sqrt A\,x+O_A(x^{-1})$，所以 $\eta_K\log(2L)=O(e^{(1-b\sqrt A)x})$。又因 $s_K=K\log(K+2)\asymp_A x^2\log x$，有 $e^{-s_K}\log(2L)\to0$ 及 $e^{Cs_K}L^{-1/2}=o(1)$。这些是由上界得到的充分估计。

## 两个尺度的除数项

令 $t=\log\log T$。在非深区 $L\le T\log T$，
$$
x\le\log(\log T+\log\log T)=t+o(1).
$$
对 $JK$ 足够大，$d_2$ 的上极限给 $\log\log(e+D(JK))\le d'_2\sqrt{JK}$。取固定 $\epsilon>0$ 使 $d'_2\sqrt{JA}<1-\epsilon$，略缩小 $\epsilon$ 吸收取整有界误差，得到 $\log(e+D(JK))\le(\log T)^{1-\epsilon}$。于是 $\log D(JK)=o(\log T)$，且 $s_K=O(t^2\log(t+2))=o(\log T)$。

在每个固定 $C_p,d>0$ 的 $L\le C_p(\log T)^d$ 带上，$x\le\log(dt+\log C_p)=\log t+O_{C_p,d}(1)$。对三重对数应用相同的严格间隙，得
$$
 \log\log(e^e+D(JK))\le t^{1-\epsilon},\qquad
 \log(e^e+D(JK))\le e^{t^{1-\epsilon}}=(\log T)^{o(1)} .
$$
这里 $e^{t^{1-\epsilon}}/e^t\to0$，故同样有 $\log D(JK)=o(\log T)$。该带最终落在非深区，且其 $s_K$ 也为 $o(\log T)$。

joint 式 (9) 的第三项在两种情形都满足
$$
 e^{Cs_K}\,D(JK)\,\frac{V}{T}\log(2T)
 \le T^{-c_0+o(1)}\to0,
$$
因为 $V=\min(L,T^{1-c_0})$，其他三因子均为 $T^{o(1)}$。固定 $C_p,d$ 后，所用误差对晚整数 $T,L$ 在相应带内可统一控制。

## 围道、深区及真实物理项

$0<c_0<1/2$ 固定。在 $L\le T\log T$ 内，$L\ge\sqrt L$，且 $T^{1-c_0}/\sqrt L\ge T^{1/2-c_0}/\sqrt{\log T}\to\infty$，故晚槽的 $V\ge\sqrt L$。joint `3 在 $p=-1/2+iv$ 的原线使用 imaginary-axis-drive 第 3 项控制 $|v|\le\sqrt L$ 的带符号积分。中段移轴的连接线为 $O(L^{-1/2})$，其竖段由刚核对的式 (9) 控制。当 $V=L$，signed-linear-tail 式 (1) 以固定 $a=1$ 给联合带符号尾。当 $V=T^{1-c_0}$，outer-shell `1–3 给对 $L$ 一致的绝对积分界 $CT^{-c_0}(1+\log T)$。切点相等时两种尾界均可用。三项采用同一实际系统的 $u_T$、含对角的 $Z_t$ 和真实投影驱动。

深区另取固定整数 $K_{\mathrm d}$，满足 deep-loglog 式 (1) 的系统约束。若 $L>T\log T$，则对充分大 $T$ 有 $L\log(1+1/(K_{\mathrm d}T))\ge(\log T)/(2K_{\mathrm d})$，减去 $\log(1+\log(2+T))$ 仍趋于无穷。因而其式 (2) 对整个深区适用。

实际读出为 $y_t=Bz_t$。每个前缀从零预测开始，以单位增益迭代，末槽只见 $T-1$ 个过去标签。归一化齐次系数乘 $\xi_T^{-1}$ 后，物理恒等式为
$$
 r_T^{(L)}=[M_{\rm phys}^L y]_T+
            r_T^*-[M_{\rm phys}^L r^*]_T.
$$
源固定点 $r_T^*$ 由实际在线投影的能量恒等式趋零。matched-row residual stability `2 式 (5) 对所有 $L\ge0$ 控制实际 $[M_{\rm phys}^L r^*]_T$，且控制量只随 $T$ 趋零。实际轨道紧致给出 $\xi_T^{-1}$ 的有界性。因而原线中心、移轴段、外段与这两项物理修正接齐；向量输出逐坐标合并。

## 接受范围

在第一种条件下，给定精度后可对同一固定系统选一个晚槽与晚深度共同门槛。否则可取一列 $T_n,L_n\ge n$ 违反该容差，和上述两区估计矛盾。原固定 $c>0$ 的取整对数和所有 $0<\beta\le1$ 的取整幂路径都进入此联合域，故含 $\beta=1$。第二种条件只登记发散的至多多对数路径，包含每个固定正对数斜率。

P1 综合稿式 (2) 的前提是原中段量 $\mathfrak m_{T,L,K}\to0$，已由本稿在上述算术子域验证。若用于完整同轨道差，再接该稿的 Haar 末层点值和原物理修正。此接口的使用与 BP.2 原题的其余覆盖分别登记。临界等号 $d_\ell\sqrt J=b$、充分域之外的必要性或固定物理反例，以及两个父题的余域仍开放。
