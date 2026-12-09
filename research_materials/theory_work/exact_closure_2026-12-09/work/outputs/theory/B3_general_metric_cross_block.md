# B3.3｜不等强度双频的跨块高频尾

作者 ID `chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5`。本稿在同一 B3.3 两父题内，扩大前一高频稿的双频跨块正例。实际两平面各自等距，但强度可以不等。只要交叉块与两个圆平面的复结构相容（保角，或反转一边取向后保角），便能在真实总次数块上证明高频强迫平方可积。它涵盖真正非守恒的度量。其余跨块度量的联合尾仍待证明。

| 入口 | 实测版本 |
| --- | --- |
| 工作树 HEAD | `da55a1387b638aecd6501b41c5520513ee90014c` |
| [主入口](B3.md) | `a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac` |
| [重绑后的高频稿](B3_general_metric_resolvent_high_frequency.md) | `b073434c30a6fa31bc51d573bfb19a17f68f1914e5164054ead409774fd088c3` |
| [一般度量强迫稿](B3_matchedrow_general_metric_forcing.md) | `9c500ed74c3003530221df244bd90d98528c7541b91af312d45d18e686750f3f` |
| [固定点残差稳定稿](B3_matchedrow_residual_stability.md) | `004f45ef46a3caa992dd04673ce3b791a1877f1d82e09f8223b2a34a0b5e9b96` |
| B3.3-universal 原题，[冻结账本模板](../../templates/CLOSURE_LEDGER.json) | `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1` |
| B3.3-paths 原题，同一模板 | `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4` |

## 1. 固定真实系统与实际总次数

实值 AR(2) 的两个活动旋转平面在守恒坐标下写成 $v_j(\theta_j)=(\cos\theta_j,\sin\theta_j)$，已把非零初态振幅吸收进实际度量。两个频率与常数 1 有理无关，真实闭包是整张二环面，且满足前一高频稿的有效小除数条件。相位原点可固定任选。若额外有静态白化分量，要求其在实际度量下与两活动平面正交。因此常值标签只增加总次数 0。无其他活动分量。

下面的度量是在上述真实两平面坐标中给定，随后拉回真实相邻状态。两个对角块为 $aI_2,bI_2$，$a,b>0$。交叉块为 $cR$，$R$ 是二维正交矩阵，$0\le c<\sqrt{ab}$。通过第二平面的固定相位平移，或先反转其相位取向，可吸收 $R$。该变换只带来已固定的相位或频率符号，保留同一真实白化核、物理读出和标签。以下取 $c>0$，$c=0$ 已由分块结果覆盖。去掉静态常数后，实际核为
$$
K_*(\theta,\varphi)=\exp\left(
a\cos(\theta_1-\varphi_1)+b\cos(\theta_2-\varphi_2)
+c\cos(\theta_1-\varphi_2)+c\cos(\theta_2-\varphi_1)\right).
$$
当两个独立频率不同且 $c>0$ 时，实际度量不沿动力学守恒。核在两相位同时加同一个角度的作用下不变，实际自核、Haar 行分母和理想算子的对角权重也不变。物理读出只有总次数 $q=\pm1$（以及可能的直流 $q=0$），故无需在所有总次数上取得同一正下界。

作为固定实例，取 $x_{1,t}=\cos(2\pi(\sqrt2-1)(t-1))$、$x_{2,t}=\cos(2\pi(\sqrt3-1)(t-1))$，$A_1$ 取这两个余弦乘 2 的对角阵，$A_2=-I$，$x_0$ 由同一公式在 $t=0$ 给出。实际度量在两平面坐标取 $a=0.18,b=3.4,c=0.4,R=I_2$，拉回相邻状态，输出用真实 $y_t=x_{t+1}$。正定性来自 $c^2<ab$。频率的小除数可由 $\mathbb Q(\sqrt2,\sqrt3)$ 的代数范数给出多项式下界，见[冻结双频 A1 §5](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md)。

## 2. 不等强度的固定总次数矩阵

固定总次数 $q$。角色参数化为 $(j,q-j)$，查询与来源的 Fourier Gram 是
$$
K^{(q)}_{jk}=\sum_{\ell\in\mathbb Z}I_{j-\ell}(a)I_{q-k-\ell}(b)I_\ell(c)I_{k-j+\ell}(c).
$$
取 $D_j=I_j(a)I_{q-j}(b)$。令 $T^{(q)}=D^{-1/2}K^{(q)}D^{-1/2}$。下面证明这个实际算子的带权逆可用于物理初值。

