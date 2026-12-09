# CKD 第四批逐式审查：单频上界、一般度量、传播常数与差分

审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。四组作者为 A2.1 的 `chat_0d5643c9-f354-4eee-b085-c30986c72233`、B2.1/B2.3 的 `chat_571d1e08-03b9-45c8-b927-e8bd49a2360d`、BP.1 的 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`、C2.1 的 `chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6`。本会话的实际 ID 与作者不同，未参与下列推导及作者证书。

冻结包 268 项通过。清单 SHA-256 `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d`，注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。以实际注册项排序键、紧凑 JSON、UTF-8 重算各合同哈希，和模板及共享账本一致。每题的任务卡字节也与注册表一致。[注册表](../../plan/04_QUESTION_REGISTER.json) · [A 卡](../../tasks/A_L1_L2_ALL_REMAINING.md) · [B 卡](../../tasks/B_DEPTH_ALL_REMAINING.md) · [C 卡](../../tasks/C_L3_L4_ALL_REMAINING.md)

| 问题 | 原合同 SHA-256 | 判定 |
| --- | --- | --- |
| A2.1 | `7062f1ed3fd2d0d560fa58ca131964d51a793198010d309815a420af46bac4f8` | PASS · 同一固定单频物理族的全 $N$ 选阶、窗、全尾与充分整数 |
| B2.1 | `442454049da3411624566dc7ba5633c04d5a6733897f306fd8b35db9ef66b771` | PASS · 真实相邻态、完整闭包和两因果核 |
| B2.3 | `5c717cad57c3deeda703465de156841a9abd4ede8c14f3c45ccc609e591f9822` | PASS · 卷积 iff、一般 Haar、固定系统的全 $T,L$ 物理充分界 |
| BP.1 | `5328a50615fa6d61da95a3025c29edb3b0c5f4db544d6b4f7dc052525f713847` | PASS · 全尾认证、$K_*=3$ 族及 $K_*>3$ 的真实反例 |
| C2.1 | `621be170ed7d6a8671786e964095dcefe8918cfe9c228bfc0c6ec61aa6b7d0cc` | PASS · 全部有限 $k$、实际归一化节点及完整余项 |

| 受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/A2.md](../../outputs/theory/A2.md) | `a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20` |
| [outputs/theory/A2_single_frequency_upper.md](../../outputs/theory/A2_single_frequency_upper.md) | `c788d2d900bc4a61fca1e8691c0c01ce027707469fde88a17693bf3610ea6da6` |
| [outputs/checks/A2_factorial_inversion.md](../../outputs/checks/A2_factorial_inversion.md) | `b815194cfd18fdb11a4a2733001d06ae71b3c7d6bf85b80473da074b43fbfbc6` |
| [outputs/checks/A2_integer_certificate.md](../../outputs/checks/A2_integer_certificate.md) | `b919b136c18824e11309431ca932ab81340ec3da1b25e86bb7be31da501c7674` |
| [outputs/baseline/SMALL_DIVISOR_ERRATUM.md](../../outputs/baseline/SMALL_DIVISOR_ERRATUM.md) | `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb` |
| [outputs/baseline/L1_CANONICAL_ERRATUM.md](../../outputs/baseline/L1_CANONICAL_ERRATUM.md) | `eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645` |
| [outputs/reviews/first_equation_audit.json](../../outputs/reviews/first_equation_audit.json) | `1b4cc9b28960ad326adb1f76dd0c5246d6de34a584599ca2ee1300144d6c5ddd` |
| [outputs/theory/B2.md](../../outputs/theory/B2.md) | `9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c` |
| [outputs/theory/B_METRIC_ORBIT.md](../../outputs/theory/B_METRIC_ORBIT.md) | `d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880` |
| [outputs/baseline/PROPAGATION_NORM_ERRATUM.md](../../outputs/baseline/PROPAGATION_NORM_ERRATUM.md) | `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957` |
| [outputs/theory/B_PROPAGATION_CONSTANT.md](../../outputs/theory/B_PROPAGATION_CONSTANT.md) | `f3dfce36005690b64b17dd6524e0619a164dbd9191c6efd12e79634b6f8969db` |
| [outputs/checks/BP_Kstar_witnesses.json](../../outputs/checks/BP_Kstar_witnesses.json) | `3618eb9f3417e2d7270d0ad87126a962bd80d591ca77d8deb73faefd5f6e638f` |
| [outputs/theory/C2_differences.md](../../outputs/theory/C2_differences.md) | `19ae16ce9310c0bff5a2eec4da0d42b271c336309c20126aba18b5c85badfc01` |
| [outputs/checks/check_C2_weights_and_remainders.py](../../outputs/checks/check_C2_weights_and_remainders.py) | `ff27ba4cff6d0d58976a0c64560daff47c7efb1c07662494adb89424753bcd2c` |
| [outputs/checks/C2_weights_and_remainders.json](../../outputs/checks/C2_weights_and_remainders.json) | `bba463166bf6fd27b026e2f70cf50de3aeed515bb6eaccd98962425c08d34233` |
| [outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md](../../outputs/baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | `32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb` |
| [inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) | `475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2` |

## A2.1 · 固定单频的全 N 上界

实际白化轨道为 $c+r(a\cos(2\pi n\alpha)+b\sin(2\pi n\alpha))$，$c$ 固定且与旋转平面正交。自核归一化后 Gram 变为 $e^{-2s}\exp(2s\cos(2\pi(n-l)\alpha))$，$s=r^2/2$。正负两个指数级数相乘得 $p_j=e^{-2s}I_{|j|}(2s)>0$，总和为 1。原单位标签为 $BZ_t$，用于单位方向预算的标签额外乘 $e^{-R^2/2}$。固定非零算术常数排除有理角，Gram 谱原子互异。复内积第一变量线性时，$v_{\pm1}$ 分别含 $\pm iDb$，与 $\zeta_j^{-n}$ 配对；零频为 $e^{-R^2/2}Dc$。谱像只在 $0,\pm1$ 取 $v_j/p_j$，其平方能量为 $V^2$。实际伴随误差乘序是 $P_N\cdots P_1$。有限与无限谱均是奇异概率测度，归一化 Cauchy 变换的系数等于逐步归一化损失系数，平方 Hardy 尾给可见平方 HS。见[冻结单频证明 ``1–5](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md)及[Herr–Weber，定理 1 和命题 1](https://www.mdpi.com/2075-1680/6/2/7)。

截断保留整个目标支撑。有限谱概率测度除以 $P_K$，其初始范数为 $V/\sqrt{P_K}$。同分子 Cauchy 变换的差为 $-F_K V_\mu\mathbf1_{\rm tail}$。在开盘，分母实部 $\ge P_K/2$；对每个保留原子按距弦距半径内外分支，得到比值 $|b_j/A|\le1+4/\rho_K$。奇异测度的等距给尾指示函数变换的 $H^2$ 范数 $\sqrt{\tau_K}$，与盘内乘子界相乘得到加法尾。有限窗上，展开几何和的非对角部分为两个相位移位的余割形式各乘模 $1/2$。以实际最小模 1 频距 $\delta_K$ 套用 Montgomery–Vaughan 的式 (2.1)，其合计绝对误差至多 $\delta_K^{-1}$ 乘系数平方和。取每窗 $m_K=\lceil2/\delta_K\rceil$ 得 Gram 和至少 $\gamma_K I$。逐步投影能量损失 $\Delta$ 给原窗口内积绝对值不超过 $(1+\sqrt{j-1})\sqrt\Delta$，从而整窗收缩为 $q_K=\sqrt{1-\gamma_K/c_m}$。该不等式覆盖所有窗口起点，剩余槽的逐步投影为收缩。[Montgomery–Vaughan，`2 式 (2.1)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

