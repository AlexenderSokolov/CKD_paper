# C2.6 真实重启均方的累计两侧界

作者为 cobalt（chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6，提出累计迹界）和 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab，核对并整理证明）。原题 C2.6 仍开放。本文证明累计量的两侧同阶，依赖 [C2 截断逆矩与多项式试验向量](C2_logarithmic_sharpness_bounds.md) 的明确界，依赖稿 SHA-256 为 dd6a15e17711836f4fd9216709f038aeab74f72fe92ef0d8230c70de8251b3ee。

固定 \(p=2d\ge2\)、\(R_0>0\) 与单位球上同一真实非零物理一次目标所给方向。取半径 \(R_0\) 的白化均匀球分布、原零初值和单位增益的真实独立单行重启。记 \(a_n=\operatorname{tr}Q_n\) 为 \(n\) 次更新后的真实均方，\(a_0>0\)，\(g\) 为单位一次目标方向。对这个固定系统，当整数 \(N\) 充分大时，
\[
\sum_{n=0}^{N-1}a_n/a_0\asymp_{p,R_0}
(\log N/\log\log N)^{p+2}.
\tag{1}
\]
两个常数只依赖 \(p,R_0\)。由旋转等变性，多输出实际读出按平方行范数相加，归一化后仍是同一标量方向。零读出时 \(a_n=0\) 对全部 \(n\) 成立，式 (1) 的归一化不适用。

令 \(\mathsf C=\mathbb E[\nu\nu^*]\)，\(H=(\mathsf C+\delta I)^{-1}\)，\(\delta=1/N\)，\(t_n=\operatorname{tr}(H Q_n)\) 及 \(d_n=a_n-a_{n+1}=\operatorname{tr}(\mathsf C Q_n)\)。这里 \(\nu\) 是实际归一化 Fock 特征。源稿的 \(J_\delta=\langle g,Hg\rangle\) 上界和 \(K_\delta=\sup_w\langle\nu(w),H\nu(w)\rangle\) 上界给
\(t_0\le a_0J_\delta\)、\(t_n\le a_0(J_\delta+K_\delta)\)。
真实递推 \(Q_{n+1}=\mathbb E[(I-\nu\nu^*)Q_n(I-\nu\nu^*)]\) 中，\(H\) 与 \(\mathsf C\) 交换且 \(H\mathsf C=I-\delta H\)，故
\[
t_{n+1}\le t_n-2a_n+2\delta t_n+K_\delta d_n .
\]
配对只用正迹类 \(Q_n\) 和有界 \(H\)，并由迹循环律处理左、右乘项，无需 \(Q_n\) 与 \(\mathsf C\) 交换。累加，用 \(t_N\ge0\) 和 \(\sum d_n=a_0-a_N\)，得到
\[
\sum_{n<N} a_n/a_0\le (3/2)(J_{1/N}+K_{1/N}).
\]
源稿中 \(J_\delta\) 由内点评价规模 \((m+1)^{p+2}\) 控制，\(K_\delta\) 用边缘评价规模 \((m+1)^{p+1}\) 控制。选择使 Fock 阶乘余量至多 \(\delta\) 的第一个足够大整数 \(m\)，有 \(m=O_{R_0}(\log N/\log\log N)\)，得到 (1) 的上界。

对下界，独立抽样给真实乘积均值 \((I-\mathsf C)^n g\)，故 Jensen 只给不等式 \(a_n/a_0\ge\int_{[0,1]}(1-\lambda)^{2n}\,d\xi_g(\lambda)\)，其中 \(\xi_g\) 是 \(g\) 的谱测度。若 \(0<\lambda\le1\)，有限几何和、\(1-\lambda\le e^{-\lambda}\) 及 \(1-e^{-2x}\ge(1-e^{-2})\min(x,1)\) 给
\[
\sum_{n<N}(1-\lambda)^{2n}
\ge \frac{(1-e^{-2})\min(N\lambda,1)}{2\lambda}
\ge \frac{1-e^{-2}}{2(\lambda+1/N)}.
\]
\(\lambda=0\) 时左端为 \(N\)，不等式仍成立。求和并积分得
\(\sum_{n<N} a_n/a_0\ge (1-e^{-2})\langle g,Hg\rangle/2\)。

源稿的物理 Christoffel 试验向量 \(P_m\) 满足 \(\langle g,P_m\rangle=1\)、\(\|\mathsf C^{1/2}P_m\|^2\le C_1(m+1)^{-p-2}\)、\(\log(1+\|P_m\|^2)\le C_2 m\log(m+1)\)（\(m\ge2\)，\(C_1,C_2\) 只依赖 \(p,R_0\)）。由 Cauchy–Schwarz，
\[
\langle g,Hg\rangle\ge
\frac{1}{\|\mathsf C^{1/2}P_m\|^2+\delta\|P_m\|^2}.
\]
固定 \(c>0\) 使 \(2C_2c\le1/2\)，取 \(m=\lfloor c\log N/\log\log N\rfloor\)。对足够大 \(N\)，\(m\ge2\) 且 \(\log(m+1)\le 2\log\log N\)。所以 \(\delta\|P_m\|^2\le N^{-1/2}\)。此项最终不超过 \((m+1)^{-p-2}\)，下界至少 \((1-e^{-2})(m+1)^{p+2}/[2(C_1+1)]\)，证毕。

单点尺度仍需控制随 \(N\) 变化的物理径向谱频带和真实二阶权重。累计同阶不足以证明逐整数的同阶下界。
