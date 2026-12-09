# B2.2 固定任意有限频守恒轨道独立对抗审查

**PASS，覆盖冻结 B 卡 §5.2 所约定的非共振、实际度量守恒分支。**

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| B2.2 | fc8a615eadcea7d7bdb8761cd7b7401299c3c69fdedb6a62ab98f00b8f058509 |

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。实读冻结 B 卡 SHA-256 a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6。A1、B0、B1 的实际冻结输入已同逐式回执核对。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/B2.md](../theory/B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [outputs/theory/B_METRIC_ORBIT.md](../theory/B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| [outputs/baseline/PROPAGATION_NORM_ERRATUM.md](../baseline/PROPAGATION_NORM_ERRATUM.md) | dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957 |
| [outputs/baseline/SMALL_DIVISOR_ERRATUM.md](../baseline/SMALL_DIVISOR_ERRATUM.md) | 4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb |
| [outputs/theory/B_PROPAGATION_FORCING.md](../theory/B_PROPAGATION_FORCING.md) | bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb |
| [outputs/theory/B_CONSERVING_MULTIFREQUENCY.md](../theory/B_CONSERVING_MULTIFREQUENCY.md) | ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c |
| [outputs/reviews/seventh_equation_audit_B2_multi_2_2.json](../reviews/seventh_equation_audit_B2_multi_2_2.json) | a825b97e6fdde5e65ba6e24de7e43145ec659fd06786f26c546e6e0895ef7d02 |
| [outputs/reviews/seventh_equation_audit_B2_multi_2_2.md](../reviews/seventh_equation_audit_B2_multi_2_2.md) | d27cd90d094718186e31938f33880117440e48722f9b9ea38c44d188f363d38a |

对真实白化相邻状态，自核指数为 $\|c\|^2+X$，而两点核的指数为 $\|c\|^2+\sum_i x_i\cos(2\pi(\theta_s-\theta_t)_i)$。只消掉整行因子，行归一得到 $A_{tt}=e^X/Z_t$。物理标签 $Bz_t$ 保持原单位。$x_i=r_i^2$ 分别进入 $I_1(x_i)/I_0(x_i)$。直流乘子 1 使理想残差的直流部分从第一层消失。配对共轭模式保留物理实向量。

从严格因果标签头 $(A-D_A)y$ 独立相减，得到实际 $r^{(\ell+1)}=(I-A)r^{(\ell)}+D_Ay$。对模式 $j$ 的理想层，按 $y_t=u_j\chi_j(\theta_t)$ 取出物理相位，$f_\ell-f_{\ell+1}$ 提供 $\lambda_jq_j^\ell$，$Af_\ell$ 提供加权的相位差，$D_Ay$ 提供额外的 $e^X/Z_t$。三项合成式 (1)。因此直流强迫仍有对角项。首槽的预测恒为零，末槽标签 $y_T$ 只出现在误差恒等式中，预测头所需真实标签为 $1,\dots,T-1$。$L=0$ 时误差为原真标签。复核式 (1) 的 $t=1$ 强迫恰为 $(1-q_j^{\ell+1})u_j\chi_j(\theta_1)$，与该槽的实际恒定残差相容。

复核 $c_{h-j}$ 的移位符号，负频、组合频率均保留。$h=0$ 恰由 $c_{-j}=\lambda_jc_0$ 取消。几何和用确切的 $\min(t,|\sin(\pi h\cdot\alpha)|^{-1})$，只有已证非零频距时才作多项式替换。Bessel 后继比、指数矩和 $e^{2|j|_1}$ 的平移常数覆盖双边尾。有效参数固定时，$W_t$ 的行盒积分上界来自 $\int_0^1(u^{-1/2}-r)_+ du=1/r$，$r=1+e^X$。大行 Abel 界给 $W_t\le2+g/2$，小行使用 $A_{tt}\ge1/t$，故 $K_m$ 的严格余量确实对所有整数行成立。$m=1,c=0$ 下，两个负正频差项经反射相同，$F,C_\alpha,t_*,K_m$ 逐项退回 B0/B1。A1 的两频实例以各自守恒块保住 $x_i=1$，四共轭的整数范数给共享常数 $(7^{-3},3)$。

按真实矩阵绝对值传播，$|I-A|\le I+e^{2X}J$。从 $t=T$ 向过去的每次有序访问必须严格下降，因此第 $k$ 阶精确只含严格有序乘积，普通调和和的 $k$ 次幂含每个互异索引的 $k!$ 个排列。对层数的二项式求和产生 $\binom L{k+1}$，且 $k\ge T$ 时项为空。式 (5) 因此适用于全部 $T,L$。这一充分界使用真实强迫，再取逐项绝对值。更紧的传播及必要率由 BP 的原题单独处理。

没有多项式证书时，非共振保证每项有限前缀差的归一化量趋零。以可和级数支配并保守地取前缀平均，按固定深度归纳得到全尾误差趋零。已选 $L$ 后搜索 $T$ 的严格外向上界会停止。所得整数是充分量，同一系统始终使用 $T-1$ 条历史真实标签。一般实际度量的非卷积域和共振域分别调用其专属接口。
