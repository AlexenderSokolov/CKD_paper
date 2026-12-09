# B3｜固定有效多频系统的线性深度充分定理

## 结论与冻结范围

固定 [B-contract](../../tasks/B_DEPTH_ALL_REMAINING.md) 中的真实实值 AR(2)、初态、实际 $G\succ0$ 和物理标签 $y_t=Bz_t$。假设该初态的活动轨道具有有限频守恒参数化，闭包非周期，并且闭包上的每个非平凡角色满足有效多项式小除数界 (1)。对任何固定 $0<c_-\le c_+<\infty$，
$$
\sup_{\substack{L\in\mathbb N\\c_-T\le L\le c_+T}}
\|r_T^{(L)}\|_2\ \longrightarrow\ 0 .
$$
这里是原物理末槽误差：每个前缀从零初始化、单位步长、两头共用原 $Z_t$，末槽只读 $T-1$ 个已揭晓标签。若某个 $T$ 没有合格整数 $L$，该处上确界按 $0$ 计。实际 $G$ 不必守恒。允许共振、有限周期因子与连续分量共存、直流、负一、重频和零振幅。常数可依赖固定系统、闭包坐标、小除数证书和 $c_\pm$；该结论不给跨系统一致性、非有效算术下的结论或其他深度路径的分类。

证明依赖三部分：真实 Haar 半阶源与商角色给出低弧界；晚历史的两阶平均给出可求和的过渡壳；已有的实际固定点传播和理想层点值衰减接回物理误差。

## 1. 活动闭包、实际算子与两个物理源

守恒坐标由固定活动状态空间上的实正交分解给出。对同一实旋转特征对，只保留由初态在该特征空间中的投影所生成的活动平面；负角取反向坐标，常值与交替投影各作为一个实向量，零投影删除。将初相位吸收进参数化，令 $\theta_t=(t-1)\alpha$。活动相位闭包 $H$ 是原有限维相位群的闭单生成子群。闭子群结构定理给出 $H\simeq\mathbb T^d\times F$，其中 $d\ge1$，$F$ 是有限循环群（允许平凡）。闭包对偶是原相位对偶按在 $H$ 上恒等于 $1$ 的关系格取商。选定此分解后，用 $|k|$ 记自由部分的 $\ell^1$ 长度加上有限部分的有界指标；长度至多 $K$ 的角色数为 $O((1+K)^d)$。有效假设为
$$
|1-\chi_k(\alpha)|\ge c(1+|k|)^{-\sigma}\quad (k\ne0),\qquad \sigma\ge0.
\tag{1}
$$
平移稠密性保证每个分母非零；(1) 只施加在合并后的角色。更换固定商坐标至多改变常数。有限分量上的非平凡特征值与 $1$ 有正距离；混合角色仍按 (1) 检查。

令 $m$ 为 $H$ 的 Haar 概率测度，$w_\theta=G^{1/2}z(\theta)$，$\Phi_\theta=(w_\theta^{\otimes n}/\sqrt{n!})_{n\ge0}$，$\xi_\theta=\|\Phi_\theta\|^{-1}$，$f_\theta=\xi_\theta\Phi_\theta$；$P_\theta$ 为到 $f_\theta$ 的单位投影。实际核 $q_G(\theta,\varphi)=\xi_\varphi^2\langle\Phi_\theta,\Phi_\varphi\rangle$，$d_G(\theta)=\int q_G(\theta,\varphi)\,dm(\varphi)$。真实 $Z_t=\sum_{s\le t}q_G(\theta_t,\theta_s)$，故 $Z_t\asymp t$ 且 $Z_t\ge1$。在 $\mathcal H=L^2(d_G\xi^2\,dm)$ 中，采用第二变量线性的内积，定义
$$
(Pa)(\theta)=d_G(\theta)^{-1}\langle\Phi_\theta,a\rangle,\qquad
\mathcal A=PP^*,\qquad S=P^*P=\int_H P_\theta/d_G(\theta)\,dm .
$$
实际详细平衡和行 Jensen 不等式给 $0\preceq\mathcal A\preceq I$，故 $0\preceq S\preceq I$。$w_\theta$ 是商角色上的有限 Fourier 多项式。选取其角色长度上界 $b_0\ge1$，则第 $n$ 阶 Fock 特征的自由角色长度至多 $b_0 n$；有限角色一并保留。所有解析条带估计只沿 $\mathbb T^d$ 的连续变量，在有限分量逐个作，取共同条带和常数。$d_G^{-1}$ 有有界解析延拓，因为 $d_G$ 在实闭包上严格正，且整个有限分量都紧。