由 Bessel 级数首项及 $j!/(j+\ell)!\le1$ 得质量夹逼，$s/(j+1)$ 递减使最小保留 $b_j$ 在端点。取 $K_0=\lceil6s_+\rceil+1$，$b_{K_0}\le(es/K_0)^{K_0}<1$，此后相邻比 $\le1/2$。在 $n=\lceil\log_2N\rceil$、$h=\lfloor\log_2 n\rfloor$ 上，两个多项式除指数的有理测试对 $n_0$ 后全部整数继续成立，因为 $n^p/2^{n-1}$ 的相邻比在 $n\ge2p$ 下不超过 $e^{1/2}/2<1$。定义 $N_0=2^{n_0-1}+1$ 可避开边界误用。取 $a=L/2=\lceil2n/h\rceil$，由 $n\ge2^h$ 及 $s_+^4h^2\le2^{h+2}$ 得 $a\ge s^2 2^{h/2}$，且 $a\ge1,s$。$L!$ 的最后 $a$ 项各至少 $a$，所以 $b_L\le(s^2/a)^a\le2^{-n}\le1/N<u_N$。同时 $u_N\le b_{K_0}$，故 $K_0\le K_N<L$，且 $b_{K_N}\ge u_N>b_{K_N+1}$。前一侧给最小质量，后一侧给整个双边尾，避免用 $b_K$ 替代 $b_{K+1}$ 的严格阈值。

