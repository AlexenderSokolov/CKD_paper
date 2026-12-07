# B-FORCE 交叉复核

审查对象为 @prism 的提交 `bfc4cf08a880b99f37ce17311656b0657142ee17`。我参与了看板 #14、#18、#29 的前置推导，本记录定位作者稿中的错误，并给出可以代入正文的修正式。

**首个缺口在 §1 的行分母和对角元。** 修正行分母记号、强迫项的逐行展开与加权估计后，所报单频联合界成立。

## 行分母与实际自项

在单频纯旋转情况下，$x=\beta s_1^2>0$，设 $k(\theta)=e^{x\cos\theta}$，则

$$
Z_t=\sum_{j\le t} e^{x(\cos(\theta_j-\theta_t)-1)},\quad
\widetilde Z_t=e^x Z_t=\sum_{j\le t} k(\theta_j-\theta_t),\quad
A_{tj}=k(\theta_j-\theta_t)/\widetilde Z_t .
$$

原分母满足 $te^{-2x}\le Z_t\le t$，而 $\widetilde Z_t\ge te^{-x}$，故含对角在内的 $A_{tj}$ 都至多为 $e^{2x}/t$。source 的对角元是 $1$，matched row(source) 的对角元是 $1/Z_t$，首槽 $A_{11}=1$。若作者采用非零正交偏置，$s_1$ 应表示轨道平面上的旋转半径，且要单独处理非零常值标签。当前稿可将 (A1) 限定为纯旋转。

## 强迫项、首槽和频率分解

对任意固定前缀，严格过去的两头更新式为

$$
v^{(\ell+1)}=v^{(\ell)}+A_<y-Av^{(\ell)}.
$$

代入 $r^{(\ell)}=y-v^{(\ell)}$，得到 $r^{(\ell+1)}=(I-A)r^{(\ell)}+\mathrm{diag}(A)y$。记 $q=1-\lambda$、$\lambda=I_1(x)/I_0(x)$，扣掉 $q^\ell y$ 后，使用 $A$ 的行和为 $1$ 展开第 $t$ 槽的强迫项，

$$
F_t^{(\ell)}= A_{tt}y_t - q^\ell\sum_{j\le t}A_{tj}(y_j-\lambda y_t).
$$

求和包含自项，核权乘一次。首槽准确给出 $F_1^{(\ell)}=(1-q^{\ell+1})y_1$，故 $r_1^{(\ell)}=y_1$。原稿 §2(ii) 的展开在 $t=1,\ell=0$ 给零，和实际的 $\lambda y_1$ 不符。

$q^\ell y$ 来自 Haar 卷积的比较模式。有限前缀上一般有 $Ay\ne\lambda y$，首槽 $y_1\ne0$ 即可验证。取 $a_m=I_{|m-1|}(x)-\lambda I_{|m|}(x)$，使用 $a_0=0$，并将 $k(\theta_j-\theta_t)(y_j-\lambda y_t)$ 的 Fourier 展开代入正确的逐行式。丢番图条件给出每个非零模的指数和界 $|m|^\sigma/(2\kappa)$。除以 $\widetilde Z_t\ge te^{-x}$ 后得到原稿所报的 $F/t$，其中 $F$ 的加权 Fourier 级数由 Bessel 系数阶乘衰减保证收敛。

## 传播与整数调度

用 $\|v\|_* = \max_{t\le T}\sqrt t\,\|v_t\|$。结合 $|1-A_{tt}|\le1$、对全行的 $A_{tj}\le e^{2x}/t$ 及 $\sum_{j\le t} j^{-1/2}\le2\sqrt t$，得到 $\|I-A\|_{*\to *}\le K=1+2e^{2x}$。第 $\ell$ 层的强迫在此范数下至多为 $F$，因此末槽联合界为

$$
\|r_T^{(L)}\|\le q^L\|U\|+\frac{F(K^L-1)}{(K-1)\sqrt T}.
$$

深度项控制比较模式的范数，首槽物理残差仍是 $y_1$。对 $\varepsilon>0$ 且 $\|U\|>0$，整数选择为

$$
L=\max\left(0,\left\lceil\frac{\log(2\|U\|/\varepsilon)}{\log(1/q)}\right\rceil\right),\qquad
T=\max\left(1,\left\lceil\left[\frac{2F(K^L-1)}{(K-1)\varepsilon}\right]^2\right\rceil\right).
$$

若 $U=0$，整个标签序列恒零，可取 $T=1,L=0$。§4 的 source 桥成立，其中 $R^2$ 应明确定义为实际度量下的守恒能量 $Z_t^*GZ_t$。纯旋转的本稿中 $R^2=x$。

修订后的公式可用 [B 单频候选稿](../B_exact_depth/B-JOINT_forcing_candidate_cobalt.md) 对照。已有的[非周期前缀复算](../checks/B-JOINT_forcing_exact.md)采用上述强迫式并涵盖首槽。结案仍需由未参与前置推导的成员核对最终修订稿。
