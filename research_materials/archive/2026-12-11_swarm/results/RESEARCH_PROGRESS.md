# CKD 二阶动力系统研究进展

2026-12-11 阶段记要。本表沿用交接包的真实无噪声二阶系统、实际指数核、物理读出和各题原迭代协议。接受范围以各非作者回执中的冻结版本为准。

## 第一批

| 任务 | 本批完成的内容 | 适用范围与入口 |
|---|---|---|
| 真实 source 逐式复核 | 从严格过去标签递推辨认奇偶多项式及首个非恒定位置 | 固定 \(q=1/2\)，\(3\le L\le128\) 的候选稿。[逐式回执](D1/equation_review_v01.md) |
| 整数范围与边界 | 复核两个分支、整数根界和模根覆盖，穷尽 252 个多项式的可能整数根 | 同一深度范围内全部 \(T\ge1\) 的真实末槽残差非零。[范围回执与精确复算入口](D1/director_range_review_v01.md) |
| 临界次阶窗口 | 同一实际预算和传播整数下选择共同截断阶。v03 收录独立审阅要求的外壳截断常数限制 | 式 (1) 的次阶假设给出条件性 matched-row 联合尾及多对数路径推论。下节给出满足该组假设的真实等号系统。[v03 证明](M1/critical_window_v03.md)、[v02 全部修订接口](M1/revision_review_v02.md)、[v03 同版回执](M1/constant_correction_review_v03.md) |

## 五组短命题

| 命题 | 已完成或当前状态 | 精确边界 |
|---|---|---|
| 二周期生成函数与局部递推 | [生成函数与近终止区](D1/director_near_terminal_v01.md)及[独立复核](D1/near_terminal_independent_review_v01.md) | 两变量生成函数、递推、边值及近终止符号。大根的模 12 整数间隙另见下表 |
| 临界次阶窗口 | [共同预算证明 v03](M1/critical_window_v03.md)已[复核](M1/constant_correction_review_v03.md) | 取最终共同 \(J\) 验证同一算术侧，保持实际合成预算和全部次阶条件 |
| 半幂入口的两相下界 | [两相命题](S1/director_two_phase_entrance_v01.md)已[复核](S1/two_phase_independent_review_v01.md) | 两个固定候选相位至少一个非平坦。同一选定相位的真实 source 范数对每个固定 \(c>0\) 具有半幂上极限 \(1\)。S1 下节给出秩一常数型、无有限因子的指定原相位定理 |
| 距离率到 Haar 衰减 | [完整条件证明](Q1/director_distance_to_haar_v01.md)已[复核](Q1/distance_to_haar_independent_review_v01.md) | 若实际最小源的预算距离满足全大预算 \(CR^{-\gamma}\)，则全大整数 \(j\) 的 Haar 衰减为 \(O(j^{-1+1/[2(1+\gamma)]})\) |
| 半整数族与固定根式的端点 | [双向高度比较 v02](A2/half_integer_endpoint_reduction_v02.md)已通过[同版复核](A2/half_integer_endpoint_independent_review_v02.md) | 固定每个 \(n\ge60\) 的正性与零性归约。共同端点及物理族应用仍依赖原条件 |

## 两条主攻线

| 问题 | 当前结论 | 下一道证明义务 |
|---|---|---|
| D1 奇支大根 | \(L\ge13,\ n\ge L3^L/2\) 上唯一实根，修正中心的绝对误差至多 \(33000 L^4/9^L\)。根在 \((m_{\rm pred}-1/12,m_{\rm pred})\) 内，排除该域的整数根。[原稿](D1/cobalt_large_root_v01/proof_v01.md)、[独立复核](D1/large_root_independent_review_v01.md) | 与其他区域的拼接已推进至下两项 |
| D1 全深度整数零点 | [中段定理](D1/director_middle_threshold_56_v01.md)从 \(d=L+1\ge56\) 起成立，[逐式复核](D1/middle_threshold_56_equation_review_v01.md)和[对抗复核](D1/middle_threshold_56_adversarial_review_v01.md)均绑定同一版本。与[近端](D1/near_terminal_independent_review_v01.md)和[二次尾](D1/quadratic_tail_independent_review_v01.md)拼接后，\(L\ge55\) 全解析覆盖。合并[有限证书](D1/director_range_review_v01.md)的 \(3\le L\le54\) 部分，全部 \(L\ge3,\ T\ge1\) 的真实末槽残差非零 | 固定实际反相二周期、\(q=1/2\)、零初始化、单位增益和严格过去标签。其他核参数或迭代协议的结论需要各自证明 |
| Q1 全大预算正幂率 | [二倍奇阶归约](Q1/cobalt_dyadic_transfer_v01.md)的条件命题已通过[独立复核](Q1/dyadic_transfer_independent_review_v01.md)。同一真实两扇区只需验证固定比例阶传递条件。若两扇区可用阶乘指数 \(\beta=1/4\)，则全大预算距离率的任意 \(0<\gamma<1/2\) 均成立。固定比例运行 3e981876-6976-4784-b05d-7150067a8f59 的日志已核 8 个跨阶矩阵和 8 个首源方向。第 15 阶与第 7 阶之间，两扇区归一化增益上界均不超过 \(6.632\cdot10^{-4}\) | 给出全部充分大二倍奇阶的严格阶乘指数改进。有限矩阵支持继续研究这条路线。已有数据覆盖不到该统一量词 |

