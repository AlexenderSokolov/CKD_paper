# 固定物理 Hardy 尾的纯 \(1/N\) 端点反例复核

审查者 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6，角色 equation_audit。受审两稿作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。审查者未参与本证明。实际 HEAD 为 da55a1387b638aecd6501b41c5520513ee90014c；注册表 SHA-256 为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740。

**子结论 PASS。** 在固定真实单频及固定真实 A1 两频上，存在各自的无界严格递增整数列，$D_N^2\ge cN^{-1}(\log N/\log\log N)^2$。两例均排除固定轨道及包含它的已指定同算术常数族的全整数纯 $O(1/N)$。A2.3-pointwise、A2.3-uniform、A-L2.3 的匹配尺度合同仍为部分完成。本回执只签端点反例与该子序列下界。

## 真实复方向、物理极点和 Pell 逼近

单频采用实际 $G=I_4$、$A_1=0$、$A_2=R_{4\pi\alpha_1}$，$x_t=R_{2\pi t\alpha_1}e_1$。标签为 $x_{t+1}$；以 $n=t-1$ 编号，归一化标签的第一坐标加 $i$ 倍第二坐标是 $e^{-1}\zeta_{e_1}^{n+2}$。两个实输出的 Hardy 系数为实数，因为实际标签序列和对称实际 Gram 的 Cauchy 分母 Taylor 系数均为实数。故合成系数的模平方等于两行平方和，未选取任意谱试探目标。两频采用冻结 A1 的实际两块守恒度量，第一坐标的实递推为 $x_{t+1}=2c x_t-x_{t-1}$、$x_0=0,x_1=1$，其中 $c=\cos(2\pi\alpha_1)$。归一化标签生成函数恰为 $e^{-1}(2c-z)/(1-2cz+z^2)$，其系数尾平方受总可见 HS 尾控制。

按 $A(z)=\sum p_k/(1-z\bar\zeta_k)$，两个生成函数的 $(1-z\zeta_{e_1})^{-1}$ 都在 $\xi_0=\bar\zeta_{e_1}=\zeta_{-e_1}$ 出现极点。两频分子在该点的值为 $\zeta_{e_1}$，其余因子为 $1-\bar\zeta_{e_1}^2\ne0$，故简单极点的留数非零。故应接近实际原子 $e=-e_1$。取 $m+q\sqrt2=(1+\sqrt2)^n$，则 $m^2-2q^2=(-1)^n$，$|q\sqrt2-m|=(m+q\sqrt2)^{-1}$。$q\alpha_1=q(\sqrt2-1)$ 的最近整数为 $m-q$（大 $q$），故 $\ell=e+qe_1$ 的原子 $\xi$ 到 $\xi_0$ 弦距 $d\asymp q^{-1}$。$\ell=(q-1)e_1$ 的正质量为 $p$，与物理极点不同；这在两个固定系统都成立。

## 背景、径向尺度和完整谱误差

定义 $H$ 为原谱在 $\|k\|_\infty\le2q$ 中去掉 $\ell$ 的 Cauchy 贡献，于 $\xi$ 评价。小盒 $J=\lfloor\log q\rfloor$ 内避开 $e$ 后，由固定小除数及 $\|q\alpha_1\|\asymp q^{-1}$，$\|(\ell-k)\cdot\alpha\|\ge\|(e-k)\cdot\alpha\|/2$ 对充分大 $q$ 成立。用阶乘质量的多项式矩即得小盒背景一致有界。中环域内从 $\ell$ 的差索引范数至多 $3q$，以 $q^\sigma$ 乘 $e^{-cJ\log J}$ 的尾趋零。故 $H=p_e/(1-\xi\bar\xi_0)+O(1)$、$|H|\asymp d^{-1}$。每个实圆非碰撞项的 Cauchy 实部恰为 $1/2$，所以 $\Re H=(1-p-\tau_{2q})/2\in[1/4,1/2]$。分子的简单极点另给 $|B_*|=|B(\xi)|\asymp d^{-1}$。由 Bessel 首项和正级数上界，$p\asymp s^{q-1}/(q-1)!$，且 $\tau_{2q}/p\le C s^{q+2}(q-1)!/(2q+1)!$，衰减快于任意逆幂。

取 $h=p/H$ 后有 $\Re h=p\Re H/|H|^2\asymp pd^2$、$|h|\lesssim pd$，所以
$$
\Delta=|1+h|-1=\frac{2\Re h+|h|^2}{1+|1+h|}\asymp pd^2>0 .
$$
这里 $|h|^2=O(p^2d^2)$，尺度由正实部的倒数而非 $|h|$ 决定。取 $r=1-\Delta<1$、$v=(1+h)/|1+h|$，相位修正后有 $rv/(1+h)=r/(1+\Delta)=\lambda\in(0,1)$。直接分式化简得模型 (4)；其极点方向是 $\xi v$。

