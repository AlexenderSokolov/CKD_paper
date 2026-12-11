# 固定根式端点 A1a

原题 A-L2.3 的 SHA-256 为 `545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5`。固定原真实 AR(2)、相邻初态、物理读出和实际守恒度量，频率对为 $(\sqrt2-1,2-\sqrt3)$。

[原物理端点](../../../../theory/A_L2_A1_algebraic_endpoint.md) 的式 (2) 把 $D_N^2=O(M_N^4/N)$ 化为 $\lambda_d>0$，其中 $M_N=\log N/\log\log N$，$\lambda_d=\liminf_{H\to\infty}H^2|a\sqrt2+b\sqrt3-m|$，$H=\max(|a|,|b|)$，$m$ 可取最近整数。[检查点六的归约](../../../../continuation_20261209/Aarithmetic_run06/endpoint_pell_reduction_v01.md) 给出 $\lambda_s^2/16\le\lambda_d\le2\sqrt{\lambda_s}$，其中 $\lambda_s=\liminf_q q\max(\|q\sqrt2\|,\|q\sqrt3\|)^2$。它也将零端点等价成两条 Pell 余项同时为 $o(\sqrt q)$ 的无穷序列。

[既有精确证书](../../../../continuation_20261209/Asharp/radical_endpoint.md) 覆盖 $H\le2^{1024}$，该范围的最小得分被夹在 $4.9131561000\times10^{-5}$ 与 $4.9131561001\times10^{-5}$ 之间。无穷符号仍待判定。直接四次域范数界只给 $H^{-3}$ 的量级，且三生成元模的乘子环为 $\mathbb Z$。零端点推出该对的 Littlewood 乘积结论，既有归约只使用这一方向。

## 首个可判别的构造

考虑固定有限素数集合 $S$ 支撑的整数 $S$-单位 $u\in\mathbb Q(\sqrt2,\sqrt3)$。把 $u=m+a\sqrt2+b\sqrt3+d\sqrt6$ 投影到三生成元模，保留实际属于整数模的投影。若 $\sigma_2$、$\sigma_3$ 分别变换 $\sqrt2$、$\sqrt3$ 的符号，则四倍投影是
$$
3u+\sigma_2u+\sigma_3u-\sigma_2\sigma_3u.
$$
第一条局部命题是把该和的全部非空子和化成四个基坐标上的整数对角映射，确定退化是否必迫使 $d=0$，并读出哪些其余坐标也为零。以恒等、两次单变号和双变号生成全部 $15$ 个子集，核对全和及退化表。有限证书只覆盖这个符号归约。

非退化时可用整数 $S$-单位的绝对值下界。四项在所有嵌入的最大幅值至多为 $3M$，在指定实嵌入中的最大幅值至少为 $M$，其中 $M$ 是 $u$ 的四个共轭的最大幅值。应用该定理需固定允许的有限素数集并把 $3$ 的素因子纳入。 [Evertse，定理 2](https://www.numdam.org/item/CM_1984__53_2_225_0.pdf#page=5) · [Ouaknine–Worrell，定理 4.1](https://arxiv.org/pdf/1309.1914#page=7)

有限归约通过后，待补的解析工作是退化分支的二次范数下界，以及投影取原始整数方向时公共因子的影响。它们只能排查该构造，原端点仍要求覆盖所有整数三元组或给出原固定系统的新无穷见证。