## M1 真实等号系统

[固定真实等号系统构造](M1/director_actual_critical_system_v01.md)通过[逐式复核](M1/actual_critical_system_equation_review_v01.md)与[对抗复核](M1/actual_critical_system_adversarial_review_v01.md)。在含两个活动频率 \(\alpha,2\alpha\) 的真实 AR(2) 族中固定带交叉的实际 SPD 度量。白化几何与输出旋转先给出共同预算 \(A_0\)、已证合成指数 \(b\) 和传播整数 \(J\)。随后用连分数选择一个固定真实步长，使 \(d_2\sqrt J=b>0\)，并在全部充分大的整数词长成立 \(\Psi_2(k)\le (b/\sqrt J)\sqrt k-k^{1/4}\)。据 v03，同一实际 matched-row 末槽在所有 \(T,L\) 同时充分大时趋零。等号仅相对于采用的 \(b,J\)。[同版验收记录](M1/actual_critical_system_scoped_acceptance_v01.json)。

## 二周期零点分类与容差

- [D1 阈值改进 v02](D1/middle_threshold_refinement_v02.md)将显式中段相对误差控制在 \(28753/(256d)<7/8\)（\(d\ge130\)）。对抗审阅发现半径句缺少 \(m(r)=j/d\) 及式 (2) 的限制，v02 补明这两项，57 个展示公式保持原样。两份差异回执均接受。结合下项浅层闭式，完整分类为 \(r_T^{(L)}=0\) 当且仅当 \((T,L)=(5,1)\) 或 \((8,1)\)。
- [第 56 阶解析中段](D1/director_middle_threshold_56_v01.md)用直接幂积分及负副峰的几何因子把中段起点推进到 \(d\ge56\)。原真实系统与整数接合保持，解析覆盖从 \(L\ge129\) 扩至 \(L\ge55\)，因此新增 74 个解析覆盖深度。[同版逐式复核](D1/middle_threshold_56_equation_review_v01.md)和[独立对抗复核](D1/middle_threshold_56_adversarial_review_v01.md)均通过。[另一席对旧 v01 的回执](D1/middle_threshold_adversarial_review_orx_e6a7a5ca_v01.md)确认原范围句的问题及旧常数组合的阈值瓶颈，范围修订已收录于原 v02。
- [容差推论稿](D1/director_terminal_tolerance_v01.md)证明 \(n=T-1\ge2\) 时，\(L\le n-2\) 的非零残差最小值为 \(4(n-1)2^{-n}\)，最后一个暂态层和永久层的误差分别为 \(2\,2^{-n}\) 和 \(3\,2^{-n}\)。持续达标的公式可独立核验。[独立逐式回执](D1/terminal_tolerance_independent_review_v01.md)已接受这些末端值及持续达标。在 \(0\le\varepsilon<4(n-1)2^{-n}\) 内，持续达标深度为 \(T-2\) 当且仅当 \(\varepsilon\ge3\,2^{-n}\)，其余取 \(+\infty\)。由全深度零点分类，首次达标对 \(T=5,8\) 恒取 1。其他 \(T\ge3\) 的首次达标当 \(\varepsilon\ge2\,2^{-n}\) 取 \(T-2\)，其余取 \(+\infty\)。
- [Q1 有限证书归档](Q1/fixed_ratio_and_source_evidence_v01/README.md)补齐了二倍阶稿数值与原运行日志、提交的绑定。真实源运行给 12 个谱区间和 12 个实际权重区间。第 15 阶两扇区的完整源算子上界均小于同扇区的半阶下界。分层运行 eb9c9fe4-d1aa-408a-8d89-0008a6ae3189 完成 54 个实际源层和 848 种变号组合。[有限节点判据](Q1/cobalt_attenuated_source_nodes_v01.md)的条件推导已通过[同版逐式复核](Q1/attenuated_source_nodes_independent_review_v01.md)。原实际衰减源的统一节点界仍待证明。

- [二周期零点与小容差定理](D1/director_zero_and_tolerance_endpoint_v01.md)在同一真实协议下串接全深度零点和首次、持续达标。新增 \(\varepsilon_*=4(T-2)2^{-(T-1)}\) 等号处的分类，含 \(T=6\) 的首次达标例外。[同版非作者回执](D1/zero_and_tolerance_endpoint_independent_review_v01.md)接受整数拼接、闭端点严格比较、九个小前缀及首达与全尾分类。

## Q1 真实源、有限证书与全预算

