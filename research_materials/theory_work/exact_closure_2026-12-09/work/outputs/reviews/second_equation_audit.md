# CKD 第二批逐式独立审查

审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。A3.1、A4.1–A4.3 数学作者为 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5`，C4.0–C4.5 作者为 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`，B3 常值稿数学作者为 `chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5`。运行环境读回审稿人 ID 与三名作者不同。本人未参与作者稿的推导与证书编制。

## 判定、合同及证据版本

包根运行 `python -B scripts/verify_package.py`，268 项无失败。包清单 SHA-256 为 `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d`，注册表 SHA-256 为 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。每题哈希按冻结注册项排序键、保留 Unicode、紧凑 JSON 的 UTF-8 字节重算，与模板及共享账本相符。各题原文见[冻结注册表](../../plan/04_QUESTION_REGISTER.json)和 [A 卡 ``6–7](../../tasks/A_L1_L2_ALL_REMAINING.md)、[C 卡 C4](../../tasks/C_L3_L4_ALL_REMAINING.md)、[B 卡 ``2、5、7](../../tasks/B_DEPTH_ALL_REMAINING.md)。

| 题目 | 原问题 SHA-256 | 逐式判定 |
| --- | --- | --- |
| A3.1 | `cc112be7f7711504ab851f079d7343ae46cdebba7d7ed007a1e4682481371942` | PASS · 全 $\lambda>0$ 的实际归约 |
| A4.1 | `3fbdc9a7e0f8dffaee5a903126c901c4a55c524930f39c91167e14ec1ad635d6` | PASS · 首两步缺陷与区间严格符号 |
| A4.2 | `b2addb1fd643136a6201a79b8a41a196a6fd26526b4258acea9d94d903cad386` | PASS · 同一区间的平方 Gram 全尾 |
| A4.3 | `61b01112d561a88669ca3d354385e7c45f22e69003fbbaf758689229e1722407` | PASS · 全区间、全 $N\ge2$ 的可见 HS 定理 |
| C4.0 | `f1fbfabe0092d889b30ed0c331e256b52b5cd803b9b5c14b61600aeef5097034` | NEEDS_REVISION · 历史归档缺无限 Bessel 正零点壳等入口 |
| C4.1 | `9da5fe8661b9d144310e4cfe8b90a3ebbef0ad9bdf0c789bdb9a184e0cef1436` | PASS · 一次角提取、径向范数与真实物理缺口 |
| C4.2 | `9d07736ab67e1b1e62e49a64ea90bf025d7d03c7e251fac5d1fb0182ac0616de` | PASS · 严格两侧，Green 系数 $1/(2\pi)$ |
| C4.3 | `44082807862958c71bb52e701dd0f1c9bad9cbd823a31ea92c517e433e3e19d4` | PASS · 临界负零点对消与可和尾 |
| C4.4 | `2a92d396fb2213f10222e5c24e6f7c92c27c7c14ae73e51e91aaa9d96596696a` | PASS · 完整相图及全尾定量证书 |
| C4.5 | `7aa8893dd2ce3770fc35c1d5f437c65a91d2f3d78267158481865bbdf6abefe3` | PASS · 全支撑 i.i.d. 接桥及确定访问范围 |
| B3.4 | `e3d939ad00a496b2f8b7da0af90dd1dab65b2b2b2e2aa8966f617de9ab03456d` | 常值子域 PASS · 整题 NEEDS_REVISION / PARTIAL |
| B3.3-universal | `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1` | source 反例 PASS · 整题 NEEDS_REVISION / PARTIAL |

受审产物按真实路径绑定。C4.1–C4.5 的逐题 PASS 针对各自合同。C4.0 同批附件纳入版本绑定，其历史归档缺口有单独判定。B3.3-universal 注册入口 `outputs/theory/B3.md` 当前未合流，记录的是整合结构，常值 source 反例的实际证据见表。

