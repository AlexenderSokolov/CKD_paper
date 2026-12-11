# P1 综合传播误差的尺度及完整包络勘误 v01

**作者**　本轮勘误撰稿人（chat_324b4ac8-8c98-ff8a-ca7f-9a1e007b9f23）。冻结综合稿作者为 @quartz，尺度审计 v02 作者为 @basalt。适用版本与实测 SHA-256 见 §6。本稿是一份独立勘误，供非作者复核后引用。

**修正结论。** 在联合有限驱动式 (4)、(6)、(9) 的同一预算内，一般实际正定度量的充分尺度是 $K=\lceil A(\log\log L)^2\rceil$，严格常数条件为 $\kappa\sqrt J<b$。分离椭圆、耦合圆两类的充分尺度是 $K=\lceil A_1\log\log L\rceil$，严格条件为 $\kappa_1J<b_0$。两者都须同时支付 $e^{Cs_K}$ 在式 (9) 后两项中的开销。完整包络中的固定点补项应控制 $r_T^*-(M^Lr^*)_T$。固定点门槛后的全尾由深尾界直接给出，其层数可由容差取整。

## 1. 冻结公式与物理协议

固定一个真实紧致有限频实值 AR(2)、相邻初态、实际 $G\succ0$ 和物理读出 $y_t=Bz_t$。每个前缀重置零预测，单位增益，末槽 $T$ 只用 $T-1$ 条过去标签。令 $K_{ts}=\exp(z_t^\top Gz_s)$、$q_{ts}=K_{ts}/K_{ss}$、$Q_{ts}=\mathbf1_{s\le t}q_{ts}$、$Z_t=\sum_{s\le t}q_{ts}$、$A=D_Z^{-1}Q$、$M=I-A$。分母含对角且 $q_{tt}=1$。令 $P_T$ 为同轨道采样，$\mathcal A$ 为同核在实际相位闭包上的 Haar 行归一算子，$F_j=(I-\mathcal A)^jy$。原稿第 9–16 行的两种表示为
$$
\begin{aligned}
 \rho_T^{(L)}
 &=r_T^{(L)}-F_L(\theta_T)
 =\left[\sum_{j=0}^{L-1}M^{L-1-j}H^{(j)}\right]_T,\\
 H^{(j)}&=D_Z^{-1}y+(P_T\mathcal A-AP_T)F_j,\\
 \rho_T^{(L)}&=(M^Ly)_T-F_L(\theta_T)+r_T^*-(M^Lr^*)_T,\qquad r^*=Q^{-1}y .
\end{aligned}
$$
第一式由 $r^{(j+1)}=Mr^{(j)}+D_Z^{-1}y$ 与理想层相减，第二式由 $A r^*=D_Z^{-1}y$ 得到。以下范数均按这个物理差或明确写出的物理残差取欧氏范数。

原稿式 (1) 在 $1\le R\le U=\sqrt L\le V$ 上包住归一化齐次系数的中心和中段，保留原线中心、移轴的两段以及 $R,V$ 处的连接线。式 (2) 在 $0<\mathfrak m<e^{-1}$ 时令 $R=\sqrt{L/\log(1/\mathfrak m)}$，将这部分包在
$$
 C\left[L^{-1}+\frac{1}{\log(1/\mathfrak m)}+\sqrt{\mathfrak m\log(1/\mathfrak m)}\right]
$$
内。式 (3) 把原线外射线的有向和移到右半圆后作有限包围。式 (4) 将齐次贡献换回物理单位，再加 Haar 项与实际固定点差。后文直接调用这四式，中心及半圆的逐式证明见绑定的独立回执。

## 2. 同一中段量的充分尺度

实际角色须在同一相位闭包 $H$ 上合并。对非平凡角色用最短环境词长，令
$$
 D(k)=\max\big(\{1\}\cup\{|1-\chi(\alpha)|^{-1}:0<|\chi|\le k\}\big),
 \qquad \Psi(k)=\log\log(e+D(k)).
$$
先固定联合有限驱动式 (4) 的 Fourier 合成预算 $e^{A_0s_K}$，$K\ge2$、$s_K=K\log(K+2)$。$\eta_K$ 是该预算内对真实平均 Fock 驱动的合成误差，向量输出取各物理分量最小误差的最大值。用同一 $A_0$ 生成式 (6)、(9) 的固定整数 $J$ 和正数 $C_s$，其中 $C_s$ 是原稿第 44 行 $e^{Cs_K}$ 的指数常数。下式的 $\eta_K,C_s,J$ 必须一起取用。置
$$
 \begin{aligned}
 V&=\min(L,T^{1-c_0}),\qquad m=\mathfrak m_{T,L,K}\\
   &=\eta_K\log(2L)+e^{-s_K}\log(2L)
      +e^{C_s s_K}L^{-1/2}
      +e^{C_s s_K}D(JK)\frac{V\log(2T)}{T}.
 \end{aligned} \tag{E1}
$$

### 合成截止与指数预算

在各自度量类允许的固定预算内，设 $\eta_K\le C_\eta e^{-b_pK^p}$，$b_{1/2}=b$、$b_1=b_0$。令 $x=\log\log L$、$x_2=\log\log(2L)$、$X=\log\log T$。对充分大的 $L$，若四条余量
$$
\begin{aligned}
 b_pK^p-x_2,\quad s_K-x_2,\quad
 \tfrac12\log L-C_s s_K,\quad
 \log(T/V)-\log D(JK)-\log\log(2T)-C_s s_K
\end{aligned} \tag{E2}
$$
都至少为 $u>0$，则 (E1) 至多为 $(C_\eta+3)e^{-u}$。前两条给合成截止的下侧需求，后两条共同限制 $C_s s_K$ 的上侧预算。第三条限制只带 $L^{-1/2}$ 的项，第四条还必须扣除同一个 $D(JK)$ 和 $\log(2T)$ 的开销。它们是对显式包络的有限充分检验。特别地，仅给 $K$ 下界和一个算术上界，仍缺对 $C_s s_K$ 的控制。

实际截点满足精确恒等式
$$
 \log(T/V)=\max\{\log(T/L),\,c_0\log T\}.
$$
取 $c_0\in(0,1/2)$ 为绑定外壳稿的固定指数。该源 §3 取 $c_0=1/[32(a_{\rm win}+1)]$，其中 $a_{\rm win}\ge1$ 是其反向窗口引理所用的指数。在整数 $1\le L\le\lfloor T^{1-c_0}\rfloor$ 取 $V=L$，超过这一阈值取 $V=T^{1-c_0}$。若两值恰相等，可用任一适用的外尾界。$U\le V$ 等价于 $L\le T^{2(1-c_0)}$。因而在原稿非深区 $L\le T\log T$，当 $\log T\le T^{1-2c_0}$ 时切点必合序。外壳定量界 $C_oT^{-c_0}(1+\log T)$ 另有该源固定系统的阈值 $T_{\rm shell}$，具备该源要求的认证参数化时可依其有限不等式核验。在 $T<T_{\rm shell}$ 的有限整数上，切点合序时可用原稿式 (3) 作外尾上界，也可走 §4 的整差后备界。

### 两类尺度与严格窗口

写 $\kappa_p=\limsup_{k\to\infty}\Psi(k)/k^p$。实际度量类别、合成率和算术条件如下。

| 适用度量 | 合成率与整数尺度 | 充分条件 |
| --- | --- | --- |
| 任意固定实际正定度量，含实际角色关系、有限因子和静态分量 | 一般度量合成式 (1) 给 $p=1/2$、$\eta_K\le C_\eta e^{-b\sqrt K}$。取 $K=\lceil A x^2\rceil$。 | $\Psi(k)=o(\sqrt k)$ 时任取固定 $b\sqrt A>1$。严格常数域取 $\kappa=\kappa_{1/2}$，要求 $\kappa\sqrt J<b$。 |
| 联合有限驱动 §1 的分离椭圆、耦合圆两类，保留各自正交、静态和闭包条件 | 该稿式 (10) 给 $p=1$、$\eta_K\le C_\eta e^{-b_0K}$。取 $K=\lceil A_1x\rceil$。 | $\Psi(k)=o(k)$ 时任取固定 $b_0 A_1>1$。严格常数域要求 $\kappa_1 J<b_0$。 |

