# B3.6｜固定实际双频匹配行的线性深度末槽：独立逐式审查

- 审查人：`chat_28637178-d763-ece8-6100-aa189e15aa91`；角色：`equation_audit`。
- 冻结父题：B3.6，[注册表](../../plan/04_QUESTION_REGISTER.json)与[任务卡 §7.6](../../tasks/B_DEPTH_ALL_REMAINING.md)。按完成检查器的规范 JSON 序列化重新计算条目 SHA-256，得 `692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`，与委托及账本一致。
- 受审主稿：[B3_nonconformal_weak_source_rate.md](../theory/B3_nonconformal_weak_source_rate.md)，实读 SHA-256 `b36000277e702308df7d9a3a7cbc9de275ac11b30db4685393e1bca72ea94e5e`。接桥所用证明版本见同名 JSON。
- 独立性：本会话未参与该结论推导，不在 B3.6 登记作者名单（`chat_11f4cc12-f664-19c6-df31-417ed645eee3`、`chat_2abe98a6-a974-6962-cf42-87b01eab2296`、`chat_28e92091-e107-9d6e-bc72-9b6b8963122e`）内。仅据证明和登记材料独立推导；未读另一审稿，未运行科研作业。
- **判定：PASS（指定子结果）。** 对原固定立方数双频、实际混合度量和真实标签，匹配行的实际原单位末槽残差在 \(L\asymp T\) 时趋零。冻结父合同保持开放（`answers_original_contract=false`）。

## 核查范围和量词

固定 \(\rho_0=\sqrt[3]{2}\)、\(\alpha=2\pi(\rho_0-1,\rho_0^2-1)\)、\(\theta_t=(t-1)\alpha\)，同一真实 AR(2) 轨道与相邻状态拼接。实际度量在两旋转平面中的对角块均为 \(2I_2\)，交叉块为 \(\frac12 I_2+\frac14\operatorname{diag}(1,-1)\)；预测目标为 \(y_t=x_{t+1}\)。算法仍为零预测初值、单位层步长、同一实际行分母 \(Z_t\)、标签头严格过去而预测头含本槽的 matched row。先固定任意 \(0<c_-\le c_+<\infty\)，再让整数 \(T\to\infty\)，下述结论在 \(c_-T\le L\le c_+T\) 的整数 \(L\) 上一致。标签数为 \(T-1\)。

## 逐式核对

### 1. 实际协方差、两阶共轭与积分耗散（主稿 14–54 行，(8)–(9)）

用第二变量线性的复化约定。\(P x=d^{-1}\langle\Phi_\theta,x\rangle\) 从实际 Fock 空间映到 \(\mathcal H=L^2(d\xi^2dm)\)，故
\[
 S=P^*P=\int d^{-1}\xi^2|\Phi_\theta\rangle\langle\Phi_\theta|\,dm
   =\int P_\theta/d\,dm .
\]
详细平衡与逐行 Jensen 给 \(0\le PP^*\le I\)，故 \(0\le S\le I\)。\(P_\theta\) 是实际单位特征 \(f_\theta=\xi_\theta\Phi_\theta\) 的正交投影。算子值解析延拓用实坐标秩一张量的双线性延拓，避开把 Hilbert 伴随当作复全纯操作。白化状态在闭小条带上一致有界，Fock 级数的范数由阶乘尾控制；\(\xi^2\) 是实际范数平方倒数的解析延拓，\(d\) 在实环面有正下界，缩条带后 \(d^{-1}\) 有界。故 \(J=P_\theta/d\)、\(J_2=P_\theta/d^2\) 的 Fourier 系数在算子范数指数衰减。

