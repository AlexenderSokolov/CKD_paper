# B3.6｜可变轮廓的独立对抗审查

**裁定：固定真实系统的任意联合路径充分性通过。** 同一固定常数 \(K_*\) 同时满足轮廓估计和 BP.3 深尾所需的条件，整数层数在 \(K_*T\log T\) 处没有空档。本结论不验收 B3.6 的同域匹配必要率，也不关闭一般实际 \(G\) 的全联合路径问题。

- 审稿人：`chat_a164ff29-6f9f-8718-de98-af6980c94fee`，`adversarial_audit`。
- [受审稿](../theory/B3_nonconformal_variable_contour.md)：`6b4945e1cb44ebeafec126ffa0e7d8642e7b53f10a9591199cd3c32db1bd9efc`；[晚历史伴随稿](../theory/B3_nonconformal_weak_source_rate.md)：`b36000277e702308df7d9a3a7cbc9de275ac11b30db4685393e1bca72ea94e5e`。均已核对文件字节。
- [冻结 B3.6 条目](../../plan/04_QUESTION_REGISTER.json#L907)按登记规则复算：`692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`。

## 1. 固定对象和轮廓接缝

[固定系统 §2](../theory/B3_fixed_nonconformal_high_frequency_compact.md#L12)指定 \(\rho=\sqrt[3]{2}\)、\(\alpha=2\pi(\rho-1,\rho^2-1)\)、\(x_t=(\cos\theta_{t,1},\cos\theta_{t,2})\)，实际相邻状态为 \(z_t=(x_t,x_{t-1})\)，标签为 \(y_t=x_{t+1}\)。两平面对角块是 \(2I_2\)，交叉块是 \(\tfrac12 I_2+\tfrac14\operatorname{diag}(1,-1)\)。两平面到 \(z_t\) 的变换可逆，交叉块范数为 \(3/4\)，故实际 \(G\) 固定正定。标签是 \(z_t\) 的线性读出，真实 Fock 表示的读出 \(W_g\) 可放在第一阶，具有有限 HS 范数。立方域范数给角色的小除数下界 \(c(1+|k|_1)^{-2}\)。源、理想算子和有限前缀均使用此实际 \(G\)。

记 \(Q_{ts}=\mathbf1_{s\le t}K_G(z_t,z_s)/K_G(z_s,z_s)\)，\(Z_t=\sum_{s\le t}Q_{ts}\)，\(A_{ts}=Q_{ts}/Z_t\)。历史标签到 \(T-1\)，第 \(T\) 槽为预测读出；有限系统含末槽对角 \(Q_{TT}=1\)。[实际强迫式 (8)–(10)](../theory/B3_matchedrow_general_metric_forcing.md#L97)中 \(U_T(p)\) 的末槽分母是实际 \(Z_T+p\)，因果步的秩一系数是 \(p/(Z_t+p)\)。复内积改用第二变量线性时，读出写成 \(\langle f_T,H_{T-1}\rangle\)，与[有序读出](../theory/B3_nonconformal_ordered_readout.md#L5)的伴随次序一致。

固定任意 \(K_*>0\)。在 \(0\le L\le K_*T\log T\) 内，充分大 \(T\) 时 \(T\le D=\max(T,L)\le K_*T\log T\)，且 \(D\ge8V\)，\(V=K_0\sqrt T\)。这同时覆盖 \(L<T\)、\(L=T\) 及 \(L>T\)。[内移稿 §2](../theory/B3_nonconformal_normal_rate.md#L30)的变形只移动同一层系数的积分路径：极点 \(-Z_t\) 不在 \(\Re p\ge-1/2\)，理想预解在该半平面也无极点，变形区域避开 \(p=0\)；对每个有限 \(T,L\)，无穷远闭合弧由 \(O_T(R^{-1} B(p))\) 消失。连接线及长弧有 \(|w^{-L}|\le(1+1/D)^L\le e\)，原低频直段上模为 1。连接线长 \(O(V^2/D)\)，配平方给 \(\|H_{T-1}\|\le C\sqrt T B(p)\)，故连接线积分 \(\le C T^{1/4}D^{-1}\mathscr W(V)^2=o(1)\)；原直段为 \(O(T^{-s/2})\)，\(0<s<1/2\)。

长弧上设 \(R=|p|\)、\(\tau=2/D+1/D^2\)。圆方程 \(2\Re p+1=\tau R^2\) 给 \(\Re p\ge-1/2\)，但不保证整条弧的实部非负。统一取 \(V^2\ge2\max_{t\le T}Z_t\)。即使弧端实部仍为负，\(R^2+2Z_t\Re p\ge R^2-Z_t\ge R^2/2\)，故真实步收缩，且 \(|d_t|^2/\omega_t=R^2/(R^2+2Z_t\Re p)\le2\)。这里 \(d_t=p/(Z_t+p)\)，\(\omega_t=1-|1-d_t|^2\)。对末槽，\(|Z_T+p|^2\ge Z_T^2-Z_T+R^2\gtrsim (T+R)^2\)（充分大 \(T\)），无需用 \(Td_G(\theta_T)\) 替换真实分母。

## 2. 小、中、外壳的统一求和

记 \(W=\mathscr W(T)=\log T/\log\log T\)、\(R_0=T/W^4\)。用 \(w=re^{i\vartheta}\) 参数化，\(R\asymp ((1-r)^2+\vartheta^2)^{-1/2}\) 且 \(|dp/d\vartheta|=R^2/r\)，故半径壳 \([a,2a]\) 的弧长至多 \(Ca\)，常数不随 \(D\) 改变。

- **小模长 \(V\le R\le R_0\)。** [内移稿式 (1)、§3](../theory/B3_nonconformal_normal_rate.md#L9)的真实历史能量界中，\(D\log(1+T/D)\le T\)，故 \(|U_T|\le C T^{-1/2}\varepsilon(V)R^{-1/2}\mathscr W(R)^2\)。逐壳求和得 \(C\varepsilon(V)\sqrt{R_0/T}\mathscr W(R_0)^2\le C\varepsilon(V)\to0\)。这里 \(W^2\) 被 \(\sqrt{R_0/T}=W^{-2}\) 吸收；未假定源有额外对数速率。
- **中壳 \(R_0\le R\le\kappa T\)。** 最危险的组合是 \(D=K_*T\log T\)、\(R=R_0\)，但 \(\tau R_0^2\ge 2T/(K_* W^8\log T)\to\infty\)。故冻结参数 \(q=\bar p/T\) 确实有 \(\Re q\ge0\)，冻结耗散的分子 \(|q|^2+2d_G\Re q\ge h^2\)，\(h=R/T\)。[晚历史稿式 (8)–(12)、§3](../theory/B3_nonconformal_weak_source_rate.md#L32)的尺度只由 \(h\) 与固定系统决定：\(\delta=h^{1/16}\)，窗口 \(N=O(h^{-2}\delta^{-1}\log(1/h)+1)\) 至多为 \(\log T\) 的固定幂。真实 \(Z_t=t d_G(\theta_t)+O(1)\) 使换步误差为 \(O(h(N+1)/T)\)；真实乘积仍收缩，累计误差 \(O(Nh^3+hN(N+1)/T)=O(h^{1/64})\)。因此式 (7) 在该域一致适用。[二进稿式 (3)](../theory/B3_nonconformal_transition_dyadic.md#L49)精确合并同槽与 Haar 项，恢复分母后主项为 \(C h^{1/64}/R\)，乘壳长后几何累加为 \(C\kappa^{1/64}\)，常数与小 \(\kappa\) 无关。末槽点值的每壳界 \(C((1+\log T)/\sqrt R+T^{-2})\)、两项行误差 \(C T^{-1/2}\) 均可乘 \(O(\log W)\) 后趋零；端点及直接项用 \(C(a/T)\eta_{\rm sp}(\sqrt T/W)+C/T\) 求和，\(\eta_{\rm sp}\) 是二进稿的源预解余量，不需要 \(\eta_{\rm sp}(\sqrt T/W)\log W\to0\)。
- **外壳 \(R\ge\kappa T\)。** 仅继承[有序读出式 (2)–(5)](../theory/B3_nonconformal_ordered_readout.md#L29)逐项估计，不能照搬原文总弧长 \(O(T)\) 的结论。实际耗散给 \(\sum\omega_t|\langle v_{t+1},f_t\rangle|^2\le1\)、\(\sum\|v_{t+1}-v_t\|\le C\sqrt T\)，且 \(|1-d_t|^2/\omega_t\le CT^2/R^2\)。全历史采样的平方根界是 \(C\sqrt T(\|F_p\|_{\mathcal H}+T^{-2})\)，故同槽分子有界于 \(C(T/R)^{3/2}\eta_F(\kappa T)+C T^{-3/2}T/R\)，其中 \(\eta_F(u)=\sup_{\Re p\ge-1/2,\,R\ge u}\sqrt R\|F_p\|_{\mathcal H}\to0\)。将 \(pV_p\) 先逼近 \(a_*\)，再用固定 \(P^*h_0\) 逼近 \(a_*\)，Haar 分子保有 \(T/R\) 权；固定多项式读出的耗散界 \(C_{h_0}(T/R)\sqrt T\) 及分部求和误差 \(C_{h_0}\sqrt T\)，除以 \(R\) 后可合为 \(C_{h_0,\kappa}\sqrt T/R\)。行平均分子为 \(O(\sqrt T/R)\)。端点和直接项中，\(\xi^2 F_p\Phi\) 的每个 Fourier 系数同时有 \(CR^{-1/2}\) 与固定指数尾两界；取几何平均后除以实际小除数并求和，得 \(CR^{-1/4}\)，另有 \(a_p=O(R^{-1})\) 可吸收。

外壳乘以长度并除以实际末槽分母，权为 \(O(a/(T+a))\le C\)。把 \(a=\kappa T\,2^j\) 的和延伸到所有 \(j\ge0\)，\((T/a)^{3/2}\)、\(T/a\)、\(a^{-1/4}\) 都是可和权，不会出现 \(D/T\) 或壳数损失。先固定 \(\kappa,h_0\) 取 \(T\to\infty\)，再让固定多项式的逼近误差趋零，外壳为 \(o(1)\)；最后令 \(\kappa\downarrow0\)。结论是对 \(0\le L\le K_*T\log T\) 一致的 Duhamel 末槽 \(o(1)\)。[理想层点值](../theory/B3_matchedrow_general_metric_forcing.md#L70)随 \(L\to\infty\) 衰减；物理残差分解中的 source 修正是 \(r_T^*-( (I-A)^Lr^*)_T\)，由[真实残差稳定式 (1)、(5)](../theory/B3_matchedrow_residual_stability.md#L21)对所有层数一致趋零。归一化还原只乘一致有界的 \(\xi_T^{-1}\)。因此这里的联合极限不需要假设固定或有界 \(L\) 的物理残差也趋零。

## 3. 与实际 BP.3 深尾的接缝

[BP.3 式 (1)、(5)](../theory/B_PROPAGATION_LONG_DEPTH.md#L19)的同一 \(Q,Z_t,A\) 来自真实核及同一协议。在线源更新逐项插入得 \(Qr^*=y\)；零初始化单位增益的 matched-row 迭代给 \(r^{(L)}=r^*+(I-A)^L(y-r^*)\)。深尾估计对象因此是实际求解误差，而非 \((I-A)^L y\) 或理想层误差。

该固定轨道满足 \(\|G^{1/2}z_t\|^2\le 4+2(3/4)=11/2\)。可取 \(M^2=11/2\) 代入 BP.3：\(C_0=e^{2M^2}\)，\(q_{\max}=e^{M^2/4}\)，多项式幂为 \(b=C_0+1/2\)。例如固定取 \(K_*=4q_{\max}(b+1)\)，式 (5) 在所有 \(L\ge K_*T\log T\) 上给求解误差至多 \(2B_*\sqrt{C_w}T^{-1}\)。此前轮廓论证适用于任何预先固定的 \(K_*\)，实部条件也只要求 \(T\) 最终足够大，故可直接代入此选择。若切点非整数，两块分别包括 \(\lfloor K_*T\log T\rfloor\) 以下及 \(\lceil K_*T\log T\rceil\) 以上的整数；切点为整数时两界都适用。任何反复跨越切点的联合路径都受这两块一致界控制。

深尾还需加回真实 \(r_T^*\)。源更新的投影能量恒等式给 \(\sum_t\|r_t^*\|^2/K_G(z_t,z_t)\le\|W_g\|_{\rm HS}^2\)，自核有界，故 \(r_T^*\to0\)。这里的有效接缝指 BP.3 求解误差的显式幂次裕量和两整数域的完整覆盖；它不给原总物理误差的可计算统一 \(T_0(\epsilon)\)。

## 合同范围

通过的命题只涉及上述一套冻结系统、同一下一槽标签与 matched-row 物理残差，量词为任意整数 \(T,L\to\infty\)。没有同系统、同物理目标和同路径/精度量词的必要率可与它匹配。\(T\log T\) 是两条充分界的分界，不能解释为最小层数或物理阈值。一般实际 \(G\) 的全域结论仍开放，尤其不能将立方数的统一条带小除数控制移植给任意固定非周期旋转。受审稿未作这些扩大声明；无阻断该固定系统结论的发现。
