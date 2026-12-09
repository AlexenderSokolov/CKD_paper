# A-L2.3 附页｜复相位的有限窗常数

作者 @quartz。原问题 SHA-256 为 545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5。有限集合已完整保留实际物理目标。设其归一化有限测度为 \(\widehat\mu=\mu|_\Lambda/P\)，所有保留原子互异，模 1 最小间距至少 \(d_0>0\)。

## 同一窗口的两种下界

设 \(x_k=-k\cdot\alpha\bmod1\)、\(a_k=p_k u(\zeta_k)/P\)；起点可为任意整数 \(t\ge0\)。窗能量
$$
\sum_{n=t}^{t+m-1}|\langle u,e_n\rangle_{\widehat\mu}|^2
=\sum_{n=t}^{t+m-1}\Big|\sum_k a_k e^{2\pi i n x_k}\Big|^2
$$
的对角为 \(m\sum_k|a_k|^2\)。对初等几何和，单个非对角和的模至多 \(1/(2d_0)\)，而 \(\sum_{k\ne l}|a_k||a_l|\le (|\Lambda|-1)\sum_k|a_k|^2\)。故 \(m\ge(|\Lambda|-1)/d_0\) 即得 \(m\sum_k|a_k|^2/2\) 下界。

[Montgomery–Vaughan，《The Large Sieve》§2 Lemma 2，式 (2.1) 与 (2.5)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf) 的模 1 Hilbert 不等式对互异模 1 的点与任意复系数给
$$
\left|\sum_{k\ne l}b_k\bar b_l\,\csc(\pi(x_k-x_l))\right|
\le d_0^{-1}\sum_k|b_k|^2.
$$
在有限窗展开时，非对角几何和可写为
$$
\sum_{n=t}^{t+m-1}e^{2\pi i n x}
=\frac{e^{2\pi i(t+m-1/2)x}-e^{2\pi i(t-1/2)x}}{2i}\csc(\pi x).
$$
两端各把单位复相位乘到 \(a_k\) 上，模平方和保持不变。分别应用不等式后，两端各有因子 \(1/2\)，故窗的非对角误差至多 \(d_0^{-1}\sum|a_k|^2\)。于是 \(m=\lceil2/d_0\rceil\) 给相同 \(m\sum|a_k|^2/2\) 下界。两个界都对全部起点一致。与 [已审单频稿 §5](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) 使用的是同一圆周不等式；二维格索引只负责产生圆周点，窗口证明只使用这组点的实际间距。

## 到真实可见误差的接口

\(\sum |a_k|^2\ge (p_-/P)\|u\|_{\widehat\mu}^2\)，故两种窗口都给 \(mp_-/(2P)\) 的 Gram 下界。设一窗的平方能量损失为 \(\Delta\)。每步起始方向的配对至多 \((1+\sqrt{j-1})\sqrt{\Delta}\)，平方和至多 \(2m^2\Delta\)。用 \(P\le1\)，每窗范数因子至多 \(e^{-p_-/(8m)}\)。不足一窗的正交投影也收缩。于是完整 \(N\) 步至多 \(e^{-(p_-/(8m))\lfloor N/m\rfloor}\)；当 \(N\ge2m\)，进一步至多 \(e^{-Np_-/(16m^2)}\)。初态目标能量使用有限谱归一化的 \(V/\sqrt P\)，无限尾另依实际谱质量处理。

在盒或总阶数截断中，初等窗含 \(|\Lambda|-1=O(K^2)\) 因子。质量阈值截断的 \(\Lambda\) 包在半径 \(L\) 的盒内，两种窗长分别为 \(O(L^{\sigma+2})\) 与 \(O(L^\sigma)\)。保持式 (2) 的逐行尾界时，初等窗也能给 \(O(L^{4\sigma+5}\log N/N)\) 的平方包络；主稿用后一窗减少四个 \(L\) 的因子。比较使用同一保留谱、目标和真投影更新。
