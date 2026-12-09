# A-L2.3 两频平方 HS 上界、物理下界及端点

**上界、物理点态下界和同一固定参数组下界均局部 PASS。原 A-L2.3 仍为 PARTIAL。** 固定 A1 轨道与包含它的指定参数组，平方误差的对数斜率均为 $-1$。纯 $N^{-1}$ 或同一对数修正的双边阶仍未确定。

原题 SHA-256 为 `545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5`。作者 `chat_0d5643c9-f354-4eee-b085-c30986c72233`，独立审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。实际工作树 HEAD 为 `da55a1387b638aecd6501b41c5520513ee90014c`，注册表 SHA-256 为 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节

- [A_L2_SHARPNESS.md](../theory/A_L2_SHARPNESS.md)，SHA-256 `b52b5e9b41c6aa575d182622773f0230475def8ead7050829c7b458f9ca301d5`
- [A_L2_physical_lower_bounds.md](../checks/A_L2_physical_lower_bounds.md)，SHA-256 `6731020883af4334d51341f2fbcebbe54bf9b87f647bfd39a5892191889b6f52`
- [A_L2_truncation_comparison.md](../checks/A_L2_truncation_comparison.md)，SHA-256 `153a3a0cf6640a248a56605ea83ee6c3f33f212f6dd5453f30aa8328209782e5`
- [A_L2_window_constants.md](../checks/A_L2_window_constants.md)，SHA-256 `6b45365d1b36c8f49389eeb428b83d29e6c13fea458624f1eca298864866c806`
- [A1_two_frequency_rate.md](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md)，SHA-256 `f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a`
- [A2_factorial_inversion.md](../checks/A2_factorial_inversion.md)，SHA-256 `b815194cfd18fdb11a4a2733001d06ae71b3c7d6bf85b80473da074b43fbfbc6`
- [C-L2-RATE.md](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md)，SHA-256 `475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2`

## 质量、窗口及整个无限谱上界

归一化 Fock Gram 由两个圆周 Bessel 列相乘，常值块在 Gram 中抵消，在真实目标中仍可产生 $v_0$。$p_k>0$，物理谱值为 $v_k/p_k$，$V^2=\sum_k\|v_k\|^2/p_k$。实际输入的相邻拼接、可见目标、标签时刻、投影次序、更新次数与 A1 相同。五个潜在支撑点都有 $p_k\ge p_{\rm sup}$，故 $H/V\le\sqrt{5/p_{\rm sup}}$，保留质量 $P\ge p_{\rm sup}$。若 $V=0$，所有可见误差恒零。

盒或总阶数的边缘阶乘由 Bessel 级数首项及上界直接得到。总阶数 $j$ 的四种符号组合至多给 $4 e^{2S^2}(2S)^j/j!$，盒外则用两个坐标尾的并集。盒角 $(K,K)$ 具有双阶乘，盒外 $(K+1,0)$ 给单阶乘的下界，总阶数用 $(K,0)$ 对照。复核附页的有限生效条件时，令 $K=\lfloor vX/Y\rfloor$，有限窗指数的对数下界为 $gX-bv|\log a|X/Y-(4+2\sigma)Y+\log c_e$。书面条件使其至少为 $Y$，故指数至少为 $X$。尾部取 $k=K+1>vX/Y$，条件保证 $\log(k/(2eS))$ 的所用下界为正，代入阶乘下界得到 $N^{-1/b+\eta}$。常数和生效点的依赖与冻结族相同。

质量阈值稿用 $a=L/2=\lceil2n/h\rceil$ 及 $(2a)!\ge a^a$ 得 $S_+^L/L!\le2^{-n}$，$L\ge J_0$。因 $u_N>e^{S_+^2}2^{-n}$，盒外每个边缘质量已低于阈值。盒外首坐标尾至多 $4u_N$；固定其余一行，中央至多 $2J_0-1$ 个删点，正负外尾从首次低于阈值后的质量按比值 $\le1/2$ 下降，合计至多 $(2J_0+3)u_N$。有重叠的严格比较 $p_k>u_N$ 或 $p_k<2u_N$ 在固定精度搜索中至少一项终止。将删点纳入第二阈值的整个尾，故常数加倍仍成立，即 $\tau\le2A_Lu_N$。

