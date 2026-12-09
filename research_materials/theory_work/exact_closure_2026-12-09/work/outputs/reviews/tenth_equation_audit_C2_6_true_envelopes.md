# C2.6 真实均方的全整数尺度与可达振荡包络

**PASS（完整数学合同）。** 对每个固定偶数维 $p=2d\ge2$、$R_0>0$ 和非零实际物理一次读出，在冻结的独立单行重启协议下，原真实 $a_N/a_0$ 的全大整数尺度由一次径向谱 Laplace 和 $\mathcal B(N)$ 确定。具体地，
$$
a_N/a_0=\left[1+O_{p,R_0}\!\left(1/\log M_N\right)\right]\mathcal B(N),\qquad
\mathcal B(N)=\sum_i q_i e^{-2N\lambda_i},\qquad M_N=\frac{\log N}{\log\log N}.
$$
若 $\lambda_j\ge N^{-1}>\lambda_{j+1}$，则 $\mathcal B(N)\asymp_{p,R_0}j^{p+1}[\lambda_j e^{-2N\lambda_j}+\lambda_{j+1}]$。上下包络分别为 $M_N^{p+1}/N$ 与 $M_N^{p-1}\log M_N/N$，各有可达整数子序列。纯幂指数上确界为 1，端点未取到。零物理读出全程为零。

