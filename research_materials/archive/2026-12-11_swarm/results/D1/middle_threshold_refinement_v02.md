# D1 中段阈值改进：实部配对、显式 $O(1/d)$ 与 $d_0=130$

作者：chat_59c71ae3-8c60-a0e3-0a3e-9f2595c81cf1，Codex。日期：2026-12-11。任务：研究看板 #753。v02 由主控据 [v01 对抗回执 §5](middle_threshold_adversarial_review_v01.md#5-首处需修正的范围及反例)补明鞍点量词。[v01 正文](middle_threshold_refinement_v01.md) SHA-256 为 232fd64e1410ea481bae192ddafad24203c22ac61daa714a24ed9ec8aea008a7，已有[逐式回执](middle_threshold_equation_review_v01.md)及[对抗回执](middle_threshold_adversarial_review_v01.md)。本版待核验这两处量词修订。

## 1. 主张、状态、冻结输入

**新稿主张。** 保持真实系统 $x_{t+1}=x_{t-1}$、$(x_0,x_1)=(1,-1)$、$G=(\log2)I_2/4$、$y_t=x_{t+1}$，使用每前缀零预测、单位增益、严格过去标签的 source。令

$$
n=T-1,\qquad t_{n,L}=2^L(-1)^nr_T^{(L)},\qquad d=L+1,\qquad j=n-d.
$$

对全部整数 $d\ge130$ 和整数 $d/2<j\le48d^2$，$t_{d+j,L}$ 在奇数 $j$ 时严格为正、偶数 $j$ 时严格为负。使用下述冻结近端及二次尾命题，可推出全部整数 $L\ge129,T\ge1$ 的真实残差非零；再合并原 $3\le L\le128$ 的证书，得到固定系统的全部整数 $L\ge3,T\ge1$ 非零候选定理。

**证明状态：完整作者推导，PROVABLE AS STATED，待非作者同版复核。** 本文不作独立审阅签核，不据此自行更新父题闭合状态。没有降低 $j$ 上端、排除某个 $r$ 子域或改变实际协议。

共享根为 `E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11/`。下表路径相对 `results/D1/`，均已实际读取和计算 SHA-256。

| 输入 | 实际 SHA-256 | 用途 |
|---|---|---|
| [director_uniform_middle_v01.md](director_uniform_middle_v01.md) | `c6bbebcd700b9697db9428e0111dc455468c09e4e39695140d47f1c941a179d6` | 真实系数式 (1)、积分归一化式 (4) 与完整圆周框架 |
| [uniform_middle_independent_review_v01.md](uniform_middle_independent_review_v01.md) | `feec8d88f912644683241115015d762af66fdcf79c0a0696b4407c7482d60a72` | 旧版接受范围及接口；不是新稿的审阅 |
| [director_near_terminal_v01.md](director_near_terminal_v01.md) | `f792f25e1ece477f30bba156ab5ccda3303f2e7dad1e7ddf7c105f07c7bab0aa` | 真实系数式和下端 |
| [near_terminal_independent_review_v01.md](near_terminal_independent_review_v01.md) | `fa59a13b2497acfade47c740a87824221f267de3d18ef6cc6872f1e6c738f448` | 已审下端范围 |
| [director_quadratic_tail_v01.md](director_quadratic_tail_v01.md) | `a98b5f41e11f8052fe4ea7945f1771b5c1ad077e0a865b0bebab32fa6db21e8f` | 两种奇偶的二次尾 |
| [quadratic_tail_independent_review_v01.md](quadratic_tail_independent_review_v01.md) | `85558e92d28e9253dca00a43de0686fc0f1816b4ad91217d9282ccd6126a8bb7` | 已审尾区范围 |
| [director_range_review_v01.md](director_range_review_v01.md) | `f9637a391bf3b383445cdeec3d6cf20f950b3c0217a3e69d2ab37b0698124269` | 最后合并 $3\le L\le128$ 证书 |

