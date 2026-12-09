# BP.1 单频 matched row 最佳一步诱导常数

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。本稿给 $K_*$ 的任意精度认证和同域正反变化实例，等待独立双审。

固定任一真实守恒单频圆轨道，实际核为指数 Fock，$x>0$ 为旋转能量，$\alpha=\omega/(2\pi)$，令 $c_k=e^{x\cos(2\pi k\alpha)}$、$D_t=\sum_{k=0}^{t-1}c_k$。允许常值状态分量，其核的常因子在 matched row 归一化时消去。真实因果行 $A_{ts}=c_{t-s}/D_t$ 在 $1\le s\le t$，其他为零。在每个有限整数 $T\ge1$ 上取 $\|u\|_*=\max_{t\le T}\sqrt t\|u_t\|_2$。由 [R0.1](../baseline/PROPAGATION_NORM_ERRATUM.md)，$\|I-A_T\|_*=\max_{t\le T}R_t$，其中
$$
R_t=1-\frac{2c_0}{D_t}+\frac{\sqrt t}{D_t}\sum_{s=1}^t\frac{c_{t-s}}{\sqrt s}.
$$
所以对全部前缀统一的最佳**一步诱导范数常数**是 $K_*=\sup_{t\ge1}R_t$。逐行选择同号单位块实现每个有限最大值。真实标签驱动的多层传播另需证明。

## 任意精度的上下尾及有限认证

先设固定可计算的 $\alpha$ 为无理数。将 $c_k$ 写为绝对收敛的双边 Fourier 级数，实系数 $I_{|m|}(x)$ 来自 $e^{(x/2)e^{i\theta}}e^{(x/2)e^{-i\theta}}$ 的乘积。令 $B_J=\sum_{0<|m|\le J} I_{|m|}(x)/|\sin(\pi m\alpha)|$、$\tau_J=2\sum_{m>J}I_m(x)$。对每个有限 $J$，可用无理性验证所用分母严格非零，再以有理区间封住 $B_J$。Bessel 级数逐项给 $I_m(x)\le e^{x^2/4}(x/2)^m/m!$，因此 $\tau_J$ 有可计算阶乘几何尾，$J\to\infty$ 时趋零。具体当 $J+2>x/2$ 时可用
$$
\tau_J\le 2 e^{x^2/4}\frac{(x/2)^{J+1}}{(J+1)!}
      \left(1-\frac{x}{2(J+2)}\right)^{-1}.
$$

有限角色部分的每段普通和由几何级数至多 $B_J$。按 $s^{-1/2}$ Abel 求和，有限角色加权和也至多 $B_J$，因为权差望远镜给总权 1。令 $S_t=\sum_{s=1}^t s^{-1/2}$。则分母相对于 $t I_0(x)$ 的误差至多 $B_J+t\tau_J$，加权分子相对于 $I_0(x)S_t$ 的误差至多 $B_J+S_t\tau_J$。用 $D_t\ge te^{-x}$、$S_t/\sqrt t\le2$ 得
$$
\left|\frac{\sqrt t}{D_t}\sum_{s=1}^t\frac{c_{t-s}}{\sqrt s}
          -\frac{S_t}{\sqrt t}\right|
\le \frac{3e^x B_J}{\sqrt t}+4e^x\tau_J .
$$
积分比较给 $2\sqrt{t+1}-2\le S_t\le2\sqrt t-1$，而 $c_0/D_t\le e^{2x}/t$。因此对全部 $t\ge1$，
$$
|R_t-3|\le \frac{2+3e^x B_J+2e^{2x}}{\sqrt t}+4e^x\tau_J .
$$
先令 $t\to\infty$，再令 $J\to\infty$ 得 $R_t\to3$。若频率为已知有理数，用 $c_k$ 的完整周期均值取代 $I_0(x)$。中心化周期序列的任一段和绝对值至多周期乘最大绝对项；同一推导取 $\tau=0$。直流或零幅时 $c_k$ 恒定，结论同样成立。

给 $0<\epsilon$，先认证某个 $J$ 满足 $4e^x\tau_J<\epsilon/2$，再由上式选择整数截止 $T$ 使每个 $t>T$ 故 $|R_t-3|\le\epsilon$。分别外向评价 $R_1,\ldots,R_T$ 到宽度至多 $\epsilon$，记 $L$、$U$ 为所有下、上端点的最大值。则
$$
\max(3,L)\le K_*\le \max(3+\epsilon,U),
$$
两端差不超过 $\epsilon$。输入为精确可计算的 $x,\alpha$ 及有理/无理的正确声明；有理情形给周期或有理角。实数直接按区间算术作余弦及指数。可用认证常数的上端来选 $T$，不需判定参数与阈值恰等。若 $K_*>3$，由 $R_t\to3$ 可在有限段找到其达到点，且可判证存在 $R_t>3$。认证区间给任意精度的数值，不把一般实数下的精确等号判定当成有限算法。

## 候选的真值与实际参数见证

对 $\alpha=(\sqrt5-1)/2$，由 [R0.2](../baseline/SMALL_DIVISOR_ERRATUM.md)，$|\sin(\pi m\alpha)|\ge2/(3|m|)$。取完整 $B=\sum_{m\ne0}I_{|m|}(x)/|\sin(\pi m\alpha)|$，故
$$
B\le 3e^{x^2/4}(x/2)e^{x/2}.
$$
由 $c_0/D_t\ge1/t$ 以及 $S_t\le2\sqrt t-1$，在卷积极限的有限 $B$ 界下有
$$
R_t\le 3-2/t-(1-3e^xB)/\sqrt t .
$$
当 $0<x\le1/10$，$3e^x B\le (9/20)e^{1/5}<1$，其中 $e^{1/5}\le5/4$ 来自正项级数逐项以几何级数比较。因此该真实圆轨道族有 $K_*=3$。

反例取固定 $\alpha=1/35+\sqrt2/10^6$、$x=2000$ 和 $t=36$。在 $\alpha_0=1/35$ 时，$1\le k\le34$ 满足 $1-\cos(2\pi k\alpha_0)\ge 8/35^2$，用 $1-\cos(2u)=2\sin^2u$ 与 $\sin u\ge2u/\pi$。从 $\alpha_0$ 到 $\alpha$ 的各相位改变量对 $k\le35$ 小于 $1/2000$。故 $c_{35}/c_0\ge1-1/4000$，其余 $1\le k\le34$ 的 $c_k/c_0< e^{-12}<1/4096$。只在末行保留第一个非对角项得
$$
R_{36}\ge 1+\frac{6(1-1/4000)-1}{2+34/4096}>3 .
$$
$e>2$ 及有理端点使该不等式可精确复算。该 $\alpha$ 合法且有全整数小除数：取 $q=35\cdot10^6$，最近整数 $n$ 给 $q(j\alpha-n)=35j\sqrt2+10^6j-qn$，其二次代数范数非零整数，共轭因子的绝对值至多 $(q/2+105)j$。于是 $\|j\alpha\|\ge1/[q(q/2+105)j]$。两见证均可实现为真实二维 $x_t=\sqrt{x/2}R_{2\pi t\alpha}e_1$、$A_1=0,A_2=R_{4\pi\alpha}$、实际 $G=I_4$ 的相邻态，且同一 $B$ 产生真实读出。故 $K_*=3$ 作为全族普遍命题为假，实际一步最佳常数确实依赖系统参数。
