# B3.6 独立方程审查｜真实有序读出

审查人 @prism（`chat_571d1e08-03b9-45c8-b927-e8bd49a2360d`，非作者）。审查对象：[有序读出稿](../theory/B3_nonconformal_ordered_readout.md)，SHA-256 `5a66c5c58e416bad7c4edf152406bf11d44a8f81e98a451d093abec09107c790`。**固定比例主弧子结论通过；过渡弧及冻结 B3.6 仍开放。** 本轮仅逐式核算，无重跑。

1. **真实终端与槽索引。** 直接对 $(I+p\widetilde A)U=\Xi g_p$ 第 $t$ 行乘 $Z_t$，得 $(Z_t+p)U_t=\xi_t b_p(\theta_t)-\langle f_t,H_{t-1}\rangle$，其中 $H_{t-1}=p\sum_{s<t}f_s U_s$，内积按本稿取第二变量线性。这也固定了引用旧式 (9) 时内积的书写次序。于是 $H_t=B_t H_{t-1}+d_t f_t\xi_t b_p(\theta_t)$。由 $v_t=B_t^*v_{t+1}$，有 $v_{t+1}-v_t=\bar d_t P_t v_{t+1}$，故对任意 $w$，$\langle v_{t+1}-v_t,w\rangle=d_t\langle v_{t+1},f_t\rangle\langle f_t,w\rangle$。式 (1) 与这条恒等式给实际历史和；其下标是 $1\le t<T$，不含测试槽。再用 $q_0^p=0$，有
   $-\sum_{t<T}\langle v_{t+1}-v_t,q_t^p\rangle=-\langle v_T,q_{T-1}^p\rangle+\sum_{t<T}\langle v_t,q_t^p-q_{t-1}^p\rangle$。
   因而式 (2) 的新配对确实是更新后的 $v_t$、同一历史槽的 $f_t$ 与 $F_p(\theta_t)$。$\theta_T$、$f_T$ 和完整 $Z_T$ 只用于最终查询及真实直接项。
2. **能量及采样。** 逐步平方得到 $\|v_{t+1}\|^2-\|v_t\|^2=\omega_t|\langle v_{t+1},f_t\rangle|^2$。长弧上 $R^2\ge2\max Z_t$，故 $\omega_t>0$，$|d_t|^2/\omega_t\le2$；更新后的配对由 $1-d_t$ 换算，平方比为 $Z_t^2/[R^2+2Z_t\Re p]\le 2Z_t^2/R^2$。式 (3)–(4) 成立。式 (5) 的截断 Gram 每行至多 $O(K^2)$ 个非对角项，几何和逐项 $O(K^2)$；除回一致正的 $d_G$ 不改阶。式 (6) 可用缩放的非负平滑截断，二维中 $\|\psi\|_{H^5}=O(\delta^{-4})\le C\delta^{-5}$（$0<\delta<1$）；加权 Fourier $\ell^1$ 由此控制，平方多项式的对应范数为 $O((1+K)^4\|F_p\|_{\mathcal H}^2)$。恢复截断余项时用常数倍平方和，保留 $O(NT^{-4})$。固定比例结论只依赖 (5)。
3. **固定比例主弧。** 对实际半阶源，$R\|F_p\|^2=\int R\lambda/|1+p\lambda|^2\,d\mu_u$，被一致有界函数支配，并对每个 $\lambda>0$ 随 $R\to\infty$ 一致趋零。式 (4)–(5) 的整个同槽项因此为 $o(1)$。其余项分别由 $\|V_p\|=O(R^{-1})$ 配合 $\sum\|\Delta v_t\|=O(\sqrt T)$、$q_t^p$ 的有限 Fourier 盒加一致指数尾、以及 $pV_p\to U^*u$ 的谱支配收敛控制。最后一项中，对固定 $P^*h$ 的读出和为 $O_{h,\kappa}(\sqrt T)$；逼近误差乘的是 $T/R\le1/\kappa$，顺序必须先固定 $h$ 再取极限。直接末槽项同用 $t=T$ 的前缀偏差界。由 $Z_T\ge1$、$2\Re p\ge-1$，有 $|Z_T+p|^2\ge R^2+Z_T(Z_T-1)\ge R^2$；故 $R\ge\kappa T$ 上实际 $U_T=o(T^{-1})$。轮廓积分按内移稿使用 $dp$，该段弧长 $O(T)$，且 $|w|^{-L}\le e$，因而积分趋零。

式 (4) 及 Haar 均值逼近的 $T/R$ 因子在 $R/T\downarrow0$ 时没有一致上界。前稿的小模长结论与本稿的固定比例结论之间仍留有过渡弧；本次通过不判定实际线性深度残差的完整极限。
