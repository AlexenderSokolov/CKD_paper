# B3.6｜固定混合度量：内移高频积分与次线性深度

对[原固定立方数双频系统](B3_fixed_nonconformal_high_frequency_compact.md)，保持实际对角块 $2I_2$、交叉块 $\frac12 I_2+\frac14\operatorname{diag}(1,-1)$ 和真实线性标签 $y_t=x_{t+1}$。本文在取绝对值之前内移**层系数的复积分轮廓**。得到真实 Duhamel 末槽收敛，覆盖每个 $L\to\infty$、$L=O(T^\beta)$、$0<\beta<1$，也覆盖
$$
L\to\infty,\qquad L=O\!\left(\frac{T(\log\log T)^{3/2}}{(\log T)^2}\right).
$$
这直接估计原系统及原标签，绕开[先前的法向投影条件](B3_nonconformal_schur_extrapolation.md)。不需要实际 $B(v)$ 在整条边界上平方可积。尚未得到线性深度 $L\asymp T$ 的对应结论。

## 1. 实际强迫在右半平面上的界

沿用[一般度量强迫稿 (8)–(10)](B3_matchedrow_general_metric_forcing.md#3-跳过逐层求和的-resolvent-接口)的 $\mathcal A,A,\widetilde A,g_p,b_p$，令 $F_p=(I+p\mathcal A)^{-1}y$、$B(p)=\|b_p\|_\infty$。在详细平衡空间 $\mathcal H$，$\mathcal A$ 为正收缩。真实 $y=\mathcal A^{1/2}u$，$u$ 为原稿构造的实际半阶源，$\mu$ 为它关于实际 $\mathcal A$ 的谱测度。写 $\mathscr W(R)=\log R/\log\log R$（$R\ge e^e$）。则
$$
B(p)\le \varepsilon(V)\,|p|^{-1/2}\mathscr W(|p|)^2
\qquad(\Re p\ge-1/2,\ |p|\ge V),\qquad \varepsilon(V)\longrightarrow0 .
\tag{1}
$$
证明分两步。其一，$0\le\lambda\le1$、$\Re p\ge-1/2$ 时，
$$
|1+p\lambda|^2=1+2\lambda\Re p+|p|^2\lambda^2
\ \ge c(1+|p|\lambda)^2 .
$$
例如 $|p|\lambda\le1$ 可直接用 $\Re(1+p\lambda)\ge1/2$；$|p|\lambda\ge1$ 用上式中的 $|p|^2\lambda^2$ 和 $1+2\lambda\Re p\ge0$。故 $|p|\|F_p\|_{\mathcal H}^2$ 被常数乘 $\int (|p|\lambda)/(1+|p|\lambda)^2\,d\mu(\lambda)$ 控制。被积项一致有界且逐点趋零，支配收敛给出关于半平面内方向一致的 $o(1)$。

其二，[固定系统高频稿 (1)–(2)](B3_fixed_nonconformal_high_frequency_compact.md)的实际 Fourier 截断估计在该半平面仍成立。所需的 Fock resolvent 界为 $\|(I+pP^*P)^{-1}\|\le2$；小除数和移位盒估计与 $p$ 无关。该立方数频率的小除数指数为 $\sigma=2$，因此截断至 $K=\lceil C_*\mathscr W(|p|)\rceil$ 后，
$$
B(p)\le C\mathscr W(|p|)^2\|F_p\|_{\mathcal H}+C|p|^{-2}
$$
（$C_*$ 固定充分大）。与第一步合并即得 (1)。下文可取 $\varepsilon(V)$ 为相应比值在半平面外部区域的上确界。它无须有已知的衰减速率。

## 2. 真实层系数的变形轮廓

令 $w(p)=p/(1+p)$，$U_T(p)$ 是 $(I+p\widetilde A)^{-1}\Xi g_p$ 的末槽。层生成变量中强迫项为 $p(1+p)U_T(p)$；因为 $dw/w=dp/[p(1+p)]$，其第 $L$ 层系数为
$$
\frac{1}{2\pi i}\int w(p)^{-L}U_T(p)\,dp .
\tag{2}
$$
旧边界走 $\Re p=-1/2$，取 $w$ 圆周正向所诱导的方向（$p$ 平面从上向下），积分按一般度量强迫稿 (8)–(10) 取边界值。设 $V=K_0\sqrt T$，$K_0$ 固定充分大使 $V^2\ge2\max_{t\le T}Z_t$。取
$$
D=\max(1,L,\lceil 8V\rceil),\qquad r=\frac D{D+1},\qquad
\tau=r^{-2}-1=\frac2D+\frac1{D^2}.
$$
具体变形如下：

- 保持直线低段 $|\Im p|\le V$。
- 从其两个端点各加一条水平连接线，到等值圆 $|w(p)|=r$ 在高度 $\pm V$ 的左交点。
- 两交点之间走经过右端点 $p=D$ 的长圆弧。

等值圆的方程为 $2\Re p+1=\tau|p|^2$，圆心 $a=1/\tau$，半径 $R=\sqrt{a^2+a}\asymp D$；整个圆在 $\Re p>-1/2$。由于 $D\ge8V$，两个左交点存在。连接线的长度为
$$
a-\sqrt{R^2-V^2}+\tfrac12
=a-R+\tfrac12+\frac{V^2}{R+\sqrt{R^2-V^2}}
\le C\frac{1+V^2}{D}.
$$
连接线上 $|p|\asymp V$、$|w(p)|\ge r$，故 $|w(p)|^{-L}\le (1+1/D)^L\le e$；长弧上同一系数界成立。长弧上 $|p|\ge V$，因为 $\Re p$ 不小于左交点的实部，而圆上 $|p|^2=(2\Re p+1)/\tau$。

变形不跨过 $p=0$：该点在等值圆内部，变形区域位于圆外及 $\Re p\ge-1/2$。有限前缀 $\widetilde A$ 的对角为 $1/Z_t$，而实际对角核为 1、其余核为正，故 $Z_t\ge1$；有限前缀 resolvent 的极点 $-Z_t$ 均在该半平面外。实际理想 resolvent 同样无极点。对固定 $T,L$，在右半平面无穷远处 $U_T(p)=O_T(|p|^{-1}B(p))$，因为 $\widetilde A$ 可逆且真实有限行 $Z_tg_p(t)=b_p(\theta_t)$。由 (1)，沿半径趋于无穷的右侧闭合弧，(2) 的积分趋零。对有限轮廓应用 Cauchy 定理再取极限，即得到上述变形。这里改动的是尚未取绝对值的系数积分，保留了同一真实 Duhamel 项。

## 3. 长弧上的能量增益与路径结论

在[实际复因果递推 (9)](B3_matchedrow_general_metric_forcing.md#3-跳过逐层求和的-resolvent-接口)中，令 $d_t(p)=p/(Z_t+p)$。当 $|p|\ge V$、$\Re p\ge-1/2$ 时，$|1-d_t(p)|<1$。在单位 $f_t$ 方向配平方，单步能量增量最多为
$$
\frac{|d_t(p)|^2}{1-|1-d_t(p)|^2}|\xi_t b_p(\theta_t)|^2,\qquad
\frac{|d_t(p)|^2}{1-|1-d_t(p)|^2}
=\frac{|p|^2}{|p|^2+2Z_t\Re p}.
$$
在连接线上该比值至多 2。**在长圆弧上**，圆方程给出更强的
$$
\frac{|p|^2}{|p|^2+2Z_t\Re p}
=\frac{1}{1+\tau Z_t-Z_t/|p|^2}
\le\frac{C}{1+t/D},
$$
其中使用 $Z_t\asymp t$ 和 $Z_t/|p|^2\le1/2$。因此长弧上
$$
\|H_{T-1}(p)\|\le C B(p)\sqrt{D\log(1+T/D)} .
$$
这里 $\sum_{t\le T}(1+t/D)^{-1}\le D\log(1+T/D)$，而不是在每个槽都用边界上的常数 2。

由 $|Z_T+p|\ge Z_T-1/2\gtrsim T$，在长弧使用 (1)，并用 $|p|\le D$，其对末槽贡献至多
$$
C\,\varepsilon(V)\frac{D}{T}\sqrt{\log(1+T/D)}\,\mathscr W(D)^2 .
\tag{3}
$$
具体地，弧长积分 $\int |p|^{-1/2}|dp|\le C\sqrt D$：置 $w=re^{i\theta}$，则其被积测度为 $r^{1/2}|1-re^{i\theta}|^{-3/2}d\theta$，在全圆的积分由 $C\int_{-\pi}^{\pi}((1-r)^2+\theta^2)^{-3/4}d\theta\le C\sqrt D$ 控制。末槽公式里未乘 $H_{T-1}$ 的 $B(p)$ 项亦被同一界吸收，因为 $D\log(1+T/D)\gtrsim1$。

在连接线上 $\|H_{T-1}\|\le C\sqrt T B(p)$。结合线长和 $|p|\asymp V\asymp\sqrt T$，两条连接线的贡献至多 $C (T^{1/4}/D)\mathscr W(V)^2\le C T^{-1/4}\mathscr W(V)^2$。直线低段完全保留原稿的低频绝对估计，对任意固定 $s\in(0,1/2)$ 给 $O(T^{-s/2})$。所以归一化与物理坐标下，真实 Duhamel 末槽均受
$$
C_sT^{-s/2}+CT^{-1/4}\mathscr W(V)^2
+C\,\varepsilon(V)\frac{D}{T}\sqrt{\log(1+T/D)}\,\mathscr W(D)^2
\tag{4}
$$
控制。物理坐标的乘法因子 $\xi_T^{-1}$ 一致有界。

在 $D=O(T(\log\log T)^{3/2}/(\log T)^2)$ 时，(4) 最后一项中 $\varepsilon(V)$ 的系数有界。确实 $\mathscr W(D)\le C\mathscr W(T)$，且 $x\sqrt{\log(1+1/x)}$ 随 $x>0$ 递增，这可由 $\log(1+u)\ge u/(1+u)$ 直接对平方求导。把 $x=D/T$ 代入该规模的上界即得。$D$ 的附加下限 $8V$ 不改变这个规模。再结合[一般度量强迫稿](B3_matchedrow_general_metric_forcing.md)沿用的真实固定点残差稳定和理想层点值衰减，得到开头所述物理联合极限；因此所有严格次线性正幂路径均覆盖，包括此前的 $T^{2/3}$ 临界尺度。

当 $L\asymp T$ 时，式 (4) 第三项退化到 $C\varepsilon(V)\mathscr W(T)^2$；当前证明只知道 $\varepsilon(V)\to0$，不控制这个乘积。因而本估计未解决线性尺度，也未给出先前有限理想证书的法向衰减率。