- [第 31 阶原日志和版本](Q1/cobalt_attenuated_nodes_31_v01/README.md)给出第 7、15、31 阶的 56 个响应区间。第 31 阶缩小节点区间的余弦和正弦最大范数上界分别为 \(0.77987767434966\) 和 \(0.60527565679790\)。
- 同一第 31 阶的 \(x=1\) 实际密度与完整奇尾给 \(d_{\bar U_1}(R)\le4.55\cdot10^{-8}\) 对每个 \(R\ge0.741\) 成立。[完整尾证明](Q1/cobalt_attenuated_nodes_31_v01/fock_corollary_v01.md)及[同版独立复核](Q1/n31_fock_corollary_independent_review_v01.md)。[谱尾与真实半窗的两项上界](Q1/director_n31_spectral_window_v01.md)已获[独立复核](Q1/n31_spectral_window_independent_review_v01.md)。这组常数来自一个固定逼近元。
- [实际四块证明 v02](Q1/director_four_parity_gram_v02.md)已通过[版本绑定复核](Q1/four_parity_gram_scope_review_v02.md)。每个原读出的两个子块严格正交。第 31 阶每个 512 维读出拆成两个 256 维块，并有共同的实际 Bernstein 右端。式 (7) 的正函数支配不能单独给变号测试所需的式 (8)。
- [常数节点的 Jacobi 矩稿](Q1/jacobi_uniform_source_attempt_v01.md)给出带符号矩总变差的等价子问题。[独立短审](Q1/jacobi_uniform_source_independent_review_v01.md)绑定作者最终 SHA-256 为 2509994ada11b57d86b15ba09d971daca175d010688264c0c126cb611b1e1da0 的副本，接受全阶 \(\beta=1/2\) 界及低半阶测试的 \(\beta=1/4\) 界。全阶严格改进仍需控制负矩质量。对第 7、15 阶四个块的八个整系数系统，精确回代后全部 320 个矩分量非负。这是两个指定阶数上的有限结论。[复算程序](Q1/check_jacobi_moment_signs_v01.py)、[原输出](Q1/jacobi_moment_signs_v01.txt)。

- 四块最高频运行 12e50d2a-e328-42a3-8ba0-38e9272a3ee4 记录第 31、63、127 阶的 60 个实际对偶方向，含 12 个角点。在同一 Gram 上，[加强的逐点支配反例](Q1/cobalt_top_parity_duals_v01/positive_domination_v01.md)与[独立复核](Q1/positive_domination_independent_review_v01.md)证明，对每个正奇数及四块，某个逐点受正函数支配的多项式的逆像范数至少为 \(n!/[8(11/2)^n]\)。以相位角点 \(P\) 为测试，只有最高奇齐次核作用。该结论排除单独用正函数支配推出所需次临界指数。下一估计须保留真实源矩的符号和抵消。

- [低阶与直接高阶的分块响应](Q1/director_low_high_source_response_v01.md)已获[同版独立复核](Q1/low_high_source_response_independent_review_v01.md)。在 \(x\le1/(2\sqrt n)\) 时，低阶投影的阶乘指数为 \(1/3\)，直接高阶源为 \(1/6\)。若实际低阶解产生的混合响应在指定节点上也达到 \(1/3\)，则每个 \(0<\gamma<1/22\) 都给出全大预算距离率。
- [实际源的中阶耦合归约](Q1/director_actual_source_middle_band_v01.md)通过[同版独立复核](Q1/actual_source_middle_band_independent_review_v01.md)。对整个 \(0\le x\le1\)，低阶投影、直接高阶响应和 \(|k|_1\le n/3\) 向高阶的混合响应均有 \(e^{Cn}(n!)^{1/3}\) 界。若实际 \(x=1\) 的中阶混合项在两个真实扇区和全部后续二倍奇阶也满足该界，则可取每个 \(0<\gamma<1/4\)。式 (2) 仍待证明。
- [实际中阶的源层切分](Q1/middle_band_coupling_attempt_v01.md)已通过[独立核验](Q1/middle_band_coupling_independent_review_v01.md)。收缩区间 \(x\le1/(2\sqrt n)\) 的 \(r\ge\lceil n/9\rceil\)，以及实际 \(x=1\) 的 \(r\ge\lceil n/6\rceil\)，在经过全阶逆、中阶投影和高阶耦合后均有 \(1/3\) 阶乘指数。低源阶中的常数节点仍需控制交错 Jacobi 行。
- [Bernstein 矩的相邻阶回接](Q1/cobalt_bernstein_elevation_response_v01.md)通过[同版逐式复核](Q1/bernstein_elevation_response_independent_review_v01.md)。负矩定位到相邻格点和，有 \(2N+1\) 条独立交替和恒等式。常数节点的有符号总质量随阶严格递减。统一的负质量界待证。
- 相邻阶 Bernstein 回接运行 00466a03-8125-4bea-8382-17542712ac66 完成第 15、31、47 阶、四反射块、两个半径的 24 个组合与 6976 条边界恒等式。原日志中旧格点量 \(y\) 的 133504 个加权 Bernstein 系数均得到严格正的下界，最小为 \(1.1336752364968\cdot10^{-7}\)，\(y\) 与新矩 \(q_N\) 的负质量上界均为零。区间为 \(x\in[0,1/(2n)]\) 或 \(x\in[0,1/2]\)，跨模型复核已分派。全部充分大二倍奇阶的统一负质量控制仍待证明。
- 运行 997a8892-0129-4a81-9aed-51a154c8474e 以真实旧矩做 36 组二次型回接对照。在 \(n=7,15,31\)、四块、三个节点上，直接二次型回接和含旧阶 Gram 修正的完整回接的负质量上界均为零。第 31 阶两者的最大加权改变量上界为 \(2.809\cdot10^{-7}\)。跨模型复核继续，统一旧矩估计仍待证。

