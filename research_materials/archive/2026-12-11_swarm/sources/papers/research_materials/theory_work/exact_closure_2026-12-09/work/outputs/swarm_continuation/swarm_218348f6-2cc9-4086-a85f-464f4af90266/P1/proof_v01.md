# BP.2｜完整同轨道差的有限围道包络

作者 @quartz。冻结 BP.2 原题 SHA-256 为 222df52f488cfc78d13573773f54067fa42a01a7887342b1318b242fbf27f734，交接提交 6004e0199e28be877ad0c91f58640f66c2473783。

## 结论与对象

固定真实紧致有限频 AR(2)、相邻初态、实际正定 $G$ 和物理读出 $y=Bz$。零预测重置、单位增益，末槽 $T$ 有 $T-1$ 个过去标签。沿用 [缺口分析](gap_analysis.md) 的 $Q$、含对角的 $Z_t$、$A=D_Z^{-1}Q$、$M=I-A$、原 Haar 层 $F_j=(I-\mathcal A)^j y$。所估计的完整物理末槽差是

$$
\begin{aligned}
\rho_T^{(L)}
&=\left[\sum_{j=0}^{L-1}M^{L-1-j}\left(D_Z^{-1}y+
 (P_T\mathcal A-AP_T)F_j\right)\right]_T\\
&=(M^Ly)_T-F_L(\theta_T)+r_T^*-(M^Lr^*)_T,\qquad r^*=Q^{-1}y.
\end{aligned}
$$

以下给出中段条件量到有限中心界的显式转换，以及 $V=L$ 带符号外尾的有限上界。结合原 [有序非负递推](../../../theory/B_PROPAGATION_FORCING.md) 和 [深尾界](../../../continuation_20261209/Buniform/deep_loglog_v01.md)，所得包络可用于每个有限的整数 $T,L$。第八轮的定性分段结论保留。一般实际度量和任意慢算术的中段尺度问题仍属开放。

## 中心与中段的定量拼接

令 $\xi_t=K_{tt}^{-1/2}$、$\widetilde A=D_\xi A D_\xi^{-1}$、$b=D_\xi y$、$u_T(p)=[(I+p\widetilde A)^{-1}b]_T$。先按标量坐标考虑归一化齐次项，系数围道被积式为 $(1+1/p)^L u_T(p)\,dp/p$，系数因子为 $(2\pi i)^{-1}$。恢复全部物理坐标时乘 $\xi_T^{-1}$ 并取欧氏范数。

对第八轮非深区 $L\le T\log T$，令 $U=\sqrt L$、$V=\min(L,T^{1-c_0})$，在 $1\le R\le U\le V$ 的情形分段。$0<c_0<1/2$ 取 [outer shell](../../../continuation_20261209/Buniform/outer_shell_v01.md) 中的固定值。记 $B_{T,K}(a,b)$ 和 $E_{T,L}(v)$ 为 [肩部稿](shoulder_bound_v01.md) 的积分及连接线界，$B_{T,K}(a,a)=0$。

将 $\{R\le|v|\le V\}$ 整段移到 $\Re p=0$，只留下 $R,V$ 处的连接线。在移轴后的竖线上，分别对 $[R,U]$ 和 $[U,V]$ 应用 joint 式 (6)。较内段系数模至多 $e^{L/(2R^2)}$，较外段至多 $e^{1/2}$。加 [central arc 式 (2)](../../../continuation_20261209/Buniform/central_arc_v01.md) 的原线内段，齐次项中 $|v|\le V$ 的归一化贡献至多

$$
\mathcal C_{T,L}(R,K)=C\left[
 \frac{1+R^2}{L}
 +e^{L/(2R^2)}B_{T,K}(R,U)
 +e^{1/2}B_{T,K}(U,V)
 +E_{T,L}(R)+E_{T,L}(V)\right].
\tag{1}
$$

内部界面 $|v|=U$ 的两条连接线在合并时相消。[joint 式 (9)](../../../continuation_20261209/run08/joint/finite_drive_v01.md) 已有 $[U,V]$ 的定量界，第 92 行则调用旧结论控制 $|v|\le U$ 的联合趋零。式 (1) 新增的是保留 $T,L,R,K$ 的有限中心界。

