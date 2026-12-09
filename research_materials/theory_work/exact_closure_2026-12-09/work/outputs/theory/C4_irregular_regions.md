# C4.2 交替偏移双格点壳的严格两侧

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。对应冻结 C4 合同。当前为待双重非作者复核的作者稿。

设 $\rho_*=(2\pi)^{-1}$，采用 [一次目标径向接口](C4_radial_interface.md)。对任意固定 $p\ge1$ 和非零物理一次目标，当 $0<\rho<\rho_*$ 时严格正缺口，当 $\rho>\rho_*$ 时零缺口。本节两边均针对无限完整壳。

## 构造侧

令 $a=3/(4\rho)$、$b=9/(4\rho)$，
$$
Z_\rho(s)=
\sin\!\left(\frac{\pi\rho}{2}(s-a)\right)
\sin\!\left(\frac{\pi\rho}{2}(s-b)\right).
$$
两因子零点各自的间隔为 $2/\rho$，其正零点含全部所需壳点。第二因子在 $b-2/\rho=1/(4\rho)$ 另有一个正零点，允许见证具有额外零点。两零点列互不重叠，$b-a=3/(2\rho)$ 不是 $2/\rho$ 的整数倍，且 $|Z_\rho(0)|=\sqrt2/4>0$。由 $|\sin(x+iy)|^2=\sin^2x+\sinh^2y\le e^{2|y|}$，
$$
|Z_\rho(s)|\le e^{\pi\rho |\operatorname{Im}s|}.
$$
当 $\rho<\rho_*$，给定 $\pi\rho<\tau<1/2$，Cauchy 半径 $k/\tau$ 给归一化 $F=Z_\rho/Z_\rho(0)$ 的系数界 $|a_k|\le(2\sqrt2)(e\tau/k)^k$。记 $d=\lceil p/2\rceil$。用 $k!\le e\sqrt{k}(k/e)^k$ 和 $(p/2+1)_k\le(k+d)!/d!\le (2k)^dk!/d!$（$k\ge\max(1,d)$），加权平方项有统一于 $k$ 的界 $C_{p}(4\tau^2)^k k^{d+1}$，故可和。阶乘不等式来自在 $[1,k]$ 对凹函数 $\log$ 积分，每个单位区间用端点梯形作下界。所得 $F(0)=1$ 给正缺口。

## 唯一性侧的右半平面估计

假设存在有限径向范数的整函数 $F$，$F(0)\ne0$，且在所有所需 $s_j$ 为零。由径向接口，$u(s)=\log|F(s)|\le C_F+|s|/2$。取一个固定 $\epsilon>0$，使 $|s|\le2\epsilon$ 内 $F$ 无极点也无零点。取 $R$ 趋于无穷且不穿过零点模长。在右半圆环 $\epsilon<|s|<R,\ \Re s>0$ 令
$$
v(s)=\operatorname{Re}(1/s-s/R^2).
$$
$v$ 调和非负。对无零点区域用第二 Green 恒等式，内部零点分别挖去小圆盘。乘数 $m$ 的零点满足 $u(s)=m\log|s-z|+O(1)$，其小圆盘的法向朝向圆心，带走 $-2\pi m v(z)$。令半径趋零后，
$$
\sum_{\substack{\Re z>0\\ \epsilon<|z|<R}}m_z v(z)
=\frac1{\pi R}\int_{-\pi/2}^{\pi/2}u(Re^{i\theta})\cos\theta\,d\theta
+\frac1{2\pi}\int_{\epsilon<|t|<R}u(it)(t^{-2}-R^{-2})\,dt+O_{F,\epsilon}(1).
$$
外圆上 $v=0$ 且法导数为 $-2R^{-2}\cos\theta$。虚轴上 $v=0$ 且法导数为 $-(t^{-2}-R^{-2})$。内圆的 $u,\nabla u$ 有界，$v$ 及其法导数受固定 $\epsilon$ 控制，故其贡献对 $R$ 有界。若虚轴有零点，挖小半圆后令半径 $r$ 趋零。该处 $v=O(r)$、法导数有界、$u=O(1+|\log r|)$、$\nabla u=O(1/r)$，弧积分趋零，虚轴对数奇点可积。

由 $u$ 上界、$\cos\theta\ge0$ 和 $t^{-2}-R^{-2}\ge0$，外圆项有界，虚轴项至多 $(2\pi)^{-1}\log R+O_{F,\epsilon}(1)$。左边取所需正零点的子和，$s_j=(j+(-1)^j/4)/\rho$ 给
$$
\sum_{\epsilon<s_j<R}\left(\frac1{s_j}-\frac{s_j}{R^2}\right)
=\rho\log R+O_{\rho,\epsilon}(1).
$$
第一项逐项用 $\rho/j$ 逼近，差以常数乘 $j^{-2}$ 控制，计数为 $\rho R+O(1)$。第二项在 $s_j<R$ 时总和为 $O_\rho(1)$。比较两端并令 $R\to\infty$，必有 $\rho\le1/(2\pi)$。因此在严格超临界域，所有有限范数壳零化函数均有 $F(0)=0$，一次目标零缺口。
