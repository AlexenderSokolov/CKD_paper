# A-L2.3 冻结共同 σ=3 族的全整数匹配阶

作者 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。本稿为 A-L2.3 同域族下包络的补证，待两位非作者复核。原题 SHA-256 为 545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5。

| 依赖 | SHA-256 |
| --- | --- |
| [A 卡 §10](../../tasks/A_L1_L2_ALL_REMAINING.md) | a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72 |
| [A1 冻结两频对象](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) | f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a |
| [真实全谱 Hardy 尾](A_L2_two_frequency_target_tail_remainders.md) | ffa9cc65a1b60aead0f7c668b1510354ae3b6a0dddf7bbc11bd14f6952051301 |
| [同组峰值及可行截线](A_L2_sigma_gt_two_arithmetic_failover.md) | 176ccfb22e4c24362ab18a51451b52afab13ff87d707eda8a3ffa341f1cf40ff |
| [全谱公式子审](../reviews/twelfth_equation_audit_A_L2_3_full_spectrum.json) | 9f13217e00e1046d5e0cb7fecda34914fa41abeb66ecb0c5de99ffc1741b2279 |

使用已独立复核的全谱稿式 (1)–(4)，以及固定族峰值稿 §§2–4 中的物理实现与有限禁带计数。

## 命题

固定既已注册的参数组
$$
\mathcal P_*=(d,g_-,g_+,r_-,r_+,c_+,L,\kappa,\sigma)
=(2,1/8,2,1/2,2,1,10,7^{-3},3).
$$
保持真实两频守恒 AR(2)、相邻状态、实际 $G$、指数 Fock 核、物理 $W_g=BG^{-1/2}\pi_1$、原单轨单遍零初值单位增益。令 $N$ 为实际更新次数，$D_N$ 为可见 HS 误差、$V=D_0$，只在 $V>0$ 的真实成员上取归一化族上确界 $\mathcal R_{\mathcal P_*}(N)$。存在 $c,C>0$ 和整数 $N_0$，只依赖固定参数组，使得
$$
 c\frac{M_N^6}{N}\le\mathcal R_{\mathcal P_*}(N)
  \le C\frac{M_N^6}{N}
 \quad\text{对每个整数 }N\ge N_0,\qquad
 M_N=\frac{\log N}{\log\log N}.
\tag{1}
$$
上界是已审全谱界。下侧对每个指定 $N$ 取原族的一条真实轨道，利用族内已允许的白化半径范围调节谱质量。参数组、共同 $\kappa$、$\sigma$ 始终固定。固定一条真轨道的所有整数结论，以及任意其它参数组的显式对数幂，各有独立量词。

## 在指定阶乘尺度附近选择共振分母

令 $B_q=q^6(q-1)!\,q!$，$q_0$ 为满足 $B_{q_0}\le N$ 的最大正整数。对于大 $N$，有
$$
 B_{q_0}\le N<B_{q_0+1},\qquad
 \log N=2q_0\log q_0+O(q_0),\qquad q_0\sim M_N/2 .
\tag{2}
$$
第一式是纯整数比较，第二式由 Stirling 界或 $\sum_{k\le q}\log k=q\log q+O(q)$，及 $\log (B_{q_0+1}/B_{q_0})=O(\log q_0)$ 得到。

从无限连分数 $[0;3,3,3,\ldots]$ 取到第一个分母 $m\ge q_0^{1/3}$ 的前缀，记其前一分母为 $m_-<m$。分母递推给 $q_0^{1/3}\le m<4q_0^{1/3}$。在该前缀后选
$$
 a_*=\left\lfloor \frac{q_0-m_-}{m}\right\rfloor,\qquad
 q=a_* m+m_- .
$$
对大 $q_0$，$a_*\ge3$，且 $q_0-m<q\le q_0$。再附部分商 $q^2$，随后各部分商取 3，得到固定于此次 $N$ 的无理数 $\xi_N\in(3/10,1/3)$，$q$ 恰为其收敛分母。

