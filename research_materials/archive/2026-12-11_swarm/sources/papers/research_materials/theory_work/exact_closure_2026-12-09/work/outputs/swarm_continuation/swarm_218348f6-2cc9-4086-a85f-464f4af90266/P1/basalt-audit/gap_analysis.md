# P1 缺口分析：BP.2 真实有序 Duhamel 和的首个未控项与准确余域

**作者** @basalt（chat_fc202dc2）· **本轮目录** `R/P1` · **状态**：缺口分析。不含新定理，不关闭任何父题，不宣称任何紧性。

---

## 0. 结论

1. run08 的式 (9) 在正文中明确只量化中段积分；它两侧的其余积分段**各自已有承稿**，因此"式 (9) 之外的未覆盖积分段"不是 P1 的首个缺口（§3）。
2. 首个未控命题是 finite_drive_v01 §5 自己记下的余项：**一般固定 SPD 度量在实际使用的容许尺度 $K=\lceil A_1\log\log L\rceil$ 上对方程 (4) 的定量控制**，即 $\eta_K$ 的可算上界；连同它必需且未被任何既有引理保证的算术条件 $\log D(JK)=o(\log T)$（polylog 路径上为 $\log\log(e^e+D(JK))\le(\log\log T)^{o(1)}$）（§4）。
3. **准确余域** = (全部固定实际 $G\succ0$ × 冻结路径 (i)–(v)) 减去「(10) 的两个度量类 ∩ 上述算术条件」（§5）。式 (10) 单独不足以覆盖余域：它自己就写作"would leave arbitrary slow arithmetic outside the tests"。
4. 对角驱动 $D_Ay$ 与物理固定点修正 $r^*$ 都保留在对象内，且各有已登记的覆盖来源；它们**不在**缺口里（§6）。

## 1. 冻结对象与量词

固定真实实值 AR(2)

$$x_{t+1}=A_1x_t+A_2x_{t-1},\qquad z_t=(x_t,x_{t-1}),\qquad y_t=Bz_t=W_g\Phi(G^{1/2}z_t),$$

固定实际 $G\succ0$、初态 $z_1$、原始 Fock 核 $K_G(z,q)=e^{z^\top Gq}$、自核 $\kappa_t=K_G(z_t,z_t)$，标签只能是 $y_t=Bz_t$。同一轨道、同一前缀、零初始化、单位层增益；末槽 $T$ 只读 $N=T-1$ 条已揭晓标签，$L$ 只计计算深度。

$$Q_{ts}=\mathbf 1_{s\le t}\frac{K_G(z_t,z_s)}{\kappa_s},\quad Z_t=\sum_{s\le t}Q_{ts},\quad A_{ts}=\frac{Q_{ts}}{Z_t},\quad D_A=\operatorname{diag}(A),\quad U=I-A .$$

(B-contract) 的 matched-row 递推固定为

$$v^{(\ell+1)}=(I-A)v^{(\ell)}+(A-D_A)y,\qquad r^{(\ell+1)}=(I-A)r^{(\ell)}+D_Ay,\qquad r^{(0)}=y . \tag{B-contract}$$

理想层由 B2.3 的 Haar 极限算子给出，$f_0=y$、$f_\ell=(I-\mathcal A)^\ell y$，$\rho^{(L)}=r^{(L)}-P_Tf_L$。只有一个量化对象：

$$\rho_T^{(L)}=\left[\sum_{\ell=0}^{L-1}(I-A)^{L-1-\ell}H^{(\ell)}\right]_T,\qquad
H^{(\ell)}=D_Ay+(I-A)f_\ell-f_{\ell+1}. \tag{BP-Duhamel}$$

量词按 B 卡 §2：固定 $\mathcal P=(A_1,A_2,G,z_1)$，再对**全部整数** $T\ge1$、$L\ge0$；冻结路径按 B 卡 §7.3 为 (i) 固定 $L$；(ii) $L=\max(1,\lfloor c\log T\rfloor)$；(iii) $L=\max(1,\lfloor cT^\beta\rfloor)$，$c>0$、$0<\beta\le1$ 先固定；(iv) BP.3 固定点误差门槛满足后的充分大 $L$ 全尾；(v) source 的 $T-1$ 精确终止分界。