**非对角界。** 先令 $q=0$，在每一求和项写 $u=\ell,\ v=k-j+\ell,\ x=j-\ell$。除 $I_u(c)I_v(c)$ 外的归一化系数是
$$
\frac{I_x(a) I_{x+u+v}(b)}
{\sqrt{I_{x+u}(a)I_{x+u}(b)I_{x+v}(a)I_{x+v}(b)}}.
\tag{1}
$$
设 $A=\sqrt{ab}$、$R_0=\sqrt{b/a}$、$R_*=\max(R_0,R_0^{-1})$。用 $I_n(s)\asymp_s(s/2)^{|n|}/|n|!$，(1) 的领先项等于等强度 $A$ 的对应比乘 $R_0^{|x+u+v|-|x|}$，附加因子至多 $R_*^{|u+v|}$。具体有三种控制。

1. 当 $u,v$ 同号，对 $a_0=\min(A,2)$，双边序列 $(a_0/2)^{|n|}/|n|!$ 对数凹。等强度的比至多 1。由 $a_0$ 换回 $A$，幂次差至多 $2\min(|u|,|v|)$，因此只增加一项指数因子。它与 $R_*^{|u+v|}$ 一起被 $I_u(c)I_v(c)$ 的阶乘尾吸收。
2. 当 $u,v$ 异号，交换和反号可令 $u=p\ge m=-v\ge0$。在 $x\ge m$ 处，阶乘比至多 $\binom{p+m}{m}$，没有 $A$ 的剩余幂，故仍由 $I_p(c)I_m(c)$ 的阶乘尾吸收。
3. 对第二种符号的剩余区间，使用前一高频稿的两个区段计算。可将 $x$ 换成 $m-p-x$ 而不改等强度比。当 $0\le x<m$，令 $d=m-x$、$P=p-d$、$M=m-d$，该等强度领先项连同两个 $c$ 因子至多 $(c/A)^{2d}c^{P+M}/(P!M!)$。当两个等价 $x$ 均负，取 $P=-x$、$M=x+p-m$，同量至多 $(c/A)^{2m}(c/2)^{P+M}/(P!M!)$。这两种情况下 $|u+v|=P+M$，所以 $R_*^{|u+v|}$ 仍可归入阶乘因子。共同大阶由 $c/A<1$ 处理。

因此存在 $\eta>0$ 使每一项由 $C e^{-\eta(|u|+|v|)}$ 支配。对任意固定 $q\ne0$，相比 $q=0$ 只多因子
$$
\frac{I_{q-k-\ell}(b)}{I_{k+\ell}(b)}
\left(\frac{I_j(b) I_k(b)}{I_{q-j}(b) I_{q-k}(b)}\right)^{1/2}.
$$
若 $|j|$ 大于 $2(|u|+|v|+|q|+1)$，其中移位前的三个阶数绝对值可比并来自同一符号，固定阶移位的幂次恰抵消，因子有界。其余情形三个阶数都为 $O(1+|u|+|v|+|q|)$，移位只增加该量的一个固定多项式。故缩小 $\eta$ 后仍指数有界。按 $\ell$ 求和且 $v-u=k-j$，得到行列的统一指数和。

**实际 Toeplitz 极限。** 固定 $k-j=l$，令 $j\to+\infty$。由 Bessel 固定阶移位的渐近，第 $\ell$ 项归一化的 $a,b$ 比趋于 $R_0^{2\ell+l}$；$j\to-\infty$ 时趋于其倒数。两端求和相同（$\ell$ 换成 $-\ell-l$）。因此
$$
\lim_{j\to\pm\infty}T^{(q)}_{j,j+l}
 =\sum_{\ell\in\mathbb Z} (R_0^\ell I_\ell(c))(R_0^{\ell+l}I_{\ell+l}(c)).
$$
对应双边 Toeplitz 符号是
$$
\left|\sum_{\ell\in\mathbb Z}R_0^\ell I_\ell(c)e^{i\ell\theta}\right|^2
  =\exp(c(R_0+R_0^{-1})\cos\theta).
