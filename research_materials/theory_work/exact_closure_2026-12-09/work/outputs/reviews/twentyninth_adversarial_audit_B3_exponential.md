# B3.6｜指数小除数冻结稿：独立对抗复核

- `reviewer_id`：`chat_10c5f592-b97c-a96d-c4d6-517fc68268d7`
- `review_role`：`adversarial_audit`
- 受审产物：[指数小除数冻结稿](../theory/B3_mixed_metric_exponential_divisors.md)，SHA-256 `e4305846050b45e0fe509a9e7664c81bd2c4a081e18091d44a23548eebfa89f9`（按原文件字节复算）。稿件署名 `@prism`；本人未参与该稿的推导、写作或修订，独立核查原稿和证明依赖。
- 对应冻结问题：[B3.6 注册条目](../../plan/04_QUESTION_REGISTER.json#L907-L930)，规范化条目 SHA-256 `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`（按键排序、紧凑分隔、保留 Unicode 的 UTF-8 JSON 复算）。
- 判定：**PASS（仅冻结 $2\gamma<b$ 的充分性子结论）**。未发现阻断项。`answers_original_contract=false`：同域必要率和强小除数域仍开放。

## 对象与量词

固定真实紧致有限频 AR(2) 轨道、相邻状态拼接、实际正定交叉度量、真实线性标签和原 matched-row 协议。审查的是该固定系统对任意整数联合路径 $T,L\to\infty$ 的物理末槽残差趋零。使用 [多项式小除数稿](../theory/B3_mixed_metric_polynomial_divisors.md#L5-L19) 的真实半阶源和实际详细平衡空间；常数允许依赖固定系统、指数余量及已固定的截点参数。父题要求在同一系统域、算法、路径和精度量词下配对充分与必要结果并完成 B2/B3/BP 父覆盖；本稿只增加一个充分性子域。

## 所有小除数接口的共同正余量

记 $A_s$ 为实际商角色上 Banach 值的加权 Wiener 空间，范数为 $\sum_u e^{s|u|}\|\widehat f(u)\|$，固定核的来源系数用真实查询点的一致范数。最短代表元长度可次加，故卷积乘法有界；实旋转平移等距，Haar 投影只取零角色。密集生成使 $u\mapsto\chi_u(\alpha)$ 在商对偶单射，含有限分量时也成立。固定 $\gamma<\gamma'<b'/2<b/2$，并取 $\rho=(b'-2\gamma')/4>0$。limsup 给所有非零角色的逆除数上界 $Ce^{\gamma'|u|}$，有限个短角色并入同一常数。一次去均值求解或取有限几何和的非零模乘子从 $A_s$ 到 $A_{s-\gamma'}$ 有界；后者界与槽数无关。

- **冻结两阶共轭。** [晚历史稿 §1](../theory/B3_nonconformal_weak_source_rate.md#L14-L54) 第一右端 $J-S$ 在 $A_{b'}$。解 $A$ 在 $A_{b'-\gamma'}$；$D_2=-JA_++J_2+AS$ 的三个乘积和固定项都保留这一权。中心化后第二解 $C$ 在 $A_{b'-2\gamma'}\subset A_\rho$。展开 $BX_+-XK$ 的一阶系数 $A_+-J-A+S$、二阶系数 $C_+-C+D_2-H_2$ 都抵消；实轨道上一致余项为 $O(h^3)$。该步骤无需对窄条带输出再求第三次共轭。
- **移位盒分离与高尾。** $v+B_K$ 内两角色之差长度至多 $2K$，非零点本身长度至多 $K+|v|$。连同锚点 1 的统一弦距下界可取 $\delta=C^{-1}e^{-\gamma'(2K+|v|)}$；删掉盒中若有的平凡角色，再按圆上到 1 的弧距排序，第 $j$ 个距离至少 $c j\delta$。逆距平方和为 $O(\delta^{-2})$，Cauchy–Schwarz 后开方，盒内代价恰至多 $Ce^{\gamma'(2K+|v|)}$，无须乘角色总数。对 [强迫分子](../theory/B3_fixed_nonconformal_high_frequency_compact.md#L47-L65) 的 $q_G(\theta,\cdot)/d_G(\cdot)$ 系数按 $v$ 累加，费用 $e^{\gamma'|v|}$ 由 $A_{b'}$ 支付；行均值项直接以 $\|\mathcal A F_p\|_\infty\le C\|F_p\|$ 和一次固定核几何和界控制。
- **Fock 尾的权重。** 截断对象是 $d_GF_p$。第 $n$ 阶只有 $|u|\le nd_*$，且无权系数绝对和至多 $C M_1^n/\sqrt{n!}$：可取 $M_1$ 为实际白化状态的向量值 Wiener 范数，用张量积与一致的 $\|(I+pS)^{-1}a_y\|\le2\|a_y\|$。乘 $e^{b'nd_*}$ 只改变线性指数，尾和从 $n>K/d_*$ 起为 $O(e^{-cK\log(K+2)})$，在 $A_{b'}$ 中即成立，卷积固定乘子后仍在同一权，几何和后至少保留 $A_\rho$ 的余量。若轨道常值，可统一取 $d_*\ge1$。因此冻结稿第 18 行的界成立；$K=\lceil C_1\mathscr W(R)\rceil$ 给尾部 $O(R^{-2})$ 及 $e^{2\gamma'K}=R^{o(1)}$，故 $B(p)\le C(1+R)^{-19/40}$，对 $\Re p\ge-1/2$ 一致。
- **前缀、直接项、Haar 读出、实际行偏差。** 在 [有序读出稿](../theory/B3_nonconformal_ordered_readout.md#L7-L40) 中，$q_t^p$ 的来源是 $\xi^2\Phi F_p=J(I+pS)^{-1}a_y$，而 $q_t^{[1]}$ 和固定多项式读出 $Q_t^{h_0}$ 的来源分别是 $\xi^2\Phi$ 与 $\xi^2\Phi h_0$。前者用假设中的 $J$，后两者用实际 Fock 特征及 $\xi^2$ 的有限条带界（在有限频状态下，$\Phi$ 与 $\xi^2=\exp(-w\cdot w)$ 在任意固定有限条带均有界）及有限角色乘法。每个源只需一次除数；行偏差用 $Z_t-t d_G(\theta_t)=\langle\Phi_t,q_t^{[1]}\rangle$。直接项用同一 $q_T^p,q_T^{[1]}$，不再除一次。固定点传播中所用的 [BP.3 两个偏差](../theory/B_PROPAGATION_CRITICAL_TAIL.md#L24-L51) 正是来源核 $q_G$ 与冻结 $J$ 的一次几何和；在商群上作这两笔和即可。其环境格版本的算术条件也成立：$|(h+\Lambda)|\le|h|_1$，故加权和由 $\sum_h e^{-(b'-\gamma')|h|_1}$ 支配。BP.3 的两次离散分部求和不产生第二次除数。
- **外壳端点的定量余量。** 冻结稿第 20、33 行省写了旧 $R^{-1/4}$ 的替换。令 $g_p=\xi^2\Phi F_p$，单个系数同时有 $C R^{-1/2}$（实相位 Cauchy–Schwarz）与 $C e^{-b'|u|}$（统一条带）两界。取 $\vartheta=\rho/b'$ 作几何插值，得 $C R^{-\vartheta/2}e^{-(b'-\rho)|u|}$；由于 $b'-\rho-\gamma'>\rho$，乘一次逆除数后仍可在 $A_\rho$ 求和。故任意前缀的 $q_t^p=O(R^{-\vartheta/2})$，末槽直接项为 $O(R^{-\vartheta/2}+R^{-1})$。旧稿的具体 $1/4$ 无需继承；新的固定正幂已足够，且与两次共轭共用同一个正权。

## 轮廓接缝与整深度

1. **采样与点值。** 取 $K=\lceil C_2\mathscr W(T)\rceil$ 使统一余项为 $O(T^{-2})$。真实连续槽的 Gram 对角为槽数 $N$，非对角每项至多 $2D(2K)$，行和至多 $C(1+K)^m D(2K)=T^{o(1)}$。因此平方质量为 $C(N+T^{o(1)})\|F_p\|^2+CN T^{-4}$；末槽点值为 $C(1+K)^{m/2}\|F_p\|+CT^{-2}$。前者在全历史 $N\asymp T$ 吸收额外项；过渡壳可直接用同槽抵消和 Fock 向量范数，不须替较短窗口假设同样的吸收。
2. **低频及接线。** [一般度量强迫稿低直段](../theory/B3_matchedrow_general_metric_forcing.md#L117-L134) 只要 $B(v)=O((1+|v|)^{-s})$、$0<s<1/2$；此处 $s=19/40$。固定 $K_*$，在 $D=\max(T,L)\le K_*T\log T$ 上，$V=K_0\sqrt T$、接线长度 $O((1+V^2)/D)$，且 $|U_T|\le C T^{-1/2}B(p)$、$|w^{-L}|\le e$，接线趋零。[内移轮廓](../theory/B3_nonconformal_normal_rate.md#L30-L76) 在取模前变形：不跨 $p=0$ 或有限前缀极点 $-Z_t$，理想谱无半平面内极点；固定 $T,L$ 封口上 $U_T=O_T(R^{-1}B(p))$，弧长 $O(R)$，故封口消失。原边界的径向取极限也有可积支配：用同一 Fock 截断在 $K\asymp\mathscr W(R)$ 得 $\|F_p\|_\infty=O(R^{-s})$，故理想生成函数在 $w=1$ 附近至多 $O(|1-w|^{-1+s})$，而真实有限前缀生成函数在闭盘解析。长弧的能量界利用 $D\log(1+T/D)\le T$，长弧从 $V$ 到 $R_0=T^{9/10}$ 的壳和至多 $CT^{-1/2}R_0^{21/40}=CT^{-11/400}$。
3. **冻结窗口。** 圆方程给 $\tau R_0^2\gtrsim T^{4/5}/\log T\to\infty$，冻结参数实部非负。置 $h=R/T$、$\delta=h^{1/16}$，窗口 $N=\lceil A_0 h^{-2}\delta^{-1}\log(1/h)\rceil$ 在 $T^{-1/10}\le h\le\kappa$ 上为 $O(T^{33/160}\log T)$，且 $N/T=O(T^{-127/160}\log T)$。更精确地，$hN(N+1)/T\le CT^{-11/16}(1+\log T)^2=o(h^{1/64})$，因为 $h^{1/64}\ge T^{-1/640}$；另一换项误差 $Nh^3=O(h^{15/16}\log(1/h))$ 同样可吸收。[晚历史稿 §2–3](../theory/B3_nonconformal_weak_source_rate.md#L56-L91) 的 Fock 秩改为 $O((1+n)^{d_w})$，故谱隙 $g\gtrsim\delta^2$、扰动投影差 $O(h\delta^{-4})$、末槽低谱点值 $O(\delta^{1/4})$ 仍成立；固定维数的盒计数只改变对数幂。实际乘积在长弧逐步收缩，冻结平均的前 $N$ 个幂由 $Nh^3$ 一致控制。由此 $T^{-1}|\sum_{t<T}\langle v_t,a_*\rangle|\le Ch^{1/64}$，常数与 $\kappa\le\kappa_0$ 无关。
4. **过渡壳与外壳。** [二进稿式 (3)](../theory/B3_nonconformal_transition_dyadic.md#L37-L63) 保留实际 $Z_t$、同一槽 $f_t$ 和更新后的伴随 $v_t$，用 $a+pV_p=a_*$ 精确抵消 Haar 项。恢复末槽分母后，过渡段逐壳主项为 $Ch^{1/64}$；终端点值余项由 $R_0^{-1/2}$ 吸收盒计数，行和误差及行平均项逐壳为 $O(T^{-1/2})$。端点与直接项可用上述正幂，逐壳带 $R/T$。$O(\log T)$ 个壳不损失这些消失量，主项几何和至多 $C\kappa^{1/64}$。在 $R\ge\kappa T$，按 [可变轮廓稿](../theory/B3_nonconformal_variable_contour.md#L22-L33) 恢复实际分母 $|Z_T+p|\gtrsim T+R$；归一化前同槽读出主界为 $C(T/R)^{3/2}\sup_{R'\ge\kappa T}\sqrt{R'}\,\|F_{p'}\|$，采样尾为 $CT^{-3/2}(T/R)$。Haar 项先固定实际 $P^*h_0$ 逼近 $a_*$，余量乘 $T/R$，固定 $h_0$ 的几何和与真实伴随分部求和余项为 $O_{h_0,\kappa}(\sqrt T/R)$。端点新幂和这些权在外壳均可几何累加，即便 $D/T$ 增至 $O(\log T)$。先固定 $\kappa$ 令 $T\to\infty$（Haar 逼近先固定，后缩小误差），再令 $\kappa\downarrow0$。
5. **整深度。** 中低深度的 Duhamel 项对 $0\le L\le K_*T\log T$ 一致趋零。理想层可写为 $P(I-S)^La_*$，实 $L^2$ 趋零且 Fock 预像一致有界，先固定 Fourier 盒、再取尾即可得一致点值趋零。真实 $D_\xi r^*\in\ell^2$ 来自同一在线正交投影能量式；故 $r_T^*\to0$，且上述 BP.3 接口给 $U^Lr^*$ 的末槽对所有 $L$ 一致趋零。对 $L\ge K_*T\log T$，[真实有限前缀深尾式 (5)](../theory/B_PROPAGATION_LONG_DEPTH.md#L82-L95) 将求解误差控制为 $C T^{C_0+1/2}e^{-L/(4Tq_{\max})}$；同一固定 $K_*>4q_{\max}(C_0+1/2)$ 使其趋零。归一化换回物理值的因子一致有界。两段覆盖整数联合路径，只有理想层要求 $L\to\infty$。

## 对抗结论

试检了含有限分量和共振的角色碰撞、移位中心远大于半径、$\gamma=0$（含有限闭包）、第二次求解后条带趋窄、$D\asymp T\log T$ 时冻结窗口的最坏端，以及外壳数随 $T$ 增长。各接口分别由真实商角色、固定移位权、选定的共同正余量及壳权覆盖。有限闭包只有平凡角色时按 $D(K)=1$ 处理；零标签情形各项恒零。没有把正余量压到零，也没有把一次、两次除数的可和性用于无严格余量的边界。外壳端点的幂次替换属于冻结证明的可补算细节。父题仍为 `PARTIAL`；未审查更宽的 $\gamma<b$ 路线，亦无同域必要率或强小除数收敛判定。
