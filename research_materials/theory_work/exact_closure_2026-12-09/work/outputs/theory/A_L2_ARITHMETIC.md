# A-L2.1｜有限频距、选定尺度与认证停止

作者 @quartz（chat_0d5643c9-f354-4eee-b085-c30986c72233）。Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）参与十进制稀疏频率例的证明路线。原问题 SHA-256 为 b664908aedef9af81ba9d2a111d9b70ffa6cc3caabfba2b7ec79b29be465c3e5。本文及两附页待双非作者审查。

## 对象与结论

从 [A1](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) 的真实实值 AR(2) 出发。固定 \(Z_t=(x_t,x_{t-1})\)、\(Z_{t+1}=C_{\rm sys}Z_t\)、\(y_t=BZ_t\) 和实际 \(G\succ0\)，其中 \(C_{\rm sys}^\top GC_{\rm sys}=G\)。实际白化轨道 \(w_{n+1}=G^{1/2}Z_{n+1}\) 由 \(m\) 个两两正交的旋转平面及可选常值 \(c\) 组成，\(2\le m<\infty\) 固定。旋转平面基为 \(a_i,b_i\)，半径 \(r_i>0\)，频率 \(\alpha_i\in\mathbb R/\mathbb Z\)，旋转角为 \(2\pi\alpha_i\)。所有式子也适用于 \(m=1\)。

固定同一物理目标 \(W_g=D\pi_1\)，其中 \(D=BG^{-1/2}\)。指数 Fock 核、零初值、单位增益、先预测再揭晓当前真标签。单轨单遍中 \(N\) 为标签数兼更新数，\(S\) 为轨道特征闭张成。记 \(D_N=\|W_N-W_g\Pi_S\|_{\rm HS}\)、\(V=D_0\)。有限谱比较只需要保留原子的最小间距、最小质量和被删质量。只要这些量在一列可认证尺度上满足 (WA)，即可给任意正容差的整数。对有认证频率与关系信息的固定轨道，另有由定性恢复保证终止的能量搜索。算术例证给出一个缺少共同小除数常数、因而无法使用统一算术界的物理频率族，并证明该族确实不存在共同趋零包络。

## 物理谱与任意有限截断

记 \(s_i=r_i^2/2\)、\(R^2=\|c\|^2+\sum_i r_i^2\)，以及 \(\nu_t=e^{-R^2/2}\phi(Z_t)\)。由平面正交，归一化 Gram 核为 \(m\) 个 \(e^{-2s_i+2s_i\cos u_i}\) 的乘积。逐个绝对收敛展开 \(e^{s_i e^{iu_i}}e^{s_i e^{-iu_i}}\)，得到
$$
\zeta_k=e^{2\pi i k\cdot\alpha},\qquad
p_k=\prod_{i=1}^m e^{-2s_i}I_{|k_i|}(2s_i),\qquad
\langle\nu_{n+1},\nu_{\ell+1}\rangle=\sum_k p_k\zeta_k^{n-\ell}.
$$
同点核给 \(\sum_kp_k=1\)，各质量为正。采用 A1 的负指数约定，\(v_0=e^{-R^2/2}Dc\)、\(v_{\pm e_i}=e^{-R^2/2}(r_i/2)D(a_i\pm i b_i)\)，其余 \(v_k=0\)。这些系数来自实际标签 \(y_t\)。若原子重合，按精确关系格先合并 \(p,v\)，具体可计算表达见[搜索附页](../checks/A_L2_effective_search_contract.md)。下文 \(p_\xi,v_\xi\) 表示互异原子 \(\xi\) 的完整质量与合并后的物理系数。

令 \(\mu=\sum_\xi p_\xi\delta_\xi\)、\(f(\xi)=v_\xi/p_\xi\)，\(H=\sum_\xi\|v_\xi\|/p_\xi\)，\(V^2=\sum_\xi\|v_\xi\|^2/p_\xi\)。两和只用有限目标支撑。轨道映射 \(\nu_{n+1}\mapsto e_n(\xi)=\xi^n\) 保持 Gram。对任一原子 \(\xi_0\)，\(\frac1J\sum_{n=0}^{J-1}\bar\xi_0^n e_n\) 在各原子上趋于其指示函数，并受 1 支配，故在 \(L^2(\mu)\) 中收敛。有限支撑稠密，映射满射。物理目标的像是 \(f\)，因为配对 \(e_n\) 得归一化真标签，所有 \(n\ge0\) 的配对确定该像。

用已审 [C-L2-RATE §3](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) 的奇异概率测度 Kaczmarz–Hardy 等式。实际 \(E_t=E_{t-1}P_t^{\rm proj}\)，伴随端依序访问 \(e_0,\ldots,e_{N-1}\)。归一化 Cauchy 变换 \(V_\mu f=C_\mu f/C_\mu1\) 满足 \(D_N=\|\mathcal T_N V_\mu f\|_{H^2}\)，\(\mathcal T_N\) 保留次数至少为 \(N\) 的系数。这里可数原子保证奇异，质量总和为 1，\(f\) 为有限支撑且在 \(L^2(\mu)\) 中。投影同时给 \(D_N\le V\) 和单调性。

### 全 \(N\) 有限频距定理

令 \(\Lambda\) 是任一非空有限原子集，包含目标全部支撑。定义 \(d=|\Lambda|\)、\(P=\sum_{\xi\in\Lambda}p_\xi\)、\(p_*=\min_{\xi\in\Lambda}p_\xi\)、\(\tau=1-P\)。设 \(\delta\) 为 \(\Lambda\) 中互异原子的模 1 最小间距，非共振时即 \(\min_{k\ne l\in\Lambda}\|(k-l)\cdot\alpha\|\)。单原子时取 \(\delta=1/2\)。可用任何经认证的 \(0<d_0\le\delta\)、\(0<p_-\le p_*\)、\(0<P_-\le P\)、\(\tau\le\tau_+\)。令 \(M=\max(1,\lceil(d-1)/d_0\rceil)\)。对所有整数 \(N\ge0\)，
$$
D_N\le \min\left\{ V,\ 
\frac{V}{\sqrt{P_-}}\exp\left[-\frac{p_-}{8M}\left\lfloor\frac{N}{M}\right\rfloor\right]
+H(1+d_0^{-1})\sqrt{\tau_+}\right\}.
\tag{1}
$$

**截断项。** 设 \(\mu_{\rm in}=\mu|_\Lambda\)、\(\mu_{\rm out}=\mu-\mu_{\rm in}\)、\(\widehat\mu=\mu_{\rm in}/P\)、\(F_\Lambda=V_{\widehat\mu}f\)。完整保留目标支撑保证
$$
V_\mu f-F_\Lambda=-F_\Lambda V_\mu\mathbf1_{\rm out}.
$$
因此其 \(H^2\) 范数至多 \(\|F_\Lambda\|_\infty\sqrt{\tau}\)。对盘内 \(z\) 令 \(b_\xi=p_\xi/(1-z\bar\xi)\)、\(A=\sum_{\xi\in\Lambda}b_\xi\)。有 \(\operatorname{Re} A\ge P/2\)。互异原子的最小弦距 \(\rho\ge4\delta\)，源于 \(\sin(\pi u)\ge2u\)（\(0\le u\le1/2\)）。若 \(|z-\xi|\ge\rho/2\)，则 \(|b_\xi/A|\le4/\rho\)。若 \(|z-\xi|<\rho/2\)，其他原子与 \(z\) 距离至少 \(\rho/2\)，于是 \(|(A-b_\xi)/A|\le4/\rho\) 并给 \(|b_\xi/A|\le1+4/\rho\)。求和得到 \(\|F_\Lambda\|_\infty\le H(1+d_0^{-1})\)。单原子时 \(F_\Lambda\) 是常数，直接满足该界。