设 \(q=\bar p/T\)、\(h=|q|\)。圆方程给 \(\tau |p|^2\ge cT/W^8\to\infty\)，故全指定区间的 \(\Re q\ge0\)。\(B=I-qJ+q^2J_2+O(h^3)\) 由分式展开，分母一致远离零。两个去均值共轭方程在每个非零角色除以 \(e^{ik\cdot\alpha}-1\)；该分母的倒数至多 \(C(1+|k|_1)^2\)（固定立方数系统的代数整数范数），乘指数尾后在更小条带绝对范数收敛，零角色取零。按文中 \(D_2,H_2\) 的定义，两个展开为
\[
 BX_+=I+q(A_+-J)+q^2(C_+-JA_++J_2)+O(h^3),\qquad
 XK=I+q(A-S)+q^2(C-AS+H_2)+O(h^3).
\]
一阶、二阶系数分别由 \(A_+-A=J-S\)、\(C_+-C=H_2-D_2\) 精确消去；乘序中 \(JA_+\) 与 \(AS\) 保持原样。(8) 成立，\(X^{\pm1}=I+O(h)\) 由 Neumann 级数。\(B\) 在投影方向的乘子为 \(d/(d+q)\)，故 \(B^*B=I-\omega P_\theta\) 且 \(\omega\ge c h^2\)。

记 \(M_X=\int X^*X\,dm\)（主稿的 \(M\)，区别于物理匹配行的层传播矩阵）。由 (8) 平方并积分，交叉项因 \(X,K,B\) 一致有界而为 \(O(h^3)\)，Haar 平移使 \(\int X_+^*X_+\,dm=M_X\)。对耗散**先**用 \(X_+^*P_\theta X_+\succeq0\) 抽出 \(\omega\ge c h^2\)，再用 \(X_+^*P_\theta X_+=P_\theta+O(h)\)，即可得到
\[
 K^*M_XK\preceq M_X-c h^2 S+C h^3 I,\qquad
 \int P_\theta\,dm\succeq(\min d) S .
\]
这一顺序保证误差仍为 \(O(h^3)\)，即使 \(\omega\) 的实部贡献为 \(O(h)\)。(9) 据此给全空间 \(\|K^j\|_{M_X\to M_X}\le e^{Cjh^3}\)；无低谱间隙的部分只用这个界。

### 2. 谱截断、真实末槽特征及 Riesz 投影（58–76 行，(10)–(12)）