写式 (9) 括号内的量为

$$
\mathfrak m_{T,L,K}
=(\eta_K+e^{-s_K})\log(2L)
+ e^{Cs_K}\left(L^{-1/2}+D(JK)V\log(2T)/T\right).
$$

若 $0<\mathfrak m_{T,L,K}<e^{-1}$，取 $g=\sqrt{\log(1/\mathfrak m_{T,L,K})}$、$R=\sqrt L/g$。因为 $\mathfrak m_{T,L,K}\ge L^{-1/2}$，有 $1\le R\le U$。两竖段的 $B$ 项之和至多 $g\mathfrak m_{T,L,K}$，而每个连接线因子满足 $E_{T,L}(v)\le (2v)^{-1}e^{g^2/2}$。因此 (1) 给

$$
\mathcal C_{T,L}(R,K)\le C\left[
 L^{-1}+\frac1{\log(1/\mathfrak m_{T,L,K})}
 +\sqrt{\mathfrak m_{T,L,K}\log(1/\mathfrak m_{T,L,K})}\right].
\tag{2}
$$

这对每个使 (9) 趋零的固定系统及规定整数路径提供有限的中心加中段模量。适用性仍取决于原条件量 $\mathfrak m_{T,L,K}$。任意实际度量及角色关系的 $\eta_K\le Ce^{-b\sqrt K}$、两类特殊度量的 $\eta_K\le Ce^{-bK}$ 均按已审条件使用。算术量 $D$ 取合并后实际角色的最短词长逆除数。式 (2) 不扩大 (9) 所能证明的算术域。

## 两支外段和有限证书

当 $V=T^{1-c_0}$，旧 outer shell 已给 $CT^{-c_0}(1+\log T)$ 的绝对积分上界，按其固定系统阈值使用。以下通用有限式可作备用，并量化 $V=L$ 的带符号外段。

对任何 $V\ge1$，令 $p(\varphi)=-1/2+Ve^{i\varphi}$、$-\pi/2\le\varphi\le\pi/2$。沿原直线向下的两条外射线，在右半环上与沿下端到上端的右半圆积分相等。环外无极点，固定 $T,L$ 的远半圆贡献为零。这与 [signed linear tail](../../../continuation_20261209/Buniversal_finish/signed_linear_tail_v01.md) 的变形相同。变形以后才能用绝对值估计。

记 $f_t=\xi_t\Phi_t$、$P_t=f_tf_t^*$。对一个输出的实际 Fock 驱动记 $U^{[t]}$，取 $U_*\ge\max_{t\le T}\|U^{[t]}\|$。用实际累积状态

$$
H_1=U^{[1]},\qquad
H_{t+1}=B_t(p)H_t+U^{[t+1]},\qquad
B_t(p)=I-\frac{p}{Z_t+p}P_t,\qquad
u_T(p)=\frac{f_T^*H_T}{Z_T+p}.
$$

沿半圆有 $|Z_t+p|\ge d_t:=\sqrt{(Z_t-1/2)^2+V^2}$。令

$$
a_t=\max(1,Z_t/d_t),\qquad
b_t'=VZ_t/d_t^2,\qquad
h_1=U_*,\quad j_1=0,\qquad
h_{t+1}=a_t h_t+U_*,\quad j_{t+1}=a_t j_t+b_t' h_t .
$$

这里 $b_t'$ 是导数上界的记号。因为 $P_t$ 为正交投影，$\|B_t\|\le a_t$ 且 $\|\partial_\varphi B_t\|\le b_t'$。由递推有 $\|H_T\|\le h_T$、$\|\partial_\varphi H_T\|\le j_T$，故

$$
\sup_\varphi|u_T(p(\varphi))|\le H_{\rm arc}:=h_T/d_T,\qquad
\sup_\varphi|\partial_\varphi u_T(p(\varphi))|
\le D_{\rm arc}:=j_T/d_T+Vh_T/d_T^2 .
$$

任取角区间的有限分割，第 $i$ 小区间长 $\Delta_i$、中点 $\varphi_i$，取 $U_i\ge|u_T(p(\varphi_i))|$ 的外向上界。每个 $U_i$ 由同一真实前缀的下三角回代计算。由 $|dp/p|\le V/(V-1/2)\,d\varphi$，外段的归一化贡献由下式控制。

