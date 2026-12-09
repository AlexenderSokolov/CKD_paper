# A-L2.3 平衡质量带全整数下界独立对抗审查

**PASS，仅限固定 A1 轨道及其所在冻结参数族的全整数下界。** 对所有充分大的整数，平方 HS 误差至少为 $c\log N/[N(\log\log N)^9]$。同域上界与该下界尚有对数阶间隙。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A-L2.3 | 545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5 |

作者为 quartz（chat_0d5643c9-f354-4eee-b085-c30986c72233）。冻结 A 卡实际 SHA-256 为 a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72。实读冻结 A1 SHA-256 为 f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a。作者稿采用同一物理 $G,B$、相邻拼接、两旋转半径及原 source。第一输出的原 Hardy 尾是总平方 HS 的下界。固定成员的 $V^2>0$ 使其也成为同一 $\mathcal P$ 中归一化误差的见证。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/checks/A_L2_balanced_mass_lower_bound.md](../checks/A_L2_balanced_mass_lower_bound.md) | db192c711e5a9f4a3e7c0b47ef697ff4a87c0baf4c3dc3e594a1bca955473e0a |
| [outputs/checks/A_L2_physical_lower_bounds.md](../checks/A_L2_physical_lower_bounds.md) | 6731020883af4334d51341f2fbcebbe54bf9b87f647bfd39a5892191889b6f52 |
| [outputs/theory/A_L2_SHARPNESS.md](../theory/A_L2_SHARPNESS.md) | b52b5e9b41c6aa575d182622773f0230475def8ead7050829c7b458f9ca301d5 |
| [outputs/checks/A_L2_window_constants.md](../checks/A_L2_window_constants.md) | 6b45365d1b36c8f49389eeb428b83d29e6c13fea458624f1eca298864866c806 |
| [outputs/checks/A_L2_truncation_comparison.md](../checks/A_L2_truncation_comparison.md) | 153a3a0cf6640a248a56605ea83ee6c3f33f212f6dd5453f30aa8328209782e5 |
| [outputs/reviews/seventh_adversarial_audit_A_L2_3_sharpness.json](../reviews/seventh_adversarial_audit_A_L2_3_sharpness.json) | 7c98f4192e67adaf8c6b529d5f5c8ed1166e0656afbc53d1d889f778c671f672 |

## 全质量尺度和同壳分块

对每个足够小的实数 $s$，先用严格相邻条件 $c_{m_0+1}<s\le c_{m_0}$ 选壳。此约定也覆盖 $s$ 等于中心质量。对 $m_0-\lfloor m_0/(\log m_0)^{15}\rfloor\le m\le m_0$，中心缺口为 $O(m_0/(\log m_0)^{14})$，包括最尾一壳与任意 $s$ 的比。独立重做 $L_m(j)$ 的差分。每项 $\log((m+a)/(m-a+1))\ge(2a-1)/(m+a)$，故和至少 $j^2/(2m)$。在 $j<m/2$，增量至多 $4(j+1)/m$。因此每壳首次过阈值的 $j_0=O(m_0/(\log m_0)^7)$，在 $j_0$ 后选长度 $\lfloor\eta(\log m_0)^7\rfloor$ 可把增量总和压到固定常数。复核 Bessel 全级数的对数校正为 $O(1/m_0)$，所以得到完整 Bessel 质量 $s/e\le p_l\le es$。不同壳由总阶 $2m$ 区分。

Dirichlet 同箱差先给分母 $q\le T$。约分若除以 $d$，最近整数差同时除以 $d$，所以仍有有效的误差 $\le1/T$。在约分后的分母上应用 $q^{-3}$ 算术下界，得 $q\ge(\kappa T)^{1/3}$. 从任一连续块首相位起，$q$ 个真实候选到同一旋转锚点下的等距网格偏差均不超过 $1/T$。每个排除弧向两端扩张后，圆周网格计数最多 $qu+3$。弧总长小于 $1/8$，弧数 $O((\log m_0)^2)=o(q)$。整块覆盖至少 $T/2$，因为余数小于 $q$，而 $\lfloor T/q\rfloor q\ge T/2$。故每壳留下至少 $T/4$，所有壳合计 $\gtrsim m_0/(\log m_0)^8$。此计数只用固定真实两频的算术常数。

## 局部导数和真实尾的多点能量

小盒弧排除统一隔离了第一物理分子的两个极点。盒外去掉自身原子后，以完整 Bessel 尾乘 $O(m_0^3)$ 的多项式因子控制背景。对径向两点 $1-p_l$ 和 $1-\gamma p_l$，分母的自身项分别为 1 和 $1/\gamma$。物理分子下界、背景上界与全分母正实部给两点值的固定差。

对 $2K_{2N}-K_N$ 手核乘子在 $|d|\le N$ 恰为 1，在 $N<|d|<2N$ 恰为 $2-|d|/N$。因此平滑余项的 $H^2$ 范数受实际 $D_N$ 支配。在小域 $|\theta|\le1/M$，Fourier 求导求和给 $O(M^2)$；外域的商导数分别为 $O(|\theta|^{-2})$、$O(M^{-1}|\theta|^{-3})$，两侧积分为 $O(M)$。固定角宽之外导数有统一 $O(1)$ 界。用合格相位附近 $F_1$ 的局部一致界与全圆的 $H^2$ 控制卷积，转换角导数到径向复导数只损失 $1/\rho\le2$。因此平滑低阶部分的径向变化至多 $C_PNp_l$。对每一个充分大的整数 $N$ 都可先取同一固定 $\xi$ 的 $s=\xi/N$，使这个差足够小，至少一个真实径向采样点的平滑余项不小于 $c_*/4$。其归一化取值核的配对平方至少 $c/N$。

不同合格原子间圆周距离 $\gtrsim m_0^{-3}$，所有采样径向深度 $\asymp N^{-1}$，所以核的非对角 Gram 元素为 $O(m_0^3/N)$。盒中至多 $O(m_0^2)$ 个核，绝对行和至多 $1+O(m_0^5/N)$。这是整个取值映射的上界，故各核配对平方可在同一个真实余项上相加。最后 $m_0/(\log m_0)^8\asymp\log N/(\log\log N)^9$。据此全整数结论不依赖择优的 $N$ 子序列。Pell 端点另给更强的子序列因子。若要关闭 A-L2.3，还需缩小本下界与同域上界之间的对数阶差距。
