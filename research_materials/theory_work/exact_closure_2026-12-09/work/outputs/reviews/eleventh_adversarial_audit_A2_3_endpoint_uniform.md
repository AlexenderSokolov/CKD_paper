# A2.3-uniform 共同算术常数族的上包络对抗审查

**NEEDS_REVISION，针对完整参数化族合同。** 通过 $\mathcal A_{1/4,1}$ 的匹配上包络，以及任意先固定有效非空类的统一上界和旧候选排除。其余先固定类尚缺相应的匹配下界或正确替代阶。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A2.3-uniform | 563354662c2ab2ef6f52156bea4ab6c1fc4e04468e76149bea497265b521af68 |

作者按当前账本为 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6 与 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。冻结 A 卡 §5.4 实际 SHA-256 为 a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72。冻结单频 Hardy 接口实际 SHA-256 为 475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A2.md](../theory/A2.md) | a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20 |
| [outputs/checks/A2_fixed_frequency_lower_bound.md](../checks/A2_fixed_frequency_lower_bound.md) | dfc303d7e051373d0b6c9a45ff3c57d069578bedb956e18e4edf0ddea8bb7141 |
| [outputs/theory/A_LOCAL_HARDY_PHYSICAL_LOWER.md](../theory/A_LOCAL_HARDY_PHYSICAL_LOWER.md) | 6dd3172c20604f59642ddf78a5fe5631e33c61805ee89c17aaf99b04c612aab1 |
| [outputs/theory/A_LOCAL_HARDY_ENDPOINT.md](../theory/A_LOCAL_HARDY_ENDPOINT.md) | 5f96ce40dfb92a4fd7ed091212b4665a0f7eb575830247c027c8866844cb5536 |
| [outputs/theory/A2_single_frequency_endpoint_upper.md](../theory/A2_single_frequency_endpoint_upper.md) | fd07011f57b4efe9700dd32e0cffd1c39e636ce21ee480bd875f135163a544c4 |
| [outputs/theory/A2_single_frequency_upper.md](../theory/A2_single_frequency_upper.md) | c788d2d900bc4a61fca1e8691c0c01ce027707469fde88a17693bf3610ea6da6 |
| [outputs/reviews/eighth_equation_audit_A_Hardy_endpoint.json](../reviews/eighth_equation_audit_A_Hardy_endpoint.json) | 6433d844b393cfcd33504d6e0c7988c6d344045a002bfa03b90f2f08927baaab |
| [outputs/reviews/eighth_equation_audit_A_Hardy_endpoint.md](../reviews/eighth_equation_audit_A_Hardy_endpoint.md) | 5eabe4dde6c87874a0d501c69c3cd96352cf31c4238e130d056dd6603a5fd84b |
| [outputs/reviews/eighth_equation_audit_A_Hardy_endpoint_physical_lower.json](../reviews/eighth_equation_audit_A_Hardy_endpoint_physical_lower.json) | 03535b3d48878f0e5804a3920144c99006c9e3b6928c4fd76793edbffa0bc1c2 |
| [outputs/reviews/eighth_equation_audit_A_Hardy_endpoint_physical_lower.md](../reviews/eighth_equation_audit_A_Hardy_endpoint_physical_lower.md) | 778a604587d319e0b084e6ec8fcf67294a716efa2f3f7a8f455316f60d077f65 |
| [outputs/reviews/eighth_adversarial_audit_A_Hardy_endpoint.json](../reviews/eighth_adversarial_audit_A_Hardy_endpoint.json) | 33a997385eea2e4b1fe893809fd88a9557d8493ca15fcf172bb465ecb1364be2 |
| [outputs/reviews/eighth_adversarial_audit_A_Hardy_endpoint.md](../reviews/eighth_adversarial_audit_A_Hardy_endpoint.md) | 8120dd2f9d031630cae152763417ca975ac59767f806873d095c2dc572ea5822 |

## 原合同的量词和首个缺口

$\mathcal A_{1/4,1}$ 中所有成员共享物理能量、同一实际 $G$、标签模、阶乘质量和同一有效小除数常数。新上界对该类统一，且类中同一个 $\alpha_0$ 的 Pell 序列给族上确界的匹配下侧，所以 $\limsup_N N\sup_{\alpha\in\mathcal A_{1/4,1}}D_N(\alpha)^2/M_N^2$ 有限且严格正。冻结原题允许明确的无界子序列，因此这一指定类的缺口不在全大整数下界。

