# B3.4 无直流四周期 source 深度子项逐式审查

**无直流四周期子项 PASS。B3.4 父题回执 NEEDS_REVISION。** 审稿人 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6，角色 equation_audit，独立于该子稿作者 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。实际 HEAD 为 da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d，校验 268 项通过。实测注册表为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740。冻结 B3.4 原题 SHA-256 为 e3d939ad00a496b2f8b7da0af90dd1dab65b2b2b2e2aa8966f617de9ab03456d。

| 实际输入 | SHA-256 |
| --- | --- |
| [四周期子稿](../theory/B3_source_quarter_turn_no_dc.md) | d50ac5061492870ce8c3b7768196fa3d8fa675323590b4708e3ae5956516d16c |
| [B3 主入口](../theory/B3.md) | a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac |
| [真实因果路径](../checks/B3_source_necessity.md) | 76a8e9328c9a3c7ea6c909bee40ac1bcd0f7537347a1a63d0376217f27abce0e |
| [守恒混合直流稿](../theory/B3_source_nonconstant_depth_threshold.md) | e67385a786359d778e08286f166dfa078181e836a803ea039bc2718c2f61a5a5 |
| [B 卡 §7.4](../../tasks/B_DEPTH_ALL_REMAINING.md) | a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6 |

## 原单位因果卷积和四极点

固定 $b,\gamma>0$。实平面四分之一圈转动满足 $x_{t+1}=-x_{t-1}$，实际 $G=\gamma I_4$ 作用于相邻拼接 $z_t=(x_t,x_{t-1})$。白化状态平方范数为 $R=2\gamma b^2$，白化态内积为 $R\cos(\pi(t-s)/2)$。故 $Q_{ts}=\mathbf1_{s\le t}q_{t-s}$，$q_\ell=\exp[-R(1-\cos(\pi\ell/2))]$。顺序 $0,1,2,3$ 的各滞后是 $1,a,a^2,a$，其中 $a=e^{-R}$. 真实标签为 $y_t=x_{t+1}$，复合后 $y_t=y_1 i^{t-1}$，$|y_1|=b$ 且模为原物理范数。实际 $B=[0,-I_2]$、真实 $W_g$ 与单位增益均进入该关系。

下标 $t$ 对应系数 $z^{t-1}$，设 $H=\sum_{\ell\ge1}q_\ell z^\ell$。在线因果解满足 $Q r^*=y$，所以 $R^*(z)=Y(z)/(1+H(z))$，$V=Y-R^*=H Y/(1+H)$。零预测初值给 $r^{(0)}=y$，source 层差满足 $r^{(L+1)}-r^*=(I-Q)(r^{(L)}-r^*)$。这给真实瞬态 $(-1)^L[z^{T-1}]H^L V$，且 $V(0)=H(0)=0$。当 $L\ge T-1$ 时系数严格为零。边界前一步 $L=T-2$（$T\ge2$）的瞬态系数绝对值为 $b a^{T-1}$，由 $H'(0)=a$、$V'(0)=a y_1$ 得出。$L=0$ 的真实残差仍为 $y_T$。

四角色权由 $w_\lambda=\tfrac14\sum_{k=0}^3q_k\lambda^{-k}$ 给出，故 $w_1=(1+a)^2/4>w_{\pm i}=(1-a^2)/4>w_{-1}=(1-a)^2/4>0$，总和为 1。角色 $\lambda$ 的极点位置为 $\tau=\lambda^{-1}$。由于 $\Re(1-\lambda z)^{-1}>1/2$ 在开盘内成立，且单位圆非极点处实部恰为 $1/2$，有理函数 $(1+H)^{-1}$ 可越过单位圆解析，极点处延拓值为零。$Y=y_1/(1-iz)$ 的唯一边界极点在 $-i$，故 $R^*$ 也越过单位圆解析，物理固定点残差指数衰减。$V$ 在 $\tau\ne-i$ 的值为 $y_1/(1-i\tau)$，在 $-i$ 的简单极点参数 $u=1-iz$ 下有 $uV\to y_1$。因此 $H^L V$ 的极点阶依次为 $L,L,L,L+1$（位置 $1,i,-1,-i$）。无直流的是物理标签平均，$H$ 的正角色 $w_1$ 保留。

## 小深度主部和相对误差

固定 $\tau$，记 $u=1-z/\tau$、$\eta_\tau=\mathbf1_{\tau=-i}$，提出 $w_{\tau^{-1}}^L u^{-L-\eta_\tau}$，余下解析因子为 $G_\tau(u)^L A_\tau(u)$，其中 $G_\tau(0)=1$、$A_\tau(0)\ne0$。取 Cauchy 半径 $d_0/(L+1)$，由 $|G_\tau(u)|\le1+C|u|$ 得该圆上的 $L$ 次幂有统一上界。第 $m$ 个 Taylor 系数至多 $C[C_1(L+1)]^m$。令 $k=L+\eta_\tau$，则在 $0<m<k$ 时
\[
\frac{\binom{n+k-m-1}{k-m-1}}{\binom{n+k-1}{k-1}}
=\prod_{j=1}^{m}\frac{k-j}{n+k-j}
\le ((L+1)/n)^m.
\]
因此各极点的高 Taylor 项相对自己的主项为 $O((L+1)^2/n)$，一致于 $1\le L\le C_0\log n$。减去主部后的解析余函数在固定半径 $1<r<\rho$ 上至多 $\exp(O((L+1)\log(L+2)))$，因为该圆离四点均有固定正距离，Taylor 界逐项可用。在此深度范围，其系数相对于至少为常数乘 $w_i^L$ 的主尺度指数趋零。

