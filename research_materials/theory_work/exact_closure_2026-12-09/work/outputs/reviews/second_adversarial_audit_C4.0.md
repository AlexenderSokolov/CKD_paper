# C4.0 既有壳规范独立对抗审查

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。作者 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。审稿人未参与上述推导。冻结清单 SHA-256 为 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d，注册表为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，实际校验 268 个冻结文件通过。

| 冻结问题 | 原合同 SHA-256 |
| --- | --- |
| C4.0 | f1fbfabe0092d889b30ed0c331e256b52b5cd803b9b5c14b61600aeef5097034 |

**NEEDS_REVISION。** 现稿正确给出有限壳的 $I_{p/2}$ 径向核和 Gram 缺口，但冻结合同单列的无限 Bessel 正零点壳没有规范入口。这是历史归档缺项。C4.1–C4.5 的交替偏移新证明有各自回执。

首个未归档式是 $a>0$ 下 $r_j=j_{h,j}/\sqrt a$、$h=p/2$，其中 $j_{h,j}$ 是普通 Bessel 函数 $J_h$ 的第 $j$ 个正零点。旧快照 §6.13 已有证据，取
$$
F_a(s)=\sum_{k\ge0}\frac{(-as/4)^k}{k!(h+1)_k}.
$$
由 $J_h$ 的级数，$F_a(0)=1$ 且 $F_a(r_j^2)=0$。用径向权重逐项相乘得 $\|F_a\|_{\rm rad,p}^2=\sum_{k\ge0}(a^2/4)^k/[k!(h+1)_k]$。相邻项比率趋零，范数有限且正。其倒数给实际非零一次目标的归一化平方缺口下界，完整壳和采样子集均成立。建议在规范表补此行及其见证，并写明有限壳的采样子集因投影空间缩小而继承完整壳的正下界。[冻结快照 §6.13](../../inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) · [DLMF 的 $J_h$ 级数](https://dlmf.nist.gov/10.2.E2) · [DLMF 正零点](https://dlmf.nist.gov/10.21.i)

其余历史证据抽查通过。正互异节点的 Gram 正定来自 Vandermonde，有限零化多项式的 $F(0)=1$ 给严格正缺口。旧临界 sinc 消去负零点后的大圆界为 $O(R^{-J-1}e^{R/2})$，和双正弦新临界的 $R^{-J}$ 有别。旧等差超临界的可采用接口是沿 $\pm r_j u$ 分别提取整奇偶部，经 $(z+1)/\rho$ 映到非负整数零点。函数在闭右半平面全纯且有限指数型，虚轴型 $1/(2\rho)<\pi$，满足 Carlson 的严格假设。轴点仅需奇部以覆盖一次块，$w_1w_2$ 仍正交。完整球面用所有方向的两部分，可推出全空间覆盖。建议在表内直接写明 Carlson 的应用条件、旧临界的整性与范数依据，并逐项保留 E09、HIST-C3-SHELLS、REVIEW-C3-SPARSE 的规范入口和采用状态。[旧勘误 D.2–D.3](../../inputs/round2/inputs/audit/CKD_Proof_Corrections_2026-12-07.md) · [Pila 对 Carlson 定理的陈述](https://people.maths.ox.ac.uk/pila/carlson.pdf)

## 实际受审版本与复算

| 路径 | SHA-256 |
| --- | --- |
| [outputs/theory/C4.md](../theory/C4.md) | 779ef79603dfceff3d53adbbe95906943be87e00887d53ab9f9a2bb9283420a9 |
| [outputs/theory/C4_critical.md](../theory/C4_critical.md) | 84327517763442314a87df1c38654a02e15c2bf2b39b224dcdfc0d8d9f33fe46 |
| [outputs/theory/C4_dynamic_bridge.md](../theory/C4_dynamic_bridge.md) | f21efc7b987dde6b9f7b7e48222428ca61a4edda3284159951929caebf03aa72 |
| [outputs/theory/C4_established_shells.md](../theory/C4_established_shells.md) | 81f04bf2c693d18a3837880c80f0a45b17b19b4ebe464f2ddd4a4a4e78f713e6 |
| [outputs/theory/C4_irregular_regions.md](../theory/C4_irregular_regions.md) | 8e2531267769128f2cdc2953ee0f0a9297fae6a1fe8c3902119031596c6f28e1 |
| [outputs/theory/C4_radial_interface.md](../theory/C4_radial_interface.md) | 77a40257552e2170bae76d61b740af5197621df8f51eee445d7f113246bb78d0 |
| [outputs/checks/C4_certificates.py](../checks/C4_certificates.py) | 6a32bea99ec2b500d1041ef8e88c3c89386c80152bbc39d626837b3a407710c9 |
| [outputs/checks/C4_gap_certificates.json](../checks/C4_gap_certificates.json) | 5c8e4539b516e6b769a079616b67211ae5198471ceeb99b00d10678016d2d713 |
| [outputs/checks/C4_phase_partition.json](../checks/C4_phase_partition.json) | 32db06f2ec2d43a60462b0de8ce1c6e59a95af69cccde1e537a71bd454e6c163 |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
| [outputs/reviews/second_adversarial_check.py](second_adversarial_check.py) | 7a0a6a3d135c2e2b25f044c47737628b9c4d2a8adab5bd768be587a090c458b2 |