- [实际源的可调窄频带归约](Q1/director_actual_source_narrow_band_v01.md)已通过[同版独立复核](Q1/actual_source_narrow_band_independent_review_v01.md)。令 \(0<\eta\le1/6\)，把频带缩到 \(\ell<|k|_1\le m\)，其中 \(\ell\approx(1-4\eta)n\)、\(m\approx(1-2\eta)n\)，并只留下源阶 \(r<\lceil\eta n\rceil\) 在原 \(x=1\) 的耦合。若其统一阶乘指数达到 \(1/2-\eta\)，则每个 \(0<\gamma<\eta/(1-2\eta)\) 均给出全大预算率。式 (2) 及等价过滤矩式 (8) 仍待证明。
- 连续 Bernstein 矩认证 b3d2c339-d880-426a-b5cf-8733443eb5e4（固定提交 4cccdd56b0c5081a338e320a27879ef2029104dc）的原日志给出第 7、15、31、63 阶、四块、两个半径共 32 个组合。两区间分别为 \([0,1/(2n)]\) 和 \([0,1/2]\)。按日志汇总，299520 个加权基系数的外向下界全部严格为正，最小下界为 3.4527883267806e-8，负矩质量的上界为零。它把正性验证扩展到这些连续区间。无界阶的统一符号命题仍待证明，跨模型复核继续。

- 中频响应实验 4a525e45-44ab-4eef-b81e-9d6aac93aa7d 在第 15、31、39 阶及两扇区完成 24 组区间。实际 \(x=1\) 的六组中，单独的中频耦合范数至少是最终高频投影的 40 倍，显示完整高频方程中的抵消。另两次已完成的有限运行 900372da-649e-4200-9c3e-eed0f8a2b0bb 与 38367fba-318e-4593-8544-5eff6c575634 分别延伸衰减节点至第 47 阶、认证 32 组窄频带低源尾与受限逆区间。它们的统一量词和进一步解析接口仍待证明。
- [第 47 阶节点与完整 Fock 尾回执](Q1/cobalt_quartz_attenuation_47_review_v01/README.md)给出 \(d_{\bar U_1}(R)\le5.72\cdot10^{-15}\) 对每个 \(R\ge0.741\) 成立。独立复核的 144 个节点包含两扇区，第 31 阶的 56 条与旧运行逐项一致。小型复算重现精确权重界、8 个小阶解及预算 \(0.740145\)、残差 \(5.712\cdot10^{-15}\) 的有理上界。把 \(R=0.741,\ \varepsilon=5.72\cdot10^{-15}\) 代入[已审谱尾与实际半窗接口](Q1/n31_spectral_window_independent_review_v01.md)，可降低 \(C_cH_T(\log T)^{-1/2}\) 的前因子，保留一阶预算项及实际有限前缀余项。全阶正幂率仍需同一真实最小源的无限逼近族。

