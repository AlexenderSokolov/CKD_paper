# A2.4 运行最小包络与整数首达重审

**PASS，覆盖完整原合同。** 修订稿对任意合法的原平方包络使用运行最小值。只有已证明原包络非增时，才直接用原包络做相邻整数判定。上一轮的周期二反例按修订规则得到首达 $N=1$。

冻结原题 SHA-256 `775e54f7b084e521665f5f85798b3526bbcff627dadfd281b119af82464943b1`。作者 `chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6`，与本次审稿人不同。本次审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，冻结注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节

- [A2.md](../theory/A2.md)，SHA-256 `a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20`
- [A2_edge_and_integer_contracts.md](../theory/A2_edge_and_integer_contracts.md)，SHA-256 `7578693aec6164a769e6f952a781ce09c4b2d253b9f2e32a4a3584edea23f980`
- [A2_single_frequency_upper.md](../theory/A2_single_frequency_upper.md)，SHA-256 `c788d2d900bc4a61fca1e8691c0c01ce027707469fde88a17693bf3610ea6da6`
- [A2_integer_certificate.md](../checks/A2_integer_certificate.md)，SHA-256 `b919b136c18824e11309431ca932ab81340ec3da1b25e86bb7be31da501c7674`
- [A2_factorial_inversion.md](../checks/A2_factorial_inversion.md)，SHA-256 `b815194cfd18fdb11a4a2733001d06ae71b3c7d6bf85b80473da074b43fbfbc6`
- [A2_near_resonance_witness.md](../checks/A2_near_resonance_witness.md)，SHA-256 `6641af6f0b27faa9ecfab9dcef111720ec9f6942cd8c4ee7a8952d28c24f5e1e`
- [L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md)，SHA-256 `eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645`
- [A_L2_ARITHMETIC.md](../theory/A_L2_ARITHMETIC.md)，SHA-256 `919dee1c66f60ec06426691d5e96cddcde662054f839bb4de0e83d6b8a471314`

冻结 [单频及周期 Hardy 接口](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) 的实际 SHA-256 为 `475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2`。保留注册主入口 A2.md 的稳定版本。第九轮逐式回执遗漏了旧稿把相邻比较用到非单调原包络时缺少前提的问题。本次回执以当前边界稿字节重新签核，旧回执保留为历史记录。 [旧版对抗发现](ninth_adversarial_audit_A_interfaces_A2_4.md)

## 任意合法包络的判据

在同一真实 AR(2)、守恒 $G$、相邻状态物理标签、零初值和单位投影增益下，$D_N^2$ 是实际可见平方 HS 误差，非负且非增。对每个 $k\le N$，$D_N^2\le D_k^2\le U_{\rm sq}(k)$。故 $\widehat U_{\rm sq}(N)=\min_{k\le N} U_{\rm sq}(k)$ 仍是合法上界且非增。有限前缀上的等价精确成立
$$
\widehat U_{\rm sq}(N)\le t
\quad\Longleftrightarrow\quad
\exists\,0\le k\le N:\ U_{\rm sq}(k)\le t .
$$
因此两条包络的首次达标整数相同；所有原包络项均超阈值时，两者均为 $+\infty$。对 $N\ge1$，$\widehat U(N)\le t<\widehat U(N-1)$ 恰好判定共同首达。若原 $U$ 非增，则 $\widehat U=U$，可以直接比较 $U(N),U(N-1)$。允许跳动时，可用 $U(N)\le t$ 与 $\widehat U(N-1)>t$，后一式一次排除所有前步。只知道 $U(N)\le t$，已经给实际首达的充分上界。实际首达的必要、充分相邻条件仍是 $D_N^2\le t<D_{N-1}^2$。

$N=0$ 使用单点比较。实际值为 $V^2$，原包络和运行最小包络在零步都等于 $U(0)$。零步校准后两条判据一致；把校准视作新包络版本，避免把改过的阈值判定归到旧版。非负 HS 包络平方后，比较 $\varepsilon$ 和 $t=\varepsilon^2$ 给相同首达。等号属于通过。$t=0$ 分别要求 $D_N=0$ 与 $U(N)=0$；两者趋零都不足以判定有限首达。常值或零目标可由有限精确公式直接判定，包络可能始终严格正。完整 HS 的静态缺口下方无可达时刻，等于缺口转成可见零阈值，高于缺口须扣平方缺口。

## 周期反例及原题其余分支

真实周期二例取 $\rho=1/4$，归一化标签首两槽为 $-b,b$。真实 Gram 逆给 $V^2/b^2=8/3$，第一步给 $D_1^2/b^2=5/3$，后续平方误差每步乘 $1/16$。旧 adversarial 例的合法原包络前四项除以 $b^2$ 为 $8/3,5/3,8/3,5/768$；取 $t/b^2=2$，原包络在 $N=3$ 与 $N=2$ 的相邻比较虽一过一失，运行最小值在 $N=2$ 已为 $5/3$，故排除 $N=3$。在 $N=1$ 有 $5/3\le2<8/3$，两种定义下本例均在 1 首达。独立有理复算还枚举了 4096 个六步原包络数列及五个阈值，共 20480 组有限比较，和直接首次搜索一致。无穷序列及不可达情形由上面的前缀等价证明。

冻结周期窗 (1) 自身非增，$q$ 个真实根单位槽给静态 $q p_-$ 下界，投影损失比较给每窗的 $e^{-p_-/(4q)}$，其 HS 与平方 HS 的闭式首达保持有效。周期一及唯一动态幅为零时实际特征常值，首个更新拟合；若尚有活动负一角色则按周期二。无理固定轨道保持同一实际 Hardy 尾，有效实输入并精确排除共振时，对正容差可交错搜索严格充分整数。共享幅度、能量和正算术常数的族界，以及有界周期族的共同正类质量下界均保留。跨角的无共同收敛包络使用包含已证近共振见证的族。全部分支继续计真实标签和更新，保留单位口径及实际与充分两种首达。
