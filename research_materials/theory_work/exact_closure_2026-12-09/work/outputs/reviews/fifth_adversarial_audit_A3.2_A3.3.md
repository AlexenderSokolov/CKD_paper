# A3.2–A3.3 对抗审查：全衰减域

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A3.2 | b4a569695f5064dc69ce0372582b34e6b6b0d0bb021145e7367b4e05a32e1709 |
| A3.3 | 68521c8d9190d3db098997ad645dcf7834c288c437c293e42b1a123852c1ab39 |

**A3.2、A3.3 的数学合同均 PASS。** 作者 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab，审稿人未参与推导。适用域为同一纯特征线族 $0<\lambda<1$。这一域的绝对成功集合为全区间，相对成功集合为空。

$F_n$ 是同一实际 $W_g-W_n$ 作用在白化直线 Fock 评价上的原单位误差。更新后的 $F_n(q_n)=0$ 和 $q_{n+1}<q_n$ 保留了先预测后揭晓的索引。$r_1=\lambda^2$，$a=(2\log2/5)(1+\lambda^2)<1$。把首项导数单列为 $-a\lambda^2 e^{a(q-1)}$，其余负残差项对导数贡献非负。因此 $F_n'\ge\lambda^2(1-a)>0$，归纳给 $r_t<0$ 对所有 $t\ge2$ 成立。独立取 $\lambda=1/2$，$a=\log2/2$，由 $\log\lambda<\lambda-1<a(\lambda-1)$ 直接得真实 $r_2<0$。首步及后续使用的是同一实际核和 AR(2) 标签。

白化直线的 Fock 子空间对全部投影不变，物理读出限制的范数是 $\lambda^2/\sqrt a$。对核同时微分两变量得 $\|\phi'(q)\|^2=a(1+aq^2)e^{aq^2}$，故 $|F_n'|\le J_\lambda$。从相邻槽间距得 $|r_t|\le J_\lambda(1-\lambda)\lambda^{t-2}$。它既给绝对成功，也给出强读出极限的显式尾：$\|W_s-W_{s-1}\|_{\rm HS}=|r_s|/\|\phi_s\|\le|r_s|$，从而 $\|W_\infty-W_n\|_{\rm HS}\le J_\lambda\lambda^{n-1}$。无需用一般弱极限替代。

$C_\lambda=\lambda^2-a\sum_{s\ge1}r_s q_s e^{-aq_s^2}$ 的截断误差不超过 $aJ_\lambda\lambda^{n-1}$。由 $F_n'(0)\ge\lambda^2(1-a)$，该核级数的零集在整个衰减域为空。由二阶导数统一界和系数截断误差，$F'_{t-1}(\xi_t)-C_\lambda=O_\lambda(\lambda^{t-2})$。乘 $q_t-q_{t-1}$ 后的绝对展开余项为 $O_\lambda(\lambda^{2t-4})=o(y_t)$。因此 $r_t/y_t\to-(1-\lambda)C_\lambda/\lambda^3$，沿全部标签位置严格非零。在 $\lambda=1/2$，相对极限幅值至少 $1-\log2/2>1/2$，同时绝对残差趋零，这是真实同核的反向见证。$\lambda\uparrow1$ 时该幅值趋零，$\lambda\downarrow0$ 时与 $1/\lambda$ 同阶。常值 $\lambda=1$ 首步后残差为零，$\lambda=0$ 的自然延拓全为零标签。

交付结构缺三个卡片路径：outputs/checks/A3_limit_tail.md、outputs/checks/A3_coefficient_certificate.md、outputs/checks/A3_counterexamples.md。当前正文已给出前缀残差尾、系数级数及物理见证，强极限接口由同一尾界直接推出。上述路径可用规范入口指向实际证据，反向见证条目可明确绑定 A3.3 所检验的“绝对成功推出相对成功”方向。注册主路径仍应关联衰减附稿的实际字节。这里登记这些结构缺口，不改动主稿或附件。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A3.md](../theory/A3.md) | 5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588 |
| [outputs/theory/A3_decay_and_boundary.md](../theory/A3_decay_and_boundary.md) | cbd48a053e76fbd2e558f7e3185f867793a93ab2f91c91b6f7c3b740702e0af1 |
| [outputs/checks/A3_physical_reduction.md](../checks/A3_physical_reduction.md) | a3e6c169092fa1119c632fa31ce6ec8cff0dcd662b9db1aae9b266214471f965 |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