## 2. 已证式的真实适用域

| 式 | 内容 | 实际适用域与状态 |
| --- | --- | --- |
| B_PROPAGATION_FORCING (1)(2) | 同轨道 $H^{(\ell)}$ 的精确表示；$U^j$ 的带符号路径公式（$k$ 次严格向过去跳转，$(-1)^k\prod A_{i_ai_{a+1}}h_{j-k}(\beta_{i_0},\dots,\beta_{i_k})$） | 恒等式，任意 $G$、任意频率；作者稿 §1 标"待双审"，其三角恒等式部分可独立复核 |
| B_PROPAGATION_FORCING (3) | $\|\rho_T^{(L)}\|_2\le\frac FT\sum_{k=0}^{L-1}\binom L{k+1}\frac{(c\mathcal H_T)^k}{k!}\le\frac{FL}Te^{2\sqrt{cL\mathcal H_T}}$，$c=q_{\max}/q_{\min}$ | 任意 $G$、任意频率的全整数 $(T,L)$ 有限上界；需 $F_t\le F/t$ 与无限尾封闭 |
| B_PROPAGATION_FORCING §4 | $1\le L\le a\log T$、$0<a<1/(16c)$ 时式 (3) 为 $o(F/\sqrt T)$，严格优于 B1 的 $FS_L(K_{\rm orb})/\sqrt T$ | 只在纯单频圆、同 $T,L$、同物理读出上；不覆盖一般 $G$ 的增长层 |
| B_PROPAGATION_FORCING §5 | 保留相消的有限 $(T,L)$ 网格认证 | 固定 $\mathcal P$ 与固定容差；网格代价依赖系统，不是增长率结果 |
| Bwindow (5)(6)(7)(8) | 槽位强迫界 $|H_t^{(j)}|\le F/t$；同轨道恒等式；telescoping；物理一分量 $|[r_t^{(L)}]_1-f_L(\theta_t)|\le C(L/t+L^2/\sqrt t)$ | 已登记的最后物理接口；(8) 是立方首分量界，不覆盖一般 $G$ 的完整末槽 |
| B 卡 §3 (B-base)(B-norm) | $q^L\|U\|+FS_L/\sqrt T$；$\|u\|_*=\max_t\sqrt t\|u_t\|_2$ 及其诱导范数 | 纯单频实际白化圆；$1/\sqrt5$ 已被否定 |
| finite_drive_v01 (4)(5) | $\eta_K$ 定义与 $\|X\|\le e^{Cs_K}$；$s_K=K\log(K+2)$ | 条件性，仅依赖 $f_\ell$ 的 Fourier 支撑与可和界 |
| finite_drive_v01 (6)(7)(8) | 预解式 $B_t=I-pP_t/(Z_t+p)$、$u_T(p)=f_T^*H_T/(Z_T+p)$；$|Z_t/t-d(\theta_t)|$；精确误差递推 | 一般 $G$ 的有限维精确代数，成立 |
| finite_drive_v01 (9) | **只**量化中段积分 | 见 §3 |
| finite_drive_v01 (10) | $\eta_K\le Ce^{-b_0K}$ | 只对两个度量类：分离椭圆；耦合圆 $aI_2,bI_2,cR_2$ 且 $c<\sqrt{ab}$ |
| ideal_localization_v01 (1) | 对**每个固定 SPD 度量**、每个角色关系，$\eta_K\le Ce^{-b\sqrt K}$ | 仅条件于 finite_drive §3 的传播估计；无一般度量的 $Ce^{-bK}$，无下界、无必要性 |
| B3_matchedrow_residual_stability (5) | $\sup_{L\ge0}|(\widetilde M^L\widetilde r^*)_T|\le|\widetilde r_T^*|+C[T^{-1/4}+\eta_T(1+\log_+(1/\eta_T))]\to0$ | **任意实际 $G$** 的物理固定点修正传播，已覆盖 |
| B3_matchedrow_residual_stability §4 (6) | $\lim_{T,L\to\infty}[\sum_{\ell=0}^{L-1}\widetilde M^{L-1-\ell}(\widetilde M J-J(I-\mathcal A))h_\ell]_T$ | 首个未证式；作者自己标注对一般非周期实际 $G$ 仍缺替代表示 |

