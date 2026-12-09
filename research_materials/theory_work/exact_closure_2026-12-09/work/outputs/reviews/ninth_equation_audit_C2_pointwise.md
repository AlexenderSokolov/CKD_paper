# C2.6 真实逐点均方误差的径向谱及上包络

**局部 PASS，原 C2.6 保持 PARTIAL。** 固定任意偶数维 $p=2d\ge2$、正半径 $R_0$ 和任意非零实际物理一次目标。令 $M_N=\log N/\log\log N$。充分大整数上，$a_N/a_0$ 的上界为 $C_{p,R_0}M_N^{p+1}/N$、下界为 $c_{p,R_0}M_N^{p-1}/N$。上界尺度上的归一化误差有有限正上极限和零下极限。精确下包络及可达下尺度仍待证明。

原题 SHA-256 `b5f47a730eef68e82f7a82bbee2c91f60d01cbc10732f4002ab4a332ff3bffa2`。本稿作者 `chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6`。审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`，与作者独立。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`。冻结注册表 SHA-256 为 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节

- [C2_pointwise_radial_envelope.md](../theory/C2_pointwise_radial_envelope.md)，SHA-256 `ce1cb428ac0da83130b69a04778eecec57315cea644b61c5dcf02534bfb24d60`
- [C2_sharpness.md](../theory/C2_sharpness.md)，SHA-256 `ba6e0376150e07f877a06605045bfee6b60b4a7366620930159955b4e193f184`
- [C2_logarithmic_sharpness_bounds.md](../theory/C2_logarithmic_sharpness_bounds.md)，SHA-256 `dd6a15e17711836f4fd9216709f038aeab74f72fe92ef0d8230c70de8251b3ee`
- [C2_cumulative_leading_term.md](../theory/C2_cumulative_leading_term.md)，SHA-256 `ea842f702771aa0227ccbcf179859717c999fd73d6c5971f5e7ab4218afdac77`
- [C2_discounted_second_moment.md](../theory/C2_discounted_second_moment.md)，SHA-256 `3fea92119026dbd7a0a012425f62a0e05b0932c81740751053439de0afa438bc`

冻结 [C0 单行重启协议](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) 的 SHA-256 核为 `57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df`。以下使用实际相邻对的同一均匀白化球、零初始化、真实标签 $BZ$ 及单位增益。转移的旋转等变性和迹线性使各物理一次行按平方范数相加。故 $a_N/a_0$ 与一次单位方向无关；$B=0$ 时全步为零。

## 一次角块、可逆换基与谱隙

实 Fock 单项式的平方范数为 $\alpha!$。对 $(e\cdot w)\|w\|^{2j}$ 应用拉普拉斯 $j$ 次与方向导数，得到 $4^j j!(d+1)_j$。按球面角平均，协方差作用在一次角块的每个齐次分量仍为同一方向乘径向幂。有限向量稠密且协方差有界，故其闭块不变。协方差自伴，得到约化。球密度 $d u^{d-1}$、角平方平均 $1/p$ 与 $r^2=R_0^2 u$ 给矩阵 $(R_0^2/2)c_i c_j\langle u^i,u^j\rangle_{R_0^2}$，指数权来自真实归一化。

加权首一正交多项式的低阶正交性迫使全部根在 $(0,1)$，并给单项式系数绝对值界 $\binom ji$。乘 $c_j/c_i\le(R_0^2/2)^{j-i}i!/j!$ 给换基 $U$ 的阶乘条带界。逆向展开 $u^j$ 的路径来自三项递推，亏损为 0、1、2，相应权非负且至多为 1。于是系数不超过 $\binom{2j}{j-i}$。若 $r=j-i$，乘 $i!/j!$ 后的前 $r$ 个递增因子，其几何平均至多全积 $\binom{2j}{j}$ 的 $j$ 次根，故至多 $4^r/r!$。两个三角矩阵分别由行列和指数界延拓为有界算子，有限序列上的互逆关系延拓到闭块。

同余 $U^*\mathsf C U=\operatorname{diag}(\Lambda_j)$。首一范数的最小性给 $e^{-R_0^2}h_j^{(0)}\le h_j\le h_j^{(0)}$，无指数权的范数可由 Jacobi 首项和正交积分求得。$c_{j+1}^2/c_j^2=(R_0^2/2)^2/[(j+1)(d+j+1)]$，且相邻无权范数比有正且有限的极限。故 $\Lambda_{j+1}/\Lambda_j\asymp j^{-2}$，$-\log\Lambda_j=2j\log j+O_{p,R_0}(j)$。当 $j$ 充分大，对角项严格按原索引降序并低于所有有限初始项。极小极大及 $U,U^{-1}$ 的固定界把同阶估计、相邻比和最终单根传到真实约化块的 $\lambda_j$。各 $\Lambda_j>0$ 与可逆同余排除该块内的核。

## 真实物理一次目标的谱权

微分权 $e^{-\rho u}$ 的首一正交条件，低于 $j-1$ 的配对都由次数消失，只剩 $P_{j-1}$ 方向，得 $\partial_\rho P_j=a_j^{(\rho)}P_{j-1}$。在零点的三项递推和根的交替符号给 $a_j|P_{j-1}(0)|<b_j|P_j(0)|$，从而负的对数导数大小至多 1。由 Jacobi 端点评价，$|P_j(0)|^2/h_j\asymp (j+1)^{p+1}$，故 $|t_j|^2\asymp\Lambda_j(j+1)^{p+1}$，$t_j=c_jP_j(0)$。

