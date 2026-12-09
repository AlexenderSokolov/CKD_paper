# A-L2.3 两频全谱尾对抗审查

**全谱相对等价通过。完整冻结合同为 NEEDS_REVISION，保持 PARTIAL。** 式 (1)–(2) 给出同一物理平方 HS 尾在所有充分大整数上的相对等价，误差在固定参数组的全部 $V>0$ 成员上一致。每条非零目标的固定轨道均排除纯 $O(1/N)$。共同指数 $\sigma=2$ 时达到匹配的峰值子序列。对于冻结的 $\sigma>2$ 物理族，首缺仍是同域显式峰值对数阶，另有全整数下包络的锐性待定。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A-L2.3 | 545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5 |

现行账本作者为 quartz chat_0d5643c9-f354-4eee-b085-c30986c72233、Director chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab 和新稿作者 cobalt chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A_L2_SHARPNESS.md](../theory/A_L2_SHARPNESS.md) | b52b5e9b41c6aa575d182622773f0230475def8ead7050829c7b458f9ca301d5 |
| [outputs/checks/A_L2_truncation_comparison.md](../checks/A_L2_truncation_comparison.md) | 153a3a0cf6640a248a56605ea83ee6c3f33f212f6dd5453f30aa8328209782e5 |
| [outputs/checks/A_L2_window_constants.md](../checks/A_L2_window_constants.md) | 6b45365d1b36c8f49389eeb428b83d29e6c13fea458624f1eca298864866c806 |
| [outputs/checks/A_L2_physical_lower_bounds.md](../checks/A_L2_physical_lower_bounds.md) | 6731020883af4334d51341f2fbcebbe54bf9b87f647bfd39a5892191889b6f52 |
| [outputs/theory/A_LOCAL_HARDY_PHYSICAL_LOWER.md](../theory/A_LOCAL_HARDY_PHYSICAL_LOWER.md) | 6dd3172c20604f59642ddf78a5fe5631e33c61805ee89c17aaf99b04c612aab1 |
| [outputs/theory/A_LOCAL_HARDY_ENDPOINT.md](../theory/A_LOCAL_HARDY_ENDPOINT.md) | 5f96ce40dfb92a4fd7ed091212b4665a0f7eb575830247c027c8866844cb5536 |
| [outputs/checks/A_L2_balanced_mass_lower_bound.md](../checks/A_L2_balanced_mass_lower_bound.md) | db192c711e5a9f4a3e7c0b47ef697ff4a87c0baf4c3dc3e594a1bca955473e0a |
| [outputs/checks/A_L2_target_weighted_cutoff.md](../checks/A_L2_target_weighted_cutoff.md) | af164fef08cba28393bd2b978d106e657ce84f72bac03aaf87ffb9e1cf1469a7 |
| [outputs/theory/A_L2_two_frequency_target_tail_remainders.md](../theory/A_L2_two_frequency_target_tail_remainders.md) | ffa9cc65a1b60aead0f7c668b1510354ae3b6a0dddf7bbc11bd14f6952051301 |
| [outputs/theory/A2_single_frequency_endpoint_upper.md](../theory/A2_single_frequency_endpoint_upper.md) | fd07011f57b4efe9700dd32e0cffd1c39e636ce21ee480bd875f135163a544c4 |
| [outputs/checks/A2_factorial_inversion.md](../checks/A2_factorial_inversion.md) | b815194cfd18fdb11a4a2733001d06ae71b3c7d6bf85b80473da074b43fbfbc6 |
| [outputs/reviews/seventh_adversarial_audit_A_L2_3_sharpness.json](../reviews/seventh_adversarial_audit_A_L2_3_sharpness.json) | 7c98f4192e67adaf8c6b529d5f5c8ed1166e0656afbc53d1d889f778c671f672 |
| [outputs/reviews/eighth_adversarial_audit_A_L2_balanced_mass.json](../reviews/eighth_adversarial_audit_A_L2_balanced_mass.json) | c01fdd2ff8d9d0d787a24cc57d287abc00c33cbc612a0ca0eb3861e3257f2c3a |
| [inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) | f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a |

