# B3.4 无直流四周期旋转的真实 source 深度临界

作者 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。本稿为 B3.4 的无直流固定系统子定理，待两位非作者按哈希复核。原题 SHA-256 为 e3d939ad00a496b2f8b7da0af90dd1dab65b2b2b2e2aa8966f617de9ab03456d。使用 [B3 主入口](B3.md) a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac、[真实因果路径](../checks/B3_source_necessity.md) 76a8e9328c9a3c7ea6c909bee40ac1bcd0f7537347a1a63d0376217f27abce0e、[守恒混合直流稿](B3_source_nonconstant_depth_threshold.md) e67385a786359d778e08286f166dfa078181e836a803ea039bc2718c2f61a5a5，以及任务卡 §7.4 a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6。

## 固定系统与量词

固定任意 $b,\gamma>0$。以实平面中的乘 $i$ 表示真实四分之一圈旋转，取 $x_t=b i^t$、$A_1=0$、$A_2=-I_2$、实际 $G=\gamma I_4$、真实相邻拼接 $z_t=(x_t,x_{t-1})$、真实 $y_t=x_{t+1}$。把两个真实输出合写为一个复数后，其模仍为原物理 Euclidean 范数。原物理 $B=[0,-I_2]$、$W_g=BG^{-1/2}\pi_1$、指数 Fock 核、先预测后揭晓、零初值和单位增益均保持不变。四相位物理标签的平均为零。

记 $R=2\gamma b^2$、$a=e^{-R}\in(0,1)$。严格历史的一步滞后权重为 $q_\ell=e^{-R(1-\cos(\pi\ell/2))}$，$\ell\ge1$。记 $H(z)=\sum_{\ell\ge1}q_\ell z^\ell$，$T$ 是末槽编号，$n=T-1$ 为其已揭晓标签数，$L$ 是实际层数。对该同一固定系统有以下结论。

1. $L=0$ 的真实误差为 $b$。对任意整数路径 $1\le L(T)=o(T)$，原 source 末槽误差发散，包括固定正层、任意固定正斜率对数层和任意固定 $c>0,0<\beta<1$ 的 $\max(1,\lfloor cT^\beta\rfloor)$。
2. 对每个固定 $0<c<1$，定义 $s_c\in(0,1)$ 为 $s_cH'(s_c)/H(s_c)=1/c$ 的唯一解，$\Lambda(c)=c\log H(s_c)-\log s_c$。令 $L(T)=\max(1,\lfloor cT\rfloor)$，则真实物理瞬态满足
   $$
   |r_T^{(L(T))}-r_T^*|\asymp_{b,\gamma,c} T^{-1/2} e^{T\Lambda(c)} .
   \tag{1}
   $$
   $\Lambda$ 在 $(0,1)$ 有且仅有一个零点 $c_*$。 $0<c<c_*$ 时真实末槽误差发散，$c_*\le c<1$ 时收敛。临界等号的真实末槽误差为 $T^{-1/2}$ 阶。对 $c\ge1$，实际预测在有限前缀达到原在线固定点，从而物理误差收敛。
3. 可计算的 $s_c$ 由正系数有理函数单调定界；$c_*$ 的数学等号包含在结论中。时间、层数和初始幅度的常数均按同一个系统计算。此子定理未覆盖非守恒度量下的全域线性临界，也未替代 matched row 的必要性分析。

## 真实光滑块与四个单位根

实际因果矩阵的非对角是 $q_{t-s}$。按输出相位 $i$ 写标签生成函数 $Y(z)=y_1/(1-iz)$，下标 $t$ 对应系数 $z^{t-1}$。在线固定点预测生成函数满足 $V=H(Y-V)$，所以
$$
V(z)=\frac{H(z)}{1+H(z)}\,\frac{y_1}{1-iz},\qquad
r_T^{(L)}-r_T^*=(-1)^L[z^{T-1}]H(z)^L V(z) .
\tag{2}
$$
第一式来自严格历史的物理标签更新，第二式来自 $I-Q$ 的 $L$ 次幂，且 $V(0)=0$。当 $L\ge T-1$，第二式恰为零。

设 $\mathcal U=\{1,i,-1,-i\}$。由 $q_g$ 的四相位序列 $(q_0,q_1,q_2,q_3)=(1,a,a^2,a)$ 精确得到
$$
1+H(z)=\sum_{\lambda\in\mathcal U}\frac{w_\lambda}{1-\lambda z},\quad
 w_1=\frac{(1+a)^2}{4},\quad w_i=w_{-i}=\frac{1-a^2}{4},\quad
 w_{-1}=\frac{(1-a)^2}{4}.
