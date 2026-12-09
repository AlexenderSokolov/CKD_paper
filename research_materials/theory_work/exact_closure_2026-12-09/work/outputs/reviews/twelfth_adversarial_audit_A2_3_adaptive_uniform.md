# A2.3-uniform 自适应算术尺度对抗审查

**PASS，覆盖冻结 §5.4 的完整 uniform 合同。** 对每个预先固定的非空 $\mathcal A_{\kappa,\sigma}$，同一物理参数范围中的平方 Hardy 尾有全正整数上界 $CS(J_N+b+1)^2/N$，并在该类中沿无界整数子序列达到同阶。这给出了粗对数候选被否定后的正确峰值上包络。合同允许明确无界子序列；强下界对全大整数的结论无须由子序列推出。角度可以随子序列位置变化，$\kappa,\sigma$、物理半径、可达空间和原目标则始终固定。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A2.3-uniform | 563354662c2ab2ef6f52156bea4ab6c1fc4e04468e76149bea497265b521af68 |

作者为 Director chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab 和 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A2.md](../theory/A2.md) | a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20 |
| [outputs/checks/A2_fixed_frequency_lower_bound.md](../checks/A2_fixed_frequency_lower_bound.md) | dfc303d7e051373d0b6c9a45ff3c57d069578bedb956e18e4edf0ddea8bb7141 |
| [outputs/theory/A_LOCAL_HARDY_PHYSICAL_LOWER.md](../theory/A_LOCAL_HARDY_PHYSICAL_LOWER.md) | 6dd3172c20604f59642ddf78a5fe5631e33c61805ee89c17aaf99b04c612aab1 |
| [outputs/theory/A_LOCAL_HARDY_ENDPOINT.md](../theory/A_LOCAL_HARDY_ENDPOINT.md) | 5f96ce40dfb92a4fd7ed091212b4665a0f7eb575830247c027c8866844cb5536 |
| [outputs/theory/A2_single_frequency_endpoint_upper.md](../theory/A2_single_frequency_endpoint_upper.md) | fd07011f57b4efe9700dd32e0cffd1c39e636ce21ee480bd875f135163a544c4 |
| [outputs/theory/A2_single_frequency_upper.md](../theory/A2_single_frequency_upper.md) | c788d2d900bc4a61fca1e8691c0c01ce027707469fde88a17693bf3610ea6da6 |
| [outputs/theory/A2_arithmetic_adaptive_peak_envelope.md](../theory/A2_arithmetic_adaptive_peak_envelope.md) | ddb291807d30164e13ec351d3f4dff27b4f64e83320bf82bccb84c96d02c1691 |
| [outputs/theory/A2_arithmetic_class_rate_boundaries.md](../theory/A2_arithmetic_class_rate_boundaries.md) | 4ffb0d344a1d8736e4a51982cea178d0a329d1d51a0f4759b047ad7a049f5009 |
| [outputs/reviews/eleventh_adversarial_audit_A2_3_endpoint_uniform.json](../reviews/eleventh_adversarial_audit_A2_3_endpoint_uniform.json) | 312e36b1ee8afdf7b854839bf84b75a8a300888b377e7027a394a9c4589cf77f |

## 对抗复核

**有理网格与极限常数。** $S(K)^{-1}=\min_{1\le q\le K}q\,\mathrm{dist}(\mathcal A,q^{-1}\mathbb Z)$，分母 $q$ 的权重保留。由 $q=1,2$，$\mathcal A$ 位于 $[\kappa,(1-\kappa 2^{-\sigma})/2]$，闭且紧。每个有限网格的距离由同类成员取得且严格正。圆周间隙和共同算术条件给出 $K+1\le S(K)\le K^\sigma/\kappa$。这个定义只依赖冻结算术类，没有引用待估 Hardy 尾。公式适用于极限常数类和单点类；输入为任意实 $\kappa,\sigma$ 时，取距定义本身没有额外给出一个有限停机算法。