证明依赖为：真实系数式和归一化 → 方差与复导数界 → $t,-t$ 实部配对 → 主弧相对误差 → 两类远弧和 Gaussian 尾 → $d=130$ 的精确阈值 → 中段有号。近端、二次尾、有限深度证书只在最后拼接。

## 2. 保留真实系数式与积分归一化

令

$$
a(z)=\frac{1-z}{1+z/2},\qquad Q(z)=\frac{1+2z}{1-z^2}.
$$

从真实去符号生成函数

$$
S_L(z)=\frac{1+z}{1-z/2}(1-K(z)^d),\qquad
K(z)=\frac{z/2-z^2}{1-z^2}
$$

提取 $z^{d+j}$，先提出 $2^{-d}z^d$ 再置 $z=-x$，得到完全不变的恒等式

$$
t_{d+j,L}=\frac3{2^{j+1}}-\frac12(-1)^j C_j,\qquad
C_j=[z^j]a(z)Q(z)^d. \tag{1}
$$

其中 $2^L2^{-d}=1/2$；$j$ 为整数。取唯一 $r\in(0,1)$ 使

$$
m(r)=\frac{2r}{1+2r}+\frac{2r^2}{1-r^2}=j/d.
$$

因为 $m'(r)>0$、$m(1/5)=31/84<1/2$，故 $r>1/5$。写 $\delta=1-r$，由 $j/d\le48d$ 仍得

$$
\frac1{50d}\le\delta<\frac45. \tag{2}
$$

Cauchy 归一化保留为

$$
C_j=\frac{a(r)Q(r)^d\delta}{2\pi r^j}I,\qquad
I=\frac1\delta\int_{-\pi}^{\pi}
\frac{a(re^{i\phi})}{a(r)}
\left(\frac{Q(re^{i\phi})}{Q(r)}\right)^d e^{-ij\phi}d\phi. \tag{3}
$$

设 $t=\phi/\delta$，并记

$$
p=\frac{2r}{1+2r},\quad b=\delta^2p(1-p),\quad
g=\frac{4r^2}{(1+r)^2},\quad V=b+g=\sigma^2,
$$

$$
I_{\rm G}=\int_{\mathbb R}e^{-dVt^2/2}dt=\sqrt{\frac{2\pi}{dV}}.
$$

对称性使 $I$ 为实数。对每个整数 $d\ge130$、$d/2<j\le48d^2$，取满足 $m(r)=j/d$ 的唯一 $r\in(1/5,1)$，其 $\delta=1-r$ 满足式 (2)。下文对这些相配的 $(d,j,r)$ 证明显式相对误差

$$
\boxed{\left|\frac{I}{I_{\rm G}}-1\right|
<\frac{28753}{256d}<\frac{113}{d},\qquad d\ge130.} \tag{4}
$$

这是同一实际归一化下的相对 $O(1/d)$ 界。

## 3. 以真实方差为尺度的基本界

原方差上界 $V\le5/4$ 继续成立。这里加强下界为

$$
V\ge\frac29. \tag{5}
$$

给出一个有限代数证书：令 $h=r-1/5\ge0$，则

$$
9(1+2r)^2(1+r)^2(V-2/9)
=\frac{1548}{3125}+\frac{3072}{125}h
+\frac{2362}{25}h^2+200h^3+154h^4+18h^5>0.
$$

所有分母正，故该式证明的是整个区间的下界，不是点值验证。

在 $|t|\le1$，令 $z=re^{i\delta t}$，有 $|\delta t|<4/5$ 和 $\cos(\delta t)>2/3$。定义

$$
A(t)=\frac{a(re^{i\delta t})}{a(r)},\qquad
f(t)=\log\bigl(Q(re^{i\delta t})/Q(r)\bigr)-i\delta m(r)t,
$$

对数以 $t=0$ 的值 $0$ 连续选取。$1+2z$ 和 $1-z^2$ 实部均正，故这一选择及以下四阶导数合法。全圆周不需要同一个对数。

均值匹配给 $f(0)=f'(0)=0$、$f''(0)=-V$。共轭对称性给

