# 首轮独立对抗审查

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。本会话独立重推和复算，未参与受审结果的推导。R0.1–R0.4 作者为 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。A2.2 作者为 chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5。C1.X.3 和 C1.X.4 的局部数学作者为 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6。C1.X.3 主入口由 chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab 登记。本审稿人 ID 与上述会话均不同。

在包根实跑 `python -B scripts/verify_package.py`，268 个冻结文件通过。清单 SHA-256 为 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d，注册表为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740。按冻结检查器对注册表单项规范化 JSON 重算哈希，以下各项与模板及所读共同账本中的原问题哈希一致。实际受审产物的 SHA-256 见文末。

| 问题 | 对抗判定与范围 | 冻结问题 SHA-256 |
| --- | --- | --- |
| R0.1 | PASS。真实二槽精确见证、加权最大块范数、替代脚本和旧快照。 | 188a95a044b649651b827fdef9f66427dac672a488f195e6eb90429117e37ea4 |
| R0.2 | PASS。黄金比全非零整数小除数下界、旧常数的严格反例及新引用。 | be920722726e9ac07dbe7907919dda81c5baff87e3284277c5bdcfccd4d21f98 |
| R0.3 | PASS。原单位平方可和、全非零标签相对指标、目标相关静态取等与 REC-10 实复约定。 | b1dda9645c5b8c796ea8242cdbae509d600e9da37542ad85c331ddb444d0fe4b |
| R0.4 | PASS。六份受审版本、四组旧回执订正、规范入口和历史整合状态。 | 42bd4f4f143e1c8f16c715a6c24234652ee6018125cf7cebff9de3587ea7d6ca |
| A2.2 | PASS。原真实圆轨道族上逐 $N$ 选无理角的共同可见 HS 下界。 | dae498efeb08fc6d1e17f4e5db5596de7c00afe4d35941653a08b7bafa80c771 |
| C1.X.3 | PASS。固定单位盘真实二阶上下界、有限积分与独立算术路径。 | 8dc9a76d5b96c8ff04d13f3af31cebac4bd33848d079f135ebe01ce4e415c6fd |
| C1.X.4 | 真实首达子目标 PASS。完整合同 NEEDS_REVISION，研究状态保持 PARTIAL。首缺口为 $N_{\rm old,cont}(1/2)$ 的全域整数证书。见[单题回执](first_adversarial_audit_C1.X.4.md)。 | ccf6a02f0a8f4e08680a0cddccae38588e08dc0fb299ab2804f3ea73d61e130e |

## R0.1 真实核与两个诱导范数

取 $x_0=e_1,x_1=e_2,x_2=-e_1$，与 $A_1=0,A_2=-I_2$ 一致。$z_1=(e_2,e_1),z_2=(-e_1,e_2)$ 各有平方欧氏范数 2，互相正交。用实际 $G=(\log 2/2)I_4$，已核的指数核给 $K_{11}=K_{22}=2,K_{21}=1$。因果归一化后首行是 $(1,0)$，第二行是 $(1/3,2/3)$。该题要求有限真实见证，$\alpha=1/4$ 的有理性与 R0.2 的全整数算术假设无关。

对 $C=S(I-A)S^{-1}$，每一输出块的三角界给最大绝对行和。取最大行的系数符号乘同一个单位输出向量，实值和复化都达到该行和。二槽用 $(-e,e)$ 达到 $(1+\sqrt 2)/3>4/5$，欧氏谱范数是单行长度 $\sqrt 3/3<7/12$。两条严格界只用 $(7/5)^2<2$ 和 $(7/4)^2>3$。$T=1$ 两值皆为零。对这个二槽 $C^2=C/3$，所以从 $\ker C$ 外开始，重复乘 $C$ 的后续范数比率是 $1/3$，也与 $\sqrt3/3$ 有别。替代脚本以对角归一权重为 1，把非对角权重乘 $1+\sqrt{t/s}$ 后除行分母，正好等于绝对行和。短回归退出 0，浮点输出约 0.804737854。精确区分来自核与有理比较。旧脚本中误标的 SVD 和幂迭代仍可在冻结历史中定位，B0/B1 的解析依赖是行和界。 [新稿](../baseline/PROPAGATION_NORM_ERRATUM.md) · [脚本](../checks/r0_exact_diagnostics.py) · [旧审计](../../inputs/audit_round2/B_review.md)

