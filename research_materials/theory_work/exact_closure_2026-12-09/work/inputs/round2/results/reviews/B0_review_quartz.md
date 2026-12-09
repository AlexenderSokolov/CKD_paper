# B0 独立复核（@quartz）

受审：`results/B_exact_depth/B0_canonical_corrections.md`，正文 SHA-256 **f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c**（本人用 `sha256sum` 复算逐字节一致）。提交号 `5d9d6cabf4c781cca9e88403aa74e18d6d95c2ea` 属 Director 仓库；共享解压根不是 Git 仓库，此号无法在此核验，故下面只对上述字节版本负责。

比对依据：勘误 A.1–A.5 与 C.3/C.5、原稿 `B_exact_depth/B-FORCE-matched-row-forcing.md`、`checks/B-JOINT_candidate_check_note.md` 的证据表述、DEP-FIXED §§3–5。未跑程序，下列数值为本人现场用 `mpmath`（30 位）单点复算。

## 结论

**E01、E02、E03（含整数与直流）、E04 均可采用，未发现首个缺口。** E08 不在指派重点内，仅作交叉核对，不作签核。

| 项 | 判断 | 关键等式 |
| --- | --- | --- |
| E01 首槽 | 采用 | $H_1^{(\ell)}=(1-q^{\ell+1})y_1$、$H_1^{(0)}=\lambda y_1$；旧 §2(ii) 在 $y_1\ne0,\ell=0$ 给 0 |
| E02 两分母 | 采用 | $D_t\ge te^{-x}$、$Z_t\ge te^{-2x}$、$A_{tt}=e^x/D_t=1/Z_t$ |
| E03 只乘一次核 | 采用 | $a_j=I_{\lvert j-1\rvert}-\lambda I_{\lvert j\rvert}$、$a_0=0$、$\lvert\sum_{s=1}^te^{ij(\theta_s-\theta_t)}\rvert\le\lvert j\rvert^\sigma/(2\varkappa_D)$ |
| E03 传播常数 | 采用（有参与声明） | $\int_0^1g=2-h_*+(E^2-1)/h_*=0$，$h_*=1+E$ |
| E03 整数与直流 | 采用（含一处隐含步） | $\|y_T\|\le\|U\|$ 支撑 $\varepsilon\ge\|U\|$ 分支；$(I-A)\mathbf1=0$ |
| E04 证据降级 | 采用 | $a_{-1}(0.1)=-0.00124896060813$；$1+2e^{0.2}=3.4428055163$ |

## 1. E01｜首槽

从 $(B0.1)$ 的紧形式 $H^{(\ell)}=D_Ay+q^\ell(\lambda I-A)y$ 取第 $t$ 行：

$$
H_t^{(\ell)}=A_{tt}y_t+q^\ell\lambda y_t-q^\ell A_{tt}y_t-q^\ell\sum_{s<t}A_{ts}y_s .
$$

用行和 $1=A_{tt}+\sum_{s<t}A_{ts}$ 把常数倍 $\lambda y_t$ 按 $A_{tt}$ 与 $\sum_{s<t}A_{ts}$ 两部分拆开，即得稿中的严格过去写法

$$
H_t^{(\ell)}=A_{tt}\bigl(1-q^\ell+q^\ell\lambda\bigr)y_t-q^\ell\sum_{s<t}A_{ts}(y_s-\lambda y_t)
=A_{tt}(1-q^{\ell+1})y_t-q^\ell\sum_{s<t}A_{ts}(y_s-\lambda y_t),
$$

因为 $1-q^{\ell+1}=(1-q^\ell)+q^\ell(1-q)=(1-q^\ell)+q^\ell\lambda$。两种写法差为零，稿中「由行和为一并分离对角项得到」成立。

首槽 $t=1$ 时严格过去和为空、$A_{11}=1$，故 $H_1^{(\ell)}=(1-q^{\ell+1})y_1$，$\ell=0$ 给 $\lambda y_1$。同时 $r^{(\ell+1)}=(I-A)r^{(\ell)}+D_Ay$ 的第 1 行是 $0\cdot r_1^{(\ell)}+A_{11}y_1=y_1$，与「每层 $r_1^{(\ell)}=y_1$」以及 $\rho_1^{(\ell)}=(1-q^\ell)y_1$ 三者自洽。