| 组别 | 路径 | SHA-256 |
| --- | --- | --- |
| A | [outputs/theory/A3.md](../../outputs/theory/A3.md) | `5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588` |
| A | [outputs/theory/A4.md](../../outputs/theory/A4.md) | `9e71d1f1a71b437c3d4d730bbb85b7365b1d265a9c2e6f4c3a8f010e4e55b205` |
| A | [outputs/checks/A3_physical_reduction.md](../../outputs/checks/A3_physical_reduction.md) | `a3e6c169092fa1119c632fa31ce6ec8cff0dcd662b9db1aae9b266214471f965` |
| A | [outputs/checks/A4_interval_certificate.json](../../outputs/checks/A4_interval_certificate.json) | `e083665bc17598c5618e2ab88f9da0fd36e16406513bc3a6890c4a777e18bae7` |
| A | [outputs/checks/A4_prefix_formula.md](../../outputs/checks/A4_prefix_formula.md) | `9e26b6da0cea4351ee7eea230c9dc8895dbd0690e2076a777efa562de9830337` |
| A | [outputs/checks/A4_uniform_tail.md](../../outputs/checks/A4_uniform_tail.md) | `f925c0715b2d6e7c442a370baea545455ee459f7f2198ce558189c5235ece723` |
| C4 | [outputs/theory/C4.md](../../outputs/theory/C4.md) | `779ef79603dfceff3d53adbbe95906943be87e00887d53ab9f9a2bb9283420a9` |
| C4 | [outputs/theory/C4_critical.md](../../outputs/theory/C4_critical.md) | `84327517763442314a87df1c38654a02e15c2bf2b39b224dcdfc0d8d9f33fe46` |
| C4 | [outputs/theory/C4_dynamic_bridge.md](../../outputs/theory/C4_dynamic_bridge.md) | `f21efc7b987dde6b9f7b7e48222428ca61a4edda3284159951929caebf03aa72` |
| C4 | [outputs/theory/C4_established_shells.md](../../outputs/theory/C4_established_shells.md) | `81f04bf2c693d18a3837880c80f0a45b17b19b4ebe464f2ddd4a4a4e78f713e6` |
| C4 | [outputs/theory/C4_irregular_regions.md](../../outputs/theory/C4_irregular_regions.md) | `8e2531267769128f2cdc2953ee0f0a9297fae6a1fe8c3902119031596c6f28e1` |
| C4 | [outputs/theory/C4_radial_interface.md](../../outputs/theory/C4_radial_interface.md) | `77a40257552e2170bae76d61b740af5197621df8f51eee445d7f113246bb78d0` |
| C4 | [outputs/checks/C4_certificates.py](../../outputs/checks/C4_certificates.py) | `6a32bea99ec2b500d1041ef8e88c3c89386c80152bbc39d626837b3a407710c9` |
| C4 | [outputs/checks/C4_gap_certificates.json](../../outputs/checks/C4_gap_certificates.json) | `5c8e4539b516e6b769a079616b67211ae5198471ceeb99b00d10678016d2d713` |
| C4 | [outputs/checks/C4_phase_partition.json](../../outputs/checks/C4_phase_partition.json) | `32db06f2ec2d43a60462b0de8ce1c6e59a95af69cccde1e537a71bd454e6c163` |
| B3 | [outputs/theory/B_SOURCE_MATCHEDROW.md](../../outputs/theory/B_SOURCE_MATCHEDROW.md) | `0ebb6d8f12090aa0ccb5030043d1bd55728cc732e1ea5f1530b8379ede44d44b` |
| B3 | [outputs/checks/B3_source_necessity.md](../../outputs/checks/B3_source_necessity.md) | `76a8e9328c9a3c7ea6c909bee40ac1bcd0f7537347a1a63d0376217f27abce0e` |
| 审稿复算 | [outputs/reviews/second_equation_audit_check.py](../../outputs/reviews/second_equation_audit_check.py) | `4d71a5a2a8180c98f1ae1411ddcc3cef2fcbb115fdf49be46bb8a0af71a02157` |

在包根运行 `python -B outputs/reviews/second_equation_audit_check.py`。审稿检查器不导入作者程序，独立核对 A4 有理常数、C4 六条证书及分区、B3 的 204 个有理 $(T,L)$ 对。另以只读模式运行作者 `python -B outputs/checks/C4_certificates.py`，两份已保存 C4 证书逐字节匹配。全域判断依据下列解析推导。