由 $N\ge2m_K$，$\lfloor N/m_K\rfloor\ge N/(2m_K)$，$c_m\le2m^2$，$\gamma_K\ge mp_{*,K}/(2P_K)$，得 $q_K^{\lfloor N/m_K\rfloor}\le\exp(-Np_{*,K}/(16m^2))$。以 $m\le3\varkappa_0^{-1}(2L)^\sigma$ 及 $p_{*,K}\ge e^{-2s}u_N$ 代入，指数幅度至少 $e^{-2s}2^{\lceil4s_+\rceil}n\ge n\ge\log N$。几何尾 $\tau_K\le4e^{-2s+s^2}b_{K+1}$ 和 $\rho_K\ge4\delta_K$ 再平方给式 (2) 的常数 $32H^2e^{-2s+s^2}C_u\varkappa_0^{-2}$。$L\le20\log N/\log\log N$；对小 $N$ 直接由正交投影取 $D_N\le V$。速率保留实指数 $\sigma$，整数 $J$ 只服务于可认证生效点和容差。所有常数依固定系统与算术常数。

有理充分包络在每个二进制块内随 $N$ 非增；块终点的有理函数在 $n\ge2(4J+1)$ 非增且趋零。因此首通过块的前面全部失败，块内二分可严证前一整数。实例的 $n_0=51$ 两式、块末 $2^{77},2^{78}$ 和相邻整数的多项式余量均以有理数重算，后两余量为 $256$ 和 $-289274653025616091152129$。所以 $289274653025616091152385$ 是所用有理包络的首充分值，真实算法可能更早。大容差 $\varepsilon\ge V$ 或零目标允许 $N=0$。

注册主路径 [A2.md](../../outputs/theory/A2.md) 是已审 A2.2 的原字节，A2.1 的实质论证在新专稿与两个附页。版本绑定以独立读回的文件为准。新稿来源表的旧单频摘要少一个 `b`，表内为 63 位，实际冻结来源 SHA-256 已列入本回执；该笔误未影响所引用的证明版本和数值。没有给 A2.2 或尚未审的 A2 子题颁发新数学结论。

## B2.1 · 真实标签、关系格与有限前缀

由 $C^\top G_0C=G_0$ 得 $O$ 正交。将实际初态投影到两实特征空间和各活动共轭等型空间。对非实角，用 $J_j=(O-\cos\omega_j I)/\sin\omega_j$，在该空间内有 $J_j^\top=-J_j$、$J_j^2=-I$。故 $u_j,J_ju_j$ 给固定初态的二维轨道，重数不增添相位。负一分量用 $0,1/2$ 对应的一个实角色，零振幅删除，直流保留。由相邻状态 $z_{t+1}=Cz_t$ 的首块得唯一标签 $y_t=Bz_t$，实际核和目标使用任意给定 $G$。对特征向量 $(a,b)$，下块给 $a=\lambda b$，上块给 $B(a,b)=\lambda a$，故非零活动特征向量不能被完整物理读出消掉。正指数的正频系数为 $\tfrac12D_0(u_j-iJ_ju_j)$，负频为其共轭；A1 归一化系数换回需乘 $e^{R^2/2}$ 并核对指数符号。

