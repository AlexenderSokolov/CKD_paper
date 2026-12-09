# A-L2.4 给 B2 的物理参数、商角色和源误差接口

作者 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6。原题 SHA-256 为 660267368e1b5c6a7d2c2944fb7052fb4927cdd9ef924155b068161fa5b62147。和 [A-L2.4 主稿](../theory/A_L2_MULTIFREQUENCY.md) 一并待审。采用 [B2 主入口](../theory/B2.md) 实测 SHA-256 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c 的相邻拼接和原单位约定。守恒及商角色约定对齐 [B2.2](../theory/B_CONSERVING_MULTIFREQUENCY.md) ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c 与 [B2.4](../theory/B_RESONANT_HAAR_MERGE.md) 0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2。

## 可直接代入的数据

下列量使用同一真实实值 AR(2)，$n=t-1$，初相位吸收到白化平面基中。$W_g=BG^{-1/2}\pi_1$。

| 对象 | 公式和输入 | 适用口径 |
| --- | --- | --- |
| 系统与物理状态 | $z_t=(x_t,x_{t-1})$；伴随矩阵 $C_{\rm sys}$；实际 $G$；$w_t=G^{1/2}z_t$；$D=BG^{-1/2}$；$y_t=Dw_t$ | A 的误差包络采用 $C_{\rm sys}$ 在实际轨道张成上对该 $G$ 等距。 |
| 活跃分量 | $c$；各 $(r_i,a_i,b_i,\alpha_i)$；$x_i=r_i^2$、$s_i=x_i/2$；$X=\sum_i x_i$、$R^2=\|c\|^2+X$ | $r_i=0$ 删相位，$\alpha_i=0$ 并入 $c$；可选的实符号项用步长 $1/2$，$b_i=0$。 |
| 真实相位角色 | $\theta_n=n\alpha$，$H=\overline{\mathbb Z\alpha}$；$\mathcal L=\{h:h\cdot\alpha\in\mathbb Z\}$；$\Gamma=\mathbb Z^m/\mathcal L$；$\chi_{[k]}(\theta)=e^{2\pi i k\cdot\theta}$ | 关系格取已证整数基或可判定成员接口；Smith 有限因子和自由因子均保留。 |
| 归一化 Gram 质量 | $p_k=\prod_i e^{-x_i}I_{|k_i|}(x_i)$；$\bar p_\gamma=\sum_{[k]=\gamma}p_k$；$\sum_\gamma\bar p_\gamma=1$ | 相消只影响目标，完整正类质量保留。有限盒外尾按主稿逐坐标估计。 |
| 实际物理系数 | A 的负指数系数 $v_0=e^{-R^2/2}Dc$，$v_{\pm e_i}=e^{-R^2/2}r_iD(a_i\pm i b_i)/2$；$\bar v_\gamma=\sum_{[k]=\gamma}v_k$ | B2 的正指数原单位系数为 $u_\gamma=e^{R^2/2}\bar v_{-\gamma}$。实标签由共轭成对重构，阶二角色合并为一个实系数。 |
| 实际 source 核和 matched row | $q_{ts}=\exp(w_t^\top w_s-\|w_s\|^2)=e^{-X} k(\theta_s-\theta_t)$，$k(\delta)=\exp(\sum_i x_i\cos(2\pi\delta_i))$。因果位置 $s\le t$ 的 matched row 系数为 $q_{ts}/\sum_{j\le t}q_{tj}$ | 守恒子域中 $k$ 的完整商系数为 $e^X\bar p_\gamma$，Haar 分母在该单位为 $e^X\bar p_0$。一般实际 $G$ 的 B2.3 分支用其实际双变量 $q_{ts}$。 |
| 实际可见能量 | $V^2=\sum_\gamma\|\bar v_\gamma\|^2/\bar p_\gamma$；$H_f=\sum_\gamma\|\bar v_\gamma\|/\bar p_\gamma$；$D_N=\|W_N-W_g\Pi_S\|_{\rm HS}$ | A 计 $N$ 条标签和更新，比较同历史标签数时取 $N=T-1$。B2 末槽物理残差与深度 $L$ 由其自身递推计算。 |
| 有限集输入和上界 | 保留集含物理支撑；$p_-\le\min\bar p_\gamma$，$P_-\le\sum\bar p_\gamma$，$\tau_+\ge1-\sum\bar p_\gamma$，$d\le\min\|(\gamma-\eta)\cdot\alpha\|$；$M=2\lceil2/d\rceil-1$；$D_N\le\min(V,V P_-^{-1/2}e^{-p_-\lfloor N/M\rfloor/(16M)}+H_f(1+d^{-1})\sqrt{\tau_+})$ | 距离用任意原格代表且只比较不同类。给共同 $\kappa,\sigma$ 可用主稿质量阈值。逐阶段有限距证书或固定系统能量搜索也可用。 |
| HS 和平方 HS 阈值 | $V\le\varepsilon$ 时 $N=0$。否则先用 $H_f(1+d^{-1})\sqrt{\tau_+}<\varepsilon/2$，再取 $N=ML$ 使 $V P_-^{-1/2}e^{-p_-L/(16M)}\le\varepsilon/2$。平方阈值 $t>0$ 输入 $\sqrt t$。 | 这给 A 源可见误差的充分标签数。非周期无共同 $\kappa$ 时，需每实例的有效谱输入及关系接口，或按已证有限距条件直接选择保留集。 |