单个物理输出写为 $y(\theta)=\ell^\top w_\theta$，其中 $\ell=G^{-1/2}B^\top e_j$。用于**真实固定点**的读出是只有第一 Fock 阶的 $W_g$，满足 $\xi_\theta y(\theta)=\langle f_\theta,W_g\rangle$。用于 **Haar 理想项及其强迫**的读出为
$$
a_y=\int_H \xi_\varphi^2\,\partial_\ell\Phi(w_\varphi)\,dm(\varphi),
\qquad Pa_y=y,\qquad a_*=\operatorname{proj}_{(\ker S)^\perp}a_y .
$$
方向导数在紧球上的 Fock 范数一致有界；指数核恒等式 $\langle\Phi(w),\partial_\ell\Phi(v)\rangle=(\ell^\top w)e^{w^\top v}$ 给出 $Pa_y=y$。因此 $Pa_*=y$，极分解给出实际半阶源，未使用参考度量的源。对固定 $p$ 令 $a=(I+pS)^{-1}a_*$、$F_p=Pa$、$V_p=Sa$，于是 $F_p=(I+p\mathcal A)^{-1}y$、$pV_p+a=a_*$。记 $\eta(s)=\|(I+sS)^{-1}a_*\|$，由谱支配收敛，$\eta(s)\to0$。

直流在商上属于零角色，$\mathcal A1=1$，其理想层在 $L\ge1$ 消失；实际固定点仍按原物理标签处理。负一是自共轭的阶二角色，不拆成两个独立模式；其他频率重合或相消都按 $z(\theta)$ 与 $Bz(\theta)$ 的真实合并值处理。非守恒实际 $G$ 下无须逐物理角色假设 $\mathcal A$ 对角化。

## 2. 轮廓与低弧：算术指数只改变截点

在 $\Re p\ge-1/2$，谱不等式 $|1+p\lambda|\ge c(1+|p|\lambda)$（$0\le\lambda\le1$）给出
$$
\sqrt R\,\|F_p\|_{\mathcal H}=o(1),\quad
\|a\|\le C\eta(R),\quad \|V_p\|\le C/R,\qquad R=|p|\to\infty ,
\tag{2}
$$
方向一致。第一式用 $R\lambda/(1+R\lambda)^2$ 对 $a_*$ 的 $S$ 谱测度作支配收敛。

记 $b_p(\theta_t)=Z_t[(J\mathcal A F_p)_t-(A JF_p)_t]$，此处 $J$ 表示实际轨道采样。原 [一般度量强迫稿](B3_matchedrow_general_metric_forcing.md) 式 (1)–(3) 的来源均值消去、几何和公式在 $H$ 上逐角色成立。令 $b=\sigma+d/2$、$W(s)=\log s/\log\log s$（只在充分大 $s$ 使用）。实际强迫满足
$$
\|b_p\|_\infty\le C W(R)^b\|F_p\|_{\mathcal H}+CR^{-2}
\le \varepsilon(V) R^{-1/2}W(R)^b
\quad(R\ge V),\qquad \varepsilon(V)\to0 .
\tag{3}
$$
证明：截断 $d_GF_p=\langle\Phi_\theta,a\rangle$ 至自由角色盒 $K=\lceil C_0W(R)\rceil$。第 $n$ 阶的角色长度与阶乘尾给出余项在任意固定多项式加权 Fourier $\ell^1$ 范数下至多 $C e^{-cK\log K}$；逐阶用角色数的平方根乘上 $L^2$ 范数即可。对低盒，$\ell^1$ 系数范数至多 $C(1+K)^{d/2}\|F_p\|_\mathcal H$。用 (1) 控制每个几何和；实际乘子 $q_G(\theta,\cdot)/d_G(\cdot)$ 的 $(1+|k|)^\sigma$ 加权系数绝对可和，且对查询相位一致，因此乘回只添 $C(1+K)^\sigma$。行平均项由平滑核给 $C\|F_p\|_\mathcal H$。取 $C_0$ 足够大压低余项，再用 (2) 即得 (3)。因此直线上也有 $\|b_{-1/2+iv}\|_\infty\le C_s(1+|v|)^{-s}$，任取 $0<s<1/2$。

