# A2.3 与 A-L2.3 的 Pell 端点独立对抗审查

**PASS，仅限固定物理轨道及指定固定算术族的纯平方 HS \(1/N\) 上界反例。** 背景稿的较弱全大整数下界也通过复核。三个父题的精确对数匹配仍开放。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A2.3-pointwise | fa1073d2ca156be9e07e292b894ed8f7beadd2b3958d2000bfb0c5ff63e04282 |
| A2.3-uniform | 563354662c2ab2ef6f52156bea4ab6c1fc4e04468e76149bea497265b521af68 |
| A-L2.3 | 545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5 |

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。冻结 A 卡实际 SHA-256 为 a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72。另已实测 A1 与 Hardy 基线哈希，与本题逐式回执的冻结来源一致。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A_LOCAL_HARDY_ENDPOINT.md](../theory/A_LOCAL_HARDY_ENDPOINT.md) | 5f96ce40dfb92a4fd7ed091212b4665a0f7eb575830247c027c8866844cb5536 |
| [outputs/theory/A_LOCAL_HARDY_PHYSICAL_LOWER.md](../theory/A_LOCAL_HARDY_PHYSICAL_LOWER.md) | 6dd3172c20604f59642ddf78a5fe5631e33c61805ee89c17aaf99b04c612aab1 |
| [outputs/theory/A2.md](../theory/A2.md) | a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20 |
| [outputs/theory/A_L2_SHARPNESS.md](../theory/A_L2_SHARPNESS.md) | b52b5e9b41c6aa575d182622773f0230475def8ead7050829c7b458f9ca301d5 |
| [outputs/baseline/SMALL_DIVISOR_ERRATUM.md](../baseline/SMALL_DIVISOR_ERRATUM.md) | 4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
| [outputs/reviews/eighth_equation_audit_A_Hardy_endpoint.json](../reviews/eighth_equation_audit_A_Hardy_endpoint.json) | 6433d844b393cfcd33504d6e0c7988c6d344045a002bfa03b90f2f08927baaab |
| [outputs/reviews/eighth_equation_audit_A_Hardy_endpoint.md](../reviews/eighth_equation_audit_A_Hardy_endpoint.md) | 5eabe4dde6c87874a0d501c69c3cd96352cf31c4238e130d056dd6603a5fd84b |
| [outputs/checks/A_L2_physical_lower_bounds.md](../checks/A_L2_physical_lower_bounds.md) | 6731020883af4334d51341f2fbcebbe54bf9b87f647bfd39a5892191889b6f52 |

单频由真实 $A_2=R_{4\pi\alpha_1}$ 和实际相邻拼接给出真标签 $x_{t+1}$。将两个实输出在系数层合并，归一化标签序列是 $e^{-1}e^{2\pi i(n+2)\alpha_1}$。这给 $1-z\zeta_{e_1}$ 的实际分母，物理极点在 $e=-e_1$。两频核对正弦递推与初值，物理分子在同一极点等于非零的 $e^{-1}\zeta_{e_1}$，另一分母在该点非零。单频合并后的复系数平方恰加总两实输出；两频的一行平方是总平方 HS 的下界。标签数 $N$ 与真实 Hardy 尾起始次数一致。

由 $(1+\sqrt2)^n=m+q\sqrt2$ 的整数共轭得 $m^2-2q^2=(-1)^n$。独立复算前十项的整数范数与递推。令真实尾原子 $\ell=e+qe_1$，它距物理原子弦长 $d\asymp q^{-1}$，质量 $p\asymp s^{q-1}/(q-1)!$。有限背景里取出物理原子，其余分成 $\lfloor\log q\rfloor$ 以内及到 $2q$ 的两盒差。前者用与物理点的圆距离减去 $O(q^{-1})$，小盒的全部非零差统一保住一半距离。后者用 $q^{-\sigma}$ 的间距和小盒外阶乘尾。于是 $\operatorname{Re}H$ 恰为保留背景质量的一半且在 $[1/4,1/2]$，$|H|\asymp d^{-1}$。从 $p/H$ 的实部 $\asymp p d^2$ 得 $\Delta=|1+p/H|-1\asymp p d^2$。盒外总质量与 $p$ 的比小于任意固定负幂，足以承担小弧上 $\tau_{2q}/\Delta$ 的损失。

令 $v=(1+p/H)/|1+p/H|$，取实际函数 $F(r\xi v w)$。移位使模型的极点化为实正方向，且 $1-rvw=(1+p/H)(1-\lambda w)-p/H$，从而重得模型的非恒定有理项。实际 $F$ 与模型的分子变化各用物理极点的距离，背景变化用 $q^{2\sigma}$ 乘弧长。两分母的正实部给小弧内统一 $o(1)$；全圆模型的 $H^2$ 范数为 $O(q)$。对 $\Psi=w^N(\Delta/(1-rw))^2$，其平方范数为 $\Delta^4(1+r^2)/(1-r^2)^3$，低于 $N$ 的全部系数恰为零。弧外平方范数 $O(\Delta^{5/2})$，故真实和模型配对差为 $o(\Delta)$。模型配对由非恒定项给出，$\Delta^2\lambda^N/(1-r\lambda)^2$ 在 $1\le N\le1/\Delta$ 有正下界，配对模 $\gtrsim p d$。径向收缩保持系数尾不增，Cauchy–Schwarz 得到真实 $D_N^2\gtrsim(p d)^2/\Delta\asymp p$。取 $N_q=\lfloor1/\Delta\rfloor$ 后，$N_qD_{N_q}^2\gtrsim q^2$，且 $q\asymp\log N_q/\log\log N_q$。

背景稿远离目标极点的路线也成立。固定 $J$ 后，宽 $8(2\lfloor\log J\rfloor+1)^m$ 的候选点以四倍宽度的倒数分隔。小盒排除弧的候选总数不到四分之一，再用阶乘尾和分母的正实部重做配对，可取 $N p$ 同阶于 1。相邻质量比最多损失 $O((\log J)^{m+1})$ 的对数，这给全部充分大整数的较弱下界 $cN^{-1}\exp[-C(\log\log N)^{m+1}]$。Pell 端点的平方对数增益只在选出的无界子序列上得到。

单频固定成员满足 $\|j\alpha_1\|\ge1/(4|j|)$，实际 $G=I_4$、白化平方半径 2，且其无理角类的物理可见初能量由同一谱确定。两频成员属于冻结 A1 参数组，共享 $(7^{-3},3)$，$V>0$ 固定。它们分别否定所在固定类的纯一致 $O(1/N)$ 上界。一般固定算术组若不含这些见证，其纯端点真伪不由此证明。
