# Q1 和角差角坐标下的四个实际 Gram 块

## 对象与结论

沿用固定立方双频、实际相平面度量 \(G_v\)、实际指数权重 \(B=e^{-r}\) 和真实读出 \(Y=\cos\theta_1\) 或 \(Y=\sin\theta_1\)。记 Haar 概率为 \(m\)。对 \(p\ge0\) 令 \(C_p\) 为核 \(c(\theta,\vartheta)^p/p!\) 的积分算子，其中 \(c=w(\theta)^\mathsf Tw(\vartheta)\) 是实际白化内积。对奇数 \(n=2N+1\) 取原奇 Fourier 球 \(|k_1|+|k_2|\le n\)，令 \(T_n=\sum_{p\le n}C_p\) 在其上的真实 Gram。衰减源为
\[
H_n^Y(x)=T_n^{-1}Y\sum_{k=0}^{N}x^k C_{2k}B .
\tag{1}
\]
该定义对 \(x=1\) 给原实际源密度。

**命题。** (1) 可以等距分到四个实际反射块，每个块的空间是两个变量各自次数至多 \(N\) 的多项式空间，权重为原 Haar 的相应 arcsine 权重。四块的核均是下文式 (4) 的 Bernstein 乘积和，共用式 (5) 的同一个右端。每块维数为 \((N+1)^2\)。两种 \(Y\) 各用其中两个块。对 \(0\le x\le1/2\)，同一个右端在每个块内满足式 (7) 的一致正函数比较。

## 1. 实际坐标与四个反射块

取 \(\theta_1=\phi+\psi,\ \theta_2=\phi-\psi\)，角度按 \(2\pi\) 取模。此映射为满射双覆盖，将 \((\phi,\psi)\) 的乘积 Haar 概率送到原 \(m\)。记 \(f_0=\cos\)、\(f_1=\sin\)。把原两个相平面坐标先分别作和差正交变换，度量的和块与差块分别为 \(\operatorname{diag}(11/4,9/4)\)、\(\operatorname{diag}(5/4,7/4)\)。再作一次固定坐标符号翻转，白化特征可写成
\[
w_{uv}(\phi,\psi)
=\sqrt{\lambda_{uv}}\ f_u(\phi)f_v(\psi),\qquad
(\lambda_{uv})_{u,v=0,1}=\frac12
 \begin{pmatrix}11&7\\9&5\end{pmatrix}.
\tag{2}
\]
例如和相平面是 \(\sqrt2\cos\psi(\cos\phi,\sin\phi)\)，差相平面是
\(\sqrt2\sin\psi(-\sin\phi,\cos\phi)\)。这些变换保持实际白化内积和核。置 \(s=\cos^2\phi,\ t=\cos^2\psi\)。则
\[
r=\cos(2\psi)+\tfrac12\cos(2\phi)=2t+s-\tfrac32,\qquad
B=e^{3/2}e^{-s}e^{-2t}.
\tag{3}
\]
原两个读出分别是 \(f_0(\phi)f_0(\psi)-f_1(\phi)f_1(\psi)\) 和
\(f_1(\phi)f_0(\psi)+f_0(\phi)f_1(\psi)\)。

原 Fourier 指标 \(k_1,k_2\) 在新坐标中的指标是 \(k_1+k_2,k_1-k_2\)。其最大绝对值等于 \(|k_1|+|k_2|\)，且原奇球恰对应两个指标均为奇数的方形支撑。核保持 \(\phi\mapsto-\phi\) 和 \(\psi\mapsto-\psi\) 两种独立反射。因此原球上有四个相互正交的块。第 \((u,v)\) 块由
\[
(W_{uv}P)(\phi,\psi)=f_u(\phi)f_v(\psi)P(s,t)
\]
表示，其中 \(P\) 的双次数至多 \((N,N)\)。这是因为 \(\cos((2a+1)\phi)\) 除以 \(\cos\phi\)，以及 \(\sin((2a+1)\phi)\) 除以 \(\sin\phi\)，分别是 \(\cos^2\phi\) 的精确 \(a\) 次多项式。另一相位同理。两个新指标均为奇数保证这些函数沿双覆盖纤维取值一致。