**有限窗项。** 对 \(u\in L^2(\widehat\mu)\)，令 \(a_\xi=p_\xi u(\xi)/P\)。对任意连续 \(M\) 项，展开 \(\sum_n|\sum_\xi a_\xi\bar\xi^n|^2\)。对角为 \(M\sum |a_\xi|^2\)。非对角几何和的模至多 \(2/\rho\le1/(2d_0)\)，而 \(\sum_{\xi\ne\eta}|a_\xi||a_\eta|\le(d-1)\sum|a_\xi|^2\)。利用 \(M\ge(d-1)/d_0\) 得窗口能量下界
$$
\frac M2\sum_{\xi\in\Lambda}|a_\xi|^2
\ \ge\ \frac{Mp_*}{2P}\|u\|^2
\ \ge\ \frac{Mp_-}2\|u\|^2.
$$
在一窗正交投影中，若初始向量为 \(u\)，损失的平方能量为 \(\Delta\)，第 \(j\) 次访问方向与 \(u\) 的配对模至多 \((1+\sqrt{j-1})\sqrt\Delta\)。这是单次修正的模加上之前修正的模之和，后者用 Cauchy–Schwarz 控制。平方求和至多 \(2M^2\Delta\)。结合窗口下界得 \(\Delta\ge p_-\|u\|^2/(4M)\)。每个整窗范数收缩因子至多 \(e^{-p_-/(8M)}\)。起始范数为 \(V/\sqrt P\)，不足一窗的投影也收缩。由有限奇异概率测度 \(\widehat\mu\) 的同一 Hardy 等式，以上正是 \(\mathcal T_N F_\Lambda\) 的界。两个误差项以三角不等式相加，得到 (1)。

## 选定尺度与先验率

对有认证的耗尽列 \(\Lambda_j\)，如果
$$
(1+\delta_{\Lambda_j}^{-1})^2\tau_{\Lambda_j}\longrightarrow0,
\tag{WA}
$$
则任意给定 HS 容差 \(\varepsilon>0\) 都可以找到使 (1) 的截断项严格小于 \(\varepsilon/2\) 的 \(j\)。若已给下界 \(d_{0,j}\) 和上界 \(\tau_{+,j}\)，要求以这些界代入的乘积趋零。若只给可计算的正间距和实际质量，可通过细化包围取 \(d_{0,j}\ge\delta_{\Lambda_j}/2\)、\(\tau_{+,j}\le2\tau_{\Lambda_j}\)（\(\tau_{\Lambda_j}>0\) 时）。若已知整个谱有限且已完全保留，直接取 \(\tau_{+,j}=0\)。这两种情形覆盖无限非共振盒与有准确关系格的有限谱。对判定截断项的严格不等式可交错细化各 \(j\)，无需预知 (WA) 的收敛模数。

对选中的 \(j\)，取有理 \(A\ge V/\sqrt{P_-}\)，选正整数 \(\ell\) 使 \(A e^{-p_-\ell/(8M)}<\varepsilon/2\)，即可返回 \(N=M\ell\)。可用严格判定的交错搜索，或先找正有理 \(\eta\le\varepsilon\)，再选 \(\ell>(8M/p_-)\max(0,\log(2A/\eta))\)。这给贴合固定轨道的先验包络和充分标签数。已知 \(\varepsilon\ge V\) 时 \(N=0\)。任意其他轨道的定性恢复仍可由纯点谱得到。

考察非共振盒 \([-K,K]^m\)。令 \(s_*=\max_i s_i\)。为 \(K+2\ge2s_*\)，由单坐标 Bessel 首项及几何尾，
$$
p_*\ge e^{-2\sum_i s_i}\,\frac{\prod_i\min(1,s_i)^K}{(K!)^m},
\qquad
\tau_K\le C_b\,\frac{s_*^{K+1}}{(K+1)!},
\quad C_b=4\sum_{i=1}^m e^{-2s_i+s_i^2}.
\tag{2}
$$
质量下界用 \(j!\le K!\) 及 \(s_i^{|j|}\ge\min(1,s_i)^K\)。尾质量用盒外坐标事件的并集上界，每个单坐标的双侧尾相邻比至多 \(1/2\)。\(\log((K+1)!)\ge (K+1)\log(K+1)-(K+1)\) 给 \(\log \tau_{+,K}\le-K\log K+O(K)\)，其中 \(\tau_{+,K}\) 为 (2) 的右端。