位置 $1$ 的主项为 $y_1 (1-i)^{-1}w_1^L\binom{n+L-1}{L-1}$，位置 $-i$ 的主项为 $y_1 i^n w_i^L\binom{n+L}{L}$。位置 $i,-1$ 各自较第二项小 $O(L/n)$，由 $w_{-1}\le w_i$ 及阶数差给出。去掉公共 $y_1$，第一项方向为 $\pi/4$，第二项的方向是 $\pi/2$ 的某个整数倍。两项的最短夹角至多 $3\pi/4$，故二者合成模至少为模之和的 $\cos(3\pi/8)$ 倍。于是作者稿式 (5) 在所有四相位和整段深度上成立。由 $\binom{n+L}{L}\ge(n/L)^L$，瞬态幅值在该段一致发散，指数小的真实固定点残差无法消去它。

## 次线性深度的主弧和余弧

令 $X_s$ 的正整数概率为 $q_k s^k/H(s)$。微分得到 $\mu=sH'/H$、$\nu=s\mu'=\operatorname{Var}(X_s)>0$。$s\uparrow1$ 时设 $d=1-s$。由 $H(s)=w_1/d+O(1)$ 及其有理导数，$\mu d\to1$、$\nu d^2\to1$。比较几何矩给中心三阶绝对矩 $O(d^{-3})$。对 $C_0\log n\le L=o(n)$，取 $\mu(s)=n/L$，于是 $d\asymp L/n$。

由 $q_k\ge a^2$ 和 $H(s)\le s/(1-s)$，每个原子概率至少是同参数正整数几何概率的 $a^2$ 倍。故作者稿式 (6) 成立。用 $|1-se^{i\theta}|^2=d^2+2s(1-\cos\theta)$，得主弧 $|\theta|\le d$ 上 $|\varphi_s(\theta)|\le\exp(-c\theta^2/d^2)$，余弧 $d\le|\theta|\le\pi$ 上 $|\varphi_s(\theta)|\le r_0<1$，常数固定于同一系统。中心化相位在 Cauchy 积分中恰与 $n=L\mu$ 配对。置 $\theta=du/\sqrt L$，三阶余项乘 $L$ 后对固定 $u$ 为 $O(|u|^3/\sqrt L)$。主弧高斯支配且 $V(se^{i\theta})$ 一致趋于非零 $V(1)$，故主积分为 $(1+o(1))V(1)\sqrt{2\pi}\,d/\sqrt L$。

在整个积分圆上，由 $\Re(1+H)\ge1/2$ 得 $|H/(1+H)|\le3$，从而 $|V|\le3b/d$。余弧相对主积分的误差为 $O(r_0^L\sqrt L/d^2)$，并有 $\sqrt L/d^2=O(n^2/L^{3/2})$。取 $C_0>4/|\log r_0|$ 便是 $o(1)$。正实半径上的 $H(s)\gtrsim n/L$，且 $s^{-n}\ge1$，因此系数模至少 $c\sqrt L\, (c_1 n/L)^L/n$。$n/L\to\infty$ 且 $L\ge C_0\log n$ 使它趋于无穷。该区与小深度区可用同一个 $C_0$，所以任意正次线性整数路径，包括在两个区间之间反复切换的路径，真实末槽误差都发散。

## 线性临界、原误差和整数

固定 $0<c<1$。方差正及 $\mu$ 两端极限 $1,\infty$ 给唯一 $s_c$，$\mu(s_c)=1/c$。取 $L=\lfloor cT\rfloor$（充分大 $T$ 时为正）、$n=T-1$。$n-L\mu(s_c)=\{cT\}/c-1$ 有界。正整数支撑含 1、2，使固定半径上的任意离零弧有严格模界小于 1。近零以 $1/\sqrt{L\nu(s_c)}$ 缩放，中心余相趋于 1，得到稿中非零主项。更显式地，瞬态的模为
\[
(1+o(1))
\frac{|V(s_c)|\,s_c\,H(s_c)^{-\{cT\}}}{\sqrt{2\pi c\,\nu(s_c)}}\,
T^{-1/2} e^{T\Lambda(c)} .
\]
固定 $c$ 下取整因子隔开零和无穷。临界整数按 $\max(1,\lfloor c_*T\rfloor)$ 取值。

设 $h(c)=-(1-c)\log(1-c)-c\log c$。几何上下界给
$h(c)+c\log(a^2)\le\Lambda(c)\le h(c)$，故 $\Lambda(0^+)=0$ 且靠近 0 严格为正。唯一临界点处的包络导数为 $\Lambda'(c)=\log H(s_c)$，随 $c$ 严格递减，因为 $s_c$ 随 $c$ 严格递减。靠近 $c=1$ 时 $H(s)=as(1+O(s))$，$\mu(s)-1\asymp s$ 给 $s_c\asymp1-c$，所以 $\Lambda(1^-)=\log a<0$。严格凹性和两端符号给唯一内零点，符号在其两侧分别正、负。$c=c_*$ 时取整因子仍严格为正且有统一上下界，指数小的 $r_T^*$ 只给相对 $o(1)$，故真实误差确为 $T^{-1/2}$ 阶。$c\ge1$ 的指定整数调度满足 $L\ge T-1$，瞬态精确终止。严格符号可外向认证，数学上的临界等号无需把可计算实数的等号判定当作算法前提。

本次 PASS 限于上述无直流四周期真实 source 系统。冻结父题还要求其他非退化旋转和多频及一般度量下的深度研究，并将 matched row 的物理初始耦合、固定点误差和必要性单独处理。临界结论使用固定斜率的取整路径，不能扩大到所有只满足 $L/T\to c_*$ 的整数序列。
