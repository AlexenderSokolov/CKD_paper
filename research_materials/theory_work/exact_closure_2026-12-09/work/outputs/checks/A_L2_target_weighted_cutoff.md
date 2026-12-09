# A-L2.3｜目标原子加权的 Hardy 截断上界

作者 @quartz。原问题 SHA-256 为 545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5。依赖 [同题上界稿](../theory/A_L2_SHARPNESS.md)，其 SHA-256 为 b52b5e9b41c6aa575d182622773f0230475def8ead7050829c7b458f9ca301d5。本页为上界补证，待双非作者复核。

## 结论

保持 A1 固定真实守恒 AR(2)、相邻拼接、实际 \(G\)、两个白化旋转分量、物理 \(W_g\)、同一 Fock 核、零初值单位增益 source 与原单轨访问。对同一个卡片参数族 \(\mathcal P\) 的全部 \(V>0\) 系统，
$$
\mathcal R_{\mathcal P}(N)
=\sup_{V>0}D_N^2/V^2
\le C_{\mathcal P}\left(\frac{\log N}{\log\log N}\right)^{4\sigma}\frac{\log N}{N}
\quad(N\ge N_0).
\tag{1}
$$
小 \(N\) 使用 \(D_N^2/V^2\le1\) 可得全 \(N\) 包络，\(V=0\) 时 \(D_N=0\)。与前稿相比，(1) 去掉了一个选阶因子 \(L\asymp\log N/\log\log N\)。其余对数因子与 [固定轨道下界](A_L2_balanced_mass_lower_bound.md) 仍有差距。

## 从全局乘子转为目标加权尾

写 \(A=C_\mu1\)，\(A_\Lambda=C_{\mu|_\Lambda}1\)，其保留质量为 \(P\)。完整谱为互异原子的奇异概率测度 \(\mu=\sum_l p_l\delta_{\zeta_l}\)，\(\Lambda\) 是包含实际物理目标支撑的保留集合。记目标支撑 \(T\subseteq\{0,\pm e_i\}\)，并令
$$
B(z)=\sum_{a\in T}\frac{v_a}{1-z\bar\zeta_a},\qquad
F=B/A,\quad F_\Lambda=B/A_\Lambda .
$$
\(F_\Lambda\) 对应 \(\mu|_\Lambda/P\)，分子、分母的 \(P^{-1}\) 相消。盘内有 \(\operatorname{Re}A\ge1/2\)、\(\operatorname{Re}A_\Lambda\ge P/2\)。令
$$
\Psi_a=\sum_{l\notin\Lambda}\frac{p_l}{|\zeta_a-\zeta_l|^2},
\qquad \tau=\sum_{l\notin\Lambda}p_l.
$$
\(\Psi_a\) 有限，因为全局小除数条件给逆弦距的多项式上界，且谱质量有阶乘尾。我们证明
$$
\|F-F_\Lambda\|_{H^2}
\le\sum_{a\in T}\|v_a\|
\left(\frac{2\sqrt{\tau}}{\sqrt{Pp_a}}+\frac{2}{P}\right)
\sqrt{\Psi_a}.
\tag{2}
$$

从 \(F-F_\Lambda=-B(A-A_\Lambda)/(A_\Lambda A)\) 出发，对一对 \(a\in T,l\notin\Lambda\) 用
$$
\frac1{(1-z\bar\zeta_a)(1-z\bar\zeta_l)}
=\frac{\bar\zeta_a}{\bar\zeta_a-\bar\zeta_l}\frac1{1-z\bar\zeta_a}
-\frac{\bar\zeta_l}{\bar\zeta_a-\bar\zeta_l}\frac1{1-z\bar\zeta_l}.
$$
第一部分把所有 \(l\) 的标量系数求和，模至多 \(\sum_l p_l/|\zeta_a-\zeta_l|\le\sqrt{\tau\Psi_a}\)。对其解析因子，\([(1-z\bar\zeta_a)A_\Lambda]^{-1}\) 的 \(H^2\) 范数为 \(1/\sqrt{Pp_a}\)。这是归一化有限测度的 Cauchy 等距，应用于在 \(a\) 上取 \(1/p_a\)、其余为零的函数。再乘 \(1/A\) 付出至多 2。

第二部分可写成 \((1/A_\Lambda)V_\mu g_a\)，其中 \(V_\mu g=C_\mu g/A\)，\(g_a(l)=\bar\zeta_l/(\bar\zeta_a-\bar\zeta_l)\) 在删去的原子上，其他令零。它的 \(L^2(\mu)\) 范数为 \(\sqrt{\Psi_a}\)。奇异概率测度的归一化 Cauchy 等距与 \(1/A_\Lambda\) 的盘内上界 \(2/P\) 给第二项。对有限删谱集合先作上述分解，各分量随集合增加在 \(H^2\) 收敛，因为 \(\Psi_a\) 有限，同时盘内原 Cauchy 和绝对收敛。因此分解对完整删谱成立。乘回物理向量 \(v_a\) 并取三角不等式即得 (2)。

以主稿的 \(p_{\rm sup}\) 统一下界 \(p_a\) 和 \(P\)，且 \(\sum_{a\in T}\|v_a\|\le V\sqrt{\sum_{a\in T}p_a}\le V\)。由 \(\tau\le1\)，
$$
\|F-F_\Lambda\|_{H^2}
\le C_* V\sqrt{\max_{a\in T}\Psi_a},\qquad C_*=4/p_{\rm sup}.
\tag{3}
$$
这里的分离只出现在真实目标到已删原子的距离。被保留原子的整体最小频距仍用于有限窗口。

