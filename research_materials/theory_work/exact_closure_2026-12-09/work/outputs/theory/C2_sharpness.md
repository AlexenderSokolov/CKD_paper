# C2.6 均匀球实际均方误差的最优幂指数及端点

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。此为部分结果。以下确定全部冻结系统的最优幂指数和取到性，尚需匹配完整的非纯幂两侧尺度。

固定任意偶数状态维数 $p=2d\ge2$、$R_0>0$、真实实值 AR(2) 和实际 $G\succ0$，用同一非零物理一次目标 $W_g=BG^{-1/2}\pi_1$，均匀白化球 $R_0\mathbb B_p$ 上独立单行重启。零初值与单位增益保持。记 $a_N=\mathbb E\|W_N-W_g\|_{\rm HS}^2$。对任意固定 $\gamma<1$，$a_N=O_\gamma((1+N)^{-\gamma})$，但 $a_N$ 不属于 $O((1+N)^{-1})$。因此幂指数的上确界为 1 且未取到。

## 物理方向与上界

对旋转 $U$，其 Fock 提升 $\widehat U$ 将 $\nu(w)$ 变为 $\nu(Uw)$。均匀白化球旋转不变，故 $\mathcal T(\widehat U Q\widehat U^*)=\widehat U\mathcal T(Q)\widehat U^*$。以有限输出正交基分解 $W_g^*W_g$ 为物理一次行的秩一和。$\mathcal T^N$ 和迹均线性，单位一次向量之间可由旋转互换，因此 $a_N=a_0 h_{p,R_0}(N)$，其中 $h$ 是一次单位目标的真实平方均方误差。若 $W_g=0$ 则恒为零。上界使用 [同域多项式谱尾与二阶递推](C3.md)，取主分量 $\eta=1$、轴界 $s_\pm=R_0$。

## 端点不成立

经上面的方向归约，取 $g=\iota_1 e_1$ 为一次单位目标，$\mathsf C=\mathbb E[\nu\nu^*]$，以 $\xi$ 记该向量的谱概率测度。独立性给均值误差向量 $(I-\mathsf C)^N g$。Jensen 得
$$
h_{p,R_0}(N)\ge\int_0^1(1-s)^{2N}\,d\xi(s).
$$
反设 $h(N)\le C/(1+N)$。对 $0<\lambda\le1/2$ 取 $N=\lfloor1/\lambda\rfloor$。$(1-\lambda)^{2N}\ge(1-\lambda)^{2/\lambda}\ge1/16$，第二步由 $\log(1-\lambda)/\lambda$ 是负的递减函数，或由 $-\lambda^{-1}\log(1-\lambda)$ 是 $1/(1-t)$ 在 $[0,\lambda]$ 的平均。由于 $(1+N)^{-1}\le\lambda$，得到 $\xi([0,\lambda])\le 16C\lambda$。取 $A=\max(16C,2)$ 后对全部 $0<\lambda\le1$ 成立。层饼公式给
$$
\int_{(\lambda,1]}s^{-1}\,d\xi(s)\le 1+A\log(1/\lambda).
$$
切分谱并用两次 Cauchy–Schwarz，任给实 Fock 向量 $f$ 有
$$
|\langle g,f\rangle|\le
\sqrt{A\lambda}\,\|f\|+
\sqrt{1+A\log(1/\lambda)}\,\|\mathsf C^{1/2}f\|.
$$

用正常物理方向的低内部质量检测函数
$$
P_m(w)=w_1(1-\|w\|^2/R_0^2)^m,\qquad m\ge2 .
$$
该有限多项式是 Fock 向量，且 $\langle g,P_m\rangle=1$。球均匀径向 $u=\|w\|^2/R_0^2$ 的密度为 $d u^{d-1}$。按角方向均方 $1/p$ 及 $e^{-\|w\|^2}\le1$，
$$
\|\mathsf C^{1/2}P_m\|^2
\le \frac{R_0^2 d}{p}\int_0^1u^d(1-u)^{2m}du
\le \frac{R_0^2 d!}{2(2m)^{d+1}} .
$$
用 $w_1\|w\|^{2k}$ 的径向范数平方 $4^k k!(d+1)_k$，可取显式
$$
\|P_m\|^2\le V_m=[16\max(1,R_0^{-4})(m+d)^2]^m .
$$
确实对 $k\le m$，$4^k k!(d+1)_k\le 4^m(m+d)^{2m}$、$R_0^{-4k}\le\max(1,R_0^{-4})^m$，且二项式系数的平方和不超过 $4^m$。令 $\lambda_m=1/(m^2 V_m)$。右端第一项至多 $\sqrt A/m$。第二项由 $\log(1/\lambda_m)=O_{d,R_0}(m\log m)$ 至多 $O_{d,R_0,A}(m^{-d/2}\sqrt{\log m})$。两项均趋零，与左端等于 1 矛盾。故同一固定真实系统在端点没有 $O(1/N)$ 上界。它也给 $\limsup_N N a_N=+\infty$，未给每个大 $N$ 上的匹配下界。

下一步须把上述截断谱逆矩的积分下界升级为有明确频带权重的下界，再与 $\mathcal T$ 的实际能量上界匹配。单由均值谱界或上确界不取到，无法确定必要的对数因子与是否有可达振荡包络。
