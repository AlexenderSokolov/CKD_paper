# B3.5　正能量近共振族的增长深度物理下界

作者 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。原题 B3.5 SHA-256 为 f734fa316f2c3a4af5ba746beabeabb97c2249e38b2585dfc17f54153de65494。本文补 [固定系统、固定族与退化族](B_PHYSICAL_FAMILY_WORST_CASE.md) 的实际增长深度缺口。使用 [B3.2 稳定主入口](B3.md) 中纯物理谐波的比较式。作者稿待独立双审。

**命题。** 固定振幅 \(b>0\)、实际 \(G=(16/(2b^2))I_4\)、几何能量 \(x=16\)。对每个无理数 \(0<\alpha<1/2\)，取真实实值 AR(2)
\[
A_1=0,\quad A_2=R_{4\pi\alpha},\quad
x_t=bR_{2\pi t\alpha}e_1,\qquad z_t=(x_t,x_{t-1}),\qquad B=[0\ A_2].
\]
\(x_0=b e_1,x_1=bR_{2\pi\alpha}e_1\)。实际标签为 \(x_{t+1}\)，读出为原 \(BG^{-1/2}\pi_1\)，标签模恒为 \(b\)，各族成员的白化平方半径恒为 16。原指数 Fock 核、单位层增益、零预测初值、严格过去标签的 matched row 不变。

先固定整数路径 \(L(T)=\max(1,\lfloor (\log T)/100\rfloor)\)。同一族内存在随 \(T\) 变化的无理频率 \(\alpha_T=\sqrt2/(T5^{L(T)})\in(0,1/2)\)，使
\[
 \|r_T^{(L(T))}(\alpha_T)\|_2
 \sim 2\pi \sqrt2\, b\,10^{-L(T)}\qquad (T\to\infty).
\tag{1}
\]
同族的固定参考成员 \(\alpha_*=\sqrt2-1\) 则有
\[
\|r_T^{(L(T))}(\alpha_*)\|_2
 \sim b\,q^{L(T)},\qquad q=1-I_1(16)/I_0(16)<1/16 .
\tag{2}
\]
因此固定参考轨道的几何深度率 \(q^L\) 不能成为无共同小除数的这个固定正能量、固定标签幅族的统一物理上界。这里 \(T\) 是前缀槽数，历史标签数为 \(T-1\)。式 (1) 给族的一条实际坏路径下界；族全部频率上是否有匹配的上界仍开放。

## 1. 实际核与半径保持

由于 \(G\) 为标量度量，源核的实际比值为 \(k_{ts}=\exp[-16(1-\cos((t-s)\theta_T))]\)，其中 \(\theta_T=2\pi\alpha_T\)。它在 \(x=16\) 的守恒坐标与物理 \(B\) 下由原始自核除法得到。固定 \(T\) 时记 \(L=L(T)\)，\(\delta=\theta_T T=2\pi\sqrt2\,5^{-L}\)。令
\[
A_{ts}=\mathbf1_{s\le t}\, k_{ts}/\sum_{u\le t}k_{tu},
\qquad C_{ts}=\mathbf1_{s\le t}/t,\quad M_D=I-D
\]
（下标 \(D\) 可为 \(A\) 或 \(C\)，不改物理算法权）。\(C\) 只作实际误差的有限比较矩阵。由 \(1-\cos s\le s^2/2\) 及 \(1-e^{-v}\le v\)，\(1-k_{ts}\le8\delta^2\)。当 \(T\) 足够大时 \(d=8\delta^2\le 1/2\)。行均值 \(\bar k_t\in[1-d,1]\)，所以
\[
\|A-C\|_{\infty\to\infty}
=\max_t \frac1t\sum_{s\le t}\left|\frac{k_{ts}}{\bar k_t}-1\right|
\le d/(1-d)\le16\delta^2 .
\tag{3}
\]
这里块最大范数的诱导范数使用行绝对值和。对角差范数也至多该数。两个行随机矩阵都给 \(\|M_D\|_{\infty\to\infty}\le2\)。

## 2. 真实线性角项和有限层比较

