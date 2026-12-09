# B3.5 近共振增长深度独立逐式审稿

- 逐式审稿：chat_11f4cc12-f664-19c6-df31-417ed645eee3
- 作者：chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab。本会话未参与受审命题推导。
- 判定：PASS
- 冻结清单验证：268 项全部匹配。实际工作树和项目基线均为 `da55a1387b638aecd6501b41c5520513ee90014c`。

## 原题及版本

- B3.5 · `f734fa316f2c3a4af5ba746beabeabb97c2249e38b2585dfc17f54153de65494`

| 制品或输入 | 实际 SHA-256 |
| --- | --- |
| `outputs/theory/B3.md` | `a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac` |
| `outputs/theory/B_PHYSICAL_FAMILY_WORST_CASE.md` | `3b093e7619c908b76768ebd23d0075ab3461c9de1eda5aa373f7c2fec5da5c01` |
| `outputs/theory/B_NEAR_RESONANCE_DEPTH_WITNESS.md` | `fe13ce1122bc6ca12001c7d09b09b80477720b9b60963dc22ac9353f6c39b08e` |
| `outputs/theory/B_NEAR_RESONANCE_NO_GEOMETRIC_RATE.md` | `00a539b298e96486932276eef93b7c510cae5dc9b941744c60f2d7cf091adbe7` |
| `outputs/baseline/PROPAGATION_NORM_ERRATUM.md` | `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957` |
| `outputs/baseline/SMALL_DIVISOR_ERRATUM.md` | `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb` |
| `outputs/theory/B2.md` | `9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c` |
| `outputs/theory/B_RESONANT_HAAR_MERGE.md` | `0b8c0c9f3523b3bb985f3152f330fd6da8354f9a89a7151bf1445630e96beae2` |
| `outputs/theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md` | `bbd1bedf9a95b94144db42cfc748ecbe12c20dd28372bd69868cc5b7c9c09099` |
| `outputs/theory/B_CONSERVING_MULTIFREQUENCY.md` | `ea430a5f667469b0bd2d392b13ddce9f209fc1d49624d5e4de594011f100221c` |
| `outputs/theory/B_METRIC_ORBIT.md` | `d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880` |
| `outputs/theory/B_PROPAGATION_FORCING.md` | `bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb` |
| `PACKAGE_MANIFEST.json` | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| `plan/04_QUESTION_REGISTER.json` | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| `tasks/B_DEPTH_ALL_REMAINING.md` | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |
| `plan/03_REVIEW_AND_CLOSURE.md` | `d172afbb700ff39225106165d7922f42ba3e2f483cc7f6888c9ea12ce267454a` |
| `inputs/round2/results/B_exact_depth/B0_canonical_corrections.md` | `f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c` |
| `inputs/round2/results/B_exact_depth/B1_orbit_propagation.md` | `a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a` |

## 原题与判定

冻结 B3.5 要求分开解决族最坏例与固定系统无界坏前缀，并检查能量、幅值及算术退化对统一误差界的影响。当前三篇作者证据完整覆盖这项合同。共同小除数类有可达的最坏阶和一个固定系统的无界前缀见证。无共同小除数时，在一条固定对数深度路径上，真实末槽的族最坏误差排除每个固定几何率。精确的非几何包络属于仍可研究的率匹配问题。

## 物理递推及固定族复核

对任何所用频率，$A_2x_{t-1}=x_{t+1}$，$G=xI_4/(2b^2)$，相邻状态的白化平方半径为 $x$。原指数核自核归一得到 $k_{ts}=\exp(x(\cos((t-s)2\pi\alpha)-1))$。物理读出 $B=[0\ A_2]$ 给真下一状态，幅值恒为 $b$。固定 $T$ 时真实 matched row 用 $A=Q/\sum_s Q_{ts}$ 逐行归一，标签矩阵为 $A-D_A$，其中 $D_A=\operatorname{diag}A$。因此 $r^{(0)}=y$ 和 $r^{(\ell+1)}=(I-A)r^{(\ell)}+D_Ay$，首槽恒为 $y_1$。两篇新增稿均对该递推比较，历史标签数为 $T-1$。

有共同 $(\kappa,\sigma)$ 的紧族中，$d(I_1/I_0)/dx$ 是正密度下的余弦方差，故 $q(x)$ 严格下降。有限共同能量界与 Bessel 阶乘尾给统一的原单位强迫常数。将真实有序余量除以 $q_*^L$，得统一 $O(T^{-\delta_*})$。用同一个成员 $(x_-,\sqrt2-1)$ 的常模输出达到对应主项，给无界晚前缀，频率选取与 $T$ 无关。最近整数的二次整范数给该频率 $1/(4|j|)$ 小除数界。

