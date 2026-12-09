# 真实均方累计误差的首项常数

作者 cobalt（chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6）与 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。本轮看板 #288 给出逆矩首项和折扣解除的证明路线，本稿补写各极限。数学依赖 [截断逆矩](C2_logarithmic_sharpness_bounds.md) 和 [真实二阶折扣余项](C2_discounted_second_moment.md)。逐点 C2.6 仍开放。这是作者稿，待两名非作者审查。

固定 \(p=2d\ge2\)、\(R_0>0\) 和真实物理一次读出 \(W_g=BG^{-1/2}\pi_1\)，白化状态在同一半径 \(R_0\) 球上均匀。用真实零初值单位投影增益的独立单行重启，\(a_n\) 是 \(n\) 次更新后的真实均方。对每个固定系统且 \(a_0>0\)，全整数 \(N\to\infty\) 有
\[
\sum_{n=0}^{N-1}a_n
\sim \frac{a_0}{R_0^2(d+1)(d!)^2}
       \left(\frac{\log N}{2\log\log N}\right)^{p+2}.
\tag{1}
\]
若读出为零，则各项恒零。

## 1. 加权球多项式在零点的评价

\(u=\|w\|^2/R_0^2\)。对 \(m\ge0\)，记 \(\mathcal L_m^{w}\) 为 \(u^d e^{-R_0^2u}du\) 的次数不超过 \(m\) 的实或复多项式评价 \(Q\mapsto Q(0)\) 的平方算子范数。无指数权时，归一化 Jacobi 端点评价给
\[
\mathcal L_m^{0}=\sum_{j=0}^m (2j+d+1)\binom{j+d}{j}^{2}
\sim \frac{m^{2d+2}}{(d+1)(d!)^2}.
\tag{2}
\]
见 [Jacobi 展开与测试多项式](C2_logarithmic_sharpness_bounds.md) §球上多项式。末式来自 \(\binom{j+d}{j}=j^d/d!+O_d(j^{d-1})\) 后求和。

取整数 \(k=\lfloor\sqrt m\rfloor\)。在 \([0,1]\) 上分别用 \(e^{\pm R_0^2u/2}\) 的 Taylor 多项式 \(S_k^\pm\)，两者在 0 都等于 1，且相对误差一致趋零。对任意次数 \(m\) 的 \(Q\)，用 \(S_k^-Q\) 在无权多项式空间中评估，得到 \(\mathcal L_m^w\le(1+o(1))\mathcal L_{m+k}^0\)。取无权次数 \(m-k\) 的最小范数 \(Q(0)=1\) 试验多项式，再乘 \(S_k^+\)，给 \(\mathcal L_m^w\ge(1-o(1))\mathcal L_{m-k}^0\)。平方能量上的 \(o(1)\) 来自紧区间上指数函数严格为正和 Taylor 一致尾。故 \(\mathcal L_m^w\sim\mathcal L_m^0\)。

## 2. 物理一次方向的真逆矩

令 \(\mathsf C=\mathbb E[\nu(w)\nu(w)^*]\)、\(H_\delta=(\mathsf C+\delta I)^{-1}\)，\(g\) 为单位一次方向，\(R_\delta^{(1)}=\langle g,H_\delta g\rangle\)。由球与实际白化方向的旋转对称，只需处理 \(g\) 是第一坐标。变分式为
\[
R_\delta^{(1)}=\sup_{f\ne0}
\frac{|\langle g,f\rangle|^2}{\|\mathsf C^{1/2}f\|^2+\delta\|f\|^2}.
\]
若 \(P(w)\) 是次数至多 \(2m+1\) 的 Fock 多项式，在 \(\|w\|=r>0\) 的球面上把 \(P(r\theta)\) 投影至 \(\theta_1\)。该投影为 \(r\theta_1 Q(u)\)，其中 \(Q\) 的次数至多 \(m\) 且 \(Q(0)=\partial_1P(0)\)。实际球面投影公式为 \(Q(u)=p\int\theta_1 P(r\theta)d\theta/r\)。偶次项的积分为零，奇次项 \(2k+1\) 给 \(r^{2k}\)，首项用 \(\int\theta_i\theta_j\,d\theta=\delta_{ij}/p\)。球面上其余成分与此方向正交。由 \(u\) 的密度 \(d\,u^{d-1}\) 和 \(r^2/p=R_0^2 u/p\)，得
\[
\int|P(w)|^2 e^{-\|w\|^2}d\mu(w)
\ge \frac{R_0^2}{2}\int_0^1 |Q(u)|^2 u^d e^{-R_0^2u}du .
\tag{3}
\]
当 \(P(w)=w_1Q(u)\) 时取等。

