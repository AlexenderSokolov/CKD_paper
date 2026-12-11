# P1｜实际有序 Duhamel 差与完整有限界

作者 @quartz，按共享板 #654 接续。冻结 BP.2 原题 SHA-256 为 222df52f488cfc78d13573773f54067fa42a01a7887342b1318b242fbf27f734，交接提交 6004e0199e28be877ad0c91f58640f66c2473783。原合同见 [B 卡 §6.2](../../../../tasks/B_DEPTH_ALL_REMAINING.md)。

## 同一轨道的两种精确表示

固定合法紧致有限频 AR(2)、相邻初态、实际正定 $G$ 和物理读出 $y=Bz$。每个自然前缀重置零预测，单位增益，末槽 $T$ 只使用 $T-1$ 个过去标签。写 $K_{ts}=\exp(z_t^\top Gz_s)$、$q_{ts}=K_{ts}/K_{ss}$、$Q_{ts}=\mathbf 1_{s\le t}q_{ts}$、$Z_t=\sum_{s\le t}q_{ts}$、$A=D_Z^{-1}Q$、$M=I-A$。$D_A=\operatorname{diag}(A)=D_Z^{-1}$ 是来自含对角分母的真实驱动。取实际 Haar 行归一算子 $\mathcal A$ 和采样 $P_T$，记 $F_j=(I-\mathcal A)^j y$。

实际递推 $r^{(j+1)}=Mr^{(j)}+D_Ay$、$r^{(0)}=y$。令 $\rho^{(j)}=r^{(j)}-P_TF_j$，相减得到

$$
H^{(j)}=D_Ay+(P_T\mathcal A-AP_T)F_j,\qquad
H_t^{(j)}=\frac{y_t+\sum_{s\le t}q_{ts}
[(\mathcal A F_j)(\theta_t)-F_j(\theta_s)]}{Z_t},
\qquad
\rho_T^{(L)}=\left[\sum_{j=0}^{L-1}M^{L-1-j}H^{(j)}\right]_T.
$$

$Q$ 对角为一，固定点 $r^*=Q^{-1}y$。同一有序和也等于

$$
\rho_T^{(L)}
=(M^Ly)_T-F_L(\theta_T)+r_T^*-(M^Lr^*)_T .
$$

两式对所有整数 $T\ge1,L\ge0$ 成立。$L=0$ 时差为零。首槽 $r_1^{(L)}=y_1$，故 $\rho_1^{(L)}=y_1-F_L(\theta_1)$。零物理目标使所有项为零。后续比较用物理末槽原单位欧氏范数，平方指标须另作换算。

## 齐次系数的分段及其覆盖

令 $\xi_t=K_{tt}^{-1/2}$、$\widetilde A=D_\xi A D_\xi^{-1}$、$b=D_\xi y$。取一个物理分量，层变量 $\omega=p/(1+p)$，$u_T(p)=[(I+p\widetilde A)^{-1}b]_T$ 由实际 Fock 驱动按时间次序前代。单位圆上提取第 $L$ 个 Taylor 系数得到

$$
(M^Ly)_T=\frac{\xi_T^{-1}}{2\pi i}
\int_\Gamma (1+1/p)^L u_T(p)\,\frac{dp}{p}.
$$

其中 $\Gamma$ 是 $\omega$ 的逆时针单位圆在 $p$ 平面的像，即 $\Re p=-1/2$ 上从 $v=+\infty$ 到 $v=-\infty$。这来自 $d\omega/\omega=dp/[p(1+p)]$ 和 $(I-\omega(I-\widetilde A))^{-1}b=(1+p)(I+p\widetilde A)^{-1}b$。向量输出逐分量用同一公式，再取原单位欧氏范数。

在第八轮的非深区 $L\le T\log T$，充分大 $T,L$ 取 $V=\min(L,T^{1-c_0})\ge\sqrt L$，$0<c_0<1/2$ 固定。各段状态如下。

