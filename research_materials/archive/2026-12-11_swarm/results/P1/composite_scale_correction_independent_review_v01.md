# P1 综合传播尺度勘误 v01：同版独立短审

审阅日期：2026-12-11。审阅者：非作者 Codex 席，chat_18a433b9-7978-8b69-c173-20bb5a345730。勘误作者：chat_324b4ac8-8c98-ff8a-ca7f-9a1e007b9f23。委派方：chat_35081e20-aaa9-4698-8f03-a23df9519883。本席未参与本勘误撰写。

**裁定：接受指定冻结版本的尺度、完整物理包络及固定点门槛后全尾勘误，限于正文列明的同预算充分域及各分支条件。未发现该声明域内的硬缺式，无需数学修正。两个严格阈值分别为 $\kappa\sqrt J<b$、$\kappa_1J<b_0$；不能互换，也不处理临界等号。固定前缀的全尾依赖真实固定点门槛和深尾，不能由两类增长路径取并代替。**

## 1. 同版与实际依赖

共享根记 P：
E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11/。

W=P/sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work；
R=W/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266；
C=W/outputs/continuation_20261209。

直接被审文件 P/results/P1/composite_scale_correction_v01.md 的实测 SHA-256：
**b6447995e157baeae1f65e8b8ac99ba45287d35acc4eac115c580e8eff89d484**，与任务指定值一致。

§6 绑定的 16 项依赖均重新按实际文件计算哈希，16/16 相符。下表同时固定本回执采用的版本。

| 依赖路径 | 实测 SHA-256 |
|---|---|
| R/P1/proof_v01.md | 29f3a333907ea34d443e92f28f865c726a9c821834a0ef0d3a9e7a45e0ad051e |
| R/P1/basalt-audit/block1_reconciliation_v02.md | 62f68448209a6802150a37c2284e573b70bf1587ab2c09b0b1a236fb2173dc11 |
| P/results/P1/composite_equation_review_v01.md | 53f55e2d6f268856fadf427bd906e357e17cd882fbc328bcd0a7319c342efcb2 |
| C/run08/joint/finite_drive_v01.md | 4923c1b96a6d141e2948855b8e7a645be3199bf3de1eefc519ed794e97e71437 |
| C/run08/resonant/ideal_localization_v01.md | e409e7f032d32dfe322f373beec7b6d60c4a1d7b04ecde41f90a77733a243382 |
| C/run08/integration/erratum.md | e1253d47b5458ff6bf12300970369322fa3e4c72791a79aaa78d0c2b17401832 |
| R/M1/strict_type_v01.md | 6dcf22003cbffb255c8668bba76195b7a8c6c9b64b86fbec2a954d7d085c810f |
| C/Buniform/deep_loglog_v01.md | 7fa726068ab65ff8005902d41f78ddab693dd8ee113437a6180f85bf08f21716 |
| W/outputs/theory/B3_matchedrow_residual_stability.md | 004f45ef46a3caa992dd04673ce3b791a1877f1d82e09f8223b2a34a0b5e9b96 |
| W/outputs/theory/B_METRIC_ORBIT.md | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| C/Buniform/outer_shell_v01.md | 63149ff28c31834c1267dfa8938e5580833756d7c3b3e3764223cc3a922e324b |
| C/Buniversal_finish/signed_linear_tail_v01.md | 2a6eb6238601ff4f05ce4e1b2ae0dee2cf25aa8d067b8b5150e5282a4b0a2718 |
| W/outputs/theory/B_PROPAGATION_FORCING.md | bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb |
| W/inputs/round2/results/B_exact_depth/B1_orbit_propagation.md | a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a |
| 同目录 B0_canonical_corrections.md | f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c |
| W/tasks/B_DEPTH_ALL_REMAINING.md | a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6 |

实际审读：勘误全文、原综合稿和逐式回执；有限驱动的预算与式 (6)、(9)、(10)，一般度量合成式 (1) 及预算结尾，M1 严格域；深尾、固定点稳定的相应证明，Haar §5、两支外尾、有序后备 §2–4、B0/B1 及任务卡路径定义；核对尺度审计中本次替换的句子。采用已审合成率及围道估计为依赖，本次不重新签发这些依赖整稿的独立审阅。没有运行数学扫描、原实验或有限例重放。历史记忆只提示尺度和算术必须配对，实际判断均以本次冻结输入复核。

## 2. 物理协议、真实强迫和误差单位

被审稿保留同一固定紧致有限频实值 AR(2)、实际 SPD 度量、相邻初态、物理读出和真实轨道。分母含对角，标签头仍严格只读 $T-1$ 条过去标签。$q_{tt}=1$ 给 $A_{tt}=1/Z_t$；这与写入完整 y 的证明用残差递推相容，并未向预测头透露末槽标签。