沿[内移轮廓稿](B3_nonconformal_normal_rate.md) §§2–3，令 $V=K_0\sqrt T$，$K_0$ 使 $V^2\ge2\max_{t\le T}Z_t$。充分大 $T$ 时 $D=L$，长弧 $\Gamma_T$ 满足 $|w(p)|=D/(D+1)$、$w(p)=p/(1+p)$、$2\Re p+1=(2/D+1/D^2)R^2$、$V\le R\le D$。保持 $\Re p=-1/2,\ |\Im p|\le V$ 的直线段，在 $\pm V$ 高度用水平线连接。该变形的对象是实际归一化传播 $(I+p\widetilde A)^{-1}\Xi g_p$ 的末槽 $U_T(p)$：$\Xi=\operatorname{diag}(\xi_t)$，$\widetilde A=\Xi A\Xi^{-1}$，$g_p=J\mathcal A F_p-A JF_p$。真实层差的层系数为 $(2\pi i)^{-1}\int w(p)^{-L}U_T(p)\,dp$，见一般度量强迫稿 (8)–(10)。极点 $-Z_t$ 与理想负谱极点均在该半平面外，变形不跨 $p=0$。边界取值合法：$p(1+p)U_T$ 可等价写成两个层 resolvent 之差；固定前缀项在闭盘有界，而理想项 $(1+p)JF_p$ 至多为 $O(|1-w|^{-1+s})$，由 (2) 加相同 Fourier 截断得出。右闭合弧借固定 $T$ 的 $O_T(R^{-1}\|b_p\|_\infty)$ 与 (3) 消失。

**直线低段。** [残差稳定稿](B3_matchedrow_residual_stability.md) 式 (4) 的乘积证明所需的滑窗条件在此成立：逐角色用 (1) 求和 $P_\theta/d_G(\theta)$ 的解析 Fourier 尾，给任意长度 $n$ 的窗平均 $S+O(1/n)$，起点一致；$S\preceq I$。同法有 $Z_t=t d_G(\theta_t)+O(1)$。由该稿 §2 的窗口论证（适用于任意窗前向量），在 $s(v)\asymp 1+v^2$ 后的齐次乘积范数至多 $C(\max(t,s(v))/\max(a,s(v)))^{3/4}$，$a$ 是起点。一般度量强迫稿 (9) 的首段耗散和剩余槽求和遂给
$$
\|H_{T-1}\|\le C(1+|v|)\|b_p\|_\infty
\max\{1,(T/(1+v^2))^{3/4}\},\quad p=-1/2+iv,\quad |v|\le V .
$$
具体地，$Z_t\le |p|^2/2$ 的初段每步配平方代价至多 $C\|b_p\|_\infty^2$，共 $O(1+v^2)$ 槽；过渡至 $s(v)$ 的累计放大有界，且每步强迫至多 $C\|b_p\|_\infty/(1+|v|)$（$v$ 有界时只有有界槽数）；之后强迫权至多 $C(1+|v|)/t$，乘上述齐次界求和。因为 $|Z_T+p|\ge cT$，直线段绝对积分为 $O(T^{-s/2})$：对 $1\le |v|\le V$ 的增长因子项积分 $CT^{-1/4}|v|^{-1/2-s}$ 即得，其余两项不超过此阶。