若 \(0\le a<1/2\)、\(b\ge0\)，且在全部大 \(K\) 或一个可认证的无界整数子列上有
$$
\delta_K\ge d_{0,K}=\exp[-a K\log K-bK],
\tag{3}
$$
则 \(\log[(1+d_{0,K}^{-1})^2\tau_{+,K}]\le -(1-2a)K\log K+O(K)\)。这就是 (WA) 所需的严格阈值。实际常数可直接用 (2) 与 (3) 的显式表达。若 (3) 对全部大 \(K\) 生效，对任意 \(0<\beta<(1-2a)/(m+2a)\) 有 \(D_N^2=O_\beta(N^{-\beta})\)。取 \(\beta/(1-2a)<v<1/(m+2a)\)、\(K=\lfloor v\log N/\log\log N\rfloor\)。\(K\log K=(v+o(1))\log N\)，(2) 给 \(p_-\ge N^{-mv+o(1)}\)，而 \(M\le N^{av+o(1)}\)。因此 \(N\ge2M\) 最终成立，有限窗指数绝对值至少 \(Np_-/(16M^2)\ge N^{1-(m+2a)v+o(1)}\)。平方截断项至多 \(N^{-v(1-2a)+o(1)}\)。用平方和上界即得所述率。若只在选定尺度生效，(1) 与 (2) 仍给每个容差的可认证整数，可按已达标的最小容差形成全 \(N\) 阶梯包络。这时尺度间的空档由给定子列决定。

[算术例证](../checks/A_L2_arithmetic_examples.md) 给出一个真实两频固定系统，选定盒尺度具有可认证的 \(K^{-3}\) 频距，且同时违反全局多项式条件和全盒 (WA)。同一附页还证明，在无共同小除数常数的非共振 \(m\) 频物理族上，不存在共同趋零包络，即使各成员具有相同指数的有效多项式界。

## 可认证输入下的能量搜索

[搜索附页](../checks/A_L2_effective_search_contract.md) 给出另一种有限前缀上界，从真实归一化 Gram 和物理标签复算 \(D_N^2=V^2-\sum_{t\le N}\|d_t\|^2\)。所需输入是可认证的固定轨道与确切关系格（或无重合保证）。搜索终止使用奇异谱的定性恢复，所用信息不含全局算术模数。与 (1) 的先验尾估计相比，这个规则在已计算的前缀上认证达标。

## 依赖版本

作者工作树 HEAD d439a67c5407ebda88cb429477aca4c2afd4341a，项目基线 da55a1387b638aecd6501b41c5520513ee90014c。已实时读回 R0.2/.3 双审放行，冻结清单检验通过 268 个文件。

| 来源 | SHA-256 |
| --- | --- |
| [清单](../../PACKAGE_MANIFEST.json) | e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d |
| [问题注册表](../../plan/04_QUESTION_REGISTER.json) | 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740 |
| [A 线任务卡](../../tasks/A_L1_L2_ALL_REMAINING.md) | a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72 |
| [A1](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) | f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a |
| [单频 Hardy 接口](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) | 475f4f5126cf0bcc735f214014c093dc0ccba4f7d4fd5cf7870cac0b53a15c2 |
| [A0 E05/E06](../../inputs/round2/results/A_L1_L2/A0_errata.md) | fdd8fd1e0b64e6cf0699be4bf33a6e9c40fc39f5c249153ae0b16542f6132547 |
| [R0.2](../baseline/SMALL_DIVISOR_ERRATUM.md) | 4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb |
| [R0.3](../baseline/L1_CANONICAL_ERRATUM.md) | eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645 |