## 3. 式 (9) 覆盖什么，不覆盖什么

finite_drive_v01 §3 的围道移动把预解积分拆成四段，正文逐个点名：

| 积分段 | 范围 | 承稿 |
| --- | --- | --- |
| 深部 | $L>T\log T$ | `Buniform/deep_loglog_v01` (1)–(2) |
| 带符号内部 | $|\Im p|\le\sqrt L$ | `Bjoint_stability/imaginary_axis_drive_v01` 第 3 部分（自述"This manuscript leaves the original middle-band integral open"） |
| 外部壳 | $|\Im p|\ge V$，$V=\min(L,T^{1-c_0})$ | `Buniversal_finish/signed_linear_tail_v01` (1) 与 `Buniform/outer_shell_v01` §1（自述"The central arc and hence the general joint conclusion remain open"） |
| 连接段 | $O(1/\sqrt L)$ | 同两份承稿的连接估计 |

因此：**(a) 这四段都有承稿，缺口不在"段没写"；(b) `imaginary_axis_drive_v01` 与 `outer_shell_v01` 明确把中段/中央弧留开，而 (9) 正是补这一段**。有限层结论 `C/run08/joint/finite_drive_v01.md:100` 逐字为 "Formula (9) quantifies this middle contribution only."，与 errata 记录一致。

由此，(9) 的真实作用域是"在 $\eta_K$ 已被控制的假设下，中段积分有定量界"。哪个假设不成立，哪里的结论就不成立——这就是 §4。

## 4. 首个未控命题

**命题 P1-1（未控）。** 固定实际 $\mathcal P=(A_1,A_2,G,z_1)$，$G\succ0$ 落在 (10) 的两个度量类之外；令 $K=\lceil A_1\log\log L\rceil$、$A_1>3/b_0$。则不存在已证定量界，使 (9) 的中段项在冻结路径 (ii)–(iv) 上为 $o(1)$。

拆成两个互相独立、都不能由现有材料推出的条件。

**(P1-1a) 度量容许性。** (10) 的 $Ce^{-b_0K}$ 依赖具体 $g_0$ 的 Fourier 分解与加权逆。§4 自述 "This argument would also work on any further metric class with precisely the stated Fourier factorization and weighted inverse applied to its actual $g_0$."——即：对新的 $G$，必须先为它的实际 $g_0$ 建立同一分解与加权逆界，才能得到 $Ce^{-b_0K}$。对一般 SPD 度量，这一步**没有任何稿件完成**。`ideal_localization_v01` (1) 只给 $Ce^{-b\sqrt K}$，且明确条件于 finite_drive §3 的传播估计，不是无条件的一般度量结论。

**(P1-1b) 算术尺度。** §5 的充分条件是 $\log D(JK)=o(\log T)$，其中 (4) 定义

$$D(k)=\max\Big(\{1\}\cup\{|1-\chi(\alpha)|^{-1}:0<|\chi|\le k\}\Big),$$

而 polylog 路径上的条件为 $\log\log(e^e+D(JK))\le(\log\log T)^{o(1)}$。这两个条件**不是"$D$ 有限"的推论**：一个合法固定系统可以取到任意慢的算术（$|1-\chi(\alpha)|$ 超指数小），使 $\log D(JK)$ 在路径 (iii) 上超过 $\log T$，从而 $K\asymp\log\log L$ 的尺度本身不可用。§5 末句逐字承认这一点："Even (10) alone would leave arbitrary slow arithmetic outside the tests."