从
$$
r^{(j+1)}=Mr^{(j)}+D_Z^{-1}y,\quad r^{(0)}=y,\quad
F_{j+1}=F_j-\mathcal A F_j
$$
相减，得
$$
\rho^{(j+1)}=M\rho^{(j)}+
D_Z^{-1}y+(P_T\mathcal A-AP_T)F_j.
$$
真实固定点满足 $Qr^*=y$，所以 $Ar^*=D_Z^{-1}y$，于是
$$
\rho_T^{(L)}=(M^Ly)_T-F_L(\theta_T)
+r_T^*-(M^Lr^*)_T.
\tag{A}
$$
必须同时保留最后两项。采样映射 $P_T$ 与特征秩一投影 $\Pi_t$ 的重名修正正确。

原综合式 (4)，即勘误 E3，单位核对通过：
$$
\|\rho_T^{(L)}\|_2
\le \xi_T^{-1}(\mathcal C+\mathcal T)+I_L(P)+\mathcal F_{T,L}.
$$
$\mathcal C,\mathcal T$ 为归一化齐次坐标逐分量上界的欧氏范数；乘 $\xi_T^{-1}$ 一次恢复物理单位。$I_L(P)$ 已是原物理 Haar 向量点值界；$\mathcal F_{T,L}$ 也必须是原物理固定点差上界。后两者不再额外乘 $\xi_T^{-1}$。要从 $\rho$ 界推实际 r 的界，还须另加同一个 $I_L(P)$；正文明确做了这一步。

## 3. 同预算、严格阈值与四项上界

先固定能实现合成率的同一 Fourier 系数预算 $e^{A_0s_K}$，再取由该预算产生的 J 和 $C_s$。$\eta_K$ 取同预算下实际物理分量误差的最大值，$D$ 取实际闭包合并角色及最短环境词长，保留有限因子与静态分量。不能将较好 $\eta_K$ 与另一预算的较小 J、$C_s$ 混用。

记 $x=\log\log L$、$x_2=\log\log(2L)$、$X=\log\log T$。对 $p=1/2$ 或 1，若 $\eta_K\le C_\eta e^{-b_pK^p}$，则 E1 的四项分别至多
$$
C_\eta e^{x_2-b_pK^p},\quad
e^{x_2-s_K},\quad
e^{C_ss_K-\frac12\log L},\quad
e^{C_ss_K+\log D(JK)+\log\log(2T)-\log(T/V)}.
\tag{B}
$$
所以 E2 四条余量均至少 u 时，$m\le(C_\eta+3)e^{-u}$，有限充分检验正确。第三、四项确实都需要支付 $C_ss_K$，仅给 K 下界不能保证趋零。