原读出、初值和实际度量已由系统固定。共同率须另外给固定 $m$、振幅范围、物理初能量范围及同一族的算术常数。A-L2.1 的跨频率下界表明，仅共享算术指数而允许常数趋零的族不能用上述逐轨道结果推出共同趋零包络。上表的 Hardy 尾与 B2 的因果深度传播分别从各自的真实递推取证。

## 三套回退

**单频。** 取真实 $x_t=R_{2\pi t\alpha}e_1$、$A_1=0,A_2=R_{4\pi\alpha}$、实际 $G=I_4$、$\alpha=\sqrt2-1$。相邻状态的平方白化半径为 2，$c=0$，$B=[0\ R_{4\pi\alpha}]$，真标签 $x_{t+1}$。于是 $p_k=e^{-2}I_{|k|}(2)$、$\mathcal L=0$、物理支撑仅为 $\pm1$。取 $[-K,K]$ 时最小距离 $\delta_K=\min_{1\le j\le2K}\|j\alpha\|$，完全回到冻结单频的原子、可见能量和 Hardy 尾。窗口可用上表的直接版本，也可代入冻结单频的窗口上界。$R^2=2$，故把 A 的合并系数反号并乘 $e$ 就得到 B0/B1 的真实原单位谐波。

**冻结 A1 两频。** 取 $\alpha=(\sqrt2-1,2-\sqrt3)$，两标量块 $A_{1,i}=2\cos(2\pi\alpha_i)$、$A_{2,i}=-1$，初值 $x_{0,i}=0,x_{1,i}=1$。实际度量为 $G_i=\bigl(\begin{smallmatrix}1&-\cos(2\pi\alpha_i)\\-\cos(2\pi\alpha_i)&1\end{smallmatrix}\bigr)$ 的重排块对角。每块守恒且初始能量为 1，$r_1=r_2=1,c=0,R^2=2$，用相同 $B=[A_1\ A_2]$ 读取实际标签。$p_k=e^{-2}I_{|k_1|}(1)I_{|k_2|}(1)$，$\mathcal L=0$，共同算术常数为 $(7^{-3},3)$。普通盒与任意保留集退回 A1/A-L2.1。质量阈值式的 $A_L$ 成为 $4+(2L+1)(2J_0+3)$，平方 HS 的 $L^{4\sigma+1}\log N/N$ 量级与两频阈值式一致。B2 原单位系数仍由实际 $D=BG^{-1/2}$ 的两对一次模式给出。

**周期角色。** 取真实二维圆块拼接 $x_t=(R_{2\pi t\alpha_1}e_1,R_{2\pi t\alpha_2}e_1)$、$A_1=0,A_2=\operatorname{diag}(R_{4\pi\alpha_1},R_{4\pi\alpha_2})$、实际 $G=I_8$。两白化半径均为 $\sqrt2$，$R^2=4$。若 $(\alpha_1,\alpha_2)=(1/3,1/4)$，精确类为 $\gamma=4k_1+3k_2\bmod12$，质量 $\bar p_\gamma=e^{-4}\sum_{4k_1+3k_2\equiv\gamma}I_{|k_1|}(2)I_{|k_2|}(2)$。全 12 类覆盖真周期，$N<12$ 的上界为 $V$，之后可用 $D_N\le V e^{-p_-\lfloor N/12\rfloor/48}$。带历史标签的归一行仍依赖实际起点及周期余数。

同一真实构造若改为 $(\omega,\omega+1/2)$、$\omega=\sqrt2-1$，则 $\mathcal L=\mathbb Z(-2,2)$，类为 $(i,j)=(k_2\bmod2,k_1+k_2)$。完整质量由两个 Laurent 因子的和及交替差分别得到
$$
\bar p_{i,j}=\tfrac12e^{-4}\left[I_{|j|}(4)+(-1)^i\mathbf1_{j=0}\right].
$$
两真实圈的模式分别位于 $(0,\pm1)$ 和 $(1,\pm1)$。两种扭结质量都应保留，$j=0$ 的两原子分别为 $1$、$-1$。在全角色和 $|j|\le K$ 上，$\delta=\tfrac12\min_{1\le a\le2K}\|2a\omega\|$。可直接用主稿 (2)，或使用 A-L2.2 的双角色整窗。$H$ 的自由部分以及两元扭结都进入 B2 原核的角色表。