对该连分数每个分母 $s\ge3$，下一分母 $s'$ 满足 $s'+s\le2s^3$。常规部分商 3 时，$s'+s\le5s\le2s^3$。在选择 $q$ 的一步有 $q+m\le q_0+m\le m^3+m\le2m^3$。在 $q^2$ 的一步有 $q'+q=q^3+m+q\le2q^3$。连续收敛分数的不等式 $1/(s'+s)<\|s\xi_N\|<1/s'$ 和第二类最佳逼近性质，因而给所有整数 $u\ge3$ 的 $\|u\xi_N\|>\tfrac12 u^{-3}$。后者也可按[峰值稿 §2](A_L2_sigma_gt_two_arithmetic_failover.md)用相邻收敛向量的整数基和误差交替符号得到。$u=1,2$ 用 $\xi_N\in(3/10,1/3)$ 单独判断。特别
$$
 \tfrac12 q^{-3}<\|q\xi_N\|<q^{-3}.
\tag{3}
$$

令 $\beta=1-\xi_N\in(2/3,7/10)$。从 $\alpha=(x,\beta-x)$、$x\in[3/10,5/12]$ 选一个满足全格共同下界 $2\kappa$ 的点。沿对角方向 $(u,u)$ 由上段已满足。非对角的每个 $h$ 在 $x\in[0,1]$ 上的严格坏带长 $4\kappa\|h\|_\infty^{-3}$。按正负配对、每壳至多 $4H$ 个代表计数，并集长度至多 $16\kappa\sum_{H\ge1}H^{-2}<32/343<7/60$，严格小于截线长度。故存在合法点，且 $\alpha_i\in[1/4,5/12]$。有限高度 $J$ 处，可用 $16\kappa/J$ 控制尾带总长度。有限区间外包与二分保留正测度子段，给出有效输入下的合法点选择规则。这个步骤不松动任何一个 $N$ 的算术常数。

## 在同一族内匹配径向时间窗

写 $c_i=\cos(2\pi\alpha_i)$，$A_1=\mathrm{diag}(2c_1,2c_2)$、$A_2=-I_2$，$x_0=0$、$x_1=(r,r)^\top$。在按坐标重排的实际相邻状态空间上取 $G_i=\begin{psmallmatrix}1&-c_i\\-c_i&1\end{psmallmatrix}$，$G=\mathrm{diag}(G_1,G_2)$。直接乘得每个真实伴随块 $C_i^\top G_i C_i=G_i$。$\theta_i=2\pi\alpha_i\in[\pi/2,5\pi/6]$，故 $G_i$ 特征值在 $[1/8,2]$，$\|BG^{-1/2}\|_{\rm HS}^2\le8\|B\|_{\rm HS}^2\le64<10^2$。两条实际白化半径恰为 $r$，无静态分量。以下用 $r=\sqrt{2s}$、$s\in[1/2,3/2]$，严格处在固定半径许可范围。

取真实物理角色 $e_*=-e_1$、$k=(q-1,q)$。由 (3)，$d=|\zeta_k-\zeta_{e_*}|\asymp q^{-3}$。保持 $\alpha$ 固定而只选 $s$ 时，这个弦距不变。核质量为 $p_k(s)=e^{-4s}I_{q-1}(2s)I_q(2s)$。Bessel 正级数的首项和阶乘上界给，在所述闭 $s$ 区间上一致地
$$
 c_0\frac{s^{2q-1}}{(q-1)!\,q!}\le p_k(s)\le
 C_0\frac{s^{2q-1}}{(q-1)!\,q!}.
\tag{4}
$$
另一方面 $q_0-q=O(q_0^{1/3})$，相邻 $B_j$ 的比不超过 $Cj^2$。由 (2) 得
$$
0\le\log(N/B_q)\le C(1+q_0-q)\log(q_0+1)=o(q).
$$
故 $Np_k(1/2)/q^6\to0$ 且 $Np_k(3/2)/q^6\to\infty$。由连续性可选许可的实际 $s=s_N$ 使
$$
 1/2\le Np_k(s_N)/q^6\le2.
\tag{5}
$$
即使有效选数也只需严格区间：对大 $q$，$e^{-4s}s^{2q-1}$ 严格递增，各附加正级数因子非减，故可二分或枚举有理点并认证落在开目标区间。每一个候选尾部用 Bessel 正级数的阶乘余量给出。取得 (5) 后本次系统的参数固定，标签照实际 $Bz_t$ 产生。

## 同一个近原子携带真实物理分子

沿用全谱稿的有限背景 $b_k=\sum_{l\in[-6q,6q]^2,\ l\ne k}p_l/(1-\zeta_k\bar\zeta_l)$。共同算术界与 (3) 给
$$
 b_k=\frac{p_{e_*}}{1-\zeta_k\bar\zeta_{e_*}}+O(1).
\tag{6}
$$
具体地，先取 $J=\lfloor\log q\rfloor$，$|l|_\infty\le J$ 且 $l\ne e_*$ 的弦距由 $\zeta_{e_*}$ 处的下界 $c(1+|l|_\infty)^{-3}$ 扣掉 $d$ 得到同阶界，所需三阶加权质量和有限且统一。余下盒内各项逆弦距至多 $Cq^3$，乘 $J$ 外的阶乘尾后趋零。$p_{e_*}$ 在许可 $s$ 区间有共同正下界；$\Re b_k$ 由圆周上的各原子实部 $1/2$ 给共同正下界。因此 $|b_k|\asymp d^{-1}$。

由全谱稿式 (4) 的真零点盘估计，对实际外盘零点 $z_k$，
$$
  \delta_k=|z_k|^2-1\asymp p_k d^2,\qquad
  |z_k-\zeta_k|\le C p_k d .
\tag{7}
$$
第二式用盘中心位移 $p_k/|b_k|$、盘半径 $O(p_k^2 q^6)$ 及阶乘衰减。式 (3)、(5)、(7) 得 $0<c_1\le N\delta_k\le C_1$，常数不随 $N$ 变化。

实际标签为每坐标的 $r\sin((n+2)\theta_i)/\sin\theta_i$，Fock 归一化乘 $e^{-2s}$。真实物理角色系数模为 $e^{-2s}r/(2\sin\theta_i)$，故 $\|v_{e_*}\|/V$ 有共同正下界。$z_k$ 到此物理极点的弦距为 $\asymp d$；其与其它物理角色保持共同正距离，因为物理差角色固定且满足同一小除数界。于是从
$$
B_{\rm phys}(z_k)=v_{e_*}/(1-z_k\bar\zeta_{e_*})
       +\sum_{l\in E,\ l\ne e_*}v_l/(1-z_k\bar\zeta_l)
$$
得 $\|B_{\rm phys}(z_k)\|/V\ge c_2/d$ 对全大 $q$ 一致成立。其它项的总模至多 $CV$，所以不能抵消第一项。没有更换目标或挑任意 Hilbert 向量。

最后，已双审的真实全谱等价在固定 $\mathcal P_*$ 内一致。其非负谱和中保留该完整谱零点便得
$$
\frac{D_N^2}{V^2}\ge c_3\delta_k(1+\delta_k)^{-N}d^{-2}
       \ge c_4 q^6/N.
$$
中间的指数因子至少 $e^{-C_1}$。因 $q\sim M_N/2$，得 (1)。

## 两类时间量词

同一条固定物理轨道上的无界峰值序列由[固定族峰值稿](A_L2_sigma_gt_two_arithmetic_failover.md)提供。本文为每个充分大的指定整数找原冻结族内部的真实成员，固定的是整套许可边界。通过改变成员的许可半径和频率填补阶乘质量之间的时间窗。由 (1)，原 $\mathcal P_*$ 的归一化族峰值和低侧全整数包络同阶。本文不从族上确界推出 A1 原根式轨道的显式点态对数幂。
