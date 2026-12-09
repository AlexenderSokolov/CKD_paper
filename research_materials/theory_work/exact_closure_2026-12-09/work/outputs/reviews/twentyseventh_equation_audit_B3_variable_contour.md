# B3.6 可变轮廓：逐式独立审查

**判定：PASS，限于受审稿的固定实际系统。** 对该系统，同一真实单位增益、零初始化 matched-row 的物理末槽残差，在任意整数联合路径 \(T,L\to\infty\) 上趋零。稿件的轮廓界与 BP.3 的真实求解误差尾可用同一个固定常数接合。完整冻结合同未闭合。

- 审查身份：`chat_d601e7b5-90c4-f05c-3a4c-630fb66b8516`，`equation_audit`。受审稿署名 `@prism`；本人未参与其推导，独立复算以下公式。
- [受审稿](../theory/B3_nonconformal_variable_contour.md) SHA-256：`6b4945e1cb44ebeafec126ffa0e7d8642e7b53f10a9591199cd3c32db1bd9efc`。
- [冻结 B3.6](../../plan/04_QUESTION_REGISTER.json#L907) 条目 SHA-256：`692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`，按键排序、紧凑分隔、保留 Unicode 的 UTF-8 JSON 复算。合同要求在同一冻结系统域、算法、路径和精度量词下配对充分与必要结果，并完成 B2/B3/BP 父覆盖。

## 1. 同一真实系统与轮廓（受审稿第 3–14 行）

沿用[固定系统稿 §固定系统](../theory/B3_fixed_nonconformal_high_frequency_compact.md#L12)：\(\rho=\sqrt[3]2\)，\(\alpha=2\pi(\rho-1,\rho^2-1)\)，初相位为零；白化前两旋转平面的实际度量对角块均为 \(2I_2\)，交叉块为 \(\tfrac12 I_2+\tfrac14\operatorname{diag}(1,-1)\)，标签为同轨道下一槽 \(x_{t+1}\)。用真实相位特征 \(\Phi_t\) 及单位特征 \(f_t=\xi_t\Phi_t\)，实际解的分母始终是 \(Z_t+p\)。实际相位算子满足 \(0\preceq\mathcal A=PP^*\preceq I\)，\(S=P^*P\)，\(y=Pa_*\)，其中 \(a_*=U^*u\in(\ker S)^\perp\)、\(P=\mathcal A^{1/2}U\)。四维 Fock 截断及二次多项式小除数来自这条固定轨道。两个标签分量逐一估计即可。

由[强迫稿 (8)–(10)](../theory/B3_matchedrow_general_metric_forcing.md#L97)及[内移稿 (2)](../theory/B3_nonconformal_normal_rate.md#L30)，层系数被积式为 \(w^{-L}U_T(p)\,dp\)，因为 \(w=p/(1+p)\) 给 \(dw/w=dp/[p(1+p)]\)。半平面 \(\Re p\ge-1/2\) 内实际有限前缀极点 \(-Z_t\le-1\) 均在外，理想算子预解也解析；变形区域不含 \(p=0\)。对每个固定 \(T,L\)，旧边界的无穷远闭合弧由 \(U_T(p)=O_T(B(p)/|p|)\) 与 \(B(p)=O(R^{-1/2}\mathscr W(R)^2)\) 消失；取该闭合极限无需对 \(T,L\) 一致。于是先变形真实系数，再对各段取绝对值。

令 \(D=\max(T,L)\)、\(r=D/(D+1)\)。任意固定 \(K_*>0\)，充分大 \(T\) 时对 \(0\le L\le K_*T\log T\) 有 \(D\ge T\ge8V\)，\(V=K_0\sqrt T\) 且 \(V^2\ge2\max_{t\le T}Z_t\)。圆上 \(2\Re p+1=\tau R^2\)，\(\tau=r^{-2}-1=2/D+1/D^2\)，右端为 \(p=D\)。保留的直线低段 \(|\Im p|\le V\) 上 \(|w|=1\)；两条水平连接线有 \(|w|\ge r\)，长弧有 \(|w|=r\)，故所需的系数界为 \((1+1/D)^L\le e\)。连接线总长 \(O((1+V^2)/D)\)，且 \(R\asymp V\)。直线低段照用强迫稿 (10) 后的乘积界：乘积幂 \(3/4\) 使 \(|v|\lesssim\sqrt T\) 的积分至多 \(CT^{-1/4}\int_0^{V}(1+v)^{-1/2-s}\,dv=O(T^{-s/2})\)，另在 \(1+v^2\gtrsim T\) 处直接积分同阶，\(0<s<1/2\)。连接线的单步能量因子至多 \(2\)，故 \(\|H_{T-1}\|\le C\sqrt T B(p)\)；恢复分母后，连接线贡献 \(O(T^{1/4}\mathscr W(V)^2/D)=o(1)\)。两段均匀于所述深度范围。

对长弧，\(d_t=p/(Z_t+p)\) 和 \(\omega_t=1-|1-d_t|^2\) 满足
\[
\frac{|d_t|^2}{\omega_t}
=\frac{R^2}{R^2+2Z_t\Re p}
=\frac1{1+\tau Z_t-Z_t/R^2}\le \frac{C}{1+t/D}.
\]
这里 \(Z_t\asymp t\)，且 \(Z_t/R^2\le1/2\)，所以全部真实伴随步收缩，包括长弧靠近连接点、实部可能为负的位置。配平方后累加槽能量给 \(\|H_{T-1}\|\le CB(p)\sqrt{D\log(1+T/D)}\le C\sqrt T B(p)\)。由 \(Z_T+\Re p\ge Z_T-1/2\) 恢复 \(U_T\) 的 \(T^{-1/2}B(p)\) 界。对半阶源，谱积分的被积函数 \(R\lambda/(1+R\lambda)^2\) 一致有界且逐点趋零；结合 [内移稿 (1)](../theory/B3_nonconformal_normal_rate.md#L9) 的阶乘 Fourier 截断得到 \(B(p)\le\varepsilon(V)R^{-1/2}\mathscr W(R)^2\)，\(\varepsilon(V)\to0\)。

以 \(w=re^{i\vartheta}\) 参数化时，\(R=r/|1-re^{i\vartheta}|\asymp(D^{-2}+\vartheta^2)^{-1/2}\)（\(|\vartheta|\le\pi\)），\(|dp/d\vartheta|=R^2/r\)。因此壳 \(s\le R\le 2s\) 的角长 \(\le C/s\)，弧长 \(\le Cs\)，常数不随 \(D\) 变。记 \(W=\log T/\log\log T\)、\(R_0=T/W^4\)；充分大时 \(V<R_0\)。对 \(V\le R\le R_0\) 的壳从上往下求和，用 \(\mathscr W(R)\le\mathscr W(R_0)\le W\) 得 \(C\varepsilon(V)\sqrt{R_0/T}\mathscr W(R_0)^2=o(1)\)。这里没有沿用只适合 \(D=O(T)\) 的全弧长界。

## 2. 过渡壳（第 18–20 行）

取固定 \(0<\kappa\le\kappa_0\)。在 \(R_0\le R\le\kappa T\)，\(\tau R_0^2\ge c_{K_*}T/(W^8\log T)\to\infty\)，故 \(q=\bar p/T\) 的实部非负。此处关键是这个符号；不必保留线性深度证明中的 \(\tau\asymp T^{-1}\)。在深度上端 \(D\asymp T\log T\) 符号仍成立。

复核[两阶平均稿 (7)–(12)](../theory/B3_nonconformal_weak_source_rate.md#L12)：由真实 \(Z_t=t d_G(\theta_t)+O(1)\) 冻结慢时间因子，冻结耗散分子为 \(|q|^2+2d_G\Re q\ge h^2\)，其中 \(h=|q|=R/T\)。固定条带及小除数给两阶共边方程的有界解，故 \(B(\theta)X_{\theta+\alpha}=X_\theta K+O(h^3)\)。平方并平移平均后得 \(K^*MK\preceq M-ch^2S+Ch^3I\)。取 \(\delta=h^{1/16}\)，截断秩为 \(O((1+n)^4)\)、阶乘尾给 \([\delta,2\delta]\) 内的谱隙 \(\gtrsim\delta^2\)；低谱的实际末槽特征范数 \(\lesssim\delta^{1/4}\)，Riesz 投影扰动 \(\lesssim h\delta^{-4}\)，高谱部分按 \(e^{-cnh^2\delta}\) 衰减。取 \(N=\lceil A_0h^{-2}\delta^{-1}\log(1/h)\rceil\)，在 \(h\ge W^{-4}\) 时 \(N\) 至多是 \(\log T\) 的固定幂。真实步与冻结步系数相减的分母各 \(\gtrsim T\)，逐步换项的总误差 \(O(Nh^3+hN(N+1)/T)=O(h^{1/64})\)；连续真实共轭乘积有界来自前节收缩及两端 \(X^{\pm1}\)，不依赖 \(D/T\) 有界。于是晚窗末的伴随范数 \(O(h^{1/64})\)；更早槽沿收缩保持该界，最后 \(N\) 槽仅需 \(N/T=O(h^{1/64})\)。故真实伴随均值除以 \(T\) 后为 \(O(h^{1/64})\)。

在[二进稿 (1)–(3)](../theory/B3_nonconformal_transition_dyadic.md#L24)中，取第二变量线性的内积。由于 \(\langle v_t,P_tb\rangle=Z_t\langle v_{t+1}-v_t,b\rangle/p\)，用真实 \(Z_t/d_G=t+e_t\)、\(|e_t|\le C\) 作离散求和；\(a+pV_p=a_*\) 正好合并同槽项和 Haar 项。将伴随均值代入，再除以真实分母 \(\gtrsim T\)，主项为 \(Ch^{1/64}/R\)，壳积分之和至多 \(C\kappa^{1/64}\)。按[两阶平均稿 §4](../theory/B3_nonconformal_weak_source_rate.md#L93)保留其余显式权重：对以 \(s\) 为下端的壳，末槽值为 \(O((1+\log T)/\sqrt{s}+T^{-2})\)，行和误差及行平均为 \(O(T^{-1/2})\)，前缀端点及直接项为 \(O((s/T)\eta_{\rm tr}(\sqrt T/W)+T^{-1})\)，\(\eta_{\rm tr}(u)=\|(I+uS)^{-1}a_*\|\to0\)。前两类乘 \(O(\log W)\) 仍消失，第三类用 \(\sum s/T=O(\kappa)\)。因此没有假设任何 \(\eta_{\rm tr}\) 的对数衰减率，且主项上极限中的常数独立于 \(\kappa\)。

## 3. 外壳（第 24–31 行）

保留真实分母。由 \(|Z_T+p|^2\ge Z_T^2-Z_T+R^2\) 与 \(Z_T\asymp T\) 得 \(|Z_T+p|\gtrsim T+R\)。在[有序读出稿 (2)–(5)](../theory/B3_nonconformal_ordered_readout.md#L24)中，用同一 \(f_t\)、更新后的 \(v_t\) 和实际前缀差分；\(\sum\omega_t|\langle v_{t+1},f_t\rangle|^2\le1\)，\(\sum\|v_{t+1}-v_t\|\le C\sqrt T\)，且 \(|1-d_t|^2/\omega_t=Z_t^2/(R^2+2Z_t\Re p)\le CT^2/R^2\)。最后一步仅需 \(R^2\ge2Z_t\)，不需要 \(R\le CT\)。

逐项核对未除分母的量：

- **同槽项。** 实际采样 (5) 以 \(K=\lceil C_0\log T\rceil\) 截断 \(d_GF_p\)，Schur 非对角行列和 \(O((1+K)^4)=o(T)\)，相位一致点值尾 \(O(T^{-2})\)。因此平方质量开方至多 \(C\sqrt T(\|F_p\|_{\mathcal H}+T^{-2})\)，再乘实际耗散给的 \(CT/R\)。结果是 \(C(T/R)^{3/2}\eta_{\rm out}(\kappa T)+CT^{-3/2}(T/R)\)，其中 \(\eta_{\rm out}(u)=\sup_{\Re p\ge-1/2,\,|p|\ge u}\sqrt{|p|}\|F_p\|_{\mathcal H}\to0\)。
- **Haar 均值。** \(pV_p-a_*=-(I+pS)^{-1}a_*\) 由无零谱原子及一致预解界趋零。任取固定三角多项式 \(h_0\)，用 (4) 的耗散估计，其实际槽和为 \(O_{h_0}((T/R)\sqrt T)\)；沿固定轨道对去均值的前缀作分部求和，边界及差分误差为 \(O_{h_0}(\sqrt T)\)。除以 \(R\)，再用 \(\|v_t\|\le1\)，即得到第 26–27 行的 \(T/R\) 两个范数误差项及 \(C_{h_0,\kappa}\sqrt T/R\)。三角多项式稠密，\(a_*\in\overline{\mathrm{ran}\,P^*}\)，所以先固定 \(h_0\)，再取 \(T\to\infty\)，最后令逼近误差趋零。
- **行平均、前缀端点和末槽直接项。** \(\sup|a_p|\le C/R\) 且 \(q_t^{[1]}\) 一致有界，行平均乘伴随总变差为 \(O(\sqrt T/R)\)。对端点与直接项，\(\xi^2F_p\Phi\) 每个 Fourier 系数同时有 \(CR^{-1/2}\) 和 \(Ce^{-c|k|_1}\) 的界，几何平均给 \(CR^{-1/4}e^{-c|k|_1/2}\)。乘小除数逆上界 \(C(1+|k|_1)^2\) 仍绝对可和，故去均值前缀统一为 \(O(R^{-1/4})\)，直接项另有可吸收的 \(O(R^{-1})\)。

恢复分母并乘弧长后，每壳还有 \(O(R/(T+R))\le C\)。可将所有正包络沿 \(R\asymp 2^j\kappa T\) 求和至 \(j=\infty\)：\(\sum(T/R)\le C/\kappa\)，\(\sum(T/R)^{3/2}\le C/\kappa^{3/2}\)，\(\sum R^{-1/4}\le C(\kappa T)^{-1/4}\)。故即使 \(D/T\) 沿允许深度发散，固定 \(\kappa\) 的外壳仍一致 \(o(1)\)。先令 \(T\to\infty\)，再令 \(\kappa\downarrow0\)，得到轮廓项在 \(0\le L\le K_*T\log T\) 一致趋零。

## 4. 物理残差与 BP.3 接缝（第 31–33 行）

理想层 \(h_L=P(I-S)^La_*\)；因 \(S\) 为正收缩且 \(a_*\perp\ker S\)，谱支配收敛给 \(\|(I-S)^La_*\|\to0\)，实际 \(P\) 的点值泛函范数一致有界，故采样点值一致趋零。由[残差稳定稿 (1)、(5)](../theory/B3_matchedrow_residual_stability.md#L21)，物理残差是固定点项 \(r_T^*\)、真实 \(M^L y\) 末槽、以及 \(- (M^L r^*)_T\) 三项之和；(5) 控制最后一项对所有 \(L\) 的上确界，真实在线投影的平方可和给 \(r_T^*\to0\)。沿紧轨道乘回的 \(\xi_T^{-1}\) 一致有界。由强迫稿 (8)，真实 \(M^L y\) 与理想层之差正是本次被积式对应的层系数。

[BP.3 (1)、(3)–(5)](../theory/B_PROPAGATION_LONG_DEPTH.md#L64)使用同一真实 \(Q,A,Z_t,y_t\)；其有限前缀界作用于 \(M^L(y-r^*)\)，即距同一 \(r^*\) 的物理求解误差。轨道紧致，取固定有限 \(M_0\ge\sup_t\|G^{1/2}z_t\|\)。核比 \(q_G\) 的上下界为 \(e^{-2M_0^2},e^{M_0^2/4}\)（上界配平方），所以 BP.3 的 \(C_0=q_{\min}^{-1}\) 和 \(q_{\max}\) 为固定常数。该式由真实加权收缩、权重比 \(O(T^{1+2C_0})\) 和 \(\eta_T^{L/2}\le e^{-L/(4Tq_{\max})}\) 得到。任选
\[
K_*=4q_{\max}(C_0+\tfrac12+\gamma),\qquad \gamma>0 .
\]
则 \(L\ge K_*T\log T\) 时求解误差 \(\le 2 B_*\sqrt{C_w}\,T^{-\gamma}\)。加回同一真实 \(r_T^*\to0\) 即得物理深尾；无需调用 BP.3 仅对周期系统给出的有效 source 阈值。轮廓段允许任意固定有限 \(K_*\)，所以同一常数可用于两段。以向下、向上取整分开整数深度，全覆盖；在两段间反复切换的联合路径同样适用。

## 范围判定

未发现影响受审结论的待修问题。固定系统的全联合充分性没有给出同系统、同算法、同物理误差与精度量词下的必要深度、最优率或首达阈值。\(K_*T\log T\) 是选用 BP.3 充分尾包络的接合位置，也不认证一般非周期 source 的有效 \(T_0(\epsilon,\delta)\)。一般实际 \(G\) 的无条件全联合覆盖及 B3.6 的配对与父覆盖仍开放；本审查不把导出特例界所用的多项式小除数扩到不满足它的轨道。