小弧 $|t|\le\sqrt\Delta$ 上，$\Delta+|v-1|+|e^{it}-1|=O(\sqrt\Delta)$，因为 $|h|=O(pd)$。背景截断盒内的非碰撞分母原先至少为 $cq^{-\sigma}$，小弧扰动 $o(q^{-\sigma})$，逐项分式相减误差为 $O(\sqrt\Delta q^{2\sigma})$。完整谱盒外尾始终在内半径 $r$ 上评价，分母模至少 $\Delta$，所以误差不超过 $\tau_{2q}/\Delta$。分子在该弧内的导数为 $O(d^{-2})$，因此 $\delta B=O(\sqrt\Delta q^2)$。完整 $A$ 的实部至少 $1/2$，模型分母的实部至少 $1/4$，两边分式相减给式 (5)，其三项均趋零。全圆径向收缩给 $\|G\|_2\le V$，模型以同一正实部界给 $\|R\|_2=O(q)$。这一步没有用稠密谱的边界逐项展开。

## 高通配对式 (6) 与整数

取 $\Psi(w)=w^N\Delta^2(1-rw)^{-2}$。次数 $N+k$ 的系数为 $\Delta^2(k+1)r^k$，均实。全圆 $L^1$ 范数为 $\Delta^2/(1-r^2)\le\Delta$，平方 $L^2$ 范数为 $\Delta^4(1+r^2)/(1-r^2)^3\le2\Delta$。补弧上 $|1-re^{it}|^2=(1-r)^2+2r(1-\cos t)\gtrsim t^2$，故补弧 $L^2$ 范数为 $O(\Delta^{5/4})$。合起来 $|\langle G-R,\Psi\rangle|=o(\Delta)+O(q\Delta^{5/4})=o(\Delta)$，且界与 $N$ 无关。

内积对第一变量线性。$N\ge1$ 消去模型常数项，几何尾的逐系数配对恰为
$$
-\frac{B_*p}{H^2(1+h)}\,\Delta^2\lambda^N
 \sum_{k\ge0}(k+1)(r\lambda)^k
=-\frac{B_*p}{H^2(1+h)}
 \frac{\Delta^2\lambda^N}{(1-r\lambda)^2}.
$$
核对 $1-r\lambda=(3\Delta-\Delta^2)/(1+\Delta)$。小 $\Delta$ 时 $\log\lambda\ge-3\Delta$，故所有整数 $1\le N\le1/\Delta$ 都有 $\lambda^N\ge e^{-3}$。模型配对的模 $\gtrsim pd$，而 $o(\Delta)=o(pd)$；Cauchy–Schwarz 于是给实际高阶尾平方 $\gtrsim p^2d^2/\Delta\asymp p$。径向缩放只把第 $n$ 个真系数乘 $r^n$ 及单位相位，故该下界传给原 $D_N^2$。

取 $N_q=\lfloor1/\Delta\rfloor$，大 $q$ 时 $N_q\Delta\in[1/2,1]$，故 $N_qD_{N_q}^2\gtrsim d^{-2}\asymp q^2$。由质量的阶乘上下界，$\log N_q=(q-1)\log(q-1)+O(q)$。它趋无穷，可取严格递增子列。如以有效整数代替精确取整，取外向上界 $\bar\Delta\le(3/2)\Delta$，用 $\lfloor1/\bar\Delta\rfloor$；小 $\Delta$ 时同样满足 $N_q\Delta\in[1/3,1]$。这是正数区间细化能终止的条件。

## 父合同的范围

单频 $\alpha_1=\sqrt2-1$ 满足 $\|h\alpha_1\|\ge1/(4|h|)$，因为最近整数的二次范数非零且其共轭模小于 $4|h|$。同半径和物理能量规则下，固定实例属于共同 $(1/4,1)$ 以及更弱参数的类；结论从固定实例传到包含它的族上确界。两频实例属于已冻结的 $\mathcal P$：两个半径为 1、常值为零，度量谱在 $[1/8,2]$，读出白化范数小于 10，算术常数为 $(7^{-3},3)$。其 $V^2$ 固定且正，归一化后同样否定纯 $1/N$。这两种传递都固定目标和参数域，子序列只改变标签数。三个父题的精确对数幂、固定频率与族最坏率的匹配、以及全大整数上的同阶下界，仍需相应证明。

