# 第二轮独立对抗审查

本回执的原合同通过范围为 A3.1 和 A4.1–A4.3。C4 与 B3 的对抗审查另有单题范围和版本绑定。

- [C4.1–C4.5 相图、证书和重启](second_adversarial_audit_C4.md)
- [C4.0 既有壳规范](second_adversarial_audit_C4.0.md)
- [B3 常值物理分支和 source 联合坏路径](second_adversarial_audit_B3.md)

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。作者 chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5。审稿人未参与上述推导。冻结清单 SHA-256 为 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d，注册表为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，实际校验 268 个冻结文件通过。

| 冻结问题 | 原合同 SHA-256 |
| --- | --- |
| A3.1 | cc112be7f7711504ab851f079d7343ae46cdebba7d7ed007a1e4682481371942 |
| A4.1 | 3fbdc9a7e0f8dffaee5a903126c901c4a55c524930f39c91167e14ec1ad635d6 |
| A4.2 | b2addb1fd643136a6201a79b8a41a196a6fd26526b4258acea9d94d903cad386 |
| A4.3 | 61b01112d561a88669ca3d354385e7c45f22e69003fbbaf758689229e1722407 |

## A3.1 真实物理归约，PASS

固定 $G=(2\log2/5)I_2$。将真实伴随矩阵作用在 $(\lambda,1)$，直接得 $\lambda(\lambda,1)$，故在全 $\lambda>0$ 有 $q_t=\lambda^{t-1}$、$Z_t=q_t(\lambda,1)$ 及 $BZ_t=\lambda^{t+1}=W_g\phi_t$。首步用 $Z_1=(x_1,x_0)$ 预测未揭晓的 $x_2$。$0<\lambda<1$ 时所选轨道衰减，另一伴随根仍为 1。$\lambda=1$ 的重根初态恰在常值特征线上，首步后残差为零。$\lambda>1$ 时自核可无界。

用 $a_\lambda=(2\log2/5)(\lambda^2+1)$，原核为 $e^{a_\lambda q_tq_s}$，列自核为 $e^{a_\lambda q_s^2}$。原单位递推中的乘子因此为 $e^{a_\lambda(q_tq_s-q_s^2)}$。分别除各步的自核平方根，得到 $g_{ts}=e^{-a_\lambda(q_t-q_s)^2/2}$ 与 $d_t=b_t-\sum_{s<t}g_{ts}d_s$。反向乘回 $e^{a_\lambda q_t^2/2}$ 恰抵消归一化交叉项。$\sum d_t^2$ 的 HS 预算约束的是归一化残差，绝对与相对 L1 成功集合仍属全 $\lambda$ 父题的其余合同。

## A4.1–A4.3 首缺陷、全尾与端点，分别 PASS

从真误差更新 $E_t=E_{t-1}(I-\nu_t\nu_t^*)$ 得 $s_2=b_1g_{21}^2-b_2g_{21}$。在 $\lambda=2$ 两项分别为 $1/2$ 和 $1/4$。这是原物理读出在首个单位特征上的误差。度量始终固定，$\|W_g\|_{\rm HS}^2=((1+\lambda)^2+\lambda^2)/g_*$。

对闭区间端点 $L=199/100$、$U=201/100$，用 $s_2=\lambda^2 2^{-F}-\lambda^3 2^{-J}$，两正指数函数 $F,J$ 均单调递增。独立地以 $\log 2$ 的反双曲正切级数和指数正项级数夹住两个端点幂，取第一项的下界和第二项的上界，得到 $s_2>1/5$。此复算无需把作者的指数根近似当成已知。端点均纳入。同一闭区间平方 Gram 指数的首项严格大于 17。把下一项减本项写为 $2\beta[(\lambda q_i-1)^2-(q_i-1)^2]$，其关于 $\lambda>1$ 和 $q_i\ge L^2$ 均增。在 $L,q_i=L^2$ 重算，增量已严格大于 70。故整条平方 Gram 尾至多 $2^{-17}/(1-2^{-70})<1/131071$。结论对所有后续索引成立，尾项采用的是平方相关。

同一区间 $\|W_g\|_{\rm HS}^2<50$。以 Cauchy–Schwarz 控制所有后续更新对 $\nu_1$ 的累积影响，小于 $1/50$。因为 $\nu_1\in S_\lambda$，取 $N=2$ 的空和或任意 $N>2$ 的同一前缀，就得 $D_N\ge |E_N\nu_1|>9/50$。此处没有跨参数连续性假设，也没有把可见 HS 缺口当成 L1 当步残差。独立检查器实跑通过，且核实了 A4 证书列出的依赖字节。[独立算术入口](second_adversarial_check.py)

## 实际受审版本与复算

| 路径 | SHA-256 |
| --- | --- |
| [outputs/theory/A3.md](../theory/A3.md) | 5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588 |
| [outputs/theory/A4.md](../theory/A4.md) | 9e71d1f1a71b437c3d4d730bbb85b7365b1d265a9c2e6f4c3a8f010e4e55b205 |
| [outputs/checks/A3_physical_reduction.md](../checks/A3_physical_reduction.md) | a3e6c169092fa1119c632fa31ce6ec8cff0dcd662b9db1aae9b266214471f965 |
| [outputs/checks/A4_interval_certificate.json](../checks/A4_interval_certificate.json) | e083665bc17598c5618e2ab88f9da0fd36e16406513bc3a6890c4a777e18bae7 |
| [outputs/checks/A4_prefix_formula.md](../checks/A4_prefix_formula.md) | 9e26b6da0cea4351ee7eea230c9dc8895dbd0690e2076a777efa562de9830337 |
| [outputs/checks/A4_uniform_tail.md](../checks/A4_uniform_tail.md) | f925c0715b2d6e7c442a370baea545455ee459f7f2198ce558189c5235ece723 |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
| [outputs/reviews/second_adversarial_check.py](second_adversarial_check.py) | 7a0a6a3d135c2e2b25f044c47737628b9c4d2a8adab5bd768be587a090c458b2 |
