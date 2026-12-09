# C3.1–C3.4 椭球污染族逐式复核

**四题均 PASS。** 实际椭球边界质量、样本与物理行的谱尾、非交换随机二阶矩、充分整数和四种退化见证均成立，未发现需要改写的关键不等式。审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`。作者为 Director `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`，本人未参与推导或作者证书。实读工作树 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`，包校验 268 项通过。逐题原合同字节规则、冻结模板和注册表一致。[注册表](../../plan/04_QUESTION_REGISTER.json) · [C 卡](../../tasks/C_L3_L4_ALL_REMAINING.md)

| 题目 | 原注册项 SHA-256 | 判定 |
| --- | --- | --- |
| C3.1 | 4b71c420d96ba6ba2833f95b0c71bf3dde0db7f8ecb7465cfcc59f596c9bbd86 | PASS |
| C3.2 | 3c53bb9f55eb0835473b943521ca62119ea1abee5a9fcf8d62c48d1a736ba85a | PASS |
| C3.3 | 5c45bec41a1c42e595421c4b1f4d1cfa58b8cccad7db4796a391e67a91b9cecc | PASS |
| C3.4 | 820e1016df9e2b6fb4fb79b7574964e05dc79d356445456d50dbcf22f3d6702f | PASS |

| 受审证据 | SHA-256 |
| --- | --- |
| [outputs/theory/C3.md](../../outputs/theory/C3.md) | b96e2ed03b986c872513b894eb8373f9dc2b0e9fa26744cfbfb9ab9572c21842 |
| [outputs/theory/C3_boundaries.md](../../outputs/theory/C3_boundaries.md) | fc16a0a8f72ba7514c732b07e126790894f5a5987d511d954660526bdf0f212a |
| [outputs/theory/C3_distribution_family.md](../../outputs/theory/C3_distribution_family.md) | a21eecab1f7e0d60f477092557ccb39c110845f017e5fd900686417aa0fcf957 |
| [outputs/theory/C3_spectral_conditions.md](../../outputs/theory/C3_spectral_conditions.md) | d39616f4e8a359b3837b8b6c9ed9ccdc016a36ecd099415ee034fe90662670f9 |
| [outputs/checks/C3_finite_N_certificate.json](../../outputs/checks/C3_finite_N_certificate.json) | 2cada53a85af89eab0c37f16ea7bbe6c9eb7d2d3cd9fd0497b8a3d2e1972a7a8 |
| [outputs/checks/C3_finite_N_certificate.py](../../outputs/checks/C3_finite_N_certificate.py) | be3a31fc50140969eca277ca35ffb4b5d8366a5032a1f81495d600837618786d |
| [outputs/checks/C3_parameter_schema.json](../../outputs/checks/C3_parameter_schema.json) | 1262e4abb97461f1bf8c3adfd81ab603166cc6b11491c87f305673eebc66a5c1 |

## C3.1 · 同一物理模型、全支撑截球和雅可比

每次独立抽白化 $w$，用实际 $G^{-1/2}w$ 作相邻初态，同一 $B=[A_1,A_2]$ 产生真实标签。$\mathsf L$ 只控制分布。取 $w=\mathsf Lx$、$\|x\|\le1$ 和 $b=h/(2s_+)\le1/2$。对 $\|u\|\le1$，有 $\|(1-b)x+bu\|\le1$，且 $|(1-b)x+bu-x|\le2b$。作用 $\mathsf L$ 后，从该内接小椭球到 $w$ 的距离至多 $h$，小椭球体积缩放为 $b^p|\det\mathsf L|$ 乘单位球体积。主椭球体积含同一 $|\det\mathsf L|$，故在单位球归一化坐标上概率比正好为 $b^p$。边界 $x$ 同样可取此截球，开球取小球内点保留同样体积比，于是
$$
\mu(B(w,h))\ge\eta_0(h/(2s_+))^p\quad(0<h\le s_+).
$$
任意同闭支撑污染只增加概率，正均匀分量使闭椭球每点都在真实支撑中。$\|\mathsf L^{-1}\|_{\rm op}\le1/s_-$ 使 $|j|t\le s_-$ 的所有单位方向节点都在支撑，包含边界。Fock 评价级数在复紧集有范数一致尾；若某向量在原支撑正交，则实开椭球内评价为零，沿原点直线逐阶比较并用极化得全部张量为零。单位方向乘非零归一化因子不改闭张成。几何参数表与这三项常数、物理白化及能量条件一致。

## C3.2 · 两类谱尾与负矩常数