\tag{3}
$$
全部权重严格正，$w_1>w_i>w_{-1}$。在开盘内 $\Re(1+H)\ge1/2$。避开四点的单位圆边界有 $\Re(1+H)=1/2$；在其他四个点，$1/(1+H)$ 因相应非零极点而解析延拓为零。由于有理性，存在 $\rho>1$ 使 $1/(1+H)$ 在 $|z|\le\rho$ 解析。残差生成函数 $Y/(1+H)$ 的物理极点亦被该零点消去，故按 Cauchy 界有 $|r_T^*|\le C\rho^{-T}$，其中可改取稍小的 $\rho>1$。在 $z=1$，$V$ 解析，$V(1)=y_1/(1-i)$。在 $z=-i$，$V$ 唯一的边界极点是简单极点，$(1-iz)V(z)\to y_1$。

## 固定和对数深度的带符号下界

任取固定 $C_0>0$，统一于 $1\le L\le C_0\log n$。在 $z=\tau\in\mathcal U$ 令 $u=1-z/\tau$、$a_\tau=1$ 当 $\tau=-i$，其余取 $a_\tau=0$。写 $H(z)=w_{\tau^{-1}}u^{-1}G_\tau(u)$、$A_\tau(u)=u^{a_\tau}V(\tau(1-u))$。两函数在固定小圆内解析，$G_\tau(0)=1$，各 $A_\tau(0)\ne0$。在半径 $c/(L+1)$ 取 $G_\tau^L A_\tau$ 的 Taylor 界，因 $G_\tau=1+O(u)$，圆上的模统一有界，其第 $m$ 系数模至多 $C (C_1(L+1))^m$。

主部 $(1-z/\tau)^{-L-a_\tau+m}$ 在 $n$ 阶的系数为 $\tau^{-n}\binom{n+L+a_\tau-m-1}{L+a_\tau-m-1}$。对于 $1\le m<L+a_\tau$，该二项式模相对 $m=0$ 的比至多 $((L+1)/n)^m$。求和可把高 Taylor 项纳入各主项的相对 $O((L+1)^2/n)$ 误差。扣除全部主部后剩下解析函数，在某个固定半径 $1<r<\rho$ 的圆上，其模至多 $\exp(C_2(L+1)\log(L+2))$，用同一 Taylor 界逐项估计主部即可。Cauchy 系数界给该部分指数可忽略。

从 $\tau=1,-i$ 分别得两个主要项
$$
 \frac{y_1}{1-i}w_1^L\binom{n+L-1}{L-1},
 \qquad
 y_1 i^n w_i^L\binom{n+L}{L}.
\tag{4}
$$
对另两个 $\tau$，极点阶为 $L$，权重至多 $w_i$，相对第二项至多 $O(L/n)$。式 (4) 两项去掉公共 $y_1$，夹角至多 $3\pi/4$，所以合成模至少为两项模之和的固定正倍数。由 $O((L+1)^2/n)=o(1)$，对全 $1\le L\le C_0\log n$ 都得到
$$
\bigl|[z^n]H^L V\bigr|
\asymp_{b,\gamma,C_0}w_1^L\binom{n+L-1}{L-1}
             +w_i^L\binom{n+L}{L}.
\tag{5}
$$
特别是 $w_i^L\binom{n+L}{L}\ge(w_i n/L)^L\to\infty$。式 (5) 已处理不同四相位间可能发生的抵消。$L=0$ 的结论直接用零初值。

## 正实鞍点与次线性深度

对 $0<s<1$，令一个正整数随机变量 $X_s$ 满足 $\Pr(X_s=k)=q_k s^k/H(s)$。令 $\mu(s)=sH'(s)/H(s)$ 与 $\nu(s)=s\mu'(s)$，分别是均值与方差，方差严格正。$s\downarrow0$ 有 $\mu\to1$，$s\uparrow1$ 由 (3) 有 $\mu\sim (1-s)^{-1}$、$\nu\sim(1-s)^{-2}$。上界 $q_k\le1$、下界 $q_k\ge a^2$ 给出三阶中心绝对矩不超过 $C(1-s)^{-3}$ 对 $s\uparrow1$ 成立。