冻结 uniform 合同要求“对先固定 $\kappa,\sigma$ 且非空的 $\mathcal A_{\kappa,\sigma}$”确定族最坏匹配阶。§5.4 未把该参数化域冻结成 $(1/4,1)$。旧候选被排除后仍需确定正确阶。对尚未覆盖的预先固定类，第一缺口是与该类正确上包络匹配的真实物理下界。现有一般论证只给上界 $M_N^{2\sigma}/N$。仅证明上界该阶、或沿 $\alpha_0$ 给 $M_N^2/N$，都无法在 $\sigma>1$ 时证明一般匹配。尤其有合法非空类根本不含 $\alpha_0$。例如取 $\kappa=43/100,\sigma=7$、$\beta=(3+\sqrt2)/10$。$\beta$ 在 $(43/100,1/2)$。对 $j\ge2$，令 $m$ 是 $j\beta$ 的最近整数，整数范数及 $|j\sqrt2-(3j-10m)|\le 2j\sqrt2+5<8j$ 给 $\|j\beta\|\ge1/(80j)\ge(43/100)j^{-7}$，故该类非空。$\alpha_0<43/100$ 已在 $j=1$ 处被排除。这个例只检验见证的适用域。

若 $\sigma=1$ 且 $0<\kappa\le1/4$，同一见证仍属于该较广类，现有上界与下界继续匹配。对余下非空固定类，应构造在各类内的真实低频耦合见证（允许族成员随 $N$ 变），或证明更紧的正确上界及对应下界。参数本身须在 $N$ 变化之前固定，A2.2 的小除数常数趋零序列不能替代这一任务。

## 受审上界及同一物理下界

保持真实圆的 $A_1=0,A_2=R_{4\pi\alpha}$、$G=I_4$、相邻拼接及 $y_t=x_{t+1}$。归一标签是 $e^{-1}\zeta_1^{n+2}$ 的两实输出，对第一变量线性的内积把分子耦合锚定在 $-1$ 原子。复合的两个实 Hardy 系数逐次平方相加等于复模平方，故直接给原单位可见平方 HS，无额外倍数。Pell 下界使用同一真实低频分子，不借用任意病态目标向量。

有限分母的正实部至少是 $p_0/2$，边界除极点外恰为保留质量一半。物理极点处先减 $b_l/p_l$，分子与实际分母同点的奇性同时消除。将每个分离小弧分成两边，$Y'=-\sum p_l\csc^2((t-\theta_l)/2)/4<0$。自身贡献确为 $p_l/4+(Y-Y_{\rm bg})^2/p_l$。平方导数积分以 $Y$ 换元只留下一个 $|Y'|$，给弧 $l$ 的主要贡献 $O(K^{4\sigma}/p_l)$。分子导数项按互不相交总弧长估计，补弧 $O(K^{6\sigma})$ 由 $p_KK^{2\sigma}=O(1)$ 吸收。阶乘相邻比使 $\sum_{|l|\le K}p_l^{-1}\lesssim p_K^{-1}$，故有限分母的真实 Hardy 尾范数是 $O(K^{2\sigma}/(N\sqrt{p_K}))$。

按 $|j|$ 递增补原子，分别比较同大小的正、负原子。第二次补入时第一次补的原子也在旧背景，所用非重合差仍在 $[-2j,2j]$。有限冻结模型的系数从比值精确相减，$q=A_* /(A_*+p)$，$1-|q|^2=p(2\Re A_*+p)/|A_*+p|^2$。据此模型尾平方系数 (9) 的寿命与幅度确用同一个复数背景。物理分子取值上界 $O(j^\sigma)$ 来自离实际一次原子的频距。局部 $\sqrt p$ 小弧上的背景及分子线性变化给 $O(j^{3\sigma}p^{3/4})$ 的模型差范数；补弧直接提取新增项的 $p/|\theta|$，给相同或更好的阶。所有增量的 $H^2$ 范数绝对可和，紧子盘上分母正实部保证其极限就是由完整真实谱取得的 $F$。全程无需把稠密原子谱在实圆上逐项求值。

用最大 $K$ 满足 $p_K\ge K^{2\sigma}/N$，则 $K\asymp M_N$。有限尾的范数至多 $O(K^\sigma/\sqrt N)$。后续固定整数个索引走模型的 $1/(N+1)$ 支路，之后由相邻质量比确保跨入 $p_j<1/N$ 的阶乘尾。模型误差总和为 $O(K^{9\sigma/2}N^{-3/4})=o(K^\sigma/\sqrt N)$。这给每个先固定的有效非空算术类上的全大 $N$ 平方上界 $O_{\kappa,\sigma}(M_N^{2\sigma}/N)$。小 $N$ 保留实际初能量 $V^2$。原候选 $M_N^{4\sigma}\log N/N$ 在这些同域同量词下均严格大于新上界一阶以上，所以无法作匹配下界。
