# 第三轮对抗审查：单位盘旧连续包络及 C2 新锚点

独立审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。冻结校验 268 项通过。清单 SHA-256 为 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d，注册表 SHA-256 为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740。

| 冻结问题 | 原合同 SHA-256 |
| --- | --- |
| C1.X.1 | 2b14e5f455db1e5363fd878af8067ec5eba3f51faac6370ddb3d99ae6d30c84f |
| C1.X.2 | cb2780c1c8086923921b091d500b74b8511d0faf9b0babdb8b87268646b727da |
| C2.4 | ba237eec880fb1e47c0ec567e5addf1cb0ee34b72d4cfc5f9fc63c6f03c51abd |

C1.X.1、C1.X.2 和 C2.4 均 PASS。C1.X.1/.2 的作者为 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6，C2.4 的作者为 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。审稿人未参与上述推导。另见 [C1.X.4 四层回执](third_adversarial_audit_C1.X.4.md) 与 [C4.0 历史补审](third_adversarial_audit_C4.0.md)。

## C1.X.1 旧分支、开域与折点

固定真实单位盘、$B=(0,-1)$、$G=I_2$、原 i.i.d. 单行重启标签和同一个 $a_N$。冻结 $(U_0,U_1,U_2)=(1,86787945/10^8,71356243/10^8)$，保留原 $\beta=1/68$、原始、常数和各合法 $m$ 的校准曲线。每条均是同一算法上界，取下确界仍是上界。已有分支非增，新增合法分支只扩展集合。原 $\beta$ 的 $K_\beta<2$，故其常数与连续公式在该点重合。

从 $J>32$ 得 $b_\gamma\ge1+96\gamma$，Bernoulli 给 $b_\gamma^{1/\gamma}\ge97$。相邻锚点的差均大于 $1/97$，而 $u^{-1/\gamma}$ 的负导数至少 $1/\gamma$ 于 $0<u\le1$。把两项校准括号写成同斜率的仿射式，扣掉晚一步的起点延迟，仍严格偏向较晚的校准锚点。零锚点又支配同指数原始分支。对所问阈值，三个常数均严格超标。底部 $N=0,1$ 的已激活锚点也被其各自的根排除，故 $m=2$ 的紧性比较没有漏掉先启用的分支。

对 $x=1/\gamma>3$，$K_\gamma=2$ 等价于 $x=18$。$b(x)$ 的左支是 $3J/(x-3)+16/(x-2)$，右支是 $1+3J/(x-3)$。$b$ 连续，$b'$ 的右减左为 $1/16$。$U_2>0.7$，对两个阈值均有 $1-(t/U_2)^x>1/2$。在 $3<x\le97/32$ 用 $b>3072$ 排除长度 $6\cdot10^9$ 以下，在 $x\ge64$ 用单调的 $2^x/(2x)$ 同样排除。两端样本根均发散。固定 $N$ 时，校准曲线两端趋各自 $U_m$，原始曲线趋无穷及 1。在本题 $t<U_2$ 下，没有开端点逼近 $t$ 的例外。若最小长度恰为整数，由此处全局最小值取到，可在该整数达标。

## C1.X.2 全域导数符号和四项相邻整数

重新微分 $\log(F-2)=x\log(b/t)-\log x+\log(1-e^{-hx})$，得到正文中的两阶导数。证书的紧域闭分块首尾连续，分别验 $L'<0$、$L''>0$、$L'>0$、$L'>0$。驻点落在 $(7/2,15/4)$，两段对 $18$ 使用对应的单侧公式，独立得到唯一最小值。最小值的下端用驻点盒，合法指数取盒内有理点。正文表上端可用该点的见证上端，因为全局最小值必不超过任何合法点值。已逐项用有理数核对表格的外向区间，可以比自然区间对整个驻点盒的上端更紧。

生成器对任意带符号乘积取四个角点，除法仅允许严格正分母，倒数交换端点。对数缩放后的反双曲正切级数余项由 $z\le1/3$ 的几何尾控制，正指数缩至 $[0,1]$ 后的正项尾用 $1/[49!(1-1/50)]$，负指数交换倒数端点。实跑另一份同作者算术实现，核其 $z\le1/2$ 的对数尾和 $K=2^{100}$ 的指数上下界，后者的上界由 $\log(1+u)\ge u-u^2/2$ 及 $(1-\Delta)^{-1}$ 得出。证书中的浮点打印值只作显示。

