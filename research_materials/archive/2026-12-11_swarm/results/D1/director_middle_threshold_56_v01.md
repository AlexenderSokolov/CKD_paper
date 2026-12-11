# D1 反相二周期的中段解析阈值 \(d\ge56\)

固定真实系统 $x_{t+1}=x_{t-1}$、$(x_0,x_1)=(1,-1)$、$G=(\log2)I_2/4$、$y_t=x_{t+1}$，采用单位增益、每前缀零预测和严格过去 $T-1$ 个标签的 source。沿用[已审 v02](middle_threshold_refinement_v02.md)的 $n=T-1$、$d=L+1$、$j=n-d$ 及 $t_{n,L}=2^L(-1)^n r_T^{(L)}$。

**命题。** 对全部整数 $d\ge56$、$d/2<j\le48d^2$，$t_{d+j,L}$ 的符号在奇数 $j$ 时严格为正，在偶数 $j$ 时严格为负。与原已审近端、二次尾拼接，得到全部整数 $L\ge55,T\ge1$ 的真实末槽残差非零。合并既有有限前缀证书时，只需采用其中 $3\le L\le54$ 的部分，即可覆盖全部 $L\ge3$。

本稿保持原积分及鞍点配对。新估计把正半圆远弧直接用有理幂积分，负半圆保留几何因子以控制副峰，并将主弧的实部高斯衰减从 $Vt^2/4$ 提至 $Vt^2/3$。

## 1. 固定系数和鞍点

由真实递推已经得到的系数恒等式，
$$
 t_{d+j,L}=\frac3{2^{j+1}}-\frac12(-1)^j C_j,\qquad
 C_j=[z^j]a(z)Q(z)^d,\qquad
 a(z)=\frac{1-z}{1+z/2},\quad Q(z)=\frac{1+2z}{1-z^2}.
$$
定义
$$
 m(r)=\frac{2r}{1+2r}+\frac{2r^2}{1-r^2},
 \qquad m(r)=j/d,\qquad \delta=1-r,\qquad t=\phi/\delta .
$$
由于 $m$ 严格递增、$m(1/5)=31/84<1/2$，相配鞍点唯一且 $1/5<r<1$。从 $2r^2/(1+r)\ge1-2\delta$ 得 $m(r)\ge\delta^{-1}-2$，故
$$
 (50d)^{-1}\le\delta<4/5.
$$
定义原尺度下的振幅和两因子方差
$$
 A(t)=a(re^{i\delta t})/a(r),\qquad
 p=\frac{2r}{1+2r},\quad b=\delta^2p(1-p),\quad
 g=\frac{4r^2}{(1+r)^2},\quad V=b+g.
$$
在 $|t|\le1$，取与零点连续相连的
$$
 f(t)=\log\bigl(Q(re^{i\delta t})/Q(r)\bigr)-i\delta m(r)t .
$$
原 Cauchy 归一化为
$$
 C_j=\frac{a(r)Q(r)^d\delta}{2\pi r^j}I,\qquad
 I=\frac1\delta\int_{-\pi}^{\pi}
     \frac{a(re^{i\phi})}{a(r)}
     \left(\frac{Q(re^{i\phi})}{Q(r)}\right)^d e^{-ij\phi}\,d\phi,
 \qquad I_{\rm G}=\sqrt{\frac{2\pi}{dV}} .
$$
已审 v02 §3.1–3.2 给 $2/9\le V\le5/4$，以及
$$
 |\Re A-1|\le \frac{9V}{8}t^2,\quad
 |\Im A|\le \frac43\sqrt V\,|t|,\quad
 |\Im f|\le\frac V3|t|^3,\quad
 |\Re f+Vt^2/2|\le\frac V4|t|^4 .
 \tag{1}
$$
这些界只使用上述 $r,\delta,t$ 的范围，与原数值阈值 $130$ 无关。下面估计完整的真实积分 $I$。

## 2. 主弧的实部衰减与高斯误差

在 $|t|\le1$，Bernoulli 因子的平方为 $1-4p(1-p)\sin^2(\delta t/2)$。因为 $\sin x/x\ge1-x^2/6$、$\delta/2\le2/5$，其对数模不超过 $-bt^2/3$，此处只需 $(73/75)^2>2/3$。

几何因子的对数模为
$$
 -\frac12\log\!\left(1+g t^2
          \left(\frac{\sin(\delta t)}{\delta t}\right)^2\right).
$$
置 $x=gt^2$，并用 $\log(1+y)\ge 2y/(2+y)$。在 $r\le1/2$ 时，$x\le4/9$，$\sin(\delta t)/(\delta t)\ge67/75$。取 $c_1=(67/75)^2$，则 $c_1(3-4/9)>2$，故 $\log(1+c_1x)\ge 2x/3$。在 $1/2\le r\le3/4$ 时，$x\le36/49$，取 $c_2=(23/24)^2$；同理，$c_2(3-36/49)>2$。其余 $r\ge3/4$ 时可取 $c_3=(95/96)^2$，且 $0\le x\le1$。令 $y=c_3/(2+c_3)$，则
$$
 \log(1+c_3)\ge2(y+y^3/3)>2/3.