## R0.2 黄金比的全 $j$ 量词

$j=1$ 最近整数为 1，乘以 $2\sqrt5$ 后，旧常数失败等价于 $3\sqrt5<7$，即 $45<49$，对任意 $\sigma$ 都是同一例。对 $j\ge1$，最近整数 $m$ 使 $\lvert j\alpha-m\rvert\le1/2$。代数共轭给非零整数 $m^2+jm-j^2$，所以 $1\le \lvert j\alpha-m\rvert\lvert j\alpha'-m\rvert$。第二因子严格小于 $3j$，因为 $\sqrt5<5/2$ 且 $1/2\le j/2$。因此 $\lVert j\alpha\rVert>1/(3j)$，包括 $\sigma=1$。$\sigma>1$ 时右端只减小。负 $j$ 按距离对称，$j=0$ 排除。扫描当时的新增正文与脚本，旧数值只在反例、历史说明与相应断言中出现。A1 的双频常数及 B1 的给定合法常数属于各自原假设。 [新稿](../baseline/SMALL_DIVISOR_ERRATUM.md) · [脚本](../checks/r0_exact_diagnostics.py)

## R0.3 实复约定、相对量词及静态取等

一步正交预算的分母是原自核 $\kappa_t$，有界自核才把归一化损失的可和性转为原单位 $\sum_t\lVert r_t\rVert^2<\infty$。由此得末项趋零和平均平方 $O(1/N)$。$W_ge_t=1/t$ 这个抽象 Hilbert 例足以击穿绝对可和的推论，正文说明了它的对象。相对定义用同一个 $T_\varepsilon$ 覆盖所有较晚非零标签，$I_y$ 有限时采用有限比值与绝对误差。仅凭绝对误差趋零无法除以可能趋零的标签。旧 §1、§9 和 A0 E05/E06/E10 均有可定位替换条文。

从零初始化和更新方向可得 $W_N\Pi_{S^\perp}=0$，HS 平方分解来自正交定义域。取输出基，把 $D_N^2$ 写成 $(P_N\cdots P_1-\Pi_{S^\perp})W_g^*e_j$ 的平方范数有限和，取等条件逐项等价于目标伴随值域上的强极限。真实交替例中 $z_t=\pm(1,-1)$，$\langle \nu_1,\nu_2\rangle=e^{-4}$，相邻两投影在 $S$ 上使剩余量乘一个小于 1 的夹角因子，$S^\perp$ 不动。非正交性允许极限取等。

REC-10 由 $\nu_j-P_1\cdots P_{j-1}\nu_j=\sum_{i<j}(P_1\cdots P_{i-1}\nu_i)(\nu_i^*\nu_j)$ 得 $U=JH$，再用 $H+H^*=I+U^*U$ 与 $JJ^*=I-\mathcal R^*\mathcal R$。$\sigma_{\min}(H)\ge1/2$ 给 Gram 和下界，平均再除窗长。限在声明的窗口空间，若压缩到子空间，可直接使用原投影积对该子空间输入的范数，窗口张成本身也保持不变。作为复数乘序检验，取 $\nu_1=(1,0)$、$\nu_2=(i,1)/\sqrt2$，$\mathcal R=P_2P_1$ 时 $I-\mathcal R^*\mathcal R=\operatorname{diag}(1,1/2)=JJ^*$。用普通转置或把乘序反过来都破坏该等式。 [L1 勘误](../baseline/L1_CANONICAL_ERRATUM.md) · [A 审计](../../inputs/audit_round2/A_review.md)

## R0.4 版本、勘误和采用

六份受审正文的实际 SHA-256 和由实际字节重算的 Git blob 均与冻结审查索引相符。基线入口指向对齐稿，对齐稿中的相对链接逐一实查。A0/A1 的逐式审查、B0 的来源对照与 E03 复核、B1 传播界和 C0/C1 的终审和复算各有明确覆盖。B1 的严格改善是满足原单频条件、$F>0,L\ge2$ 时的上界比较，整数取整可持平。