## A3.1 · 全 $\lambda>0$ 的物理归约

$x_t=\lambda^t$ 从实际初态及 $(1+\lambda)x_t-\lambda x_{t-1}$ 逐步给出，$Z_t=q_t(\lambda,1)$、$q_t=\lambda^{t-1}$、$BZ_t=\lambda^{t+1}$，且下一状态按 $(x_{t+1},x_t)$ 拼接。$G=(2\log2/5)I_2$ 不随 $\lambda$ 改变。用实际核得到 $K_{ts}=\exp(a_\lambda q_tq_s)$、$\kappa_t=\exp(a_\lambda q_t^2)$、$a_\lambda=(2\log2/5)(\lambda^2+1)$。读出一次特征块得唯一标签。展开过去的更新行得 $r_t=y_t-\sum_{s<t}r_s K_{ts}/\kappa_s$。除以 $\sqrt{\kappa_t}$ 后，每个系数变成 $g_{ts}=K_{ts}/\sqrt{\kappa_t\kappa_s}=\exp(-a_\lambda(q_t-q_s)^2/2)$，因而 $d_t=b_t-\sum_{s<t} d_s g_{ts}$，$b_t=y_t/\sqrt{\kappa_t}$。首槽和为空。$r_t=\sqrt{\kappa_t}d_t$，相对指标为 $|d_t|/b_t$，全域 $b_t>0$。由 $E_t=E_{t-1}(I-\nu_t\nu_t^*)$ 分解定义域得平方预算 $\sum_{t\le N}d_t^2=\|W_g\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2$。白化一次块给 $\|W_g\|_{\rm HS}^2=((1+\lambda)^2+\lambda^2)/g_*$。$\lambda=1$ 轨道恒定，$\lambda<1$ 的实际轨道衰减，伴随根 $1$ 仍存在。此项交付归约，整个绝对及相对 L1 成功集合仍属父题。

## A4.1–A4.3 · 首缺陷和全尾

固定同一物理族和同一度量。实际前两次更新 $W_2=d_1\nu_1^*+d_2\nu_2^*$，所以
$$
d_1=b_1,\quad d_2=b_2-b_1g_{21},\quad E_2\nu_1=b_1g_{21}^2-b_2g_{21}.
$$
在 $\lambda=2$，$\beta=(\lambda^2+1)/5=1$，$(b_1,b_2,g_{21})=(2,1/2,1/2)$，故 $d_2=-1/2$、首缺陷 $1/4$。平方式第一指数为 $F=\beta+2\beta(\lambda-1)^2$，第二指数为 $J=\beta\lambda^2+\beta(\lambda-1)^2$。令 $l=199/100$、$u=201/100$，两指数在该区间递增。复算 $F(u)=766145601/250000000<46/15$，$J(l)=1225194301/250000000>49/10$。正项用 $2^{-F}>21/176$，被减项用 $2^{-J}<59/1760$，来自 $22^{15}>2\cdot21^{15}$、$59^{10}>2\cdot55^{10}$。两项分别用 $l^2$ 下界和 $u^3$ 上界，故有严格首缺陷下界 $352505541/1760000000>1/5$。

平方 Gram 指数 $h_i=2\beta(q_i-1)^2$。其增量恒等于 $2\beta(\lambda-1)q_i((\lambda+1)q_i-2)$。当 $i\ge3$，各因子取 $\lambda=l$、$q_i=l^2$ 的共同下界即为正，且初项和增量各大于 $17$，复算为 $43461348588801/2500000000000$ 和 $1913628929655118401/25000000000000000$。于是 $h_i\ge17(i-2)$，整条平方 Gram 尾至多 $1/(2^{17}-1)$。由 $\log2>2/3$ 得目标 HS 平方预算 $<50$，Cauchy–Schwarz 累计扰动至多 $\sqrt{50/131071}<1/50$。对每个 $N\ge2$，
$$
E_N\nu_1=E_2\nu_1-\sum_{i=3}^N d_i g_{i1}
>\frac{317305541}{1760000000}>\frac9{50}.
$$
$N=2$ 尾为空。$\nu_1\in S_\lambda$ 且为单位向量，故该式是可见 HS 误差的下界。全尾统一且无须比较不同 $\lambda$ 的 $S_\lambda$，闭区间内含 $2$。此结果的指标是可见 HS，与全 $\lambda$ 的逐步原单位及相对 L1 成功集合分立。