$$
其最小值严格正。指数非对角界使 $T^{(q)}$ 与该 Toeplitz 算子之差紧。逐个角色 $(j,q-j)$ 都能由实际白化状态的有限阶 Fock 向量读出，对合成向量逐角色配对排除核，故 $T^{(q)}$ 正可逆。指数共轭 $e^{\gamma|j|}$ 的算子范数扰动随 $\gamma\downarrow0$ 趋零，因此在固定小的指数权重上仍有逆。

## 3. 真实初值、高频积分与下一个缺口

归一化权重在两相位的共同平移下不变，因此物理初值和理想生成算子始终保持在 $q=\pm1$ 和可能的 $q=0$。在每个这些固定总次数块，$\widehat{d_Gy}(j,q-j)$ 由完整查询 Fourier 阶乘尾支配。除以 $\sqrt{D_j}$ 后仍具有任意固定指数加权的平方可和尾。再用 §2 的加权逆，得到某个小指数权重下的真实有限角截断。$D_j^{-1/2}$ 在 $|j|\le K$ 至多增长 $e^{C K\log(K+2)}$。故沿[重绑高频稿 §4](B3_general_metric_resolvent_high_frequency.md) 的谱投影分解，初始物理目标的半阶源向量低谱尾至多 $C\exp[-c\log(1/\epsilon)/\log\log(1/\epsilon)]$。有效小除数下，真实层 resolvent 强迫因而满足
$$
B(v)\le C|v|^{-1/2}\exp[-c'\log|v|/\log\log|v|]
$$
对充分大 $|v|$ 成立。平方可积性使 Duhamel 末槽项对 $L$ 一致趋零。真实固定点残差由[残差稳定稿](B3_matchedrow_residual_stability.md)控制，理想点值趋零，所以同一系统的任意 $T,L\to\infty$ 恢复真实标签。所有已注册的对数路径及正幂路径含边界均在此内。

若实际交叉块同时有非零保角和反保角分量，总次数一般不再保持。例如交叉核同时含 $c\cos(\theta_1-\varphi_2)$ 与 $d\cos(\theta_1+\varphi_2)$，$c,d>0$，并配合对称的另一块和足够大的正对角。取第一个对角因子的一阶项，再各取两个交叉因子第 $n$ 阶的正指数项，则实际未归一 Gram 在任意高的查询角色 $(2n+1,0)$ 与物理来源角色 $(1,0)$ 间有严格正系数。故不能将前段的固定总次数范围直接套到这类度量。首个仍缺的真目标界是：对这些被实际标签激发的高角色簇，求得 $\mathscr A^{-1/2}f_0$ 的低谱投影尾，或直接控制相应的复层频率积分。此处的 Gram 耦合是结构事实，任意联合路径的物理反例仍未得到。

## 4. 复算

原高频稿只修正主入口的摘要字段。嵌入的单椭圆、商角色压缩和双频簇检查已实跑，另以含实际 DC–振荡交叉项的数值矩阵独立核验核分离、算子共轭与第 0、1、3 层，均通过。以下命令核验不等强度的实际 Toeplitz 极限，覆盖总次数 $0,\pm1$ 及 Fourier 轴的两个方向。有限数值只用于独立诊断，解析估计给任意深度的证明。本稿待独立复核。

```powershell
@'
import numpy as np
from scipy.special import gammaln, logsumexp
def logB(n,t):
    n=np.abs(np.asarray(n))
    return n*np.log(t/2)-gammaln(n+1)+logsumexp(
        np.stack([j*np.log(t*t/4)-gammaln(j+1)+gammaln(n+1)-gammaln(n+j+1)
                  for j in range(32)]),axis=0)
def col(j,k,q,a,b,c):
    r=np.arange(-90,91)
    s=k-j+r
    terms=logB(j-r,a)+logB(q-k-r,b)+logB(r,c)+logB(s,c)
    D=.5*(logB(j,a)+logB(q-j,b)+logB(k,a)+logB(q-k,b))
    return np.exp(logsumexp(terms)-D)
a,b,c=.18,3.4,.4
eff=c*(np.sqrt(b/a)+np.sqrt(a/b))
peak=0
for q in (0,1,-1):
    for J in (-800,800):
        for ell in range(-3,4):
            peak=max(peak,abs(col(J,J+ell,q,a,b,c)-np.exp(logB(ell,eff))))
assert peak<.016,peak
print("PASS: 42 unequal-scale fixed-charge Toeplitz checks; max error",format(peak,'.8g'))
'@ | python -B -
```