写单位真实特征向量为 $v_j=Uy$。广义特征方程的前块给 $\|y_{<j}\|\lesssim(\lambda_j/\Lambda_{j-1})\|y\|$。后块的 $\mathsf M_{>j,>j}-\operatorname{diag}(\Lambda_{i>j})/\lambda_j$ 在大 $j$ 一致正定，从而 $\|y_{>j}\|\lesssim |y_j|+\|y_{<j}\|$。再用 $\|y\|$ 的统一正下界，得 $|y_j|\gtrsim1$。前块逐坐标 $|y_i|\lesssim\lambda_j/\Lambda_i$，求和余量 $\lesssim\lambda_j j^{(p+1)/2}/\sqrt{\Lambda_{j-1}}=O(|t_j|/j)$。后块用 $t_i$ 的平方尾及有界 $\|y\|$，也是 $O(|t_j|/j)$。因此其余块不能消掉中心项，得到 $|\langle g,v_j\rangle|^2\asymp\lambda_j j^{p+1}$。

## 带符号递推及全整数上界

用真实 $\mathcal T(Q_n)=\mathbb E[P_wQ_nP_w]$ 与谱投影配对得 $\xi_{n+1}=(1-2s)\xi_n+\eta_n$，注入测度非负，质量为 $d_n=a_n-a_{n+1}$。这里 $Q_n$ 可不与协方差交换。比较每一步用 $e^{-2s}$ 作正乘子，再迭代该正上界。对 $s>1/2$ 的原带符号项同样成立，直接迭代原不等式时不使用带负号的乘子。独立用有理矩阵复算 12 个非交换投影步骤，其中一个谱乘子为负。径向 Fock 范数另用 $p=2,4,6$ 的单项式直接展开核对 21 项。这些有限代数核对辅助审查，所有维数和半径的结论来自上述解析推导。

取 $j$ 使 $\lambda_j\ge1/N>\lambda_{j+1}$，由阶乘谱 $j\asymp M_N$。$B_N$ 的前谱段用 $xe^{-2x}\le C/x$ 和 $\sum_{i\le j}1/\lambda_i\lesssim1/\lambda_j$，后段用 $\sum_{i>j}\lambda_i(i+1)^{p+1}\lesssim\lambda_{j+1}(j+1)^{p+1}$。故 $B_N=O(M_N^{p+1}/N)$。令 $k=\lfloor3N/4\rfloor$、$H=N-k$，早段 $n<k$ 的最短剩余阶为 $H$，用 $e^{-2Hs}\le(1+Hs)^{-1}$ 得 $E_N\lesssim a_0 M_N^{p+1}/N$。晚段直接求真实耗能和 $a_k-a_N$，移项得 $2a_N\le a_k+a_0 B_N+E_N$。因 $M_k\le M_N$，归一化后前缀系数至多 $N/(2k)\le7/10$（$N\ge28$）。向下迭代给全大整数上界。

## 同阶峰值、全整数下界与谱隙

Jensen 用真实均值乘积提供下界。在 $N_j=\lfloor1/\lambda_j\rfloor$，真实目标的第 $j$ 个谱权保留至少 $1/16$ 的幂核，给 $M_{N_j}^{p+1}/N_j$。对任一充分大整数 $N$，阈值下方的相邻 $\lambda_{j+1}$ 至少为 $c/(Nj^2)$，其幂核同样至少为 $1/16$，给 $M_N^{p-1}/N$。尾部谱权严格正也保证每个有限 $N$ 的误差正，$M_N$ 已定义的有限初始区间可调低常数覆盖。

固定内点的立方体中心评价使用每坐标 Legendre 展开，一维归一化评价平方和为 $O(D+1)$，张量给 $O_w((D+1)^p)$。截断阶和之前的 Fock 尾换算，给样本逆矩 $O_w(M_H^p)$。全支撑已有 $O(M_H^{p+1})$ 上界，边界样本为零测，且 $\int\sum_n f_n\,d\mu=\sum_n d_n\le a_0$，因此有可积支配，推出 $E_N=o(a_0 M_N^{p+1}/N)$。在 $\widehat N_j=\lfloor j/\lambda_j\rfloor$ 的任意固定正倍数上，$N\lambda_j\asymp j$、$N\lambda_{j+1}=O(j^{-1})$，前后两段分别给小 $o$ 的 $B_N$。固定次数地缩短到 $\lfloor3N/4\rfloor$ 保留这两个比较，最后余项最多为固定常数乘 $(7/10)^m$。先取 $j\to\infty$ 再取 $m\to\infty$，得到该谱隙子序列归一化误差趋零。

## 原合同首个缺口

全整数两侧尚差两次 $M_N$。首缺式是谱隙内真实注入 $\eta_n$ 经 $(I-2\mathsf C)$ 传播的匹配下包络，尤其要处理所有角分量在相邻一次径向特征值之间的贡献。审过的结论由解析证明给出；本回执未把文末无固定文件绑定的二维、四维有限谱认证当作证明输入。
