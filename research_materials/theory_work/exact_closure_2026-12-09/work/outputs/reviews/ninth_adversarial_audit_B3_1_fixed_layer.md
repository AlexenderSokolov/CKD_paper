# B3.1 固定层真实末槽独立对抗审查

**NEEDS_REVISION。** 一般固定层公式 (1)、冻结 B0/B1 的纯单频必要层数、以及一层等号反例均通过。当前正文在允许静态与旋转并存的单频域写出的简式少了无直流条件，且会给出错误的必要层数。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| B3.1 | dd685ad3a456599650e79e528cc8cadae724ae276ab8623be4ac32487b95b912 |

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。冻结 B 卡 §7.1 实际 SHA-256 为 a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6。B0、B1 的实际冻结字节和已审 B2.3 的一般度量接口均已核对。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/B3.md](../theory/B3.md) | 656887b497ec096907262a9ab4058ee625be4544db163a9345881a4ace00f0e3 |
| [outputs/theory/B2.md](../theory/B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [outputs/theory/B_METRIC_ORBIT.md](../theory/B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| [outputs/theory/B_CONSERVING_MULTIFREQUENCY.md](../theory/B_CONSERVING_MULTIFREQUENCY.md) | ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c |
| [outputs/theory/B_RESONANT_HAAR_MERGE.md](../theory/B_RESONANT_HAAR_MERGE.md) | 0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2 |
| [outputs/theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md](../theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md) | f74e8b69e278affc53b7fb931b9deebb32c3da35ad8c7a187ef416fd61247496 |
| [outputs/theory/B_PROPAGATION_FORCING.md](../theory/B_PROPAGATION_FORCING.md) | bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb |

## 第一处未成立的等式

式 (1) 之后写道：“守恒非共振单频且真实物理谐波存在时，$f_L=q^L y$”。这个条件允许同时存在正交静态成分。给定 $a,b>0$，取三维物理轨道
$$
x_t=(a,bR_{2\pi t\alpha}e_1),\quad
A_1=0,\quad A_2=\operatorname{diag}(1,R_{4\pi\alpha}),\quad
G=I_6,\quad \alpha=\sqrt2-1 .
$$
真实相邻状态满足递推，实际度量守恒，$y_t=x_{t+1}$ 包含常值 $a$ 及常模为 $b$ 的真实旋转输出。核的旋转能量为 $2b^2$，正交静态项在行归一中消掉。Haar 的静态乘子为 1，旋转乘子为 $1-q$。所以 $f_0=y$，而 $L\ge1$ 时 $f_L=q^L y_{\rm osc}$。由已通过的式 (1)，此系统一层的真实 limsup 为 $bq$。若将正文 $M_y$ 按总标签最大模理解，其值是 $\sqrt{a^2+b^2}$。取 $\varepsilon$ 严格位于 $bq$ 和 $q\sqrt{a^2+b^2}$ 之间，实际一层最终充分，按原句所推出的 (2) 却至少要求两层。

最小修订是把 $f_L=q^L y$ 和 (2) 的原表述显式限于 $y_0=0$ 的纯单频目标。混合单频则使用 $L\ge1$ 的 $q^L\max_\theta\|y_{\rm osc}(\theta)\|$，在 $L=0$ 使用总标签最大值。纯直流单列按当前正文即可。修订无需改动一般式 (1) 或下方的纯单频等号见证。

## 当前版本已通过的部分

固定 $L$ 时，B2.3 的物理末槽余量趋零。轨道的每个尾部由群平移仍在完整 $H$ 稠密，因此每个相对开邻域有无界访问序列。将余量压到个别坏相位的严格裕量以内，给出一个有限尾起点，其后的全部这类访问都是真实坏末槽。若理想函数恒零，实际末槽趋零。多频把真实系数合并后求 $M_L$，一般实际度量用已证真实 $f_L$，故 (1) 正确覆盖任意固定系统及固定深度。冻结 B0/B1 明载纯单频，因而该狭义必要层数结论成立，严格小于容差给充分性。

一层等号例的实际白化旋转能量为 $1/100$，真标签常模 $1/\sqrt{200}$。沿实际标签投影，严格过去行与理想比较给分子 $e^x+\sum_{k<T}g(k\alpha)$。几何和分母有同一小除数下界，带权阶乘尾使 $H_g$ 绝对一致收敛。因 $g_h$ 实偶且 $g_0=0$，对称项实部为 $1/2$，从而 $\int H_g=g(0)/2$。分子平均为 $e^x(1+\lambda)/2>0$，故某开弧严格正，在同一固定实际轨道上无界次访问。于是 $\varepsilon=bq$ 时一层无最终统一精度，二层由严格理想裕量最终充分。该反例仍给出了真实末槽的等号边界。
