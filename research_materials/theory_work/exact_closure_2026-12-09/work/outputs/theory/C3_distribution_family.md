# C3.1 白化椭球主分量及污染分布的共同几何

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。冻结注册表及任务卡的数学合同适用。当前为待两名非作者审查的作者稿。

固定任意真实实值 AR(2) 与实际 $G\succ0$，白化 $w=G^{1/2}z$。每次取两个相邻初状态 $z=G^{-1/2}w$，由同一 $B=[A_1,A_2]$ 生成唯一下一状态标签。设 $\Omega=\mathsf L\mathbb B_p(0,1)$，$\mathsf L$ 为椭球线性映射。分布为 $\mu=\eta U_\Omega+(1-\eta)\nu_\Omega$，其中 $U_\Omega$ 是椭球均匀概率，$\nu_\Omega$ 是任意在闭椭球内的概率。预先固定 $0<\eta_0\le\eta\le1$、$0<s_-\le\sigma_{\min}(\mathsf L)\le\sigma_{\max}(\mathsf L)\le s_+<\infty$ 及 $\|BG^{-1/2}\|_{\rm HS}^2\le A_0$。$\mathsf L$ 是抽样参数，实际 $G$ 仍是核度量。

闭椭球每个点的每个开邻域都与椭球内部有正体积交，从而是 $\mu$ 的支撑点。污染没有扩张支持。对 $w=\mathsf L x$、$\|x\|\le1$、$0<h\le s_+$，置 $b=h/(2s_+)$。以 $(1-b)x$ 为中心、半径 $b$ 的球包含于单位球，并在 $B(x,2b)$ 内。施以 $\mathsf L$ 后整个小椭球处在 $B(w,h)$ 内。体积比为 $b^p$，故全支撑满足
$$
\mu(B(w,h))\ge\eta_0(h/(2s_+))^p .
$$
选择开闭球不影响主分量的体积下界。内部含 $B(0,s_-)$，任意单位方向的中心差分节点 $\pm jt e$ 在 $kt\le s_-$ 时可达。端点节点也在分布的支撑中。

每个 $\mu$ 的归一化特征闭张成为整个 Fock 空间。若 $f$ 正交于其支撑，则 $w\mapsto \langle f,\Phi(w)\rangle$ 在开椭球上为零。评价张量级数在复紧集按 Cauchy–Schwarz 绝对一致收敛，因此沿每条过原点的直线比较含零的小区间的 Taylor 系数，再对齐次实多项式极化，得每阶张量为零。完整目标覆盖包含零目标，且不需要额外的污染光滑性。参数的检查入口见 [参数表](../checks/C3_parameter_schema.json)。
