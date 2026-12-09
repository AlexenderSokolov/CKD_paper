# C2.6 真实均方上下包络的独立对抗复核

**PASS，覆盖冻结 C2.6 合同。** 对每个固定偶数维、正球半径和非零物理一次目标，全部充分大整数的真实均方已有由同一协方差谱定义的匹配尺度。高、低包络各有达到同阶的实际子序列。

审稿人 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa，角色 adversarial_audit。实读项目 HEAD da55a1387b638aecd6501b41c5520513ee90014c。冻结清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d、注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，校验 268 项通过。

| 问题 | 冻结合同 SHA-256 |
| --- | --- |
| C2.6 | b5f47a730eef68e82f7a82bbee2c91f60d01cbc10732f4002ab4a332ff3bffa2 |

主入口及基础稿作者包括 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab），新增真实上下包络及径向谱作者为 cobalt（chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6）。两位作者均与审稿人不同。冻结 C 卡 C2.6 实际 SHA-256 为 e70f97b9acc382eb4eba251929034e64096ea85e1578568a6f4a8c94fa83feb3，冻结 C0 重启定理 SHA-256 为 57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df。既有部分回执只用于核对版本和找出前次剩余的真实注入问题。

| 实际受审文件 | SHA-256 |
| --- | --- |
| [outputs/theory/C2_sharpness.md](../theory/C2_sharpness.md) | ba6e0376150e07f877a06605045bfee6b60b4a7366620930159955b4e193f184 |
| [outputs/theory/C3_spectral_conditions.md](../theory/C3_spectral_conditions.md) | d39616f4e8a359b3837b8b6c9ed9ccdc016a36ecd099415ee034fe90662670f9 |
| [outputs/theory/C3.md](../theory/C3.md) | b96e2ed03b986c872513b894eb8373f9dc2b0e9fa26744cfbfb9ab9572c21842 |
| [outputs/theory/C2_logarithmic_sharpness_bounds.md](../theory/C2_logarithmic_sharpness_bounds.md) | dd6a15e17711836f4fd9216709f038aeab74f72fe92ef0d8230c70de8251b3ee |
| [outputs/theory/C2_cumulative_actual_error.md](../theory/C2_cumulative_actual_error.md) | 0e0b26664122571df40dbd2bdb9f6c99a7df59d31f56a2d339df888e883355a5 |
| [outputs/theory/C2_discounted_second_moment.md](../theory/C2_discounted_second_moment.md) | 3fea92119026dbd7a0a012425f62a0e05b0932c81740751053439de0afa438bc |
| [outputs/theory/C2_cumulative_leading_term.md](../theory/C2_cumulative_leading_term.md) | ea842f702771aa0227ccbcf179859717c999fd73d6c5971f5e7ab4218afdac77 |
| [outputs/theory/C2_pointwise_radial_envelope.md](../theory/C2_pointwise_radial_envelope.md) | ce1cb428ac0da83130b69a04778eecec57315cea644b61c5dcf02534bfb24d60 |
| [outputs/theory/C2_radial_gap_Jensen_lower.md](../theory/C2_radial_gap_Jensen_lower.md) | a635100df02b032276e9ac2166aad423f0a42378e6bc50d26b5e582606d83d6d |
| [outputs/checks/C2_pointwise_radial_weights.py](../checks/C2_pointwise_radial_weights.py) | e88c96f82fc0222abdf4cca4ed62eaaa89b21e82fda346aa5390739276939188 |
| [outputs/checks/C2_pointwise_radial_weights_certificate.json](../checks/C2_pointwise_radial_weights_certificate.json) | 9f50cda5dec65b9f7dc80ae7f377fab8cfa5a8037cbbf9d41392fedd32d4d8a3 |
| [outputs/checks/C2_pointwise_radial_lower_envelope.md](../checks/C2_pointwise_radial_lower_envelope.md) | fd7e23a2c3c0efac99611e1cf69f0da3ed3e77322232b0b664288bac1fc0b793 |
| [outputs/theory/C1_efficiency_gap.md](../theory/C1_efficiency_gap.md) | 99a289e33f6502cdfc561805b0187e26518045e97e13ba3d0dd2b14e782bd195 |
| [outputs/reviews/eighth_equation_audit_C2_leading.json](../reviews/eighth_equation_audit_C2_leading.json) | d18866d77b251885c0e2cd02382d31c08d49b9af72eb8eb89be97bd962745d6e |
| [outputs/reviews/eighth_equation_audit_C2_leading.md](../reviews/eighth_equation_audit_C2_leading.md) | 6340be5f352985b640886299a3e64cc843d32c749b5043b21ec65267e566772a |
| [outputs/reviews/eighth_adversarial_audit_C2_cumulative_leading.json](../reviews/eighth_adversarial_audit_C2_cumulative_leading.json) | c4d28f80c3ff6b390c3b400c194193d52b1efada7a6ce6662fc8029da94132a0 |
| [outputs/reviews/eighth_adversarial_audit_C2_cumulative_leading.md](../reviews/eighth_adversarial_audit_C2_cumulative_leading.md) | f13a0e270515940620179ea208e86a5cb1bc8ba005be6c5d5064d6dd68f145c5 |
| [outputs/reviews/ninth_equation_audit_C2_pointwise.json](../reviews/ninth_equation_audit_C2_pointwise.json) | 0b18a212600b00abff5d7f0a99e7dfd1398b698e2a14d72f91e382ccffa85668 |
| [outputs/reviews/ninth_equation_audit_C2_pointwise.md](../reviews/ninth_equation_audit_C2_pointwise.md) | eb2cdaebc5d2c21940673ae134e71024c2950a89fa61d4f1f11989c660999a4c |
| [outputs/reviews/ninth_adversarial_audit_C2_pointwise.json](../reviews/ninth_adversarial_audit_C2_pointwise.json) | be14857b70855afeee01621e9adc6da5af7c78528309686e3f612d9afc74c189 |
| [outputs/reviews/ninth_adversarial_audit_C2_pointwise.md](../reviews/ninth_adversarial_audit_C2_pointwise.md) | 1b35fa6fc3bbd201507b7ab14c129a7fd51f127e4ccae60d839a19cb2aad07b1 |

