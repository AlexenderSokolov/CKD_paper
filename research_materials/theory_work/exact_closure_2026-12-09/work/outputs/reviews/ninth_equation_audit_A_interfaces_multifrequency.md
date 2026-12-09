# A-L2.4 固定有限多频的物理谱、全整数包络与 B2 接口

**PASS。** 冻结任务卡第 11 节的实物理谱像、共振类质量、全 $N$ 可见平方 HS 界、固定有效实例的可认证充分整数、三个回退和 B2 交付字段均成立。适用于每个固定有限频数，常数按频数与实际参数取值。无数学阻断。

原题 SHA-256 `660267368e1b5c6a7d2c2944fb7052fb4927cdd9ef924155b068161fa5b62147`。作者 `chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6`。审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`，与作者独立。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`。冻结注册表 SHA-256 为 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节

- [A_L2_MULTIFREQUENCY.md](../theory/A_L2_MULTIFREQUENCY.md)，SHA-256 `09569bcbd411e02f63b76c7d1271a9cf73096bf330a1ce8c1037d8201b393f6f`
- [A_to_B2_interface.md](../checks/A_to_B2_interface.md)，SHA-256 `563966b98c73649e51a4325cb6df61e9f55dd5ea12f38cbdb7be5bab0f594851`
- [A_L2_ARITHMETIC.md](../theory/A_L2_ARITHMETIC.md)，SHA-256 `919dee1c66f60ec06426691d5e96cddcde662054f839bb4de0e83d6b8a471314`
- [A_L2_RESONANCE.md](../theory/A_L2_RESONANCE.md)，SHA-256 `58cb3451f1a096152dad582b30ca869aa0091e976d0ff0a931584620ea6e6e76`
- [A_L2_SHARPNESS.md](../theory/A_L2_SHARPNESS.md)，SHA-256 `b52b5e9b41c6aa575d182622773f0230475def8ead7050829c7b458f9ca301d5`
- [L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md)，SHA-256 `eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645`
- [B2.md](../theory/B2.md)，SHA-256 `9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c`
- [B_CONSERVING_MULTIFREQUENCY.md](../theory/B_CONSERVING_MULTIFREQUENCY.md)，SHA-256 `ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c`
- [B_RESONANT_HAAR_MERGE.md](../theory/B_RESONANT_HAAR_MERGE.md)，SHA-256 `0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2`

另核验冻结 [单频与 Hardy 接口](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) SHA-256 `475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2`，冻结 [A1](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) SHA-256 `f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a`。上述冻结输入列于正文，机器证据 map 使用 `outputs/` 中的受审文件。

## 物理谱与有效输入

实际轨道张成在白化坐标上由等距伴随算子保持，有有限维正交旋转、静态及可能的负一分量。负一初态可合成一个符号坐标，在整数访问时 $\sin(\pi n)=0$。归一化 Gram 利用定范数，消去常值分量的平方范数，留下各 $e^{-r_i^2+r_i^2\cos}$ 的乘积。正 Laurent 展开给 Bessel 乘积质量且总和为 1。真实标签的静态项仍为 $e^{-R^2/2}Dc$，每个正负模的系数由 $D(a_i\pm i b_i)$ 产生，符号项的两半在阶二角色合并。

重合角色由 $k-k'\in\mathcal L$ 严格判别。完整质量是整个陪集的正项和，目标分子按有限支撑相加，可以抵消。用等比 Cesàro 多项式逼近每个原子指示函数，支配界 1 保证 $L^2$ 收敛，从 Gram 等距得到满射。每个物理输出行在所有 $e_n$ 上的配对等于真实归一化标签，故谱像唯一为 $\bar v/\bar p$。模型是奇异概率测度，可直接使用冻结 Hardy 系数尾等距。实际可见平方 HS 加上静态正交缺口才得到完整平方 HS。

有限商类可从有效格点枚举、精确成员比较和统一盒外阶乘尾得到任意窄质量区间。任取正代表项就有分母正下界。非重合有限频距可经外向精度认证。有效实输入和精确关系接口给每个固定 $N$ 的真实 Gram、标签及能量证书。真实可见尾趋零保证精度与前缀交错搜索最终严格达某个正容差。该充分整数搜索覆盖无共同多项式小除数常数的固定轨道；对先验证书另可调用有效 (WA) 或质量阈值。数学定性结论适用于缺少指定计算表示的固定轨道。