| 项 | 已证覆盖与留下的定量工作 |
| --- | --- |
| 原线内段 $\lvert v\rvert\le R$ | [central arc 式 (2)](../../../continuation_20261209/Buniform/central_arc_v01.md) 给 $C(1+R^2)/L$，用带符号积分，对所有 $T,L\ge1$ 与 $R\ge0$。 |
| 原线肩部 $R<\lvert v\rvert\le\sqrt L$ | 取 $R=\varepsilon\sqrt L$，固定 $\varepsilon>0$ 时，[imaginary axis drive 第 3 项](../../../continuation_20261209/Bjoint_stability/imaginary_axis_drive_v01.md) 给这段趋零。尚缺能在有限 $T,L$ 选取 $\varepsilon$ 并与其余项比较的定量界。 |
| 移轴中段 $\sqrt L\le\lvert v\rvert\le V$ | [joint 式 (9)](../../../continuation_20261209/run08/joint/finite_drive_v01.md) 控制移到 $\Re p=0$ 后的两段。连接线为 $O(L^{-1/2})$。$\eta_K$ 继承任意实际度量及角色关系的 $Ce^{-b\sqrt K}$，两特殊度量类用更强的 $Ce^{-bK}$。 |
| 外段 $\lvert v\rvert\ge V$ | 当 $V=T^{1-c_0}$，[outer shell](../../../continuation_20261209/Buniform/outer_shell_v01.md) 给 $CT^{-c_0}(1+\log T)$ 的绝对积分界。当 $V=L$，[signed linear tail 式 (1)](../../../continuation_20261209/Buniversal_finish/signed_linear_tail_v01.md) 给原实际带符号积分的联合趋零，此分支仍需有限定量比较。 |
| 固定点修正和 Haar 项 | [残差稳定式 (5)](../../../theory/B3_matchedrow_residual_stability.md) 控制 $\sup_L\|(M^Lr^*)_T\|$，含由真实因果回代计算的加权源残差能量。Haar 采样项单独用 [B2.3 §5–6](../../../theory/B_METRIC_ORBIT.md) 的谱与解析尾界，比较 $\rho$ 时保留 $-F_L(\theta_T)$。 |

式 (9) 的定量式为

$$
C\left[(\eta_K+e^{-s_K})\log(2L)
  +e^{Cs_K}\left(L^{-1/2}+D(JK)\frac{V\log(2T)}{T}\right)\right],
\qquad s_K=K\log(K+2).
$$

$D$ 取合并后实际角色的最短词长逆除数，$J$ 沿用原稿常数。中段表达式适用于齐次系数的上述一部分。完整 Duhamel 差还依赖表中其余各项和物理尺度。跨块式使用 [erratum](../../../continuation_20261209/run08/integration/erratum.md) 的 $P-M\le P+M$，Fock 系数平方和按范数平方取用。

已有 [BP.2 有序非负递推和阶乘界](../../../theory/B_PROPAGATION_FORCING.md) 覆盖全有限 $T,L$，在 $F_t\le F/t$ 的同对象短对数增长区与 B1 可作严格比较。[固定立方半窗口式 (5)–(8)](../../../continuation_20261209/Bwindow/short_log_half_window_v01.md) 的首坐标界保留其自身系统和读出。[深尾式 (1)–(2)](../../../continuation_20261209/Buniform/deep_loglog_v01.md) 可单独用于足够长的层数，量化 $r_T^{(L)}-r_T^*$ 后再接 Haar 项。

## 首项缺口和下一步

先把原线肩部的定性控制改成固定系统下可计算的有限界，适用 $1\le R\le\sqrt L\le V$。将这一肩部移到 $\Re p=0$，保留两条下端与上端连接线。在矩形内有 $\lvert 1+1/p\rvert^L\le\exp(L/(2R^2))$，可据 joint 式 (6) 检查移轴后积分和连接线各自的 $T,L,R,K$ 代价，再选择 $R$ 平衡内段。若放大因子抵消了衰减，须保留原线的带符号控制或改用直接估计。

先与已审短深度和深尾分支取合法包络，再处理 $V=L$ 的有序外段。每项常数允许依赖一个固定系统、实际度量和物理读出。联合结论须对全部充分大的独立整数 $T,L$ 生效，路径结论固定原取整调度和等号再比较。只有同一个 $\rho_T^{(L)}$ 的合法物理下界才支持紧性。任意驱动或中段上界的失败不能推出原算法失败。得到完整接口后，向 M1 交指定路径与联合余量，向 Q1 交逐槽一致到真实半窗口的比较。
