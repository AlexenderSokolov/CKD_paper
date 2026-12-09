# B3.2 固定系统对数深度下界独立对抗审查

**PASS，覆盖冻结 B3.2 的同一物理系统、实际末槽的增长层比较。** 结论限于所证的短对数区间，临界等号及其他联合路径各按其原题处理。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| B3.2 | f315a7e47d942d6a695a0d4f36790910dbed31e7ca9458390f4a3b27b69951b0 |

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。实读 B 卡 §7.2，任务卡 SHA-256 a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6。旧界来自同一纯单频系统的 B0、B1；其实际冻结字节已核对。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/B3.md](../theory/B3.md) | 656887b497ec096907262a9ab4058ee625be4544db163a9345881a4ace00f0e3 |
| [outputs/theory/B2.md](../theory/B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [outputs/theory/B_METRIC_ORBIT.md](../theory/B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| [outputs/theory/B_CONSERVING_MULTIFREQUENCY.md](../theory/B_CONSERVING_MULTIFREQUENCY.md) | ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c |
| [outputs/theory/B_RESONANT_HAAR_MERGE.md](../theory/B_RESONANT_HAAR_MERGE.md) | 0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2 |
| [outputs/theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md](../theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md) | f74e8b69e278affc53b7fb931b9deebb32c3da35ad8c7a187ef416fd61247496 |
| [outputs/theory/B_PROPAGATION_FORCING.md](../theory/B_PROPAGATION_FORCING.md) | bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb |

作者选取同一固定真实 AR(2) 圆，$A_2=R_{4\pi\alpha}$、实际 $G=I_4$、$\alpha=\sqrt2-1$，因而原单位物理标签全相位常模为 $b$。这是无静态分量的真物理谐波。深度单独计数，末槽用 $T-1$ 条历史标签。故 $\|r_T^{(L)}\|\ge bq^L-R(T,L)$ 适用于每个后续前缀，无需剔除可能使标签变小的相位。

重推旧区间。对 $K_{\rm orb}>3$，$S_L(K_{\rm orb})\le K_{\rm orb}^L/(K_{\rm orb}-1)$，从 B1 得
$$
R_{\rm old}/q^L
\le [F/(K_{\rm orb}-1)]\,T^{-1/2}\exp[(a+\log K_{\rm orb})L].
$$
取 $c<1/[2(a+\log K_{\rm orb})]$，余量随全部 $T\to\infty$ 消失。等价于原卡所给的正 $c$ 与严格 $\eta$ 裕量。若取 $L_c(T)=\max(1,\lfloor c\log T\rfloor)$，在 $T\ge e^{1/c}$ 后满足所需的不等式。

改进使用同一实际前缀的有序强迫传播。每个严格下降的 $k$ 跳路径从实际三角矩阵产生，求和后由 $\mathcal H_T^k/k!$ 控制。对允许的每项，$\binom L{k+1}s^{k+1}\le(1+s)^L$，正项延拓给 $\exp(C_0\mathcal H_T/s)$，得到正文 (4)。用 $\mathcal H_T\le1+\log T$ 和 $q^{-L}=\exp(aL)$ 后，$R/q^L\le E T^{-\delta}$ 对所有 $0\le L\le c\log T$ 成立。严格 $\delta>0$ 时，取 $T\ge\max(2,\lceil(2E/b)^{1/\delta}\rceil)$，三角和反三角不等式给 $bq^L/2$ 与 $3bq^L/2$ 两端。指定整数路径的幂次为 $ac$，取整后首项与 $bq^{L_c(T)}$ 的比趋于 1。$\delta=0$ 只由该式给有界相对余量。

独立有理复算旧区间的上端小于 $23/50$。用 $\log3=2\operatorname{artanh}(1/2)$ 的前三项即够。新参数 $x=1/100$、$s=3$、$c=93/200$，$C_0\le50/49$，$\lambda<1/190$ 给 $a<1/189$，$e^{7/5}$ 的前六项给 $\log4<7/5$。代入可证 $\delta>1/200$，同时 $93/200>23/50$。这是相同实际 $G$、同频率、同物理输出和同误差的严格充分比较区间扩张。它不判定整个可达对数深度或其他深度路径。