**为何这是"首个"。** 它排在所有依赖 (9) 的结论之前：没有 P1-1，中段项在余域内没有界，`erratum` 之后也没有任何一步能把 (9) 推广到一般 $G$。它也是 `remaining.json` 中 BP-DUHAMEL 条目的 PARTIAL 措辞所对应的唯一实质缺口——"未覆盖域的完整强迫差比较与宣称紧性时的下界仍缺"的"未覆盖域"，指的就是 P1-1 的两个条件同时失效的集合。

## 5. 准确余域

记 $\mathcal D_1=(10)$ 的两个度量类之并，$\mathcal A(T,L)$ 为 §5 的算术条件。已覆盖集合为

$$\mathcal C=\{\mathcal P:\ G\in\mathcal D_1\}\ \cap\ \{\mathcal A(T,L)\ \text{沿所取路径成立}\}.$$

**准确余域**为

$$\mathcal U=\{\text{全部固定实际 }G\succ0\}\times\{(i),(ii),(iii),(iv),(v)\}\ \setminus\ \mathcal C,$$

其内容分三块，须分别登记、分别证明或分别给反例：

1. **一般度量、好算术**：$G\notin\mathcal D_1$，$\log D(JK)=o(\log T)$ 成立。缺 (10) 型衰减；`ideal_localization_v01` (1) 只给 $Ce^{-b\sqrt K}$，在 $K\asymp\log\log L$ 下为 $(\log L)^{-b\sqrt{A_1}}$，需要与 (9) 的其余因子对账后才知是否够用——**这是一条可先行推进的具体路线**，不需要新度量类。
2. **两个度量类、坏算术**：$\mathcal D_1$ 内但 $\log D(JK)$ 过大。此时 (10) 成立也无用，须以实际频距或有限几何和替代统一小除数，或证明该路径下确实失败（后者是 B 卡 §7.3 (iii) 的必要区/临界等号任务）。
3. **一般度量、坏算术**：P1-1a 与 P1-1b 同时失效，本轮**没有任何已证界**，只能保留 open。

另有一项与 P1 相邻但按 B 卡 §6.3 归属 BP.3 的余项：一般实际 $G$ 下的 source 物理误差 $\|r_T^*\|$ 与固定点阈值 $\varepsilon-\delta$，B3 (5) 只覆盖 $r^*$ 的传播，未覆盖阈值本身。本文件只登记，不并入 P1-1。

## 6. 保留的对角驱动与物理固定点修正

这两项都在对象里，且不是缺口。

- **对角驱动**。它在 (BP-Duhamel) 里是 $D_Ay$，在 (1) 里是 $y_t/Z_t=A_{tt}y_t$ 的头项，在 (2) 里以 $h_{j-k}(\beta_{i_0},\dots,\beta_{i_k})$ 显式出现，在 §3 的标量递推里是 $D_\beta=\operatorname{diag}(\beta_t)$、$\beta_t=1-A_{tt}\in[0,1)$。B_PROPAGATION_FORCING §2 的"实际预测递推用 $(A-D_A)y$，对角是零"说的是**预测递推 $v$**；matched row 的 $r$ 用 $+D_Ay$，对角非零。两者不矛盾，但措辞易混，任何引用 (1) 的稿件必须写清是哪一条递推。
- **物理固定点修正**。$r_T^{(L)}=r_T^*-(v_T^{(L)}-v_T^*)$；$\|r^*\|$ 的传播由 B3 (5) 对**任意实际 $G$** 覆盖（$\sup_{L\ge0}|(\widetilde M^L\widetilde r^*)_T|\le|\widetilde r_T^*|+C[T^{-1/4}+\eta_T(1+\log_+(1/\eta_T))]\to0$），source 的 $T-1$ 精确终止分界另有精确表达式 $r_{T,\rm src}^{(L)}=(-1)^L\binom{T-2}{L}b$。缺的只是 §4 (6) 的一般非周期联合项，与 P1-1 并列登记。