令 \(m_*(\delta)=\log(1/\delta)/(2\log\log(1/\delta))\) 对足够小的 \(\delta\) 定义。固定任意 \(\eta\in(0,1)\)。为证上界，取 \(m=\lceil(1+\eta)m_*\rceil\)，把任意 \(f\) 截到总次数 \(2m+1\) 的 \(f_{\le}\)。目标配对精确保留。归一化 Fock 的评价尾平方上界 \(\tau_m=\sum_{j>2m+1}R_0^{2j}/j!\) 满足 \(\tau_m/\delta\to0\)，由相邻项比及 \(\log k!=k\log k-k+O(\log k)\) 得。记 \(E(f)=\|\mathsf C^{1/2}f\|^2+\delta\|f\|^2\)，则
\[
\|\mathsf C^{1/2}f_{\le}\|\le \|\mathsf C^{1/2}f\|+\sqrt{\tau_m}\|f\|
\le(1+o(1))\sqrt{E(f)}.
\]
对截断后的多项式用 (3) 及 \(\mathcal L_m^{w}\)，即 \(R_\delta^{(1)}\le(1+o(1))(2/R_0^2)\mathcal L_m^w\)。这里截断用于上界证明，算法及真协方差未截断。

为证下界，取 \(m=\lfloor(1-\eta)m_*\rfloor\)，用 §1 的 \(Q=S_k^+Q_{m-k}^{0}\)，其中 \(Q_{m-k}^{0}(0)=1\) 是无权 Christoffel 试验多项式。取 \(P(w)=w_1Q(u)\) 对应 Fock 向量 \(f\)。由 Jacobi 系数 \((-1)^\ell \binom{j}{\ell}\binom{j+d+\ell}{j}\) 与有限和，\(Q_{m-k}^{0}\) 的单项式系数绝对和为 \(e^{O_p(m)}\)。分母 \(\mathcal L_{m-k}^{0}\) 至少为 1，端点权重仅多项式增长。乘 \(S_k^+\) 再代入 \(u=\sum_iw_i^2/R_0^2\)，系数绝对和仍为 \(e^{O_{p,R_0}(m)}\)。总次数不超过 \(2m+1\)，单项式多重阶乘 \(\alpha!\le(2m+1)!\)，从 Fock 正交展开得 \(\|f\|^2\le e^{2m\log m+O_{p,R_0}(m)}\)。因此 \(\delta\|f\|^2=o(m^{-(p+2)})\)；而球内能量由 (3) 的等号与 §1 的试验多项式给 \((1+o(1))(R_0^2/2)/\mathcal L_{m-k}^{0}\)。目标配对为 1。变分式遂给 \(R_\delta^{(1)}\ge(1-o(1))(2/R_0^2)\mathcal L_{m-k}^{0}\)。上下两端先固定 \(\eta\) 取 \(\delta\downarrow0\)，再令 \(\eta\downarrow0\)，得到
\[
R_\delta^{(1)}\sim \frac{2}{R_0^2(d+1)(d!)^2}m_*(\delta)^{p+2}.
\tag{4}
\]
对多输出物理 \(W_g\)，各实际一次行分别迹配对，旋转对称使结果乘总能量 \(a_0\)。这给 \(R_\delta=\operatorname{tr}(H_\delta Q_0)=a_0 R_\delta^{(1)}\)。

## 3. 折扣解除

实际二阶递推的折扣证书给 \(z\sum_{n\ge0}z^n a_n\sim R_\delta/2\)，\(z=(1+2\delta)^{-1}\)。令 \(S_N(c)=\sum_{n\ge0}e^{-c(n+1)/N}a_n\) 对固定 \(c>0\)，则 \(\delta=(e^{c/N}-1)/2\sim c/(2N)\)。由 (4)，每个固定 \(c\) 的 \(S_N(c)\) 都以式 (1) 的右端 \(L(N)\) 为等价主项。对上界，由权重在 \(n<N\) 时至少 \(e^{-c}\)，\(\sum_{n<N}a_n\le e^c S_N(c)\)，最后令 \(c\downarrow0\)。对下界，\(n\ge N\) 时 \(e^{-c(n+1)/N}\le e^{-c/2}e^{-(c/2)(n+1)/N}\)，故 \(\sum_{n<N}a_n\ge S_N(c)-e^{-c/2}S_N(c/2)\)，最后令 \(c\uparrow\infty\)。先固定 \(c\)，再取整数 \(N\to\infty\)。严格保留权重的非负性和两次极限的次序，得 (1)。

累计主项精确。逐点 \(a_N\) 的同阶上下界需要更细的真实二阶频带控制。
