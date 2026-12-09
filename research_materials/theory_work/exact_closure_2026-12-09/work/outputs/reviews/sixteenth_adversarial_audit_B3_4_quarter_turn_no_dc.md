# B3.4 无直流四分之一转 source 子定理对抗审稿

- 作者：Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。
- 对抗审稿：chat_11f4cc12-f664-19c6-df31-417ed645eee3。本人未参与本子定理的推导。
- 原题：B3.4 · `e3d939ad00a496b2f8b7da0af90dd1dab65b2b2b2e2aa8966f617de9ab03456d`。
- 判定：**无直流四周期的原 source 子定理 PASS。** B3.4 父合同还需要 matched row 及其余系统域的物理上下界，机器回执保留父题非通过。
- 工作树基线：`da55a1387b638aecd6501b41c5520513ee90014c`。冻结包 268 项全部匹配。

| 制品或冻结输入 | SHA-256 |
| --- | --- |
| `outputs/theory/B3_source_quarter_turn_no_dc.md` | `d50ac5061492870ce8c3b7768196fa3d8fa675323590b4708e3ae5956516d16c` |
| `outputs/theory/B3.md` | `a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac` |
| `outputs/checks/B3_source_necessity.md` | `76a8e9328c9a3c7ea6c909bee40ac1bcd0f7537347a1a63d0376217f27abce0e` |
| `outputs/theory/B3_source_nonconstant_depth_threshold.md` | `e67385a786359d778e08286f166dfa078181e836a803ea039bc2718c2f61a5a5` |
| `outputs/theory/B_SOURCE_MATCHEDROW.md` | `0ebb6d8f12090aa0ccb5030043d1bd55728cc732e1ea5f1530b8379ede44d44b` |
| `outputs/baseline/PROPAGATION_NORM_ERRATUM.md` | `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957` |
| `outputs/baseline/SMALL_DIVISOR_ERRATUM.md` | `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb` |
| `PACKAGE_MANIFEST.json` | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| `plan/04_QUESTION_REGISTER.json` | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| `tasks/B_DEPTH_ALL_REMAINING.md` | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |

## 真实输出与固定点

以一个复数表示两实维旋转和输出。$x_{t+1}=i x_t=-x_{t-1}$，$y_1=-b$、$y_{t+1}=iy_t$，$x$ 与 $y$ 在四个槽上的实际向量均值为零。复数模恰为原欧氏范数，核与传播矩阵仍是实标量；实际标签头只读严格历史。物理状态白化能量为 $R=2\gamma b^2$，实际源核因果列归一化给 $Q_{ts}=q_{t-s}$（$s\le t$），其中 $q_0=1$、$q_{4j+1}=q_{4j+3}=a$、$q_{4j+2}=a^2$、$q_{4j+4}=1$，$a=e^{-R}\in(0,1)$。这核来自两段相邻真实状态的实际内积，没有把实 Fock 核换成复核。

在 $n=T-1$ 的编号下，令 $H(z)=\sum_{\ell\ge1}q_\ell z^\ell$、$Y(z)=y_1/(1-iz)$。原 source 两头的实际更新是 $v^{(j+1)}=H(Y-v^{(j)})$ 的逐系数式，从零预测起步。固定点预测 $V=HY/(1+H)$，故真实固定点残差为 $Y/(1+H)$，且 $r_T^{(L)}-r_T^*=(-1)^L[z^n]H^LV$。$V(0)=0$，故 $L\ge n$ 时瞬态准确消失，$T=1$ 也成立。这一恒等式在 $a=1/2,b=1$ 的合法固定系统用 Gaussian 整数网格按真实因果更新核对：$0\le n\le24$、$0\le L\le25$，共 650 个精确有限断言通过。全路径结论由下述解析证据给出。

四相位离散 Fourier 系数给 $1+H=\sum_{\lambda^4=1}w_\lambda/(1-\lambda z)$。实对称性及四项正质量得到 $w_1=(1+a)^2/4,\ w_i=w_{-i}=(1-a^2)/4,\ w_{-1}=(1-a)^2/4$。各权重和为一。盘内实部至少 $1/2$，在避开四个极点的单位圆上恰为 $1/2$。四极点的留数质量非零，故倒数各有解析零点而无边界极点。由有理性和有限奇点，倒数解析性扩到某个半径 $>1$。在物理极点 $z=-i$，该倒数零点消掉 $Y$ 的简单极点，因此 $r_T^*$ 指数衰减。预测函数 $V=Y-r^*$ 的唯一单位圆极点在 $-i$，其系数为 $y_1/(1-iz)$ 的系数；其它三个边界点处 $V(\tau)=Y(\tau)\ne0$。

## 固定正层、对数层及非主极点的反查

在 $\tau^4=1$ 附近以 $u=1-z/\tau$，令 $a_\tau=\mathbf1_{\{\tau=-i\}}$。$H=w_{\tau^{-1}}u^{-1}G_\tau(u)$、$V=u^{-a_\tau}A_\tau(u)$，其中 $G_\tau(0)=1$、$A_\tau(0)\ne0$。在固定小邻域，$|G_\tau(u)-1|\le C|u|$。取半径 $c/(L+1)$ 得 $|G_\tau^LA_\tau|\le C$，Cauchy 界给第 $m$ 个 Taylor 系数至多 $C[C_1(L+1)]^m$。第 $m$ 个主部项的二项式系数相对 $m=0$ 的比，写成 $m$ 个因子的乘积，每一个至多 $(L+1)/n$。因此对 $1\le L\le C_0\log n$，余下主部总量是对应首项的 $O((L+1)^2/n)$。去掉全部圆周主部后的函数，在固定半径大于 1 的圆上最多为 $\exp(O((L+1)\log(L+2)))$，乘 Cauchy 的几何衰减后，相对两个主项仍为 $o(1)$，包括固定 $L=1$。

