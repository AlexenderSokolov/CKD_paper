# B2.4 共振商群与周期余数独立对抗审查

**PASS，覆盖冻结 B 卡 §5.4 的纯周期、低维连续及混合闭包，包含一般实际度量。**

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| B2.4 | 812f9b0f9f9fb114f0a27332e8c6c84aa25caf28866e87ba1a855deba4d7a923 |

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。B 卡实读 SHA-256 a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/B2.md](../theory/B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [outputs/theory/B_METRIC_ORBIT.md](../theory/B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| [outputs/baseline/PROPAGATION_NORM_ERRATUM.md](../baseline/PROPAGATION_NORM_ERRATUM.md) | dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957 |
| [outputs/baseline/SMALL_DIVISOR_ERRATUM.md](../baseline/SMALL_DIVISOR_ERRATUM.md) | 4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb |
| [outputs/theory/B_PROPAGATION_FORCING.md](../theory/B_PROPAGATION_FORCING.md) | bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb |
| [outputs/theory/B_RESONANT_HAAR_MERGE.md](../theory/B_RESONANT_HAAR_MERGE.md) | 0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2 |
| [outputs/theory/B_CONSERVING_MULTIFREQUENCY.md](../theory/B_CONSERVING_MULTIFREQUENCY.md) | ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c |
| [outputs/reviews/seventh_equation_audit_B2_multi_2_4.json](../reviews/seventh_equation_audit_B2_multi_2_4.json) | ef445ea9b56e79b41ca3161eb546dd54915f918a02833c21af0656b92f799978 |
| [outputs/reviews/seventh_equation_audit_B2_multi_2_4.md](../reviews/seventh_equation_audit_B2_multi_2_4.md) | 3991ac46b5b9137b16daee194cf5072e35ba4a7a1cfbca9315c330fc397aaaec |

在生成元 $\alpha$ 处，$h-k\notin\Lambda$ 已足以区分两角色。反之，在全部整数迭代相等的两角色由连续性在整个闭包相等。初相位必须先计入实际状态、物理读出和二变量核各自的系数。原格核质量绝对可和，完整合并后仍有 $\bar c_0$ 作为守恒 Haar 的实际分母。物理目标系数作有限向量和，取消后只缩减目标支持。正负重合的角色只保留一个实系数。由 $k>0$ 和非平凡角色在某个相对开集上有 $\operatorname{Re}\chi<1$，可得严格 $\bar c_j<\bar c_0$，而活跃原索引给 $\bar c_j>0$。

重做模式强迫的合并。若 $b$ 是目标角色 $j$ 的代表，平移 $h\mapsto h-b$ 把一个完整纤维双射到 $g-j$。因此 $\lambda_j\bar c_g-\bar c_{g-j}$ 的漏项可在原盒外按两序列绝对尾控制，零角色准确取消。$\mathrm{ht}([h])\le\|h\|_\infty$ 允许原格加权尾作为上界。无有效小除数时可用 $\beta_g(t)\le t$ 认证每个有限前缀，较小的实际非零频距只影响充分常数。实际对角强迫保留，末槽仍只读 $T-1$ 条历史标签，$T=1$ 和 $L=0$ 的边界也成立。

一般实际 $G$ 的合并必须对查询和来源两个变量分别进行，正分母仍为真实 Haar 积分。复核 B2.3 §5–6 中按原格估计绝对尾、按商角色计数来控点值，并在前缀与 Haar 相减时精确消掉 $\Lambda$ 中的来源相位。有限周期可以直接用同一实际核的有限矩阵。对 $t=ap+r$，把分子减去 Haar 商乘分母，所有整周期项严格抵消，余下
$$
\frac{\sum_{s=1}^r q_G(\theta,\theta_s)[f(\theta_s)-(\mathcal A_Gf)(\theta)]}
     {\sum_{s=1}^t q_G(\theta,\theta_s)}.
$$
这一恒等式覆盖 $a=0$、$r=0$ 和 $p=1$。整周期只消掉 Haar 差，$D_Ay$ 仍在实际层递推中。

另取真实 AR(2) $(A_1,A_2)=(0,-1)$、$z_1=(1,0)$ 和非守恒实际 $G=(\log2)\operatorname{diag}(2,1)$ 作有理复算。实际轨道周期 4，$q_G$ 为 2 的整数幂。对全部四个查询相位、$t=1,\dots,13$，核对分母、标签分子和周期余数；再按严格过去标签头核对四层实际预测与残差递推。具体 $t=6$，实际分母为 3，有限前缀标签商为 $-7/12$，Haar 标签商为 $-3/7$，周期余数给两者之差 $-13/84$。实际第一层误差为 $-3/4$，与理想第一层的差为 $-5/28$，恰含对角贡献 $-1/3$。

两个混合圆的真实伴随构造保持相邻两槽，每圆贡献白化能量 2。周期 12 例对应 $4h_1+3h_2\bmod12$。低维连续例的 $(2,-1)$ 关系是原始向量，混合例关系是 $(2,-2)$，不能饱和为 $(1,-1)$。混合例的自由指数为 $h_1+h_2$，扭结指数为 $h_2\bmod2$。这些实际频率与核适用同一完整角色公式。

在作者的近共振系统族，固定实际 $G=I_8$、两幅度与核形式。共振角色 $(2,-1)$ 的正质量并入零类，使 Haar 分母有严格跃差。先取足够大的固定共振前缀，再选非共振频率使其有限前缀接近共振前缀，说明真实核平均的族一致收敛失败。并且这个角色在非共振成员上的频距为 $\sqrt3/n$（充分大 $n$），相应的绝对小除数常数无统一上界。所得族下界针对核平均，物理末槽必要率仍需标签和实际层传播证据。