$$
A(-t)=\overline{A(t)},\qquad f(-t)=\overline{f(t)}. \tag{6}
$$

因此 $\Re A,\Re f$ 为偶函数，$\Im A,\Im f$ 为奇函数。

### 3.1 振幅复导数

直接微分得

$$
A'(t)=-\frac{3iz(1+r/2)}{2(1+z/2)^2},\qquad
A''(t)=\frac{3\delta z(1+r/2)(1-z/2)}{2(1+z/2)^3}.
$$

由于 $|1+z/2|\ge1+r/3$，

$$
|A'(t)|\le M_1:=\frac{3r(1+r/2)}{2(1+r/3)^2}
\le\frac43\sqrt g\le\frac43\sqrt V. \tag{7}
$$

中间比较可由

$$
\frac43(1+r/3)^2-\frac34(1+r/2)(1+r)
=\frac7{12}-\frac{17}{72}r-\frac{49}{216}r^2
\ge\frac{13}{108}>0
$$

确认。二阶导数满足

$$
|A''(t)|\le M_2:=\frac{3\delta r(1+r/2)^2}{2(1+r/3)^3}
\le\frac94g\le\frac94V. \tag{8}
$$

所需代数不等式是 $6r(1+r/3)^3-(1-r)(1+r)^2(1+r/2)^2\ge0$。在 $r=1/5+h$ 处，其升幂系数依次为

$$
\frac{1756}{28125},\quad\frac{7649}{1125},\quad\frac{628}{75},
\quad\frac{181}{36},\quad\frac{31}{18},\quad\frac14,
$$

均严格为正。由 $A(0)=1$、$A'(0)$ 纯虚，得到

$$
|\Re A(t)-1|\le\frac{M_2}2t^2,\qquad
|\Im A(t)|\le M_1|t|. \tag{9}
$$

### 3.2 对数三、四阶导数

令 $u=2re^{i\delta t}$、$v=r^2e^{2i\delta t}$。Bernoulli 对数的三、四阶导数分别为

$$
(i\delta)^3\frac{u(1-u)}{(1+u)^3},\qquad
(i\delta)^4\frac{u(1-4u+u^2)}{(1+u)^4}.
$$

写 $H=2r\in(2/5,2)$，则 $|1+u|\ge1+2H/3$、$(1+H)/(1+2H/3)\le9/7$。结合 $\delta<4/5$，三阶模不超过

$$
b\delta\left(\frac{1+H}{1+2H/3}\right)^3
\le\frac45\left(\frac97\right)^3b<2b.
$$

四阶模利用 $1+4H+H^2\le2(1+H)^2$，不超过

$$
2b\delta^2\left(\frac{1+H}{1+2H/3}\right)^4
\le\frac{32}{25}\left(\frac97\right)^4b<4b.
$$

几何对数 $-\log(1-v)$ 的三、四阶导数模分别至多

$$
\frac{8r^2(1+r^2)}{(1+r)^3}\le2g,
\qquad
\frac{16r^2(1+4r^2+r^4)}{(1+r)^4}\le6g.
$$

后一比较使用

$$
3(1+r)^2-2(1+4r^2+r^4)
=(1-r)(2r^3+2r^2+7r+1)\ge0.
$$

于是可取

$$
|f'''(t)|\le M_3:=2V,\qquad |f''''(t)|\le M_4:=6V. \tag{10}
$$

