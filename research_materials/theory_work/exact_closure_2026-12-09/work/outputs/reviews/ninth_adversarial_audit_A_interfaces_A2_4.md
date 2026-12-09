# A2.4 单频边界与包络首达对抗审查

**NEEDS_REVISION。** 真实误差的相邻整数证书、静态缺口、常值和周期结果通过。当前附稿有一条对原始非单调充分包络的首达判据缺少前提。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A2.4 | 775e54f7b084e521665f5f85798b3526bbcff627dadfd281b119af82464943b1 |

作者为 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6。冻结 A 卡实际 SHA-256 为 a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72。冻结单频 Hardy 接口实际 SHA-256 为 475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2。逐式通过回执的实际证据版本已逐项核对。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A2.md](../theory/A2.md) | a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20 |
| [outputs/theory/A2_edge_and_integer_contracts.md](../theory/A2_edge_and_integer_contracts.md) | 1f494ee71b3afefb2e9a847b509d0b2014b4adde4d40bf1623f0592ab850e10c |
| [outputs/theory/A2_single_frequency_upper.md](../theory/A2_single_frequency_upper.md) | c788d2d900bc4a61fca1e8691c0c01ce027707469fde88a17693bf3610ea6da6 |
| [outputs/checks/A2_integer_certificate.md](../checks/A2_integer_certificate.md) | b919b136c18824e11309431ca932ab81340ec3da1b25e86bb7be31da501c7674 |
| [outputs/checks/A2_factorial_inversion.md](../checks/A2_factorial_inversion.md) | b815194cfd18fdb11a4a2733001d06ae71b3c7d6bf85b80473da074b43fbfbc6 |
| [outputs/checks/A2_near_resonance_witness.md](../checks/A2_near_resonance_witness.md) | 6641af6f0b27faa9ecfab9dcef111720ec9f6942cd8c4ee7a8952d28c24f5e1e |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
| [outputs/theory/A_L2_ARITHMETIC.md](../theory/A_L2_ARITHMETIC.md) | 919dee1c66f60ec06426691d5e96cddcde662054f839bb4de0e83d6b8a471314 |
| [outputs/reviews/ninth_equation_audit_A_interfaces_A2_4.json](../reviews/ninth_equation_audit_A_interfaces_A2_4.json) | e99baaf03427265ec2a93f4c261f60641435b6897f77248e242bc5aea9f0e8f9 |
| [outputs/reviews/ninth_equation_audit_A_interfaces_A2_4.md](../reviews/ninth_equation_audit_A_interfaces_A2_4.md) | 4305a9a6375f1cd3fc44baf3e6068197021d8d20ef787d958d510b34c8d49c38 |

## 首个可复算反例

在“实际首达与给定包络的首达”中，正文先正确定义 $\widehat U_{\rm sq}(N)=\min_{0\le k\le N}U_{\rm sq}(k)$，说明该运行最小值单调，且与原包络有相同首达。紧接着又直接用原式 $U_{\rm sq}(N)\le t<U_{\rm sq}(N-1)$ 断言 $N_U(t)=N$。在允许原包络跳动的情形，条件不足以排除 $N-2$ 以前已经通过。

用稿中真实周期二 AR(2)，令 $a=\sqrt{\log4}/2$，归一化特征内积 $\rho=1/4$。用稿中 $b=a e^{-a^2}$ 的单位，真实 $V^2/b^2=8/3$，$D_1^2/b^2=5/3$，以后每步平方误差乘 $\rho^2=1/16$。取合法充分包络，以 $b^2$ 为单位规定
$$
U_{\rm sq}(0)/b^2=8/3,\quad
U_{\rm sq}(1)/b^2=5/3,\quad
U_{\rm sq}(2)/b^2=8/3,\quad
U_{\rm sq}(N)=D_N^2\quad(N\ge3).
$$
所有 $N$ 上均给真实平方误差上界，且零步已校准。取 $t=2b^2$，第 3 步通过，第 2 步严格失败，但第一次通过在第 1 步。有理数复算还给第 3 步的上界 $5b^2/768$。

最小修订是在该相邻整数句中将两个 $U_{\rm sq}$ 都改为 $\widehat U_{\rm sq}$，或显式要求原 $U_{\rm sq}$ 非增。若保留原非单调包络，须认证所有更早整数的失败。第 $N$ 步的合法上界达标仍可给 $N_{\rm act}(t)\le N$。固定周期包络 (1) 自身非增，原闭式首达无需改动。

## 其余已核范围

由实际的每步正交投影得到 $D_N^2=V^2-\sum_{t\le N}\|r_t\|^2/\|\phi(z_t)\|^2$ 和单调性。完整误差另外保留静态缺口，完整阈值等于缺口时需真正精确拟合可见目标。HS 与平方 HS 的首达经平方阈值完全一致，大容差和零目标均可零步。

恒定实际轨道的特征非零，一次更新恰好拟合整个可见部分。期 2 的真实符号轨道由有理周期分支处理，正负一次系数在阶二角色合并。在冻结单频分解中，零幅只指消去唯一活动的动态分量，若仍保留实际负一信号应继续用期 2 分支。整周期根单位求和给 $q p_-$ 的配对平方下界，按真实修正和比较得到窗范数指数 $p_-/(4q)$。反算 HS 与平方阈值的包络首达得到相同整数。周期二实例中真实首达 1 而保守周期包络至少要 2 的原对照成立。

可计算无理轨道的交错前缀搜索借助真实 Hardy 尾趋零，在正容差下可找充分整数，零阈值单列。固定族共享振幅、正算术常数和能量上界时，Bessel 质量下界可统一；有界周期族的完整类质量可以按有限代表统一下界。无共同小除数常数的反例只作用于包含相应真实跨角见证的族。结论针对原可见误差，不将族坏前缀解释为固定轨道下界。
