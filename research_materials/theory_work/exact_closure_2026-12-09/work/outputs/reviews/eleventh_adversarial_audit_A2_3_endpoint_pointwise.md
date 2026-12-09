# A2.3-pointwise 固定实际单频的上包络对抗审查

**PASS，覆盖冻结 A2.3-pointwise。** 该原题要求构造或固定一个真实合法频率，允许在无界子序列上匹配。固定 $\alpha_0=\sqrt2-1$ 的原单位可见平方 HS 在全整数有 $O(M_N^2/N)$ 上包络，并在同一系统的无界整数子序列达到同阶。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A2.3-pointwise | fa1073d2ca156be9e07e292b894ed8f7beadd2b3958d2000bfb0c5ff63e04282 |

现行上包络作者为 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6，端点下界作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab），账本另列作者 quartz（chat_0d5643c9-f354-4eee-b085-c30986c72233）。冻结 A 卡 §5.4 实际 SHA-256 为 a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72。冻结单频 Hardy 接口实际 SHA-256 为 475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2。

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

原题文字为“构造/固定同一合法频率”，§5.4 的固定频率候选写成存在一个 $\alpha$ 和一列无界整数。这里在取 $N$ 前即固定 $\kappa=1/4,\sigma=1$ 及 $\alpha_0=\sqrt2-1$。其整数范数给每个 $h\ne0$ 的 $\|h\alpha_0\|\ge1/(4|h|)$。Pell 距离 $d\asymp q_{\rm Pell}^{-1}$ 将尾原子送到同一个实际物理低频极点附近，两个真实坐标复合后分子极点仍非零。已复核的局部高通证书给 $N_k D_{N_k}^2\gtrsim M_{N_k}^2$。与本轮证明的上包络在相同系统、相同物理目标、相同误差单位上匹配。因此 $\limsup_N ND_N^2/M_N^2$ 有限且严格正。该量词满足冻结固定系统题，也不提出全大 $N$ 同阶下界或对所有无理频率的点态分类。

## 受审上界及同一物理下界

保持真实圆的 $A_1=0,A_2=R_{4\pi\alpha}$、$G=I_4$、相邻拼接及 $y_t=x_{t+1}$。归一标签是 $e^{-1}\zeta_1^{n+2}$ 的两实输出，对第一变量线性的内积把分子耦合锚定在 $-1$ 原子。复合的两个实 Hardy 系数逐次平方相加等于复模平方，故直接给原单位可见平方 HS，无额外倍数。Pell 下界使用同一真实低频分子，不借用任意病态目标向量。

有限分母的正实部至少是 $p_0/2$，边界除极点外恰为保留质量一半。物理极点处先减 $b_l/p_l$，分子与实际分母同点的奇性同时消除。将每个分离小弧分成两边，$Y'=-\sum p_l\csc^2((t-\theta_l)/2)/4<0$。自身贡献确为 $p_l/4+(Y-Y_{\rm bg})^2/p_l$。平方导数积分以 $Y$ 换元只留下一个 $|Y'|$，给弧 $l$ 的主要贡献 $O(K^{4\sigma}/p_l)$。分子导数项按互不相交总弧长估计，补弧 $O(K^{6\sigma})$ 由 $p_KK^{2\sigma}=O(1)$ 吸收。阶乘相邻比使 $\sum_{|l|\le K}p_l^{-1}\lesssim p_K^{-1}$，故有限分母的真实 Hardy 尾范数是 $O(K^{2\sigma}/(N\sqrt{p_K}))$。

按 $|j|$ 递增补原子，分别比较同大小的正、负原子。第二次补入时第一次补的原子也在旧背景，所用非重合差仍在 $[-2j,2j]$。有限冻结模型的系数从比值精确相减，$q=A_* /(A_*+p)$，$1-|q|^2=p(2\Re A_*+p)/|A_*+p|^2$。据此模型尾平方系数 (9) 的寿命与幅度确用同一个复数背景。物理分子取值上界 $O(j^\sigma)$ 来自离实际一次原子的频距。局部 $\sqrt p$ 小弧上的背景及分子线性变化给 $O(j^{3\sigma}p^{3/4})$ 的模型差范数；补弧直接提取新增项的 $p/|\theta|$，给相同或更好的阶。所有增量的 $H^2$ 范数绝对可和，紧子盘上分母正实部保证其极限就是由完整真实谱取得的 $F$。全程无需把稠密原子谱在实圆上逐项求值。

用最大 $K$ 满足 $p_K\ge K^{2\sigma}/N$，则 $K\asymp M_N$。有限尾的范数至多 $O(K^\sigma/\sqrt N)$。后续固定整数个索引走模型的 $1/(N+1)$ 支路，之后由相邻质量比确保跨入 $p_j<1/N$ 的阶乘尾。模型误差总和为 $O(K^{9\sigma/2}N^{-3/4})=o(K^\sigma/\sqrt N)$。这给每个先固定的有效非空算术类上的全大 $N$ 平方上界 $O_{\kappa,\sigma}(M_N^{2\sigma}/N)$。小 $N$ 保留实际初能量 $V^2$。原候选 $M_N^{4\sigma}\log N/N$ 在这些同域同量词下均严格大于新上界一阶以上，所以无法作匹配下界。