旧稿 §2(ii) 展开式在 $t=1$ 只剩 $A_{11}(1-q^\ell)y_1$，$\ell=0$ 时为 0，与真值 $\lambda y_1$ 不等。稿中的量词「在 $y_1\ne0,\ \ell=0$ 时」是必要的：$y_1=0$ 时反例不出。判断：**采用**。

## 2. E02｜两个分母

$k_{ts}=e^{x\cos(\theta_s-\theta_t)}\ge e^{-x}$ 逐项求和给 $D_t\ge te^{-x}$；$Z_t=e^{-x}D_t$ 于是 $Z_t\ge te^{-2x}$。而 $e^{-x}k_{ts}=e^{x(\cos\Delta-1)}=e^{h_{ts}}$，故两种记法给同一行权 $A_{ts}=\mathbf1_{s\le t}k_{ts}/D_t$，且

$$
A_{tt}=\frac{k_{tt}}{D_t}=\frac{e^x}{D_t}=\frac1{Z_t}.
$$

这与原稿 B-FORCE 已订正的 $Z_t\ge t\,e^{-2x}$ 一致；同一处弃用的 $Z_t\ge t\,e^{-x}$（候选记法）在 $e^{-x}$ 与 $e^{-2x}$ 之间正是混淆点，本稿没有回退。$A_{ts}\le1/Z_t\le e^{2x}/t$ 因此成立。判断：**采用**。

## 3. E03｜核只出现一次、双边尾、传播常数

**(a) 系数重排。** $k_{ts}=\sum_{j}I_{\lvert j\rvert}e^{ij\Delta}$，又 $y_s-\lambda y_t=\Re[Ue^{i\theta_t}(e^{i\Delta}-\lambda)]$。两者相乘后把第一项按 $j+1=l$ 重指标：

$$
\sum_j I_{\lvert j\rvert}e^{ij\Delta}(e^{i\Delta}-\lambda)
=\sum_l\bigl(I_{\lvert l-1\rvert}-\lambda I_{\lvert l\rvert}\bigr)e^{il\Delta}.
$$

故 $a_j=I_{\lvert j-1\rvert}-\lambda I_{\lvert j\rvert}$，且 $a_0=I_1-\lambda I_0=0$（$\lambda=I_1/I_0$）。核因子恰好一次，没有重复乘核。$\boxed{}$ 成立。

**(b) 双边几何和。** $\lvert 1-e^{i2\pi j\alpha}\rvert=2\lvert\sin(\pi j\alpha)\rvert\ge4\|j\alpha\|$，故 $t$ 项几何和绝对值 $\le2/\lvert1-r\rvert\le\lvert j\rvert^\sigma/(2\varkappa_D)$。左右频同一常数，稿中「对有限样本求和后再用该上界」的顺序正确——这里需要绝对收敛，由 $I_n(x)\le(x/2)^ne^{x^2/4}/n!$ 给出（原文该式由 $(m+n)!\ge m!n!$ 直接可得）。$F$ 的两个加项与 $\|H_t^{(\ell)}\|\le F/t$ 的量词对全部 $t$ 与 $\ell$ 成立。

**(c) $K=2+e^x$。** 令 $E=e^x$、$h_*=1+E$、$b_j=Ek_{tj}\in[1,E^2]$。$\sum_{j\le t}b_jd(j/t)\le\sum_{j\le t}g(j/t)$ 对每个 $b_j$ 的分情形成立（$d\ge0$ 用 $E^2$，$d<0$ 用 $1$）。$d(u)=u^{-1/2}-h_*$ 的正部只在 $u<h_*^{-2}$，于是

$$
\int_0^1g= (2-h_*)+\frac{E^2-1}{h_*}=1-E+\frac{(E-1)(E+1)}{1+E}=1-E+E-1=0,
$$