对 C0/C1 四条历史意见做了压力检验。径向项权重为 $4^kk!(p/2+1)_k$，Cauchy 半径 $k/\tau'$ 给严格次临界的几何底 $4\tau'^2$。临界使用 $2k$ 得 $O(k^{p/2-2J-1})$，上界在 $J=p/4$ 时仅给调和级估计，无法据此判发散。重启误差的伴随乘序是 $P_N\cdots P_1 W_g^*$，$S^\perp$ 上的恒等由每步得出。零起点两条曲线的括号常数逐条反解，连续差恰为 $\vartheta[(b_\vartheta/a_0)^{1/\vartheta}-1]$。取整必须分别做。对 $N\ge m$ 同斜率，只需在 $m$ 比较起点，原始曲线用 $U_m\le R_\vartheta^{\rm raw}(m)$，严格改进零校准用 $U_m<R_{\vartheta,0}(m;a_0)$。旧 Quartz 补答仍有未据上界建立的临界等号发散措辞，对齐稿明确纠正，不应从历史原话恢复该主张。

旧任务账本的上述六项均为 done，另八项为旧 pending。六条 pending_canonical_revision 的数学状态实读均为 checked，B-ROW-OLD-3478fa4 仍为 refuted。论文栏的 paper_integrated=no、coauthor_approved=not recorded 仅支持历史采用状态。 [对齐稿](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md) · [基线入口](../BASELINE.md) · [版本索引](../../inputs/round2/results/reviews/README.md) · [Quartz 历史及订正](../../inputs/round2/results/reviews/C0_C1_review_quartz.md) · [命题账本](../../inputs/round2/results/01_claims.csv) · [任务账本](../../inputs/round2/results/02_tasks.csv)

| 冻结旧正文 | 实测 SHA-256 |
| --- | --- |
| A0 | fdd8fd1e0b64e6cf0699be4bf33a6e9c40fc39f5c249153ae0b16542f6132547 |
| A1 | f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a |
| B0 | f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c |
| B1 | a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a |
| C0 | 57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df |
| C1 | 350ef0b5d318b9640e7c80ca3ce48f53bd7b9b7f3343a48538f7bbb69020d085 |

## A2.2 无理角及可见能量的断点

$Z_1=(R_\theta e_1,e_1)$ 的范数固定，$Z_t$ 满足真实 AR(2) 拼接和 $G=I_4$ 的守恒。$x_{t+1}=R_{2\theta}x_{t-1}$ 核实唯一标签就是 $W_g(\theta)\phi_t$。同一物理一次投影给 $\|W_g\|_{\rm HS}=\sqrt2$、$\kappa_t=e^2$、$\|y_t\|=1$。初态方向与 $B_\theta$ 依原合同随角变化。

独立用实相位验证正负频系数。对无理角，圆周稠密和特征连续性使所有相位的 $\nu(u)$ 在 $S_\theta$ 中。归一化 Gram 只依赖相位差，首谐波的两个实方向 $f_c=\int\nu(u)\cos u\,du/(2\pi)$、$f_s=\int\nu(u)\sin u\,du/(2\pi)$ 正交，各自平方范数 $p_1/2$。与 $\nu(u)$ 的内积分别为 $p_1\cos u,p_1\sin u$。因此可见目标的伴随由 $e^{-1}(f_c,f_s)/p_1$ 旋转其输出坐标得到，平方 HS 和为 $e^{-2}/p_1$。这与正文的两个共轭原子相符，$p_0>0$ 和 $p_{-1}=p_1$ 保证 $p_1<1/2$。零角特征只张成一维，同一目标的 $V(0)^2=e^{-2}$。无理侧 $V^2$ 有跳跃。