## 真实物理目标和全角度谱输入

C0 在实对称 Fock 空间使用单位归一化特征。对同一个真实 AR(2) 和实际 $G\succ0$，独立相邻初值对的白化分布才是半径 $R$ 的均匀球；每个标签仍是 $BZ$。真实方向 $W_g=BG^{-1/2}\pi_1$ 的行按外积求和，旋转共轭与真正的双侧投影转移交换，所以 $a_N=a_0h_N$，$a_0=\|W_g\|_{\rm HS}^2$，不改变物理标签分布。$B=0$ 时误差恒零。除该总能量外，渐近常数只依赖每个固定的 $p=2d$ 和 $R>0$。均匀球在实空间有内点，解析的 Fock 评价为零会使全部齐次多项式系数为零，故协方差在这一对称 Fock 空间单射。

重读径向谱稿的首一正交改基及谱权证明。权 $u^d e^{-R^2u}$ 的端点微分由低阶正交条件得到 $\partial_\rho P_j=a_jP_{j-1}$，三项递推在零点及交替符号保证端点比一侧严格受 $b_j\le1$ 控制。径向有界正逆改基给降序本征值；第 $j$ 模的前块与尾块大小使物理一次系数的主项只能来自 $j$，两侧误差小一个 $j$。因而实际一次方向有 $\lambda_{j+1}/\lambda_j\asymp j^{-2}$ 和 $q_j\asymp\lambda_j j^{p+1}$。该输入独立于新增的二阶迟时注入估计。有限谱权脚本实跑通过六个例子，覆盖 $R=1$ 的 $p=2,4$；一般维数及半径的结论来自解析比较。

重做所有角次数的谱计数。Fock 内积下乘 $\|w\|^2$ 与 $\Delta$ 伴随，高斯跨侧配对给单位球面调和模的平方 Fock 范数 $2^\ell(d)_\ell$，随后每次径向乘方给 $4j(\ell+d+j-1)$。角度块的次数重数为 $b_\ell$；特别在 $p=2$，$b_0=1$，全部 $\ell\ge1$ 有 $b_\ell=2$。有限齐次分解延拓到正迹类算子，不遗漏非一次角模。对任一角权 $u^{d+\ell-1}e^{-R^2u}$，根界和递推路径给统一的三角矩阵行列绝对和。去指数权牺牲固定因子，首一范数合成比较值 (4)。从阶乘直接核得 (5) 的相邻次数比。固定 $j$ 时该比最终按 $m^{-1}$，所以每个 $j$ 在一个固定因子谱带最多给一个足够大的 $m$。$j=O(M_{1/x})$ 且各角重数 $O(M_{1/x}^{p-2})$，得到定比带总数 $O(M_{1/x}^{p-1})$。累计上侧谱数为 $O(M_t^p)$。正项分带求和给 $\operatorname{tr}(\mathsf C e^{-t\mathsf C})=O(M_t^{p-1}/t)$ 和 $\operatorname{tr}(I-e^{-t\mathsf C})=O(M_t^p)$。这两式使用全角度谱，不能用一次块计数代替。

## 真二阶注入、无限时间质量与正性

