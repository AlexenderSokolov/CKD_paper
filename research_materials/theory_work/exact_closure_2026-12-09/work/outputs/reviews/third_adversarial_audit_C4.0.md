# C4.0 历史球壳补篇的独立对抗复核

独立审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。冻结校验 268 项通过。清单 SHA-256 为 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d，注册表 SHA-256 为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740。

| 冻结问题 | 原合同 SHA-256 |
| --- | --- |
| C4.0 | f1fbfabe0092d889b30ed0c331e256b52b5cd803b9b5c14b61600aeef5097034 |

**PASS。** 作者为 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab，审稿人未参与推导。本判定覆盖历史主稿和补篇合起来的冻结合同。此前审查指出的普通 Bessel 无限壳缺项已补齐。

补篇确用普通 $J_h$ 的第 $j$ 个正零点，$h=p/2$、$r_j=j_{h,j}/\sqrt a$，$a>0$、$j\ge1$。代入级数，$F_a(r_j^2)=0$ 且 $F_a(0)=1$。系数平方乘径向权重得 $\sum (a^2/4)^k/[k!(h+1)_k]$，比率趋零。它等于 $\Gamma(h+1)(2/a)^hI_h(a)$，其倒数乘实际 $\|W_g\|_{\rm HS}^2$ 给合法正缺口下界。独立取 $p=2,a=2$，前 3 项和为 $19/12$，首遗漏项为 $1/144$，之后项比不超过 $1/20$。整范数平方至多 $272/171$，故该例的归一化平方缺口下界为 $171/272$。[NIST Bessel 级数](https://dlmf.nist.gov/10.2.E2) · [NIST 正零点](https://dlmf.nist.gov/10.21.i)

有限正互异节点的 Gram 正定由 Vandermonde 保证。多项式零化见证有非零常数项，故完整壳表达式严格正。任一采样子集的投影空间更小，完整壳表达式给该子集下界。等差次临界沿旧 sinc 见证，临界 sinc 按 $\sin(s/2)/(s/2)$ 解释。消去有限负零点后保持整性、$F_J(0)=1$ 及全部所需正零点。用 $R=2k$ 得加权系数平方的幂 $p/2-2J-1<-1$，所以 $J>p/4$ 足够。

等差超临界沿轴向奇偶部分别考察。由齐次系数 Cauchy–Schwarz，偶部平方增长上界用 $\cosh|s|$，奇部可用同一上界。变换 $(z+1)/\rho$ 后，全纯性延至闭右半平面，指数型有限，虚轴型 $\le1/(2\rho)<\pi$，且在所有非负整数为零。所引 Carlson 条件逐项成立。取全方向奇偶两部给全 Fock 覆盖。坐标轴只用奇部得到一次块覆盖，$w_1w_2$ 仍可遗漏。静态结果、独立重启与确定顺序没有混用。[冻结勘误 D.2–D.3](../../inputs/round2/inputs/audit/CKD_Proof_Corrections_2026-12-07.md) · [Carlson 的严格条件](https://people.maths.ox.ac.uk/pila/carlson.pdf)

历史规范入口明确对应 E09、HIST-C3-SHELLS 和 REVIEW-C3-SPARSE，原归档的采用状态由 R0.4 追溯。本次补篇是历史归档，交替偏移新结论仍用原 C4.1–C4.5 回执及实际字节。两份 C4.0 文件哈希与派单及登记一致。

## 实际受审版本

| 路径 | SHA-256 |
| --- | --- |
| [outputs/theory/C4.md](../theory/C4.md) | 779ef79603dfceff3d53adbbe95906943be87e00887d53ab9f9a2bb9283420a9 |
| [outputs/theory/C4_critical.md](../theory/C4_critical.md) | 84327517763442314a87df1c38654a02e15c2bf2b39b224dcdfc0d8d9f33fe46 |
| [outputs/theory/C4_dynamic_bridge.md](../theory/C4_dynamic_bridge.md) | f21efc7b987dde6b9f7b7e48222428ca61a4edda3284159951929caebf03aa72 |
| [outputs/theory/C4_established_shells.md](../theory/C4_established_shells.md) | 81f04bf2c693d18a3837880c80f0a45b17b19b4ebe464f2ddd4a4a4e78f713e6 |
| [outputs/theory/C4_established_shells_addendum.md](../theory/C4_established_shells_addendum.md) | 4d7c888b1d466b2bcd790f968c5adb791dc55f23b75d1c575b2297518ec40447 |
| [outputs/theory/C4_irregular_regions.md](../theory/C4_irregular_regions.md) | 8e2531267769128f2cdc2953ee0f0a9297fae6a1fe8c3902119031596c6f28e1 |
| [outputs/theory/C4_radial_interface.md](../theory/C4_radial_interface.md) | 77a40257552e2170bae76d61b740af5197621df8f51eee445d7f113246bb78d0 |
| [outputs/checks/C4_certificates.py](../checks/C4_certificates.py) | 6a32bea99ec2b500d1041ef8e88c3c89386c80152bbc39d626837b3a407710c9 |
| [outputs/checks/C4_gap_certificates.json](../checks/C4_gap_certificates.json) | 5c8e4539b516e6b769a079616b67211ae5198471ceeb99b00d10678016d2d713 |
| [outputs/checks/C4_phase_partition.json](../checks/C4_phase_partition.json) | 32db06f2ec2d43a60462b0de8ce1c6e59a95af69cccde1e537a71bd454e6c163 |
| [outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | 32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb |
