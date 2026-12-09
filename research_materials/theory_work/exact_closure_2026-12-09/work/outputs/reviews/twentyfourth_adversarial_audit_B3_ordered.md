# 第二十四轮对抗审查：B3.6 真实有序读出

**判定：固定比例主弧子结论 `PASS`；父题 B3.6 `NEEDS_REVISION`，数学覆盖仍为 `PARTIAL`。** 对任意先固定的 \(\kappa>0\)，在线性深度的内移长弧上，真实末槽在 \(R=|p|\ge\kappa T\) 部分的绝对积分趋零。仍未证明主弧估计能与小弧截断 \(T/\mathscr W(T)^4\) 接合，也没有得到原系统的反例。

- 审稿人：`chat_7afddff3-bca9-4b50-5124-7183d75c901b`（`openai/gpt-6.2-sol`），角色 `adversarial_audit`。与送审推导独立，未参与受审稿写作，未读本轮第一审；受审稿未署名，作者全名单未独立核验。
- 冻结原题：[问题注册表](../../plan/04_QUESTION_REGISTER.json#L907-L924) B3.6，SHA-256 `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`。原题要求在冻结系统域、算法、路径和精度量词下配对充分与必要结论；本稿仅处理固定实际系统的一段轮廓。
- 受审版本：[有序读出稿](../theory/B3_nonconformal_ordered_readout.md)，SHA-256 `5a66c5c58e416bad7c4edf152406bf11d44a8f81e98a451d093abec09107c790`。回执绑定其及所核对的源构造、真实递推和轮廓依赖。

## 真实递推、共轭与首末槽

按第二变量线性，\(P_tg=f_t\langle f_t,g\rangle\)，固定系统旧稿第一变量线性的公式在这里写作 \(Pa=d_G^{-1}\langle\Phi_\theta,a\rangle\)，\(P^*F=\int\xi^2 F\Phi\,dm\)。实轨道上的 Gram 条目为实数；复数仅来自层频率及其响应。实际行差是 \(Z_t a_p(\theta_t)-\sum_{s\le t}q_G(\theta_t,\theta_s)F_p(\theta_s)\)。用 \(Z_t=\sum_{s\le t}q_G(\theta_t,\theta_s)\)，减去两项相消的 Haar 中心后，正好是稿中 (1)，其中包含对角槽 \(s=t\)。

由[真实递推 (9)](../theory/B3_matchedrow_general_metric_forcing.md#L111-L117)，\(H_t=B_tH_{t-1}+d_t f_t\xi_t b_p(\theta_t)\)，且 \(H_0=0\)。向后更新是 \(B_t^*=I-\overline{d_t}P_t\)，所以 \(v_{t+1}-v_t=\overline{d_t}P_tv_{t+1}\)。记 \(S_t=a_p(\theta_t)q_t^{[1]}-q_t^p\)，则

$$
\langle v_{t+1}-v_t,S_t\rangle
=d_t\,\langle v_{t+1},f_t\rangle\,\langle f_t,S_t\rangle.
$$

这与向前展开的第 \(t\) 槽完全相同。顺序是 \(\langle v_{t+1},f_t\rangle=\langle f_T,B_{T-1}\cdots B_{t+1}f_t\rangle\)；即使 \(p\) 为非实数且投影互不交换，也无须换序。再用

$$
-\sum_{t<T}\langle v_{t+1}-v_t,q_t^p\rangle
=-\langle v_T,q_{T-1}^p\rangle+\sum_{t<T}\langle v_t,q_t^p-q_{t-1}^p\rangle
$$

得到 (2)：\(q_0^p=0\) 消去首端；同槽项用更新后的 \(v_t\)，与同一个 \(\theta_t\) 上的 \(F_p(\theta_t)\) 和 \(f_t\) 配对；末槽 \(t=T\) 的直接行差仍在真实 resolvent 分子里。\(T=2\) 时右端还原为 \(\langle v_1-v_2,q_1^p\rangle\)，端点符号一致。

## 耗散与相位支撑

正交分解逐步给出 \(\|v_{t+1}\|^2-\|v_t\|^2=\omega_t|\langle v_{t+1},f_t\rangle|^2\)，且 \(\|v_T\|=1\)。长弧上 \(R\ge V\) 和 \(V^2\ge 2\max_{t\le T}Z_t\)，故 \(R^2+2Z_t\Re p=R^2(1+\tau Z_t-Z_t/R^2)\ge R^2/2\)。因此 \(\omega_t>0\)、\(\|v_t\|\le1\)，式 (3) 的总变差为 \(O(\sqrt T)\)。特别地，\(t=1\) 或弧的左端均无需除以零。更新后 \(\langle v_t,f_t\rangle=(1-d_t)\langle v_{t+1},f_t\rangle\)，故 \(|1-d_t|^2/\omega_t\le 2Z_t^2/R^2\)。这正是 (4) 的 \(CT/R\) 换算；它对任何实际槽子集成立，局部耗散保留在同一集合中，但未独立证明其随相位球缩小而衰减。

真实 \(d_GF_p\) 的截断合法：[实际半阶源及 Fock 阶乘尾](../theory/B3_fixed_nonconformal_high_frequency_compact.md#L18-L45) 用的是原标签和原白化特征。\(P^*P\) 为正收缩，\(\Re p\ge-1/2\) 给 Fock resolvent 范数至多 2；\(K=\lceil C_0\log T\rceil\) 后尾项在真实相位上一致为 \(O(T^{-2})\)。设截断为 \(S_K\)，\(\|S_K\|_2\le C\|F_p\|_{\mathcal H}\)。立方数旋转的小除数指数为 2，任一连续 \(N\) 槽段的非对角 Gram 元绝对值至多 \(C(1+K)^2\)，与起点无关；每行至多 \(C(1+K)^2\) 项，得到 (5)。对非连续相位子集，(6) 改用连续段上的光滑截断 \(\psi\ge\mathbf 1_{\mathrm{dist}\le\delta}\)，不把连续段的几何和直接套到子集。Cauchy–Schwarz 给 \(\sum_h(1+|h|_1)^2|\widehat\psi(h)|\le C\|\psi\|_{H^5}\le C\delta^{-5}\)，且 \(\|\widehat{|S_K|^2}\|_{\ell^1_2}\le C(1+K)^2\|\widehat S_K\|_1^2\le C(1+K)^4\|F_p\|_{\mathcal H}^2\)。加权卷积与小除数界给非零频误差，Haar 项仅在 \(2\delta\) 球内；乘回有界的 \(d_G^{\pm1}\) 并用平方余项 \(O(NT^{-4})\) 即得 (6)。球外的 \(1-\psi\) 是球外窗口的上界，积分支撑至多排除内球；不能据此声称得到精确球外体积或一致局部谱速率。

## 固定比例主弧

设深度比保留在固定区间 \(0<c_-\le L/T\le c_+<\infty\)，常数可依该区间和固定物理系统。由 \(|1+p\lambda|\gtrsim 1+R\lambda\) 和实际有限源谱测度，\(\sqrt R\|F_p\|_{\mathcal H}\to0\) 对半平面方向一致：支配函数可取常数，因为 \(R\lambda/(1+R\lambda)^2\le 1/4\)，且对每个谱点趋零。于是 \(T/R\le1/\kappa\)、\(K^4=o(T)\)，由 (4)–(5) 得同槽项 \(o(1)\)，包括由 (5) 总质量控制的每个子集。(6) 的细分不是主弧结论的额外前提。

其余三项也能独立控制：

- 行平均项：固定条带上的 \(\xi^2\Phi\) 有指数 Fourier 尾；中心化后用小除数直接求和，\(\sup_t\|q_t^{[1]}\|<\infty\)。极分解给 \(\|V_p\|\le C/R\)，进而 \(\sup_\theta|a_p(\theta)|\le C/R\)。乘总变差得 \(O(\sqrt T/R)\)。
- 前缀端点：实际 \(\xi^2 F_p\Phi\) 的固定 Fourier 系数范数为 \(O(\|F_p\|_{\mathcal H})\)；Fock 表示及固定窄条带上的 \(d_G^{-1}\) 给统一指数尾。除以小除数后先取有限盒极限，再放大盒，得到 \(\sup_t\|q_t^p\|=o(1)\)（随 \(R\to\infty\)，方向一致）。同一估计通过 (1) 控制末槽直接行差。
- Haar 均值项：\(pV_p\to a_*=U^*u\)，因为 \(\mathcal A\) 无核，且 \(p\lambda/(1+p\lambda)\) 一致有界、在每个 \(\lambda>0\) 上按方向一致趋于 1。对固定三角多项式 \(h\)，中心化前缀 \(Q_t^h\) 一致有界，分部求和给 \(O_h(\sqrt T)\)；同槽项借 (4) 给 \(O_{h,\kappa}(\sqrt T)\)。两者之差控制 \(\sum_{t<T}\langle v_t,P^*h\rangle\)。随后的误差比较只在第二变量提出 \(1/p\)，取绝对值后为 \(T/R\)；先固定逼近 \(a_*\) 的 \(P^*h\) 再令 \(T\to\infty\)，最后任意缩小逼近误差，得到一致 \(o(1)\)。

分母 \(|Z_T+p|\ge Z_T-\tfrac12\gtrsim T\)，圆弧长 \(O(T)\)，且 \(|w|^{-L}\le e\)，故 \(\int_{\Gamma_T\cap\{R\ge\kappa T\}}|w^{-L}U_T(p)|\,|dp|\to0\)，一致于上述固定深度比范围。真实带符号积分随之趋零。切片为空（例如 \(\kappa>c_+\)）时结论平凡。

## 仍阻断父题：过渡弧

前稿覆盖低直段、连接段和 \(R\le T/\mathscr W(T)^4\) 的长弧。固定比例结论可对角选取某个足够慢下降的 \(\kappa(T)\)，却不给该截断与小弧端点接合的速率。精确的剩余控制义务是 \(T/\mathscr W(T)^4<R<\kappa(T)T\) 上的真实积分（若此区间非空）；文中 \(R=o(T)\) 是尺度描述，并非单个 \(T\) 的截断定义。

一个量词压力检验：令 \(a(R)\to0\) 表示半阶源给出的 \(\sqrt R\|F_p\|_{\mathcal H}\) 径向上界。对过渡尺度 \(R_0=T/\mathscr W(T)^2\) 上宽度 \(O(R_0)\) 的径向环带，(4)–(5) 的同槽点值上界带 \((T/R_0)^{3/2}a(R_0)\)；该环带弧长 \(O(R_0)\)（在 \(R=o(D)\) 时 \(|dR/ds|\) 远离零，\(s\) 为弧长），再除末槽分母仍留下 \(O(\mathscr W(T)a(R_0))\)。前稿的截断包络在这一尺度也可能留下 \(\mathscr W(T)\) 乘一个无已知速率的小量。仅知小量趋零，不能断定任一乘积趋零；这项检验没有把抽象慢尾认作实际源谱。Haar 项同样缺少能抵消 \(T/R\) 的一致逼近率；(6) 容许相位局部分割，但未给实际耗散、局部平方质量与 \(\delta^{-5}(1+K)^4\) 误差之间的联动。故过渡弧仍开放，完整线性深度收敛及 B3.6 的上下界覆盖均未闭合。
