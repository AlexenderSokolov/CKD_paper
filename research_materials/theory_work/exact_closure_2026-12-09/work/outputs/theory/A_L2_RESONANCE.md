# A-L2.2｜精确共振分型和可见误差窗口

作者 @quartz（chat_0d5643c9-f354-4eee-b085-c30986c72233）。原问题 SHA-256 为 89e41bb90183ccd9509bc87d8f24f80613952a2390a36eb31001c78792e158e0。作者稿及两附页待双非作者复核。

## 固定对象与结论

沿用 A1 的真实实值 AR(2)、相邻状态 \(Z_t=(x_t,x_{t-1})\)、物理标签 \(y_t=BZ_t\)、固定实际守恒度量 \(G\) 及 \(W_g=BG^{-1/2}\pi_1\)。白化初态可带常值分量和两个正交旋转分量。实际指数 Fock 核、从 \(W_0=0\) 开始的单位增益 source 更新、单轨单遍均固定。\(N\) 为揭晓标签数和更新数，\(D_N=\|W_N-W_g\Pi_S\|_{\rm HS}\)，\(S\) 为完整轨道的特征闭张成。

给定精确关系格 \(\mathcal L=\{h\in\mathbb Z^2:h\cdot\alpha\in\mathbb Z\}\) 的已证明整数基，互异谱原子由 \(\Gamma=\mathbb Z^2/\mathcal L\) 标识。秩 0 回到 A1 或 A-L2.1。秩 1 给一个自由频率和有限扭结，并以扭结周期的倍数为窗口给全 \(N\) 界。秩 2 给整个真实周期的几何收缩。空振幅、常值和消去按合并后的真实支撑处理。五个必查频率例的实值实现见 [关系格附页](../checks/A_L2_relation_lattice.md)。

## 先合并，再截断

对于 \(s_i=r_i^2/2>0\)，原格点质量为 \(p_k=\prod_i e^{-2s_i}I_{|k_i|}(2s_i)\)，来自 \(e^{s_i z}e^{s_i/z}\) 的绝对收敛展开。原目标系数 \(v_0=e^{-R^2/2}D c\)、\(v_{\pm e_i}=e^{-R^2/2}(r_i/2)D(a_i\pm i b_i)\)，其中 \(D=BG^{-1/2}\)、\(R^2=\|c\|^2+r_1^2+r_2^2\)，采用 \(e^{-R^2/2}y_{n+1}=\sum_k v_k\zeta_k^{-n}\) 的符号。每个类 \(\gamma=[k]\) 对应原子 \(\zeta_\gamma=e^{2\pi i k\cdot\alpha}\)，并令
$$
\widetilde p_\gamma=\sum_{l\in\gamma}p_l,\qquad
\widetilde v_\gamma=\sum_{l\in\gamma}v_l,\qquad f(\zeta_\gamma)=\widetilde v_\gamma/\widetilde p_\gamma.
$$
质量可按类重排，因为原序列非负可和、和为 1；每类至少含一个正质量格点。目标只有有限系数，可作向量加法后再除以完整质量。Gram 与物理标签两式在合并后逐项相等。序列 \(\nu_{n+1}=e^{-R^2/2}\phi(Z_{n+1})\) 到 \(e_n(\zeta)=\zeta^n\) 的等距满射由 Cesàro 原子指示逼近得到，见 A1 §2；支配界为 1，目标像由对全部 \(e_n\) 的配对确定。因此
$$
V^2=D_0^2=\sum_\gamma\frac{\|\widetilde v_\gamma\|^2}{\widetilde p_\gamma},
\qquad H=\sum_\gamma\frac{\|\widetilde v_\gamma\|}{\widetilde p_\gamma}.
$$
精确合并质量的有理包围、同频与反频合并、消去实例见 [质量附页](../checks/A_L2_merged_spectrum.md)。