离散递推在某些谱带可出现负的 $1-2\lambda$，不把该离散因子当非负。对真实 $Q_n$ 作迹范数收敛的 Poisson 和后，生成元为 $-\mathsf C Q-Q\mathsf C+J(Q)$。两条交叉项均为负，秩一项 $J$ 为正；无需 $Q$ 与 $\mathsf C$ 可交换。变参数公式中的 $e^{-r\mathsf C}$ 两侧夹住 $J$，留下正的二阶注入。因 $\mathsf C$ 单射，$\int_0^\infty\mathsf C e^{-2r\mathsf C}\,dr=\tfrac12 I$ 在谱配对下成立。由正项 Tonelli，每个归一化特征的 $\mathcal K_*$ 列质量恰为 $1/2$，对称性给行质量同样为 $1/2$。独立的总时间 $L^1$ 界来自 $\int f_n\,d\mu=h_n-h_{n+1}$ 的真实望远镜及每个 Poisson 时间权重积分为 1。由此先有 $D\in L^1$，再以 $\|\mathcal K_*\|_{1\to1}\le1/2$ 的唯一性把 $L^\infty$ Neumann 解认作 $D$。步骤没有预设待证明的 $D$ 有界性或真实误差极限。

用均匀球样本逆矩界和实际一次谱权，直接项点值平方为 $O(M_t^{2p+2}/t^2)$。对 $\mathcal K(r)$，用正谱上的 $e^{-r\lambda}\le(1+r\lambda)^{-1}$ 控制同阶的平方点值。时间 $s\le3t/4$ 的项由 $\int D\,d\mu\le1$ 控住；迟时间 $s\ge3t/4$ 用行质量 $1/2$。将该段的点值与 $V(t)=M_t^{2p+2}/t^2$ 比较，权重比不超过 $16/9$，所以得到严格的 $8/9$ 收缩。对有限运行上确界吸收，给全大 $t$ 统一的真实 $\|f_t\|_\infty$ 界。这一步不调用最终的 $\mathcal B$ 比较。

取迹时，早段 $s\le t/2$ 用有界 $D$ 乘全角度的热迹 $O(M_t^{p-1}/t)$。迟段用刚得到的 $f_s$ 点值而不能只用损失总质量，另积出 $\tfrac12\operatorname{tr}(I-e^{-t\mathsf C})$。于是迟段为 $O(M_t^{3p+2}/t^2)=o(M_t^{p-1}/t)$。该时间分割和正性给
$$
0\le h(t)-\mathcal B(t)\le C M_t^{p-1}/t .
$$
这正好补上先前回执在谱谷处的真实二阶缺项。累计与 Jensen 稿中的均值下界未被用作二阶等式。旧累计首项、旧最优幂次与新逐点证明在同一物理归约下相容。

## 全整数、两个匹配子序列与尺度

对 $\lambda_j\ge1/t>\lambda_{j+1}$，记 $x=t\lambda_j$、$r_j=\lambda_{j+1}/\lambda_j$。从 $j,j+1$ 两项直接得 $t\mathcal B(t)/j^{p+1}\asymp xe^{-2x}+xr_j$；较早谱尾由逆特征值的相邻比较控制，较晚尾由权重的阶乘下降控制。分割 $x<\tfrac12\log j$ 与相反区间给全大 $t$ 的谷底至少为 $M_t^{p-1}\log M_t/t$。因此真实注入比谷底也低一个 $\log M_t$ 因子。

由 $h_n$ 非增与 $0\le h_n\le1$，$t_\pm=N\pm N^{3/4}$ 的指数小 Poisson 尾从两侧夹真实 $h_N$。使用 $|\mathcal B'(s)|\le\mathcal B(s/2)/s$，平移产生相对误差 $O(N^{-1/4}M_N^2/\log M_N)$，低于 $1/\log M_N$。所以全整数有效值为 $a_N/a_0=\mathcal B(N)[1+O(1/\log M_N)]$。这里 $\mathcal B$ 由同一固定系统的协方差与物理谱权定义，不依赖待估的 $a_N$。

$N_j^+=\lceil1/\lambda_j\rceil$ 给 $x\to1$，达到均方上包络 $M_N^{p+1}/N$；$N_j^-=\lceil2\log j/\lambda_j\rceil$ 给 $x=2\log j+o(1)$，达到均方下包络 $M_N^{p-1}\log M_N/N$。相邻比 $\asymp j^{-2}$ 保证两处取整都留在所需谱隙内。两尺度之比发散。真实 $h_N$ 的最优幂次上确界为 1，$\gamma=1$ 已由高包络排除，全部 $\gamma<1$ 上界成立。绝对 RMS 取 $\sqrt{a_N}$，相对 RMS 取 $\sqrt{a_N/a_0}$，上确界变为 $1/2$ 且端点同样未取到。严格单调性由 $Q_n$ 为非零正迹类及 $\mathsf C$ 单射得到；所以沿两个包络的实际误差阈值，首达整数就是相应 $N_j^\pm$，全整数首达夹界可按单调的 $\mathcal B$ 反解。基准单位盘的具体效率仍由原 C1 证书承担。