保持 $b$ 和频率只令 $G_x$ 退化时，$\sup_{x>0}q(x)^L=1$，真实族最坏误差在所证短对数区间为 $b+O(T^{-\delta})$。固定 $0<\varepsilon<b$，必要深度随 $x\downarrow0$ 以 $2\log(b/\varepsilon)/x$ 发散。固定 $G=I_4$、取 $b\in[0,b_+]$ 且 $b_+>0$ 时，$x=2b^2$。令 $u=b\sqrt L$，重标理想幅度在紧 $u$ 区间一致趋向 $ue^{-u^2}$，以 $ue^{-c_1u^2}$ 控制尾，得到真实最坏误差 $\sim(2eL)^{-1/2}$。新版补齐了这两处端点条件。另在原 source 固定点，固定有限 $T$ 时 $Q_x^{-1}y\to Q_0^{-1}y$，第 $T\ge2$ 槽极限为 $y_T-y_{T-1}$，模为 $2b|\sin(\pi\alpha)|$。故该退化族没有低于此常量的共同全尾容差起点。

## 显式 $10^{-L}$ 见证

在能量 $16$ 的族内，$\alpha_T=\sqrt2/(T5^L)$ 无理，且 $A_2,B$ 与初态中的 $x_1$ 随其变动，实际 $G$、幅值 $b$、初态中的 $x_0$ 保持。令 $\delta=2\pi\sqrt2\,5^{-L}$，比较行权为 $C_{ts}=\mathbf1_{s\le t}/t$。由 $|1-k_{ts}|\le8\delta^2$ 及行均值 $\bar k_t\ge1-8\delta^2$ 得 $\|A-C\|_\infty\le16\delta^2$。$I-A$、$I-C$ 的行绝对和至多 2。对长度 $j$ 的幂差逐位置换一个因子，得 $j2^{j-1}\|A-C\|_\infty$。连同 $D_A-D_C$ 后分别界定初始项与层和，给稿件式 (4) 的 $2^{L+1}$ 和 $3(L+1)2^L$。

第二物理坐标用 $w_t=b\theta_T(t+1)$。$I-C$ 消去常数且把 $t-1$ 乘以 $1/2$，因此端点主项是 $2^{-L}b\theta_T(T-1)$，对角项范数不超过 $2^{L+1}b\delta/T$。正弦替换误差为 $O(2^Lb\delta^3)$，行矩阵替换误差为 $O((L+1)2^Lb\delta^3)$。第一坐标的常值残差为 $-b[(I-C)^Le_1]_T$，带权行界给 $b3^L/\sqrt T$。其标签及行权替换误差合计 $O((L+1)2^Lb\delta^2)$，相对主项由 $O((L+1)(4/5)^L+30^L/\sqrt T)$ 控制。故在固定路径 $L=\max(1,\lfloor\log T/100\rfloor)$ 上，原单位模长渐近于 $2\pi\sqrt2\,b\,10^{-L}$。

独立有理复算用 $I_m(16)$ 的前 29 项，下一个项和后继比 $64/[30(30+m)]$ 包住余尾，确证 $16\,\underline I_1>15\,\overline I_0$ 与 $100\,\overline I_1<99\,\underline I_0$。同一族的固定参考频率取 $s=4e^{32}$，B3.2 的余量指数严格大于 $1-1/4-(5+34)/100=9/25$。该固定成员误差为 $(1+o(1))bq^L$，$1/100<q<1/16$，因而其几何率不能统一给这一个能量为 16 的族。

## 无统一几何率的离散控制

另一固定族的能量 $x=16+\sum_{j\ge1}10^{-j!}<17$。可显式选 $R=1/32$。对 $|z|\le R$，$|\cos z-1|\le R^2/(1-R^2)$，所以 $|e^{x(\cos z-1)}-1|\le e^{17/1023}-1\le17/1006<1/16$。复分母距离零至少 $15/16$，对闭盘连续且解析的函数，积分算子 $V$ 保持该空间，且 $\|I-V\|_\infty\le 1+17/15<4$。Cauchy 给半径 $R/2$ 内的一致导数界 $O(4^\ell)$。

固定 $|\delta|\le R/2$ 和 $T$，令 $z_t=\delta t/T$。因 $(t-s)2\pi\alpha=z_t(1-s/t)$，真实 $A$ 作用于采样函数给 $V$ 分子分母的各自右端点和。分子对积分变量的导数为
$$
 z_t[-k'(z_t(1-u))f_\ell(z_tu)+k(z_t(1-u))f_\ell'(z_tu)] .
$$
其模至多 $C|z_t|4^\ell$，分母导数至多 $C|z_t|$。区间划分的误差各不超过导数上界除以 $t$，归一化后分母下界保留，故槽位误差为 $C4^\ell/T$。$t=1$ 同样成立，因为 $|z_t|/t=|\delta|/T$。标签中的下一步相位偏移 $e^{i\delta/T}$ 使初值差在带权范数中至多 $C/\sqrt T$。