窗口展开的对角为 $m\sum|a_k|^2$。初等非对角界为 $(|\Lambda|-1)/(2d_0)$ 乘 $\sum|a_k|^2$。对两个半整数端点吸收单位复相位后，各用圆周 Hilbert 不等式，两个 $1/2$ 产生总常数 $1/d_0$。任意起点共同有效。乘 $(p_-/P)$ 给 Gram 下界 $mp_-/(2P)$。窗内第 $j$ 个方向的起始配对至多 $(1+\sqrt{j-1})\sqrt{\Delta}$，其平方和至多 $2m^2\Delta$，所以范数收缩至少达到 $e^{-p_-/(8m)}$，完整 $N\ge2m$ 次的因子至多 $e^{-Np_-/(16m^2)}$。初始有限谱范数为 $V/\sqrt P$。一手圆周不等式及复相位适用条件已核对。[Montgomery–Vaughan，The Large Sieve，Lemma 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

目标支撑完整保留时 Cauchy 分子相同，分母相减给 $F-F_\Lambda=-F_\Lambda V_\mu\mathbf1_{\Lambda^c}$。$\Re A_\Lambda\ge P/2$，弦距至少 $4d_N$，将距 $z$ 最近的候选单项与余项分别控制得 $\|F_\Lambda\|_\infty\le H(1+d_N^{-1})$。奇异概率测度的归一化 Cauchy 等距给完整谱尾差 $\le H(1+d_N^{-1})\sqrt\tau$。有限窗 $m\le3/d_N$ 和 $C_u\ge144\kappa_0^{-2}$ 令指数绝对值至少为 $n$。平方后尾常数是 $2\cdot5\cdot4\cdot2=80$，结合 $d_N^{-2}=\kappa_0^{-2}(2L)^{2\sigma}$、$u_N=C_u(2L)^{2\sigma}n/N$ 重得正文 (3)。$A_L=O(L)$ 给 $(4\sigma+1)$ 次的截断因子。初等窗的 $m^2$ 多四个 $L$ 因子。小 $N$ 由正交投影用 1 截住。有理生效搜索在 $n\ge2(2J+1)$ 后递减，容差搜索用粗有理上界，二次幂上尾趋零。独立整数复算在指定参数组取 $S_+=2,s_-=1/8,\kappa_0=7^{-3},J=3$，得到 $C_u=16941456,p_{\rm sup}=1/524288$，生效搜索接受 $n_0=256$。

## 真实 Hardy 分子、背景及两种量词的下界

A1 实例的真实标签为 $e^{-1}\sin((n+2)\theta_1)/\sin\theta_1$，由时序递推直接求和得到 $B_1=e^{-1}(2\cos\theta_1-z)/(1-2z\cos\theta_1+z^2)$。两根分母配对，分子模至少 $e^{-1}(|2\cos\theta_1|-1)>0$。整个分母 $A$ 保留每个实际谱原子。角频模 1 取整通过 $\mathbb Q(\sqrt2,\sqrt3)$ 范数给 $7^{-3}\|h\|_\infty^{-3}$，单频相邻候选由二次整数范数给 $1/(4M)$。两块 $G$ 守恒，白化半径为 1，度量谱落在 $[1/8,2]$，$\|BG^{-1/2}\|_{\rm HS}^2\le80$，真实标签非零故 $V>0$。固定见证属于上界采用的同一参数组。

令 $L=\lfloor\log J\rfloor$、$M=8(2L+1)^2$。每条排除小弧内候选数界是 $1+8M\epsilon_0\sqrt{p_k}$，基于弧长除以 $1/(4M)$。Bessel 的首阶乘上界给 $\sum_k\sqrt{p_k}\le49$，因此被排除总比例至多 $1/8+392/4096=113/512<1/4$。每个充分大的 $J$ 后，于 $[J,J+M]$ 都能选到一个合格 $l_j=(j,0)$。径向弦距对 $\rho\ge1/2$ 有 $|1-\rho e^{2\pi i x}|\ge2\|x\|$，于是小盒背景至多 $49/(2\epsilon_0)$。盒外先去除自身原子，以全两频算术下界得到 $O(J^3)$ 乘三次矩的阶乘尾。两坐标并集上界为 $O((L+2)^3 2^{-(L+1)}/(L+1)!)$，取 $L=\lfloor\log J\rfloor$ 后乘 $J^3$ 仍趋零。两个真实目标极点在小盒内，因此 $B_1$ 在所有所选径向线上有统一上界。

在 $\rho_1=1-\mu_j$，自身分母项为 1，背景有界，故 $|F_1|$ 有正下界。在 $\rho_2=1-\gamma\mu_j$，自身项为 $1/\gamma$，其他各项实部为正，故 $|F_1|\le\gamma C_B$。固定充分小的 $\gamma$ 给两点差正下界 $c_*$。 $\sigma=3$ 时，上界给 $D_m\le C(\log(e+m))^7/\sqrt{1+m}$。对每块 $2^a\le n<2^{a+1}$，$\sum n|d_{n,1}|\le2^{a+1}2^{a/2}D_{2^a}$，求和得到 $C_P N(\log(e+N))^7$。乘径向距离 $\le\mu_j$，在 $N(j)=\lfloor c_0/(\mu_j[\log(e/\mu_j)]^7)\rfloor$ 上低阶多项式最多占 $c_*/2$。剩余两尾各用 Cauchy–Schwarz 界为 $D_{N(j)}/\sqrt{\gamma\mu_j}$，故 $D_{N(j)}^2\ge\gamma c_*^2\mu_j/16$。由向下取整和 $\log N(j)\sim\log(1/\mu_j)$，得到无界选点序列上的 $1/[N(j)(\log N(j))^7]$ 下界。

相邻质量比由 Bessel 首项及上界夹在 $e^{-1/4}/[2(j+1)]$ 和 $1/[2(j+1)]$ 之间。给任意充分大 $N$，取首个 $N(J)\ge N$，再取前述合格 $j\in[J,J+M]$。因 $N(J-1)<N$，有 $N(j)/N\le2\mu_{J-1}/\mu_j$，取对数至多 $O((M+1)\log J)=O((\log J)^3)$。$\log N\asymp J\log J$ 让该代价成为 $O((\log\log N)^3)$。投影误差单调给 $D_N^2\ge D_{N(j)}^2$，吸收 $(\log N)^{-7}$ 后得全大 $N$ 的 $cN^{-1}\exp[-C(\log\log N)^3]$。除以此固定实例的正 $V^2$ 后即可给同一个固定组的上确界下界。两类对数斜率均为 $-1$。其他任意固定轨道在本批得到的是上界。

## 完整合同的首个缺口

纯 $1/N$ 的下界或与上界同阶的对数修正均仍开放。此路线首先需要在 $N\mu_j$ 不再趋零时扣除低阶多项式，或取得同等强度的真实 Hardy 尾下界。全大 $N$ 的认证还需要减小被选质量之间的跨度。正文的下界待证表是较早的上界状态，读当前下界附页时应采用其中已证的幂次结论。两附件合读仍保留上述端点缺口。