对有限原子集 \(\Lambda\subseteq\Gamma\)，要求含全部合并物理支撑。记 \(P=\sum_{\gamma\in\Lambda}\widetilde p_\gamma\)、\(p_*=\min_{\gamma\in\Lambda}\widetilde p_\gamma\)、\(\tau=1-P\)。在奇异概率测度 \(\mu=\sum_\gamma\widetilde p_\gamma\delta_{\zeta_\gamma}\) 上，沿用 [单频基线 §3](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) 的 Kaczmarz–Hardy 等式 \(D_N=\|\mathcal T_N V_\mu f\|_{H^2}\)，其中 \(V_\mu f=C_\mu f/C_\mu1\)。这是实际作用于伴随误差的访问次序 \(e_0,\dots,e_{N-1}\)。投影的平方损失给 \(D_N\le V\) 并保证 \(D_N\) 非增。

设 \(\widehat\mu=\mu|_\Lambda/P\)，\(F_\Lambda=V_{\widehat\mu}f\)。完整保留支撑保证
$$
V_\mu f-F_\Lambda=-F_\Lambda V_\mu\mathbf1_{\Lambda^c}.
$$
等距给其 \(H^2\) 范数至多 \(\|F_\Lambda\|_\infty\sqrt\tau\)。在盘内令 \(b_\gamma(z)=\widetilde p_\gamma/(1-z\bar\zeta_\gamma)\)、\(A(z)=\sum_{\gamma\in\Lambda}b_\gamma(z)\)，故 \(\operatorname{Re} A\ge P/2\)。若最小弦距为 \(\rho\)，当 \(|z-\zeta_\gamma|\ge\rho/2\) 时 \(|b_\gamma/A|\le4/\rho\)；否则其他保留原子与 \(z\) 的距离至少 \(\rho/2\)，给 \(|(A-b_\gamma)/A|\le4/\rho\)。最小模 1 间距为 \(\delta_\Lambda\) 时 \(\rho\ge4\delta_\Lambda\)，所以
$$
\|F_\Lambda\|_\infty\le H(1+\delta_\Lambda^{-1}).
\tag{1}
$$
若 \(|\Lambda|=1\)，\(F_\Lambda\) 是常数，直接有 \(\|F_\Lambda\|_\infty\le H\)。同一原子的多个代表格点只参与求完整质量，有限模型内每类只有一个原子。

## 秩 1 整周期窗

令 \(\mathcal L=\mathbb Z(q u)\)，其中 \(q\ge1\)，\(u\) 原始，即两坐标的最大公因数为 1。由 Bézout 取整数补基 \(v\) 使 \(\det(u,v)=\pm1\)。写 \(k=i u+jv\)，\(\omega=v\cdot\alpha\)，\(u\cdot\alpha=a/q\bmod1\)。\(a,q\) 互素，因为 \(q\) 是 \(u\) 的最小正关系倍数。若 \(\omega\) 有理，则 \(v\) 也有非零关系倍数，矛盾。因此
$$
\Gamma=(\mathbb Z/q)\times\mathbb Z,\qquad
\zeta_{i,j}=\exp(2\pi i(ai/q+j\omega)).
$$
保留 \(\Lambda_K=\{(i,j):0\le i<q,\ |j|\le K\}\)，取整数 \(K\ge\max(1,|u_1|,|u_2|)\)，使 \(\Lambda_K\) 覆盖全部可能的目标自由索引。令 \(\Delta_K=\min_{1\le j\le2K}\|jq\omega\|\)。对非零自由差 \(j\)，全扭结角色使相位差可遍历 \(j\omega+r/q\)，其最小距离恰为 \(\|jq\omega\|/q\)；对零自由差，非零扭结差至少 \(1/q\)（\(q=1\) 时没有此项）。故 \(\delta_{\Lambda_K}=\Delta_K/q\)。