分离椭圆类要求活动旋转平面按实际度量两两正交，且与活动符号方向正交，允许静态分量交叉项和精确角色关系。耦合圆类取全二维环面闭包、无其他活动分量、静态分量与两平面正交。在单位圆坐标中，实际度量块为 $a_c I_2,b_c I_2,c_c O$，其中 $a_c,b_c>0$、$0\le c_c<\sqrt{a_cb_c}$，$O$ 正交。两类的指数合成输入均以联合有限驱动 §1、§4 为准。

为统一推导，记尺度系数为 $a$，取 $K=\lceil a x^{1/p}\rceil$，在讨论极限时 $L$ 充分大使 $K\ge2$。严格条件 $\kappa_p J^p<b_p$ 等价于存在 $\kappa'_p>\kappa_p$ 及固定 $a>0$ 满足
$$
 b_p a^p>1,\qquad \kappa'_p J^p a^p<1.
$$
取 $\kappa'_p\in(\kappa_p,b_p/J^p)$，再取 $b_p^{-1}<a^p<(\kappa'_pJ^p)^{-1}$ 即可。反过来这两个严格余量给 $\kappa_p J^p<b_p$。小 $o$ 情形 $\kappa_p=0$，对任何已取 $b_p a^p>1$ 的固定 $a$，可取足够小的 $\kappa'_p>0$。该代数窗口只刻画这两个严格余量的相容性。一般度量的 $b$ 沿用原输入的存在性常数。

逐项代回同一个 (E1)。$x_2=x+o(1)$，$b_pK^p\ge b_p a^p x$，故第一项趋零。$s_K=\Theta(x^{1/p}\log x)$，于是 $s_K/x\to\infty$ 使第二项趋零，而 $C_s s_K=o(\log L)$ 使第三项为 $L^{-1/2+o(1)}\to0$。在 $L\le T\log T$ 内，$x\le X+o(1)$，取整给 $(JK)^p=J^pa^p x(1+o(1))$。因此可固定 $\delta_0\in(0,1)$，使充分大的 $T,L$ 满足
$$
 \Psi(JK)\le \kappa'_p(JK)^p\le(1-\delta_0)X,\qquad
 \log D(JK)\le(\log T)^{1-\delta_0}.
$$
又 $C_s s_K=o(\log T)$、$\log\log(2T)=o(\log T)$，且 $\log(T/V)\ge c_0\log T$。第四项的对数至多为 $-(c_0-o(1))\log T$。综上，$m\to0$，充分大的整数对可用原稿式 (2)。一般度量与两类特殊度量的指数均来自 §6 所绑合成输入。此处未改动它们使用的预算，也未另取 $D$ 或 $J$。

## 3. 原取整路径上的传播结论

**(ii) 对数路径。** 固定 $c>0$，取 $L=\max(1,\lfloor c\log T\rfloor)$。最终 $L\le\lfloor T^{1-c_0}\rfloor$，$V=L$，且 $\log L=X+\log c+o(1)$，所以 $x=\log X+o(1)$。§2 的各项估计给 $m\to0$。此路径还可直接用更小的算术自变量 $JK\asymp(\log X)^{1/p}$ 核验 (E2)。式 (2) 给中心与中段趋零，式 (3) 的 $V=L$ 证书用带符号外尾式 (2) 和右条带支配给联合趋零。

**(iii) 幂路径。** 先固定 $c>0$、$0<\beta\le1$，取 $L=\max(1,\lfloor cT^\beta\rfloor)$。最终处于非深区，且 $x=X+\log\beta+o(1)$。当 $\beta<1-c_0$，最终 $V=L$。当 $\beta>1-c_0$，最终 $V=T^{1-c_0}$。当 $\beta=1-c_0$，$c\le1$ 时最终 $V=L$，$c>1$ 时最终 $V=T^{1-c_0}$，精确切点仍按上节的整数不等式判断。§2 给同一个 $m\to0$。中心和中段仍用原稿式 (2)，外尾分别用 $V=L$ 的原稿式 (3) 或阈值后的外壳界。

在 (ii)、(iii) 的上述充分条件下，$\xi_T^{-1}$ 由固定紧轨道一致控制。Haar 点值界 §5 可取随 $L$ 增长的 Fourier 截止使 $I_L(P(L))\to0$。固定点差由 §4 给对深度一致的趋零上界。因此原稿式 (4) 给 $\|\rho_T^{(L)}\|_2\to0$，再加同一 $I_L(P(L))$ 给 $\|r_T^{(L)}\|_2\to0$。此物理推论依赖原稿式 (2)–(4)、绑定外尾两支、Haar 点值和固定点稳定式 (5)。量词为每个满足前提的固定系统和每条预先固定的取整路径。