逐步损失依有限 Gram 和真实标签作下三角递推，故固定 $N$ 的 $L_N$ 连续且 $L_N(0)=e^{-2}$。由投影能量恒等式，先固定 $N$ 再沿无理角趋零，$D_N^2\to e^{-2}(p_1^{-1}-1)>e^{-2}$，已独立得到一个共同正下界。作者的显式角另经核对。$\theta_N/(2\pi)=\sqrt2/(128N^2)$ 无理，$\theta_N<1/(8N^2)$。$T+T^\top=I+H$ 给 $\|T^{-1}\|\le2$，位移与 Gram 扰动合计至多 $2e^{-1}(t-1)|\theta|$。故 $L_N(\theta_N)-e^{-2}\le e^{-2}/(4N)$，连同 $N=1$ 得 $D_N^2>3e^{-2}/4$，足以取 $c=e^{-1}/\sqrt2$。结论是逐 $N$ 选频率的无统一收敛率。该角列的 $j=1$ 小除数趋零，固定共同正算术常数的子族没有受到此反例约束。 [A2 正文](../theory/A2.md) · [近共振见证](../checks/A2_near_resonance_witness.md)

## C1.X.3 二阶矩、截断和外向算术

注册主入口与分析正文逐项一致。输入为 $G=I_2$、真实 $A_1=0,A_2=-1$ 的相邻初态 $(x_0,x_{-1})$，唯一标签为 $-x_{-1}$。指数 Fock 自核 $e^{\|w\|^2}$，物理读出 $-\pi_{1,y}$，$a_0=1$。每抽一次同时计一次重启、标签和更新。圆盘的 $s=r^2$ 均匀，角覆盖整个 $[0,2\pi)$ 并独立。由 $E_n^*=P_{w_n}\cdots P_{w_1}W_g^*$，下一样本独立给 $Q_{n+1}=\mathbb E[P_wQ_nP_w]$。迹类范数被 $a_0$ 支配，可移入期望。$a_n$ 是平方 HS 范数的期望，逐路径收缩给单调性。均值递推的平方只通过 Jensen 得下界。一步已有严格差距，因为 $P_wW_g^*$ 随 $w$ 在盘的开子集上变化，方差为正。

$A_w=I-vv^*$ 压缩原投影，$v=\Pi_{\le M}\nu(w)$ 保留原归一化，两个交叉块的范数至多 $\delta$。一次块初始全在低阶，故尾块范数至多 $n\delta$。尾部流回低阶的累积为至多 $\delta\sum_{j<n}j\delta=n(n-1)\delta^2/2$，低阶平方差至多 $n(n-1)\delta^2$，尾部平方在 $[0,n^2\delta^2]$。这给正文的两侧系数，允许有限迹与真实迹任一大小关系。主入口的公式专用于 $a_0=1$，分析正文给出一般 $a_0$ 乘数。建议把入口中“平方均值”写为“平方 HS 范数的期望”，以固定指标名称。

酉坐标 $(x\pm iy)/\sqrt2$ 延伸到每个对称张量次数，角动量为 $a-b$，系数平方 $d_i=1/(2^{a+b}a!b!)$。物理 $-\pi_{1,y}$ 在两个一次模式各占能量 $1/2$。先用转移协变性和迹的共轭不变性消去初始交叉项，再按角积分保留等频块。保持块内不同次数，四阶项用共享 $H_n(r)$ 在块间耦合。等频保证各径向幂为整数。41/40 阶 Taylor 余项的符号给 $J_q(m)$ 上下界，间宽 $q^{41}/[41!(m+42)]$。整数格点减法交叉端点，带符号乘法使用四个端点积和外向整除，截断误差独立加入。实坐标程序从未经旋转平均的物理目标出发，用反射奇偶块和仿射径向矩。逐项区间核对后每步格点误差由 $81e_n+[(2D+2D^2)m_n+1]/2^{256}$ 控制，其中算子界来自 $\sum_i1/(a_i!b_i!)<8$。其尾项以积的望远镜差另包围为 $4n\delta$，不依赖正文二次尾界的方向。