关系格 $\Lambda$ 中的角色对闭包恒定，格外角色的前缀平均由几何和趋零。Haar 平移给同一傅里叶系数，角色代数分离点，故经验轨道测度弱趋 Haar 并密集于 $H$。$z(H)$ 由连续像得出。正交分量的余弦、正弦和负一的符号识别相位，故在 $H$ 上单射。任意实际 $G$ 下的源修正核是 $q_{ts}=K_G(z_t,z_s)/K_G(z_s,z_s)$，分母确属来源列。预测头含对角，标签头只读严格历史。$Q_{tt}=1$，matched row 的共享分母为 $Z_t=\sum_{s\le t}Q_{ts}$。所以 $r_{\rm src}^{(\ell+1)}=(I-Q)r_{\rm src}^{(\ell)}+y$、$r_{\rm row}^{(\ell+1)}=(I-A)r_{\rm row}^{(\ell)}+D_Ay$，两固定点皆为 $Q^{-1}y$，$r_1^{(\ell)}=y_1$。末槽实际仅见 $T-1$ 个历史标签。固定 $T$ 的 source 减去固定点后按 $I-Q$ 的幂传播，一般在 $L\ge T$ 归零，零初值还可用 $v^*_1=0$ 得 $L\ge T-1$。固定前缀这一结论与增长深度的联合证明分别成立。

四相位实例的状态顺序 $(1,0),(0,1),(-1,0),(0,-1)$ 给真实标签 $0,-1,0,1$。一般 $\log q_{ij}=z_i^\top Gz_j-z_j^\top Gz_j$。按 $(\theta_t,\theta_{t+1})$ 方向指数为 $-1,-2,-1,-2$，按因果 $(\theta_{t+1},\theta_t)$ 方向为 $-2,-1,-2,-1$。二者都显示同相位差得到两种权重。此有限实例只核对定义，守恒谱分解与 Haar 论证覆盖冻结父域。

## B2.3 · 一般实际 G 的 Haar 与全 T,L 接桥

**卷积充要条件。** 正查询行因子乘 $q(\theta,\varphi)$ 若成为差核，由对角值为 1 知因子为常数。若 $q$ 平移不变，则反对称对数差 $E(\theta)-E(\varphi)$ 在固定 $\varphi-\theta$ 时为常数，Haar 积分得该常数为零，故 $E$ 常值。取 $\log K$ 同加 $\alpha$ 得 $z(\theta)^\top(C^\top GC-G)z(\varphi)=0$，双线性延拓至实际轨道的实张成即 $G$ 等距。反向由该等距保持核与范数，再用 $n\alpha$ 稠密及连续性得全部平移不变。条件只要求实际轨道张成上的等距。

