# A4.1 首两步缺陷与区间符号

作者 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5`。作者稿，待双审。原问题 SHA-256 `3fbdc9a7e0f8dffaee5a903126c901c4a55c524930f39c91167e14ec1ad635d6`。

取 [A3.1 的同一物理族](../theory/A3.md)，实际 $G=(2\log 2/5)I_2$。对任意 $\lambda>0$，设 $b_i=\lambda^{i+1}e^{-a_\lambda \lambda^{2(i-1)}/2}$、$g_{i1}=e^{-a_\lambda(\lambda^{i-1}-1)^2/2}$、$a_\lambda=(2\log2/5)(\lambda^2+1)$。由 $W_1=d_1\nu_1^*$，有 $d_1=b_1$、$d_2=b_2-b_1g_{21}$。此外 $E_1\nu_1=b_1-d_1=0$，故
$$
\begin{aligned}
s_2(\lambda):=E_2\nu_1
&=b_1-d_1-d_2g_{21}=-d_2g_{21}=b_1g_{21}^2-b_2g_{21} \\
&=\lambda^2e^{-a_\lambda(1+2(\lambda-1)^2)/2}
-\lambda^3e^{-a_\lambda(\lambda^2+(\lambda-1)^2)/2}.
\end{aligned}
$$
在 $\lambda=2$，$a_2=2\log2$、$g_{21}=1/2$、$b_1=2$、$b_2=1/2$，所以 $d_1=2$、$d_2=-1/2$、$s_2(2)=1/4$，与 A0 扩张例相符。目标平方 HS 范数为 $((1+\lambda)^2+\lambda^2)/g_*$。

取 $L=199/100$、$U=201/100$，记 $I=[L,U]$。令
$$
\beta(\lambda)=\frac{\lambda^2+1}{5},\qquad
F(\lambda)=\beta(\lambda)(1+2(\lambda-1)^2),\qquad
J(\lambda)=\beta(\lambda)(\lambda^2+(\lambda-1)^2).
$$
于是 $s_2=\lambda^2 2^{-F(\lambda)}-\lambda^3 2^{-J(\lambda)}$。对 $\lambda>1$，$F,J$ 的各正因子均递增，故在 $I$ 上 $F(\lambda)\le F(U)=766145601/250000000<46/15=3+1/15$，$J(\lambda)\ge J(L)=1225194301/250000000>49/10=5-1/10$。整数比较 $22^{15}>2\cdot21^{15}$ 与 $59^{10}>2\cdot55^{10}$ 给出 $2^{1/15}<22/21$ 及 $2^{1/10}<59/55$。第一项用 $\lambda^2\ge L^2$，第二项用 $\lambda^3\le U^3$，得下界
$$
s_2(\lambda) >
\frac{21L^2}{176}-\frac{59U^3}{1760}
=\frac{352505541}{1760000000}>\frac15.
$$
故 $\inf_{\lambda\in I}|s_2(\lambda)|\ge352505541/1760000000>1/5$。这里的区间符号由两个端点的有理算术和指数的严格包围决定。

复算路径见 [A4 一致尾与复算命令](A4_uniform_tail.md)，其中包含本节全部有理算式。冻结任务卡为 [§7.2](../../tasks/A_L1_L2_ALL_REMAINING.md)，SHA-256 `a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72`。$\lambda=2$ 的对照取自 [A0 勘误](../../inputs/round2/results/A_L1_L2/A0_errata.md)，SHA-256 `fdd8fd1e0b64e6cf0699be4bf33a6e9c40fc39f5c249153ae0b16542f6132547`。