取认证下界 \(0<d_K\le\Delta_K\)、\(M=\lceil2K/d_K\rceil\)，真实窗长 \(w=qM\)。令 \(c_{i,j}=\widetilde p_{i,j}u_0(\zeta_{i,j})/P\)，其中 \(u_0\) 为任一有限模型向量。将时刻写作 \(n=t+r+q\ell\)（\(0\le r<q,\ 0\le\ell<M\)），则
$$
\langle u_0,e_n\rangle_{\widehat\mu}
=\sum_j b_{r,j} e^{-2\pi i \ell j q\omega},
\qquad
b_{r,j}=e^{-2\pi i(t+r)j\omega}\sum_i c_{i,j} e^{-2\pi i(t+r)ia/q}.
$$
对固定 \(r\)，平方和的对角为 \(M\sum_j|b_{r,j}|^2\)。互异自由索引的几何和模至多 \(1/(2d_K)\)，非对角的系数绝对和至多 \(2K\sum_j|b_{r,j}|^2\)。因此每个 \(r\) 的平方和至少为 \(M\sum_j|b_{r,j}|^2/2\)。对 \(r\) 求和时，\(a\) 与 \(q\) 互素使有限角色正交，\(\sum_r |b_{r,j}|^2=q\sum_i|c_{i,j}|^2\)。所以任意窗起点 \(t\ge0\) 都满足
$$
\sum_{n=t}^{t+w-1}|\langle u_0,e_n\rangle_{\widehat\mu}|^2
\ge\frac w2\sum_{i,j}|c_{i,j}|^2
\ge\frac{w p_*}{2P}\|u_0\|^2_{\widehat\mu}.
\tag{2}
$$

为将 (2) 转为投影积界，令一窗的平方范数损失为 \(E\)。第 \(j\) 个访问方向与起始向量的配对模至多该次修正模加先前修正模之和，因此至多 \((1+\sqrt{j-1})\sqrt E\)。平方求和至多 \(2w^2 E\)。由 (2) 与 \(P\le1\) 得 \(E\ge(p_*/(4w))\|u_0\|^2\)，故每窗范数因子至多 \(e^{-p_*/(8w)}\)，不足一窗的投影也收缩。有限模型起始目标范数为 \(V/\sqrt P\)。结合其 Hardy 尾与 (1)，对于全部整数 \(N\ge0\)，若 \(0<p_-\le p_*\)、\(0<P_-\le P\)、\(\bar\tau\ge\tau\) 都已认证，则
$$
D_N \le \min\left\{V,\ 
\frac{V}{\sqrt{P_-}}\exp\left[-\frac{p_-}{8w}\left\lfloor\frac Nw\right\rfloor\right]
+H(1+q/d_K)\sqrt{\bar\tau}\right\}.
\tag{3}
$$

### 完整质量和自由方向的尾

对保留类 \((i,j)\)，可用代表 \(k=i u+jv\) 的质量给下界，\(\|k\|_\infty\le L=(q-1)\|u\|_\infty+K\|v\|_\infty\)。由 Bessel 首项，取
$$
p_-=e^{-2(s_1+s_2)}\,\frac{\prod_{i=1}^2\min(1,s_i)^L}{(L!)^2}.
$$
这是完整类质量的下界。初始工况可用零原子原始质量 \(p_0\) 作 \(P_-\)。自由坐标 \(j=\det(u,k)/\det(u,v)\)，故 \(|j|\le\|u\|_1\|k\|_\infty\)。所有 \(\|k\|_\infty\le J=\lfloor K/\|u\|_1\rfloor\) 的格点都进入保留类。对盒外用 \(I_n(2s_i)\le e^{s_i^2}s_i^n/n!\)，再由 \((J+1+\ell)!\ge(J+1)!\ell!\) 求和，得到
$$
\bar\tau=\min\left\{1,\ 
2\sum_{i=1}^2 e^{-2s_i+s_i^2+s_i}\frac{s_i^{J+1}}{(J+1)!}\right\}.
\tag{4}
$$

这给扭结和自由分量的共同定量界。若 \(q\omega\) 有有效多项式小除数常数，\(w\) 至多多项式增长，(4) 的阶乘尾压过 \(q/d_K\)。对任意 \(0<\beta<1/(2\|u\|_1\|v\|_\infty)\)，可取平方率 \(D_N^2=O_\beta(N^{-\beta})\)。为验证该推论，取 \(\beta\|u\|_1<b<1/(2\|v\|_\infty)\)，令 \(K=\lfloor b\log N/\log\log N\rfloor\)。由阶乘的积分界，\(\log(1/p_-)\le(2\|v\|_\infty+o(1))K\log K\)，\(\log\bar\tau\le-(1/\|u\|_1+o(1))K\log K\)。窗口和频距因子仅为 \(N^{o(1)}\)。最终 \(N\ge2w\)，有限窗项的指数绝对值至少为 \(Np_-/(16w^2)\)，该量有渐近下界 \(N^{1-2b\|v\|_\infty+o(1)}\)。尾项平方至多 \(N^{-b/\|u\|_1+o(1)}\)。这给所述率。若只在选定尺度认证 \((1+q/d_K)^2\bar\tau\to0\)，(3) 同样给该序列上的任意正容差证书。[合并质量附页](../checks/A_L2_merged_spectrum.md) 中的同频、反频及一真常值情况可化为原单频核，使用更精细的对应单频界。