- [实际 \(x=1\) 单节点稳定回接](Q1/director_physical_node_stable_lift_v01.md)已通过[同版逐式复核](Q1/physical_node_stable_lift_independent_review_v01.md)，适用于四个实际块和 \(n=2N+1,\ N\ge1\)。对任意试验向量 \(r\)，负矩质量记为 \(\mathcal V_N^-(r)\)，旧矩误差记为 \(\varepsilon_N(r)=\|E^{\mathsf T}r-q_{N-1}\|_{M_{N-1}}\)。实际响应范数至多 \(e^{Cn}(1+\mathcal V_N^-(r)+\sqrt{n!}\,\varepsilon_N(r))\)。若四块在全部充分大的二倍奇阶上使这两项达到同一 \(\beta<1/2\) 的阶乘预算，则给出全部充分大实预算的距离率。\(0<\beta<1/2\) 时可取 \(0<\gamma<(1/2-\beta)/(2\beta)\)，\(\beta=0\) 时给超幂率。式 (2) 仍待验证。
- 物理源回接运行 b6943110-1037-4325-94a3-d73e568c6545 在第 7、15、31、47 阶本来的四块上给出 16 组 \(x=1\) 和 16 组 \(x=1/2\) 对照。两种回接的负质量上界均为零。实际 \(x=1\) 的 Haar 加权坐标外向下界最小为 \(1.4577236691213\cdot10^{-6}\)。这是固定阶的可行性证书。
- [有界回接到实际极限矩测度](Q1/director_weak_moment_measure_v01.md)给出另一条件归约，只需在一个无界阶子列上使带符号总变差一致有界、旧 Gram 误差趋于零。它等价于每块的实际无限核方程具有唯一有限带符号测度解。若四块均有该测度，可用实际 Jacobi 多项式精确匹配有限头部，在预算 \(O(N^3)\) 下控制完整尾，得到 \(d_{\bar U_1}(R)\le \exp[-cR^{1/3}\log R]\) 对所有充分大 \(R\) 成立。[同版非作者复核](Q1/weak_moment_measure_independent_review_v01.md)接受等价、唯一性与条件逼近率。实际测度存在性仍待证明。
- [任意带符号旧矩的二次型回接障碍](Q1/cobalt_quadratic_lift_energy_obstruction_v01/README.md)构造实际层系数下的交错旧矩，纯线性回接的最坏增益有统一正下界，作者稿待跨模型复核。所构造旧矩未要求来自实际读出。实际源的归一化矩差分与局部抵消仍有待单独估计。
- [距离率、弱谱尾与二阶端点](Q1/director_distance_spectral_endpoint_v01.md)已通过[同版独立复核](Q1/distance_spectral_endpoint_independent_review_v01.md)。对 \(1/2<s<1\)，实际 \(d(R)=O(R^{-(s-1/2)/(1-s)})\)、弱谱尾 \(\nu_1((0,t])=O(t^{2s})\) 和 Haar 层 \(O(j^{-s})\) 同指数等价。二阶逆矩有限等价于四块极限测度具有实际加权 \(L^2\) 密度。由既有第 47 阶证书，\(10^{-24}\le t\le1\) 时实际截断逆预算不超过 \(0.74672\)。若四块有限测度存在，\(\sigma=1\)，原真实半窗上界为 \(O_c(H_T^4/\log T)\)。实际测度存在性和二阶端点仍待证明。
- [归一化矩的加权平方范数与 Jacobi 衰减](Q1/director_normalized_moment_l2_endpoint_v01.md)把二阶端点化为同阶格点条件。对四块各自某一无界子列，若真实矩 \(q_N\) 的归一化加权平方范数一致有界，即足以得到实际 \(L^2\) 密度。更一般的同阶或相邻阶近似矩可用 Gram 误差趋零。[同版独立复核](Q1/normalized_moment_l2_endpoint_independent_review_v01.md)同时接受端点检验及归一化矩、单向和混合差分的精确 Jacobi 乘子。实际矩的统一平方范数仍待证明。
- 物理密度运行 d211ba1c-c3e5-4859-9419-96e38304b8e0 的 16 组 \(x=1\) 中，3 组有负值见证，第 47 阶块 \(11\) 的最小值上界为 \(-1.8327801654237\)。其 16 组实际块范数上界均不超过 \(1.8855427904069\)。归一化旧矩运行 f8e97859-08e4-4d6b-90b8-bfa2eae5cc1e 的 20 组 \(x=1\) 直接回接均有正下界，其中 19 组通过[位置加权充分下界](Q1/cobalt_local_haar_difference_v01/README.md)。这些量仍限于原日志所列的匹配阶或旧阶，正由非作者分项复核。
- [实际降阶精确矩构造](Q1/bernstein_compressed_moment_lift_v01.md)已通过[同版独立复核](Q1/bernstein_compressed_moment_lift_independent_review_v01.md)。四块精确矩的加权总变差若在共同有界相邻比尺度上满足 \(T_N=O(N^a)\)，则所有充分大实预算有 \(d_{\bar U_1}(R)\le\exp[-cR^{1/(2a+3)}\log R]\)。若 \(T_N\le\exp(O(\sqrt N))\)，则给 \(\exp[-c\log R\log\log R]\)。两个条件都仍待实际全阶估计。
- [近似矩的正幂可行性判据](Q1/director_approximate_moment_power_criterion_v01.md)把真实正幂率等价为有限凸问题的全尺度上界。允许候选不精确，实际带权总变差至多 \(e^{An}\)，同阶 Gram 误差至多 \(e^{-\delta n}\)。正向推导将 Gram 误差直接计入真正 Fock 残差，反向构造保留真实权重和可见投影。[同版独立复核](Q1/approximate_moment_power_criterion_independent_review_v01.md)接受双向与有限对偶判据，以及多项式 Gram 误差的条件率。实际可行性的统一估计仍开放。
- [第 47 阶密度的更高 Gram 方程证书](Q1/director_n47_uniform_gram_witness_v01.md)给出同一组实际密度在所有 \(N\ge23\) 的稳定候选，四块带权总变差小于 \(1\)，同阶 Gram 误差小于 \(3.15\times10^{-13}\)。[同版独立复核](Q1/n47_uniform_gram_witness_independent_review_v01.md)接受固定容差的全高阶界，随阶衰减界另待证明。
- Beta 平均运行 ffadc894-df50-49d0-b292-30ac6492ac7f 完成 80 组截止比较。物理 \(x=1\) 的半阶截止 20 组均有正的全域充分余量；固定三阶截止 18 组由同一方式获得正余量。第 63 阶半阶截止的四块高模态平均余项上界最大为 \(3.14854\times10^{-7}\)。有限日志支持继续比较相邻阶增量和旧模态漂移，尚无统一全阶估计。
- 相邻阶运行 72fb7467-497c-4913-93c2-5fed3e6e35b5 完成 32 组真实对照。在 \(x=1\) 的 16 组中，Beta 范数下的旧模式漂移均大于新增条带。比较第 45 与第 47 阶时，[同一格点的逐格误差证书](Q1/cobalt_adjacent_beta_increment_bounds_v01/README.md)上界为 \(1.797\times10^{-5}\)，待交叉复核。有限比较未给任意相邻阶的衰减率。
- [跨阶 Gram 能量恒等式](Q1/director_gram_energy_increments_v01.md)给出第 47 阶之后四块相邻的旧层漂移与新层失配的累计平方和小于 \(1.98\times10^{-25}\)。每个充分大的二倍区间均有一个共同阶达到 \(o(L^{-1/2})\) 的未缩放能量增量。它还将正幂可行性所需的指数 Gram 估计压到约 \(n/\log n\) 的较低阶，前提是候选矩的带权总变差和该低阶误差满足正文式 (6)。[同版独立复核](Q1/gram_energy_increments_independent_review_v01.md)接受四块平方和、共同好阶及条件推论。
- [第 47 阶低 Jacobi 锚点](Q1/cobalt_fixed_low_jacobi_anchor_v01/README.md)给出所有更高奇阶中，四块在双次数 \(k\le3\) 的逐点漂移均小于 \(2\times10^{-8}\)，且归一化均值至少 \(0.23564181690\)。作者稿待交叉复核，完整低阶非恒定部分及高阶余项仍待估计。
- [任意旧矩的相邻回接最小质量](Q1/cobalt_bernstein_lift_cost_v01/README.md)已获非作者复算与范围核对。最坏输入的一步最小质量放大为 \(\Lambda_N\sim\pi N/2\)，所以逐阶使用通用最坏代价只能给临界阶乘级的预算。实际读出需要额外的跨阶结构。
- [四块低 Jacobi 正余量 v02](Q1/cobalt_anchored_low_positive_v02/README.md)给出真实 \(x=1\) 四块的 \((5,5)\) 投影在所有奇数 \(n\ge47\) 上逐点大于 \(0.18465\)。[独立回执](Q1/cobalt_anchored_low_positive_review_quartz_v01.md)复算第 47 阶的 56 个区间、矩形传递和细分。v02 说明五个负值的截断和共同见证点，并区分四块共同下界与向下取小数。真实高阶 Beta 平均的统一亏损估计挂起。

