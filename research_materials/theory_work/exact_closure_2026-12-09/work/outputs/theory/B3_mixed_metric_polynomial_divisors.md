# B3.6｜固定一般交叉度量：多项式小除数域的全联合深度

作者 @prism。冻结题 SHA-256 `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`。本文将[可变轮廓续证](B3_nonconformal_variable_contour.md)推广到下述固定系统域；作者稿，待双审。

**命题。** 固定真实紧致有限频 AR(2) 轨道、相邻状态、实际 $G\succ0$ 与真实线性读取 $y_t=Bz_t$。按 B2.3 的活跃相位表示，令 $H$ 为实际相位闭包、$\alpha$ 为旋转步，$\Lambda$ 为关系格。对角色 $u=[h]\in\mathbb Z^m/\Lambda$，以最短代表元的 $\ell^1$ 长度记 $|u|$。假设对每个非平凡角色
$$
 |1-\chi_u(\alpha)|\ge c(1+|u|)^{-\sigma}
$$
其中 $c>0,\ \sigma>0$ 固定。则按原始 matched row 协议，对任意整数 $T,L\to\infty$，真实末槽残差趋于零。允许实际 $G$ 耦合活动频块，允许共振和有有限分量的闭包。结论逐系统成立，不给跨系统统一常数、强小除数域、或同域匹配必要率。

## 1. 真实半阶源与商角色尾

真实白化状态 $w_\theta=G^{1/2}z(\theta)$ 在环境相位上是有限三角多项式。令 $\Phi_\theta$ 为原指数 Fock 特征、$\xi_\theta=\|\Phi_\theta\|^{-1}$、$d=d_G$，$P a=d^{-1}\langle\Phi_\theta,a\rangle$。这里内积第二变量线性；实状态的特征系数为实。实际平衡空间为 $L^2(d\xi^2\,dm_H)$，$\mathcal A=PP^*$ 是正收缩，$S=P^*P$。对每一真实输出 $y=\ell\cdot w_\theta$，创建算子 $C_\ell$ 给 $a_y=\int_H \xi_\varphi^2 C_\ell\Phi_\varphi\,dm_H(\varphi)$，满足 $P a_y=y$：逐阶配对给 $\langle\Phi_\theta,C_\ell\Phi_\varphi\rangle=y(\theta)\langle\Phi_\theta,\Phi_\varphi\rangle$。积分有界，因为 $\sum_{n\ge0}(n+1)\sup_\theta\|w_\theta\|^{2n}/n!$ 收敛。故 $y=\mathcal A^{1/2}u_y$，$u_y$ 取在 $(\ker\mathcal A)^\perp$。记
$$
 F_p=(I+p\mathcal A)^{-1}y=P(I+pS)^{-1}a_y,\qquad \Re p\ge-1/2 .
$$
谱估计给 $\sqrt{|p|}\,\|F_p\|\to0$、$pP^*F_p\to U^*u_y$，其中 $P=\mathcal A^{1/2}U$，两者对方向一致。第二个极限只使用 $u_y\perp\ker\mathcal A$。$\|(I+pS)^{-1}\|\le2$ 还给相位条带上一致的 Fock 表示。

设实际状态三角多项式的最大角色长度为 $d_*$（可放宽至 1）。阶数 $n$ 的 Fock 张量限制到 $H$ 后只含 $|u|\le nd_*$ 的角色，因为限制把环境角色映到其商类，最短长度不会增加。截断 $dF_p$ 至 $|u|\le K$ 的余项，在固定阶 Sobolev 范数及相位一致范数中均为 $O(e^{-c_1K\log(K+2)})$。证明可先截 Fock 阶数至 $\lfloor K/d_*\rfloor$，该部分完全留在角色盒；余下阶数的张量级数在固定窄条带上有阶乘尾，再对余项作 Fourier 投影。盒中角色数至多 $O((1+K)^m)$，投影带来的固定多项式可吸收到指数中。固定条带解析乘子限制到 $H$ 时按商类求和；商长度的加法不等式和环境指数尾保证加权绝对可和。

## 2. 强迫小模长与真实槽质量

在任一移位角色盒 $v+\{|u|\le K\}$，两不同角色的旋转值之间，以及任一非平凡旋转值与 1 之间，至少相隔 $\gtrsim(1+K+|v|)^{-\sigma}$。按到 1 的距离排序，逆距平方和因此为 $O((1+K+|v|)^{2\sigma})$，由圆弧两侧的间距计数和 $\sum_{j\ge1}j^{-2}<\infty$ 得出。对该盒的几何和用 Cauchy–Schwarz，得到 $O((1+K+|v|)^\sigma)$ 乘 $L^2(m_H)$ 范数的点值界。将实际来源乘子 $q_G(\theta,\cdot)/d$ 按角色 $v$ 展开，累加其固定指数衰减系数。在高角色上用上一节的截断尾吸收多项式小除数；强迫中仅依赖查询的行平均项由 $C\|F_p\|$ 控制，因为其固定来源核的去均值几何和一致有界。由此，[固定双频稿的强迫界](B3_fixed_nonconformal_high_frequency_compact.md)在这里变为
$$
 B(p)\le C(1+K)^\sigma\|F_p\|+Ce^{-c_2K\log(K+2)} .