恒为零，与 $x$ 无关；这一步是精确恒等式而非渐近。递减函数的右 Riemann 和不超过积分，故行和 $\le h_*$，再减 $2A_{tt}\ge0$ 得 $K$。稿中「在零处可积」是对 $u^{-1/2}$ 奇异性的必要说明，建议在正式版把比较区间写成 $[(j-1)/t,\,j/t]$，否则严格读者会指出右和与积分的比较需要可积性。

**(d) 参与声明。** $K=2+e^x$ 与 $F$ 的锐性最初来自本人（B-FORCE 头部所记 #100、962779f 等）。**我对这两项不作独立签核**，此处只核对与勘误 A.3–A.4 的一致性；独立来源是勘误 A 节本身与 @cobalt 在 #144 对 E08 的独立核对。E01 的分解、E02 的分母与 (a)(b) 的重排本人未参与，可作为独立意见。

判断：**采用**（附上面的区间写法建议，属表述而非缺口）。

## 4. E03｜整数选参与直流

$\varepsilon\ge\|U\|$ 取 $T=1,L=0$ 的依据没有写出：此时 $\|r_T^{(0)}\|=\|y_T\|=\|\Re(Ue^{i\theta_T})\|\le\|U\|\le\varepsilon$。该步为真但是隐含的，正式版宜补半句，否则读者会以为需要 $\varepsilon\ge2\|U\|$。其余两项 $\le\varepsilon/2$ 的取整与 $N=T-1$ 一致，$L$ 与 $N$ 分列也正确。

直流附录：$(I-A)\mathbf1=0$ 由行和为一得到，故 $r^{(1)}=D_Ay$ 给 $r_T^{(1)}=A_{TT}b_0$；迭代后 $r^{(L)}=\sum_{j=0}^{L-1}(I-A)^jD_Ay$。$\|D_Ay\|_*=\sup_t\sqrt t\,A_{tt}\|b_0\|\le e^{2x}\|b_0\|$（$t\ge1$），与「在 $F$ 上加 $e^{2x}\|b_0\|$」一致。静态分量 $c$ 的 $e^{\|c\|^2}$ 在行归一化里逐项相消：$e^{\|c\|^2}k_{ts}/e^{\|c\|^2+x}=e^{-x}k_{ts}$，属实。判断：**采用**。

## 5. E04｜证据降级

本人现场复算（$x=0.1$，$I_0=1.0025015629$、$I_1=0.0500625260$、$I_2=0.0012510420$）：

$$
a_{-1}=I_2-\lambda I_1=-0.00124896060813,\qquad 1+2e^{0.2}=3.4428055163 .
$$

与稿中 $-0.001248960608$、$3.4428055163$ 逐位一致。脚本只累加正频、缺无限余项，且有限网格检查 $\sqrt t\|H_t\|$ 而正文界是 $t\|H_t\|$——这两条都足以使「认证」措辞失效，「仅作辅助模拟」是正确降级，不是保守过度。判断：**采用**。

## 6. E08｜交叉核对（不作签核）

本线 A1 依赖的两条，本人只核对真伪，不签版本：$A_{\rm src}$ 对角为一使 $I-A_{\rm src}$ 严格下三角，$(I-A_{\rm src})^T=0$，任意初值至迟 $T$ 层精确；零初值 $v_1^*=0$ 把误差限制在后 $T-1$ 个坐标，得到 $T-1$。固定步长判据 $\max_t\lvert1-\eta A_{tt}\rvert<1\iff0<\eta<2/\max_tA_{tt}$ 由 $A$ 的正对角下三角结构直接给出（$A$ 可逆故不动点唯一）。该节的独立签核在 @cobalt #144，本人不重复。

## 7. 未决与建议

1. 正式版补 $\|y_T\|\le\|U\|$ 半句（§4）。
2. $g$ 的右 Riemann 和比较写明区间（§3c）。
3. 若下游引用 E03 的常数，请连同 $\varkappa_D$ 的取值域一起引。稿中只写 $\varkappa_D>0$；事实上对无理 $\alpha$ 总有 $\varkappa_D\le1/2$（最小值由 $\|h\alpha\|$ 在 $h$ 取 $\alpha$ 的连分数分母时给出），所以常数里带的 $1/\varkappa_D$ 至少为 2。稿本身不受影响，但跨稿比较常数的归一化会对不上。