$$
\mathcal T_{T,L}(V)=
\frac{V\,e^{L/(V-1/2)}}{2\pi(V-1/2)}
\sum_i \Delta_i\min\{H_{\rm arc},U_i+D_{\rm arc}\Delta_i/2\}.
\tag{3}
$$

对多个输出逐坐标用 (3)。这些量使用真实因果核、分母和物理标签的有限计算，未把外射线的绝对积分代入带符号问题。

若 $V=L$，半圆前因子一致有界。若每个节点的外向余量至多 $\epsilon$，且 $D_{\rm arc}\max_i\Delta_i\le\epsilon$，则 (3) 内的求和与 $\int|u_T(p(\varphi))|\,d\varphi$ 的差介于 $0$ 与 $2\pi\epsilon$。对 $T,L$ 共同趋于无穷，旧右扇区式 (2) 在每个内角给趋零，右条带界给支配。取 $\epsilon$ 由显式网格控制并随 $L$ 趋零，即得可逐对整数评估的外尾包络。旧定性结论由这一包络保留，未给出对任意实际系统一致的速度。

## 回到完整差和原增长区间

用 [B2.3 的 $I_L(P)$](../../../theory/B_METRIC_ORBIT.md) 控制 $\|F_L(\theta_T)\|$。固定点修正可由 $r^*=Q^{-1}y$ 的真实前代和有限幂计算，或用 [残差稳定式 (5)](../../../theory/B3_matchedrow_residual_stability.md) 的真实加权源残差能量界。记相应上界为 $\mathcal F_{T,L}$。合并 (1) 或 (2)、适用的外段界 $\mathcal T$ 和原单位换算，得到

$$
\|\rho_T^{(L)}\|_2\le
\xi_T^{-1}\big(\mathcal C+\mathcal T\big)+I_L(P)+\mathcal F_{T,L}.
\tag{4}
$$

$\mathcal C,\mathcal T$ 可取逐分量上界的欧氏范数。对 $L=0$ 差为零，$T=1$ 直接用真实 $y_1-F_L(\theta_1)$。当切点条件不满足、需小整数认证或 (4) 较大时，可取旧有序非负递推的上界；当深尾界可用时，可把它与 $\|r_T^*\|+I_L(P)$ 相加后取较小的合法包络。这样每个有限 $T,L$ 的上界使用同一轨道、同一物理误差。

相对旧稿，本次量化了中心段与 $V=L$ 的带符号外尾，并把它们同已定量的中段和另一外支接入原 $\rho$。在 [B1](../../../../inputs/round2/results/B_exact_depth/B1_orbit_propagation.md) 的同一非零单频圆、同一实际度量及其多项式小除数条件下，取 $L=\max(1,\lfloor c\log T\rfloor)$。选 $K=\lceil A_0'(\log\log L)^2\rceil$，取固定 $A_0'$ 使 $b\sqrt{A_0'}>3$。于是 $\mathfrak m\to0$，因为 $s_K=o(\log L)$、$D(JK)$ 至多为 $K$ 的固定幂，且 $V=L=O(\log T)$。式 (2)、(3) 可取趋零的证书，固定点与 Haar 上界也趋零。此时 B1 的传播项 $F S_L(K_{\rm orb})/\sqrt T$ 在 $c\log K_{\rm orb}\ge1/2$ 时有固定正下界，含取整等号。因此 (4) 在该域最终严格小于同对象 B1 传播上界。对任一固定小于这个正下界的物理容差，(4) 最终能认证达标。已有短区间比较继续由原有序阶乘界提供，两区间之间尚需同域比较。一般度量的可用合成尺度与极慢算术仍由另一工作单元检查，紧性须另给同一物理差的下界。

## 有限护栏

同一个真实常值系统的 3 例有理证据用于核对肩部变形的端点方向。$L=196$ 时省略连接线改变带符号和的符号。$L=16,400$ 时省略连接线低估带符号和的模。原件见 [检查器](checks/check_shoulder_connectors_v01.py) 和 [运行区间](checks/shoulder_connectors_result_v01.json)，运行 cf2d5e6a-64d5-43e7-958b-4998d9487444。分段解析界来自上述推导。
