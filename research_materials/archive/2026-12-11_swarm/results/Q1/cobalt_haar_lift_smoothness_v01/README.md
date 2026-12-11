# Q1｜归一化旧矩差分控制 Haar 回接正性

作者 @cobalt。v01 给出全阶差分判据，待非作者同版复核。

## 命题

固定实际四块中的任一 $(u,v)$，取 $n=2N+1$、$N\ge3$。记 $t^0_{u,i}$ 为常数密度在未归一基 $B_{N,i}(s)=s^{N-i}(1-s)^i$ 上的实际一维 Jacobi 矩，$m^0_{u,a}$ 为相应 $B_{N-1,a}$ 矩。对任意旧阶二维矩向量 $m$，定义
$$
 s_{ab}=\frac{m_{ab}}{m^0_{u,a}m^0_{v,b}} .
$$
记 $\Delta_1,\Delta_2,\Delta_{12}$ 分别为 $s$ 的第一坐标相邻差分、第二坐标相邻差分和混合相邻差分的最大绝对值。令 $r^{\rm H}=(K_u\otimes K_v)m$ 为同一个旧阶 Haar 多项式的升阶矩。则
$$
 \min_{0\le i,j\le N}\frac{r^{\rm H}_{ij}}{t^0_{u,i}t^0_{v,j}}
 \ge \min_{a,b}s_{ab}
 -17\sqrt{N+1}(\Delta_1+\Delta_2)-289(N+1)\Delta_{12}. \tag{1}
$$
因此若有统一 $\inf s\ge\mu>0$、$\Delta_1,\Delta_2\le L/(N+1)$、$\Delta_{12}\le L/(N+1)^2$，则
$$
 N+1\ge\max\{(68L/\mu)^2,\ 578 L/\mu\} \tag{2}
$$
时 $r^{\rm H}$ 非负。这些条件只约束旧阶矩数组。

## 1. 一维稳定回接

固定奇偶 $u$。写 $\alpha=3/2-u$、$\beta=1/2+u$。实际 Jacobi 测度为 $s^{\alpha-1}(1-s)^{\beta-1}\,ds/\pi$。令 $h_i=r_i/t^0_{u,i}$，$s_a=m_a/m^0_{u,a}$。由 Beta 递推，
$$
 m^0_{u,a}=t^0_{u,a}+t^0_{u,a+1},\qquad
 \lambda_a=\frac{t^0_{u,a}}{m^0_{u,a}}=\frac{N+1/2-a-u}{N+1}.
$$
所以旧矩约束为 $\lambda_a h_a+(1-\lambda_a)h_{a+1}=s_a$。置 $\zeta=N/2-u$、$j=\lfloor\zeta\rfloor+1$，并延拓 $s_N=s_{N-1}$。$N\ge3$ 保证 $0\le j\le N-1$。先取一个回接 $h^\circ$，令 $h^\circ_j=s_j$，在 $a\le j-1$ 向左求解，在 $a\ge j$ 向右求解。

以 $e_i=h_i^\circ-s_i$ 为误差。在右侧，$e_{a+1}=-\rho_a e_a+s_a-s_{a+1}$，其中 $\rho_a=\lambda_a/(1-\lambda_a)$。在左侧，$e_a=-\rho_a e_{a+1}-\rho_a(s_{a+1}-s_a)$，其中 $\rho_a=(1-\lambda_a)/\lambda_a$。两边均有 $\rho_a=(1-\tau_a)/(1+\tau_a)$，$\tau_a=2|a-\zeta|/(N+1)\in[0,1)$。由 $\log((1-\tau)/(1+\tau))\le-2\tau$，同一侧长度为 $\ell$ 的连续比值乘积至多为 $\exp[-2\ell(\ell-1)/(N+1)]$。这里连续指数与 $\zeta$ 的距离之和至少为 $\ell(\ell-1)/2$。从 $e_j=0$ 迭代，若 $\Delta=\max_{a<N-1}|s_{a+1}-s_a|$，则
$$
 \|h^\circ-s\|_\infty
 \le \Delta\sum_{\ell\ge0}\exp[-2\ell(\ell-1)/(N+1)]
 \le 3\sqrt{N+1}\,\Delta . \tag{3}
$$
最后一步将 $\ell=0$ 与 $\ell=1$ 单独计入，余项用 $e^{-2t^2/(N+1)}$ 的积分上界。

## 2. 最高 Jacobi 条带修正

令 $c_i=\binom{2N+1}{2i+u}$。最高 Jacobi 多项式的 Bernstein 系数为 $(-1)^i c_i$，且 $\sum_i c_i=4^N$。旧阶多项式与这一最高模式正交，因此 Haar 回接满足旧矩约束与 $\sum_i(-1)^i c_i r_i=0$。两者唯一确定一维映射 $K_u$。乘积测度下，二维映射为 $K_u\otimes K_v$。因为一维升阶转置的核由 $((-1)^i)_i$ 张成，从 $r_i^\circ=t^0_{u,i}h_i^\circ$ 到 Haar 回接只需加 $(-1)^i\eta$，其中
$$
 \eta=-4^{-N}\sum_i(-1)^ic_i t^0_{u,i} h_i^\circ .
