# C4.0 历史球壳补篇逐式复审

**PASS。** 原规范入口与补篇合起来覆盖 C4.0 的历史合同。审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。作者为 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`，本人未参与推导或补篇写作。原注册问题 C4.0 SHA-256 `f1fbfabe0092d889b30ed0c331e256b52b5cd803b9b5c14b61600aeef5097034`。[冻结注册表](../../plan/04_QUESTION_REGISTER.json) · [C 卡 C4.0](../../tasks/C_L3_L4_ALL_REMAINING.md)

| 实际受审路径 | SHA-256 |
| --- | --- |
| [outputs/theory/C4.md](../../outputs/theory/C4.md) | `779ef79603dfceff3d53adbbe95906943be87e00887d53ab9f9a2bb9283420a9` |
| [outputs/theory/C4_critical.md](../../outputs/theory/C4_critical.md) | `84327517763442314a87df1c38654a02e15c2bf2b39b224dcdfc0d8d9f33fe46` |
| [outputs/theory/C4_dynamic_bridge.md](../../outputs/theory/C4_dynamic_bridge.md) | `f21efc7b987dde6b9f7b7e48222428ca61a4edda3284159951929caebf03aa72` |
| [outputs/theory/C4_established_shells.md](../../outputs/theory/C4_established_shells.md) | `81f04bf2c693d18a3837880c80f0a45b17b19b4ebe464f2ddd4a4a4e78f713e6` |
| [outputs/theory/C4_established_shells_addendum.md](../../outputs/theory/C4_established_shells_addendum.md) | `4d7c888b1d466b2bcd790f968c5adb791dc55f23b75d1c575b2297518ec40447` |
| [outputs/theory/C4_irregular_regions.md](../../outputs/theory/C4_irregular_regions.md) | `8e2531267769128f2cdc2953ee0f0a9297fae6a1fe8c3902119031596c6f28e1` |
| [outputs/theory/C4_radial_interface.md](../../outputs/theory/C4_radial_interface.md) | `77a40257552e2170bae76d61b740af5197621df8f51eee445d7f113246bb78d0` |
| [outputs/checks/C4_certificates.py](../../outputs/checks/C4_certificates.py) | `6a32bea99ec2b500d1041ef8e88c3c89386c80152bbc39d626837b3a407710c9` |
| [outputs/checks/C4_gap_certificates.json](../../outputs/checks/C4_gap_certificates.json) | `5c8e4539b516e6b769a079616b67211ae5198471ceeb99b00d10678016d2d713` |
| [outputs/checks/C4_phase_partition.json](../../outputs/checks/C4_phase_partition.json) | `32db06f2ec2d43a60462b0de8ce1c6e59a95af69cccde1e537a71bd454e6c163` |
| [outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md](../../outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | `32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb` |
| [outputs/reviews/second_equation_audit_C4.json](../../outputs/reviews/second_equation_audit_C4.json) | `30a3544386c707fe8501360ed8fc49b8badb021bc994613ddec7d16f8bce43e9` |
| [outputs/reviews/second_equation_audit_C4_0.json](../../outputs/reviews/second_equation_audit_C4_0.json) | `3bdd9dc9633df8cb71f29b4e8ca893b316d91f7b868a0db7dd980c7909e8a407` |

**有限完整壳与子集。** 在一次角径向空间，评价核为 $\sum_{k\ge0}(st)^k/[4^kk!(h+1)_k]$，$h=p/2$。与修改 Bessel 的级数逐项相同。取互异正节点 $s_i$ 时，前 $m$ 个特征系数构成列缩放的 Vandermonde，评价 Gram 矩阵严格正定。常数向量 $1$ 投影至评价向量后能量为 $\mathbf1^\top\mathsf G^{-1}\mathbf1$，余平方 $\delta_m=1-\mathbf1^\top\mathsf G^{-1}\mathbf1$。零化多项式 $\prod_i(1-s/s_i)$ 常数为 $1$，用径向对偶范式可见 $\delta_m>0$。完整壳满足等式，采样子集的闭张成包含于完整闭张成，残余能量只会增大。这个方向也适用于无限 Bessel 壳。

**普通 Bessel 正零点壳。** 对 $a>0$，正半径 $r_j=j_{h,j}/\sqrt a$，$j_{h,j}$ 是 $J_h$ 的第 $j$ 个正零点。$F_a(s)$ 的幂级数是把 $J_h(\sqrt{as})$ 除去其最低幂再归一，故 $F_a(r_j^2)=0$ 且 $F_a(0)=1$。平方系数乘 $4^kk!(h+1)_k$ 得 $(a^2/4)^k/[k!(h+1)_k]$。相邻比 $a^2/[4(k+1)(h+k+1)]\to0$，级数可和，且正项和为 $\Gamma(h+1)(2/a)^h I_h(a)$。一次角提升后的范数给实际 $\|W_g\Pi_{S^\perp}\|_{\rm HS}^2\ge\|W_g\|_{\rm HS}^2/[\Gamma(h+1)(2/a)^h I_h(a)]$，非零目标严格正。[历史快照 `6.13](../../inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) · [普通 Bessel 级数](https://dlmf.nist.gov/10.2.E2) · [正零点](https://dlmf.nist.gov/10.21.i) · [修改 Bessel 级数](https://dlmf.nist.gov/10.25.E2)

**等差严格两侧和临界。** $s_j=j/\rho$。次临界见证 $\sin(\pi\rho s)/(\pi\rho s)$ 的严格型 $\pi\rho<1/2$，径向 Cauchy 控制给加权系数的可和几何尾。临界采用 $\sin(s/2)/(s/2)$ 除以 $\prod_{j=1}^J(1+s/(2\pi j))$，负零点简单、均为可去奇点，正零点全保留，零处值为 1。大圆 $R\ge4\pi J$ 上界为 $O_J(R^{-J-1}e^{R/2})$。Cauchy 取 $R=2k$，平方与 $4^k k!(p/2+1)_k\asymp 4^k k^{2k+p/2+1}e^{-2k}$ 相乘，幂次为 $p/2-2J-1$。$J>p/4$ 足够，边界等式的可和性无法由这一估计决定。

超临界沿任意单位向量 $e$，把 Fock 评价写成 $E_e(t^2)+tO_e(t^2)$。用 $\sum_k |s|^{2k}/(2k)!=\cosh |s|\le e^{|s|}$ 与 $(2k+1)!\ge(2k)!$，两部的 Cauchy–Schwarz 界都是 $\|h_{\rm Fock}\|e^{|s|/2}$。正负壳点同时为零使两部均在 $j/\rho$ 为零。平移缩放 $s=(z+1)/\rho$ 后，整性给闭右半平面全纯，有限指数型且虚轴型 $\le1/(2\rho)<\pi$，零点含全部非负整数，满足所用严格 Carlson 定理。轴点只用奇部在零的线性系数，足以覆盖一次块；$p\ge2$ 时 $w_1w_2$ 仍可遗漏。完整球面逐方向使用奇偶两部，全部实点评价为零即得整 Fock 向量为零。[冻结勘误 D.2–D.3](../../inputs/round2/inputs/audit/CKD_Proof_Corrections_2026-12-07.md) · [Carlson 定理的假设](https://people.maths.ox.ac.uk/pila/carlson.pdf)

**动态语义与采用状态。** 旧主入口注明静态缺口和随机或有序误差适用条件各异，并经 R0.4 指向已审 C0 的 i.i.d. 单位方向、支撑稠密与共同强收敛条件。采用全壳支撑且各壳正概率的独立重启时，归一化方向闭张成为相同 $S$，由 $P_N\cdots P_1\Pi_S\to0$ 强收敛得到实际平方误差的静态极限。确定访问须另核同目标的有序投影积，完整静态覆盖本身不保证该序列恢复。历史 E09 修正、HIST-C3-SHELLS 与 REVIEW-C3-SPARSE 的旧待规范写回、以及当前交替偏移新相图均有各自沿用的版本指向。原 C4.1–C4.5 的逐式回执仍按原字节有效，本复审只判 C4.0 的组合入口。[旧 C0 的重启条件](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) · [R0.4](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md) · [旧命题状态](../../inputs/round2/results/01_claims.csv)