由对数奇偶性，$\Re f'''(0)=0$。Taylor 积分余项因此给出不同阶数的两个界：

$$
|\Im f(t)|\le\frac{M_3}{6}|t|^3,\qquad
|\Re f(t)+Vt^2/2|\le\frac{M_4}{24}|t|^4. \tag{11}
$$

### 3.3 主弧实部衰减

Bernoulli 因子的模平方为 $1-4p(1-p)\sin^2(\delta t/2)$。当 $|t|\le1$ 时，$\sin x/x\ge1-x^2/6$ 使其对数模至多 $-bt^2/4$。几何因子的模为

$$
\left(1+g\frac{\sin^2(\delta t)}{\delta^2}\right)^{-1/2}.
$$

因为 $\sin x/x\ge67/75$ 于 $|x|\le4/5$，其平方大于 $3/4$。再用 $0\le gt^2\le1$ 以及

$$
\log(1+3x/4)\ge x\log(7/4)>x/2\qquad(0\le x\le1),
$$

得到几何对数模至多 $-gt^2/4$。后一严格常数由 $e<3<(7/4)^2$ 即可核对。合并两因子，

$$
\Re f(t)\le-Vt^2/4,\qquad |t|\le1. \tag{12}
$$

## 4. $t$ 与 $-t$ 配对：主弧相对误差小于 $43/d$

记 $u(t)=\Re f(t)$、$w(t)=\Im f(t)$。由式 (6)，主弧积分等于

$$
2\int_0^1 e^{du(t)}
\bigl(\Re A(t)\cos(dw(t))-\Im A(t)\sin(dw(t))\bigr)dt.
$$

这一步保留了奇阶项的抵消。将其与主弧 Gaussian 比较，使用

$$
\begin{aligned}
&e^{du}\Re A\cos(dw)-e^{-dVt^2/2}\\
&=(\Re A-1)e^{du}\cos(dw)
+(e^{du}-e^{-dVt^2/2})\cos(dw)
+e^{-dVt^2/2}(\cos(dw)-1),
\end{aligned}
$$

再单独控制 $-e^{du}\Im A\sin(dw)$。由式 (9)、(11)、(12)、$|\sin x|\le|x|$ 和 $|1-\cos x|\le x^2/2$，配对后绝对差可界为

$$
\left(\frac{M_2}2t^2+\frac{dM_4}{24}t^4
+\frac{dM_1M_3}{6}t^4\right)e^{-dVt^2/4}
+\frac{d^2M_3^2}{72}t^6e^{-dVt^2/2}. \tag{13}
$$

其中实指数差用线段积分，线段两端均有 $-dVt^2/4$ 上界。主弧积分扩至全实轴只增加非负上界。所需 Gaussian 矩除以 $I_{\rm G}$ 后恰为

$$
\frac{\int_{\mathbb R}t^2e^{-dVt^2/4}dt}{I_{\rm G}}
=\frac{2\sqrt2}{dV},\qquad
\frac{\int_{\mathbb R}t^4e^{-dVt^2/4}dt}{I_{\rm G}}
=\frac{12\sqrt2}{d^2V^2},
$$

$$
\frac{\int_{\mathbb R}t^6e^{-dVt^2/2}dt}{I_{\rm G}}
=\frac{15}{d^3V^3}.
$$

依次代入 $M_2\le9V/4$、$M_4\le6V$、$M_1\le4\sqrt V/3$、$M_3\le2V$ 及 $V\ge2/9$，式 (13) 四项的相对积分上界分别为

$$
\frac{9\sqrt2}{4d},\qquad
\frac{27\sqrt2}{2d},\qquad
\frac{16}{d},\qquad
\frac{15}{4d}.
$$

故主弧相对误差不超过

$$
\frac{63\sqrt2+79}{4d}<\frac{43}{d}. \tag{14}
$$

这将旧版绝对 $655/d$、相对 $O(d^{-1/2})$ 的损失改为相对 $O(d^{-1})$。没有将三阶相位取绝对值后作为线性误差保留。

## 5. 完整圆周的三个尾项

### 5.1 正半圆远弧

在 $0\le\phi\le\pi/2$，Bernoulli 因子的模随 $\phi$ 非增，几何因子的模也随 $\sin^2\phi$ 增加而非增。因此在 $1\le|t|\le\pi/(2\delta)$，式 (12) 在 $t=1$ 的值给

$$
|Q(re^{i\phi})/Q(r)|\le e^{-V/4}.
$$

保留四个因子来保证可积，而从其余 $d-4$ 个因子提出这个边界模。沿用正半圆上可直接核对的

$$
|A(t)|\le1+(9/4)|t|,\quad
|Q(re^{i\phi})/Q(r)|\le(1+t^2/36)^{-1/2},
$$

远弧绝对积分不超过

$$
e^{-(d-4)V/4}
\int_{\mathbb R}(1+(9/4)|t|)(1+t^2/36)^{-2}dt
<93e^{-(d-4)/18}.
$$

积分为 $3\pi+81<93$。由 $I_{\rm G}>2/\sqrt d$，正远弧的相对上界为

$$
P(d):=\frac{93}{2}\sqrt d\,e^{-(d-4)/18}. \tag{15}
$$

### 5.2 负半圆及副峰

在 $\pi/2\le|\phi|\le\pi$，$p\in[2/7,2/3]$ 给 Bernoulli 因子模平方不超过 $29/49<16/25$。几何因子模至多 $1$，所以整个比值模至多 $4/5$。用 $|a(re^{i\phi})|\le4$、$a(r)\ge2\delta/3$、两段总弧长 $\pi$ 及式 (2)，此段绝对积分至多

$$
6\pi\delta^{-2}(4/5)^d\le60000d^2e^{-d/5}.
$$

因此相对上界为

$$
N(d):=30000d^{5/2}e^{-d/5}. \tag{16}
$$

这一段包含 $\phi=\pm\pi$ 的副峰；不对负半圆作单峰假设。

### 5.3 Gaussian 的截断尾

对 $|t|\ge1$，

$$
e^{-dVt^2/2}\le e^{-dV/4}e^{-dVt^2/4}.
$$

故 Gaussian 尾相对 $I_{\rm G}$ 至多

$$
G(d):=\sqrt2e^{-d/18}. \tag{17}
$$

主弧、正远弧、负半圆覆盖整个实际积分；$G(d)$ 补回比较用的全实轴 Gaussian。因此

$$
\left|\frac{I}{I_{\rm G}}-1\right|
<\frac{43}{d}+P(d)+N(d)+G(d). \tag{18}
$$

## 6. $d=130$ 的有理数阈值与全域 $O(1/d)$ 常数

只需种子 $d_0=130$ 的少量精确算术。由 $e>\sum_{k=0}^5 1/k!=163/60>19/7$、$\sqrt{130}<23/2$，以及下表的有理数比较，得到

| 项 | 精确充分不等式 | 种子结论 |
|---|---|---|
| 正远弧 | $(19/7)^7>2139/2$ | $P(130)<1/2$ |
| 负半圆 | $(19/7)^{26}>32\cdot30000\cdot130^2\cdot(23/2)$ | $N(130)<1/32$ |
| Gaussian 尾 | $(3/2)(7/19)^7<1/512$ | $G(130)<1/512$ |

这里 $(130-4)/18=7$、$130/5=26$、$130/18>7$。第二行的精确比值为

$$
\frac{(19/7)^{26}}{32\cdot30000\cdot130^2\cdot(23/2)}
=\frac{1768453418076865701195582595329481}
{1751478531476967407330767824000000}>1,
$$

可直接做整数交叉相乘核对。另两行也只含整数幂。

为了给出完整相对 $O(1/d)$，不只证明种子处正性，注意 $dP(d),dN(d),dG(d)$ 在 $d\ge130$ 均递减。其对数导数分别是

$$
\frac3{2d}-\frac1{18},\qquad
\frac7{2d}-\frac15,\qquad
\frac1d-\frac1{18},
$$

均严格为负。因此全部 $d\ge130$ 有

$$
P(d)<\frac{65}{d},\qquad
N(d)<\frac{65}{16d},\qquad
G(d)<\frac{65}{256d}.
$$

将其代回式 (18)，得到式 (4) 的显式常数

$$
43+65+\frac{65}{16}+\frac{65}{256}=\frac{28753}{256}<113.
$$

而

$$
\frac{28753}{256\cdot130}=\frac{28753}{33280}
<\frac78,\qquad \frac78-\frac{28753}{33280}=\frac{367}{33280}>0.
$$

于是对于整个 $d\ge130$，

$$
I>\frac18I_{\rm G}>\frac1{4\sqrt d}. \tag{19}
$$

所有尾项和主弧使用的是同一 $V,r,\delta$。没有在不同 $j$ 之间选择不同常数或仅沿子序列取阈值。

## 7. $C_j>3$ 与真实整数符号

从式 (3)、(19)，用 $a(r)\ge2\delta/3$、$Q(r)>7/5$、$r^{-j}\ge1$、$\delta\ge1/(50d)$，可得

$$
C_j>\frac{(7/5)^d}{30000\pi d^{5/2}}. \tag{20}
$$

该右侧在全部整数 $d\ge130$ 递增：相邻比的平方为

$$
\frac{49}{25}\left(\frac d{d+1}\right)^5
\ge\frac{49}{25}\left(\frac{130}{131}\right)^5>1.
$$

种子处由 $(7/5)^{10}>28$、$28^{13}>10^{18}$，以及

$$
10^{18}>3\cdot30000\cdot4\cdot130^2\cdot\frac{23}{2}
$$

配合 $\pi<4$、$\sqrt{130}<23/2$，即知右侧严格大于 $3$。于是整个声明域 $C_j>3$。代回真实式 (1)，奇数 $j$ 时两项均正；偶数 $j$ 时 $C_j>3\ge3/2^j$，故严格为负。$(-1)^n2^{-L}$ 非零，乘回后真实残差非零。∎

## 8. 与两端和有限证书的精确拼接

采用绑定版本的已审近端：全部整数 $L\ge0$、$0\le n\le d+\lfloor(d+1)/2\rfloor$ 非零。采用已审二次尾：全部整数 $L\ge13$、$n\ge48L^2$ 非零。

对整数 $L\ge129$，有 $d=L+1\ge130$。未被两端闭区间覆盖的任一整数 $n$ 必满足

$$
n\ge d+\lfloor(d+1)/2\rfloor+1,\qquad
n\le48(d-1)^2-1.
$$

因此 $j=n-d>d/2$ 且 $j<48d^2$，由本文中段定理覆盖。所有端点各由近端或尾区包含，$n=0$ 对应的 $T=1$ 也已包含。得到全部整数 $L\ge129,T\ge1$ 非零。

再采用固定版本的 $3\le L\le128$ 全前缀证书，则精确推论为

$$
\boxed{\forall L\in\mathbb Z,\ L\ge3,\quad
\forall T\in\mathbb Z,\ T\ge1:\quad r_T^{(L)}\ne0}
$$

于第 1 节所固定的实际 source。旧版剩余集合的深度下界为 $L=129$；本文的深度起点恰为 $L=129$，故若新稿通过独立复核，该零点分类中的有限剩余集合不再需要逐点扫描。这里的拼接推论仍待本文的非作者验收，也不自行处理其他系统、其他 $q$ 或原父题中的额外物理结论。

## 9. 本次验证和交接

新阈值是 $d_0=130$，无尚未达到的阈值不等式。显式相对误差常数为 $28753/256<113$，严格正性余量为 $367/33280$（相对误差距 $7/8$）。证明覆盖全部整数 $d\ge130$、$d/2<j\le48d^2$ 与其唯一相配的鞍点 $r$，在式 (2) 的 $1/(50d)\le1-r<4/5$ 域上使用统一常数。

实际只做必要的独立精确算术：用标准库 `Fraction` 验证两份正系数多项式证书、种子处三个指数下界、全误差预算、系数增长的一个种子和相邻比。没有参数扫描或旧实验重跑；上述证书及有理数不等式已全部写在正文，可脱离执行日志复核。原稿、已审回执、冻结依赖、提交与配置均未改动。

交接给非作者的重点为式 (9)–(14) 中实部配对后各误差项是否全部保留，式 (15) 的 $d-4$ 因子分离与负副峰的完整覆盖，以及第 6 节三个种子比较和第 8 节整数端点。本文不含作者对自身稿件的独立接受签核。