$\mathsf C=\mathbb E[\nu\nu^*]$ 是迹一正算子，支撑覆盖给 $\ker\mathsf C=\{0\}$。归一化 Gram 为 $\exp(-\|w-v\|^2/2)$，故 $\|\nu(w)-\nu(v)\|^2\le\|w-v\|^2$。固定单位 $f=S_\lambda\nu(w)/s$、$s=\|S_\lambda\nu(w)\|>0$。令 $\ell=\min(1,2s_+)$，$h=\ell s/2\le s_+,s/2$。于是球内 $|\langle f,\nu(v)\rangle|\ge s/2$。对 $\lambda\ge\langle f,\mathsf C f\rangle$ 积分，得 $\lambda\ge s^{p+2}\eta_0(2s_+)^{-p}\ell^p/2^{p+2}$，即稿中 $A_{\rm loc}$。零 $s$ 直接成立。两点归一化中心差分的平方余项是一次块的 $(1-e^{-t^2/2})^2$ 和全部高奇次块的一项 $e^{-t^2}(\sinh(t^2)-t^2)/t^2$，上界为 $(1/4+1/6)t^4$。平衡 $t=\min(s_-,1)\lambda^{1/[3(p+2)]}$ 时，样本尾除以 $t$ 与近似残差同为 $\lambda^{2/[3(p+2)]}$ 阶，平方得目标局部指数 $4/[3(p+2)]$。

更强尾的截取可独立复算。对任意真实低谱子空间内的单位 $f$，用 $P$ 取 $F(w)=\langle f,\Phi(w)\rangle$ 的前 $m$ 阶。$k>m\ge6s_+^2$ 时 $s_+^{2k}/k!\le(e s_+^2/k)^k<2^{-k}$，故平方一致尾 $\le2^{-m}\le\lambda$。由均匀主分量控制实际归一化 $L^2$，用 $e^{\|w\|^2/2}\le e^{s_+^2/2}$ 还原 $F$ 后，$\|P\|_{L^2(U_\Omega)}\le(\eta_0^{-1/2}e^{s_+^2/2}+1)\sqrt{\lambda}$。次数至多 $m$ 的 $q(\cos v)$ 展开为余弦多项式，系数 $\le2\|q\|_\infty$；$\sin(kv)/\sin v$ 的绝对值 $\le k$，而 $\sum_{k=1}^m k^2\le m^3$，故区间 $[-1,1]$ 导数界为 $2m^3\|q\|_\infty$。缩放到 $[0,1]$ 后为 $4m^3\|q\|_\infty$。从 $P$ 的最大模点 $x$ 到各个椭球点作线段，取比例 $b=1/(8m^3)$，给整个平移缩小椭球上 $|P|\ge\|P\|_\infty/2$。该归一化概率为 $b^p$，故 $\|P\|_\infty\le D m^{3p/2}\sqrt\lambda$。取 $[-s_-,s_-]e$ 再用导数界，得 $|\partial_eP(0)|\le2D m^{3p/2+3}\sqrt\lambda/s_-$。一次导数等于实际一次块配对，样本评价另加截断尾并乘归一化系数。由低谱子空间中的单位向量取上确界，得到正文中的 $A\lambda m^{3p}$、$J\lambda m^{3p+6}$。没有用不同协方差的 Loewner 序去替代谱投影。

$\log2\ge1/2$ 给 $m\le M+1+2\log(1/\lambda)$。按正谱测度对 $x^{-\gamma}=1+\gamma\int_x^1 t^{-\gamma-1}\,dt$ 非负换序，代入尾界并用 $u=\log(1/t)$ 得 $\int_0^\infty e^{-(1-\gamma)u}(M+1+2u)^qdu$。二项式和分部积分给 $F_q(\gamma)$。因此 $K_\gamma=1+\gamma A F_{3p}(\gamma)$、$J_\gamma=1+\gamma JF_{3p+6}(\gamma)$ 对整个族成立，域为 $0<\gamma<1$。均匀主分量不足、轴长趋零或 $\gamma\uparrow1$ 时，相应常数的退化显式可见。

## C3.3 · 真实迹递推、充分包络和精确整数