## 4. 完整包络、定量后备与全尾 (iv)

记 $\xi_t=K_{tt}^{-1/2}$、$\widetilde r_t^*=\xi_t r_t^*$。完整差的中心、外尾可先逐物理分量在归一化坐标中取界，再分别取欧氏范数 $\mathcal C,\mathcal T$。原稿式 (4) 取
$$
 \|\rho_T^{(L)}\|_2
 \le \xi_T^{-1}(\mathcal C+\mathcal T)+I_L(P)+\mathcal F_{T,L},
 \qquad \mathcal F_{T,L}\ge\|r_T^*-(M^Lr^*)_T\|_2 . \tag{E3}
$$
对给定前缀，$\mathcal F_{T,L}$ 可由 $Qr^*=y$ 的真实前代和 $M^Lr^*$ 的有限计算外包。若用固定点稳定式 (5)，定义
$$
 z_{T,j}=\frac1T\left(\sum_{t<T} Z_t^2|\widetilde r_{t,j}^*|^2\right)^{1/2},
 \qquad h(z)=z(1+\log_+(1/z)),\quad h(0)=0 .
$$
对分量 $j$ 可取 $\xi_T^{-1}\left(2|\widetilde r_{T,j}^*|+C_j[T^{-1/4}+h(z_{T,j})]\right)$，再取这些分量界的欧氏范数。式 (5) 给传播项的界，另加 $|\widetilde r_{T,j}^*|$ 包住未传播项。真实源残差的投影能量给 $\widetilde r_{\cdot,j}^*\in\ell^2$，故 $|\widetilde r_{T,j}^*|\to0$。由 $Z_t\le q_{\max}t$ 和可和平方序列上的支配收敛得 $z_{T,j}\to0$。据此 $\mathcal F_{T,L}\to0$ 对全部整数 $L\ge0$ 一致。

**有限后备。** 取各槽真实强迫的外向上界 $F_t^{\rm bd}\ge\max_{0\le j<L}\|H_t^{(j)}\|_2$，或用有序强迫 §3 已给的统一槽界。对 $L\ge1$ 作 $R^{(0)}=0$、$R^{(j+1)}=F^{\rm bd}+|M|R^{(j)}$，则 $\|\rho_T^{(L)}\|_2\le R_T^{(L)}$。若 $F_t^{\rm bd}\le F/t$，有序强迫式 (3) 还给
$$
 \|\rho_T^{(L)}\|_2
 \le \frac{F}{T}\sum_{k=0}^{\min(L-1,T-1)}
       \binom{L}{k+1}\frac{(\gamma\mathcal H_T)^k}{k!}
 \le \frac{FL}{T}\,e^{2\sqrt{\gamma L\mathcal H_T}},
 \qquad \gamma=q_{\max}/q_{\min},\quad\mathcal H_T=\sum_{s<T}1/s .
$$
$L=0$ 时 $\rho_T^{(0)}=0$。$T=1$ 时 $\rho_1^{(L)}=y_1-F_L(\theta_1)$。切点不合序、式 (2) 的小量条件未满足或估价较大时，可直接用该有限后备。数值认证使用真实前缀及各调用常数的外向上界。

**固定点门槛后的全尾 (iv)。** 深尾式 (1) 对固定系统的全部 $T\ge2,L\ge0$ 给
$$
 E_{\rm d}(T,L)=C_{\rm d}(1+\log(2+T))e^{-L d_T}
 \ \ge\ \|r_T^{(L)}-r_T^*\|_2,\qquad
 d_T=\log(1+1/(K_{\rm d}T)),\quad K_{\rm d}\in\mathbb N,\ K_{\rm d}\ge\max(4,8q_{\max}).
$$
这里 $K_{\rm d}$ 是深尾的圈半径参数。给定 $\varepsilon>0$、$0<\delta_{\rm d}<\varepsilon$，对已验证 $\|r_T^*\|_2\le\varepsilon-\delta_{\rm d}$ 的前缀，取
$$
 L_{\rm d}(T,\delta_{\rm d})=
 \max\left(0,\left\lceil
     \frac{\log\!\big(C_{\rm d}(1+\log(2+T))/\delta_{\rm d}\big)}{d_T}
   \right\rceil\right).
