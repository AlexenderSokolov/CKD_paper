# CKD 首批逐式独立审查

审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。R0.1–R0.4 的数学作者是 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`，A2.2 的作者是 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5`，C1.X.3 和 C1.X.4 首达证书的数学作者是 `chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6`。C1.X.3 注册入口由 Director 整理。审稿人 ID 由本会话的运行环境读回，与各贡献者不同。本人自冻结输入独立复核，未参与这些成果的推导、编程或入口整理。

## 冻结版本、判定和首缺口

包根运行 `python -B scripts/verify_package.py`，268 项通过。清单 SHA-256 为 `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d`，注册表实际 SHA-256 为 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。按注册项全文的排序键和紧凑 JSON 规则重算每题哈希，与冻结模板账本及当时共享账本一致。任务卡字节与注册表哈希一致。原问题以[冻结注册表](../../plan/04_QUESTION_REGISTER.json)对应 ID 为准，另对照 [R0 卡](../../tasks/00_REPAIRS_AND_BASELINE.md)、[A 卡 `5.3](../../tasks/A_L1_L2_ALL_REMAINING.md)、[C 卡 `5](../../tasks/C_L3_L4_ALL_REMAINING.md)和[复核规则](../../plan/03_REVIEW_AND_CLOSURE.md)。

| 题目 | 冻结原问题 SHA-256 | 本轮逐式判定 |
| --- | --- | --- |
| R0.1 | `188a95a044b649651b827fdef9f66427dac672a488f195e6eb90429117e37ea4` | PASS · 真实加权块最大诱导范数、二槽见证和脚本 |
| R0.2 | `be920722726e9ac07dbe7907919dda81c5baff87e3284277c5bdcfccd4d21f98` | PASS · 旧常数反例与全整数替代 |
| R0.3 | `b1dda9645c5b8c796ea8242cdbae509d600e9da37542ad85c331ddb444d0fe4b` | PASS · L1 原单位与相对量词、取等和窗口乘序 |
| R0.4 | `42bd4f4f143e1c8f16c715a6c24234652ee6018125cf7cebff9de3587ea7d6ca` | PASS · 四式和六份旧受审版本的映射 |
| A2.2 | `dae498efeb08fc6d1e17f4e5db5596de7c00afe4d35941653a08b7bafa80c771` | PASS · 同族全 $N$ 下界 |
| C1.X.3 | `8dc9a76d5b96c8ff04d13f3af31cebac4bd33848d079f135ebe01ce4e415c6fd` | PASS · 冻结单位盘的真实二阶界、尾界和复算 |
| C1.X.4 | `ccf6a02f0a8f4e08680a0cddccae38588e08dc0fb299ab2804f3ea73d61e130e` | PASS · 仅真实首达子目标。整个原合同 NEEDS_REVISION，状态保留 PARTIAL |

C1.X.4 的首达子目标通过，整题保留 PARTIAL。首缺口是用旧合法连续域与原 $m=0,1,2$ 锚点认证 $N_{\rm old,cont}(1/2)$，随后须补 $t=1/4$ 的旧连续整数、两项同口径 C2 充分整数和分项松弛。详见[单独回执](first_equation_audit_C1_X_4.md)。

## 实读产物与 SHA-256

