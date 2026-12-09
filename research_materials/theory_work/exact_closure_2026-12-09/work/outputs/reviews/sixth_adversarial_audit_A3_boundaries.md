# A3.5 边界和适用范围独立对抗审查

**PASS，覆盖 A3.5 的冻结边界合同。**

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A3.5 | 54b42cf99a10604893e181abff7074f22177c57e7594248e50fded8c03d01cb6 |

作者为 chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5，依赖材料作者包括 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A3.md](../theory/A3.md) | 5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588 |
| [outputs/theory/A3_decay_and_boundary.md](../theory/A3_decay_and_boundary.md) | cbd48a053e76fbd2e558f7e3185f867793a93ab2f91c91b6f7c3b740702e0af1 |
| [outputs/theory/A3_growth.md](../theory/A3_growth.md) | fdc87ec0b9cbeb64ade7645900e5d9f085c9263bfa3b82fc3a460b17fcdca6d0 |
| [outputs/checks/A3_expanding_raw.md](../checks/A3_expanding_raw.md) | e709a051a4aaca11c224a20466a667e932d28a827ba3de406a9cf3ecf0972fbc |
| [outputs/theory/A3_boundaries_and_contracts.md](../theory/A3_boundaries_and_contracts.md) | 1bbd21018f8b6617bc4a480321ca3c4632777b4068886ea6765714a54f62d16e |
| [outputs/theory/A3_expanding_root_isolation.md](../theory/A3_expanding_root_isolation.md) | ba701080ca2493b2438aee45ef57e42b5c4e3a5548d57fc036c7862590b7e6d6 |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
| [outputs/checks/A3_limit_tail.md](../checks/A3_limit_tail.md) | c1358677eb85242c0d94bf7ecfd26dc3ea4092cf490e738dacdd15d9c298bcf8 |
| [outputs/checks/A3_coefficient_certificate.md](../checks/A3_coefficient_certificate.md) | ff0d3f21d29c3febaae07c51137268eb1c7d81f24489060406944adb82f9e920 |
| [outputs/checks/A3_counterexamples.md](../checks/A3_counterexamples.md) | fd1bfdb89c8394ee0146b973012fd831985aa50f25ad824eb26db0f2b164403e |

- **$\lambda\uparrow1$ 与 $\lambda=1$。** 用衰减段的统一余项可同时控制所有 $t\ge2$ 的绝对及相对误差。$\lambda=1$ 时 $r_1=1$、$r_{t\ge2}=0$，相对误差在该范围内有定义。对固定 $t$，有限递推允许两侧求导。手算 $r_1'(1)=2$，源核的导数在第 $t$ 行仅乘在非零的 $r_1(1)$ 项上，其贡献为 $a_1(t-1)$。代入前行导数后得 $r_t'(1)=1-a_1>0$，$t\ge2$。右侧大时间极限仍取决于扩张段参数。余项上界在 $\lambda\downarrow1$ 时缺少统一可求和控制，最大链步长的量级和跳二系数的延迟均仅用于解释非一致性。
- **$\lambda\downarrow0$ 与 $\lambda=0$。** 因 $q_s\le\lambda$ 且 $\sum_{s\ge2}|r_s|\le J_\lambda=O(\lambda^2)$，首项给出 $C_\lambda/\lambda^2\to1-g_*e^{-g_*}>0$ 和 $\lambda L_{\rm rel}\to1-g_*e^{-g_*}$。统一绝对误差随 $\lambda\downarrow0$ 消失。自然延拓在 $\lambda=0$ 的首个历史向量为 $(0,1)$，真实读出为 $(1,0)$，因此所有标签为零，绝对误差为零，相对误差无定义。
- **周期、一般稳定系统与读出量词。** 实际周期二系统 $A_1=0,A_2=1$ 从 $x_0=-1,x_1=1$ 出发有两个单位特征，互内积为 $e^{-4g_*}$。在它们的张成空间上，连续两次正交补投影严格收缩，两相位的绝对与相对误差都趋零。一般 Schur 稳定下轨迹有界，正定固定物理度量给出一致正的核下界，配合投影预算得到绝对误差趋零。点态任意有限输出 HS 读出的消失等价于传播特征向量弱收敛到零，秩一读出给出必要性。单位 HS 球上的上确界等于传播特征向量范数，故对应强收敛。真实读出及其标签由轨迹确定，零标签由绝对误差处理。
- **扩张参数端点。** 复演实际根隔离证书，独立核对 $\phi$ 的有理夹逼以及系数与导数尾的几何上界。$\lambda=\phi$ 位于严格负区，$\lambda\ge\phi$ 的唯一收敛根在 $(1743/1000,1744/1000)$。$1<\lambda<8/5$ 的一般共同根隔离仍开放，已证明的 $r_2=0$ 区间排除见独立收据。A3.5 的边界结论和适用范围保留这个限制。