# 第二十二轮逐式审查｜B3.6 内移层系数轮廓

**局部子定理：PASS。冻结父题 B3.6：NEEDS_REVISION，仍开放。** 对稿件指定的固定混合度量双频系统和真实标签，式 (4) 控制实际 matched row 的 Duhamel 末槽，进而证明物理末槽在 $T,L\to\infty$ 且 $L=O(T(\log\log T)^{3/2}/(\log T)^2)$ 时收敛。该范围包括每条 $L\to\infty$、$L=O(T^\beta)$、$0<\beta<1$ 的路径。线性尺度 $L\asymp T$ 仍开放。

- 审查者：`chat_4f401078-aa05-0943-1e7f-350f4a9fecae`；角色：`equation_audit`。新稿未列作者；本人接收冻结稿件后独立核算，未参与稿件推导。
- [受审稿](../theory/B3_nonconformal_normal_rate.md) SHA-256：`c07eebc95e87df960aaabe7d7c354a274d3227d6b41693ac3fe664e91232c1f0`。核对了[固定系统稿](../theory/B3_fixed_nonconformal_high_frequency_compact.md)第 14–65 行、[一般度量强迫稿](../theory/B3_matchedrow_general_metric_forcing.md)第 21–31、97–134 行、[残差稳定稿](../theory/B3_matchedrow_residual_stability.md)第 65–108 行和[联合尾稿](../theory/B3_matchedrow_joint.md)第 7–10、162–171 行的相关依赖。
- [冻结 B3.6](../../plan/04_QUESTION_REGISTER.json#L907) 的登记条目 SHA-256：`692b524c2fbe7cdad9d861bc59a484f680f61ffcfe024b0f363d2f0e6d543bd8`。合同要求在冻结系统域、算法、路径、精度量词下配对充分与必要结果，并完成 B2/B3/BP 父覆盖。

## 独立逐式核对

### (1) 半平面内的真实强迫（第 11–28 行）

在 $\Re p\ge-1/2$ 上，令 $r_0=|p|$。当 $r_0\lambda\le1$ 时，$\Re(1+p\lambda)\ge1/2$；当 $r_0\lambda\ge1$ 时，$|1+p\lambda|^2\ge r_0^2\lambda^2$。两段给出对 $[0,1]$ 上谱参数的一致分母下界。用实际半阶源的有限谱测度 $\mu$，有

$$
r_0\|F_p\|_{\mathcal H}^2
\le C\int_{[0,1]}\frac{r_0\lambda}{(1+r_0\lambda)^2}\,d\mu(\lambda)=o(1).
$$

被积项至多 $1/4$，对每个 $\lambda$ 均趋零（$\lambda=0$ 时恒为零）；右侧只依赖 $r_0$，故小量对半平面方向一致。固定系统稿的截断对象是 $R_p=d_GF_p$，其 Fock 预像为 $(I+pP^*P)^{-1}a_y$，在该半平面全域的范数至多 $2\|a_y\|$。因此其 Fourier 阶乘尾、固定平滑乘子和平移角色盒的 $K^\sigma$ 估计可原样使用。立方数的三个代数共轭给该固定频率 $\sigma=2$；取 $K=\lceil C_*\mathscr W(|p|)\rceil$，尾项确可压到 $C|p|^{-2}$。由此得到式 (1) 中可取为半平面尾部上确界的 $\varepsilon(V)\to0$，无已知速率。这里的 $b_p$ 沿原轨道满足 $b_p(\theta_t)=Z_tg_p(t)$，始终使用实际行、实际核和实际标签。

### (2) 层系数、解析域与轮廓方向（第 32–56 行）

令 $N=I-\mathcal A$、$M=I-A$。利用 $I-wM=(1-w)(I+pA)$ 和理想侧的同类恒等式，resolvent 之差为

$$
(I-wM)^{-1}Jy-J(I-wN)^{-1}y
=p(1+p)(I+pA)^{-1}(J\mathcal A F_p-AJF_p).
$$

所以其第 $L$ 系数正是物理差 $M^LJy-Jh_L$；乘 $\Xi$ 后，末槽生成函数是 $p(1+p)U_T(p)$。Cauchy 系数公式中的 $w^{-L-1}dw$ 经 $dw/w=dp/[p(1+p)]$ 后，精确留下 $w^{-L}U_T(p)\,dp$，没有额外的 $p$、$1+p$ 或层数幂。

在开半平面 $\Re p>-1$，正收缩的理想 resolvent 解析；有限三角矩阵的逆的可能极点为 $-Z_t\le-1$。轨道取值并非泛函空间 $\mathcal H$ 上的有界点取值，但此处 $F_p$ 有实际 Fock 读出，点取值是对该解析 Fock 预像施加有界线性泛函，再除固定正的 $d_G(\theta_t)$。故有限样本 $g_p$、$U_T$ 解析。$w^{-L}=(1+1/p)^L$ 在此区域内只有 $p=0$ 的可能极点。

单位圆正向下，$p=-1/2+(i/2)\cot(\vartheta/2)$ 从上向下走。可用向右的大半圆闭合直线：在有限半径上，闭合轮廓与原点附近的系数圈围住同一个可能极点 $0$。固定 $T,L$ 时，$\widetilde A$ 可逆，故 $U_T=O_T(B(p)/|p|)$；外弧上 $w^{-L}$ 有界。弧长乘上最大被积量至多 $O_{T,L}(S^{-1/2}\mathscr W(S)^2)$（外弧半径 $S\to\infty$），因而外弧积分消失。原直线积分也由同一尾界绝对收敛。这里先对每个固定 $T,L$ 得到精确系数恒等式；联合极限所用的是随后对新轮廓给出的显式一致界。

在 $|w|=r=D/(D+1)$ 上，$2\Re p+1=\tau |p|^2$，圆的左右实交点分别为 $-D/(2D+1)$、$D$，整个圆严格在旧直线右侧且包含原点。上端水平向左，低段向下，下端水平向右，右侧长弧从下交点经 $D$ 回到上交点；新轮廓为正向，围住原点。新旧轮廓之间没有极点。连接线在等值圆外，$|w|\ge r$，长弧上等号成立，故这些段的 $|w^{-L}|\le(1+1/D)^L\le e$。低段 $|w^{-L}|=1$。由 $D\ge8V$，左右圆交点在高度 $\pm V$ 均存在。左交点实部为 $a-\sqrt{R^2-V^2}$，其与旧直线的距离为 $O((1+V^2)/D)$，因此连接线上 $|p|\asymp V$；长弧上实部至少为左交点的实部，圆方程随即给 $V\le |p|\le D$。

### (3)–(4) 配平方、分母与三段积分（第 60–91 行）

实际因果递推中 $|1-d_t|=Z_t/|Z_t+p|$，其平方与 1 的差由 $|Z_t+p|^2-Z_t^2=|p|^2+2Z_t\Re p$ 决定。高段上该差至少为 $|p|^2-Z_t\ge |p|^2/2>0$。在单位 $f_t$ 的方向把更新表示为 $x\mapsto (1-d_t)x+d_t b$，正交方向不动，配平方给 $\Delta\|H_t\|^2\le |d_t b|^2/(1-|1-d_t|^2)$，其中 $b=\xi_t b_p(\theta_t)$。这恰给连接线上至多 2 的倍率。长弧圆方程使该倍率成为 $(1+\tau Z_t-Z_t/|p|^2)^{-1}$；由 $Z_t/|p|^2\le1/2$、$\tau\ge2/D$ 和 $Z_t\asymp t$，得 $C/(1+t/D)$。从 $H_0=0$ 累加平方范数，以递减函数积分控制和，得 $\|H_{T-1}\|\le CB(p)\sqrt{D\log(1+T/D)}$。增益来自真实槽权重的平方和。

实际末槽分母为 $Z_T+p$，在新轮廓上绝对值至少 $Z_T-1/2\gtrsim T$。长弧用式 (1) 和 $\mathscr W(|p|)\le\mathscr W(D)$。代 $w=re^{i\vartheta}$ 直接得 $|p|^{-1/2}|dp|=r^{1/2}|1-re^{i\vartheta}|^{-3/2}d\vartheta$；全圆积分上界为 $C(1-r)^{-1/2}\le C\sqrt D$，因为 $|1-re^{i\vartheta}|^2\gtrsim (1-r)^2+\vartheta^2$（$|\vartheta|\le\pi$）。乘上前述能量平方根、分母 $T^{-1}$ 和系数界 $e$，得到式 (3) 的 $D/T$ 和对数平方根；直接分子项可吸收，因为 $D\log(1+T/D)\ge DT/(D+T)\ge1/2$（$D,T\ge1$）。

连接线利用 $CB(p)\sqrt T$ 的能量界，贡献至多 $C T^{-1}\sqrt T\,V^{-1/2}\mathscr W(V)^2(1+V^2)/D\le C T^{-1/4}\mathscr W(V)^2$，其中 $\varepsilon(V)$ 仅用有界。低段未移；对 $s\in(0,1/2)$，引用低频估计的被积上界可写成 $C_s T^{-1}[(1+|v|)^{1-s}+T^{3/4}(1+|v|)^{-1/2-s}]$。积至 $V\asymp\sqrt T$ 正好给 $O(T^{-s/2})$。三段拼接即式 (4)。物理坐标只需乘一致有界的 $\xi_T^{-1}$。

### 联合极限、端点与父题范围（第 93–95 行）

设 $x=D/T$，$a_T=(\log\log T)^{3/2}/(\log T)^2$。固定路径常数 $C_0$ 下，若 $L\le C_0Ta_T$，则 $D\le C_1Ta_T$，因为 $V=O(\sqrt T)=o(Ta_T)$。$\mathscr W(D)\le C\mathscr W(T)$；$x^2\log(1+1/x)$ 递增（导数为 $2x\log(1+1/x)-x/(1+x)>0$）。代 $x=C_1a_T$ 时，$\log(1+1/x)\asymp\log\log T$，所以 $x\sqrt{\log(1+1/x)}\,\mathscr W(D)^2=O(1)$。这验证了包含端点的 $O$ 路径结论；在每个固定 $C_0$ 下，Duhamel 界对允许的整数深度一致趋零。所有固定 $\beta<1$ 的幂路径均最终落入该范围。

由真实残差分解 $r^{(L)}=r^*+M^L(Jy-r^*)$，待控末槽恰由 $r_T^*$、$-(M^Lr^*)_T$、$h_L(\theta_T)$ 和本稿估计的 Duhamel 系数组成。真实源残差平方可和，给第一项趋零；残差稳定稿 (5) 给第二项对 $L$ 一致趋零。对第三项，也可用本固定系统的 $h_L=P(I-P^*P)^La_y$ 独立核对：Fock 谱定理给向 $\ker P$ 投影的强收敛，零迹分量由连续性与 Haar 满支撑在所有相位消失；$P$ 从 Fock 到相位上确界范数有界。因此 $L\to\infty$ 时该项对相位一致趋零。合并四项得到真实物理联合极限，无需交换两个固定变量极限。

**B3-CONTOUR-01（父题未闭合）：** 当 $L\asymp T$ 时，式 (4) 的长弧上界剩 $C\varepsilon(V)\mathscr W(T)^2$，未证趋零，也不给失败下界。固定实例的上述次线性结果是充分性证据，未分类冻结 B3.3-paths 全域，未判定 matched row 的 B3.3-universal 全称，也未提供 BP.3 的有效固定点门槛和全长深度尾。故不能闭合 B3.6 的同域充分与必要配对。轮廓论证绕开了原 Schur 法向投影条件，原 $o(K^{-2})$ 义务仍未证明。