## 原域、零点和真实目标

A1 的实际 $G$ 与相邻拼接给出两个白化半径，允许互异。Bessel 质量是两个各自归一化的边缘概率之积。常值分量从 Gram 中抵消，仍可出现在 $v_0$ 中。$v_a$ 取自实际 $BG^{-1/2}$，实值输出的共轭配对保留平方 HS。$V^2=\sum_a\|v_a\|^2/p_a$ 固定归一化。$V=0$ 时零初值误差恒零。固定正半径下界和有限上界使五个潜在支撑质量有统一正下界，证明无需给 $V$ 加正下界。A1 的根式例属于已冻结的 $\kappa=7^{-3},\sigma=3$ 参数组并有 $V>0$。

原频距排除全部非零整数关系，因而原子重合及先合并质量和物理系数的分支在合同域外。在域内，Rouché 盘以 $p_k/b_k$ 为中心，$\Re b_k=(1-\tau_{6K}-p_k)/2\ge c$，$|x|\lesssim p_k$，$|z|-1\gtrsim p_kK^{-2\sigma}$。乘 $x$ 后盒外项至多 $CK^{2\sigma}\tau_{6K}$。两个边缘的阶乘尾使 $\tau_{6K}=o(p_k^2)$，即使角点质量只有两次阶乘量级。近壳的角分离压过两次阶乘级位移，远壳用 $\delta_l/\delta_k$ 隔离。这排除了标记零点的合并，也使高壳 Hardy 核的 Gram 行和趋零。证明由完整外盘和提取足够捕获尾的零点。其他外盘零点的分类无需用于尾等价。

## 真实全尾和相对余量

设 $P$ 为 $F$ 的前 $N$ 项。圆周量 $\Theta z^{N-1}\overline{F-P}$ 的解析延拓有 Hardy 范数平方 $D_N^2$。在反射点 $w_k=1/\bar z_k$，$A(w_k)=1$，延拓取值为 $w_k^N G_F(w_k)$，并有 $\overline{B_{\rm phys}(z_k)}=-w_k G_F(w_k)$。归一化取值平方恰为式 (1) 的 $\delta_k(1+\delta_k)^{-N}\|B_{\rm phys}(z_k)\|^2$。Gram 的上侧界给真尾下侧界。

用两点模型独立核对了权重及不等式方向。取测度 $p\delta_1+(1-p)\delta_{-1}$、$p\in(1/2,1)$、$r=2p-1$、$B=1/(1-z)$。此时 $F=(1+z)/(1+rz)$，外零点为 $-1/r$。几何系数给 $D_N^2=(1-r)r^{2N-2}/(1+r)$（$N\ge1$），对应外零点项为 $(1-r)r^{2N}/(1+r)$。取值和真尾之间的因子 $r^2$ 核实了式 (7) 的方向。这个例子只校验代数和归一化。

对上侧界，先取质量 $p_k\ge N^{-4/5}$ 的真实有限商，再按质量逐一加原子，同质量可按固定次序。旧集合含 $K/8$ 小盒且落在 $6K$ 大盒。初始商在物理极点先消同项，再对虚部 $Y=\Im A$ 代换积分，由 Parseval 得 $O(VM_N^{2\sigma+1}N^{-3/5})$ 的尾范数。逐原子的小弧和补弧给 $O(VK^{3\sigma}p_k^{3/4})$，总余项至多为 $O(VM_N^{3\sigma+2}N^{-3/5})$。对模型极点，$\delta_k^*=p_k(P_k+p_k)/|b_k^*|^2$。几何系数平方和的前因子 $\|B_k^*\|^2p_k^2/(|b_k^*|^4\delta_k^*)$ 恰给式 (15) 的 $(P_k+p_k)^{-2}$。Gram 二次型把同壳及不同尺度的几何尾一起纳入。对 $N\delta_k\le16\log N$ 的主谱，径向的相对误差乘以 $\log N$ 仍趋零。高径向和远壳由指数或阶乘尾压低。固定质量带 $Np_k\in[u,v]$ 单靠质量界无法覆盖径向主项，因为径向与质量的可用下界之间可隔 $M_N^{2\sigma}$。