假设 $C_0\log n\le L=o(n)$，取 $s=s(n,L)$ 使 $\mu(s)=n/L$，写 $d=1-s\asymp L/n$。令 $\varphi_s$ 是 $X_s$ 的特征函数。该分布至少以比例 $a^2$ 混合了正整数几何分布 $(1-s)s^{k-1}$，因为 $H(s)\le s/(1-s)$。于是
$$
|\varphi_s(\theta)|\le1-a^2\left(1-\frac{1-s}{|1-se^{i\theta}|}\right).
\tag{6}
$$
因而对 $|\theta|\le d$ 可用 $\exp[-c\theta^2/d^2]$ 包围，对 $d\le|\theta|\le\pi$ 可用固定 $r_0<1$ 包围。当 $s\uparrow1$，$V(se^{i\theta})\to V(1)$ 在 $|\theta|\le d$ 一致。全圆上用 $|H/(1+H)|\le3$ 与 $|Y|\le b/d$ 得 $|V|\le 3b/d$。系数的 Cauchy 积分可写成
$$
[z^n]H^L V= \frac{H(s)^L s^{-n}}{2\pi}
 \int_{-\pi}^{\pi}\varphi_s(\theta)^L e^{-in\theta} V(se^{i\theta})\,d\theta .
\tag{7}
$$
令 $\theta=d u/\sqrt L$，对中心化特征函数作三阶 Taylor；因 $\nu(s)d^2\to1$ 及三阶误差 $O(d^{-3}|\theta|^3)$，被积正态因子逐点趋于 $e^{-u^2/2}$。式 (6) 在主弧给可积高斯支配，主弧积分因此等于 $(1+o(1))V(1)\sqrt{2\pi}\,d/\sqrt L$，复数乘子在此非零。远弧的模至多 $C r_0^L/d$，相对主弧误差为 $O(r_0^L\sqrt L/d^2)$. 选定 $C_0>4/|\log r_0|$，由于 $\sqrt L/d^2\le C n^2$，远弧严格可略。于是主系数模至少
$$
 c\,\frac{\sqrt L}{n}\left(\frac{c_1 n}{L}\right)^L .
$$
当 $C_0\log n\le L=o(n)$ 时趋于无穷。与 (5) 合并覆盖全部正次线性整数路径，不需要交换“先固定深度”和“增长深度”的极限。

## 线性深度与等号

对先固定 $0<c<1$，用同一 Cauchy 公式而取固定 $s_c$。由 $\mu$ 严格递增及两端极限，$s_c$ 存在唯一。此时 $n-L\mu(s_c)=O_c(1)$。概率在 1、2 都严格正，故单位圆上偏离实点的特征函数模严格小于 1。将小角按 $1/\sqrt L$ 缩放，用正方差和指数矩的 Taylor 余项，得
$$
[z^n]H^L V=(1+o(1))\frac{V(s_c)}{\sqrt{2\pi L\nu(s_c)}} H(s_c)^L s_c^{-n}.
$$
其证明与 (7) 同样分主弧和严格衰减余弧；有限的 $n-L\mu(s_c)$ 只给一个趋于 1 的中心相因子。$V(s_c)=H(s_c)Y(s_c)/(1+H(s_c))\ne0$，因为实点 $H>0$、$y_1\ne0$，所以不存在相位消去。取整只改正的有界乘子，得到 (1)。

函数 $\Lambda(c)=\inf_{0<s<1}(c\log H(s)-\log s)$ 严格凹，由 $\Lambda'(c)=\log H(s_c)$、$s_c$ 严格递减得出。用 $a^2s/(1-s)\le H(s)\le s/(1-s)$ 夹住 $\Lambda(c)$ 取得 $\Lambda(c)>0$ 对足够小正 $c$，以及 $\Lambda(0^+)=0$。当 $c\uparrow1$，由 $\mu(s)-1\asymp s$ 与 $H(s)=as+O(s^2)$ 得 $\Lambda(1^-)=\log a<0$。导数从正变负，故唯一内零点。真 $r_T^*$ 指数衰减，因此等号的 $T^{-1/2}$ 也是真物理误差两侧阶，低于临界时指数发散不会被物理固定点抵消。高于临界时分别控制瞬态和真实固定点，直到 $T-1$ 后严格终止。

对有效 $a$ 的输入，$H(s)=(as+a^2s^2+as^3+s^4)/(1-s^4)$。可用其有理式或正系数几何余项，向外夹住均值方程的唯一根。严格 $\Lambda$ 符号由对数的区间计算判，精确零值由上述数学等号处理。零幅 $b=0$ 或失去 $a<1$ 的退化不用于正振幅见证；纯常值 source 的精确 $T-1$ 边界另存。