**连接与长弧低段。** 连接线长 $O(1)$，配平方及 $|Z_T+p|\gtrsim T$ 给连接贡献 $O(T^{-1/4} W(V)^b)$。在长弧上同一能量估计给 $|U_T(p)|\le C T^{-1/2}\|b_p\|_\infty$，因为每步代价比 $R^2/(R^2+2Z_t\Re p)\le C$。取
$$
R_0=T/W(T)^{2b},\qquad h_{\min}=R_0/T.
\tag{4}
$$
当 $b>0$，充分大 $T$ 时 $V<R_0<D$。若 $b=0$，直接用 (3) 对整个长弧积分得 $O(\varepsilon(V))$，以下无需使用；在本定理 $d\ge1$ 的选取下 $b>0$。对 $R\le R_0$，$|w^{-L}|\le e$、$\int_{\Gamma_T\cap\{R\le R_0\}} R^{-1/2}|dp|\le C\sqrt{R_0}$（由 $w$ 圆参数，或以下二进壳长度界）。因此这一段至多 $C\varepsilon(V)W(R_0)^b\sqrt{R_0/T}=o(1)$。

## 3. 同槽消去以及固定比例长弧

令 $d_t(p)=p/(Z_t+p)$，$B_t=I-d_tP_{\theta_t}$，$v_T=f_{\theta_T}$、$v_t=B_t^*v_{t+1}$。在长弧上 $\|v_t\|\le1$、$\sum_{t<T}\|v_{t+1}-v_t\|\le C\sqrt T$，由单位投影耗散及上一段的代价比给出。对任意固定 Fock 向量 $u$，定义
$$
Q_t(u)=\sum_{s\le t}\{\xi_s(Pu)(\theta_s)f_s-Su\}.
$$
有 $\sup_t\|Q_t(u)\|\le C\|u\|$，因为 $\xi^2(Pu)\Phi$ 在固定小条带上有界，除去 Haar 均值后用 (1) 逐角色求和。把 $Pu$ 换成常数 $1$ 同理给 $q_t^{[1]}=O(1)$，并从 $\langle\Phi_t,q_t^{[1]}\rangle=Z_t-t d_G(\theta_t)$ 得 $e_t:=Z_t/d_G(\theta_t)-t=O(1)$。

在[有序读出稿](B3_nonconformal_ordered_readout.md) 式 (2) 中，前缀差与真实核的恒等式不使用相位维数：同槽项是 $\sum_{t<T}\xi_tF_p(\theta_t)\langle v_t,f_t\rangle$，Haar 项是 $-\sum_{t<T}\langle v_t,V_p\rangle$。对 $Pu$ 的同槽项，逐槽有
$$
\xi_t(Pu)(\theta_t)\langle v_t,f_t\rangle
=\frac{t+e_t}{p}\langle v_{t+1}-v_t,u\rangle
$$
（使用 $1-d_t=Z_td_t/p$），故和等于 $[(T-1)\langle f_T,u\rangle-\sum_{t<T}\langle v_t,u\rangle]/p$ 加 $O(\sqrt T\|u\|/R)$。取 $u=a$ 并用 $a+pV_p=a_*$，同槽与 Haar 两项合起来为
$$
\frac{(T-1)\langle f_T,a\rangle-\sum_{t<T}\langle v_t,a_*\rangle}{p}
+O(\sqrt T\|a\|/R).
\tag{5}
$$
其他项也可直接继承[二进稿](B3_nonconformal_transition_dyadic.md) §3 的次数无关部分：行平均项至多 $C\sqrt T/R$，前缀端点至多 $\|Q_{T-1}(a)\|\le C\eta(R)$，末槽直接项至多 $C(\eta(R)+R^{-1})$。对 (5) 的末槽点值，将 $d_GF_p$ 截断到 $K=\lceil C_0\log T\rceil$，在 $R\ge R_0$ 上一致得到
$$
|\langle f_T,a\rangle|
\le C(1+\log T)^{d/2}/\sqrt R+CT^{-2}.
\tag{6}
$$

固定比例 $R\ge\kappa T$ 可直接沿同一消去：对 $\sum_{t<T}\langle v_t,Q_t(u)-Q_{t-1}(u)\rangle$ 作分部求和，绝对值至多 $C\sqrt T\|u\|$。左端是同槽和减去 $\sum_{t<T}\langle v_t,Su\rangle$，故归一化后的后者至多 $C(R^{-1}+T^{-1/2})\|u\|$。取 $u=\rho(I+\rho S)^{-1}a_*$，$\rho=T^{1/4}$，得到
$$
\frac1T\left|\sum_{t<T}\langle v_t,a_*\rangle\right|
\le \eta(\rho)+C\rho(R^{-1}+T^{-1/2})=o(1)
\qquad(R\ge\kappa T).
$$
合并 (5)–(6)，恢复 $|Z_T+p|\gtrsim T$，再用弧长 $O(T)$，固定比例段的绝对积分趋零。