| 锚点版本 | $t$ | 认证的首充分整数 | 全局前一步长度下界裕量严格大于 | 通过步见证裕量严格大于 |
| --- | ---: | ---: | ---: | ---: |
| 冻结 | $1/2$ | 349270773 | 0.004317 | 0.995652 |
| 冻结 | $1/4$ | 5611171495 | 0.932556 | 0.066905 |
| 单独更紧 $U_2'$ | $1/2$ | 349270770 | 0.449601 | 0.550368 |
| 单独更紧 $U_2'$ | $1/4$ | 5611171493 | 0.279790 | 0.719670 |

$U'_2=0.713562426230$ 只用第 2 步真实外向上端。它仍大于 0.7，且维持原分支排序；未混入原锚点比较。四项证书的区间均同时排除全域前一整数并给合法通过见证。生成器逐字节重建成功，两种算术对四项都通过。

## C2.4 实数和整数长度改善

旧上界仍使用全部合法指数、三项冻结锚点及原常数。对 $0<\gamma\le1/6$，$\gamma2^{1/\gamma}$ 递减，$t/U_m<5/7$，得共同实长度下界 $1088256/117649>8$。对 $1/6\le\gamma<1/3$，$b_\gamma\ge1+J>33$、$1/\gamma>3$，得 $10445688/343>8$。两段覆盖折点及两开端，β 已包含，常数分支对两阈值超标。此实数改进可独立于旧精确整数认证成立。

真二阶误差证书提供 $U_4=0.483846180485$、$U_8=0.247272149036$。收缩让锚点只在各自 $N\ge m$ 生效，逐点取旧包络与锚点最小值合法。$1/4<U_4<1/2$ 且 $U_8<1/4$，旧保证在 $8$ 前均不能通过。因此两个新实数和整数充分长度恰为 4、8，两档都严格改善，且同算法的真实首达由相邻真实误差独立认证。重跑 C2 证书和两套真实误差复算通过。更正件准确绑定历史真首达证书的 62 位元数据错字和实测冻结注册表 64 位 SHA，未改变已审算术负载，证书本体仍为原哈希。

## 实际受审版本

| 路径 | SHA-256 |
| --- | --- |
| [outputs/theory/C1_actual_error.md](../theory/C1_actual_error.md) | 9c9b6a8945c02262a8168e1fc06c43bdd2374e5c450e13c40b0cc1f2d344931d |
| [outputs/theory/C1_continuous_envelope.md](../theory/C1_continuous_envelope.md) | 3445fba62b7c823bcd731bf18fed3b539c307d02bc22783e71c0e80ccc421573 |
| [outputs/theory/C1_true_error_bounds.md](../theory/C1_true_error_bounds.md) | cff0462c3625854da29c96f3100cfb42de12858798b1c6020af17b948e5cf7bd |
| [outputs/theory/C2_constants_finite_N.md](../theory/C2_constants_finite_N.md) | 7fcabe752d5a506bc040c14934463344305d185ca70302f7220b8964a1fc9884 |
| [outputs/checks/C1_continuous_certificate.json](../checks/C1_continuous_certificate.json) | 29b7370d01aa6377507eabfb3e4099a8f90c7e0c866824f9930a3f4b5a4b4b83 |
| [outputs/checks/C1_register_binding_correction.json](../checks/C1_register_binding_correction.json) | 0fd9beb560e83809714de842a1e70bebbad94bdd82bfbee1761e5e257181b6a5 |
| [outputs/checks/C1_true_first_hit.json](../checks/C1_true_first_hit.json) | 6973e2c6317f430f5b087593a05a7f0c7b11996e802a6df49ea0159e396eebdf |
| [outputs/checks/C1_true_first_hit.py](../checks/C1_true_first_hit.py) | f74ff35b86f5ca9d38864b0519b8368c439949b34c3befb9e77f23c874ad39b6 |
| [outputs/checks/C1_true_first_hit_real_check.py](../checks/C1_true_first_hit_real_check.py) | f7e337190a65aca2983071a391a150ac7c09159b15dd2058de4afb8ba03c2e75 |
| [outputs/checks/check_C1_continuous.py](../checks/check_C1_continuous.py) | 5bee32eabcff535a1051786e9fec90c9e346235ca46b62bc9b6d3d3e4db79cc2 |
| [outputs/checks/check_C1_continuous_independent.py](../checks/check_C1_continuous_independent.py) | e96dd16176a2307a2f6fed954e1f8fd216f3db427ec855f6b559b73ad776a48e |
| [outputs/checks/C2_finite_N_certificate.json](../checks/C2_finite_N_certificate.json) | 9f2ead134ebe4d1d6bddf97b3b3abec84ce0ae4f409bbad6b0f58c9a048e31ac |
| [outputs/checks/C2_finite_N_certificate.py](../checks/C2_finite_N_certificate.py) | e7f014a908d27312fbf144bb673c6736ad6df3377f9fccdf53e9454fbd7a400a |
