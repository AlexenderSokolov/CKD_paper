# CKD 第三批逐式审查：旧连续包络与新短步保证

审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。C1.X.1 和 C1.X.2 由 `chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6` 推导，C2.4 由 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab` 推导，C1.X.4 的两名作者为上述两位。本审稿人未参与稿件、数学结果或作者程序的编制。

冻结包复算通过 268 项，清单 SHA-256 `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d`，注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。逐题按排序键、紧凑 JSON、UTF-8 重算合同哈希，并与冻结模板、共享账本和任务卡比对。[注册表](../../plan/04_QUESTION_REGISTER.json) · [冻结 C 卡](../../tasks/C_L3_L4_ALL_REMAINING.md)

| 题目 | 原问题 SHA-256 | 逐式判定 |
| --- | --- | --- |
| C1.X.1 | `2b14e5f455db1e5363fd878af8067ec5eba3f51faac6370ddb3d99ae6d30c84f` | PASS · 固定单位盘旧公式、原锚点、全合法域及分支 |
| C1.X.2 | `cb2780c1c8086923921b091d500b74b8511d0faf9b0babdb8b87268646b727da` | PASS · 两阈值的整数全局认证及紧锚点另版 |
| C1.X.4 | `ccf6a02f0a8f4e08680a0cddccae38588e08dc0fb299ab2804f3ea73d61e130e` | 四层整数 PASS · 完整合同 NEEDS_REVISION，证据呈报缺口见单题回执 |
| C2.4 | `ba237eec880fb1e47c0ec567e5addf1cb0ee34b72d4cfc5f9fc63c6f03c51abd` | PASS · 两阈值均有同口径严格实数改进 |

C1.X.4 版本和首缺口详见[单题回执](third_equation_audit_C1_X_4.md)。

| 实际受审路径 | SHA-256 |
| --- | --- |
| [outputs/theory/C1_actual_error.md](../../outputs/theory/C1_actual_error.md) | `9c9b6a8945c02262a8168e1fc06c43bdd2374e5c450e13c40b0cc1f2d344931d` |
| [outputs/theory/C1_continuous_envelope.md](../../outputs/theory/C1_continuous_envelope.md) | `3445fba62b7c823bcd731bf18fed3b539c307d02bc22783e71c0e80ccc421573` |
| [outputs/theory/C1_efficiency_gap.md](../../outputs/theory/C1_efficiency_gap.md) | `ef8c1d2ab078caf8874c82fa96e7cc21f9e3a5969cd646b0a1f2870964e12dad` |
| [outputs/theory/C1_true_error_bounds.md](../../outputs/theory/C1_true_error_bounds.md) | `cff0462c3625854da29c96f3100cfb42de12858798b1c6020af17b948e5cf7bd` |
| [outputs/theory/C2_constants_finite_N.md](../../outputs/theory/C2_constants_finite_N.md) | `7fcabe752d5a506bc040c14934463344305d185ca70302f7220b8964a1fc9884` |
| [outputs/checks/C1_continuous_certificate.json](../../outputs/checks/C1_continuous_certificate.json) | `29b7370d01aa6377507eabfb3e4099a8f90c7e0c866824f9930a3f4b5a4b4b83` |
| [outputs/checks/C1_register_binding_correction.json](../../outputs/checks/C1_register_binding_correction.json) | `0fd9beb560e83809714de842a1e70bebbad94bdd82bfbee1761e5e257181b6a5` |
| [outputs/checks/C1_true_first_hit.json](../../outputs/checks/C1_true_first_hit.json) | `6973e2c6317f430f5b087593a05a7f0c7b11996e802a6df49ea0159e396eebdf` |
| [outputs/checks/C1_true_first_hit.py](../../outputs/checks/C1_true_first_hit.py) | `f74ff35b86f5ca9d38864b0519b8368c439949b34c3befb9e77f23c874ad39b6` |
| [outputs/checks/C1_true_first_hit_real_check.py](../../outputs/checks/C1_true_first_hit_real_check.py) | `f7e337190a65aca2983071a391a150ac7c09159b15dd2058de4afb8ba03c2e75` |
| [outputs/checks/check_C1_continuous.py](../../outputs/checks/check_C1_continuous.py) | `5bee32eabcff535a1051786e9fec90c9e346235ca46b62bc9b6d3d3e4db79cc2` |
| [outputs/checks/check_C1_continuous_independent.py](../../outputs/checks/check_C1_continuous_independent.py) | `e96dd16176a2307a2f6fed954e1f8fd216f3db427ec855f6b559b73ad776a48e` |
| [outputs/checks/C2_finite_N_certificate.json](../../outputs/checks/C2_finite_N_certificate.json) | `9f2ead134ebe4d1d6bddf97b3b3abec84ce0ae4f409bbad6b0f58c9a048e31ac` |
| [outputs/checks/C2_finite_N_certificate.py](../../outputs/checks/C2_finite_N_certificate.py) | `e7f014a908d27312fbf144bb673c6736ad6df3377f9fccdf53e9454fbd7a400a` |
| [outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md](../../outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | `32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb` |
| [outputs/reviews/first_equation_audit_C1_X_4.json](../../outputs/reviews/first_equation_audit_C1_X_4.json) | `b1ce2e0cf24e07bc56c7747b526ca14d519a76e7b401576c3d7d680b6cc96cae` |
| [outputs/reviews/first_adversarial_audit_C1.X.4.json](../../outputs/reviews/first_adversarial_audit_C1.X.4.json) | `75b79a89bb8581ea7e8315df4a7ac80cfb2c9f6d5dcf62b22c90004e3c115248` |

## C1.X.1 · 同一物理模型、全部合法分支与开端点

在实际 $A_1=0,A_2=-1,G=I_2$ 的单位盘独立重启中，标签为 $-x_{-1}$、一次目标 $W_g=[0,-1]\pi_1$、$a_0=1$。同一个 $N$ 计重启、标签和原 source 更新次数。代入冻结 C0 的 $\ell=1/2,p=2,R_0=1$，得 $a=1/2,A=8,J=(2\sqrt8+1/4)^2=32+2\sqrt2+1/16$，$\beta=1/68$。$\beta$ 落在 $(0,1/3)$ 且 $K_\beta<2$，故原 $\beta$ 常数与同指数的可调公式重合。逐 $\gamma$ 的 C0 递推和 C1 校准式控制同一个 $a_N$，所以对适用分支取下确界合法。每个分支在自己的定义域非增，新增锚点只能降低包络。对每个固定 $N$ 原始、常数和校准分支共享同一物理输入。见[旧 C0 `3](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)、[旧 C1](../../inputs/round2/results/C_L3_L4/C1_FINITE_N.md)。