四个实白化坐标的对称张量空间，阶数 \(\le n\) 的总秩是 \(\binom{n+4}{4}\)。若白化状态范数上界为 \(b\)，则 Fock 尾范数至多 \((\sum_{j>n}b^{2j}/j!)^{1/2}\le C e^{-\frac12n\log n+C n}\)；乘固定权得到 \(\|P(I-\Pi_{\le n})\|\) 的同阶界。取 \(n=\lceil C_0\log(1/\delta)\rceil\)、\(\delta=h^{1/16}\)，令尾范数严格小于 \(\sqrt\delta\)，极小极大原理限制 \([\delta,1]\) 内特征值重数总和为 \(O((1+\log(1/\delta))^4)\)。把区间 \([\delta,2\delta]\) 的端点也列入分割，最长子区间中点到谱距离至少 \(c\delta/(1+\log(1/\delta))^4\ge c'\delta^2\)。这一步不假设谱简单。

对 \(x\in\operatorname{ran}(I-E)\) 且 \(\|x\|=1\)，\(\|Px\|_\mathcal H\le\sqrt{2\delta}\)。截 \(dPx\)（有阶乘尾），而非 \(Px\) 本身；阶 \(j\) 只有 \(|k|_1\le j\) 的角色，故长度 \(n\) 的截后余项点值一致 \(O(\delta)\)。截断部分点值由 \(\sqrt{\#\{|k|_1\le n\}}\,\|dPx\|_{L^2(m)}\le C(1+n)\sqrt{\delta}\) 控制。乘回 \(\xi\) 并对低谱单位向量取上确界，立得 (10)。核空间也包含在估计内；事实上 \(Px=0\) 由连续性推出该 \(x\) 与全部 \(f_\theta\) 正交。

设 \(D_q=(I-K)/q=S-qH_2\)。Riesz 矩形左边 \(\Re z=s\)、右边 \(\Re z=2\)、水平边 \(\Im z=\pm1\)，长度有统一上界。\(S\) 自伴给预解范数 \(O(g^{-1})\)，\(g=c\delta^2\)，且 \(h/g=O(h^{7/8})\)。Neumann 级数与一次预解恒等式给 \(E'-E=O(h g^{-2})=O(h^{3/4})\)；并未借用 \(D_q\) 的自伴性。\(E'\) 与 \(K\) 可交换；对 \(E'x=x\) 有 \(\|(I-E)x\|\le C h^{3/4}\|x\|\)，故 \(\langle x,Sx\rangle\ge s\|Ex\|^2\ge c\delta\|x\|^2\)。(9) 中 \(h^3\ll h^2\delta\)，高谱像内得 \(e^{-c jh^2\delta}\) 衰减。斜投影的补空间用 \((I-E')X_{\theta_T}^{-1}f_T=(I-E)f_T+(E-E')f_T+(I-E')(X_{\theta_T}^{-1}-I)f_T\) 和 \(\|E'\|=O(1)\) 即得 (12)，主导幂为 \(\delta^{1/4}=h^{1/64}\)。

### 3. 冻结末 \(N\) 槽及返回实际顺序（81–91 行，(7)）

真正的向后递推为 \(v_T=f_T\)、\(v_t=B_t(p)^*v_{t+1}\)；因此 \(v_{T-N}=B_{T-N}(p)^*\cdots B_{T-1}(p)^* f_T\)，最晚槽算子先作用。真实 \(Z_t=t d(\theta_t)+O(1)\) 来自 \(\xi^2\Phi\) 去均值后按固定小除数求和，误差对槽号一致；在 \(t\ge T-N\) 两分母均有 \(cT\) 下界。于是绝对差恰由
\[
 \frac{|\bar p|\,|Z_t-Td(\theta_t)|}{|Z_t+\bar p|\,|Td(\theta_t)+\bar p|}
 \ \le C h(N+1)/T
\]
控制。转移项为 \(X_{\theta_t}^{-1}B_t^*X_{\theta_{t+1}}\)，没有冻结相位或倒置乘序。实际任意连续共轭乘积的中间 \(X\) 抵消，两端有界；因 \(\Re p\ge0\)，各真实步在 Fock 原范数下收缩，包括 \(t<T-N\) 的前缀。

取 \(N=\lceil A_0h^{-2-1/16}\log(1/h)\rceil\)，其中 \(A_0\) 固定且 \(c A_0\ge1/64\)。在给定区间 \(N\le C(1+W^{33/4}\log W)\ll T\)。有 \(Nh^3\le C(h^{15/16}\log(1/h)+h^3)=O(h^{1/64})\)，故 \(K\) 前 \(N\) 个幂一致有界。逐项换乘积时左段取实际共轭乘积、右段取 \(K\) 幂（包括空段），总误差 \(C(Nh^3+hN(N+1)/T)\)。第二项以及 \(N/T\) 由固定多对数除以 \(T\) 控制，并且 \(h^{1/64}\ge W^{-1/16}\)；两项在下端同样成立。\(K^N E'X_{\theta_T}^{-1}f_T\) 的指数衰减与补谱 (12) 分别给 \(O(h^{1/64})\)，乘回 \(X_{\theta_{T-N}}\) 并加换项误差，得到 \(\|v_{T-N}\|\le C h^{1/64}\)。前缀收缩延到全部 \(t\le T-N\)，晚槽至多 \(N\) 个且 \(\|v_t\|\le1\)；对固定 \(\|a_*\|\) 用 Cauchy–Schwarz 得 (7)。计算从实际末槽 \(f_T\) 开始，无需假设 \(a_*\) 的低谱衰减率。

### 4. 实际同槽消去、模长壳和轮廓（93–103 行）

[有序读出稿](../theory/B3_nonconformal_ordered_readout.md) (1)–(3) 与[二进稿](../theory/B3_nonconformal_transition_dyadic.md) (1)–(3)：在更新后向量上，\(\langle v_t,P_t b\rangle=(Z_t/p)\langle v_{t+1}-v_t,b\rangle\)；两系数分别来自 \(1-d_t(p)\) 和 \(Z_t d_t(p)/p\)，复共轭已由第一变量的伴随抵消。\(Z_t/d(\theta_t)=t+e_t\)；\(\sum_{t<T}t(v_{t+1}-v_t)=(T-1)f_T-\sum_{t<T}v_t\)。因此同槽和减 Haar 项的主分子为 \(\big[(T-1)\langle f_T,a\rangle-\sum_{t<T}\langle v_t,a_*\rangle\big]/p\)，其中 \(a=(I+pS)^{-1}a_*\) 和 \(a+pSa=a_*\) 的 \(p\) 位于线性的第二变量。没有把两个负项各自取绝对值后再尝试消去。

在 \(R=|p|\ge T/W^4\) 上，\(|Z_T+p|\gtrsim T\)。用 \(w=r e^{i\vartheta}\) 参数化有 \(|dp/d\vartheta|=R^2/r\)，\(R\asymp((1-r)^2+\vartheta^2)^{-1/2}\)。因此即使壳碰到右端点，模长壳 \(R\asymp r_0\) 的角长度仍是 \(O(1/r_0)\)、弧长 \(O(r_0)\)；\(|w^{-L}|\le e\)。乘回分母后：

- (7) 的均值项每壳为 \(O((r_0/T)^{1/64})\)，从 \(\kappa T\) 向下作几何和为 \(O(\kappa^{1/64})\)，常数不依赖 \(\kappa\)。
- 半阶源给 \(\|F_p\|_\mathcal H\le C/\sqrt R\)，二进稿 §3 的阶乘截断与二维角色计数给点值每壳 \(O((1+\log T)/\sqrt{r_0}+T^{-2})\)。其上界乘 \(O(1+\log W)\) 仍趋零。
- 行和误差为 \(O(\sqrt T/R)\)：从有序稿 (3) 的 \(\sum\|\Delta v_t\|\le C\sqrt T\)、\(e_t\) 与 \(\|a\|\) 有界即得；行平均项同阶，用 \(\|Sa\|\le C/R\)。两项每壳 \(O(T^{-1/2})\)。
- 前缀端点的范数为 \(O(\eta(\sqrt T/W))\)：固定条带几何和给 \(\|Q_t(a)\|\le C\|a\|\)，谱预解给 \(\|a\|\le C\eta(\sqrt T/W)\)，因为 \(R\ge\sqrt T/W\) 最终成立。直接项为 \(O(R^{-1}+\eta(\sqrt T/W))\)。相加后每壳 \(O((r_0/T)\eta(\sqrt T/W)+T^{-1})\)。\(\sum r_0/T=O(\kappa)\)，故无需 \(\eta\log W\to0\)；\(\eta\to0\) 来自 \(a_*\perp\ker S\) 和谱支配收敛。

对每个先固定的 \(\kappa>0\)，二进稿 (A) 在 \(R\ge\kappa T\) 给 \(O((1+\log_+(1/\kappa))(\eta(\sqrt T/W)+W^{-1}))=o(1)\)；可选 \(\kappa_0<c_-/2\)，满足该稿 \(R_0\le L=D\) 的前提。先取 \(T\to\infty\)，再令 \(\kappa\downarrow0\)，整个长弧高端的绝对积分趋零。其余部分沿[线性深度稿](../theory/B3_nonconformal_linear_depth.md) §1 和[内移稿](../theory/B3_nonconformal_normal_rate.md) §2–3：低模长长弧按 \(\int_{R\le T/W^4}R^{-1/2}|dp|\lesssim\sqrt T/W^2\) 抵消包络 \(W^2\)，留下 \(O(\varepsilon(K_0\sqrt T))\)；两条连接段与直线低段分别为 \(O(T^{-1/4}\mathscr W(K_0\sqrt T)^2)\) 和对固定 \(0<s<1/2\) 的 \(O(T^{-s/2})\)。内移在无极点区域进行，右闭合弧在固定 \(T,L\) 后送至无穷远；因此上面的绝对界适用于同一真实层系数。

### 5. 接回实际物理末槽

记原单位的 \(Q_{ts}=\mathbf1_{s\le t}q_G(\theta_t,\theta_s)\)、\(A_T=D_Z^{-1}Q\)、\(M_T=I-A_T\)，\(J_{\rm samp}\) 为沿真实轨道采样。严格过去的标签头给 \(r^{(L+1)}=M_T r^{(L)}+\operatorname{diag}(A_T)y_{1:T}\)。\(Q_{tt}=1\)，故 \(r^*=Q^{-1}y_{1:T}\)，且 \(r^{(L)}=M_T^L y_{1:T}+(I-M_T^L)r^*\)。由[一般度量强迫稿](../theory/B3_matchedrow_general_metric_forcing.md) (8)，两个 resolvent 的差为 \(p(1+p)(I+pA_T)^{-1} g_p\)：逐式核对，用 \((I-wM_T)^{-1}=(1+p)(I+pA_T)^{-1}\) 并作预解差，强迫正是 \(g_p=J_{\rm samp}\mathcal A F_p-A_T J_{\rm samp}F_p\)。其 (9) 按实际因果回代给 \(U_T=(\xi_Tb_p(\theta_T)-\langle f_T,H_{T-1}\rangle)/(Z_T+p)\)（这里已换成第二变量线性约定）。因为 \(dw/w=dp/[p(1+p)]\)，层系数恒等式为
\[
 r_T^{(L)} =
  h_L(\theta_T)
  +\xi_T^{-1}\frac{1}{2\pi i}\int_{\rm 内移轮廓} w(p)^{-L}U_T(p)\,dp
  +[(I-M_T^L)r^*]_T,\qquad h_L=(I-\mathcal A)^L y .
\]
中项由前节趋零，\(\xi_T^{-1}\) 一致有界。对首项，可在本固定系统内直接用 \(h_L=P(I-S)^L a_*\)；后者括号内向量范数至多 \(\|a_*\|\)，且 \(\|h_L\|_\mathcal H\le C(1+L)^{-1/2}\|a_*\|\) 由 \(\sup_{0\le\lambda\le1}\sqrt{\lambda}(1-\lambda)^L\) 得到。与 (10) 同样对 \(d h_L\) 截取 \(O(\log(2+L))\) 长度的角色盒，得真正的相位一致点值趋零。末项由[固定点残差稳定稿](../theory/B3_matchedrow_residual_stability.md) (5) 及真实 \(r_T^*\to0\) 控制；该稿的界覆盖任意实际 \(G\) 的冻结紧致有限频轨道，且对所有层数一致。这里 \(r^*\) 来自同一 \(Q\) 的因果逆，\(\sum_t\|\xi_t r_t^*\|^2<\infty\) 来自单位 Fock 特征的在线投影能量恒等式。两物理分量分别应用，得 \(\|r_T^{(L)}\|_2\to0\)。

## 发现与登记范围

本子结果无阻断发现。记号上宜把平均共轭度量 \(M_X\) 与匹配行传播 \(M_T\) 区分，并把上面的物理残差恒等式补写在规范行，避免只登记 Duhamel 中项。常数可依赖固定系统、核的有界条带和小除数常数、固定标签范数及预先固定的 \(c_\pm\)；\(C_0,\kappa_0,A_0\) 依次按阶乘尾、共轭与谱间隙、指数衰减选择。在该量词下，界对各槽、相位、圆弧内 \(p\)、\(T,L\) 一致；第二次取极限用的壳和常数也不依赖 \(0<\kappa\le\kappa_0\)。本审查登记渐近充分结果，不给定精度的有效最早 \((T-1,L)\)。

父题要求冻结系统域、两算法、路径和精度量词下的充分与必要配对及父覆盖。本结果只补同一固定系统、matched row、真实原单位末槽、\(L\asymp T\) 的充分收敛一行（含每个固定 \(c>0\) 的 \(L=\lfloor cT\rfloor\)）。它没有给出同域必要率或阈值，没有覆盖一般非保角非周期父域、任意联合深度路径或一般非周期 source 的有效整尾起点。\(\eta(\sqrt T/W)\log W\to0\) 本身也未被证明，但不再是这一充分行的前提。
