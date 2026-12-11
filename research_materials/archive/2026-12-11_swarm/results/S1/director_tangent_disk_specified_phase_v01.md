# S1 秩一常数型系统在指定原相位的半幂结论

## 命题

固定[秩一入口形式稿](rank_one_formal_entrance_v01.md)的真实守恒有限频 AR(2) 系统。相位闭包为 $\mathbb T$，无有限因子，原转角 $\omega$ 满足 $\|j\omega\|_{\mathbb T}\ge\tau_*/|j|$。保留实际 $G\succ0$、相邻状态、物理读出和真实 source。若 $y$ 在轨道上非恒零，则对**每个预先指定的原初相** $v$、每个固定 $c>0$，在深度 $L_T=\max(1,\lfloor c\sqrt T\rfloor)$ 上，
$$
 \limsup_{T\to\infty}
 \frac{\log\|r_T^{(L_T)}(v)\|}{L_T\log(T/L_T)}=1 .
\tag{1}
$$
预测每个前缀零初始化，使用单位增益和严格过去的 $T-1$ 个标签。同一证明也适用于 $L_T=\max(1,\lfloor cT^\beta\rfloor)$ 的每个固定 $0<\beta<1$。

更具体地，对每个固定的非恒零物理投影标记 $h=e^{-\|G^{1/2}z\|^2/2} e_{\mathrm{phys}}\cdot y$，及每个指定 $v$，存在有限的 $j$ 使实际 Perron 形式系数 $\Lambda_j(v)(h)\ne0$。这一结论包括零物理 Perron 均值的情形。证明依次使用实际 Fock 空间上的一次平均化、切向圆盘内的归一化行泛函收缩、形式截断的残差控制和解析唯一性。

## 1. 实际 Fock 空间与一次平均化

使用冻结 S1-03 §3 的向量 $f(a)=e^{-\|w(a)\|^2/2}\Phi(w(a))$，其中 $w=G^{1/2}z$。令 $\mathcal H$ 为 $\{f(a):a\in\mathbb T\}$ 的闭实线性张成的复化，实内积的复双线性延拓记为 $[\cdot,\cdot]$。写
$$
 (Jq)(a)=[f(a),q],\qquad P_aq=f(a)(Jq)(a),\qquad S=\int_{\mathbb T}P_a\,dm(a).
$$
对实相位，$P_a$ 是范数为一的正秩一算子。实际标记 $h=Jq_h$，其中 $q_h$ 是物理一阶 Fock 向量在 $\mathcal H$ 上的投影。$\mathcal U_a(x)=I+xP_a$ 通过 $J$ 与实际核更新 $U_a(x)$ 交织，即 $J\mathcal U_a=U_aJ$。

把范数平方写成转置二次式并延拓 $w$ 的有限三角多项式后，$f$ 的 Fock 级数在每个有限复相位条带上绝对一致收敛。必要时先作向 $\mathcal H$ 的正交投影，此投影在实相位上保持原 $f$。这给出 $P_a$ 的有界算子值解析延拓，复相位处仍以复双线性式定义。对任意固定测试宽度 $\eta$，把相位 Fourier 积分移到比 $\eta/(2\pi)$ 更宽的条带，两侧指数衰减给 $\|Jq\|_{\mathcal A_\eta}\le C_\eta\|q\|_{\mathcal H}$。

$S$ 因 $a\mapsto P_a$ 的范数连续性，是有限秩 Riemann 和的范数极限。它自伴、正、紧。把 $J$ 视为到 $L^2(m)$ 的算子，则 $S=J^*J$，$JJ^*$ 是实际 Gaussian 核算子。由已用的实际 Perron 简单性，$S$ 有简单最大特征值 $\kappa>0$，其余谱在 $[0,\kappa-\Delta]$，其中可取某个 $\Delta>0$。选单位实特征向量 $e$ 与正的 Perron 密度 $\phi$ 同向，即 $e=J^*\phi/\|J^*\phi\|$。因 $JJ^*\phi=\kappa\phi$，参考测试 $g=Je$ 严格为正，且 $\Lambda_0(Jq)=[J^*\phi,q]$。设 $\alpha=\|J^*\phi\|>0$。

