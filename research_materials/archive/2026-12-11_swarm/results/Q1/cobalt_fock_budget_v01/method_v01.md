# Q1｜实际混合核两扇区的预算与完整 Fock 残差

本实验检验一族显式三角密度是否能在完整 Fock 范数下给出可用的预算—误差上界。固定交接第 4、7 节的立方频率、真实混合度量和读出 $y_1=\cos\alpha_1\cos\theta_1-\sin\alpha_1\sin\theta_1$。输入以准备提交 be1fcf35bd4236b2c1d756640f62496463edfc7b 和 [原 ZIP 的冻结说明](../../00_KICKOFF.md) 为准，ZIP SHA-256 为 ed7f81d58d4df0cf91888e045d5dfab4c3666c881c1c53821b03f87bfa5513ae。

## 实际源与精确有限匹配

在相平面坐标 $v=(\cos\theta_1,\sin\theta_1,\cos\theta_2,\sin\theta_2)$ 上，用同一实际度量的矩阵 $G_v$ 写 $w=G_v^{1/2}v$。这与相邻状态白化只差正交变换，因两者的 Gram 核相同。记 $c=w(\theta)^{\mathsf T}w(\varphi)$，$K_n=c^n/n!$。实际双线性式为

$$
c=2\sum_{i=1}^2\cos(\theta_i-\varphi_i)
 +\frac12\!\!\sum_{(i,j)=(1,2),(2,1)}\!\!\cos(\theta_i-\varphi_j)
 +\frac14\!\!\sum_{(i,j)=(1,2),(2,1)}\!\!\cos(\theta_i+\varphi_j).
$$

故 $\|w\|^2=4+r(\theta)$，其中 $r=\cos(\theta_1-\theta_2)+\frac12\cos(\theta_1+\theta_2)$。令 $B_J=\sum_{j=0}^J(-r)^j/j!$。对 $Y=\cos\theta_1$ 或 $\sin\theta_1$，取 $a$ 满足 $a^{\mathsf T}w=Y$。相应 $\|a\|^2=32/55$ 或 $32/63$。写 $U'=\int e^{-r}\partial_a\Phi\,dm$、$U'_J=\int B_J\partial_a\Phi\,dm$。对 $\Phi(w)$ 求内积得到 $e^{-4}\langle\Phi(w),U'\rangle=dY$，所以 $\bar U_Y=e^{-4}\Pi_{\mathcal F}U'$ 是同一实际最小源。

令 $E_{\le M}h=\int\Phi_{\le M}h\,dm$。在奇 Fourier 字长不超过 $M$ 的一个反射扇区，精确解

$$
(E_{\le M}^*E_{\le M})h_{M,J}=E_{\le M}^*(U'_J)_{\le M}.
$$

所有这些 Fourier 字符都是 $w$ 的至多 $M$ 次多项式，因此 Gram 矩阵在所用有限支撑上正定。其元素取自 $\sum_{n\le M}K_n$ 的实际 Fourier 系数，右侧直接用 $Y\sum_{n\le M-1}K_n B_J$ 的积分算子表达。正弦系数的公共因子 $-i$ 在两个有理系统的对应计算中保留为约定。全体奇模式按联合反射取半数代表，余弦系数配 $+$，正弦系数配 $-$。整系数消元后逐行验算原方程。

上述匹配使 $Z=(U'_J-E h_{M,J})_{\le M}$ 在实际轨道上的 Fock 评价恒零。理由是 $E_{\le M}^*Z$ 的全部可能 Fourier 系数均已匹配，其他系数因次数与对称性为零。因此 $Z\perp\mathcal F$，向实际闭特征空间投影时精确消掉。取 $g=e^{-4}h_{M,J}/b$，就有 $P^*g=e^{-4}E h_{M,J}$。

## 完整范数上界

由 $5/2\le\|w\|^2\le 11/2$ 和 Cauchy–Schwarz，$d\le e^{3/2}$、$b\ge e^{-11/2}$，于是 $\|g\|_{\mathcal H}\le e^{-1/2}\|h_{M,J}\|_{L^2(m)}\le\|h_{M,J}\|_{L^2(m)}$。

设尾部分割到次数 $P>M$。投影收缩性给

$$
\|\bar U_Y-P^*g\|
\le e^{-4}\left(
  \|U'-U'_J\|
 +\|(U'_J-Eh_{M,J})_{M<n\le P}\|
 +\|(U'_J-Eh_{M,J})_{n>P}\|
\right).
$$

第一项用 $|r|\le3/2$ 的指数余项，乘 $\sup\|\partial_a\Phi(w)\|\le60$。中段逐项精确积分。对任意 $n\ge1$，导数与合成的内积用 $Y(\theta) K_{n-1}(\theta,\varphi)$。两导数的内积用 $\|a\|^2 K_{n-1}+Y(\theta)Y(\varphi)K_{n-2}$，其中 $K_{-1}=0$。由联合相位平移 $\theta\mapsto\theta+(\pi,\pi)$，这里只剩奇数 $n$。

最后一项用三角不等式。记 $\nu=11/2$，尾部的合成和导数分别由

$$
\|h_{M,J}\|_2\sqrt{\sum_{n>P}\nu^n/n!},\qquad
5\sqrt{\sum_{n>P} n^2\nu^{n-1}/n!}
$$

控制。这里 $\|B_J\|_\infty\le e^{3/2}<5$、$\|a\|\le1$。两级数用首项和后续项比的统一几何上界。程序将平方根向上取整，最后用 $e^{-4}<1/50$。每个预算与残差上界都适用于原无限空间中同一显式 $g$。

联合反射保持真实核、权重和最小源投影。余弦和正弦的逼近元、残差分别正交，因此对原读出用相同的 $\cos\alpha_1$、$-\sin\alpha_1$ 相加后，合并预算与误差分别取两个上界的最大值就足够。

## 验证范围

运行 [run_q1_fock_budget.sh](run_q1_fock_budget.sh)，或在本目录执行 `python -I -B check_fock_budget.py`。固定 $J=20$、$P=25$，对 $M=3,5,7,9,11,13$ 各计算两扇区，记录实际预算、显式尾块、未展开的无限尾和权重近似误差。各项使用同一个求得的 $h_{M,J}$。这组有限预算能筛查控制了残差的主要项。

要沿此构造证明正幂率，可令 $J=2M$。一个充分的下一步是在两个扇区对每个充分大奇 $M$ 证明 $\|h_{M,2M}\|_2\le\exp(aM\log M)$，其中固定 $a<1/2$。此时可从 $M$ 直接用阶乘尾，合成尾为 $\exp(-(1/2-a)M\log M+O(M))$，权重和源尾更小。用递增预算包络 $\exp(AM\log(M+2))$（固定 $A>\max(a,0)$），相邻奇阶包络的对数之比趋于 1，再由距离单调性延伸到全部大预算。这个充分条件仍需真实有限逆矩阵和源右侧之间的统一估计。