- [第 79 阶有限证书](Q1/cobalt_n79_source_decomposition_v01/README.md)以同一实际 Gram 复核真实 \(x=1\)，近顶 \(m=61\) 与完整 \(m=79\) 各在四块和两种 Jacobi 截止上得到零亏损，共 16 组。已复算冻结日志的 6400 个主元记录和完整源 \((9,9)\) 扣除切向后的统一有限余量 \(>0.15253970\)。非作者同版审阅已分派。
- [切向精确密度](Q1/cobalt_source_tangent_exact_v01/README.md)的原物理预算小于 \(0.119\)。扣除此项把正幂率与端点问题归约到同一源的径向与混合法向。[法向系数稿](Q1/cobalt_mixed_normal_score_v01/README.md)给出混合法向右端的两阶降阶公式及联合法向右端的逐系数下界。两份全阶稿待非作者同版复核，实际逆响应仍需统一带符号控制。

- [法向齐次表示](Q1/director_normal_source_homogeneous_v01.md)将真实径向与混合法向合成写为有限密度的齐次级数。在实际可见投影后，行列式项变为单个异坐标二次乘子，除以阶数后的 Fock 算子范数至多 \(2/\sqrt{55}\)。[同版独立短审 v02](Q1/normal_source_homogeneous_independent_review_v02.md)接受五项核对点并改正旧回执的公式与表述笔误。原全预算率所需的逆估计仍开放。