对分析中用到的 $\mathcal H$ 上算子值 Fourier 级数，定义
$$
 \Gamma(a)=\sum_{j\ne0}
 \frac{\widehat P(j)}{e^{2\pi i j\omega}-1}e^{2\pi ija}.
$$
$P_a$ 的算子范数 Fourier 系数指数衰减，而常数型条件给分母下界 $4\tau_*/|j|$。故 $\Gamma$ 在较窄的固定条带绝对收敛并有一条固定范数界。它解 $\Gamma(a+\omega)-\Gamma(a)=P_a-S$。设 $B_a=I+x\Gamma(a)$，取 $|x|$ 小到 $B_a$ 一致可逆，则
$$
 B_{a+\omega}^{-1}\mathcal U_a(x)B_a
 =I+xS+x^2 B_{a+\omega}^{-1}\big(P_a\Gamma(a)-\Gamma(a+\omega)S\big).
\tag{3}
$$
这一步只在实际相位的同一个有序乘积内改变坐标。

## 2. 切向圆盘内的实际比值

取 $L>0$ 足够大，记 $\mathscr D_L=\{x:\Re(1/x)>L\}$。每个 $x\in\mathscr D_L$ 满足 $u=\Re x>L|x|^2$、$|x|<1/L$。把 (3) 除以 $1+\kappa x$，在 $e\oplus e^\perp$ 上写为
$$
 T_a(x)=
 \begin{pmatrix}1&0\\0&A_x\end{pmatrix}+E_a(x),
 \qquad
 A_x=(I+xS)|_{e^\perp}/(1+\kappa x),\qquad
 \sup_a\|E_a(x)\|\le C_E|x|^2 .
$$
对 $0\le \lambda\le\kappa-\Delta$，
$$
 1-\frac{|1+\lambda x|^2}{|1+\kappa x|^2}
 =\frac{2(\kappa-\lambda)u+(\kappa^2-\lambda^2)|x|^2}{|1+\kappa x|^2}
 \ge\frac{2\Delta u}{(1+\kappa)^2}
$$
，取 $|x|\le1$。由自伴谱分解和 $\sqrt{1-t}\le1-t/2$，$\|A_x\|\le1-cu$，其中 $c=\Delta/(1+\kappa)^2$。增大 $L$ 使 $\varepsilon=C_E|x|^2\le cu/16$，并使后文所有小 $|x|$ 估计一致有效。

记 $T_a$ 四块为 $t,r,s,D$，其中 $t$ 为标量。归一在 $e$ 上取值一的行泛函由 $(1,z)$ 表示，在反向一步中作变换
$$
 {\cal G}_{a,x}(z)=\frac{r+zD}{t+zs}.
