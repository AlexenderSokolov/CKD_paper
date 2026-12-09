# B2.5 与 B2.6 退化及充分整数独立对抗审查

**PASS，覆盖 B2.5 和 B2.6 的冻结合同。** 一般实际正定度量的 matched row 给固定深度和全晚前缀阈值。原 source 给可认证选取的一个前缀及其固定点深度。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| B2.5 | 4cee8fcfc4bc22a282263256fe0e20ec12156a6b306df1ada37b027c945dfb75 |
| B2.6 | d76e3bfaadea711ba70436572cf285faedc8de5210e6ba70e2d203346b328b39 |

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。实读 B 卡 §5.5–5.6，实际任务卡 SHA-256 为 a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6。现有作者稿以任务当次指定的稳定字节入审。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md](../theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md) | f74e8b69e278affc53b7fb931b9deebb32c3da35ad8c7a187ef416fd61247496 |
| [outputs/theory/B2.md](../theory/B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [outputs/theory/B_METRIC_ORBIT.md](../theory/B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| [outputs/theory/B_CONSERVING_MULTIFREQUENCY.md](../theory/B_CONSERVING_MULTIFREQUENCY.md) | ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c |
| [outputs/theory/B_RESONANT_HAAR_MERGE.md](../theory/B_RESONANT_HAAR_MERGE.md) | 0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2 |
| [outputs/reviews/seventh_adversarial_audit_B2_multi_2_2.json](../reviews/seventh_adversarial_audit_B2_multi_2_2.json) | c82a75bf961e1fa2bc0fad33c53a78bcead08051bf7a272ce780ce98e75330c3 |
| [outputs/reviews/seventh_adversarial_audit_B2_multi_2_4.json](../reviews/seventh_adversarial_audit_B2_multi_2_4.json) | 8ef8009942d7108ba93dadb1c37a279f0acda78abe19c7822f2ae2f958d18944 |

## B2.5 真实退化、读出及度量

从严格历史标签头逐项相减，原 source 的因果矩阵为 $Q$，matched row 为 $A_{ts}=Q_{ts}/Z_t$。两式的真实残差各用自己的对角强迫。静态轨道源核恒为 1，两个固定点均为 $b e_1$。原 source 通过严格下降索引给 $r_T^{(L)}=(-1)^L\binom{T-2}{L}b$。matched row 使用实际 Cesàro 矩阵，其一层误差为 $b/T$，且固定前缀的三角对角值在 $[0,1)$，有限前缀深度无须仿照 source 取终止位置。用有理矩阵递推核对 $1\le T\le16$ 和 $0\le L\le T+2$，含首槽、空历史、零层、一层和 source 结束后的分支。若所有标签为零，两种原协议都以零初始化并保持零；这也覆盖状态或实际读出为零。

静态正交项经源核自核相除消失，物理直流仍为 $Bz_{\rm stat}$，理想第一层消除直流但实际对角仍供给强迫。部分振幅为零先删相位并重算商群；$0$ 角并入静态，负一角色只出现一个实符号。独立重算两点差核的符号乘子 $(e^x-e^{-x})/(e^x+e^{-x})=\tanh x$。若符号角色与其他频率有关系，保留整个商群核质量。核及读出均须分别合并，并保留初相位。对真实伴随非零单位特征值，$z_1=\lambda z_2$ 和 $Bz=\lambda z_1$ 使完整物理读出在该特征空间单射。输出投影的相消以各真实系数求和验证。卷积时零目标角色无理想层障碍，一般 $G$ 下仍按二变量算子保留耦合。

对非正交静态项，重算 $\log q_G$ 中额外的 $(v_t-v_s)^\top Gc$。它只在对应线性泛函沿轨道恒值时消去。任意实际度量按 B2.3 的真正等距判据和双变量分母处理。正幅极限同时改变 $I_1(x)/I_0(x)=x/2+O(x^3)$ 和 $\|u_j\|\le r_i\|BG^{-1/2}\|$，共同频距下按核的带权阶乘尾控制强迫常数。对近共振族，已证退化对象是核平均的一致性。度量趋零例确保持有同一真实 $B$ 及同一归一化轨道，物理首槽误差按 $s^{-1}$ 变动，所以白化半径约束单独不足以给原单位一致常数。

## B2.6 两级预算与终止

固定系统具认证实参数及关系格时，$q_{\min}>0$、条带宽 $b>0$，有限盒外尾几何递减。先选 $P$ 把理想函数的 Fourier 尾压至 $\varepsilon/8$，再选 $L$ 使 $C(P)/\sqrt{2L+1}\le\varepsilon/8$。该步骤直接涵盖无旋转的 $m=0$、理想核的单位乘子和非卷积零谱边界。物理目标属于 $\operatorname{ran}\mathcal A^{1/2}$，故零谱不会留下不衰减的理想目标分量。随后固定 $S=S_L(K)$，选第二盒大小 $J$ 使传播后谱尾至多 $\varepsilon/8$。盒内仅保留非平凡角色，每个 $|\sin(\pi h\cdot\alpha)|$ 严格正，外向细化能认证正下端。由 $\min(1,\sqrt{c_h/T})\le\sqrt{c_h/T}$，本次有限盒余量至多 $SD(J)/\sqrt T$。取指定 $T_0$ 后此量对**每个** $T\ge T_0$ 至多 $\varepsilon/4$，总预算至多 $5\varepsilon/8$。故可用严格裕量和有理上端实行取整，等号或无法判定零系数时可直接进入同一通用调度。任意固定实际 $G$、精确共振、负一、静态及极小非零频距都在这套论证内。没有认证输入时，全整数上界仍是数学结论，算法终止以受审的认证接口为前提。

对原 source，首槽的初始固定点差为零，因此严格下三角传播在 $L=T-1$ 时恰已归零。按真实逐点投影能量，紧致轨道的自核有共同上界，故真实固定点尾残差趋零。将有限前缀和区间精度交错搜索，会找到一个有严格 $\|r_T^*\|<\varepsilon$ 证书的前缀。此处登记的是可选前缀 $T$；它不提供所有更晚前缀的可计算共同阈值，后者仍归 BP.3。正常预测只使用 $T-1$ 条历史真实标签，离线证书可按已给系统比对末槽真值。