## 4. 晚历史两阶平均在一般闭包上保留

记 $h=R/T$，取 $h_{\min}\le h\le\kappa_0$，$\kappa_0>0$ 为充分小的固定常数。圆方程及 (4) 给出 $\Re p\ge0$，因为 $R^2/T\ge T/W(T)^{4b}\to\infty$。以下核对[已审晚历史证明](B3_nonconformal_weak_source_rate.md) 所需的三项条件。

**共轭平均及耗散。** 置 $\zeta=\bar p/T$、$J_\theta=P_\theta/d_G(\theta)$、$J_{2,\theta}=P_\theta/d_G(\theta)^2$，冻结步 $B(\theta)=I-\zeta P_\theta/(d_G(\theta)+\zeta)$。求解 $A_+-A=J_\theta-S$（$+$ 表示 $\theta+\alpha$），令 $D_2=-J_\theta A_++J_{2,\theta}+AS$、$H_2=\int D_2\,dm$，再解 $C_+-C=H_2-D_2$。两个右端都在整个 $H$ 上均值为零；除以 $\chi_k(\alpha)-1$ 后仍在缩窄条带上绝对收敛，包括纯有限角色和连续—有限混合角色。令 $X=I+\zeta A+\zeta^2 C$、$K=I-\zeta S+\zeta^2 H_2$。逐阶对比给 $B(\theta)X_+=XK+O(h^3)$、$X^{\pm1}=I+O(h)$。冻结步耗散
$$
B(\theta)^*B(\theta)=I-\omega(\theta)P_\theta,\qquad
\omega(\theta)=\frac{|\zeta|^2+2 d_G(\theta)\Re\zeta}{|d_G(\theta)+\zeta|^2}\ge c h^2 .
$$
在 $M=\int X^*X\,dm\asymp I$ 下，平方共轭式并用 Haar 平移不变性及 $\int P_\theta\,dm\succeq(\inf d_G)S$，得
$$
K^* M K\preceq M-c h^2 S+C h^3 I.
\tag{7}
$$

**低谱和终端特征。** 令 $\delta=h^{1/16}$。若实际白化状态空间维数为 $m_w$，截断 Fock 阶数到 $n$ 的秩为 $O((1+n)^{m_w})$，并且 $\|P(I-\Pi_{\le n})\|\le C e^{-\frac12 n\log n+Cn}$。取 $n=O(\log(1/\delta))$，极小极大原理给 $[\delta,1]$ 内最多 $C(1+\log(1/\delta))^{m_w}$ 个特征值。故 $[\delta,2\delta]$ 内可选切点 $s$，离谱至少 $g=c\delta^2$：在谱点和区间端点划出的最大空隙取中点，使用 $\delta(1+\log(1/\delta))^{m_w}=O(1)$。令 $E=\mathbf1_{(s,1]}(S)$。对低谱单位向量 $u$，$\|Pu\|\le\sqrt{2\delta}$；把 $d_GPu$ 截断至自由角色盒 $K_1=O(\log(1/\delta))$，阶乘余尾为 $O(\delta)$、盒内点值损失仅为 $C(1+K_1)^{d/2}$。因此 $\sup_\theta\|(I-E) f_\theta\|\le C\delta^{1/4}$。这里需要的是**终端特征**的低谱界，对物理源 $a_*$ 没有附加谱假设。