$\tau=1$ 给 $y_1w_1^L\binom{n+L-1}{L-1}/(1-i)$；$\tau=-i$ 给 $y_1i^nw_i^L\binom{n+L}{L}$。$\tau=i,-1$ 的权重至多 $w_i$，极点阶少一阶，且首项与第二主项的二项式系数比恰为 $L/(n+L)$，故两项合计至多是后者的 $O(L/n)$，常数随固定 $a,b$。去掉公共因子 $y_1$，两主项相位分别为 $\pi/4$ 与 $n\pi/2$，最短夹角最大为 $3\pi/4$。若两幅为 $A,B$，其合成模至少为 $\cos(3\pi/8)(A+B)$。此界覆盖全部四个 $n$ 的同余类，包括两主项幅值相接的过渡处。第二主项模至少为 $b(w_i n/L)^L$，在所述固定或对数层数域趋无穷。$L=0$ 的真实残差幅值恒为 $b$，与正深度的发散区分。

## 正鞍点与整数路径

对 $0<s<1$，以 $q_k s^k/H(s)$ 定义正整数 $X_s$，均值 $\mu=sH'/H$、方差 $\nu=s\mu'$ 严格正。$s\downarrow0$ 时 $\mu\to1$；由 $H$ 在 1 的正简单极点，$s\uparrow1$ 时 $\mu\sim d^{-1}$、$\nu d^2\to1$，$d=1-s$。用 $a^2\le q_k\le1$，中心三阶绝对矩 $O(d^{-3})$。$H(s)\le s/(1-s)$ 表明该分布至少含固定质量 $a^2$ 的正整数几何分布，故特征函数模由稿件式 (6) 控制。由 $|1-se^{i\theta}|^2=d^2+2s(1-\cos\theta)$ 得小弧 $|\theta|\le d$ 上的高斯主宰以及其外固定 $r_0<1$ 的模界。

对 $C_0\log n\le L=o(n)$，取 $\mu(s)=n/L$，则 $d\asymp L/n$。令 $\theta=du/\sqrt L$，中心化后的 Taylor 误差在固定 $u$ 上为 $O(|u|^3L^{-3/2})$；$V(se^{i\theta})$ 在主弧一致趋于 $V(1)\ne0$。积分主项因此为 $V(1)\sqrt{2\pi}d/\sqrt L$ 乘 $1+o(1)$。余弧用 $\sup|V|\le3b/d$，相对量至多 $Cr_0^L\sqrt L/d^2\le C r_0^Ln^2$。取 $C_0>4/|\log r_0|$ 即趋零。主系数至少为 $c(\sqrt L/n)(c_1 n/L)^L$，其对数由 $L\log(c_1 n/L)-\log n$ 从下控制而趋无穷。用相同 $C_0$ 覆盖前一固定与对数区间，因此可允许任意正整数次线性路径在两区间之间切换。指数小的真实固定点残差不造成抵消。

对每个固定 $0<c<1$，$s_c$ 由 $\mu(s_c)=1/c$ 唯一确定。这里 $n-L/c=\{cT\}/c-1$ 对足够大 $T$ 有界。固定 $s_c$ 后，$X_{s_c}$ 在 1、2 都有正质量，除角零点外特征函数模严格小于一。沿 $1/\sqrt L$ 的尺度用正方差和解析三阶矩作中心化积分，有界的中心偏差相位趋于 1，得到 $V(s_c)H(s_c)^L s_c^{-n}/\sqrt{2\pi L\nu(s_c)}$ 乘 $1+o(1)$。$V(s_c)\ne0$。准确地说，
$$
H(s_c)^L s_c^{-n}
=e^{T\Lambda(c)}\,s_c\,H(s_c)^{-\{cT\}} .
$$
对固定 $c$，末因子是上下有正界的取整乘子，故结论是双边同阶。不存在需要让常数对变动 $c$ 一致的步骤。

正系数鞍点是 $c\log H(s)-\log s$ 的唯一极小点。用 $a^2s/(1-s)\le H(s)\le s/(1-s)$ 得 $\mathrm h(c)+2c\log a\le\Lambda(c)\le\mathrm h(c)$，其中 $\mathrm h(c)=-(1-c)\log(1-c)-c\log c$，从而靠近零时 $\Lambda$ 为正且趋于零。另一端 $\mu(s)-1=as+O(s^2)$、$H(s)=as+O(s^2)$，故 $c\uparrow1$ 时 $\Lambda(c)\to\log a<0$。$\Lambda'(c)=\log H(s_c)$ 随 $c$ 严格递减，从正转负，给唯一内根 $c_*$. 在该固定等号路径上瞬态是 $T^{-1/2}$ 双边阶，真实固定点指数项不能改变此阶。$c\ge1$ 最终精确到固定点。等号分类只对应稿件固定 $c$ 的指定取整路径，不涉及斜率随 $T$ 逼近临界的窗口。

这些证据给一个真实无直流系统上的源算法下界与线性临界。未将常值轨道的精确最坏终止边界、该旋转的临界斜率和 matched row 的必要深度混用。B3.4 的 matched row 部分及其余冻结旋转、多频、一般实际度量域仍需要各自的结论。