$$
则每个整数 $L\ge L_{\rm d}$ 都有 $\|r_T^{(L)}\|_2\le\varepsilon$。若固定点门槛已对所有 $T\ge T_0$ 核证，该结论同时适用于所有这些前缀及各自全尾。真实源残差的平方可和给门槛的存在性。有效 $T_0$ 需用相应固定点证书或前缀计算核实，$C_{\rm d}$ 的认证依深尾 §4。

对同一个 $\rho$，深尾后备为 $E_{\rm d}(T,L)+\|r_T^*\|_2+I_L(P)$，可与 (E3) 和有序后备取最小值。若目标是 $\|\rho_T^{(L)}\|_2\le\varepsilon$ 的全尾，留正的 Haar 余量 $\delta_H$，并核证 $\|r_T^*\|_2\le\varepsilon-\delta_{\rm d}-\delta_H$。Haar 点值界给固定 $P$ 的上界 $A_P/\sqrt{2L+1}+B_P$，其中 $B_P$ 是该源 §5 的显式 Fourier 尾，随 $P$ 趋零。取 $B_P\le\delta_H/2$，再取整数 $L_H\ge0$ 使 $A_P/\sqrt{2L_H+1}\le\delta_H/2$。每个 $L\ge\max(L_{\rm d},L_H)$ 均达标。此全尾论证直接调用深尾和同一固定点、Haar 项，不依赖 (E1) 的尺度检验。

## 5. B1 比较范围及替换句

**保留原稿第 115 行的比较。** 固定 B1 自身的非零物理谐波、实际白化的单频圆和其多项式小除数条件。同一核的同行因子在行归一后相消，$F_L(\theta_T)=q^Ly_T$，$q=1-I_1/I_0$。因此这里的 $\rho_T^{(L)}$ 正是 (B1.3) 第一项所估向量。按原稿取 $K=\lceil A_0' x^2\rceil$、$b\sqrt{A_0'}>3$，$D(JK)$ 的多项式界使 (E1) 衰减。结合 §3、§4，新传播包络在路径 (ii) 趋零。对 $c\log K_{\rm orb}\ge1/2$，因 $F>0$ 且 $K_{\rm orb}>3$，有
$$
 \frac{F S_L(K_{\rm orb})}{\sqrt T}
 \ge \frac{F}{K_{\rm orb}^2}T^{c\log K_{\rm orb}-1/2}
$$
于充分大 $T$ 成立。故包括取整等号在内，新包络最终严格小于同一传播上界，且对任何固定 $0<\varepsilon<F/K_{\rm orb}^2$ 最终认证该传播容差。物理残差的充分证书需再加同一 $q^L\|U_{\rm lab}\|$，它在此路径趋零。旧短区间比较仍用有序强迫 §4，即同一系统上 $1\le L\le a\log T$、$0<a<1/(16\gamma)$ 时的阶乘上界。比较的范围限于这两段与同对象的上界。

以下句子可就近替换冻结稿的原句。

- **第 56 行。** “在同一合成预算及其固定 $J$ 下，一般实际度量用 $p=1/2$ 的合成界和二次对数尺度，两类特殊度量用 $p=1$ 的合成界和线性尺度。严格充分条件分别为 $\kappa\sqrt J<b$ 和 $\kappa_1J<b_0$。选取 §2 的整数尺度并逐项核验 (E1)，得到原稿式 (2) 所需的 $\mathfrak m\to0$。”
- **第 64–82 行。** “秩一投影记为 $\Pi_t=f_tf_t^*$，采样映射仍记 $P_T$。”递推中的投影统一改记 $\Pi_t$。
- **第 105 行。** “$\mathcal F_{T,L}$ 必须包住真实物理固定点差 $\|r_T^*-(M^Lr^*)_T\|_2$。调用固定点稳定式 (5) 时，在传播项的归一化界上另加未传播的固定点项，再恢复物理单位。”
- **第 113 行。** “切点或小量条件不齐时，可取有序非负递推的上界。深尾界加上 $\|r_T^*\|_2+I_L(P)$ 才成为同一个 $\rho$ 的后备上界。固定点门槛后的全尾由 §4 的 $L_{\rm d}$ 给出。”第 119 行的有限例深度写为“$L=16$ 与 $L=400$”。