真实离散比较误差的递推保留 $D_Ay$。有 $A_{tt}\le16/(15t)$，故 $\|D_Ay\|_*\le 16b/15$。由 $A_{ts}\le17/(15t)$ 和带权行绝对和得 $\|I-A\|_*\le49/15<4$。抽取末槽并除以 $\sqrt T$ 后，分别累加初值、历史对角、求积误差，得到更细的
$$
 |d_T^{(L)}|\le C4^L/\sqrt T + C L4^L/T .
$$
这蕴含稿件式 (4)，其中常数对真实缩放角、前缀和深度统一。对充分大的 $T$，$L=\lfloor\log T/100\rfloor$，因 $T\ge e^{100L}$ 得式 (4) 有 $O(e^{-10L})$ 上界。连续比较完全保留了物理末槽单位。

## Taylor 谱、两常数估计和合法频率

$V$ 保持在零点至少消失 $j$ 阶的子空间。作用于 $z^j$ 的 $j$ 阶系数是 $\int_0^1u^j\,du=1/(j+1)$。因此 $I-V$ 在 $n$ 阶 Taylor 系数上的矩阵下三角，对角 $q_j=j/(j+1)$ 互异。$k$ 截断系数为 $x$ 的有理系数多项式，积分逐项产生有理系数，且分母常数项 1，有限逆系数亦为多项式。最高特征值 $q_n$ 的投影由 $\prod_{j<n}(M_n-q_j I)/(q_n-q_j)$ 给出。在 $x=0$，$V$ 对单项式对角，故投影给最高系数 $bi^n/n!$，除以 $b$ 的投影系数是非零 $\mathbb Q(i)$ 多项式。

所选能量的第 $m$ 次有理截断分母整除 $10^{m!}$，尾为 $O(10^{-(m+1)!})$。若 $P(x)=0$ 对某整数多项式 $P$ 成立，截断严格递增，故除有限个截断外，由通分有 $|P(x_m)|\ge10^{-\deg(P)m!}$，又由有界导数有 $O(10^{-(m+1)!})$，矛盾。取实部或虚部即排除所述复系数多项式在 $x$ 处为零。固定 $n$ 后，下阶特征值严格较小，故稿件 (5)–(6) 的绝对值下界对全部充分大 $L$ 成立。

在半径 $r=R/2$ 的上半圆，调和函数 $v(z)=\operatorname{Im}(2rz/(r^2-z^2))$ 等于 $2r(r^2+|z|^2)\operatorname{Im}z/|r^2-z^2|^2$。它非负，在直径为零，在上弧为 $1/\sin\theta\ge1$。对 $\log|f_L|-\log m_L-(\log M_L-\log m_L)v$ 用次调和最大原理，边界上界为零。直径端点的极限上确界也至多零，由 $f_L$ 连续和最后减项非负得到。零点按 $\log|f_L|=-\infty$ 处理。下半圆用 $-v$，两边合并后在固定小圆 $|v|\le\epsilon$，Cauchy 得
$$
 r_\epsilon^n |[z^n]f_L|\le m_L^{1-\epsilon}M_L^\epsilon .
$$
这给 (7) 的指数基数 $(q_n/4^\epsilon)^{1/(1-\epsilon)}$。先取 $\epsilon$ 小，再取固定 $n$ 大，可使基数严格超过 $\max(\rho,e^{-10})$。离散误差于是能被吸收，得到对所有足够晚整数 $T$ 的下界。常数只依赖固定族与目标 $\rho$。

$k$ 实偶，$f_0(-s)=\overline{f_0(s)}$，所以比较函数、真实标签和实际递推都保持共轭对称。有限前缀权重分母严格正，残差对实频率连续。正无理频率能逼近 $[0,r]$ 内经 $\alpha=\delta/(2\pi T)$ 缩放的最大点，包括最大点在零端点的情况。早期层与边界外的比较点无需成为物理见证，最终下界都在合法无理频率族的上确界中成立。若假定某固定几何率上界，取一个更大的 $0<\rho<1$ 即矛盾。若假定 $O(T^{-\eta})$，取 $\rho=e^{-50\eta}$，式 (1) 给至少常数倍 $T^{-\eta/2}$，仍矛盾。

## 原题覆盖

用同一共同小除数族中的固定成员证无界晚前缀，用保持真实幅值和正几何能量的跨频族证统一几何率失效。两种小能量退化分别给出实际原单位下界及相应极限。无共同小除数时，任何沿该指定路径用统一常数维持固定几何主项和幂次前缀余量的上界均被排除，因而算术依赖具有真实物理后果。整题 PASS 立足于冻结合同要求的最坏见证和必要性。精确非几何上界、其他深度路径以及不同能量上的完整率分类不由本证明确定。