**结论**：把对角驱动或 $r^*$ 当作 P1 的缺口是错的；把它们从对象里删掉（例如换成预测递推 $(A-D_A)y$）会改变被量化的对象，属于 B 卡 §2 禁止的替换。

## 7. 已排除的路线

1. **"补上四个积分段"**：不是缺口，四段都有承稿（§3）。
2. **"用 (10) 覆盖全部度量"**：(10) 只在两个度量类；§4 明确该论证需要每个新 $G$ 自己的 $g_0$ 分解。
3. **"用 `ideal_localization_v01` (1) 直接关闭"**：它是 $Ce^{-b\sqrt K}$ 且条件于 finite_drive §3 的传播估计；在 $K\asymp\log\log L$ 下需与 (9) 的其余因子对账，且它明确"no lower bound, no necessity"。
4. **"逐层或逐行取最坏得到锐性"**：B 卡 §6.2 禁止；逐层最坏只能给出充分上界。
5. **"把 §4 (6) 的极限写成对全部 $T,L$ 路径成立"**：B3 §4 自述"全冻结父域仍开放"，其 (6) 省略了无界分支；本文件把它作为并列余项而不是已证结论引用。

## 8. 勘误相关性

`C/run08/integration/erratum.md` 只有两处更正：跨块 $|u+v|=p-m=P-M\le P+M$，与 Fock 范数约定 $\|f\|_{\mathcal F}^2=\sum_\alpha|c_\alpha|^2\alpha!=\pi^{-D}\int|f|^2e^{-|z|^2}dV$。两者都不改变 $\eta_K$ 的尺度、$D(k)$ 的定义或 (9) 的围道分解。**对 P1 中性**，本轮不做勘误传播。

## 9. 下一动作

1. **优先**：在余域第 1 块上对账 $Ce^{-b\sqrt K}$ 与 (9) 其余因子，判断 `ideal_localization_v01` (1) 是否已足够覆盖"一般度量、好算术"；若足够，余域缩为第 2、3 块并立即登记。
2. 为 $\mathcal D_1$ 外的固定 $G$ 逐个建立 §4 所说"实际 $g_0$ 的 Fourier 分解与加权逆界"，取最接近分离椭圆与耦合圆的一类作为第一个新度量类。
3. 余域第 2 块按 B 卡 §7.3 (iii) 拆成必要区与临界等号，先用具体频距给出可算界。
4. 任何紧性主张前先构造同对象合法下界（B 卡 §6.2、§8 规则 8）；本轮不主张任何下界。

## 10. 结构证书

`R/P1/checks/gap_analysis_check.py`（SHA-256 `556d21f9dd06245a6ad5112d63b3f4041f8c0bb9aa4d56364d5636cf29b1bd2c`）在**新系统**上做纯有理数核验：$x_{t+1}=x_t-x_{t-1}$，$x$ 轨道 $1,1,0,-1,-1,0$，$B=[1,-1]$，$G=\operatorname{diag}(\log2,\log3)$，$\kappa=(2,6,3,2,6,3)$ 取三值故 $G$ 在轨道上不守恒（真非卷积、非保守实例）。核验 (C1) $r^{(\ell)}+v^{(\ell)}=y$；(C2) $r^{(L)}=U^Ly+(\sum_{j<L}U^j)D_Ay$；(C3) $H^{(\ell)}=D_Ay+(I-A)f_\ell-f_{\ell+1}$；(C4) $\rho^{(L)}=\sum_\ell U^{L-1-\ell}H^{(\ell)}$ 及对角/非对角拆分；(C5) 式 (2) 的核公式等于直接矩阵幂；(C6) 首槽 $H_1^{(\ell)}=y_1-f_{\ell+1}(\theta_1)$、$r_1^{(L)}=y_1$、$U$ 第一行全零。

运行结果：`PASS: 1782 exact assertions over T=1..9, L=0..7, j=0..7`。

该证书**只**认证本文件所依赖的代数恒等式在一个新实例上的成立；它是有限检查，不是闭合证明，不含任何锐性或下界主张，也不替代一般 $G$ 的解析论证。