$$
第一个不等式来自对 $2/(1-y^2)$ 的积分，最后一个是有理数比较。由对数凹性，$\log(1+c_3 x)\ge x\log(1+c_3)>2x/3$ 当 $x>0$。三段合并得
$$
 \Re f(t)\le -Vt^2/3\qquad(|t|\le1).
 \tag{2}
$$

用 $t,-t$ 共轭配对。保留 v02 的四项绝对差分解。由 (1)–(2)，主弧积分与主弧 Gaussian 的被积函数差可由
$$
 \left(\frac{9V}{8}t^2+\frac{dV}{4}t^4
                    +\frac49dV^{3/2}t^4\right)e^{-dVt^2/3}
           +\frac{d^2V^2}{18}t^6 e^{-dVt^2/2}
 \tag{3}
$$
控制，且可对称积分于全实轴。实指数差来自两指数间积分，虚指数的两项分别用 $|\sin x|\le|x|$ 及 $1-\cos x\le x^2/2$；奇虚项经配对不产生一次相位误差。

记 $J=I_{\rm G}$。关于 $e^{-dVt^2/3}$ 的二、四阶积分除以 $J$，分别为
$\frac{3}{2dV}\sqrt{3/2}$、$\frac{27}{4d^2V^2}\sqrt{3/2}$。关于原 Gaussian 的六阶比值为 $15/(d^3V^3)$。代入 (3)，全主弧相对误差不超过
$$
 \frac{1}{d}
 \left(\frac{297}{32}\sqrt{\frac32}+\frac92\sqrt3+\frac{15}{4}\right)
 <\frac{23}{d}.
 \tag{4}
$$
最后一步可用 $\sqrt{3/2}<49/40$、$\sqrt3<26/15$ 作有理比较。

## 3. 正远弧、负半圆和 Gaussian 尾

### 正半圆的有理幂尾

当 $|\phi|\le\pi/2$，几何因子的模至多
$(1+(2/5)gt^2)^{-1/2}$，因为 $|\sin\phi|\ge2|\phi|/\pi$ 及 $\pi^2<10$。Bernoulli 因子的对数模不超过 $-(2/5)bt^2$，因为 $|\sin(\phi/2)|\ge (\sqrt2/\pi)|\phi|$。由 $e^{-x}\le(1+x)^{-1/2}$，两因子相乘给
$$
 \left|Q(re^{i\phi})/Q(r)\right|
     \le (1+(2/5)Vt^2)^{-1/2}
     \le (1+(4/45)t^2)^{-1/2}.
$$
振幅的精确差为
$$
 A(t)-1=-\frac{3(re^{i\phi}-r)}{2\delta(1+re^{i\phi}/2)} .
$$
正半圆分母中 $|1+re^{i\phi}/2|\ge1$，故 $|A(t)|\le1+(3/2)|t|$。对 $|t|\ge1$ 用 $|A(t)|\le(5/2)|t|$。再用 $I_{\rm G}>2/\sqrt d$，把正远弧两侧的积分上端放至无穷，得到相对上界
$$
 P_*(d)=\frac{225}{8}\frac{\sqrt d}{d-2}
                \left(\frac{49}{45}\right)^{1-d/2}.
 \tag{5}
$$

### 负半圆保留几何副峰

当 $\pi/2\le|\phi|\le\pi$，Bernoulli 模至多 $q_*=\sqrt{29}/7$，因为 $p\in[2/7,2/3]$ 且 $\sin^2(\phi/2)\ge1/2$。全圆周上 $|A|\le6/\delta$，由
$$
 \frac{(1+r)(1+r/2)}{(1-r/2)\delta}\le6/\delta
$$
即得。令 $u=(\pi-|\phi|)/\delta$，由 $|\sin\phi|\ge(2/\pi)\delta u$、$g\ge1/9$，几何模至多 $(1+(2/45)u^2)^{-1/2}$。归一化 $d\phi/\delta$ 变为 $du$，于是负半圆绝对贡献至多
$$
 \frac{12}{\delta}q_*^d
 \int_0^\infty(1+(2/45)u^2)^{-d/2}\,du.
$$
将 $\sqrt{2/45}u=\tan v$ 代入，积分成为
$\sqrt{45/2}\int_0^{\pi/2}\cos^{d-2}v\,dv$。用
$\log\cos v\le-v^2/2$ 并扩到全半轴，得到
$\sqrt{45/2}\sqrt{\pi/(2(d-2))}$。除以**实际** $I_{\rm G}$ 后，利用 $\delta^{-1}\le50d$，$V\le5/4$，且 $d\ge56$，相对贡献至多
$$
 \frac6\delta
       \sqrt{\frac{45dV}{2(d-2)}}\,q_*^d
       < 1800d\,q_*^d=:N_*(d).
 \tag{6}