**不变子空间与真实时间误差。** 对 $S-\zeta H_2=(I-K)/\zeta$ 用切点处的高谱 Riesz 投影 $E'$。轮廓可取左边 $\Re z=s$、右边 $\Re z=2$、上下边 $\Im z=\pm1$。$S$ 的预解范数至多 $C/g$，$h/g\to0$，故 Neumann 级数和预解恒等式给 $\|E'-E\|\le C h/g^2\le C h\delta^{-4}$。在 $\operatorname{ran}E'$ 上 $\langle x,Sx\rangle\ge c\delta\|x\|^2$，因为 $(I-E)x=(E'-E)x$，且 $E'$ 与 $K$ 可交换。由 (7)，高谱幂在 $M$ 范数中衰减为 $e^{-cnh^2\delta}$，全空间幂至多 $e^{Cnh^3}$。$X_{\theta_T}^{-1}f_T$ 的 $(I-E')$ 分量至多 $C(\delta^{1/4}+h\delta^{-4}+h)\le C h^{1/64}$。

取 $N=\lceil A_0h^{-2}\delta^{-1}\log(1/h)\rceil$，$A_0$ 足够大，$N$ 至多为 $\log T$ 的固定幂，且 $N<T/2$。实际 $Z_t=t d_G(\theta_t)+O(1)$ 给末端 $N$ 槽每步冻结误差至多 $Ch(N+1)/T$。共轭后真实乘积因中间 $X$ 抵消和实际收缩而一致有界；前 $N$ 个 $K$ 幂亦有界。逐步换项的累计误差至多 $C(Nh^3+hN(N+1)/T)=O(h^{1/64})$，其中第二项用 $h\ge W(T)^{-2b}$。结合高低谱分量得 $\|v_{T-N}\|\le Ch^{1/64}$。更早的槽保持该界，最后 $N$ 槽只用 $\|v_t\|\le1$，于是
$$
\frac1T\left|\sum_{t<T}\langle v_t,a_*\rangle\right|\le C h^{1/64}.
\tag{8}
$$

## 5. 过渡壳相加并接回原物理误差

固定 $0<\kappa\le\kappa_0$。在 $R_0\le R\le\kappa T$ 的模长二进壳 $R\asymp r_0$ 上，弧长 $O(r_0)$：写 $w=r e^{i\vartheta}$，则 $R\asymp((1-r)^2+\vartheta^2)^{-1/2}$、$|dp/d\vartheta|=R^2/r$。由 (5)、(8) 及 $|Z_T+p|\gtrsim T$，伴随均值给每壳 $C(r_0/T)^{1/64}$，求和至多 $C\kappa^{1/64}$。其余各项： (6) 与 $O(T^{-1/2})$ 的逐壳行误差在 $O(\log W(T))$ 个壳上为 $o(1)$；端点和末槽直接项带 $r_0/T$ 权，只用 $\eta(R_0)\to0$ 就可求和。配合 §3 固定比例段的 $o(1)$，再令 $\kappa\downarrow0$。与 §2 合并得到整个真实 Duhamel 轮廓项趋零，且对该 $L$ 区间一致。

最后采用[残差稳定稿](B3_matchedrow_residual_stability.md) 式 (1)、(5)。真实 $\widetilde Q\widetilde r^*=\widetilde y$ 由第一 Fock 阶读出 $W_g$ 给出在线单位投影表示，故 $\widetilde r_T^*\to0$ 且残差平方可和；该稿的统一 $\sup_L|(\widetilde M^L\widetilde r^*)_T|\to0$ 只需此读出、$Z_t\asymp t$ 以及 §2 已验证的滑窗平均。理想层 $(I-\mathcal A)^L y=P(I-S)^L a_*$，$L^2(\mathcal H)$ 范数为 $O((1+L)^{-1/2})$；对 $d_G$ 乘理想层作商角色截断，和 (6) 同理给一致点值 $O((1+\log(2+L))^{d/2}/\sqrt{1+L})$。真实末槽等于这项的归一化采样、Duhamel 层差及 $\widetilde r_T^*-(\widetilde M^L\widetilde r^*)_T$ 之和。乘回有界的 $\xi_T^{-1}$，再合并有限个物理输出坐标，即得合同所要求的 $\|r_T^{(L)}\|_2\to0$。

**证明边界。** 在所问有效非周期域内没有新增频数、谐振结构或实际度量限制。若从假设中去掉商角色的有效控制，本稿最先失去的是第 2 节除小除数后的强迫包络 (3)；第 4 节两次共轭方程同样需要可和的带权 Fourier 尾。仅有稠密和平移平均不能替代这些估计，但这也不构成物理末槽失败的反例。