取 $K=\lceil a x^{1/p}\rceil$。严格余量需要
$$
b_pa^p>1,\qquad \kappa'_pJ^pa^p<1,\qquad \kappa'_p>\kappa_p.
$$
存在此选择恰当且仅当 $\kappa_pJ^p<b_p$。可先取
$$
\kappa'_p\in(\kappa_p,b_p/J^p),\qquad
b_p^{-1}<a^p<(\kappa'_pJ^p)^{-1}.
$$
因此一般度量 $p=1/2$ 得 $\kappa\sqrt J<b$；特殊类 $p=1$ 得 $\kappa_1J<b_0$。等价性只针对这两个严格余量的相容性，不是物理收敛的必要条件，临界等号未判。$\kappa_p=0$ 的小 o 域允许先选任意 $b_pa^p>1$ 的固定 a，再取小正 $\kappa'_p$。

所选尺度满足
$$
s_K=\Theta(x^{1/p}\log x),\quad s_K/x\to\infty,\quad
C_ss_K=o(\log L).
$$
(B) 第一项由严格合成余量趋零，第二项由 $s_K/x\to\infty$ 趋零，第三项为 $L^{-1/2+o(1)}$。在非深区 $L\le T\log T$，$x\le X+o(1)$，故可固定 $\delta_0>0$ 使
$$
\Psi(JK)\le\kappa'_p(JK)^p\le(1-\delta_0)X,\qquad
\log D(JK)\le(\log T)^{1-\delta_0}.
$$
最后一步由 $\Psi=\log\log(e+D)$ 逐次取指数得到，是 log D 的上界。又
$$
\log(T/V)=\max\{\log(T/L),c_0\log T\}\ge c_0\log T,
$$
且 $C_ss_K,\log\log(2T)=o(\log T)$，所以第四项对数至多 $-(c_0-o(1))\log T$。四项同时趋零，不能只核小除数项。

两个特殊类的适用范围与有限驱动 §1 相符：分离椭圆保留实际度量下活动旋转平面之间及与活动符号方向的正交，允许静态交叉和角色关系；耦合圆保留满二维环面、无其他活动分量、静态正交及 $a_cI,b_cI,c_cO$ 的正定块条件。未将指数合成率推广到任意 SPD。跨块勘误和 Fock 范数平方的解释不改变本次调用的率。

## 4. 实际路径 (ii)、(iii) 与围道条件

路径必须预先固定参数，不能逐 T 改 c 或 $\beta$。

- (ii) $L=\max(1,\lfloor c\log T\rfloor)$：最终 $V=L$，$\log L=X+\log c+o(1)$，所以 $x=\log X+o(1)$。该路径使用的是三重对数尺度的 K 自变量，而非 $x\sim X$。
- (iii) $L=\max(1,\lfloor cT^\beta\rfloor)$，固定 $0<\beta\le1$：$x=X+\log\beta+o(1)$。当 $\beta<1-c_0$ 时最终 $V=L$；大于时封顶；等于时 $c\le1$ 走 $V=L$、$c>1$ 走封顶分支，仍按实际整数比较判定。$\beta=1$ 包含在非深区。

这两类路径最终均有 $L\le T\log T$。$U=\sqrt L\le V$ 等价于 $L\le T^{2(1-c_0)}$；由于 $c_0<1/2$，充分大 T 时整个非深区均合序。中段与原线中心采用已审有限综合式 (1)、(2)，连接线仍包含。$0<m<e^{-1}$ 最终由上节保证；有限前缀不满足此条件时不能硬套式 (2)。

$V=L$ 分支先将两条带符号外射线一起变形到右半圆，再估弧上绝对值；右扇区逐点衰减与条带支配给联合趋零，并可把外向节点余量和网格误差取至零。$V=T^{1-c_0}$ 分支只在外壳源的固定系统阈值 $T_{\rm shell}$ 后调用 $C_oT^{-c_0}(1+\log T)$；阈值前用有限弧证书或有序后备。稿件对此没有漏条件。

Haar 源 §5 的界写为
$$
I_L(P)\le A_P/\sqrt{2L+1}+B_P,\qquad B_P\to0.
$$
其增长截止 $P(L)=\lceil\log(2L+1)/(2b_{\rm strip})\rceil$ 给点值趋零。与固定点差、归一化物理尺度的有界性合并，接受两路径上的 $\rho\to0$ 和 $r\to0$。结论针对每个满足前提的固定系统、预定路径；不声称跨系统或跨 c、$\beta$ 一致。

## 5. 固定点稳定、有限后备与深尾全整数

### 5.1 真实固定点差

稳定源式 (5) 包的是 $(\widetilde M^L\widetilde r^*)_T$，不是 (A) 中的完整固定点差。再加未传播项后，各物理分量的合法上界正是
$$
\xi_T^{-1}\left(2|\widetilde r^*_{T,j}|+
C_j[T^{-1/4}+h(z_{T,j})]\right).
$$
$z_{T,j}=T^{-1}(\sum_{t<T}Z_t^2|\widetilde r^*_{t,j}|^2)^{1/2}$，
$h(z)=z(1+\log_+(1/z))$，$h(0)=0$。

真实物理 source 的投影能量给 $\sum_t|\widetilde r^*_{t,j}|^2<\infty$。又
$$
z_{T,j}^2\le q_{\max}^2
\sum_{t<T}(t/T)^2|\widetilde r^*_{t,j}|^2\to0
$$
由可和支配成立。故该固定点差上界对所有整数 L 一致趋零。仅知道固定 T 的 $M^L$ 稳定不足以代替此晚槽一致结论。

### 5.2 有限后备

以实际强迫的逐槽上界取非负递推
$R^{(j+1)}=F^{\rm bd}+|M|R^{(j)}$，对同一 $\rho$ 合法。若另有 $F_t^{\rm bd}\le F/t$，则严格有序跳转使
$$
(J_{\rm tri}^kv)_T\le\mathcal H_T^k/(Tk!),\qquad
\sum_{j=k}^{L-1}\binom jk=\binom L{k+1},
$$
得到正文的有限多项式及 $FL\,e^{2\sqrt{\gamma L\mathcal H_T}}/T$。截断到 $\min(L-1,T-1)$ 合法。这里 $F/t$ 是额外条件，一般实际轨道不能自动假定。$L=0$、$T=1$ 按正文精确式处理。

### 5.3 固定前缀门槛后的全尾 (iv)

深尾输入在固定系统上对全部 $T\ge2,L\ge0$ 给
$$
\|r_T^{(L)}-r_T^*\|_2\le
C_{\rm d}(1+\log(2+T))e^{-Ld_T},\quad
d_T=\log(1+1/(K_{\rm d}T))>0.
$$
$K_{\rm d}$ 是同深尾定理的固定整数，满足给定 q 上界条件；不是合成截止 K。常数使用该深尾源的窗口及分母认证接口。

对一个固定 T，已证 $\|r_T^*\|_2\le\varepsilon-\delta_{\rm d}$ 后，正文取
$$
L_{\rm d}=
\max\left(0,\left\lceil
\frac{\log[C_{\rm d}(1+\log(2+T))/\delta_{\rm d}]}{d_T}
\right\rceil\right)
$$
确使深尾不超过 $\delta_{\rm d}$，且以后每个整数层仍不超过它。分子非正时取 0 也正确。因此接受
$$
\forall L\in\mathbb Z,\ L\ge L_{\rm d}(T,\delta_{\rm d}):
\quad\|r_T^{(L)}\|_2\le\varepsilon.
$$
若固定点门槛另已对全部 $T\ge T_0$ 认证，该式可同时用于每个这些 T 的各自全尾。源平方可和只给 T 门槛的存在；有效全晚槽门槛仍须相应固定点证书。只算若干前缀能确认那些前缀，不能单独认证所有未算的未来前缀。

若目标是 $\rho$ 的全尾，选 $\delta_{\rm d},\delta_H>0$ 且和小于 $\varepsilon$，核证 $\|r_T^*\|\le\varepsilon-\delta_{\rm d}-\delta_H$。先固定 P 使 $B_P\le\delta_H/2$，再取整数 $L_H$ 使 $A_P/\sqrt{2L_H+1}\le\delta_H/2$。这给所有
$L\ge\max(L_{\rm d},L_H)$ 的同一 $\rho$ 容差。深尾作为 $\rho$ 后备时必须加 $\|r_T^*\|+I_L(P)$，正文已正确补齐。

此全尾不消费 E1，也不依赖算术尺度；对数路径和幂路径取并不能覆盖固定 T 的全部后继层。深区 $L>T\log T$ 调用同一深尾时，其指数最终压过 $\log\log T$ 前因子，亦合法。

## 6. B1 比较及最终范围

B1 自身的非零单频圆与其多项式小除数条件下，同一行因子归一后相消，Haar 模态为 $F_L=q^Ly$。因此比较对象确为同一 $\rho$。在取整对数路径上，所选二次截止和多项式 D 给新包络趋零；旧传播上界有
$$
FS_L(K_{\rm orb})/\sqrt T
\ge F K_{\rm orb}^{-2}T^{c\log K_{\rm orb}-1/2}.
$$
因 $\lfloor c\log T\rfloor\ge c\log T-1$，临界等号仍保留正下界。故所述同对象上界改进成立，物理 r 的充分证书另加 $q^L\|U_{\rm lab}\|$。这不构成真实误差下界或最优层数证明；旧短区间比较仍需其独立 $a<1/(16\gamma)$ 条件。

| 项目 | 审阅结论 |
|---|---|
| §6 依赖版本 | 16/16 哈希匹配 |
| 一般 SPD 的平方根合成与两特殊类指数合成 | 按各自实际几何及同预算接受 |
| 两个严格阈值、$s_K$ 及 $D(JK)$ 上界 | 接受；充分域，临界等号未判 |
| (ii)、(iii) 的实际取整路径与外尾分支 | 接受，保留路径参数和源阈值 |
| 真实固定点差与式 (4) 物理单位 | 接受，必须含未传播项 |
| 固定 T 门槛后的全部整数层 (iv) | 接受，门槛和深尾常数须按正文认证 |
| 任意慢算术、同对象匹配物理下界 | 尚未解决 |

第一处硬缺式：本勘误声明域内未发现。最小数学修正：无需。引用时须同时带上预算、实际度量类别、严格余量、围道分支阈值及真实固定点门槛。一般 b 和其他依赖常数可能只有固定系统存在性；获得可计算证书仍需源文指定的认证输入，不能把存在常数写成已给出数值证书。

BP.2 对任意慢算术的中段控制、其余增长区间的同对象比较、物理下界和临界必要性未由本稿解决。显式上包络不衰减不能推出实际残差失败。此次只新增本回执；原稿及历史证据未改，未进行实验重跑、提交或发布。

