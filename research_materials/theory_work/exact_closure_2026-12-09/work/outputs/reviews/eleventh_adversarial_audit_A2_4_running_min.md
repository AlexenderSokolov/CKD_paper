# A2.4 单频边界与运行最小包络首达复审

**PASS，覆盖冻结 A2.4 完整合同。** 现版相邻整数判据已把任意合法包络的运行最小值与已证非增的原包络区分开。上一轮实际周期二反例按现版规则返回首整数 1。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A2.4 | 775e54f7b084e521665f5f85798b3526bbcff627dadfd281b119af82464943b1 |

作者为 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6。冻结 A 卡实际 SHA-256 为 a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72。冻结单频 Hardy 接口实际 SHA-256 为 475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2。归档中的主入口维持旧字节，量词修订由新附页承担。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A2.md](../theory/A2.md) | a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20 |
| [outputs/theory/A2_edge_and_integer_contracts.md](../theory/A2_edge_and_integer_contracts.md) | 7578693aec6164a769e6f952a781ce09c4b2d253b9f2e32a4a3584edea23f980 |
| [outputs/theory/A2_single_frequency_upper.md](../theory/A2_single_frequency_upper.md) | c788d2d900bc4a61fca1e8691c0c01ce027707469fde88a17693bf3610ea6da6 |
| [outputs/checks/A2_integer_certificate.md](../checks/A2_integer_certificate.md) | b919b136c18824e11309431ca932ab81340ec3da1b25e86bb7be31da501c7674 |
| [outputs/checks/A2_factorial_inversion.md](../checks/A2_factorial_inversion.md) | b815194cfd18fdb11a4a2733001d06ae71b3c7d6bf85b80473da074b43fbfbc6 |
| [outputs/checks/A2_near_resonance_witness.md](../checks/A2_near_resonance_witness.md) | 6641af6f0b27faa9ecfab9dcef111720ec9f6942cd8c4ee7a8952d28c24f5e1e |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
| [outputs/theory/A_L2_ARITHMETIC.md](../theory/A_L2_ARITHMETIC.md) | 919dee1c66f60ec06426691d5e96cddcde662054f839bb4de0e83d6b8a471314 |
| [outputs/reviews/ninth_equation_audit_A_interfaces_A2_4.json](../reviews/ninth_equation_audit_A_interfaces_A2_4.json) | e99baaf03427265ec2a93f4c261f60641435b6897f77248e242bc5aea9f0e8f9 |
| [outputs/reviews/ninth_equation_audit_A_interfaces_A2_4.md](../reviews/ninth_equation_audit_A_interfaces_A2_4.md) | 4305a9a6375f1cd3fc44baf3e6068197021d8d20ef787d958d510b34c8d49c38 |
| [outputs/reviews/ninth_adversarial_audit_A_interfaces_A2_4.json](../reviews/ninth_adversarial_audit_A_interfaces_A2_4.json) | 194d36f5fe5c1d8943ba433c747884d53cf37a3349f8e8c6296edd65ae60da33 |
| [outputs/reviews/ninth_adversarial_audit_A_interfaces_A2_4.md](../reviews/ninth_adversarial_audit_A_interfaces_A2_4.md) | 9b5caeca760dc6ea2321a5469f10a7343bf9cd9aeb4e20ada2139cd6fcd0cd47 |

## 任意合法包络的首达

固定任一合法平方上界 $U_{\rm sq}(k)\ge D_k^2$。真实误差非增，因此 $D_N^2\le D_k^2\le U_{\rm sq}(k)$ 对所有 $k\le N$ 成立，运行最小值 $\widehat U_{\rm sq}(N)$ 确为合法非增上界。有限前缀最小值不超过 $t$ 当且仅当该有限前缀中至少一个值不超过 $t$。所以 $N_U=N_{\widehat U}$，两通过集合均为空时取 $+\infty$。对 $N\ge1$，$\widehat U_{\rm sq}(N)\le t<\widehat U_{\rm sq}(N-1)$ 判定首达，只有已证原包络非增时才可以直接在原包络做相邻比较。单独的 $U_{\rm sq}(N)\le t$ 给真实充分步数。按有限序列穷举验证了带等号、先达标后上跳和整段未达的判定恒等式。

上一轮周期二反例取 $\rho=1/4$，以 $b^2$ 为单位，阈值为 2，$U_{\rm sq}$ 的前四个值为 $8/3,5/3,8/3,5/768$，之后取真实误差。第 3 步虽通过原包络且第 2 步失败，运行最小值在第 2 步仍为 $5/3$，所以第 3 步不通过首达证书。第 1 步和第 0 步给正确的相邻比较。真实首达和该测试包络的首达都恰为 1。非增的周期充分式是另一条包络，在同一阈值、$p_-=3/8$ 时的首达仍为 8。

## 边界、周期与适用范围

$N=0$ 的真实比较是 $V^2\le t$，包络比较为其所选版本的 $U_{\rm sq}(0)\le t$。若校准零步为 $V^2$，两者一致。等号计为达标。零目标为实际零步；恒定非零样本可见误差一步归零。零阈值要求真实可见误差或相应包络恰等于零。即使两者趋零，也可能全整数均严格为正。上述周期二真误差满足 $D_N^2=D_1^2\rho^{2(N-1)}>0$，所以它的零阈值首达为 $+\infty$。同一周期的正指数包络也在每个有限整数上严格为正。对一个合法而不收敛的常数上界，低于该常数的正阈值也可能对包络始终不可达，此时其运行最小值仍保持同样的不可达结论。完整 HS 须先扣静态缺口的平方；容差小于缺口时无有限解，等于缺口时回到可见零阈值。非负 HS 包络平方只改变误差单位，不改变对应阈值的首整数。

对真正恒定状态，特征始终相同且非零，一步精确消去可见误差。仍有活动符号模式的期二轨道按有理周期处理。重核整数周期的全质量合并及根单位窗，$q=1$ 单列恒定分支，$q=2$ 正负一次合并为同一实角色。单调周期包络在完整窗才变化，正阈值的数学首达是正确的上取整，窗节点的等号仍达标。无理定频在有效输入及无重合证明下可用真实前缀交错搜索正阈值；固定成员收敛与允许共同小除数常数趋零的族反例相容。共享正幅度、周期上限、初能量和相应算术常数的族上界维持原有限下界。全题的物理标签及单轨单位增益口径均保留。
