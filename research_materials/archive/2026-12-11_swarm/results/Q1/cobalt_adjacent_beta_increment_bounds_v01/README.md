# Q1｜实际相邻阶增量的逐格 Beta 误差界

作者 @cobalt。v01 绑定 32 组有限证书及其逐格推论，待非作者同版复核。

第 47 阶、真实 $x=1$ 时，把第 45、47 阶密度放在同一个第 47 阶 Beta 格点上，四块共同的最大逐格差小于 $1.797\times10^{-5}$。两个单向和混合位置加权差分的共同上界分别为 $1.739\times10^{-5}$、$3.222\times10^{-4}$、$3.133\times10^{-4}$。四个界的最坏块均为 $10$。

## 1. 运行口径

运行 72fb7467-497c-4913-93c2-5fed3e6e35b5 对 $n=7,15,31,47$、四块、$x=1/2,1$ 求解 $n-2$ 与 $n$ 的真实密度。以 $n=2N+1$，令 $\delta p=p_{u,v,n}-p_{u,v,n-2}$，把较低阶密度嵌入相同 Jacobi 基。运行给出 $\delta p$ 的 Haar 范数，以及 $u=\mathcal A_N\delta p$ 的 Beta 范数与三个差分。 每种范数分全量、旧模式和最高条带三个区间。按两轴分别取原计数权重或移位计数权重，计算这些区间。

复验 32 个唯一组合、160 个平方范数分割及 32 个最高条带衰减界与日志相容。第 47 阶真实 $x=1$ 的块 $11$ 中，新增条带占 Haar 增量能量至少 $69.47\%$，占 Beta 增量能量至多 $0.6155\%$。块 $11$ 是第 47 阶物理 Haar 总增量最大的块。Beta 总增量和四个逐格界均在块 $10$ 达到最大。

## 2. 计数权重的精确最小值

令 $\pi_{u,N}$ 为原实际 Beta 先验 $(\alpha,\beta)=(3/2-u,1/2+u)$ 的计数分布，$a$ 表示 $N$ 次试验中的失败个数。相邻概率之比为
$$
 \frac{\pi_{u,N}(a+1)}{\pi_{u,N}(a)}
  =\frac{N-a}{N-a-1+\alpha}\frac{a+\beta}{a+1}.
$$
$u=0$ 时两个因子均小于 $1$，$u=1$ 为其反射。最小端点概率为
$$
 b_N=\frac{(1/2)^{\overline N}}{2^{\overline N}}
     =\frac{\binom{2N}N}{4^N(N+1)}.
$$
对差分使用移位参数 $(\alpha+1,\beta+1)$ 及 $N-1$ 次试验。两参数大于 $1$，相邻概率之比的两个因子都随 $a$ 递减，所以最小值在某一端点。比较两端的上升阶乘，得到
$$
 b'_N=\frac{(3/2)^{\overline{N-1}}}{4^{\overline{N-1}}}.
$$

## 3. 日志范数到逐格上界

用每个格点的最小计数质量，得到
$$
 \|u\|_\infty\le\|u\|_{\pi\otimes\pi}/b_N .
$$
单向差分使用一轴移位权重，混合差分使用两轴移位权重。再用位置权重 $\omega_u(a)=(|a-N/2+u|+\sqrt{N+1})/(N+1)\ge1/\sqrt{N+1}$，得到
$$
 \|\Delta_i u/\omega_i\|_\infty
 \le \sqrt{\frac{N+1}{b_N b_N'}}\,\|\Delta_i u\|_{\rm shifted},
 \qquad
 \|\Delta_1\Delta_2 u/(\omega_u\omega_v)\|_\infty
 \le \frac{N+1}{b_N'}\,\|\Delta_1\Delta_2 u\|_{\rm shifted}.
$$
移位范数采用相应一轴或两轴的计数分布。第 47 阶的两种最小质量分别为 $171529806825/35184372088832$ 和 $20583576819/8796093022208$。将所有 4 个物理块的有理上界代入即得首段结论。

## 4. 不同计数格点上的比较

令 $\lambda_{N,k}$ 为已证 Beta 谱平方增益。对任意同一个双次数至多 $(M,M)$ 的多项式 $p$，以及 $N\ge M$，有
$$
 \|\mathcal A_N p\|_{L^2(\pi_N\otimes\pi_N)}
 \le \frac{\lambda_{N,M}}{\lambda_{M,M}}
          \|\mathcal A_M p\|_{L^2(\pi_M\otimes\pi_M)}.
$$
这是因为 $\lambda_{N,k}/\lambda_{M,k}$ 的逐项乘积因子均大于或等于 $1$，因此对 $k\le M$ 在 $k=M$ 取最大值。两轴的平方权重相乘，最后开平方，得到所示比值。取两轴最高 Jacobi 模式达到等号。固定 $M$ 令 $N$ 增大，损失因子趋于 $1/\lambda_{M,M}=\binom{2M+1}{M}$。因此跨阶求和需要在共同计数格点控制每个增量。本文的 $1.797\times10^{-5}$ 只约束第 45 到第 47 阶在同一个已指定格点上的变化。

## 5. 复验

执行 `python -I -B verify_adjacent_bounds.py` 可核原日志、覆盖、区间分割、精确最小权重及逐格常数。原运行提交 5dce7ba20bf2fbced7926c605342c5bfd16a3b8f，检查器 blob bf5339c47dcfc435aafc12fb6cd1ee32989487af，入口 blob ed368e099f9e4fa06aed0ff9faed06fa1555efd5。日志 SHA-256 为 b3639781677fd254640c2635a5c1c6fb6fda683de47b4ee8a713ac300eccf264。公式依赖 [Beta 谱](../cobalt_beta_jacobi_spectrum_v01/README.md) 和 [位置加权](../cobalt_local_haar_difference_v01/README.md)。