记
\[
d\nu(s)=\frac{ds}{\pi\sqrt{s(1-s)}},\qquad
d\nu_u(s)=\omega_u(s)\,d\nu(s),\quad
\omega_0(s)=s,\ \omega_1(s)=1-s.
\]
同样记 \(d\nu_v(t)\)。Haar 下 \(\cos^2\phi,\cos^2\psi\) 独立服从 \(\nu\)，所以 \(W_{uv}\) 将双次数多项式空间的 \(L^2(\nu_u\otimes\nu_v)\) 范数等距映到该实际 Haar 块。这里权重未另行归一，\(\nu_u\) 和 \(\nu_v\) 各有质量 \(1/2\)。

## 2. 四块的原 Gram、共同右端与范数

记
\[
\mathcal P(X,Z)=\lambda_{00}+\lambda_{10}X+\lambda_{01}Z+\lambda_{11}XZ,
\qquad
B_{k,i}(s)=s^{k-i}(1-s)^i.
\]
定义系数
\[
A^{uv}_{k,i,j}=[X^{2i+u}Z^{2j+v}]\frac{\mathcal P(X,Z)^{2k+1}}{(2k+1)!},
\qquad
A^{\mathrm{e}}_{k,i,j}=[X^{2i}Z^{2j}]\frac{\mathcal P(X,Z)^{2k}}{(2k)!}.
\]
对于 \(0\le i,j\le k\)，它们均为严格正数。按每个坐标 \(w_{uv}\) 的幂展开 \(c^{2k+1}/(2k+1)!\)。若左相位中 \(\sin\phi,\sin\psi\) 的次数分别为 \(2i+u,2j+v\)，该单项式的相位因子就是 \(W_{uv}(B_{k,i}(s)B_{k,j}(t))\)。对右相位亦然。收集上述两种次数，将 \(T_n\) 在该块共轭为 \(\mathcal T_{uv,n}\)，其积分核为
\[
\mathcal K_{uv,n}\big((s,t),(s',t')\big)=
\sum_{k=0}^{N}\sum_{i,j=0}^k
 A^{uv}_{k,i,j}B_{k,i}(s)B_{k,j}(t)B_{k,i}(s')B_{k,j}(t').
\tag{4}
\]
积分采用 \(\nu_u\otimes\nu_v\)。偶数阶 kernel 对原奇球作用为零，因为 \(\phi\mapsto\phi+\pi\) 改变 \(w\) 的符号。式 (4) 中 \(k=N\) 的 Bernstein 乘积张成整个双次数空间，故 \(\mathcal T_{uv,n}\) 在此空间自伴且正定。