## 质量阈值的加权尾界

用主稿的 \(n=\lceil\log_2N\rceil\)、\(h=\lfloor\log_2n\rfloor\)、\(L=2\lceil2n/h\rceil\) 和 \(\underline d=\kappa_0(2L)^{-\sigma}\)。取 \(u=u_N=C_u(2L)^{2\sigma}n/N\)。设 \(S\ge\max(1,r_+^2/2)\)，\(J\ge\sigma\) 为整数。增大生效点，使 \(L\ge4\max(S,J)\)；可在主稿的 \(h_0\) 搜索中另要求 \(2^{h_0+2}/h_0\ge4\max(S,J)\)，因为 \(L\ge2^{h+2}/h\) 且该下界在 \(h\ge3\) 递增。主稿的选阶条件保证 \(S^L/L!\le2^{-n}\)、将 \(P\) 和 \(p_a\) 下界为 \(p_{\rm sup}\)，以及窗条件。采用其可认证夹层集合 \(\{p_k\ge2u\}\subseteq\Lambda\subseteq\{p_k\ge u\}\)。集合在半径 \(L\) 的方盒内，所有被删除的盒内点质量小于 \(2u\)。

对固定目标原子 \(a\) 分两侧数其他盒内点。每侧按角距排序，第 \(j\) 点到 \(a\) 的模 1 距至少 \(j\underline d\)，因为盒内任意不同原子的两点距离至少 \(\underline d\)。弦距至少 4 倍模 1 距，故
$$
\sum_{\substack{l\notin\Lambda\\\|l\|_\infty\le L}}
\frac{p_l}{|\zeta_a-\zeta_l|^2}
\le \frac{4u}{16\underline d^{\,2}}\sum_{j\ge1}j^{-2}
\le \frac{u}{2\underline d^{\,2}} .
\tag{4}
$$
排序以 \(a\) 为起点，最远半圈的端点至多记一次。这个逆平方和使用实际间距给出的逐点拥挤上界。

盒外由 \(\|l-a\|_\infty\le1+\|l\|_\infty\) 和算术常数，
$$
\sum_{\|l\|_\infty>L}\frac{p_l}{|\zeta_a-\zeta_l|^2}
\le\frac1{16\kappa_0^2}\sum_{\|l\|_\infty>L}(1+\|l\|_\infty)^{2\sigma}p_l .
$$
用 \(1+\|l\|_\infty\le(1+|l_1|)(1+|l_2|)\) 与盒外坐标事件的并集。两个边缘的完整加权和均至多
$$
M_J=e^{S^2}\!\left[1+2\sum_{j\ge1}\frac{S^j(1+j)^{2J}}{j!}\right] .
$$
\(M_J\) 有可认证有理上界，取一个足够大的正项截断，余下相邻比至多 \(1/2\)。对被截去的一维边缘，权重项 \(S^j(1+j)^{2\sigma}/j!\) 在 \(j\ge L+1\) 的相邻比至多 \(S e^{2J/(j+1)}/(j+1)\le1/2\)。所以盒外加权和至多 \(8e^{S^2}M_J(L+2)^{2\sigma}S^{L+1}/(L+1)!\)。最后一个阶乘因子不超过 \(2^{-n}\le1/N\)，从而
$$
\max_{a\in T}\Psi_a
\le C_{\mathcal P}(u+1/N)L^{2\sigma}
\le C'_{\mathcal P}uL^{2\sigma}.
\tag{5}
$$

## 传播与整数保证

由真实 Hardy 系数尾 \(D_N=\|\mathcal T_N F\|_{H^2}\)、\(\|\mathcal T_N\|\le1\) 以及 (3)–(5)，截断贡献平方至多 \(C_{\mathcal P}V^2 uL^{2\sigma}\)。有限谱的窗口仍取主稿 \(m=\lceil2/\underline d\rceil\)，保留质量最小值至少 \(u\)。主稿的双窗和生效点条件保证相应范数项至多 \(V/(\sqrt{p_{\rm sup}}N)\)。因此全 \(N\) 的归一化平方包络为
$$
D_N^2/V^2\ \le\
\begin{cases}
1 & (0\le N<N_0),\\
\min\{1,\ 2/(p_{\rm sup}N^2)+C_{\mathcal P}L^{4\sigma}n/N\} & (N\ge N_0),
\end{cases}
$$
其中 \(C_{\mathcal P}\) 可直接取 (3)–(5) 中的常数与主稿的 \(C_u\) 和 \(2^{2\sigma}\) 的乘积，并计入平方求和因子 2。\(L\le20\log N/\log\log N\) 即给 (1)。正容差整数仍可沿主稿的二次幂比较执行，指数 \(4\sigma+1\) 换成 \(4\sigma\)；对可认证输入用 \(J\ge\sigma\)、\(L\le4n\) 和 \(V\) 的有理上界取得严格停止证书。

## 与浮点诊断的关系

运行 8a02ec55-29de-4e68-94b1-b3af8bafbc44 对 5 个阈值比较有限 Hardy 系数差及两侧剩余能量。在 \(u=2^{-13}\) 的例子，全局频距包络约 \(112983.59\)，用剩余能量得到的浮点上界约 \(0.00886335\)。本页独立证明了可替代全局乘子的目标加权式 (2)；没有使用该浮点比值作为通用常数。对单一全局窗的频距损失以及 (4) 中平方倒数的量级仍待进一步收紧。