| 题目 | 包内路径 | SHA-256 |
| --- | --- | --- |
| R0.1 | [outputs/baseline/PROPAGATION_NORM_ERRATUM.md](../../outputs/baseline/PROPAGATION_NORM_ERRATUM.md) | `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957` |
| R0.1 | [outputs/checks/r0_exact_diagnostics.py](../../outputs/checks/r0_exact_diagnostics.py) | `1d3053920564daf225fe69c0ba96a72ede315e5b93fb62d403e135c8da9cfc20` |
| R0.2 | [outputs/baseline/SMALL_DIVISOR_ERRATUM.md](../../outputs/baseline/SMALL_DIVISOR_ERRATUM.md) | `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb` |
| R0.2 | [outputs/checks/r0_exact_diagnostics.py](../../outputs/checks/r0_exact_diagnostics.py) | `1d3053920564daf225fe69c0ba96a72ede315e5b93fb62d403e135c8da9cfc20` |
| R0.3 | [outputs/baseline/L1_CANONICAL_ERRATUM.md](../../outputs/baseline/L1_CANONICAL_ERRATUM.md) | `eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645` |
| R0.4 | [outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md](../../outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | `32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb` |
| R0.4 | [outputs/BASELINE.md](../../outputs/BASELINE.md) | `c61eca77c34e421aeed1bf704b088de8c1fd00d14d3b6b02f94435d38c700333` |
| R0.4 | [inputs/round2/results/A_L1_L2/A0_errata.md](../../inputs/round2/results/A_L1_L2/A0_errata.md) | `fdd8fd1e0b64e6cf0699be4bf33a6e9c40fc39f5c249153ae0b16542f6132547` |
| R0.4 | [inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) | `f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a` |
| R0.4 | [inputs/round2/results/B_exact_depth/B0_canonical_corrections.md](../../inputs/round2/results/B_exact_depth/B0_canonical_corrections.md) | `f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c` |
| R0.4 | [inputs/round2/results/B_exact_depth/B1_orbit_propagation.md](../../inputs/round2/results/B_exact_depth/B1_orbit_propagation.md) | `a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a` |
| R0.4 | [inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) | `57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df` |
| R0.4 | [inputs/round2/results/C_L3_L4/C1_FINITE_N.md](../../inputs/round2/results/C_L3_L4/C1_FINITE_N.md) | `350ef0b5d318b9640e7c80ca3ce48f53bd7b9b7f3343a48538f7bbb69020d085` |
| A2.2 | [outputs/theory/A2.md](../../outputs/theory/A2.md) | `a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20` |
| A2.2 | [outputs/checks/A2_near_resonance_witness.md](../../outputs/checks/A2_near_resonance_witness.md) | `6641af6f0b27faa9ecfab9dcef111720ec9f6942cd8c4ee7a8952d28c24f5e1e` |
| C1.X.3 | [outputs/theory/C1_true_error_bounds.md](../../outputs/theory/C1_true_error_bounds.md) | `cff0462c3625854da29c96f3100cfb42de12858798b1c6020af17b948e5cf7bd` |
| C1.X.3 | [outputs/theory/C1_actual_error.md](../../outputs/theory/C1_actual_error.md) | `9c9b6a8945c02262a8168e1fc06c43bdd2374e5c450e13c40b0cc1f2d344931d` |
| C1.X.3 | [outputs/checks/C1_true_first_hit.py](../../outputs/checks/C1_true_first_hit.py) | `f74ff35b86f5ca9d38864b0519b8368c439949b34c3befb9e77f23c874ad39b6` |
| C1.X.3 | [outputs/checks/C1_true_first_hit.json](../../outputs/checks/C1_true_first_hit.json) | `6973e2c6317f430f5b087593a05a7f0c7b11996e802a6df49ea0159e396eebdf` |
| C1.X.3 | [outputs/checks/C1_true_first_hit_real_check.py](../../outputs/checks/C1_true_first_hit_real_check.py) | `f7e337190a65aca2983071a391a150ac7c09159b15dd2058de4afb8ba03c2e75` |
| C1.X.4 | [outputs/theory/C1_efficiency_gap.md](../../outputs/theory/C1_efficiency_gap.md) | `9c94c7ac1454cb2ce1dfb3f39cb97571bb2b946aed7ac880ab2b5fdf9bdbda78` |
| C1.X.4 | [outputs/theory/C1_actual_error.md](../../outputs/theory/C1_actual_error.md) | `9c9b6a8945c02262a8168e1fc06c43bdd2374e5c450e13c40b0cc1f2d344931d` |
| C1.X.4 | [outputs/checks/C1_true_first_hit.py](../../outputs/checks/C1_true_first_hit.py) | `f74ff35b86f5ca9d38864b0519b8368c439949b34c3befb9e77f23c874ad39b6` |
| C1.X.4 | [outputs/checks/C1_true_first_hit.json](../../outputs/checks/C1_true_first_hit.json) | `6973e2c6317f430f5b087593a05a7f0c7b11996e802a6df49ea0159e396eebdf` |
| C1.X.4 | [outputs/checks/C1_true_first_hit_real_check.py](../../outputs/checks/C1_true_first_hit_real_check.py) | `f7e337190a65aca2983071a391a150ac7c09159b15dd2058de4afb8ba03c2e75` |
| C1.X.4 | [inputs/round2/results/C_L3_L4/C1_FINITE_N.md](../../inputs/round2/results/C_L3_L4/C1_FINITE_N.md) | `350ef0b5d318b9640e7c80ca3ce48f53bd7b9b7f3343a48538f7bbb69020d085` |
| C1.X.4 | [inputs/round2/results/C_L3_L4/c1_certificate.json](../../inputs/round2/results/C_L3_L4/c1_certificate.json) | `dd496dab8c660aa9daf328967a753ec060055c56db994d9070da667636385e3b` |
| C1.X.4 | [inputs/round2/results/checks/c1_independent_certificate_check.json](../../inputs/round2/results/checks/c1_independent_certificate_check.json) | `c8615854ec9cbf3f166b9068829cee212087ecca4e03c26dfd75081106cce930` |

## R0.1 · 加权块最大范数

置 $v=Su$，$S_{tt}=\sqrt t$。$C=S(I-A)S^{-1}$ 在对角取 $1-A_{tt}$，在严格下三角取 $-A_{ts}\sqrt{t/s}$，首行全零。三角不等式给出绝对行和上界。在达到最大值的行，令每个输入块等于该系数符号乘同一单位向量，各项同向便取等。实输出与复化输出均成立，$T=1$ 为零。$1-A_{tt}\ge0$ 取自因果行归一化。

二槽实例中 $R_\pi=-I_2$，$x_{t+1}=R_\pi x_{t-1}$，相邻拼接没有自由标签。实际 $G=(\log2/2)I_4$ 给 $z_2^\top Gz_1=0$ 和两槽自内积 $\log2$，第二行核权 $(1,2)$，所以 $A_{21}=1/3$。唯一非零行是 $(-\sqrt2/3,1/3)$，其 $\ell^1$ 范数 $(1+\sqrt2)/3>4/5$，其 $\ell^2$ 范数 $\sqrt3/3<7/12$。后一值是加权变换矩阵的谱范数。旧迭代作 $v\mapsto Cv/\|Cv\|_2$，没有对 $C^*C$ 作幂迭代。修正脚本按相对自核权重归一化后对非对角项累加 $1+\sqrt{t/s}$，正好包含对角亏损。短脚本复算成功，诊断浮点值为 $0.8047378541243652$，区分两范数由上述精确式给出。[旧诊断](../../inputs/round2/results/A_L1_L2/A_propagation_norm_check.py)

## R0.2 · 黄金比小除数

$\alpha=(\sqrt5-1)/2\in(1/2,1)$，$j=1$ 的最近整数为 $1$。由 $45<49$ 得 $3\sqrt5<7$，所以 $1-\alpha<1/\sqrt5$，对所有 $\sigma$ 在 $j=1$ 都推翻旧下界。对任意整数 $j\ge1$ 与最近整数 $m$，根方程 $X^2+X-1=0$ 给出 $(j\alpha-m)(j\alpha'-m)=m^2+jm-j^2$。无理性使整数积非零，且 $|j\alpha'-m|\le\sqrt5\,j+1/2<3j$，故 $\|j\alpha\|>1/(3j)\ge j^{-\sigma}/3$。负 $j$ 由对称性覆盖，$j=0$ 排除。短诊断复算了决定性有理比较，任意 $j$ 的结论来自整数范数。新入口使用 $1/3$，A1 的双频常数和 B1 的抽象有效常数仍依各自假设。

## R0.3 · 预算、取等与窗口乘序

同一物理目标给 $E_t=E_{t-1}P_t$，定义域上的互补正交投影分解给 $\|E_{t-1}\|_{\rm HS}^2-\|E_t\|_{\rm HS}^2=\|r_t\|^2/\kappa_t$。有界自核推出 $\sum_t\|r_t\|^2\le\kappa_{\max}\|W_g\|_{\rm HS}^2$、原单位残差趋零和平均平方界。正交 Hilbert 特征配 $W_ge_t=1/t$ 使绝对和发散，例子服务于可和性的逻辑检验。相对量词是整个无界指标集 $I_y=\{t:\|y_t\|>0\}$ 的极限，以有限 $I_y$ 和零标签分别处理。有共同正下界时可直接除法，缺此条件时旧正交特征例的比值恒为 $1$。

所有 $P_t$ 均保持 $S$ 且在 $S^\perp$ 上恒等。由零初值和更新行方向得 $W_N\Pi_{S^\perp}=0$。故完整 HS 平方等于静态平方加 $D_N^2$，而可见误差 $(W_g\Pi_S-W_N)$ 的伴随为 $(P_N\cdots P_1-\Pi_{S^\perp})W_g^*$。有限输出基的每个伴随像收敛等价于整个 $\operatorname{ran}W_g^*$ 上的强收敛，极限为 $\Pi_{S^\perp}$ 在该值域的限制。有限步取等须相应误差向量逐个为零。标量 $x_{t+1}=x_{t-1}$ 的相邻状态交替为 $(1,-1),(-1,1)$，归一化指数 Gram 非对角为 $e^{-4}$，对应两条垂线的投影积每两步范数在 $S$ 上至多 $e^{-4}$，给出非正交取等。规范索引明确覆盖旧 L1 `1 第 55 行与 `9 的摘要，以及 A0 E06 原句。[旧 L1](../../inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/A_foundations/L1-SOURCE.md) · [A0](../../inputs/round2/results/A_L1_L2/A0_errata.md) · [A 审计](../../inputs/audit_round2/A_review.md)

对 REC-10，令 $Q_i=P_1\cdots P_i$，$j_i=Q_{i-1}\nu_i$。有 $Q_{i-1}-Q_i=j_i\nu_i^*$，故 $\nu_j=j_j+\sum_{i<j}j_i(\nu_i^*\nu_j)$，即 $U=JH$，$H$ 为上三角。另从 $Q_iQ_i^*=Q_{i-1}Q_{i-1}^*-j_i j_i^*$ 得 $JJ^*=I-Q_mQ_m^*=I-\mathcal R^*\mathcal R$，其中 $\mathcal R=Q_m^*=P_m\cdots P_1$。因此余量乘序确为 $\mathcal R^*\mathcal R$。$H+H^*=I+U^*U$ 给 $\|Hz\|\ge\|z\|/2$，$H$ 方阵可逆且 $HH^*\succeq I/4$，于是 $UU^*=JHH^*J^*\succeq JJ^*/4$。窗口收缩 $1-\gamma$ 在包含窗口方向的指定子空间上推出 Gram **和**下界 $(2\gamma-\gamma^2)/4$，Gram 平均再除以 $m$。实坐标用转置，复坐标用伴随和 Hermitian 序。全轨推论须覆盖所用窗口起点，窗口有限秩使无限维全空间的严格正下界失效。

## R0.4 · 四处勘误与受审状态

1. **球壳径向范数。** 对 $(e_1\cdot w)\|w\|^{2k}$，Fock 单项式平方权用多重指标阶乘。展开后得到 $(k!)^2$ 乘生成函数 $(1-4z)^{-(p/2+1)}$ 的第 $k$ 个系数。首坐标贡献 $(1-4z)^{-3/2}$，其他坐标各为 $(1-4z)^{-1/2}$，故权重为 $4^k k!(p/2+1)_k$。Stirling 给 $4^kk^{2k+p/2+1}e^{-2k}$ 的等阶。指数型 $\tau<1/2$ 时，取 $\tau<\tau'<1/2$，以 $R=k/\tau'$ 作 Cauchy 估计得加权项 $O((4\tau'^2)^k k^{p/2+1})$。$F(s)=e^{\tau s}$ 的加权项为 $(4\tau^2)^k(p/2+1)_k/k!$，在 $\tau>1/2$ 时不趋零。临界见证的大圆界带 $R^{-J-1} e^{R/2}$，Cauchy 取 $R=2k$ 后平方使剩余指数恰为 $p/2-2J-1$。$J>p/4$ 充分，等号处仅得 $O(1/k)$，实际可和性仍待单独判断。
2. **独立重启顺序和分块。** 更新右乘 $P_n$，伴随左乘，故为 $P_N\cdots P_1W_g^*$。在支撑闭张成 $S$ 内，记 $R_n=P_n\cdots P_1$、$M_n=\mathbb E[R_n^*R_n]$。$M_n$ 递减至正收缩 $M$，独立性从最右端 $P_1$ 条件化得 $M_{n+1}=\mathbb E[P M_n P]$，支配收敛用于各二次型得到同一不动点关系。置 $V=\nu\nu^*$、$\mathsf C=\mathbb E V$ 后展开得 $\mathsf C M+M\mathsf C=\mathbb E[VMV]$。迹合法，因为 $\mathsf C$ 迹为 $1$ 且 $M$ 有界。左迹为 $2\operatorname{tr}(\mathsf C M)$，右迹为 $\operatorname{tr}(\mathsf C M)$，故 $M^{1/2}$ 几乎处处杀掉 $\nu$，再由支撑稠密性得到 $M=0$ 于 $S$。逐路径范数单调、对可数稠密集取交，再用收缩延拓，给同一概率一事件上的 $R_N\Pi_S\to0$ 强收敛。$W_N\Pi_{S^\perp}=0$ 直接由方向约束；完整恢复再检验 $\Pi_{S^\perp}W_g^*=0$。
3. **两个零起点的连续差。** 写 $h=(b_\vartheta/t)^{1/\vartheta}$、$c_0=(b_\vartheta/a_0)^{1/\vartheta}$。在 $0<t<a_0\le b_\vartheta$，未校准与校准的连续阈值根分别为 $\vartheta(h-1)$、$\vartheta(h-c_0)$，差为 $\vartheta(c_0-1)$。整数须分别向上取整。
4. **同指数比较条件。** $U_m>0$ 时两支倒幂括号从 $N=m$ 起以相同斜率 $1/\vartheta$ 增长，$b_\vartheta x^{-\vartheta}$ 严格递减。与未校准比较使用 $U_m\le R_\vartheta^{\rm raw}(m)$。与零起点校准严格比较使用 $U_m<R_{\vartheta,0}(m;a_0)$。等号给完全相同的曲线。$U_m=0$ 时真实误差由非增性保持零。

六份旧稿的字节哈希均与上表的入口版本和[历史审查索引](../../inputs/round2/results/reviews/README.md)相符。A0 的 E05/E06/E10 与扩张单例、A1 的有共同算术约束两频子族、B0 的首槽和 E03/E08、B1 的固定单频传播、C0 的重启与壳接口、C1 的有限菜单各有相应覆盖。旧任务账本中 A0/A1/B0/B1/C0/C1 均为 done，A2/A3/A4/B2/B3/C2/C3/C4 的旧 pending 有本轮注册项承接。旧命题账本的六项 checked / pending_canonical_revision 指向规范采用状态，稿内 proved_candidate 及 C 线旧交接待签核早于终审。B-ROW-OLD-3478fa4 仍为 refuted。paper_integrated 与 coauthor_approved 仍按历史账本原义解释。四处旧错误与审稿确认后的订正同存于 Quartz 回执，Director 回执和索引指向实际通过版本。[命题账本](../../inputs/round2/results/01_claims.csv) · [任务账本](../../inputs/round2/results/02_tasks.csv) · [历史回执及订正](../../inputs/round2/results/reviews/C0_C1_review_quartz.md) · [旧 Director 核对](../../inputs/round2/results/reviews/C0_C1_review_director.md)

## A2.2 · 无理谱与有限扰动

$R_{(t+1)\theta}=R_{2\theta}R_{(t-1)\theta}$，故标签、相邻态、$B$ 一致；伴随矩阵正交，固定 $G=I_4$、核、初态范数 $\sqrt2$、读出 HS 范数 $\sqrt2$ 及标签范数 $1$。归一化 Gram 在时差 $j$ 为 $e^{2\cos(j\theta)-2}$。将两个绝对收敛的指数级数相乘，时频质量 $p_k=e^{-2}\sum_{l\ge0}1/[l!(l+|k|)!]$ 严格正，和为 $1$，$p_1=p_{-1}<1/2$。以 $b_n(k)=e^{ikn\theta}$ 作 Gram 等距像。无理角使谱点 $e^{ik\theta}$ 互异，单边 Cesàro 平均 $M^{-1}\sum_{n<M}e^{-ijn\theta}b_n$ 在第 $j$ 坐标为 $1$、其余趋零，模至多 $1$。概率权支持平方支配收敛，故每个坐标向量在闭张成中，有限支撑稠密，正时间半轨即张成全部 $\ell^2(p)$。

内积按第一变量线性。在频率 $k=\pm1$ 上，归一化标签写为 $v_k e^{-ikn\theta}$ 的和，$v_\pm=e^{-1}(u\pm iv)/2$，$u=R_{2\theta}e_1$、$v=R_{2\theta}e_2$。将每行谱坐标取 $v_k/p_k$ 即与所有 $b_n$ 的内积吻合；每支能量 $e^{-2}/(2p_1)$。因此整个无理域的 $V^2=e^{-2}/p_1$。对固定 $N$ 代入归一化残差 $d_t=e^{-1}r_t$ 的三角递推 $d_t=a_t-\sum_{s<t}g_{st}d_s$，其中 $a_t=e^{-1}y_t$，有限损失 $L_N=\sum\|d_t\|^2$ 连续，正交投影能量减量给 $D_N^2=V^2-L_N$。零角全部特征和标签重合，$L_N(0)=e^{-2}$、$V(0)^2=e^{-2}$，无理逼近的 $D_N^2$ 极限为 $e^{-2}(p_1^{-1}-1)>e^{-2}$。这里单独计算两种可见能量，连续性只用于有限损失。

移走首步后，下三角矩阵 $T$ 满足 $T+T^\top=I+H\succeq I$，$H$ 是后 $N-1$ 个单位特征的 Gram。因此 $\|T^{-1}\|\le2$。后续右端 $a_t-g_{1t}a_1$ 的范数不超过 $e^{-1}(|(t-1)\theta|+((t-1)\theta)^2)$。在 $(N-1)|\theta|\le1$ 下平方求和，得 $L_N-e^{-2}\le16e^{-2}N^3\theta^2$，$N=1$ 左侧为零。取 $\theta_N=2\pi\sqrt2/(128N^2)<1/(8N^2)$，每个 $\theta_N/(2\pi)$ 均无理，得 $D_N^2>e^{-2}(1-1/(4N))\ge3e^{-2}/4$，从而同一个 $c=e^{-1}/\sqrt2$ 有效。该角随 $N$ 变化，$j=1$ 的小除数趋零，对应注册表未固定共同正常数的频率族。

## C1.X.3 · 真实二阶矩与两条有限矩复核

固定实 AR(2) 的 $B=[0,-1]$ 与 $G=I_2$。每次独立重启抽 $w=(x_0,x_{-1})$ 均匀于单位盘，唯一标签 $x_1=-x_{-1}$，下一状态为 $(-x_{-1},x_0)$。零初值、先预测后揭晓、单位增益、每次仅一次更新。$W_g^*$ 在一次块，$a_0=1$。由 $E_n^*=P_{w_n}E_{n-1}^*$，条件化得真实 $Q_{n+1}=\mathbb E[P_wQ_nP_w]$。逐路径 HS 收缩给单调性和有界矩，迹与期望可交换。对一阶均值同样条件化，Jensen 给 $a_n\ge\|(I-\mathsf C)^n W_g^*\|_{\rm HS}^2$，谱投影可将右侧写作对物理目标谱测度的积分。首达证书使用二阶过程。

令 $v=\Pi_{\le M}\nu$、$h=(I-\Pi_{\le M})\nu$，原投影低阶块 $A=I_\Pi-vv^*$ 与尾块 $I_{\Pi^\perp}-hh^*$ 都收缩，耦合块 $-vh^*$、$-hv^*$ 的范数至多 $\delta$。对 $s\le1$，$e^{-s}\sum_{j>M}s^j/j!$ 用首项 $1/(M+1)!$ 及公比上界 $1/(M+2)$，得 $\delta^2=(M+2)/[(M+1)(M+1)!]$。从 $H_0=0,L_0=F_0=W_g^*$ 出发，$\|H_n\|\le\|H_{n-1}\|+\delta\sqrt{a_0}$，$\|L_n-F_n\|\le\|L_{n-1}-F_{n-1}\|+\delta\|H_{n-1}\|$。累加给 $n\delta\sqrt{a_0}$ 和 $n(n-1)\delta^2\sqrt{a_0}/2$。低阶平方差至多 $n(n-1)\delta^2 a_0$，因为 $\|L_n\|+\|F_n\|\le2\sqrt{a_0}$。高低块正交，高阶能量另加 $[0,n^2\delta^2 a_0]$。得到原稿的双边界，包含回流交叉影响和逐步缺陷，$n=0$ 时取等。有限模型沿用截取后的原归一化特征，投影矩阵只作压缩。

**角频积分。** 圆盘归一化面积给 $s$ 的均匀密度及独立均匀极角。一次复酉坐标 $(x\pm iy)/\sqrt2$ 张量化，归一化齐次系数平方为 $d_i=1/(2^{a+b}a!b!)$；角频 $k_i=a-b$。迹在旋转共轭下不变，有限二阶算子协变，可对物理 $Q_0$ 旋转平均。一次块两对角皆 $1/2$，初始缩放条目 $X_{ii}=1$。在 $Q_{ij}=\sqrt{d_id_j}X_{ij}$ 下，左二次项为 $\sum_{l:k_l=k_i} d_l J_1((n_i+n_l)/2)X_{lj}$，右二次项交换为 $d_l J_1((n_l+n_j)/2)X_{il}$；两项分别从 $vv^*Q$、$Qvv^*$ 得到。四次项先对 $v^*Qv$ 求和，同角频下权为 $d_l d_h X_{lh}$，再乘 $v_i\bar v_j$，因而用 $J_2$ 且耦合各频块。次数和除以二均为整数，因为同频项总次数同奇偶；最大径向幂 $2M$。迹为 $\sum_i d_i X_{ii}$。对 $J_q$，40 与 41 阶交错 Taylor 多项式在 $s\in[0,1]$ 给上、下界，积分后间宽 $q^{41}/(41!(m+42))$。程序加法的公共格点分母 $10^{32}$ 保持精确，减法交叉端点，乘积按四角向外取整。因此有限迹证书覆盖积分及计算误差，随后才加无限维尾。

**实坐标积分。** $v_i=e^{-s/2}x^ay^b/\sqrt{a!b!}$。独立坐标反射不改变测度或初始秩一 $Q_0$，故矩阵在双奇偶块间为零。任一指数为奇数的矩为零，偶偶项的圆周系数由 Beta 积分得 $(2u)!(2v)!/(4^{u+v}u!v!(u+v)!)$，乘 $J_q(u+v)$。分部积分给 $qJ_q(0)=1-e^{-q}$、$qJ_q(m)=mJ_q(m-1)-e^{-q}$，对 $e^{-q}$ 保持仿射。$e^q$ 的 112 阶正项和下界及首遗漏项除以 $1-q/114$ 的尾上界，取倒数后传给仿射两端。缩放后的左、右线性系数分别为 $w_l M_1(i+l),w_l M_1(j+l)$；四次项为 $w_lw_h M_2(i+j+l+h)$。在 $U=2^{256}$ 格点，每个线性系数、权积和径向角矩误差至多 $1/U$，因均在 $[0,1]$，四次乘积误差至多 $2/U$。精确转移的条目最大范数界为 $(1+\sum_i w_i)^2<81$，$\sum_i w_i=\sum_{r=0}^{16}2^r/r!<8$。对 $D=153$ 个坐标，离散算子每步至多引入 $(2D+2D^2)m_n/U$，整步一次取整再加 $1/U$。因而原稿递推 $e_{n+1}=81e_n+((2D+2D^2)m_n+1)/U$ 及迹半径 $8e_n$ 成立。实坐标另外扩张 $A$ 为尾上恒等，算子差 $\|P-(I-vv^*)\|\le2\|h\|$，两个收缩积望远镜后平方差至多 $4n\delta a_0$。

**端点复算。** `python -B outputs/checks/C1_true_first_hit.py --check` 逐字节重建证书，`python -B outputs/checks/C1_true_first_hit_real_check.py` 在实坐标中复算九个有限迹包围，均位于相应角频证书内，另用较松的 $4n/10^7$ 余量分离相同的四个不等式。两程序出自同一作者，独立数学核对是上面的公式推导和以下有理比较。$M=16$ 时 $\delta^2=1/335927015424000<10^{-14}$；四个关键行用下表的尾乘子校验。实际有理端点另行核对了格点加法和显示取整方向。

| $n$ | 截断修正区间，以 $\delta^2$ 为单位 | 真实 $a_n$ 的外向小数区间 |
| ---: | ---: | --- |
| 3 | $[-6,15]$ | $[0.585737166048,0.585737166049]$ |
| 4 | $[-12,28]$ | $[0.483846180484,0.483846180485]$ |
| 7 | $[-42,91]$ | $[0.287849897054,0.287849897055]$ |
| 8 | $[-56,120]$ | $[0.247272149034,0.247272149036]$ |

C1.X.3 注册的主入口已核对。其模型、协议、$a_0=1$ 下双边公式、低阶/尾部误差、Jensen 用途和三份附件链接，与分析正文及实算一致。任务卡给出的证书名 `outputs/checks/C1_true_error_certificate.json` 是待统一的路径，实际证书及两套实现已按真实路径和字节绑定。此结构差异不影响当前有限 $n$ 的真实上下界数学验收。