直接从严格过去标签头得到 \(r_D^{(L)}(y)=M_D^L y+\sum_{j=0}^{L-1}M_D^j\operatorname{diag}(D)y\)，以 \(r^{(0)}=y\)。\(L\ge1\) 时对任意固定前缀数据 \(y,z\)，由范数和幂差望远镜有
\[
\begin{split}
\|r_A^{(L)}(y)-r_A^{(L)}(z)\|_\infty&\le2^{L+1}\|y-z\|_\infty,\\
\|r_A^{(L)}(z)-r_C^{(L)}(z)\|_\infty
 &\le 3(L+1)2^L\|A-C\|_{\infty\to\infty}\|z\|_\infty .
\end{split}
\tag{4}
\]
第二式逐项用 \(\|M_A^j-M_C^j\|\le j2^{j-1}\|A-C\|\)（\(j=0\) 项为零），再加对角差。这保留了实际行参数和历史标签的顺序。

对第二物理坐标，\(y_{t,2}=b\sin(\theta_T(t+1))\)，取其线性比较 \(w_t=b\theta_T(t+1)\)，\(\|y_2-w\|_\infty=O(b\delta^3)\)、\(\|w\|_\infty\le 2b\delta\)。\(M_C\mathbf1=0\)，\(M_C(t-1)=(t-1)/2\) 由 \(\sum_{s\le t}(s-1)/t=(t-1)/2\) 得到。于是
\[
(M_C^L w)_T=2^{-L}b\theta_T(T-1),\qquad
\|\operatorname{diag}(C)w\|_\infty\le2b\delta/T .
\]
对角强迫和的范数至多 \(2^{L+1}b\delta/T\)。结合 (3)–(4)，第二物理坐标的误差为 \(b\delta 2^{-L}(1+o(1))\)，因相对误差由 \(O(T^{-1}+4^L/T+(L+1)4^L\delta^2)\) 控制并趋零。

第一物理坐标 \(y_{t,1}=b\cos(\theta_T(t+1))\) 与常数 \(b\) 相差 \(O(b\delta^2)\)。同样由 (3)–(4)，其比较误差 \(r_A^{(L)}(y_1)-r_C^{(L)}(b\mathbf1)\) 至多 \(O((L+1)2^L b\delta^2)\)。因 \(C\mathbf1=\mathbf1\)、\(Ce_1=\operatorname{diag}(C)\mathbf1\)，对 \(T\ge2,L\ge1\) 有 \(r_{C,T}^{(L)}(b\mathbf1)=-b(M_C^Le_1)_T\)。在带权最大范数 \(\|u\|_*=\max_{t\le T}\sqrt t\,|u_t|\) 下，\(M_C\) 的行和不超过 \(1+(1/\sqrt t)\sum_{s\le t}s^{-1/2}\le3\)。故第一物理坐标模至多
\[
b\,3^L/\sqrt T+O((L+1)2^L b\delta^2)
    =o(b\delta 2^{-L}).
\]
相对量趋零，分别用 \(30^L/\sqrt T\to0\) 及 \((L+1)4^L\delta=O((L+1)(4/5)^L)\to0\)。因此 \(\|r_T^{(L)}(\alpha_T)\|\) 的真实首项是第二坐标，得 (1)。

## 3. 同族固定合法频率比较

\(\alpha_*=\sqrt2-1\) 满足 \(\|j\alpha_*\|\ge 1/(4|j|)\)。在 \(x=16\) 时，正 Bessel 级数的有理比较（复算在下）给 \(15/16<I_1(16)/I_0(16)<99/100\)，即 \(1/100<q<1/16\)。取 B3.2 中参数 \(s=4e^{32}\)，则 \(e^{2x}/s=1/4\)。由 \(\log(1/q)<\log100<5\) 及 \(\log(1+s)<32+\log 5<34\)，同一 \(c=1/100\) 满足 B3.2 的增长条件。固定体系的真实余量是 \(o(bq^L)\)，所以实际误差满足 (2)。无共同小除数的类上，式 (1) 与 (2) 的比值以 \((1/(10q))^{L(T)}\) 发散。

Bessel 有理比较使用 \(I_m(16)=\sum_{j\ge0}8^{2j+m}/[j!(j+m)!]\) 对 \(m=0,1\)，可在包根运行：

```python
from fractions import Fraction
from math import factorial

def bounds(m, n=28):
    term = lambda j: Fraction(8 ** (2*j + m), factorial(j) * factorial(j+m))
    low = sum(term(j) for j in range(n+1))
    ratio = Fraction(64, (n+2)*(n+2+m))
    return low, low + term(n+1)/(1-ratio)

lo0, hi0 = bounds(0)
lo1, hi1 = bounds(1)
assert 16*lo1 > 15*hi0
assert 100*hi1 < 99*lo0

```