**同一真实物理分子与全谱上界。** 复合实输出保留平方 HS，低频物理分子保持 $e^{-1}\zeta_1^2/(1-z\bar\zeta_{-1})$，角度改变时仍由同一条标签公式给出。有限截止取 $K=J_N-b$，$p_{J_N-1}>1/N$ 与阶乘比给出 $p_K\gtrsim J_N^{b-1}/N$，使已审有限分母导数项 $K^{2\sigma}/(N\sqrt{p_K})$ 至多为 $O(N^{-1/2})$。每次加一个实际原子，主项尾界为 $C|B_{\rm phys}(\zeta_\ell)|\min(\sqrt{p_\ell},N^{-1/2})$，余项 $O(j^{3\sigma}p_j^{3/4})$ 可和。过渡盒 $K<j\le J_N+b$ 有固定宽度，并且物理位移满足 $|\pm j+1|\le J_N+b+1$。盒外连同全部余项由阶乘尾控为 $O(N^{-1/2})$，圆盘内一致收敛和 Hardy 收敛识别其极限为原全谱商。少量小正整数可并入常数，$N=0$ 的真实尾等于初始目标范数。

**匹配子序列与取整。** 若所有充分晚的严格纪录 $q$ 都在 $q+a+b$ 内翻倍，反复取首次翻倍位置会导致有界步长内指数增长，与 $S(K)$ 的多项式上界矛盾。在剩余的无界纪录位置取达到距离的 $\alpha_q$。实际高频 $\ell=q-1$ 与分子频标 $-1$ 的间距 $d\asymp 1/S(q)$，且 $c_\kappa q^{-\sigma}\le d\le C/q$。低频极点使分子为 $\asymp 1/d$，附近背景 $H=p_1/(1-\xi\bar\zeta_{-1})+O(1)$ 具有有界正实部，给出径向间距 $\Delta\asymp p_{q-1}d^2$。对局部几何主项用 $\Psi=w^N(\Delta/(1-rw))^2$ 消去全部低阶，内积量级为 $p_{q-1}d$。实际商和主项的局部误差给出 $o(\Delta)$，远弧以 Hardy 范数控住，同样小于主项。于是 $N_q=\lfloor1/\Delta\rfloor$ 时 $D_{N_q}^2\gtrsim p_{q-1}$，且 $N_q\Delta$ 最终在 $[1/2,1]$。当 $a=\lceil2\sigma\rceil+1$，阶乘移位给 $p_{q-1+a}\le\Delta\le1/N_q$，从而 $J_{N_q}+b+1\le q+a+b$，该位置的上界尺度至多是纪录尺度的四倍（平方后）。$N_q$ 无界，可抽成递增整数列。

**极限类压力实例。** $\alpha_0=\sqrt2-1$、$\sigma_*=\log_2(1+\sqrt2)$、$\kappa_*=\alpha_0$ 时，$q=1,2$ 的不等式联合将 $\alpha$ 钉在 $\alpha_0$。对 $q\ge3$，设 $m$ 为最近整数，整数范数 $|m^2+2mq-q^2|\ge1$ 给出 $q^{\sigma_*}\|q\alpha_0\|\ge q^{\sigma_*-1}/(2\sqrt2+1/(2q))>5/12>\alpha_0$。可用 $17+12\sqrt2>32$ 验 $\sigma_*>5/4$，再用 $3>(5/4)^4$ 和 $\sqrt2<17/12$ 验最后的严格比较。该单点类有 $S(K)\asymp K$，正确峰值为 $M_N^2/N$，低于一般 $M_N^{2\sigma_*}/N$。支持稿另用有余量的有限连分数前缀证明 $\kappa<\kappa_*(\sigma)$、$\sigma>1$ 时可实现粗尺度，并用固定尾窗验证粗尺度谷值。谷值证明的分母是粗尺度，因而没有把它延伸为所有极限类的适应尺度谷值结论。

旧审查的缺口是其余固定类没有匹配构造。当前记录的 PASS 绑定新增两份稿件及所用旧版依赖。