分子差以加权 $\ell^2$ 比较，避免除以可能为零的分子。全整数的相对余量基准由一个轴上五个连续质量点给出。真实五点分子消分母后次数至多 4，至少在一个物理支撑处的模 $\gtrsim V$。在五个均匀分离的样点上做插值，其中至少一处保有 $\gtrsim V$ 的模。两个半径允许不同，所用的相邻 Bessel 质量比仍共同给 $p_k\gtrsim 1/(N M_N^5)$，径向至多再付 $M_N^{2\sigma}$。这给出全整数的正基准，使 $N^{-3/5}$ 的范数余量成为相对 $o(1)$。个别分子零点不构成反例。

## 峰值、低包络和合同覆盖

设 $M_N=\log N/\log\log N$。表中为可见平方 HS，族量级已经除以 $V^2$。

| 对象 | A1 旧上界 | 新上界或等价 | 点态下界 | 同组族下界 | 未匹配差距 | 最优性 |
| --- | --- | --- | --- | --- | --- | --- |
| 任一固定合法轨道，$V>0$ | $O_\eta(N^{-1/2+\eta})$ | $D_N^2\sim S(N)$；$O(V^2M_N^{2\sigma}/N)$ | 全大整数 $\gtrsim V^2/(N M_N^{2\sigma+5})$，另有峰值 $\gtrsim_{\rm orbit}M_N^4/N$ | 同一轨道属于所比较的族 | 显式低包络和峰值对数阶 | 代数指数上确界 1，纯 $1/N$ 上界排除 |
| 含合法 $V>0$ 成员的固定 $\sigma=2$ 组 | 同阶统一版 | $O(M_N^4/N)$ | 同组任一固定非零轨道有匹配子序列 | 同一族取上确界保留该序列 | 全整数低包络的锐性 | 峰值上包络匹配 |
| 固定 $\sigma>2$ 组，含 A1 的 $\sigma=3$ 组 | 同阶统一版 | $\mathcal R_{\mathcal P}(N)\sim\sup_{\cal P} S(N)/V^2$；$O(M_N^{2\sigma}/N)$ | Dirichlet 峰值 $M_N^4/N$；指定 A1 轨道已审全整数下界 $\gtrsim \log N/[N(\log\log N)^9]$ | 取同组成员及其实际 $V^2$ | 同域显式峰值对数阶及最佳全整数低包络 | 两项开放 |

第 6 节在每个固定轨道选一个实际非零 $v_a$，用二维 Dirichlet 取 $k=a+h$。随着相位靠近该支撑，其他物理项有界，无法抵消该项的发散。算术下界使 $h$ 无界，并保证零点位移较支撑弦距可忽略。取 $N_k=\lceil1/\delta_k\rceil$ 后，$N_k\delta_k$ 处于有界正窗口，$M_{N_k}\asymp\|k\|_\infty$。所得峰值足以排除纯 $O(1/N)$。共同指数为 2 时峰值匹配按这列整数成立。

**首个合同缺口位于新稿第 6 节从 Dirichlet 指数 2 到固定 $\sigma>2$ 同域显式匹配。** 要达到现有 $M_N^{2\sigma}/N$ 上阶，仍需在同一物理参数组内认证 $\|h\cdot\alpha\|\lesssim\|h\|_\infty^{-\sigma}$ 的无界近共振与真实物理目标的归一化耦合，或证明该类的正确峰值是另一个显式尺度。原算术条件仅给小分母下限。对全整数低包络，还需最佳下界与匹配谷值，或相应的分类。已通过的相对谱表示覆盖这两种量词。
