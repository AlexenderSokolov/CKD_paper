# L3 与 L4 独立复核

## L3

结论为通过。以全包统一记号 \(E_n=W_g-W_n\)，从 source 直接得到
\[
 E_n=W_gP_1\cdots P_n,\qquad E_n^*=P_n\cdots P_1 W_g^*.
\]
固定 \(h\) 时，与未归一特征的内积 \(F_h(z)\) 复化后在紧集上绝对一致收敛，界可取 \(\|h\|e^{\|G\|\|z\|^2/2}\)。若与归一特征几乎处处正交，连续性使 \(F_h\) 在分布支撑为零，实开集唯一性使函数全域为零，沿 \(z=tG^{-1/2}u\) 取齐次系数、极化，得 \(h=0\)。故协方差 \(C\) 无核且迹为一。Kwapień–Mycielski 2001 原文 §2 p.79 的定理 1、命题 1 正好适用，2006 勘误修补命题 2。先在可数稠密集取共同事件，再利用投影收缩延至全空间，给同一概率一事件上的强收敛。此事件可选成与 \(B\) 无关。对有限个 \(W_g^*e_j\) 求行平方和得完整 HS 几乎必然趋零，初始 HS 平方范数支配，亦得期望趋零。

适用任意固定物理系数、可逆度量及开集支撑的 i.i.d. 单行重启；无需有界状态或 Lebesgue 密度。无分布一致的速率有严格见证。取固定非零目标和 \(\mu_\delta=(1-\delta)\delta_0+\delta\,{\rm Unif}(\mathbb B)\)，前 \(N\) 次全为零之事件上算法仍为零，故 \(a_N\ge(1-\delta)^N\|W_g\|_{\rm HS}^2\)。

外围错误。L3 §4.2（l.171，§7 再现）写单轨 Gram 平稳必有 \(T^*GT=G\)。取 \(A_1=3,A_2=-2,z=(1,1)\) 得常值轨，Gram 全一，\(T\) 的谱含 2，无正定守恒度量。改为充分条件。§2.4 l.136 写例外集依赖 \(B\)，应写可与 \(B\) 无关。

## L4

D_full_rate/D-L4_negative_covariance_candidate.md §1–4 全部成立。局部球子质量结合 \(\nu\) 的 1-Lipschitz 性给 \(\|S_\lambda\nu(w)\|^2\le A\lambda^a\)，核为零，非负层饼积分给 \(K_\beta=\sup_w\|C^{-\beta/2}\nu(w)\|^2<5/4\)。单位一次块行 \(g_e=\iota_1 e\) 是中心差分 \(D_t\) 的极限，差分误差 \(\|D_t-g_e\|\le t^2\)。取 \(t=\ell\lambda^{a/6}\)，得 \(\|S_\lambda g_e\|^2\le J\lambda^{2a/3}\)。因此 \(Q_0=W_g^*W_g\) 的负谱矩由包中的 \(b_*\) 控制，不要求一次块为协方差不变子空间。

由新样本独立，有 \(Q_{n+1}=\mathbb E[P Q_nP]\)。令有界 \(H_\delta=(C\vee\delta I)^{-\beta}\)，展开 \(\mathbb E[P H_\delta P]\preceq H_\delta-2CH_\delta+(5/4)C\preceq H_\delta\)。迹类 \(Q_n\) 允许循环取迹，无需 \(Q_n\) 与 \(C\) 交换。对有限正测度 \(\xi_n(D)={\rm tr}(Q_n\mathbf1_D(C))\) 令 \(\delta\downarrow0\)，单调收敛给 \(\int\lambda^{-\beta}d\xi_n\le b_*\)。再联用 \(a_{n+1}=a_n-d_n,\,d_n=\mathrm{tr}(C Q_n)\) 与 Hölder，得 \(a_{n+1}\le a_n-b_*^{-1/\beta}a_n^{1+1/\beta}\)。至零情形独立处理，取倒幂递推，得论文中速率与非负整数样本数。只给均方保证，未给路径上的同指数常数。

单位圆盘 \(A=8,\beta=1/68,b_*=2.61035048268\)。RMS 阈值 \(1/2\) 时充分 \(N\simeq2.7739\cdot10^{67}\)，均方阈值 \(1/2\) 时 \(N\simeq9.3983\cdot10^{46}\)。两步矩只核 \(a_1=1/2+e^{-1}\) 与 \(a_2\in[.71356242,.71356243]\) 等短步量，不核无限维负矩或渐近速率。

## 可选严格增强（独立于包内结论）

任取 \(0<\gamma<2a/3\)，则包内 §1–2 同给 \(K_\gamma=1+\gamma A/(a-\gamma)\) 与初始负矩上界 \(B_{0,\gamma}\|W_g\|_{\rm HS}^2\)，其中 \(B_{0,\gamma}=1+\gamma J/(2a/3-\gamma)\)。允许 \(K_\gamma>2\)。记负矩截断为 \(b_{\delta,n}={\rm tr}(H_\delta Q_n)\)，此处 \(H_\delta=(C\vee\delta I)^{-\gamma}\)。同一次展开给
\[
b_{\delta,n+1}-b_{\delta,n}\le (K_\gamma-2)_+\,d_n,\qquad
\sum_{n\ge0}d_n\le a_0.
\]
令 \(\delta\downarrow0\) 得一致负矩上界
\(b_\gamma=[B_{0,\gamma}+(K_\gamma-2)_+]\|W_g\|_{\rm HS}^2\)。原 Hölder 与倒幂递推遂给 \(a_N\le b_\gamma(1+N/\gamma)^{-\gamma}\)。单位盘 \(\gamma=1/4\) 给 \(K_\gamma=9,b_\gamma=8+3J\simeq112.6727814\)，RMS 阈值 \(1/2\) 的充分样本数降至约 \(1.03\cdot10^{10}\)。由此可见原指数过小的一处具体原因是逐步强制负矩不增，实则正漂移只需可求和；新界仍不能确定实际样本需求。