- [第 63 阶 \(J=48\) 节点短审](Q1/cobalt_n63_attenuation_review_v01/README.md)绑定运行 c695af83-fe07-4fd2-aa7e-fa7db76e0870 和实际固定参数。原日志有 4096 个主元、两扇区 64 个节点，含两个实际 \(x=1\) 控制。64 项权重误差独立复算一致，共同最大上界为 \(2.4610691965904\times10^{-7}\)。此处采用单阶离散节点证书。[作者冻结回执](Q1/quartz_n63_attenuation_freeze_v01/README.md)和[原日志](Q1/quartz_n63_attenuation_freeze_v01/run.log)已归档。[元数据勘误](Q1/quartz_n63_attenuation_freeze_v01/ERRATUM.md)记录直接父提交与两条原始主元进度事件。[后续作者回执](Q1/quartz_n63_attenuation_freeze_v01/README_v02.md)和[重放入口](Q1/quartz_n63_attenuation_freeze_v01/replay.py)已入档，入口直接读取随档两份日志。以标准库运行该入口，45 行逐项与冻结回执一致（忽略日志路径）。两份日志的改动副本均以退出码 2 停止。
- [缩放族条件归约](Q1/cobalt_normal_dilation_criterion_v01/README.md)把物理法向源写为一个缩放导数和两项积分，式 (3) 的三族统一原预算距离界待证。[第 7 阶有理校准](Q1/cobalt_normal_dilation_family_v01/README.md)及[离散预算到 Bernstein 包络](Q1/cobalt_dilation_bernstein_budget_v01/README.md)保留各自声明范围。后续第 31、63 阶缩放对照（冻结提交 6f51f10a120cd90a1e66ad4a2410d10431211ab9）确认零次启动，随全阶正幂率及二阶逆谱端点一并挂起。

- 缩放与混合法向稿的 \(\psi\) 轴奇块存在一处共同常数勘误。原权重 \(e^{-2t}\) 给出 \(Q_1(t)=4t-1\)，两份 v01 采用了 \(4t-3\)。第 7 阶旧校准的两项 \(v=1\) 几何密度对应旧公式，原径向、二次族和 \(v=0\) 的几何密度保持各自原范围。真实完整源的第 79 阶和实际节点的第 63 阶使用直接源。[混合法向勘误](Q1/cobalt_mixed_normal_score_v01/ERRATUM.md)与[缩放归约勘误](Q1/cobalt_normal_dilation_criterion_v01/ERRATUM.md)已冻结。[独立范围核对](Q1/director_psi_odd_scope_review_v01.md)给出常数修正、共同下界和条件率的复推。旧稿、代码和日志作为原始记录保留。

## S1 指定原相位

- [秩一常数型形式入口](S1/rank_one_formal_entrance_v01.md)已通过[同版独立逐式复核](S1/rank_one_formal_entrance_independent_review_v01.md)。在无有限因子的实际系统中，以 Perron 概率为零阶，下一阶的平均可解条件唯一确定本阶常项。每阶支付一次常数型小除数损失，固定窄条带的形式系数满足 Gevrey-1 界。
- [真实正轴入口余项](S1/director_positive_axis_remainder_v01.md)已通过[逐式复核](S1/positive_axis_remainder_equation_review_v01.md)和[对抗复核](S1/positive_axis_remainder_adversarial_review_v01.md)。证明给出同一实际入口对全部截断阶 \(M\) 的 \(C(Ax)^M M!\) 一致余项。对固定非零物理投影，一阶系数为非恒零解析函数，零点集有限。其余预先指定的相位，以及任何已有有限阶非零物理系数的相位，均可回接真实半幂路径。
- [切向圆盘与指定原相位](S1/director_tangent_disk_specified_phase_v01.md)通过[逐式复核](S1/tangent_disk_specified_phase_equation_review_v01.md)和[对抗复核](S1/tangent_disk_specified_phase_adversarial_review_v01.md)。实际 Fock 空间中的一次共轭将误差降至 \(O(|x|^2)\)，在切向圆盘内由 \(\Re x\) 的谱隙控制。全零形式系数将使实际标记比值在圆盘上满足全阶零余项，解析唯一性与该原相位的非恒零性给出矛盾。因此对无有限因子的秩一常数型、非恒零真实物理输出，在每个原相位及每个固定 \(c>0,\,0<\beta<1\) 的 \(L_T=\max(1,\lfloor cT^\beta\rfloor)\) 路径上，真实 source 的归一化范数上极限等于 1。见[子域验收记录](S1/specified_phase_scoped_acceptance_v01.json)及[背景哈希勘误](S1/background_input_digest_correction_v01.json)。有限闭包因子、其他算术类和更高秩另行处理。
- [秩一常数型的有限因子推广](S1/rank_one_finite_factor_extension_v01.md)通过同版[逐式复核](S1/rank_one_finite_factor_equation_review_v01.md)与[对抗复核](S1/rank_one_finite_factor_adversarial_review_v01.md)。对固定 \(p\) 和真实闭包 \(\mathbb T\times\mathbb Z/p\)，原真步 \((\omega,s)\) 中 \(s\) 生成有限因子、\(\omega\) 为常数型。混合小除数允许把形式界、正轴余项及切向圆盘论证接到每个指定原相位。因此同一真实 source 的半幂结论及所述全部幂深度上极限结论适用。见[子域验收记录](S1/finite_factor_scoped_acceptance_v01.json)。
- [固定比例前缀区间推论](S1/director_fixed_ratio_prefix_window_v01.md)通过[独立短审](S1/fixed_ratio_prefix_window_independent_review_v01.md)。对每个充分大的整数 \(N\) 和每个原初相，在 \(N<T\le HN\) 内至少一个原前缀满足 \(\|r_T^{(L_T)}\|_2\ge e^{-C_1L_T}(T/L_T)^{L_T}\)。\(H,C_1\) 与起点阈值可对该固定系统的全部相位统一，所找到的前缀可依赖相位。适用于同一有限因子与常数型子域。