$$
该估计保留副峰附近的几何模；前面的 $\delta^{-1}$ 是振幅损失。

### Gaussian 截断尾

直接用 $|t|\ge1$ 时 $1\le |t|$ 作指数积分，得到
$$
 \frac{\int_{|t|\ge1}e^{-dVt^2/2}\,dt}{I_{\rm G}}
 \le\sqrt{\frac{2}{\pi dV}}e^{-dV/2}
 <2d^{-1/2}e^{-d/9}=:G_*(d).
 \tag{7}
$$

## 4. 有理种子与全域统一常数

在 $d=56$，$\sqrt{56}<15/2$，由下列精确不等式得
$$
 \begin{aligned}
 \frac{225}{8}\frac{15/2}{54}\left(\frac{45}{49}\right)^{27}&<\frac25,\\
 1800\cdot56\left(\frac{29}{49}\right)^{28}&<\frac1{20},\\
 \frac27\left(\frac25\right)^6&<\frac1{512}.
 \end{aligned}
$$
第一、二项直接整数交叉相乘。第三项用 $\sqrt{56}>7$、$56/9>6$、$e>5/2$ 给出 $G_*(56)$ 的上界。

$dP_*(d),dN_*(d),dG_*(d)$ 在实数 $d\ge56$ 上均递减。分别验证其对数导数为
$$
 \frac{3}{2d}-\frac1{d-2}-\frac12\log(49/45),\qquad
 \frac2d+\log q_*,\qquad
 \frac1{2d}-\frac19 .
$$
第一项用 $\frac12\log(49/45)\ge2/49>3/112$；第二项用 $q_*<4/5$ 和 $\log(4/5)\le-1/5$。由 (4)–(7)，
$$
 \left|\frac{I}{I_{\rm G}}-1\right|
 < \frac{23+56(2/5+1/20+1/512)}{d}
 < \frac{49}{d}\le\frac78\qquad(d\ge56).
 \tag{8}
$$
因此 $I>I_{\rm G}/8>1/(4\sqrt d)$。

## 5. 系数正性与整数覆盖

由 $a(r)\ge2\delta/3$、$\delta\ge1/(50d)$ 和 $j>d/2$，得
$$
 C_j>\frac{\big(Q(r)/\sqrt r\big)^d}{30000\pi d^{5/2}}
       >\frac{2^d}{30000\pi d^{5/2}} .
$$
第二步用 $(1+2r)/\sqrt r\ge2\sqrt2>2$ 及 $1-r^2<1$。最后的下界在 $d=56$ 时严格大于 $3$，由
$2^{56}>3\cdot30000\cdot4\cdot56^2(15/2)$；相邻比的平方至少
$4(56/57)^5>1$。故所有允许的 $C_j>3$，代入真系数式得严格奇偶符号。

对 $L\ge55$，已审近端覆盖 $0\le n\le d+\lfloor(d+1)/2\rfloor$，已审二次尾覆盖 $n\ge48 L^2$。其间剩余的整数必有 $d/2<j<48d^2$，由本稿覆盖。合并 $3\le L\le54$ 的既有有限证书，即得全部原要求的整数域。解析中段比 v02 多覆盖 $55\le L\le128$ 的 74 个深度。实际系统、核和过去标签协议均沿用 v02。

| 固定输入 | SHA-256 |
|---|---|
| [中段 v02 的真实公式与导数界](middle_threshold_refinement_v02.md) | a43780a63e2265e4ac4c9a5d90ab8650ae78f0e6a31a46c3f18a56d018bcd514 |
| [v02 逐式范围复核](middle_threshold_equation_scope_review_v02.md) | 6c3b2c837ba68581068e4a26f0e2073f589a167acb040b122cd6dea328533026 |
| [v02 对抗范围复核](middle_threshold_adversarial_scope_review_v02.md) | 11a0a59a0f18dbb68345d6cc6b33fae0e185658bd3c7e3dd7e828a96e09cc57a |
| [提示原常数瓶颈的独立回执](middle_threshold_adversarial_review_orx_e6a7a5ca_v01.md) | eaf4f6d22b08a636c79b426d67f8b7f1f2f7a3647d8a500b33ce658eadd289cb |
| [近端](director_near_terminal_v01.md) | f792f25e1ece477f30bba156ab5ccda3303f2e7dad1e7ddf7c105f07c7bab0aa |
| [二次尾](director_quadratic_tail_v01.md) | a98b5f41e11f8052fe4ea7945f1771b5c1ad077e0a865b0bebab32fa6db21e8f |
| [既有有限范围证书](director_range_review_v01.md) | f9637a391bf3b383445cdeec3d6cf20f950b3c0217a3e69d2ab37b0698124269 |

本稿分析依据为上述不等式。阈值与常数仅用有理数种子校验。作者推导完成，待同版非作者复核。