另用两次真实投影直接重算。记 $c=J_1(1)/2$、$d_w=\langle\nu(w),W_g^*1\rangle$、$g_{vw}=\langle\nu(v),\nu(w)\rangle$。第一步 $a_1=1-c=1/2+e^{-1}$。第二步的损失是 $\mathbb E(d_v-g_{vw}d_w)^2$，所以 $a_2=1-2c+2\mathbb E[g_{vw}d_vd_w]-\mathbb E[g_{vw}^2d_w^2]$。对相对角取一阶和零阶矩，两项依次是正项级数
$$
\sum_{k\ge0}\frac{J_1(k+1)^2}{4^{k+1}k!(k+1)!},\qquad
\sum_{k\ge0}\frac{J_2(k+1)J_1(k)}{2(k!)^2}.
$$
用独立的 24/25 阶有理径向界，保留 $k<15$，尾上界分别取 $2/(4^{16}15!16!)$ 和 $1/(15!)^2$。实际用分数比较，所得 $a_1,a_2$ 区间均落在证书的真实固定点区间内。作者两套入口退出 0，角频证书逐字节一致，九行实坐标有限迹均落在相应角频区间内。解析截断界适用任意有限 $n$ 和 $M\ge1$，固定证书为该盘该目标 $M=16$、$n=0,\dots,8$。一般半径、其他分布的数值表和紧性另有合同。 [注册主入口](../theory/C1_true_error_bounds.md) · [分析正文](../theory/C1_actual_error.md) · [角频程序](../checks/C1_true_first_hit.py) · [区间证书](../checks/C1_true_first_hit.json) · [实坐标程序](../checks/C1_true_first_hit_real_check.py)

## 采用与首缺口

本回执的 PASS 绑定本次实际读到的版本，构成一份非作者对抗审查。共同账本录入时须采用实际非作者身份、作者、主稿和必要附件的当前哈希，由相应第二种审查覆盖同一证据。C1.X.3 主入口已实查，实坐标检查器也是本次通过的必要附件。C1.X.4 的注册入口已登记，实测哈希和摘要核对写在单题回执。完整合同仍缺旧连续包络及新 C2 的对照证据。

## 受审产物

| 实际受审路径 | SHA-256 |
| --- | --- |
| [outputs/baseline/PROPAGATION_NORM_ERRATUM.md](../baseline/PROPAGATION_NORM_ERRATUM.md) | dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957 |
| [outputs/baseline/SMALL_DIVISOR_ERRATUM.md](../baseline/SMALL_DIVISOR_ERRATUM.md) | 4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
| [outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | 32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb |
| [outputs/BASELINE.md](../BASELINE.md) | c61eca77c34e421aeed1bf704b088de8c1fd00d14d3b6b02f94435d38c700333 |
| [outputs/checks/r0_exact_diagnostics.py](../checks/r0_exact_diagnostics.py) | 1d3053920564daf225fe69c0ba96a72ede315e5b93fb62d403e135c8da9cfc20 |
| [outputs/theory/A2.md](../theory/A2.md) | a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20 |
| [outputs/checks/A2_near_resonance_witness.md](../checks/A2_near_resonance_witness.md) | 6641af6f0b27faa9ecfab9dcef111720ec9f6942cd8c4ee7a8952d28c24f5e1e |
| [outputs/theory/C1_true_error_bounds.md](../theory/C1_true_error_bounds.md) | cff0462c3625854da29c96f3100cfb42de12858798b1c6020af17b948e5cf7bd |
| [outputs/theory/C1_actual_error.md](../theory/C1_actual_error.md) | 9c9b6a8945c02262a8168e1fc06c43bdd2374e5c450e13c40b0cc1f2d344931d |
| [outputs/checks/C1_true_first_hit.py](../checks/C1_true_first_hit.py) | f74ff35b86f5ca9d38864b0519b8368c439949b34c3befb9e77f23c874ad39b6 |
| [outputs/checks/C1_true_first_hit.json](../checks/C1_true_first_hit.json) | 6973e2c6317f430f5b087593a05a7f0c7b11996e802a6df49ea0159e396eebdf |
| [outputs/checks/C1_true_first_hit_real_check.py](../checks/C1_true_first_hit_real_check.py) | f7e337190a65aca2983071a391a150ac7c09159b15dd2058de4afb8ba03c2e75 |