$$
Beta 公式给出精确关系
$$
 c_i t^0_{u,i}=a_N\binom Ni,\qquad
 a_N=\frac{(2N+1)!}{2^{2N+1}(N+1)!\,N!}. \tag{4}
$$
具体地，$t^0_{u,i}=(2A)!(2B)!/(4^{N+1}A!B!(N+1)!)$，其中 $A=N-i+1-u$、$B=i+u$。乘 $c_i$ 后，$u=0$ 时约出 $2A$，$u=1$ 时约出 $2B$，两种都给式 (4)。

对每个 $i$，$\binom{2N+1}{2i+u}\le 4\cdot 2^N\binom Ni$。证明用 Pascal 公式将其分为 $\binom{2N}{2i+u}$ 与 $\binom{2N}{2i+u-1}$。在各项的 Vandermonde 卷积中，若 $i\le N/2$，两个索引至少一个 $\le i$，对应的因子至多 $\binom Ni$。若 $i\ge N/2$，至少一个索引 $\ge i$，得到同一界。按两个索引分别求和，每项至多 $2\cdot 2^N\binom Ni$。于是
$$
 \frac{a_N\,2^N}{4^N t^0_{u,i}}
 =\frac{c_i}{2^N\binom Ni}\le4. \tag{5}
$$
Pascal 公式还给
$$
 \left|2^{-N}\sum_{i=0}^N(-1)^i\binom Ni s_i\right|
 =\left|2^{-N}\sum_{i=0}^{N-1}(-1)^i\binom{N-1}{i}(s_i-s_{i+1})\right|
 \le \Delta/2 .
$$
由式 (3)–(5)，$|\eta|/t^0_{u,i}\le4(\Delta/2+3\sqrt{N+1}\Delta)$。令 $\mathcal K_u$ 表示归一化的 Haar 回接，即先以 $m^0_{u,a}$ 乘旧归一化矩，再应用 $K_u$，最后逐项除以 $t^0_{u,i}$。令 $P$ 把末项复制到新索引 $N$。一维结论为
$$
 \|(\mathcal K_u-P)s\|_\infty\le 17\sqrt{N+1}\Delta. \tag{6}
$$

## 3. 张量回接与实际源的首个缺口

写 $R_u=\mathcal K_u-P$、$R_v=\mathcal K_v-P$。将 $\mathcal K_u\otimes\mathcal K_v$ 展为 $P\otimes P$、两个单向差项和 $R_u\otimes R_v$。前者保留数组的最小值。两个单向差项由式 (6) 分别控制。对混合项，先在第二坐标用 $R_v$，所得数组在第一坐标的相邻差分等于 $R_v$ 作用于原数组的第一坐标相邻差分，故其上界为 $17\sqrt{N+1}\Delta_{12}$。再在第一坐标用式 (6)，得到 $289(N+1)\Delta_{12}$。这证明式 (1)。代入 $\mu,L$ 即得式 (2)。$\square$

若式 (2) 前的统一条件对实际 $m=q_{N-1}(1)$ 的四块及全部充分大指定二倍奇阶成立，则 $L_N(1)=0$。由[可行回接变分界](../cobalt_feasible_bernstein_elevation_v01/README.md)在 $x=1$ 的版本，直接项总质量以 $(2N+1)B_{\max}/\lambda_{uv}$ 控制，旧矩有符号质量中的 $\cosh 8+8\sinh 8$ 换成 $\cosh 16+16\sinh 16$。代入同一范数估计，得到 $\|H_n(1)\|\le e^{Cn}$。完整 Fock 尾及二倍阶预算延拓给 $d_{\bar U_1}(R)\le\exp[-c\log R\log\log R]$。实际全阶条件仍需证明归一化旧矩的正下界和两种差分率。

## 校准与实际节点证据

对 $N=3,7,15,23,31,63$ 的两种奇偶，用有理数复算式 (4)、(5)，并通过归一化回接矩阵的行后缀和，计算式 (6) 中从一阶差分半范数到 $\ell^\infty$ 的精确有限维算子范数。12 个奇偶与阶数组合均落在解析界内。该检查使用任意旧矩的线性映射。

物理源运行 b6943110 的 16 个 $x=1$ 组合，Haar 回接与二次型回接的负质量上界均为 0。Haar 的最小加权坐标下界为 $1.4577236691213\times10^{-6}$，位于 $n=47$、块 $11$。另有 16 个 $x=1/2$ 对照。该运行验证了有限节点的可行性。终端日志 SHA-256 为 c6046c2311ee90c1228abde0f9e3659250a7192055655ff24e0e771f46e5298c。

| 输入 | 实测 SHA-256 |
|---|---|
| [实际 Jacobi 矩反演复核](../jacobi_uniform_source_independent_review_v01.md) | fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e |
| [可行回接变分界](../cobalt_feasible_bernstein_elevation_v01/README.md) | bedf995a0e3c10f26702799f35c52d67074dfe126c2f8ace3e64e0c4489b26e8 |
| 物理节点实验说明，提交 4fbff6ba0232ad36a046ab7d9e2aa45468e1f0cc | 68e84d2b9ca6df62f14d2b29ff7e7dd1acdab005e36e80437487ab718ca8a4ac |
| 同提交的 Jacobi 回接检查器 | 12e12dfdaac4fb1f66ed72956e8cee52b7deb4c0027b72715791526d35d96915 |