固定 $\gamma$，比较括号常数偏移。原始偏移是 $1$，锚点提前量是 $(b_\gamma/U_m)^{1/\gamma}-m/\gamma$。因 $J>32$、$\gamma<1/3$，$b_\gamma\ge1+96\gamma$，Bernoulli 给 $b_\gamma^{1/\gamma}\ge97$。将 $u^{-1/\gamma-1}$ 在 $U_{m+1}<u<U_m\le1$ 下界为 $1$，得相邻括号偏移差至少 $[97(U_m-U_{m+1})-1]/\gamma>0$。对旧锚点和更紧 $U'_2$ 逐差核对这一严格不等式。$m=0$ 已支配原始曲线，$m=1,2$ 按定义域依次支配，常数 $U_m$ 被同锚点校准曲线支配。解阈值的长度函数同样满足 $F_2<F_1<F_0<F_{\rm raw}$。$t<U_2$ 令 $F_2>2$，因此两项阈值在 $N<2$ 时全部不可达。

取 $x=1/\gamma$，$K_\gamma-2=16/(x-2)-1$，折点为 $18$。左支 $b(x)=c/(x-3)+16/(x-2)$，右支 $1+c/(x-3)$，$c=3J$。两支连续，消失项的左导数为 $-1/16$，故 $b'$ 右跳 $1/16$。令 $U=U_2$、$h=\log(U/t)$，得
$$
F(x;t)-2=\exp(x\log(b(x)/t))(1-e^{-hx})/x .
$$
因为 $(t/U)^3<(5/7)^3<1/2$，$x>3$ 时因子 $1-e^{-hx}>1/2$。左端 $x\le97/32$ 有 $b>3072$，故 $F-2>6144^3/(2\cdot97/32)>6\cdot10^9$。右端 $x\ge64$ 用 $2^x/(2x)$ 且导数符号由 $\log2-1/x>0$ 确定，亦严格大于 $6\cdot10^9$。左端 $b\to\infty$、右端指数增长，故两端长度趋于无穷。固定 $N$ 的校准分支改写为 $U_m[1+(N-m)x(U_m/b)^x]^{-1/x}$，在两端均趋 $U_m$，所用上界为 $U_m/b\le1$。原始分支左发散、右趋 $1$。这些极限全部在所问阈值以上，且有限端值由原有常数分支覆盖。前一步的全域不通过因此是包络严格大于阈值，合法驻点处的等号则算通过。

## C1.X.2 · 全段导数与相邻整数

