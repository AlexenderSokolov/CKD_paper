# A2.4 单频边界和整数首达的独立逐式复核

**PASS。** 零幅、零状态、常值、周期、无理频率、初始已达和静态缺口的口径成立。HS 与平方 HS 的阈值对应完全一致。实际首达与给定充分包络首达已用相邻整数和一个真实周期例严格区分。无数学阻断。

原题 SHA-256 `775e54f7b084e521665f5f85798b3526bbcff627dadfd281b119af82464943b1`。作者 `chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6`。审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`，与作者独立。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`。冻结注册表 SHA-256 为 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节

- [A2.md](../theory/A2.md)，SHA-256 `a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20`
- [A2_edge_and_integer_contracts.md](../theory/A2_edge_and_integer_contracts.md)，SHA-256 `1f494ee71b3afefb2e9a847b509d0b2014b4adde4d40bf1623f0592ab850e10c`
- [A2_single_frequency_upper.md](../theory/A2_single_frequency_upper.md)，SHA-256 `c788d2d900bc4a61fca1e8691c0c01ce027707469fde88a17693bf3610ea6da6`
- [A2_integer_certificate.md](../checks/A2_integer_certificate.md)，SHA-256 `b919b136c18824e11309431ca932ab81340ec3da1b25e86bb7be31da501c7674`
- [A2_factorial_inversion.md](../checks/A2_factorial_inversion.md)，SHA-256 `b815194cfd18fdb11a4a2733001d06ae71b3c7d6bf85b80473da074b43fbfbc6`
- [A2_near_resonance_witness.md](../checks/A2_near_resonance_witness.md)，SHA-256 `6641af6f0b27faa9ecfab9dcef111720ec9f6942cd8c4ee7a8952d28c24f5e1e`
- [L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md)，SHA-256 `eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645`
- [A_L2_ARITHMETIC.md](../theory/A_L2_ARITHMETIC.md)，SHA-256 `919dee1c66f60ec06426691d5e96cddcde662054f839bb4de0e83d6b8a471314`

冻结 [单频及周期 Hardy 接口](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) 实际 SHA-256 `475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2`。原注册主入口是 A2.md，边界稿与该冻结版本合读。

## 物理误差、边界与周期窗口

从归一化单位投影 $E_t=E_{t-1}(I-\nu_t\nu_t^*)$ 得 $D_N^2=V^2-\sum_{t\le N}\|r_t\|^2/\|\phi_t\|^2$。空和对应 $D_0=V$。非负容差 $\varepsilon$ 与 $t=\varepsilon^2$ 的判定相同，初始阈值分别为 $V$ 和 $V^2$。所有更新留在特征张成空间，故完整平方误差另加静态正交缺口 $\Delta_{\rm stat}^2$。完整容差等于静态缺口时须实际达到 $D_N=0$；大于它则可用剩余平方阈值。$V=0$ 当且仅当物理标签对全部访问特征为零，此时可见误差及更新恒零。

常值轨道的非零特征归一化后单维，首个投影更新精确拟合，实际首达为 0 或 1。零状态对应零标签。静态分量与非零旋转并存时在归一化 Gram 抵消，但仍提供实际标签的零频。既约有理频率的 $q$ 个角色按同余类合并全部质量，$q=2$ 合并两个符号系数。整周期给 $q\sum_i|\bar p_i u_i|^2\ge q p_-\|u\|^2$。真实窗损失的平方比较为 $2q^2\Delta$，所以范数每窗至多乘 $e^{-p_-/(4q)}$。平方后相应指数加倍。对 $0<\varepsilon<V$，该包络首达是 $q\lceil (4q/p_-)\log(V/\varepsilon)\rceil$，代入平方阈值是同一整数。

## 首达、无理输入及族

单调实际误差的相邻整数证书为第 $N$ 步不超过阈值、前一步严格超过阈值。包络在前一步严格超阈值只能证明该判据未达标。对跳动的合法包络取历次最小值，单调性保证其仍为真实上界，第一次达标位置与原包络一致。等号达标；当实数相等无需给一般可判定算法时，可交错查询严格证书取得充分整数。零阈值要验证实际精确恢复。

独立选用边界稿的真实周期二轨道，并固定 $a=\sqrt{\log4}/2$，故 $\rho=1/4$。标签按先预测后更新时序给首两归一化标签 $-b,b$。两特征 Gram 逆给 $V^2/b^2=8/3$，首步损失为 $b^2$，随后两条真实误差垂线交替乘 $\rho$。取平方阈值 $2b^2$，得到实际首达 1。周期包络取完整质量下界 $p_-=3/8$ 时，首达为 $2\lceil(32/3)\log(4/3)\rceil=8$。用有理交错对数和复算 $9/32<\log(4/3)<12/32$。该例同时验证了 HS 与平方 HS 的数值对应，以及严格分开的两种首达。

无理频率的原子无重合、Hardy 尾趋零，所以有效实输入下对真实有限前缀交错认证，能在任意正阈值找到某个充分整数。已给有效共同小除数常数时还可以调用 A2.1 的阶乘选阶。其生效比较由 $s_-,s_+,\kappa_0,J$ 控制，$H^2/V^2\le 3/[e^{-2s_+}\min(1,s_-)]$，故配共同初能量上界可统一。周期族 $q\le Q$ 时取 $0,\ldots,q-1$ 的单个原格代表即可给 $e^{-2s_+}\min(1,s_-)^{Q-1}/(Q-1)!$ 的共同下界。族上包络取 $\lfloor N/Q\rfloor$ 及 $Q$ 后仍合法。缺少共同正小除数常数时的无共同收敛包络结论应用于含 A2.2 真实近共振见证的无理圆轨道族。固定无理轨道仍逐个收敛。