## 秩 2 的完整周期

\(\Gamma\) 有限，并通过 \(k\mapsto\zeta_k\) 嵌入单位圆群，故是循环群。其阶是 \(q=[\mathbb Z^2:\mathcal L]\)，可由整数正规形的非零对角元求积。若已知 \(\alpha\) 的有理表示，\(q\) 等于各约分分母的最小公倍数。它是归一化特征的最小周期，因为每个活跃原格点有正质量，各 \(\zeta_\gamma\) 都出现在 Gram 中。在全部 \(q\) 个原子上任取连续 \(q\) 个访问，
$$
\sum_{n=t}^{t+q-1}|\langle u_0,e_n\rangle_\mu|^2
=q\sum_\gamma|\widetilde p_\gamma u_0(\zeta_\gamma)|^2
\ge q\,p_*\|u_0\|_\mu^2.
\tag{5}
$$
等式由不同 \(q\) 次单位根的有限几何和为 0 得出。使用前述 \(2q^2 E\) 的损失比较，得到
$$
D_N\le V\exp\left[-\frac{p_-}{4q}\left\lfloor\frac Nq\right\rfloor\right]
\quad (N\ge0),\qquad 0<p_-\le p_*.
\tag{6}
$$
\(N<q\) 时右端恰为 \(V\)，仍由投影收缩成立。\(q=1\) 为常特征，第一次更新后可见误差精确为零。

## 容差与退化

由 (3) 先选 \(K\) 使尾项小于 \(\varepsilon/2\)，再选整数 \(L>(8w/p_-)\max(0,\log(2V/(\varepsilon\sqrt{P_-})))\)，取 \(N=wL\)。所需频距和尾证书可在给定先验条件下搜索。由 (6) 对有限周期相应取 \(N=qL\)，其中 \(L>(4q/p_-)\log(V/\varepsilon)\)。这些是充分标签整数。若 \(V=0\) 或 \(\varepsilon\ge V\)，\(N=0\)。

秩 0 时每个类为单点，原二维盒及 A1 的丢番图界保持原样；有限频距、选定尺度及搜索可用 [A-L2.1](A_L2_ARITHMETIC.md)。若半径为零，先移除该平面，因为其谱质量只在坐标零。若频率为 0 模 1，将其实际白化初量并入常值 \(c\)，无须在频率集合中留下该平面。剩余一活跃旋转频率时，调用已审单频界或本稿的有限周期式。所有活跃分量均消失时，常特征的可见误差至多一步消失。合并后 \(\widetilde v_\gamma=0\) 的类可从目标支撑去掉，其正质量仍保留在核谱里。完整 \(V=0\) 等价于全部合并目标系数为零。

## 版本

原始包清单 e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d，注册表 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740，项目基线 da55a1387b638aecd6501b41c5520513ee90014c。作者工作树 HEAD 0d356c3077f6197cfd3b980a9d6266dc29816014。

| 来源 | SHA-256 |
| --- | --- |
| [A 任务卡](../../tasks/A_L1_L2_ALL_REMAINING.md) | a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72 |
| [A1](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) | f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a |
| [已审单频 Hardy 接口](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) | 475f4f5126cf0bcc735f214014c093dc0ccba4f7d4fd5cf7870cac0b53a15c2 |
| [R0.2](../baseline/SMALL_DIVISOR_ERRATUM.md) | 4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb |
| [R0.3](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
| [A-L2.1 作者稿，待独立复核](A_L2_ARITHMETIC.md) | 919dee1c66f60ec06426691d5e96cddcde662054f839bb4de0e83d6b8a471314 |

秩 1 的窗口、合并尾和有限周期的正交式已在本文直接推导。A-L2.1 用于秩 0 的衔接。