$$
取 $K=\lceil C_2\mathscr W(|p|)\rceil$，得到 $B(p)\le \varepsilon(V)|p|^{-1/2}\mathscr W(|p|)^\sigma$，$|p|\ge V$ 时 $\varepsilon(V)\to0$。这是限制到真实 $H$ 后的几何和；完全共振的角色只作为平凡角色处理。

同一盒的真实槽采样 Gram：任一长度 $N$ 的连续历史段上，非对角每项的几何和为 $O((1+K)^\sigma)$，每行至多 $O((1+K)^m)$ 项。用 Schur 界给出
$$
 \sum_{t\in J}|F_p(\theta_t)|^2
 \le C\big(N+(1+K)^{m+\sigma}\big)\|F_p\|^2+CN T^{-4}
$$
（在这里取 $K=\lceil C_3\log T\rceil$）。这就替代了[有序读出稿式 (5)](B3_nonconformal_ordered_readout.md)，不需要局部截断式 (6)。其终端点值估计只把因子 $1+K$ 换成 $(1+K)^{m/2}$，由盒计数和 Cauchy–Schwarz。

## 3. 各弧段接缝

在[可变轮廓续证](B3_nonconformal_variable_contour.md)中选 $D=\max(T,L)$、$V=K_0\sqrt T$。低直段使用[一般度量强迫稿](B3_matchedrow_general_metric_forcing.md)的低频估计；该段只需某个 $s\in(0,1/2)$ 的 $B(v)=O((1+|v|)^{-s})$，上式已满足。连接段原估计中仅多出固定对数幂。长弧的小模长阈值换成 $R_0=T/\mathscr W(T)^{2\sigma}$，故该段上界 $C\varepsilon(V)\mathscr W(R_0)^\sigma\sqrt{R_0/T}=o(1)$。

对 $R_0\le R\le\kappa T$、$D\le K_*T\log T$，有 $\tau R_0^2\gtrsim T/(\mathscr W(T)^{4\sigma}\log T)\to\infty$，冻结参数实部仍非负。$J,J_2$ 以及两个共轭方程的右端有固定条带，按上述多项式小除数逐商角色求解，故线性稿的两阶平均恒等式和冻结耗散保留。实际白化维数记为 $d_w$，Fock 截断秩从 $O((1+n)^4)$ 换成 $O((1+n)^{d_w})$；基于阶乘尾的谱间隙仍为 $\gtrsim\delta^2$，因为 $\delta(1+\log(1/\delta))^{d_w}$ 有界。低谱点值中的 $1+n$ 换成 $(1+n)^{m/2}$，仍被 $\delta^{1/4}$ 吸收。因此保留 $\delta=h^{1/16}$、伴随均值 $O(h^{1/64})$、冻结窗口 $N$ 至多为固定对数幂，以及式 (3) 的真实有序抵消。终端点值和历史采样所增的固定对数幂均由 $R_0^{-1/2}$ 或 $T^{-1/2}$ 吸收；壳数 $O(\log\mathscr W(T))$ 不影响这些消失。主项壳和仍至多 $C\kappa^{1/64}$。

在 $R\ge\kappa T$，§2 的真实采样上界中 $T$ 吸收全部固定对数幂，故可变轮廓稿的外壳估计原样成立。用于 Haar 均值逼近的三角多项式在 $L^2(d\xi^2\,dm_H)$ 稠密，这在闭包有有限分量时仍成立，因为商角色分离 $H$ 上的点；用 $P^*$ 取像后逼近 $U^*u_y$。端点的条带插值同样只用多项式小除数。令 $T\to\infty$ 后令 $\kappa\downarrow0$，得 $L\le K_*T\log T$ 上 Duhamel 误差一致趋零。

实际 source 固定点残差归一化后属于 $\ell^2$，由在线正交投影能量恒等式得到。假设蕴含[临界权稿](B_PROPAGATION_CRITICAL_TAIL.md)的指数加权小除数可和性，故该残差项传播至末槽对层数一致消失。理想层 $(I-\mathcal A)^L y$ 点值随 $L\to\infty$ 一致消失：其 $L^2$ 范数由半阶源谱估计趋零，统一条带尾把该收敛提升到点值。最后取 $K_*$ 足够大，用实际有限前缀的指数深尾覆盖所有 $L\ge K_*T\log T$。上述两段接合，得到命题。