## 窗口、无限尾及共同常数

对任意有限集完整保留物理支撑，两个 Cauchy 分子相同。差为 $-F_\Lambda V_\mu\mathbf1_{\Lambda^c}$，其 Hardy 范数由 $\|F_\Lambda\|_\infty\sqrt\tau$ 控制。有限分母实部至少 $P/2$，按候选原子是否近于半弦距估计该原子或其余原子，得 $\|F_\Lambda\|_\infty\le H_f(1+d^{-1})$。有限模型的初始范数为 $V/\sqrt P$。

三角权等于两个长度 $b=\lceil2/d\rceil$ 的方窗卷积除以 $b$，对角 Fourier 质量为 $b$，非对角至多 $1/(4b\|\Delta\theta\|^2)$。按每个半圆的序位 $jd$ 求和，固定行的绝对非对角和至多 $1/(bd^2)$。故窗口下界至少 $M\sum|a_\gamma|^2/4$，其中 $M=2b-1$，同时 $0\le w_s\le1$ 允许换成未加权的真实窗。归一测度的坐标转换再引入 $p_-/P\ge p_-$。第 $s$ 步和起始向量的配对至多 $(1+\sqrt{s-1})\sqrt\Delta$，求和至多 $2M^2\Delta$，故每窗范数因子至多 $e^{-p_-/(16M)}$。任意窗起点的复相位不改估计，未满一窗继续收缩。整周期根单位正交给更强的 $q p_-$ 静态下界，范数因子是 $e^{-p_-/(4q)}$。

质量阈值用原盒代表求完整商类最小距离，实际比较对象为完整总质量。被删类内任一原格点质量低于 $2u_N$，盒外纯类也满足。坐标出盒与每行中央删项、两侧几何尾相加，得 $\tau\le2[4(m-1)+(2L+1)^{m-1}(2J_0+3)]u_N$。目标类的质量下界 $p_{\rm tar}$ 给 $H_f^2/V^2\le(2m+1)/p_{\rm tar}$。代入 $u_N=32M^2 n/N$ 与 $\lfloor N/M\rfloor\ge N/(2M)$，有限窗项低至 $e^{-n}$，平方合并得到式 (3)。$L=O(\log N/\log\log N)$、$M=O(L^\sigma)$、行数 $O(L^{m-1})$ 给指数 $4\sigma+m-1$，小 $N$ 由 $V$ 控制。族统一需共享振幅、频距和初能量等相应常数。

## 回退与 B2 直接代入

单频 $\sqrt2-1$ 的实际相邻对半径平方为 2，Bessel 质量为 $e^{-2}I_{|k|}(2)$，目标只含两个一次模。A1 两个真实标量块各自守恒，半径均为 1，正负两个给定根式无非平凡关系，全盒式和阈值的 $4\sigma+1$ 退回两频已审尺度。$(1/3,1/4)$ 的复相位投射 $4k_1+3k_2\bmod 12$ 确实覆盖 12 类，正交窗为 12。另检查了非饱和格 $\mathbb Z(-2,2)$ 的自由角色与奇偶扭结。在固定 $j=k_1+k_2$ 上，两个 Bessel 序列的卷积总和为 $I_{|j|}(4)$，以 $(-1)^{k_2}$ 加权的卷积为 $\mathbf1_{j=0}$，这给表中两种完整质量。奇偶距离最小化即 $\frac12\|2a\omega\|$，加上同一自由指标异奇偶的距离 $1/2$，$K\ge1$ 时后者不改变全局最小值。整模 12 与扭结陪集核对另作整数复算。

将负指数的归一化系数反索引、乘 $e^{R^2/2}$ 得 B2 的正指数物理标签。守恒核的商 Fourier 系数为 $e^X\bar p_\gamma$，Haar 分母使用零角色。真实因果行仍按原 $q_{ts}$ 的前缀求和归一。A 的 $N$ 计真实标签和更新，B2 的末槽使用 $T-1$ 条旧标签，具体深度递推由 B2 合同给定。
