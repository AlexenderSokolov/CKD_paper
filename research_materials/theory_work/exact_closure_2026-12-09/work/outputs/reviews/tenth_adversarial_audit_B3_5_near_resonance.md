# B3.5 正能量近共振、族速率与固定系统对抗审查

**PASS，覆盖冻结 B3.5 合同。** 现稿分别给出固定算术族的实际最坏阶、同一固定系统的无界坏前缀、两种能量退化，以及正能量无共同小除数族的实际增长深度反例。后者排除所有统一几何深度率。精确非几何包络及 B3.6 的上下界配对仍开放。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| B3.5 | f734fa316f2c3a4af5ba746beabeabb97c2249e38b2585dfc17f54153de65494 |

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。冻结 B 卡 §7.5 实际 SHA-256 为 a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/B_PHYSICAL_FAMILY_WORST_CASE.md](../theory/B_PHYSICAL_FAMILY_WORST_CASE.md) | 3b093e7619c908b76768ebd23d0075ab3461c9de1eda5aa373f7c2fec5da5c01 |
| [outputs/theory/B3.md](../theory/B3.md) | a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac |
| [outputs/theory/B2.md](../theory/B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [outputs/theory/B_CONSERVING_MULTIFREQUENCY.md](../theory/B_CONSERVING_MULTIFREQUENCY.md) | ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c |
| [outputs/theory/B_RESONANT_HAAR_MERGE.md](../theory/B_RESONANT_HAAR_MERGE.md) | 0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2 |
| [outputs/theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md](../theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md) | bbd1bedf9a95b94144db42cfc748ecbe12c20dd28372bd69868cc5b7c9c09099 |
| [outputs/reviews/ninth_adversarial_audit_B3_2_growth_layer.json](../reviews/ninth_adversarial_audit_B3_2_growth_layer.json) | 0ae0f0398c378c6132c2d0b974b63e7c0a998a6689ab82f6874c357d8375c1ea |
| [outputs/reviews/ninth_adversarial_audit_B3_5_physical_family.json](../reviews/ninth_adversarial_audit_B3_5_physical_family.json) | c6964ed0aa7dd440f011cdc64c16fca6c4ed8850ce782133cd2fdaaddb60d7fa |
| [outputs/reviews/ninth_adversarial_audit_B3_5_physical_family.md](../reviews/ninth_adversarial_audit_B3_5_physical_family.md) | 0719ce10f7ccf491d5130dfe8743c912286b1645452387cdc8e19ea93ff267dd |
| [outputs/theory/B_NEAR_RESONANCE_DEPTH_WITNESS.md](../theory/B_NEAR_RESONANCE_DEPTH_WITNESS.md) | fe13ce1122bc6ca12001c7d09b09b80477720b9b60963dc22ac9353f6c39b08e |
| [outputs/theory/B_NEAR_RESONANCE_NO_GEOMETRIC_RATE.md](../theory/B_NEAR_RESONANCE_NO_GEOMETRIC_RATE.md) | 00a539b298e96486932276eef93b7c510cae5dc9b941744c60f2d7cf091adbe7 |
| [outputs/reviews/ninth_adversarial_audit_B3_5_physical_family_current.json](../reviews/ninth_adversarial_audit_B3_5_physical_family_current.json) | 8cca9d3de3e6e4408571513cc084487c387a6e2ecca27b719ccda2e98de06691 |
| [outputs/reviews/ninth_adversarial_audit_B3_5_physical_family_current.md](../reviews/ninth_adversarial_audit_B3_5_physical_family_current.md) | 5829602b589a4beb2bba6549738464672ac9aa6c7a73268ae22d6cb2f6b9930c |
| [outputs/reviews/tenth_adversarial_audit_B3_1_b2_dependency_current.json](../reviews/tenth_adversarial_audit_B3_1_b2_dependency_current.json) | 872828f4c80d8153834d573e8573c067a225a00e9b60dc3c4d809163258be954 |
| [outputs/reviews/tenth_adversarial_audit_B3_2_b2_dependency_current.json](../reviews/tenth_adversarial_audit_B3_2_b2_dependency_current.json) | c2b9b220ea44dfc11a6fe0cf495be33c6c9438fe19d2126dd5c4a7c247d84b02 |

## 固定系统、固定族及能量退化

基础族稿现在指定固定 $0<\varepsilon<b$，所以固定物理幅度、实际度量趋零时，必要层数下界 $2\log(b/\varepsilon)/x$ 有严格正系数。固定 $G$ 的幅度族明确给定 $b_+>0$，故放缩后的 $u$ 域可包含 $u=1/\sqrt2$，产生同一 $1/\sqrt{2eL}$ 的绝对最坏误差。纯零成员由零标签及零初始化处理。固定共同算术的紧族仍以 $x=x_-$、$\alpha=\sqrt2-1$ 的同一个实际系统达到短对数区间中 $b q_*^{L(T)}$ 的主项，涵盖所有较晚前缀。这个固定见证承担点态坏前缀结论，与随后随 $T$ 选角的族证据独立。基础稿的 source 退化下界仍由实际 $Q_x^{-1}y$ 的有限因果逆得到。

## 明确的增长深度见证

在固定 $x=16$ 的族内，初态、$A_2$ 和 $B$ 随 $\alpha$ 按同一真实圆轨道给出。实际 $G$、初始物理幅度与标签模保持固定。对 $\alpha_T=\sqrt2/(T5^{L(T)})$，$\delta=2\pi\sqrt2\,5^{-L}$，核差产生 $\|A-C\|\le16\delta^2$。以两个真实残差式的幂差望远镜作归纳，$j$ 次幂差用 $j2^{j-1}\|A-C\|$，并单独加上真实对角差，得到增长见证的式 (4)。这里使用同一物理标签，$C$ 仅是比较矩阵。

对正弦坐标的线性近似 $w_t=b\theta_T(t+1)$，$M_C(t-1)=(t-1)/2$，故主项为 $2^{-L}b\theta_T(T-1)$；严格历史留下的对角输入至多 $2b\delta/T$。代入 (4) 后相对误差由 $T^{-1}+4^L/T+(L+1)4^L\delta^2$ 控制。余弦坐标的常值部分严格满足 $r_{C,T}^{(L)}=-b(M_C^L e_1)_T$，带权行界给 $b3^L/\sqrt T$。相对主项的两个余量分别由 $30^L/\sqrt T$ 与 $(L+1)(4/5)^L$ 消失。故真实二维误差为 $2\pi\sqrt2\,b\,10^{-L}(1+o(1))$。$\alpha_T$ 对全大 $T$ 属合法无理域，同族的固定参考 $\alpha_*$ 有更快的 $bq^L$ 主项。独立用正 Bessel 项和几何余量复算 $1/100<q(16)<1/16$。固定频率和随 $T$ 实例的误差都来自严格过去的真实标签头。

## 同一个正能量族排除所有统一几何率

在固定超越能量的另一族中，Volterra 分母在解析闭盘的模至少 $15/16$。有限前缀对每个 $t$ 是以 $s/t$ 为右端点的积分和，分子、分母的导数各含 $|z_t|$；由 $|z_t|/t=|\delta|/T$，逐槽差至多 $C4^\ell/T$。标签相位是 $z_t+\delta/T$，故初值差为 $O(T^{-1})$。真实一层仍有 $D_Ay$，其带权最大范数有统一常数界。具体地，初值带权范数为 $O(T^{-1/2})$，第 $\ell$ 层的积分差带权范数为 $O(4^\ell/\sqrt T)$，而对角强迫为 $O(1)$。在 $\|I-A\|_*<4$ 下求和并在末槽除以 $\sqrt T$，可得式 (4) 的 $O((1+L)4^L/\sqrt T)$。当 $L=\lfloor\log T/100\rfloor$，$T\ge e^{100L}$，故该上界可压至 $Ce^{-10L}$。

对截断 Taylor 向量，$V(z^j)$ 的最低项是 $z^j/(j+1)$。卷积、积分及形式逆都只引入有理系数和能量 $x$ 的有限多项式。故式 (5) 的谱投影系数在 $\mathbb Q(i)[x]$，对角值 $q_j=j/(j+1)$ 互异。在 $x=0$ 时第 $n$ 个系数明确为 $b i^n/n!$，所以最高谱项的系数多项式非零。手算 $Vz=z/2+x z^3/24+O(z^5)$，给低阶交叉项的符号独立核验。选定能量的阶乘十进制截断有分母至多 $10^{m!}$，对任何假定消失的次数 $d$ 非零整数多项式，其非零截断值至少 $10^{-dm!}$，与截断余量 $O(10^{-(m+1)!})$ 矛盾。实、虚部分分别适用。因此固定任意阶 $n$ 都有真正的 $q_n^L$ 主系数。

两常数估计使用的
$$
v(z)=\frac{2r\,\operatorname{Im}z\,(r^2+|z|^2)}{|r^2-z^2|^2}
$$
在上半盘为非负，直径取零，圆弧取 $1/\sin(\arg z)\ge1$。趋向直径端点时 $|f_L|$ 的连续值至多 $m_L$，且所减的 $v$ 项非负，故次调和最大原理的端点边界也成立。用足够小的固定 Cauchy 圆后，$\sup v\le\epsilon$，得实轴最大值的下界 (7)。对每个目标 $\rho<1$，先取固定小 $\epsilon$，再取固定大 $n$，使该下界的几何底数严格超过 $\max(\rho,e^{-10})$，全晚 $T$ 上离散余量便可吸收。因实角共轭对称，缩至正角不损失上确界。每个 $T$ 的真实有限前缀关于角连续，故可用合法正无理角逼近所取点，得到对全部充分晚 $T$ 的真实族上确界下界。由任选更大的 $\rho$ 可排除任一个先给定的统一 $O(\rho^L)$，也排除该路径上任意正幂的 $T$ 衰减。

冻结 B3.5 要求的固定系统见证、固定参数族最坏例、幅度和算术退化的真实物理限制都已给出。当前下界尚未给出跨角族精确的非几何下降函数，也未分类其他深度路径。
