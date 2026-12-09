# A3.2–A3.3 新增三附件的独立复核

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| A3.2 | b4a569695f5064dc69ce0372582b34e6b6b0d0bb021145e7367b4e05a32e1709 |
| A3.3 | 68521c8d9190d3db098997ad645dcf7834c288c437c293e42b1a123852c1ab39 |

**PASS。** 作者 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab，审稿人未参与推导。主稿与衰减分节沿用第五批通过的字节。本次独立重核新增强极限、系数认证和物理见证三件，原合同要求的衰减域接口现已齐备。

在同一实际白化直线上，$\langle\nu(q),\nu(v)\rangle=e^{-a(q-v)^2/2}$，故 $\|\nu(q)-\nu(v)\|\le\sqrt a|q-v|$。从 $t=n+1$ 求和严格得到方向变差上界 $\sqrt a\,q_n$。原读出限制在直线 Fock 闭空间上的范数为 $\lambda^2/\sqrt a$，更新投影保持该空间，在其正交补上为恒等。由上一步更新后 $E_{t-1}\nu(q_{t-1})=0$，更新差的平方 HS 范数就是 $|E_{t-1}\nu(q_t)|^2$，给 HS 范数尾 $\lambda^2 q_n$。原单位恢复乘的是当前 $\|\Phi(q_t)\|=e^{a q_t^2/2}$。这两个界覆盖每个固定 $0<\lambda<1$ 和正确的先预测索引。

系数证书从真原单位 $r_s$ 而非有限 Fock 模型取 $c_s=r_s e^{-a q_s^2}$。主稿绝对尾给 $|C_\lambda-C_\lambda^{(n)}|\le aJ_\lambda\lambda^{n-1}$。$a<1$，实际指数输入都在 $[-a,a]$，Taylor 尾从第 $m+1$ 项起按比率 $|x|/(m+2)$ 控制。给可外向逼近的严格衰减参数，能先固定有理上端小于 1，再把尾压到 $\delta/4$、有限计算宽度压到 $\delta/2$。两端外加尾后总宽度至多 $\delta$。系数符号由整个衰减域的 $C_\lambda\ge\lambda^2(1-a)>0$ 决定，无需用近似判零。相对余项按标签缩放后为 $O_\lambda(\lambda^{t-2})$。

独立复核 $\lambda=1/2$ 的真实见证：$x_0=1,x_1=1/2$，实际递推给 $x_t=2^{-t}$，在 $t$ 槽真实标签为 $2^{-t-1}$。固定同一 $G,B$ 和读出，绝对残差趋零，沿全部标签的相对极限幅值至少 $1-\log(2)/2>1/2$。所反驳方向明确，衰减域的消去例外为空。上一批所列三处附件路径缺口均已补齐。[第五批正文审查](fifth_adversarial_audit_A3.2_A3.3.md)

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A3.md](../theory/A3.md) | 5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588 |
| [outputs/theory/A3_decay_and_boundary.md](../theory/A3_decay_and_boundary.md) | cbd48a053e76fbd2e558f7e3185f867793a93ab2f91c91b6f7c3b740702e0af1 |
| [outputs/checks/A3_limit_tail.md](../checks/A3_limit_tail.md) | c1358677eb85242c0d94bf7ecfd26dc3ea4092cf490e738dacdd15d9c298bcf8 |
| [outputs/checks/A3_coefficient_certificate.md](../checks/A3_coefficient_certificate.md) | ff0d3f21d29c3febaae07c51137268eb1c7d81f24489060406944adb82f9e920 |
| [outputs/checks/A3_counterexamples.md](../checks/A3_counterexamples.md) | fd1bfdb89c8394ee0146b973012fd831985aa50f25ad824eb26db0f2b164403e |
| [outputs/checks/A3_physical_reduction.md](../checks/A3_physical_reduction.md) | a3e6c169092fa1119c632fa31ce6ec8cff0dcd662b9db1aae9b266214471f965 |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