$$
在 $\|z\|\le1/2$ 的闭球，分母模至少 $1-3\varepsilon/2$，分子范数至多 $\tfrac12-\tfrac12cu+\tfrac32\varepsilon$。故闭球保持不变。从
$$
 {\cal G}_{a,x}(z)-{\cal G}_{a,x}(z')
 =\frac{(z-z')D-{\cal G}_{a,x}(z')(z-z')s}{t+zs}
$$
得 Lipschitz 常数至多 $(1-cu+3\varepsilon/2)/(1-3\varepsilon/2)\le1-cu/2$。这个收缩估计在整个 $\mathscr D_L$ 有效。

从终点行的横向部分零开始，对沿真实轨道的反向变换连乘并令长度趋于无穷。两种终点的差在起点至多缩小为 $(1-cu/2)^N$ 倍，因此得到闭球中的唯一有界行族 $\widetilde l_a(x)=(1,z_a(x))$。对每个固定相位，有限乘积是全纯的，在 $\mathscr D_L$ 的每个紧子集上一致收敛，故极限也全纯。还原物理坐标并令
$$
 l_a(x)=\frac{\widetilde l_a(x) B_a(x)^{-1}}
             {\widetilde l_a(x) B_a(x)^{-1}e}.
\tag{4}
$$
由于 $B_a^{-1}e=e+O(|x|)$ 和 $\|\widetilde l_a\|\le3/2$，分母为 $1+O(|x|)$。增大 $L$ 后有统一非零下界，$l_a(x)$ 在圆盘上有界。

在小正轴上，真实行 $\rho_a(x)=\lambda_a(x)J$ 归一前满足
$\rho_a(x)=\alpha[e,\cdot]+O(x)$，在 $\mathcal H^*$ 中对 $a$ 一致。这由[正轴入口稿](director_positive_axis_remainder_v01.md)式 (1) 的 $M=1$ 及 $J:\mathcal H\to\mathcal A_\eta$ 的有界性得到。真实首步等式及 $J$ 的交织表明 $\rho_a B_a/\rho_a(B_a e)$ 满足同一行变换，且在小正轴落入上述闭球。由收缩唯一性，(4) 与 $\lambda_a(x)J/\lambda_a(x)g$ 一致。于是 $F_v(x)=l_v(x)q_h$ 是原比值 $R_h(v,x)/R_g(v,x)$ 在 $\mathscr D_L$ 内的有界全纯延拓。

## 3. 排除全系数为零

记 $\ell_a^m(x)=\sum_{j=0}^{m}x^j\Lambda_j(a)$。取形式稿的统一 $A$，令 $t_*=A|x|$。当 $m t_*\le q_0$（固定充分小 $q_0>0$）时，阶乘相邻比估计给 $\ell_a^m=\Lambda_0+O(|x|)$，在 $\mathcal A_\eta^*$ 中对 $a,m$ 一致。令 $d_a=1+x\ell_{a+\omega}^m(k(\cdot,a))$。形式递推消去至 $x^m$，给
$$
 \left\|d_a\ell_a^m-\ell_{a+\omega}^m U_a(x)\right\|_{\mathcal A_\eta^*}
 \le C |x|\, t_*^m m! .
\tag{5}
$$
此处可直接复用正轴稿第 3 节中消去后的绝对和估计。那个估计将乘积阶次 $m\le s\le2m$ 的项按 $\sum_{i=0}^s i!(s-i)!\le 3s!$ 求和，而相邻 $t_*^s s!$ 的比至多 $2q_0$。这些步骤在复 $x$ 上同样成立，(5) 未除以实际入口的分母。

设 $r_a^m=\ell_a^m J B_a$。用 (3) 及 $J$ 的交织将 (5) 化为
$$
 \left\|d_a r_a^m-(1+\kappa x) r_{a+\omega}^m T_a\right\|_{\mathcal H^*}
 \le C' |x|\,t_*^m m! .
$$
$r_a^m$ 及 $r_{a+\omega}^m T_a$ 在 $e$ 上的值均为 $\alpha+O(|x|)$，$d_a=1+O(|x|)$。因此把两行归一在 $e$ 上，变换的一步误差仍由 $C'' |x|t_*^m m!$ 控制。近似行同样落入横向闭球。用闭球收缩，真实与近似的归一化行之差，取全部实相位的上确界后，至多是一步误差除以 $cu/2$。由 $u>L|x|^2$，并在还原 (4) 时使用同一分母下界，得到
$$
 \left|F_v(x)-\frac{\ell_v^m(x) h}{\ell_v^m(x)g}\right|
 \le C_4 |x|^{-1}t_*^m m!
 \qquad (x\in\mathscr D_L,\ m t_*\le q_0).
\tag{6}
$$
所有常数依固定实际系统、转角和所用条带。

现固定原相位 $v$，假设 $\Lambda_j(v)(h)=0$ 对全部 $j\ge0$。在 (6) 取 $m=M+1$，近似分子严格为零，故只要 $(M+1)t_*\le q_0$，便有
$$
 |F_v(x)|\le C_4 A(M+1)t_*^M M!\le C_5(A'|x|)^M M!
 \qquad(M\ge1)
\tag{7}
$$
，最后用 $M+1\le 2^M$。对 $(M+1)t_*>q_0$ 的范围有 $Mt_*>q_0/2$。取 $A'\ge4eA/q_0$，则 $(A'|x|)^M M!\ge2^M$，而 $F_v$ 在 $\mathscr D_L$ 一致有界。因此 (7) 对每个 $M\ge1$ 和整个 $\mathscr D_L$ 成立。

为说明此零级数不能有非零解析实现，令 $H(z)=F_v(1/z)$，它在 $\Re z>L$ 全纯。对充分大的 $|z|$，在 (7) 取 $M=\lfloor |z|/(2A')\rfloor$，由 $M!\le M^M$ 得 $|H(z)|\le C e^{-d|z|}$，取某个 $d>0$。增大常数后该界在整个半平面有效。对每个固定 $s>L$，函数
$$
 t\longmapsto \frac{1}{2\pi}\int_{\mathbb R}H(s+iy)e^{(s+iy)t}\,dy
$$
在 $|\Im t|<d/2$ 全纯，由指数绝对可积可在紧子条带微分。对实 $t$，矩形轮廓在两条竖线上对比，水平边由 $|H|\le Ce^{-d|z|}$ 趋零，所以积分与 $s$ 无关。对 $t<0$，令 $s\to+\infty$，利用 $e^{s t}$ 及 $\int_{\mathbb R}|H(s+iy)|dy\le 2C/d$ 得积分为零。解析恒等定理给出对每个实 $t$ 都为零。固定 $s$ 后应用可积函数的 Fourier 变换唯一性，得 $H(s+iy)=0$ 对几乎处处 $y$，由连续及全纯性得 $H$ 恒零。

这与冻结 S1-03 §2 的指定相位非恒零性矛盾。该依赖对任意固定非恒零真实标记 $h$ 适用，参考 $g$ 严格为正，实际比值确为 $R_h/R_g$。故每个指定 $v$ 上至少有一个非零形式系数。

## 4. 物理深度结论与边界

固定 $v$ 及一个真实非零物理投影，令 $j$ 为首个非零系数的阶数。由同一正轴余项，
$$
 R_h(v,x)=x^j\Lambda_j(v)(h)+O_v(x^{j+1}),
$$
故存在固定的正轴阈值和正下界系数，使 $|R_h(v,x)|\gtrsim_v x^j$。对每个固定 $0<\beta<1$，冻结 S1-02 式 (2) 表明，若该深度路径的范数上极限小于一，则此入口须在充分小正轴上满足 $C\exp(-a x^{-\beta/(1-\beta)})$。这与有限阶下界相矛盾。结合 S1-02 §5 的有限路径上界，得到 (1) 及其所述幂深度版本。物理初相和投影在选取 $c,\beta$ 前均已固定。

结论限于此处常数型秩一无有限因子的实际系统。证明不要求非零 Perron 均值。原 $z,y,G$、真实标签顺序和半幂路径均处在冻结 last-crossing 的声明域内。更高秩、其他算术类和有限因子的推广各自需要相应的形式预算与平均化证明。

## 冻结输入

| 输入 | SHA-256 |
|---|---|
| [秩一形式分支与系数](rank_one_formal_entrance_v01.md) | f0d2041b32a6566fd8c3126ff9a990acd51b6b4910f8113d243ad7503f771dee |
| [其同版独立复核](rank_one_formal_entrance_independent_review_v01.md) | 11896fcdb419ebd32c58484b76459eca5ad9cdcfaedcd325e2ec297475bb092c |
| [真实正轴余项](director_positive_axis_remainder_v01.md) | c9d468997b45c46d84ec08eb75e3b25b8984065848a51f80720f5306cd821339 |
| [S1-02 §§1、5，S1-03 §§2–3，S1-04 正轴入口](../../sources/background/04_S1_HALF_POWER.txt) | 48b2abd1f4cceea145c39ad2f0a7445ff3566c11012ec698e1f93826b3a112f |

作者推导完成，待同版非作者复核。
