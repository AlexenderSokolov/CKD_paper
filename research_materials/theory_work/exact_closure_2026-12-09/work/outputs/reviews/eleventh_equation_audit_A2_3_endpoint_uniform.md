# A2.3-uniform 固定算术常数族的匹配范围

**局部 PASS，原题仍为 PARTIAL。** 逐原子的上界对每个先固定的非空算术类成立。指定共同 $(1/4,1)$ 类的最坏误差在无界子序列上匹配 $M_N^2/N$；任意其他先固定非空类的完整匹配合同仍缺同族下界或另行匹配尺度。

原题 SHA-256 `563354662c2ab2ef6f52156bea4ab6c1fc4e04468e76149bea497265b521af68`。新上包络作者 `chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6`，端点下界作者 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`；pointwise 账本另列 `chat_0d5643c9-f354-4eee-b085-c30986c72233`。本次审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，冻结注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节

- [A2.md](../theory/A2.md)，SHA-256 `a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20`
- [A2_fixed_frequency_lower_bound.md](../checks/A2_fixed_frequency_lower_bound.md)，SHA-256 `dfc303d7e051373d0b6c9a45ff3c57d069578bedb956e18e4edf0ddea8bb7141`
- [A_LOCAL_HARDY_PHYSICAL_LOWER.md](../theory/A_LOCAL_HARDY_PHYSICAL_LOWER.md)，SHA-256 `6dd3172c20604f59642ddf78a5fe5631e33c61805ee89c17aaf99b04c612aab1`
- [A_LOCAL_HARDY_ENDPOINT.md](../theory/A_LOCAL_HARDY_ENDPOINT.md)，SHA-256 `5f96ce40dfb92a4fd7ed091212b4665a0f7eb575830247c027c8866844cb5536`
- [A2_single_frequency_endpoint_upper.md](../theory/A2_single_frequency_endpoint_upper.md)，SHA-256 `fd07011f57b4efe9700dd32e0cffd1c39e636ce21ee480bd875f135163a544c4`
- [A2_single_frequency_upper.md](../theory/A2_single_frequency_upper.md)，SHA-256 `c788d2d900bc4a61fca1e8691c0c01ce027707469fde88a17693bf3610ea6da6`

冻结 [单频 Hardy 接口](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) 的实际 SHA-256 为 `475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2`。非作者旧审只用于追溯版本，本记录重新推导硬边界估计。注册 A2.md 仍是同一稳定主入口，固定下界量词表及新上包络由绑定附件合读。

新上界的完整推导及固定物理峰值见[本轮点态逐式审查](eleventh_equation_audit_A2_3_endpoint.md)。相邻单频类条件的分母下界以给定 $\kappa,\sigma$ 固定，所有有限窗半径、逐原子误差及起效阈值均对类内角统一。核、实际 $G$、状态平方半径 2 和物理读出规则保持冻结。正初能量 $V^2$ 在整个无理类上同值。

## 冻结量词及首个未证式

§5.4 允许明确的无界子序列，故对指定 $\mathcal A_{1/4,1}$，全大整数上界和固定 $\alpha_0$ 的峰值下界严格匹配。由于 $\alpha_0\in\mathcal A_{1/4,1}$ 且 $N$ 改变时频率不变，同一个峰值列也实现该族上确界的匹配下界。这给
$$
0<\limsup_N\frac{N}{M_N^2}\sup_{\alpha\in\mathcal A_{1/4,1}}D_N(\alpha)^2<\infty.
$$
同一证据直接适用于包含该频率的任一 $\sigma=1$ 固定类，例如 $0<\kappa\le1/4$ 的 $\mathcal A_{\kappa,1}$。对 $\sigma>1$ 的某些包含该频率的类，它仍给 $M_N^2/N$ 的峰值下界，但已经证明的一般上界带 $M_N^{2\sigma}/N$。对于不包含该频率的类，这份下界证据也没有提供类内的替代见证。

统一题的注册合同用先固定且非空的 $\mathcal A_{\kappa,\sigma}$，并未把数值固定到 $(1/4,1)$。所以指定族通过只关闭这个固定类的子结论。余下第一缺口是在所给其他固定非空类上证明同一类、同物理源的下界可匹配 $O(M_N^{2\sigma}/N)$，或先得到该类更紧的上界再证匹配；全大整数或无界子序列都须写明。不能用 A2.2 中共同正小除数常数流失的频率替代该见证。完整合同回执保留 `NEEDS_REVISION`。