## C4.0 · 历史归档核对

**NEEDS_REVISION，首缺在历史无限 Bessel 正零点壳的归档。** 当前稿列出单壳和有限壳的 $I_h$ 型径向再生核，冻结合同还要求无限 $J_h$ 正零点壳的规范、零化函数、范数及正缺口。令 $h=p/2$、$a>0$，$j_{h,m}$ 为 $J_h$ 的第 $m$ 个正零点，$r_m=j_{h,m}/\sqrt a$。取
$
F_a(s)=\sum_{k\ge0}\frac{(-as/4)^k}{k!(h+1)_k}.
$
由普通 Bessel 级数，$F_a(s)$ 于正 $s$ 等于归一化的 $J_h(\sqrt{as})$，故零化所有 $r_m^2$ 且 $F_a(0)=1$。径向平方范数为 $\sum_{k\ge0}(a^2/4)^k/[k!(h+1)_k]=\Gamma(h+1)(2/a)^h I_h(a)<\infty$，其倒数给归一化平方缺口的正下界。此证据属历史归档。见[冻结快照 §6.13](../../inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md)、[DLMF 的 J 级数](https://dlmf.nist.gov/10.2.E2)、[正零点](https://dlmf.nist.gov/10.21.i)和[I 级数](https://dlmf.nist.gov/10.25.E2)。

现稿有限壳 Gram 式正确。互异正节点前 $m$ 个坐标给 Vandermonde，从而严格正定。完整壳的归一化平方缺口 $\delta_m=1-\mathbf1^\top\mathsf G^{-1}\mathbf1$ 严格正，因为可行多项式 $\prod_i(1-s/s_i)$ 的常数项为 1。采样子集的闭张成更小，$\delta_m$ 只作为其下界，这条适用条件仍须入稿。等差严格次临界的 sinc 型为 $\pi\rho<1/2$，临界消去有限负根的界为 $O(R^{-J-1}e^{R/2})$，$J>p/4$ 给可和性。严格超临界的 Carlson 入口须明示沿方向的奇偶整函数、$z\mapsto(z+1)/\rho$、闭右半平面全纯、指数型有限、虚轴型 $\le1/(2\rho)<\pi$ 及全部非负整数为零。轴点用奇部推出一次块，$w_1w_2$ 在 $p\ge2$ 仍遗漏，完整壳由各方向的奇偶两部推出全空间覆盖。当前稿的已有等差结论有来源，Carlson 条件和有限子集边界仍未落实到规范正文。旧账本的 checked 与待规范采用状态保持历史含义。见[C0 的 E09](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)、[补证 D.2–D.3](../../inputs/round2/inputs/audit/CKD_Proof_Corrections_2026-12-07.md)和[Carlson 的假设](https://people.maths.ox.ac.uk/pila/carlson.pdf)。

## C4.1 · 一次角分量和物理平方缺口

奇数、偶数 $j$ 分别产生 $(2n+3/4)/\rho$ 和 $(2n+9/4)/\rho$，从 $n=0$ 起，原点不在壳中。白化 Fock 的单项式配对是 $\alpha!$，故乘 $w\cdot w$ 的伴随为 $\Delta$。令 $R_k=(e\cdot w)(w\cdot w)^k$，直接微分得 $\Delta R_k=4k(k+p/2)R_{k-1}$。次数相互正交且 $\|R_0\|^2=1$，故 $\|R_k\|^2=4^kk!(p/2+1)_k$。对径向 $F$，Cauchy–Schwarz 配 $(p/2+1)_k\ge k!$ 给 $|F(s)|\le\|F\|_{\rm rad}e^{|s|/2}$，同一估计控制紧集尾。

对奇次齐次项 $P_{2k+1}$，正态分部积分给 $\mathbb E[(e\cdot\xi)P(\xi)]=\mathbb E[\partial_eP(\xi)]=\langle P,R_k\rangle/(2^kk!)$。把正态分为径向和方向，$\mathbb E\|\xi\|^{2k+2}=p\,2^k(p/2+1)_k$，故 $p\int(e\cdot\omega)P(\omega)d\sigma=\langle P,R_k\rangle/\|R_k\|^2$。偶次项消失。逐壳展开可用 Fock Cauchy–Schwarz 一致尾互换和积分，得 $p\int(e\cdot\omega)H(r\omega)d\sigma=rF(r^2)$，其中 $L_e F$ 正是投影到 $\overline{\operatorname{span}}\{R_k\}$。因此 $H$ 在全壳为零时，$F$ 零化所有 $s_j$ 且常数项保持 $\langle H,L_e\rangle$。反向将可行 $F$ 提升成 $L_e F$。按投影的对偶范数，两方向给出单位一次目标平方缺口等于所有可行 $F$ 的 $|F(0)|^2/\|F\|_{\rm rad}^2$ 上确界。旋转不变性使其与 $e$ 无关。实际读出 $BG^{-1/2}\pi_1$ 按行求和，故输出 HS 平方缺口为该量乘 $\|W_g\|_{\rm HS}^2$，零目标直接为零。

## C4.2 · 双正弦和 Green 常数

两个正弦的零点格分别是 $(2n+3/4)/\rho$ 和 $(2n+9/4)/\rho$，$n\in\mathbb Z$。两格位移 $3/(2\rho)$ 不等于步距 $2/\rho$ 的整数倍，故零点简单。第二格还含额外正零点 $1/(4\rho)$，不会破坏零化。两相位给 $|Z_\rho(0)|=\sin(3\pi/8)\sin(\pi/8)=\sqrt2/4$。分别用 $|\sin(x+iy)|\le e^{|y|}$ 得 $|Z_\rho|\le e^{\pi\rho|\Im s|}$。严格次临界选择 $\pi\rho<\tau<1/2$，Cauchy 半径 $k/\tau$ 后，与 $k!\le e\sqrt{k}(k/e)^k$ 及 $(p/2+1)_k\le(2k)^d k!/d!$ 相乘，得到系数加权项 $O((4\tau^2)^kk^{d+1})$，$d=\lceil p/2\rceil$。于是归一化零化函数有有限范数，物理非零目标的平方缺口为正。

严格超临界情形，假设存在 $F(0)\ne0$ 的可行 $F$。记 $u=\log|F|$，上界为 $C_F+|s|/2$。在右半圆环用调和权 $v(x,y)=x/(x^2+y^2)-x/R^2$，其非负性来自 $x\ge0$、$|s|\le R$。验算外圆 $\partial_n v=-2\cos\theta/R^2$，虚轴外法向为 $-\partial_x$，故 $\partial_n v=-(t^{-2}-R^{-2})$。以 $\int(v\partial_n u-u\partial_n v)=0$ 写第二 Green 恒等式，内部零点的挖孔用朝内法向贡献 $-2\pi m v(z)$。内圆半径固定且避开零点，贡献 $O_{F,\epsilon}(1)$。轴上零点的小半圆因 $v=O(r)$、$u=O(1+|\log r|)$、$\partial_n u=O(1/r)$，边界影响 $O(r(1+|\log r|))\to0$。因此
$$
\sum_{\Re z>0,\,\epsilon<|z|<R}m_z v(z)
=\frac1{\pi R}\int_{-\pi/2}^{\pi/2}u(Re^{i\theta})\cos\theta\,d\theta+
\frac1{2\pi}\int_{\epsilon<|t|<R}u(it)(t^{-2}-R^{-2})dt+O_{F,\epsilon}(1).
$$
取避开零点模长的 $R\to\infty$。外圆项有界。竖边上、下两侧各有 $(1/2)\log R+O(1)$ 的线性增长上界，因为 $|t|/2$ 与 $t^{-2}$ 相乘，并且 $-R^{-2}$ 部分就线性项只贡献有界量。乘 Green 系数后，总对数项是 $\log R/(2\pi)$。所需正实零点的子和为 $\rho\log R+O_{\rho,\epsilon}(1)$，由 $1/s_j=\rho/j+O_\rho(j^{-2})$、计数 $\rho R+O(1)$ 及 $\sum_{s_j<R}s_j/R^2=O_\rho(1)$ 得到。内部余下零点因 $v\ge0$ 只增大左侧。故 $\rho\le(2\pi)^{-1}$，超临界不存在常数项非零的可行见证。结论恰是一次块零缺口。

## C4.3–C4.4 · 临界对消、全尾及相图

第一格的头 $J$ 个负根是 $-b_m=-(2m-3/4)/\rho$，均简单且与正壳分离。除以 $\prod_{m=1}^J(1+s/b_m)$ 后填补可去奇点，保留 $F(0)=1$ 和全部所需正零点。与 sinc 的临界估计不同，此处原双正弦界只有指数增长，除法提供 $R^{-J}$。若 $u\ge b_J$、$R\ge2u$，反三角不等式给 $|1+s/b_m|\ge R/(2b_m)$。因此 $\sup|F|\le C R^{-J}e^{R/2}$，$C=4(2u)^J$。取 $d=\lceil p/2\rceil$、$J=\lceil(d+3)/2\rceil$、$K=\max(2,d,\lceil u\rceil)$。对 $k\ge K$ 以 $R=2k$，Cauchy 平方和阶乘上界相乘得
$$
4^kk!(p/2+1)_k|a_k|^2
\le (9\,2^d C^2)/(d!\,2^{2J})\,k^{d+1-2J}.
$$
这里 $k!$ 的不等式由 $\log$ 的凹性和端点梯形积分下界得到。因幂次至多 $-2$，用 $1/[k(k-1)]$ 望远镜得到整个无穷尾的上界 $9\,2^d C^2/[d!\,2^{2J}(K-1)]$。对 $0\le k<K$ 固定半径 $2K$，$k!\le K^k$、$(p/2+1)_k\le(2K)^k$，故有限部分至多 $C^2(2K)^{-2J}9^K(2^K-1)$。两部分之和 $U(p,u)$ 给归一化缺口平方至少 $1/U$。实际输出缺口至少 $\|W_g\|_{\rm HS}^2/U$。任何正 $\rho$ 都可选有理下界 $r\in(0,\rho]$ 取 $u=(2J-3/4)/r$，临界示例的 $r=7/44$ 由 $\pi<22/7$ 合法。检查器复算两份 JSON 的四个证明哈希及六组 $K,J$、有限项、全尾与倒数。证书的有限行用来核算共同解析公式。

相图正区为 $0<\rho\le1/(2\pi)$，零区为 $\rho>1/(2\pi)$，前者的严格正依赖实际非零目标。另若 $S_m$ 为前 $m$ 个完整壳的闭张成，$m'\ge m$ 时投影差平方等于两投影能量之差，故投影列 Cauchy。极限在 $\overline{\bigcup S_m}$ 内，其残余与每个 $S_m$ 正交，因而极限是整个 $S_\rho$ 的投影。有限输出行之和给真无限缺口的单调上逼近。正下界另由零化见证给出。

## C4.5 · 随机重启与确定访问

$r_j$ 严格递增且趋于无穷，并集局部有限且闭。每壳的 $q_j>0$ 及完整角向支撑让每个壳点邻域有正质量。连续归一化的 $\nu(w)$ 推送后，支撑是原支撑像的闭包，因归一化非零，单位方向闭张成就是 $S_\rho$。任意独立抽取的白化 $w$ 用 $G^{-1/2}w$ 作合法相邻初态，唯一标签为 $B G^{-1/2}w$，先预测后更新。已审 C0 在这个单位方向 iid 支撑下给 $P_N\cdots P_1\Pi_{S_\rho}\to0$ 的共同概率一事件。投影保持 $S_\rho$ 并固定其正交补，有限输出和平方 HS 能量支配给 $W_N\to W_g\Pi_{S_\rho}$ 几乎必然且均方，$a_N$ 收敛至静态平方缺口。归一化内积界为一，无径向矩前提。

对固定超临界 $\rho$，若仅要求所有 $q_j>0$，权重族也不具有统一趋零的保证。可把权重 $1-\eta$ 放第一壳，其余正权重合为 $\eta$。前 $N$ 步全取第一壳的事件概率为 $(1-\eta)^N$，该事件上的误差至少为单壳正缺口。让 $\eta\downarrow0$ 即得说明。确定访问的可用条件是指定目标上的有序投影强极限。窗口的 Gram 下界需要匹配固定可见子空间及所用起点，抽象方向反例仅支持其自己的量词。稿件的动态结论保留这些范围边界。

## B3.4 与 B3.3-universal · 已证常值分支

$x_{t+1}=x_{t-1}$ 的伴随矩阵交换坐标，保持 $G=I_2$，固定 $b\ne0$ 的 $z=(b,b)$ 是该紧致有限频域允许的直流轨道。核权归一化得 $Q_{ts}=1$ 对 $s\le t$，matched row 共享含对角的 $t$ 作分母，$A_{ts}=1/t$。标签头只看 $s<t$，首槽预测保持零，末槽使用 $T-1$ 个已见标签，物理真值为同一 $b$。两不动点方程同为 $\sum_{s\le t}v_s^*=(t-1)b$，即 $v^*=b(\mathbf1-e_1)$、$r^*=be_1$。从零初始化，$r^{(L)}=r^*+M^Lv^*$，$M=I-Q$ 或 $I-A$。

Source 的严格下三角路径权全为 1。物理终点 1 的贡献被 $v_1^*=0$ 去掉，从 $\{2,\ldots,T-1\}$ 任选 $L$ 个索引便给唯一降序路径，故 $r_T^{(L)}=(-1)^L\binom{T-2}{L}b$。$T\ge2$，$L=0$ 为空路径，$L\ge T-1$ 值零。故 $\varepsilon<|b|$ 时首层恰 $T-1$，同时固定系统在 $T\to\infty,L=T-2$ 时误差幅恒为 $|b|$。无界的是路径下标，误差保持正。该固定域内反例否定 source 的任意联合路径收敛，未判 matched row 的相应原命题。

Matched row 用 $u_t^{[j]}=\binom{t-1}{j-1}$。前缀求和恒等式给 $Au^{[j]}=u^{[j]}/j$，特征矩阵单位下三角可逆。$e_1=\sum_j(-1)^{j-1}u^{[j]}$，$M\mathbf1=0$，于是对正 $L$、$T\ge2$，
$$
r_T^{(L)}/b=\sum_{j=2}^T(-1)^j\binom{T-1}{j-1}(1-1/j)^L.
$$
$L=1$ 的行递推给 $b/T$，$T=2$ 给 $b2^{-L}$。对 $L\ge2$，乘 $T\,\operatorname{lcm}(1,\ldots,T)^{L-1}$ 得整数和。令 $m=2^k\le T<2^{k+1}$，$j\ne m$ 时 $(\operatorname{lcm}/j)^{L-1}$ 偶，$j=m$ 的项是奇数，因为 $(1+X)^T\equiv(1+X^m)(1+X)^{T-m}\pmod2$ 给 $\binom Tm$ 奇，且其余两因子奇。故无有限正层误差为零。$L=0$ 残差为 $b$，$T=1$ 所有层亦为 $b$。固定 $T$ 时最慢特征值 $1-1/T$ 的实际初始系数为 $(-1)^T b$，末槽坐标为 $1$，且 $r_T^*=0$。其余项绝对和至多 $|b|(2^{T-1}-2)(1-1/(T-1))^L$，故固定 $T$ 的渐近主项及小容差层数成立，常数依赖 $T$。

非常值的一般因果 $Q$ 在 $L=T-2$ 只剩唯一落到槽 2 的长轨迹，得到稿内产品式。展开 $\log Q_{j,j-1}$，相邻能量差望远镜给同一核产品的弦长表达式。第一个仍缺的 B3.4 数学接口，是冻结非退化物理轨道上标签加权的有序三角路径和的带符号界，以及与 $r_T^*$ 的相消控制。B3.3-universal 首缺 matched row 在同一冻结域上的任意联合路径判定。两个整题保持 PARTIAL。
