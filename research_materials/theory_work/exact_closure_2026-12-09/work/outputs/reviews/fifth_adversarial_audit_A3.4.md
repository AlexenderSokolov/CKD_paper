# A3.4 对抗审查：扩张区充要判据与零点识别

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A3.4 | a9ca7293f60cf9ba1bac5a67a7188e75d2ae9fb68311e4875fe1dea3f51818f0 |

作者为 chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5 和 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。审稿人未参与推导。Director 提出了最大链路线，最终登记需保留两位作者。

**逐参数充要判据和真实非空见证 PASS。完整可判定零集 NEEDS_REVISION。** 目前有精确的零集公式、非零值的有限认证，以及一个严格的共同成功根存在区间。尚无该区间的根隔离或个数证明，也没有排尽其他扩张参数的零点和并列点的附加零条件。这一区别关系到冻结卡 §6.1 的可判定谓词要求。原题仍可使用以下通过的全域等价式。[冻结 A 卡 §6](../../tasks/A_L1_L2_ALL_REMAINING.md)

## 反向衔接及并列

从实际 $G=(2\log 2/5)I_2$、$Z_t=q_t(\lambda,1)$ 和 $y_t=\lambda^2q_t$ 除出 $\rho_t=r_t/y_t$，式 (1) 中 $j=t-s$ 的系数确为 $\lambda^{-j}\exp(aq_t^2 F_j)$。$F_{j+1}-F_j$ 的符号由 $(\lambda+1)/\lambda^{j+1}-1$ 决定，故只有 $k$ 单独最大或 $k,k+1$ 并列。所有其他项受正指数间隙 $\delta$ 控制，覆盖贴近 1 的每个固定参数。

在 $t=s+k$ 除以第 $k$ 项，割出 $\rho_s$ 时，额外并列项确为 $-\lambda^{-1}\widehat z_{s-1}$。其余系数总和至多 $C\epsilon_{s+k}$。包含有限前缀的仿射算子在有界尾空间的线性范数至多 $(1+\tau/\lambda)/2<1$，所以 Neumann 级数和所报余项成立。方程覆盖 $t<m$ 和 $t\ge m+k$，中间恰好是 $k$ 条衔接式。它们为零才可用原三角系统的前向唯一性认定拼接尾是实际轨道。反向亦成立。因此衔接零点与有界相对尾等价。

无并列时，$\lambda^{s+1}\epsilon_{s+k}\to0$，给绝对和相对成功。并列时乘以 $(-1)^s y_s$，因为 $y_s/y_{s-1}=\lambda$，正确消去负号和 $\lambda^{-1}$，得到交替极限 $\mathcal L$。外层尾由比率 $\lambda\exp[-a\delta(\lambda^2-1)q_{s+k}^2]$ 控制，并列有界时相对误差仍趋零，绝对误差趋零当且仅当 $\mathcal L=0$。

## 最大链和认证边界

最大链差 $\Delta_{ts}=a(q_t-q_s)(q_t-\lambda q_s)/(\lambda+1)$ 相邻为零，较早项全由 $s=t-2$ 的正间隙下界。两列几何尾控制主系数 $u_\infty$，非零时两个物理误差均发散。对 $k=1$，从唯一漏掉的第 $m$ 式比较两解，归一化差的其余增量总量至多 $|v_m|/3$，故 $\mathcal B_m$ 与 $u_\infty$ 具有同一个零集。$\lambda\ge199/100$ 的全半轴同布界给 $u_\infty/\lambda^2>161/1025$。

重跑作者的有理端点证书通过。另用正项指数级数和原单位三角递推复算 $t\le5$，再作链归一化，得到 $u_5(17/10)$ 在 $(-0.19,-0.17)$、$u_5(9/5)$ 在 $(0.30,0.32)$ 内。统一尾小于 $1/1000$，故连续性和介值定理给至少一个共同成功参数，且两端都是真实同一族。此区间在 $k=1,\tau=0$ 内。

第一个未证的判定是 $(17/10,9/5)$ 内 $u_\infty=0$ 的根数及可隔离性。符号翻转给存在性，所给绝对误差包围可以排除离零有正距离的参数，不能为任意参数判定恰为零。随后还需处理其余 $k\ge1$ 片段的共同衔接零点及并列时的 $\mathcal L=0$。现有证据已经完整证明两个充要公式，缺口在零点识别，和 A4 的 HS 结论无关。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A3.md](../theory/A3.md) | 5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588 |
| [outputs/theory/A3_growth.md](../theory/A3_growth.md) | fdc87ec0b9cbeb64ade7645900e5d9f085c9263bfa3b82fc3a460b17fcdca6d0 |
| [outputs/checks/A3_expanding_raw.md](../checks/A3_expanding_raw.md) | e709a051a4aaca11c224a20466a667e932d28a827ba3de406a9cf3ecf0972fbc |
| [outputs/checks/A3_physical_reduction.md](../checks/A3_physical_reduction.md) | a3e6c169092fa1119c632fa31ce6ec8cff0dcd662b9db1aae9b266214471f965 |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