令 $L=\log(F-2)$、$u=b'/b$、$q=h/(e^{hx}-1)$。分别求导得
$$
L'=\log(b/t)+xu-x^{-1}+q,\qquad
L''=2u+x(b''/b-u^2)+x^{-2}-q^2e^{hx}.
$$
$L'$ 在折点的右值减左值为 $18/(16b(18))$。两个 $b$ 上分别有 $b$、$b''$ 递减且 $b'$ 递增，故既可由有理式作直接区间评价，也可在各格端点分别取三项的单调上下界。所有区间远离 $3$，使用的 $x,b,t,e^{hx}-1$ 的分母均严格正。两个实现逐段认证 $L'<0$、$L''>0$、$L'>0$、$L'>0$。折点左右分别用各自单侧式。证书四段从 $97/32$ 到 $64$ 无间隙，内段 $[7/2,15/4]$ 端点导数异号，严格凸性给唯一驻点，两端排除和各段符号给全域最小。二分 44 次保留有符号夹逼，最终闭格用全格长度下端作前一步下界，用其中点的长度上端作通过证据。中点倒数在合法 $\gamma$ 开区间。所有判断都对连续整格成立。

生成程序用 $10^{40}$ 的整数端点，乘法四角、除法正分母倒数及向外取整在符号正负时均保区间。$\sqrt2$ 用整数平方根包围。对数先将端点按 $2$ 的整数幂缩至 $[1,2]$，令 $z=(u-1)/(u+1)\in[0,1/3]$，48 项后余项在 $[0,2(1/3)^{97}/(97(1-1/9))]$。缩放指数为负时乘法交换端点。指数取 $y/2^k\in[0,1]$，48 阶尾用下一项 $1/49!$ 与几何公比 $1/50$，平方传播，负指数取正指数的倒数。第二实现对数用 $z=1-1/u\in[0,1/2]$，140 项后余项至多 $1/(141\cdot2^{140})$。对 $y\ge0$，取 $K=2^{100}$，从 $0\le y-K\log(1+y/K)\le y^2/(2K)=\Delta$ 得 $(1+y/K)^K\le e^y\le(1+y/K)^K/(1-\Delta)$，并显式检查 $\Delta<1$，再用 $2^{200}$ 栅格全程向外平方。这两套算术来自同一作者，本回执另外独立核对公式、符号、正分母及所用余项。

| 第 2 步锚点 | $t$ | 首充分整数 $N$ | $N-1$ 的严格正长度裕量大于 | 通过见证距 $N$ 的裕量大于 |
| --- | --- | ---: | ---: | ---: |
| 冻结 | $1/2$ | 349,270,773 | 0.004317 | 0.995652 |
| 冻结 | $1/4$ | 5,611,171,495 | 0.932556 | 0.066905 |
| 更紧 | $1/2$ | 349,270,770 | 0.449601 | 0.550368 |
| 更紧 | $1/4$ | 5,611,171,493 | 0.279790 | 0.719670 |

包根分别运行 `python -B outputs/checks/check_C1_continuous.py --check` 和 `python -B outputs/checks/check_C1_continuous_independent.py`。前者按字节校验证书，后者从有理端点重做各段及相邻整数。另按有理数核对存档裕量和新锚点来源。

注册表绑定勘误准确。历史真实误差证书的 `question_register_sha256` 值在 `cdacba` 处缺 `ac`，实际为 62 位。勘误件的历史值与原字段一样，证书字节哈希与两份既有实际误差审查相符，权威值与现注册表相符。此项只校正引用，用于计算的第 2、4、8 步区间保持已审字节。

## C2.4 · 同域对比与新保证

先独立排除整个旧实数样本短域。对 $0<\gamma\le1/6$，$g(\gamma)=\gamma2^{1/\gamma}$ 的导数为 $2^{1/\gamma}(1-\log2/\gamma)<0$。$U_m>7/10$、$t\le1/2$、$b_\gamma\ge1$，所以 $F_m>(64/6)[1-(5/7)^6]=1088256/117649>8$。对 $1/6\le\gamma<1/3$，$\gamma/(1/3-\gamma)\ge1$，因而 $b_\gamma\ge1+J>33$，得 $F_m>(66^3/6)[1-(5/7)^3]=10445688/343>8$。未校准分支由同指数 $m=0$ 支配，原 $\beta$ 在第一段，所有旧常数高于两个阈值。统一严格下界已经证明独立于旧最优值证书的旧实数长度 $>8$。

真实二阶矩链的 $a_N$ 非增。因此同一算法在 $N\ge4,8$ 分别可用认证的 $U_4=0.483846180485$、$U_8=0.247272149036$。与旧包络取逐点最小是有效上界。旧包络在 $N\le8$ 都未过两阈值，且 $1/4<U_4<1/2$、$U_8<1/4$，所以新包络的实数充分长度和整数首充分数都是 $4,8$，两档严格改进。对非整数 $N$，比较的是解析延拓的充分长度；实际迭代只在整数 $N$ 上使用。前一步的真实下端另保证两个整数恰为实际首达。包根运行 `python -B outputs/checks/C2_finite_N_certificate.py`，精确有理结果与存档一致。这里改进来自真实短步锚点，沿用旧公式其余常数，无需逐个改造其它候选界。
