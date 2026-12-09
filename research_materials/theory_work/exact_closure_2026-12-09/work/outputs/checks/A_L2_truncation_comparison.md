# A-L2.3 附页｜盒、总阶数与质量阈值

作者 @quartz。原问题 SHA-256 为 545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5。共同参数、物理支撑、算术常数定义见 [正文](../theory/A_L2_SHARPNESS.md)。

## 截断所需的量

令 \(a=\min(1,s_-)\)、\(S=S_+\)，\(c_0=2^{-\lceil8S\rceil}\)。Bessel 的逐项比较给
\(e^{-2s_i}s_i^j/j!\le\pi_i(j)\le e^{S^2}S^j/j!\) 对 \(j\ge0\) 成立。下表中的 \(\bar\tau_K\) 可令 \(C_t=4e^{2S^2+2S}\)；所示常数只依赖冻结参数。两集合均包含 \(0,\pm e_1,\pm e_2\)（\(K\ge1\)）。

| 保留集合 | 点数与距下界 | \(p_-\) | \(\bar\tau_K\) |
| --- | --- | --- | --- |
| \([-K,K]^2\) | \((2K+1)^2\)，\(\kappa_0(2K)^{-\sigma}\) | \(c_0 a^{2K}/(K!)^2\) | \(C_t(2S)^{K+1}/(K+1)!\) |
| \(|k_1|+|k_2|\le K\) | \(1+2K(K+1)\)，\(\kappa_0(2K)^{-\sigma}\) | \(c_0 a^K/K!\) | \(C_t(2S)^{K+1}/(K+1)!\) |

盒的保留质量下界直接来自两个边缘序列。盒外是两坐标尾的并集，以阶乘平移不等式 \((K+1+j)!\ge(K+1)!j!\) 求和给出表中尾界。总阶数截断的保留质量用 \(|k_1|!\,|k_2|!\le(|k_1|+|k_2|)!\le K!\) 及 \(a^{|k_1|+|k_2|}\ge a^K\)。其尾按 \(j=|k_1|+|k_2|\) 求和，每个非负绝对值对至多 4 个符号组合。第 \(j\) 层质量至多
$$
4e^{2S^2}\sum_{i=0}^j\frac{S^i S^{j-i}}{i!(j-i)!}
=4e^{2S^2}(2S)^j/j!,
$$
再用同一阶乘平移式给表中的 \(\bar\tau_K\)。点数由第 \(j\) 层有 \(4j\) 点得到。

原盒中 \(k=(K,K)\) 给 \(p_* \le e^{2S^2}S^{2K}/(K!)^2\)。盒外 \(k=(K+1,0)\) 给 \(\tau_K\ge c_0 s_-^{K+1}/(K+1)!\)。所以盒法确实用到 \(\log p_*^{-1}=2K\log K+O(K)\) 和 \(\log\tau_K^{-1}=K\log K+O(K)\) 两种尺度。总阶数改用 \(k=(K,0)\) 比较保留最小质量，得到 \(\log p_*^{-1}=K\log K+O(K)\)。若只以同一个 \(K\) 的最低质量和整个尾配平，尾与最低质量之间仍可有 \(e^{O(K)}\) 的比值跨度。质量阈值主稿直接控制 \(\tau\) 为阈值乘行数，消除了这一比较损失。

## 两种截断的显式幂次与生效点

对盒令 \(b=2\)，对总阶数令 \(b=1\)。取 \(m(K)=\lceil (d(K)-1)/[\kappa_0(2K)^{-\sigma}]\rceil\)，其中 \(d(K)\) 是点数。几何和窗口可取 \(m(K)\le C_m K^{2+\sigma}\)，例如 \(C_m=1+9\kappa_0^{-1}2^\sigma\)。令 \(c_e=c_0/(16C_m^2)\)。对于 \(N\ge2m(K)\)，由[窗口附页](A_L2_window_constants.md)、主稿的 \(H/V\) 界及盘内乘子，
$$
\frac{D_N^2}{V^2}\le
\frac{2}{p_{\rm sup}}\exp\!\left(-2c_e N\frac{a^{bK}}{(K!)^b K^{4+2\sigma}}\right)
+\frac{40\kappa_0^{-2}2^{2\sigma}}{p_{\rm sup}}K^{2\sigma}\bar\tau_K.
\tag{A}
$$
任给 \(0<\eta<1/b\)，取 \(v=1/b-\eta/2\)、\(g=1-bv=b\eta/2>0\)，设 \(X=\log N,\ Y=\log X,\ K=\lfloor vX/Y\rfloor\)。下面列出选整数 \(N_\eta\) 的充分条件，在该点让它们严格成立即可：
$$
Y\ge e,\quad vX/Y\ge1,\quad
bv|\log a|/Y\le g/4,\quad ((5+2\sigma)Y+|\log c_e|)/X\le g/2,
$$
$$
(\log(2C_m)+(2+\sigma)Y)/X\le1,\qquad
v(\log Y-\log v+1+\log(2S))/Y\le\eta/4,\qquad
2\sigma Y/X\le\eta/4.
$$
除 \(vX/Y\) 单调增长和 \(Y\) 单调增长两项外，其余左端均在 \(Y\ge e\) 上递减至零，故二次幂上的严格比较搜索终止，之后各条件持续成立。\(K!\le K^K\) 与 \(K\le vX/Y\) 给 (A) 的半指数至少 \(X\)；第三组的窗长比较确保 \(N\ge2m(K)\)。对尾项取 \(k=K+1>vX/Y\)，用 \(k!\ge(k/e)^k\)、\(\log k\ge Y-\log Y+\log v\)。于是
$$
K^{2\sigma}\bar\tau_K\le C_t
\exp\!\left[-vX+vX(\log Y-\log v+1+\log(2S))/Y+2\sigma Y\right]
\le C_t N^{-1/b+\eta}.
$$
故显式的 \(C_\eta\) 可取 \(2/p_{\rm sup}+40\kappa_0^{-2}2^{2\sigma}C_t/p_{\rm sup}\)，\(N_\eta\) 按上式搜索。可见 \(\eta\downarrow0\) 时，生效点因有限窗的 \(g\) 和尾指数的 \(\eta/4\) 收紧而增长。总阶数法严格改善盒法的幂次，主稿质量阈值法进一步取得式 (1) 的 \(N^{-1}\) 乘显式对数因子。小 \(N\) 的包络均以 1 截住 \(D_N^2/V^2\)。