尺度审计 v02 第 21、93 行的线性常数改为 $\kappa_1J<b_0$，第 40 行按 $J^p$ 区分两种率。第 55–59 行的充分判断改用 (E2) 同时控制 $K$ 的下侧和指数开销的上侧。第 68 行若保留原模型算例，在二次尺度上应为 $\Psi(JK)\asymp x^{2\gamma_{\rm model}}$。第 91 行的 (iv) 改用 §4 的固定点门槛及全尾深度公式。端点严格窗口和各分支仍按各自所列前提引用。

## 6. 版本绑定

冻结综合稿作者提交 `e2931a4722d87f4a66cd5f9cecbf888fab0e6b63`，基线 `6004e0199e28be877ad0c91f58640f66c2473783`。下列哈希取交接目录内实际文件的字节。线性常数条件的推导依赖所绑的式 (9)、(10)，一般度量条件沿用所绑的合成界与 M1 严格尺度。本文的 P1 引用范围为上述充分域、有限包络以及固定点门槛后的全尾。

| 输入 | 文件 | 实测 SHA-256 |
| --- | --- | --- |
| 原稿 | [proof_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/P1/proof_v01.md) | `29f3a333907ea34d443e92f28f865c726a9c821834a0ef0d3a9e7a45e0ad051e` |
| 尺度审计 v02 | [block1_reconciliation_v02.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/P1/basalt-audit/block1_reconciliation_v02.md) | `62f68448209a6802150a37c2284e573b70bf1587ab2c09b0b1a236fb2173dc11` |
| 逐式回执 | [composite_equation_review_v01.md](./composite_equation_review_v01.md) | `53f55e2d6f268856fadf427bd906e357e17cd882fbc328bcd0a7319c342efcb2` |
| 联合有限驱动 | [finite_drive_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/joint/finite_drive_v01.md) | `4923c1b96a6d141e2948855b8e7a645be3199bf3de1eefc519ed794e97e71437` |
| 一般度量合成 | [ideal_localization_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/resonant/ideal_localization_v01.md) | `e409e7f032d32dfe322f373beec7b6d60c4a1d7b04ecde41f90a77733a243382` |
| 跨块及范数勘误 | [erratum.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/integration/erratum.md) | `e1253d47b5458ff6bf12300970369322fa3e4c72791a79aaa78d0c2b17401832` |
| M1 严格域 | [strict_type_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/M1/strict_type_v01.md) | `6dcf22003cbffb255c8668bba76195b7a8c6c9b64b86fbec2a954d7d085c810f` |
| 深尾 | [deep_loglog_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniform/deep_loglog_v01.md) | `7fa726068ab65ff8005902d41f78ddab693dd8ee113437a6180f85bf08f21716` |
| 固定点稳定 | [B3_matchedrow_residual_stability.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/B3_matchedrow_residual_stability.md) | `004f45ef46a3caa992dd04673ce3b791a1877f1d82e09f8223b2a34a0b5e9b96` |
| Haar 点值 | [B_METRIC_ORBIT.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/B_METRIC_ORBIT.md) | `d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880` |
| 外壳 | [outer_shell_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniform/outer_shell_v01.md) | `63149ff28c31834c1267dfa8938e5580833756d7c3b3e3764223cc3a922e324b` |
| 带符号外尾 | [signed_linear_tail_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniversal_finish/signed_linear_tail_v01.md) | `2a6eb6238601ff4f05ce4e1b2ae0dee2cf25aa8d067b8b5150e5282a4b0a2718` |
| 有序后备界 | [B_PROPAGATION_FORCING.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/B_PROPAGATION_FORCING.md) | `bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb` |
| B1 | [B1_orbit_propagation.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/B_exact_depth/B1_orbit_propagation.md) | `a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a` |
| B0 | [B0_canonical_corrections.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/B_exact_depth/B0_canonical_corrections.md) | `f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c` |
| 冻结任务卡 | [B_DEPTH_ALL_REMAINING.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/tasks/B_DEPTH_ALL_REMAINING.md) | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |

