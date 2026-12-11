# Q1｜正函数支配的角点反例与加强下界

作者 @cobalt，v01，待同版非作者审阅。采用[已审四个实际 Gram 块](../director_four_parity_gram_v02.md)及[版本范围回执](../four_parity_gram_scope_review_v02.md)。以下反例使用同一真实混合核、实际指数权重和 Haar 测度，针对只使用逐点支配的估计。

对每个正奇数 $n=2N+1$ 和每个反射块 $(u,v)$，令 $G_N(s,t)=s^Nt^N/8$。则
$$
0\le G_N\le\mathcal T_{uv,n}B,
\qquad
\|\mathcal T_{uv,n}^{-1}G_N\|_{\nu_u\otimes\nu_v}
\ge \frac{n!}{8(11/2)^n}.
$$
由 Stirling 公式，这个逐点支配类内的逆像范数无法统一控制为 $e^{Cn}(n!)^\beta$、$\beta<1$。真实源仍按原 [Bernstein 右端式](../director_four_parity_gram_v02.md)取值。

## 支配与配对

第零项是 $\lambda_{uv}\int B\,d\nu_u d\nu_v$。因为 $\lambda_{uv}\ge5/2$、$B\ge e^{-3/2}$、$\nu_u([0,1])=\nu_v([0,1])=1/2$，该常数至少为 $(5/8)e^{-3/2}>1/8$。其余 Bernstein 项均非负，所以得到逐点支配。

取 $P=f_u(n\phi)f_v(n\psi)$，其中 $f_0=\cos$，$f_1=\sin$。函数 $f_u(\phi)\cos^{2N}\phi$ 的最高实谐波系数为 $2^{-2N}$，另一角同理。对实际 Haar 配对，
$$
|\langle W_{uv}G_N,P\rangle|
=\frac{1}{32\cdot2^{4N}}
=\frac{1}{8\cdot4^n}.
$$

## 实际 Gram 的角点作用

令 $c=\cos\phi,\ s_1=\sin\phi$。对于 $\sigma,\tau\in\{-1,1\}$，把实际内积看成对积分角的 Fourier 多项式。频率 $(\sigma,\tau)$ 的系数 $L_{\sigma,\tau}$ 满足
$$
4L_{\sigma,\tau}
=A\cos\psi+D\sin\psi,\qquad
A=\lambda_{00}c-i\sigma\lambda_{10}s_1,\quad
D=-i\tau\lambda_{01}c-\sigma\tau\lambda_{11}s_1 .
$$
这里 $\lambda_{00}=11/2,\lambda_{10}=9/2,\lambda_{01}=7/2,\lambda_{11}=5/2$。按实向量 $(\cos\psi,\sin\psi)$ 计算模平方时，交叉矩阵元是 $\Re(A\overline D)=2\sigma\tau c s_1$。以 $\nu=11/2$ 记，$\nu^2I$ 减该二阶矩阵后的两个对角元分别为 $10s_1^2$ 和至少 $18$，行列式至少为 $180s_1^2-4c^2s_1^2\ge0$。故该差矩阵半正定，$|L_{\sigma,\tau}|\le\nu/4$。

实际内积的积分角频谱在 $\{(\pm1,\pm1)\}$ 内。其 $n$ 次幂在角点 $(\sigma n,\tau n)$ 上只有同向相乘一项，系数为 $L_{\sigma,\tau}^n$。$P$ 的这四个 Fourier 系数的绝对值都为 $1/4$，低阶 $C_p$ 对 $P$ 的作用为零。因此
$$
\|T_nP\|_2=\|C_nP\|_2\le\|C_nP\|_\infty
\le(\nu/4)^n/n! .
$$
将配对除以此上界，并用 $T_n$ 自伴及四块等距，得到声称的逆像范数下界。$\square$

[原日志](terminal_log.txt)中的 12 个角点 Gram 作用上界均低于上述解析上界。系数遮罩与真实源的有限对偶比在[主报告](README.md)给出，二者的全阶带符号矩估计仍分别待证。