对偶数阶展开，实际 \(B=e^{3/2}e^{-s'}e^{-2t'}\) 关于两种反射均为偶函数。只有 \(\sin\phi',\sin\psi'\) 次数都为偶数的项被保留，投影后的未读出右端为共同多项式
\[
F_{n,x}(s,t)= e^{3/2}\sum_{k=0}^{N}x^k\sum_{i,j=0}^k A^{\mathrm{e}}_{k,i,j}
 B_{k,i}(s)B_{k,j}(t)
 \left(\int B_{k,i}(s')e^{-s'}\,d\nu(s')\right)
 \left(\int B_{k,j}(t')e^{-2t'}\,d\nu(t')\right).
\tag{5}
\]
因此以 \(h_{uv}=\mathcal T_{uv,n}^{-1}F_{n,x}\) 表示，有
\[
H_n^{\cos\theta_1}=W_{00}h_{00}-W_{11}h_{11},\qquad
H_n^{\sin\theta_1}=W_{10}h_{10}+W_{01}h_{01}.
\tag{6}
\]
各式右侧两项正交，故各读出的平方范数恰是对应两个 \(h_{uv}\) 在各自实际权重中的平方范数和。例如 \(n=31\) 时，每个原读出的 512 维系统分成两个 256 维精确块。受审的衰减节点条件可以等价地用这四个块的共同上界核验，常数至多增加 \(\sqrt2\)，阶乘指数不变。

## 3. 实际源的一致正函数比较

令 \(B(s,t)=e^{3/2}e^{-s}e^{-2t}\)。在 \(0\le x\le1/2\) 上，
\[
0\le F_{n,x}(s,t)
\le \frac{368e^3}{\min_{u,v}\lambda_{uv}}\,
  (\mathcal T_{uv,n}B)(s,t)
\qquad((s,t)\in[0,1]^2).
\tag{7}
\]
这里 \(\mathcal T_{uv,n}B\) 指用式 (4) 对实际 \(B\) 积分，因核为有限和，结果仍为相同双次数空间中的多项式。

证明只用正系数和 Beta 矩。由 \(\mathcal P^{2k+1}=\mathcal P\,\mathcal P^{2k}\)，保留取 \(\lambda_{uv}X^u Z^v\) 的一项，得到
\[
 A^{uv}_{k,i,j}\ge\frac{\lambda_{uv}}{2k+1}A^{\mathrm{e}}_{k,i,j}.
\]
对任意 \(i\le k\)，以 \(B_{k,i}(s)\,d\nu(s)\) 归一后的 Beta 权重中，\(s\) 和 \(1-s\) 的期望分别是 \((k-i+1/2)/(k+1)\) 与 \((i+1/2)/(k+1)\)。在 \(e^{-s}\) 上使用最大与最小值的比 \(e\)，就有
\[
\frac{\int B_{k,i}(s)e^{-s}\,d\nu(s)}
{\int B_{k,i}(s)e^{-s}\,d\nu_u(s)}
\le 2e(k+1).
\]
第二相位用 \(e^{-2t}\) 得比值至多 \(2e^2(k+1)\)。因此式 (5) 中给定 \(k,i,j\) 的非负系数与式 (4) 作用于 \(B\) 的同项相比，比例至多
\(4e^3(2k+1)(k+1)^2x^k/\lambda_{uv}\)。利用
\(\sup_{k\ge0}(2k+1)(k+1)^2 2^{-k}\le\sum_{k\ge0}(2k+1)(k+1)^2 2^{-k}=92\)，得到式 (7)。

## 4. 对全预算问题的接口

上面的等距分块和式 (7) 为无条件的实际核恒等式和正函数界。当前缺的是带符号的矩估计。具体地，对每个块的所有双次数多项式 \(P\)，在原衰减节点上证明
\[
 |\langle F_{n,x},P\rangle_{\nu_u\otimes\nu_v}|
 \le e^{Cn}(n!)^\beta\,
 \|\mathcal T_{uv,n}P\|_{L^2(\nu_u\otimes\nu_v)}
\tag{8}
\]
对全部充分大的指定二倍奇阶统一成立，并满足原节点判据的 \(\beta+\delta/4<1/2\)。自伴可逆性使式 (8) 等价于对该块 \(\|\mathcal T_{uv,n}^{-1}F_{n,x}\|_2\) 的同一上界。式 (7) 对正函数有效。式 (8) 的测试多项式可任意变号，且其右侧保留实际 Gram 的抵消。这个带符号步骤正是当前未证估计。

核对采用标准库有理数算术复算四变量 Laurent 内积、Beta 矩比及 \(0\le k\le4\) 的 220 个系数关系。全阶结论由上面的代数证明给出。

| 直接输入 | SHA-256 |
|---|---|
| [固定实际核、权重和读出](cobalt_fock_budget_v01/method_v01.md) | a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512 |
| [衰减源有限节点判据](cobalt_attenuated_source_nodes_v01.md) | f418f359aa8905bd922223da737b2c14325d67505925d891157ee4fd537130ad |
| [有限节点判据独立回执](attenuated_source_nodes_independent_review_v01.md) | 66c486599a8e4741e0c14c4a30d53255c2567f4267f952a1096ace7dbf4279cf |

v02 据 [v01 独立回执](four_parity_gram_independent_review_v01.md) 补全方法稿哈希。原 [v01](director_four_parity_gram_v01.md) 的实测哈希为 8c03da6f0d97588014b9e88d6387d4b0f654a5a47dedc88349d5384644ffe699。