实际 $E_{n+1}^*=P_wE_n^*$，对下一样本条件化给 $Q_{n+1}=\mathbb E[P_wQ_nP_w]$。逐路径收缩及有限目标 HS 范数保证期望为正迹类，且 $a_n-a_{n+1}=\operatorname{tr}(\mathsf C Q_n)$。截断负幂 $H_\delta=(\mathsf C\vee\delta I)^{-\gamma}$ 是协方差本身的有界函数，$H_\delta\succeq I$。展开投影得
$$
\mathbb E[P_wH_\delta P_w]
=H_\delta-\mathsf C H_\delta-H_\delta\mathsf C+
\mathbb E[\langle\nu,H_\delta\nu\rangle\,\nu\nu^*]
\preceq H_\delta+(K_\gamma-2)_+\mathsf C .
$$
这里允许 $\mathsf C$ 与自身函数交换，$Q_n$ 只在迹配对中使用。由 $Q_0$ 一次目标及 $J_\gamma$，累加得 $\operatorname{tr}(Q_nH_\delta)\le J_\gamma a_0+(K_\gamma-2)_+(a_0-a_n)$。对谱测度 $\operatorname{tr}[Q_n\mathbf1_E(\mathsf C)]$ 单调收敛，给真正无界负幂的矩界 $b_\gamma=a_0H_\gamma$。Hölder 对 $a_n,d_n,\int\lambda^{-\gamma}d\xi_n$ 给 $a_n\le d_n^{\gamma/(1+\gamma)}b_\gamma^{1/(1+\gamma)}$。因此标准化 $r_n=a_n/b_\gamma$ 后，正误差时 $r_{n+1}\le r_n(1-r_n^{1/\gamma})$，倒幂增长至少 $1/\gamma$。零误差由收缩保持。按实际初始 $a_0$ 校准再用 $a_0\le A_0$，得到稿中统一完整包络和充分整数。零目标全程为零，大容差 $t\ge A_0$ 取零步。RMS 容差先平方。实际 $N$ 同时计重启、揭晓真实标签和更新。已审 C0 的独立单位方向、稠密支撑条件给每个固定分布的共同概率一事件，整个族的统一量词放在期望上界上。[旧 C0](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)

两实例共享 $p=2,\eta_0=1/2,s_-=1/2,s_+=1,a_0=1$。一个为单位盘加原点污染，另一个为轴长 $1,1/2$ 的均匀椭球。用 $\sqrt2<3/2$ 及 $e^{1/2}<2$ 得 $D<64$，可取有理外界 $A_{\rm up}=4225,J_{\rm up}=65536$。对 $\gamma=1/2,M=6$，以分部积分递推 $I_0=2,\ I_j=2\cdot7^j+4jI_{j-1}$ 独立算得 $F_6=33867314$、$F_{12}=92491575876365666$，从而 $K_{\rm up}=71544700826$、$J_{\gamma,\rm up}=3030763958316750143489$、$H_{\rm up}=3030763958388294844313$。在所认证的保守包络 $H_{\rm up}/\sqrt{1+2N}$ 下，$t=1/4$ 的首整数为
$$
N=8H_{\rm up}^2=73484241371723886420743169822624455267535752 .
$$
$1+2(N-1)=(4H_{\rm up})^2-1$ 严格失败，$1+2N=(4H_{\rm up})^2+1$ 通过。这个数是保守包络的首充分整数。作者证书程序只读运行通过，分部积分递推及相邻比较为另一条精确复算。

## C3.4 · 退化见证及所失结论

固定 $A_1=0,A_2=-1,G=I_2$。对原点污染的 $\eta\downarrow0$，全零标签事件的概率恰 $(1-\eta)^N$，在事件上 $W_N=0$ 且真实平方误差为 1。固定 $N$ 再令 $\eta\downarrow0$，上确界为 1，尽管每个 $\eta>0$ 仍有覆盖。$\eta=0$ 且污染为原点时，直接得到全步误差 1。全零事件论证不依赖抽稀等价。对 $\mathsf L_s=\operatorname{diag}(1,s)$，用同一单位盘抽样在各个 $s$ 上耦合。有限步特征投影积和真实标签随 $s$ 连续，$s\downarrow0$ 时下坐标标签消失，因此 $W_N\to0$。投影收缩将平方误差支配于 1，给固定 $N$ 的 $a_N\to1$。$s=0$ 下的轴支撑使一次第二坐标正交于所有访问方向，物理静态缺口恰为 1。前两种退化分别体现 $\eta_0^{-1/2}$ 和 $s_-^{-1}$ 在证明常数中的作用。

删除目标能量上界时，固定物理 $B$、用实际 $G_s=s^2I_2$ 保持白化盘并使目标乘 $s^{-1}$，同一路径的更新线性，故真实平方误差乘 $s^{-2}$。白化均匀盘单位方向协方差迹一，至少两个正特征值使其算子范数严格小于 1。Jensen 和独立性给均值下界 $\|(I-\mathsf C)^N W_g^*\|_{\rm HS}^2>0$ 于每个有限 $N$。由此没有能量不受控时的有限族一致绝对误差包络，按 $a_0$ 归一化的界仍有意义。四条见证均保持真实标签及同一重启协议，只分别移除对应下界或覆盖。它们给统一性的失效边界，固定非退化分布的最优率另属原问题。