**正性和物理因子。** $\|w\|\le M$ 给 $q_{\min}=e^{-2M^2}$；配方给 $q_{\max}=e^{M^2/4}$。$d=\int q$ 在同样范围，$Z_t\ge tq_{\min}$。取 $\pi$ 密度 $e^{-E}d/Z_\pi$，转移联合密度化为对称正核 $e^{-E(\theta)-E(\varphi)}K(\theta,\varphi)/Z_\pi$，故详细平衡。Jensen 给收缩。用 $\psi=\sqrt{Z_\pi}\Phi(w)/d$ 的 Fock 评价算子 $J$，$JJ^*$ 相对 $\pi$ 的核为 $Z_\pi K/(dd')$，正好给 $\mathcal A$。$J$ 的 Hilbert–Schmidt 界给紧性；因 $w$ 单射，Fock 多项式一致稠密并可移去正有界权，故 $J^*$ 单射。Dirichlet 型严格正核迫使特征值 1 的向量为常数。对物理第 $j$ 行，以实际一次向量 $a_j=G^{-1/2}B^\top e_j$ 作方向导数，$\langle\Phi(w),\partial_{a_j}\Phi(v)\rangle=(a_j^\top w)e^{w^\top v}$。所以按 $e^{-E(\varphi)}dm_H/\sqrt{Z_\pi}$ 积分得到 $h_j$，且 $Jh_j=a_j^\top w=y_j$。方向导数的实际平方范数为 $e^{\|v\|^2}(\|a_j\|^2+|a_j^\top v|^2)$，故作者的 $\mathcal B$ 控制成立。极分解给 $\operatorname{ran}J=\operatorname{ran}\mathcal A^{1/2}$。通过 $(I-\mathcal A)^\ell J=J(I-J^*J)^\ell$，理想层的谱范数界为 $\mathcal B/\sqrt{2\ell+1}$。

**无限耦合和归一化前缀。** 仍用整个环面有限 Fourier 参数化，条带差 $\|w(\theta+i\eta)-w(\theta)\|\le V_w(e^b-1)$。按正实 $q$ 作权，把 $d$ 的相对变化控制为 $e^{M V_w(e^b-1)}-1\le1/2$，因此闭条带分母下界 $q_{\min}/2$。$J(I-S)^\ell h$ 的解析条带范数对所有 $\ell$ 有同一 $F_\rho$。逐坐标移积分线给 $e^{-b|h|_1}$ 和双变量 $e^{-b(|h|_1+|k|_1)}$ 衰减，各列指数尾可和。乘输入角色 $[v]$ 后积分只选 $[k]=[-v]$，输出按 $[h]=[u]$ 汇总。低盒不同角色数 $\le(2P+1)^m$，高盒剩余类由指数尾控制。结合 $L^2(\pi)$、$L^2(m_H)$ 的密度换算给点值 $I_\ell(P)$，可取 $P=\lceil\log(2\ell+1)/(2b)\rceil$ 使其趋零。这个处理保留有限、混合与共振闭包。

对非恒定角色，前缀平均错误 $\le\min(1,c_h/t)$。把同一界用于分子、分母并用前缀分母均值 $\ge q_{\min}$ 得商误差 $\le2Q_\rho F_\rho\varepsilon_t/q_{\min}$。对真实差值相减，强迫恰为 $D_Ay+(P_T\mathcal A-A_TP_T) f_\ell$。行绝对和给加权最大诱导范数上界 $K_{\rm bd}=1+2q_{\max}/q_{\min}$。将强迫的两个部分乘 $\sqrt{t/T}$ 后，分别至多 $Y/(q_{\min}\sqrt T)$ 和 $2Q_\rho F_\rho\widetilde\varepsilon_T/q_{\min}$。有限次迭代用 $\sum_{j<L}K_{\rm bd}^j$ 得正文的全 $T,L$ 物理末槽界。若固定系统且 $h\notin\Lambda$，每个 $c_h$ 有限；指数权可和使 $\widetilde\varepsilon_T\to0$，无需对所有 $h$ 有共同丢番图常数。令 $L(T)$ 为文中对数路径即给一个联合充分调度。此处 $K_{\rm bd}$ 是一般度量的上界；下面 BP.1 的 $K_*$ 是固定单频上的一步最佳值。当前充分接桥没有关闭 BP.2 的带符号强迫或任意路径问题。

## BP.1 · 固定系统的最佳一步常数

真实 matched row 为 $c_{t-s}/D_t$，绝对行和给 $1-2c_0/D_t+\sqrt t\sum_{s\le t}c_{t-s}/(\sqrt s D_t)$。取符号同向块实现单行范数，故全前缀最佳一步常数是 $\sup_t R_t$。作者证明中的 Fourier 有限角色的任一段普通和由 $B_J$ 控制。对权 $s^{-1/2}$ Abel 求和，末权加权差总和为 1，仍得 $B_J$。高角色的逐项界为 $\tau_J$；先用 $(x/2)^m/m!$ 上界再取几何比 $x/[2(J+2)]<1$ 给完整无限阶乘尾。

写 $S_t=\sum_{s\le t}s^{-1/2}$。分母去掉均值的余量为 $B_J+t\tau_J$，加权分子余量为 $B_J+S_t\tau_J$。在商中减去 $(S_t/t)D_t$，再用 $S_t/t\le2/\sqrt t$、$D_t\ge te^{-x}$，得 $3e^xB_J/\sqrt t+4e^x\tau_J$。积分比较给 $|S_t/\sqrt t-2|\le2/\sqrt t$，对角修正 $2c_0/D_t\le2e^{2x}/t$，合成正文全尾界。先固定 $J$、令 $t\to\infty$，再由 $\tau_J\to0$ 确立 $R_t\to3$。有理频率以实际周期均值与中心化周期和做同一估计，恒定核直接由 $S_t$ 得出。给定正精度，先调 Fourier 尾，再调时间截止，用有理外向区间覆盖有限段。上下式 $\max(3,L)$、$\max(3+\epsilon,U)$ 的差至多 $\epsilon$。认证使用精确可计算参数及对应有理周期或无理情形，无理分母逐个可证严格非零；这不要求有限时间判定任意近似频率的有理性或 $K_*=3$ 的等号。

黄金比族由 $|\sin\pi m\alpha|\ge2/(3|m|)$ 得 $B\le3e^{x^2/4}(x/2)e^{x/2}$。$c_0/D_t\ge1/t$、$S_t\le2\sqrt t-1$；$0<x\le1/10$ 下 $3e^xB\le(9/20)e^{1/5}\le9/16<1$，故每个有限 $R_t<3$，上确界为 3。近 $1/35$ 的固定反例则利用相位扰动 $\le1/2000$、$x=2000$。$k=35$ 时 $x(1-\cos)\le1/4000$，得 $c_{35}/c_0\ge1-1/4000$；$1\le k\le34$ 的余量 $x(8/35^2-1/2000)>12$，所以其比值皆 $<1/4096$。第 36 行只用首非对角项就有 $R_{36}\ge1793741/514125>3$。该 $\alpha$ 的共轭因子界为 $(q/2+105)j$，因为最近整数给第一因子不超过 $q/2$，两共轭之差为 $70j\sqrt2<105j$。二次代数范数非零整数，故满足所写小除数下界。两组真实见证各以该系统固定的 $B=[0,R_{4\pi\alpha}]$ 读出其相邻态标签。一步行和的最坏符号向量仅用于该诱导范数，不用于主张真实层传播的必要下界。

## C2.1 · 固定有理权重、实节点及全 Taylor 尾

对每个 $k\ge2$，平方节点 $1^2,\ldots,k^2$ 的 Lagrange 权在零点为
$$
\ell_j(0)=\frac{2(-1)^{j-1}(k!)^2}{(k-j)!(k+j)!}=2j\,c_{k,j}.
$$
分子与两项分母积均保留符号，故奇矩化成在零的单项式插值。偶矩全消，奇次至 $2k-1$ 只保留一次。用 $y^k-\prod_{j=1}^k(y-j^2)$ 给下一奇矩 $(-1)^{k+1}(k!)^2$。权重不依 $e,t,p,R_0$，阶乘商逐因子至多 1，所以 $\sum_j|c_{k,j}|\le2H_k$，$M_k\le k^{2k+1}L_k$。另用全节点插值基函数在零求导，精确交叉核对 $k=2,\ldots,12$ 的权重及奇偶矩。

取实单位 $e$，$F_e(z)=e^{-z^2/2}\oplus_r z^r e^{\otimes r}/\sqrt{r!}$ 在复紧集范数一致收敛，故是 Hilbert 值整函数；实轴 $z=x$ 上为实际归一化 $\nu(xe)$。正交次数给 $\|F_e(z)\|^2=e^{|z|^2-\Re z^2}=e^{2(\Im z)^2}$。奇部在半径 $\rho$ 的复圆范数至多 $e^{\rho^2}$。经单位范数线性泛函和 Cauchy 系数公式得 $\|A_m\|\le e^{\rho^2}\rho^{-m}$；奇系数余项从 $2k+1$ 起，$|x|\le\rho/2$ 下整个几何尾乘子至多 $4/3$。实节点分别代 $x=jt$，反对称权只保留奇部，低次矩留下 $\iota_1e$。除以 $t$ 后，余量至多 $(4/3)e^{\rho^2}\rho^{-2k-1}M_k t^{2k}$。取 $\rho=1$、$e<3$ 得有理常数 $4M_k$，且 $kt\le\min(R_0,1/2)$，等号节点在域内。证明控制整个归一化级数的 Taylor 尾，非仅 Fock 某个截断。零目标直接取零，一般物理目标只需按真实一次行长度缩放。作者 `--check` 实跑 7 组有理模板、84 个矩，任意有限 $k$ 及余量由上述解析推导负责。谱尾、端点和最优性另属各自原题。