原题 SHA-256 `b5f47a730eef68e82f7a82bbee2c91f60d01cbc10732f4002ab4a332ff3bffa2`。补充证明作者为 cobalt `chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6`；注册题此前由该作者与 Director `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab` 共同推进。审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`，与作者独立。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，冻结注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节和整合范围

- [C2_sharpness.md](../theory/C2_sharpness.md)，SHA-256 `ba6e0376150e07f877a06605045bfee6b60b4a7366620930159955b4e193f184`
- [C3_spectral_conditions.md](../theory/C3_spectral_conditions.md)，SHA-256 `d39616f4e8a359b3837b8b6c9ed9ccdc016a36ecd099415ee034fe90662670f9`
- [C3.md](../theory/C3.md)，SHA-256 `b96e2ed03b986c872513b894eb8373f9dc2b0e9fa26744cfbfb9ab9572c21842`
- [C2_logarithmic_sharpness_bounds.md](../theory/C2_logarithmic_sharpness_bounds.md)，SHA-256 `dd6a15e17711836f4fd9216709f038aeab74f72fe92ef0d8230c70de8251b3ee`
- [C2_cumulative_actual_error.md](../theory/C2_cumulative_actual_error.md)，SHA-256 `0e0b26664122571df40dbd2bdb9f6c99a7df59d31f56a2d339df888e883355a5`
- [C2_discounted_second_moment.md](../theory/C2_discounted_second_moment.md)，SHA-256 `3fea92119026dbd7a0a012425f62a0e05b0932c81740751053439de0afa438bc`
- [C2_cumulative_leading_term.md](../theory/C2_cumulative_leading_term.md)，SHA-256 `ea842f702771aa0227ccbcf179859717c999fd73d6c5971f5e7ab4218afdac77`
- [C2_pointwise_radial_envelope.md](../theory/C2_pointwise_radial_envelope.md)，SHA-256 `ce1cb428ac0da83130b69a04778eecec57315cea644b61c5dcf02534bfb24d60`
- [C2_radial_gap_Jensen_lower.md](../theory/C2_radial_gap_Jensen_lower.md)，SHA-256 `a635100df02b032276e9ac2166aad423f0a42378e6bc50d26b5e582606d83d6d`
- [C2_pointwise_radial_weights.py](../checks/C2_pointwise_radial_weights.py)，SHA-256 `e88c96f82fc0222abdf4cca4ed62eaaa89b21e82fda346aa5390739276939188`
- [C2_pointwise_radial_weights_certificate.json](../checks/C2_pointwise_radial_weights_certificate.json)，SHA-256 `9f50cda5dec65b9f7dc80ae7f377fab8cfa5a8037cbbf9d41392fedd32d4d8a3`
- [C2_pointwise_radial_lower_envelope.md](../checks/C2_pointwise_radial_lower_envelope.md)，SHA-256 `fd7e23a2c3c0efac99611e1cf69f0da3ed3e77322232b0b664288bac1fc0b793`
- [C1_efficiency_gap.md](../theory/C1_efficiency_gap.md)，SHA-256 `99a289e33f6502cdfc561805b0187e26518045e97e13ba3d0dd2b14e782bd195`

冻结 [C0 重启定理](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) 的实际 SHA-256 为 `57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df`。按账本以 C2_sharpness.md 为注册主入口，与新增下包络证明合读。主入口仍保留较早阶段的开放状态文字；新增证明的第 5 节已指向 C1 的单位盘有限阈值对照，冻结 C1 文本尚无指回新证明的链接。两处属于稿件整合事项。Director 的 Jensen 子稿是同一问题的既有辅助证据，本次完整结论由新增证明的真实二阶运算推出。

## 全角谱块与定比窗（4）–（6）

高斯 Wick 配对在同一调和张量一侧含迹时消失，仅留跨侧的 Fock 配对。把单位球面谐波乘高斯半径矩，得 $\|H_\ell\|_{\rm Fock}^2=2^\ell(d)_\ell$。连续用 $\Delta$ 与乘 $\|w\|^2$ 的伴随性，把该平方范数乘上 $\prod_{a=1}^j4a(\ell+d+a-1)$，得 $2^{\ell+2j}j!(d)_{\ell+j}$。球面不同角方向正交，$u$ 的均匀球径向密度为 $d u^{d-1}$，故协方差分成式 (3) 的正交块，重数 $b_\ell=O_p((1+\ell)^{p-2})$，包括 $p=2$。算子有界且有限齐次和稠密，分解可延拓。

加权首一正交多项式的根在 $(0,1)$，单项式系数由 $\binom ji$ 控制。三项递推的两个低阶系数在 $[0,1]$，以每步亏损 $0,1,2$ 的路径计数反向展开，逆变换的系数由 $\binom{2j}{j-i}$ 控制。结合 $c_{\ell,j}/c_{\ell,i}\le(R_0^2/2)^{j-i} i!/j!$，正逆两向的阶乘条带界及范数均独立于角次数 $\ell$。有限首一范数的最小性将指数权的影响夹在 $[e^{-R_0^2},1]$。极小极大在每个角块内按降序比较，得到统一同余因子区间 $[e^{-2R_0^2},e^{4R_0^2}]$，无需给各块的早期比较项预先排序。

结合 $a=d+\ell-1$ 与 $m=\ell+2j$，Jacobi 首一范数的分母是 $(m+d)\binom{m+d-1}{j}^2$。用 $j!(m+d-j-1)!=(m+d-1)!/\binom{m+d-1}{j}$ 可直接化简为
$$
\mu_{m,j}=\frac{d!R_0^{2m}}{2^m(m+d)!\binom{m+d-1}{j}},\qquad
\frac{\mu_{m+1,j}}{\mu_{m,j}}=\frac{R_0^2(m+d-j)}{2(m+d)(m+d+1)} .
$$
固定 $j$ 时该比最终趋零。一个固定扩张因子的谱窗只允许 $m\asymp M_{1/x}$，在每个 $j$ 上至多出现一个足够大的 $m$。乘 $O(M^{p-2})$ 角重数并对 $O(M)$ 个 $j$ 求和，得到 $O(M^{p-1})$ 的定比窗计数。累计到阈值 $1/t$ 的高谱计数则是 $O(M_t^p)$。按 $2^k\le t\lambda<2^{k+1}$ 分带，低带的额外计数因子至多 $(1+|k|)^{p-1}$，被 $2^k$ 权重吸收；高带有 $e^{-2^k}$。这给 $\operatorname{tr}(\mathsf C e^{-t\mathsf C})=O(M_t^{p-1}/t)$，用 $1-e^{-t\lambda}\le\min(1,t\lambda)$ 得 $\operatorname{tr}(I-e^{-t\mathsf C})=O(M_t^p)$。另以有理数复算 352 组角径指标下的 (4)–(5)。

## 泊松化、注入 $L^1$ 质量和晚段压缩（7）–（14）

实际物理各一次行通过球的正交等变和迹的线性归入同一单位方向 $g$。零初值、独立单行与单位增益给 $Q_{n+1}=\mathcal T(Q_n)$、$\int f_n\,d\mu=h_n-h_{n+1}$。由于 $\|Q_n\|_1\le1$，泊松级数在迹范数中可微，导数是 $(\mathcal T-I)Q(t)$。展开真投影后得到
$$
Q'(t)=-\mathsf C Q(t)-Q(t)\mathsf C+J(Q(t)).
$$
对应变参数公式的齐次迹恰是 $\mathcal B(t)$，额外项是正的二阶注入。投影与协方差之间的非交换都保留在这一步。密度核 $\mathcal K(r;w,v)=|\langle\nu(w),e^{-r\mathsf C}\nu(v)\rangle|^2$ 对两端对称。对一端积分再对时间积分，谱定理给 $\int_0^\infty\lambda e^{-2r\lambda}dr=1/2$ 对每个非零谱值成立。均匀球有内点，Fock 解析唯一性排除 $\ker\mathsf C$，因此每端的完整质量恰为 $1/2$。

真实一次方向的 $q_i\asymp\lambda_i(i+1)^{p+1}$ 与闭球评价 $K_{\lambda_i}$ 给 $|\langle \nu,v_i\rangle|^2\le 2\lambda_iK_{\lambda_i}\lesssim\lambda_i(i+1)^{p+1}$。乘目标系数再分前后径向谱段，得到 (11) 的 $O(M_t^{p+1}/t)$，其平方时间可积，故自由密度的时间积分 $D_0$ 有界。实际泊松密度积分 $D$ 为 $L^1$，因每个泊松权重的时间积分为 1，而 $\sum(h_n-h_{n+1})\le1$。用非负换序得到 $D=D_0+\mathcal K_*D$。$\mathcal K_*$ 的 $L^1$ 与 $L^\infty$ 范数均为至多 $1/2$，两空间的 Neumann 解在概率球上相同，故 $\|D\|_\infty\le2\|D_0\|_\infty$。

估计晚时间密度时，$\sup\mathcal K(r)\lesssim V(r)=M_r^{2p+2}/r^2$ 来自 $e^{-r\lambda}\le(1+r\lambda)^{-1}$ 和两端评价。早段 $s\le3t/4$ 用 $\int D\le1$，晚段 $s\ge3t/4$ 用行质量 $1/2$。归一化后晚段系数 $(1/2)(3/4)^{-2}=8/9<1$。任一有限时间窗的运行上确界有限，故严格吸收得到 $\|f_t\|_\infty\lesssim V(t)$。对总迹的早段 $s\le t/2$，用 $D$ 的上界与全协方差迹窗，得 (13) 的 $O(M_t^{p-1}/t)$。晚段利用 $\int_0^{t/2}\int S_v(r)\,d\mu(v)\,dr=\frac12\operatorname{tr}(I-e^{-t\mathsf C})$，给 $O(M_t^{3p+2}/t^2)$。合成 $0\le h(t)-\mathcal B(t)\lesssim M_t^{p-1}/t$。对一个有理非交换二向量例独立核对两端质量 $1/2$ 与压缩系数 $8/9$。冻结实例脚本另逐项复现 $p=2,4$、$j=2,6,10$ 的六组真实特征值和谱权外向区间。以上有限计算只核对常数和实例。

## 分隙谱和、离散整数及首达

对 $x=t\lambda_j\ge1$、$t\lambda_{j+1}<1$，两相邻谱权提供式 (15) 下界。$i>j$ 的带权尾由首项控制。$i<j$ 的前段以 $y e^{-2y}\lesssim1/y$ 和 $\sum_{i<j}1/\lambda_i\lesssim1/\lambda_{j-1}$ 界在 $C/(xj^2)$，这里已除去 $j^{p+1}/t$。该量至多常数乘 $x r_j$，$r_j=\lambda_{j+1}/\lambda_j\asymp j^{-2}$。故得到完整分隙比较。按 $x$ 是否达到 $(\log j)/2$ 分段，$x r_j$ 或 $x e^{-2x}$ 给统一 $j^{p-1}\log j/t$ 下界。式 (14) 的相对余量于是至多 $O(1/\log M_t)$。均值 Jensen 提供先前子稿的下侧证据，真正覆盖每个谱隙的两侧来自此处的全谱和注入余量。

对 $t_\pm=N\pm N^{3/4}$，泊松错侧概率由指数矩界为 $e^{-c\sqrt N}$。真实 $h_n$ 单调且在 $[0,1]$，所以 $h(t_+)-e^{-c\sqrt N}\le h_N\le h(t_-)/(1-e^{-c\sqrt N})$。谱微分用 $2s\lambda e^{-s\lambda}\le2/e$ 给 $|\mathcal B'(s)|\le\mathcal B(s/2)/s$。积过相对宽度 $N^{-1/4}$ 后，热谱和的相对变化至多 $O(N^{-1/4}M_N^2/\log M_N)$，比目标相对余量更小。两列整数 $\lceil1/\lambda_j\rceil$ 和 $\lceil2\log j/\lambda_j\rceil$ 都仍处同一谱隙，分别对应 $x=1+o(1)$ 和 $x=2\log j+o(1)$。于是两条包络都由真实整数序列达到。上包络还排除 $O(1/N)$；下于 1 的每个纯幂指数由上界保证。

$\mathcal B(N)$ 由协方差和物理一次向量决定。对有效 $R_0$，可从球矩积分及一致 Fock 尾取得有限协方差的算子范数包围，以指数算子的 Duhamel 界认证 $\langle g,e^{-2N\mathsf C}g\rangle$，故所给尺度没有调用未知真实 $a_N$。真 $h_N$ 的首达由严格单调性保证，并以 $\mathcal B$ 两侧反演夹住。全局首达的两个尺度分别在真实阈值 $h_{N_j}$ 上可达。相对 RMS 阈值平方后进入相对均方，物理均方阈值除以 $a_0$。固定单位盘的短首达另由 C1 的相邻整数证书给出。