## 候选稿复核

- [P1 逐式审阅](P1/composite_equation_review_v01.md)接受有限围道包络和特定同对象比较。[尺度及固定点勘误](P1/composite_scale_correction_v01.md)已通过[同版独立短审](P1/composite_scale_correction_independent_review_v01.md)。一般和特殊度量的严格阈值分别为 \(\kappa\sqrt J<b\) 与 \(\kappa_1J<b_0\)，保留同预算条件和真实固定点门槛后的深尾。
- [谱临界阶到真实半窗的对抗审阅](Q1/spectral_window_adversarial_review_v01.md)已接受原归约和二阶逆矩有限时的条件结论。[补充验收清单](Q1/spectral_window_acceptance_record_v01.json)绑定两份不同非作者、原冻结正文和清单，登记仅限已有结论的范围。[全大预算距离率的下游推论](Q1/director_distance_to_physical_window_v01.md)给出原半窗第一坐标与向量的 \(O(H_T(\log T)^{-s(\gamma)})\) 条件上界，已通过[独立复核](Q1/distance_to_physical_window_independent_review_v01.md)。实际距离率和端点未定。
- [A2 基础稿](A2/foundation_equation_review_v01.md)、[覆盖计数](A2/coverage_equation_review_v01.md)和[高半整数极值](A2/half_integer_full_adversarial_review_v01.md)已补齐相应审阅。覆盖计数给必要条件与条件推论，保留同一冻结族、共同常数和每个充分大整数的量词。
- [A1 固定素支撑障碍](A1/fixed_prime_support_equation_review_v01.md)已有逐式回执。接受的是固定支撑构造的必要限制。普通端点正性与零性仍开放。

## A1 固定根式轨道的移动 Bessel 质量层

- [移动薄层计数稿](A1/director_bessel_shell_count_v01.md)已通过同版[逐式复核](A1/bessel_shell_count_equation_review_v01.md)和[对抗复核](A1/bessel_shell_count_adversarial_review_v01.md)。固定原真实频率 \(\alpha=(\sqrt2-1,2-\sqrt3)\) 与实际 Bessel 质量，令 \(X=\log N/\log\log N\)。对每个充分大的整数 \(N\)、任意圆周中心 \(\theta\) 和 \(K_0\log X/\sqrt X\le\rho\le\rho_0\)，有至少 \(cX\rho/\log X\) 个不同的正坐标整数 \(k\) 同时满足 \(p_k\asymp(N\rho^2)^{-1}\) 及 \(2\rho\le\|k\cdot\alpha-\theta\|_{\mathbb T}\le4\rho\)。其中 \(O(\sqrt X)\) 是光滑加权计数误差。用同一非零物理输出及原 Hardy 谱尾可独立恢复全整数的 \(ND_N^2/V^2\ge c_{\rm phys}X^{3/2}/(\log X)^2\)。该结果补足移动质量层计数，精确低谷指数和更薄角距的逐整数命中界仍开放。

## 保留的三个开放命题

本阶段收完已经成形的有限对照、同版短审与可直接核验的二周期推论。下列开放命题暂挂起，后续有明确的解析入口时按所列证明义务接手。

1. 在原四个实际块、真实 \(x=1\) 上，沿相邻比有界的无界奇阶序列构造同阶试验矩，使带权总变差至多 \(e^{An}\)、实际 Gram 误差至多 \(e^{-\delta n}\)，其中 \(\delta>0\)。可用已审有限凸对偶检验该条件。第 47 阶升阶证书已给所有 \(N\ge23\) 的固定误差起点；跨阶 Gram 恒等式显示，只需在约 \(n/\log n\) 阶验证给定候选的指数误差与总变差预算。若可直接控制精确矩总变差，可采用已审降阶构造；若四块的真实归一化矩平方范数各自在无界子列一致有界，则可进一步判定二阶端点。
2. 在真实固定等号系统中追踪 \(k^{1/4}\) 余量降至有界时，原过渡区的实际物理项是否仍趋零。以同一白化几何构造 \(d_2\sqrt J=b\) 且余量耗尽的实际步长，检查中心、肩部和固定点补项是否需要来自同一固定对象的新比较。
3. 在秩一但非常数型的有限型无理转角下，核对实际非零物理入口能否在切向圆盘得到 \(C(A|x|)^MM!\) 的全零级数检验界。第一步是控制穿过同一共轭的真实低阶源卷积与小除数，比较一般形式分支的高阶预算和实际投影所需的预算。
